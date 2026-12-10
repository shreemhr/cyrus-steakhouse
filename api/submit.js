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


const BADGE = { contact: 'New message', reservation: 'New reservation', event: 'New event reservation', banquet: 'New banquet inquiry' };
const PHONE = '(918) 622-4000';

function buildEmail(type, form, d, rows, base) {
  const who = d.name || `${d.first || ''} ${d.last || ''}`.trim();
  const logo = `${base}/images/email-logo.png`;
  const key = ['date', 'time', 'guests'].filter(k => d[k]);
  const chips = key.length ? `<tr><td style="padding:0 32px 8px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border-collapse:separate;border-spacing:8px 0;margin:0 -8px"><tr>` +
    key.map(k => `<td align="center" style="background:#fff7e8;border:1px solid #f1d9ae;border-radius:8px;padding:14px 8px"><div style="font-size:10px;letter-spacing:2px;text-transform:uppercase;color:#b9822b;font-weight:bold">${k === 'guests' ? 'Guests' : LABELS[k]}</div><div style="font-size:${k === 'date' ? 14 : 18}px;font-weight:bold;color:#201713;margin-top:4px">${esc(d[k])}</div></td>`).join('') +
    `</tr></table></td></tr>` : '';
  const detail = rows.filter(k => !(key.includes(k)) && k !== 'message').map(k =>
    `<tr><td style="padding:11px 14px;border-bottom:1px solid #f0e8da;width:130px;font-size:11px;letter-spacing:1.5px;text-transform:uppercase;color:#b9822b;font-weight:bold;vertical-align:top">${esc(LABELS[k])}</td>` +
    `<td style="padding:11px 14px;border-bottom:1px solid #f0e8da;font-size:15px;color:#201713;vertical-align:top">${k === 'email' ? `<a href="mailto:${esc(d[k])}" style="color:#201713">${esc(d[k])}</a>` : k === 'phone' ? `<a href="tel:${esc(d[k].replace(/[^\d+]/g, ''))}" style="color:#201713">${esc(d[k])}</a>` : esc(d[k])}</td></tr>`).join('');
  const msg = d.message ? `<tr><td style="padding:18px 32px 0"><div style="font-size:11px;letter-spacing:2px;text-transform:uppercase;color:#b9822b;font-weight:bold;margin-bottom:8px">Message</div>` +
    `<div style="background:#faf6ee;border-left:3px solid #ffc477;border-radius:4px;padding:14px 16px;font-size:15px;line-height:1.65;color:#201713">${esc(d.message).replace(/\n/g, '<br>')}</div></td></tr>` : '';
  const replySubject = encodeURIComponent('Re: ' + (d.subject || form.label) + ' — Cyrus Steakhouse');
  return `<!DOCTYPE html><html><body style="margin:0;padding:0;background:#efe9de">
<div style="display:none;max-height:0;overflow:hidden;opacity:0">${esc(form.label)} from ${esc(who)}${d.date ? ' for ' + esc(d.date) : ''}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#efe9de"><tr><td align="center" style="padding:28px 12px">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" style="width:100%;max-width:600px;background:#ffffff;border-radius:12px;overflow:hidden;font-family:Arial,Helvetica,sans-serif;box-shadow:0 8px 30px rgba(32,23,19,.12)">
  <tr><td align="center" style="background:#120e0b;padding:30px 20px 24px;border-bottom:4px solid #ffc477">
    <img src="${logo}" width="170" alt="Cyrus Steakhouse &amp; Bar" style="display:block;border:0;height:auto;max-width:170px">
  </td></tr>
  <tr><td align="center" style="padding:30px 32px 6px">
    <span style="display:inline-block;background:#ffc477;color:#201713;font-size:11px;font-weight:bold;letter-spacing:2px;text-transform:uppercase;padding:7px 16px;border-radius:20px">${esc(BADGE[type])}</span>
    <h1 style="margin:16px 0 4px;font-size:26px;line-height:1.25;color:#201713">${esc(who)}</h1>
    <p style="margin:0 0 22px;font-size:14px;color:#7a6f64">${d.event ? esc(d.event) : d.subject ? esc(d.subject) : esc(form.label)}</p>
  </td></tr>
  ${chips}
  <tr><td style="padding:14px 32px 0"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border-top:1px solid #f0e8da">${detail}</table></td></tr>
  ${msg}
  <tr><td align="center" style="padding:30px 32px 34px">
    <a href="mailto:${esc(d.email)}?subject=${replySubject}" style="display:inline-block;background:#201713;color:#ffc477;text-decoration:none;font-weight:bold;font-size:13px;letter-spacing:1.5px;text-transform:uppercase;padding:14px 28px;border-radius:6px">Reply to ${esc((d.first || d.name || 'guest').split(' ')[0])}</a>
    ${d.phone ? `&nbsp;<a href="tel:${esc(d.phone.replace(/[^\d+]/g, ''))}" style="display:inline-block;border:2px solid #201713;color:#201713;text-decoration:none;font-weight:bold;font-size:13px;letter-spacing:1.5px;text-transform:uppercase;padding:12px 24px;border-radius:6px">Call</a>` : ''}
  </td></tr>
  <tr><td align="center" style="background:#120e0b;padding:22px 20px;margin-top:20px">
    <div style="color:#ffc477;font-size:12px;letter-spacing:2px;text-transform:uppercase;font-weight:bold">Cyrus Steakhouse &amp; Bar</div>
    <div style="color:#bdb2a5;font-size:12px;line-height:1.7;margin-top:6px">3332 South 79th East Avenue, Tulsa, OK 74145<br>${PHONE} Ext. 7143</div>
    <div style="color:#7d7367;font-size:11px;margin-top:10px">Sent automatically from your website contact system</div>
  </td></tr>
</table></td></tr></table></body></html>`;
}

async function sendMail(type, form, d, subject, base) {
  const to = (process.env.MAIL_TO || '').split(',').map(s => s.trim()).filter(Boolean);
  if (!to.length) throw new Error('MAIL_TO missing');
  const from = process.env.MAIL_FROM || process.env.SMTP_USER || 'Cyrus Website <onboarding@resend.dev>';
  const rows = FIELD_ORDER.filter(k => d[k]);
  const text = `${form.label}\n\n` + rows.map(k => `${LABELS[k]}: ${d[k]}`).join('\n');
  const html = buildEmail(type, form, d, rows, base);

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

  const base = (process.env.SITE_URL || `https://${req.headers['x-forwarded-host'] || req.headers.host || 'cyrus-steakhouse.vercel.app'}`).replace(/\/$/, '');
  const jobs = [];
  if (process.env.MAIL_TO && (process.env.SMTP_HOST || process.env.RESEND_API_KEY)) jobs.push(['mail', sendMail(type, form, d, subject, base)]);
  if (process.env.SHEET_WEBHOOK_URL) jobs.push(['sheet', sendSheet(type, form, d)]);
  if (!jobs.length) return res.status(503).json({ ok: false, error: 'not_configured' });

  const results = await Promise.allSettled(jobs.map(j => j[1]));
  const failed = results.map((r, i) => r.status === 'rejected' ? `${jobs[i][0]}: ${r.reason && r.reason.message}` : null).filter(Boolean);
  if (failed.length) console.error('Form delivery problem:', type, failed.join(' | '));
  if (failed.length === jobs.length) return res.status(502).json({ ok: false, error: 'delivery_failed' });
  return res.status(200).json({ ok: true });                              // at least one channel received it
};

module.exports.buildEmail = buildEmail;
