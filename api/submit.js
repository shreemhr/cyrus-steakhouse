/**
 * Vercel serverless function — receives every website form and forwards it to:
 *   1) EMAIL         (SMTP e.g. Gmail / Outlook, or Resend)   → set MAIL_TO + SMTP_* or RESEND_API_KEY
 *   2) GOOGLE SHEET  (Apps Script web app, see apps-script/)  → set SHEET_WEBHOOK_URL
 * Either one, or both, can be turned on — whichever env variables exist are used.
 * Forms: contact · reservation · event · banquet   (each one lands in its own Sheet tab)
 */
const FORMS = {
  contact:     { label: 'Contact message',     tab: 'Contact',      required: ['first', 'last', 'email', 'subject', 'message'] },
  reservation: { label: 'Table reservation',   tab: 'Reservations', required: ['date', 'time', 'guests', 'name', 'phone', 'email'] },
  event:       { label: 'Event reservation',   tab: 'Events',       required: ['event', 'date', 'time', 'guests', 'name', 'phone', 'email'] },
  banquet:     { label: 'Banquet inquiry',     tab: 'Banquets',     required: ['date', 'time', 'guests', 'name', 'phone', 'email'] },
};
const FIELD_ORDER = ['first', 'last', 'event', 'date', 'time', 'guests', 'name', 'phone', 'email', 'subject', 'message'];
const LABELS = { first: 'First name', last: 'Last name', event: 'Event', date: 'Date', time: 'Time', guests: 'Guests', name: 'Guest name', phone: 'Phone', email: 'Email', subject: 'Subject', message: 'Message' };
const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const clean = v => String(v == null ? '' : v).replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F]/g, '').trim().slice(0, 3000);

async function sendMail(form, d, subject) {
  const to = (process.env.MAIL_TO || '').split(',').map(s => s.trim()).filter(Boolean);
  if (!to.length) throw new Error('MAIL_TO missing');
  const from = process.env.MAIL_FROM || process.env.SMTP_USER || 'Cyrus Website <onboarding@resend.dev>';
  const rows = FIELD_ORDER.filter(k => d[k]);
  const text = `${form.label}\n\n` + rows.map(k => `${LABELS[k]}: ${d[k]}`).join('\n');
  const html = `<div style="font-family:Arial,sans-serif;max-width:560px"><h2 style="margin:0 0 12px;color:#201713">${esc(form.label)}</h2>` +
    `<table style="border-collapse:collapse;width:100%">` +
    rows.map(k => `<tr><td style="padding:8px 12px;border:1px solid #eee;background:#faf6ee;width:150px"><b>${esc(LABELS[k])}</b></td><td style="padding:8px 12px;border:1px solid #eee">${esc(d[k]).replace(/\n/g, '<br>')}</td></tr>`).join('') +
    `</table><p style="color:#888;font-size:12px">Sent from the Cyrus Steakhouse website</p></div>`;

  if (process.env.SMTP_HOST) {                       // Gmail / Outlook / any SMTP
    const nodemailer = require('nodemailer');
    const port = Number(process.env.SMTP_PORT || 465);
    const t = nodemailer.createTransport({ host: process.env.SMTP_HOST, port, secure: port === 465, auth: { user: process.env.SMTP_USER, pass: process.env.SMTP_PASS } });
    await t.sendMail({ from, to, replyTo: d.email, subject, text, html });
    return;
  }
  if (process.env.RESEND_API_KEY) {                  // Resend (https://resend.com)
    const r = await fetch('https://api.resend.com/emails', {
      method: 'POST',
      headers: { Authorization: `Bearer ${process.env.RESEND_API_KEY}`, 'Content-Type': 'application/json' },
      body: JSON.stringify({ from, to, reply_to: d.email, subject, text, html }),
    });
    if (!r.ok) throw new Error('Resend ' + r.status + ' ' + (await r.text()).slice(0, 200));
    return;
  }
  throw new Error('No SMTP_HOST or RESEND_API_KEY');
}

async function sendSheet(type, form, d) {
  const r = await fetch(process.env.SHEET_WEBHOOK_URL, {
    method: 'POST',
    headers: { 'Content-Type': 'text/plain;charset=utf-8' },   // plain text avoids a CORS pre-flight on Apps Script
    body: JSON.stringify({ secret: process.env.SHEET_SECRET || '', type, tab: form.tab, fields: d }),
    redirect: 'follow',
  });
  const j = await r.json().catch(() => null);
  if (!r.ok || !j || !j.ok) throw new Error('Sheet ' + r.status + ' ' + (j && j.error ? j.error : ''));
}

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method !== 'POST') return res.status(405).json({ ok: false, error: 'method' });

  let body = req.body;
  if (typeof body === 'string') { try { body = JSON.parse(body); } catch (e) { body = {}; } }
  body = body || {};

  if (body.website) return res.status(200).json({ ok: true });          // honeypot — bots fill this hidden field

  const type = clean(body.type);
  const form = FORMS[type];
  if (!form) return res.status(400).json({ ok: false, error: 'unknown form' });

  const d = {};
  FIELD_ORDER.forEach(k => { if (body[k] != null && body[k] !== '') d[k] = clean(body[k]); });
  const missing = form.required.filter(k => !d[k]);
  if (missing.length || !EMAIL_RE.test(d.email || '')) return res.status(400).json({ ok: false, error: 'invalid', missing });

  const who = d.name || `${d.first || ''} ${d.last || ''}`.trim();
  const subject = `[Cyrus Website] ${form.label} — ${who}${d.date ? ' — ' + d.date : ''}${d.event ? ' — ' + d.event : ''}`.slice(0, 200);

  const jobs = [];
  if (process.env.MAIL_TO && (process.env.SMTP_HOST || process.env.RESEND_API_KEY)) jobs.push(['mail', sendMail(form, d, subject)]);
  if (process.env.SHEET_WEBHOOK_URL) jobs.push(['sheet', sendSheet(type, form, d)]);
  if (!jobs.length) return res.status(503).json({ ok: false, error: 'not_configured' });

  const results = await Promise.allSettled(jobs.map(j => j[1]));
  const failed = results.map((r, i) => r.status === 'rejected' ? `${jobs[i][0]}: ${r.reason && r.reason.message}` : null).filter(Boolean);
  if (failed.length) console.error('Form delivery problem:', type, failed.join(' | '));
  if (failed.length === jobs.length) return res.status(502).json({ ok: false, error: 'delivery_failed' });
  return res.status(200).json({ ok: true });                              // at least one channel received it
};
