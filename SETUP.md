# Form setup — Email + Google Sheet

All 4 forms (Contact, Reservation, Event reservation, Banquet inquiry) post to **`/api/submit`** (Vercel serverless function, `api/submit.js`).
It forwards every submission to **Email** and/or a **Google Sheet** — turn on either one, or both, with Vercel environment variables.
After a successful submit the visitor is sent to that form's own thank-you page:

| Form | Thank-you page |
|---|---|
| Contact | `thank-you-contact.html` |
| Home reservation | `thank-you-reservation.html` |
| Event reservation | `thank-you-event.html` |
| Banquet inquiry | `thank-you-banquet.html` |

Vercel → your project → **Settings → Environment Variables**, add the ones you need, then **Redeploy**.

## Option 1 — Email

**A) Gmail / Outlook / any SMTP** (recommended)

| Name | Value |
|---|---|
| `MAIL_TO` | where forms are delivered, e.g. `reservations@yourdomain.com` (comma-separate for several) |
| `SMTP_HOST` | Gmail: `smtp.gmail.com` · Outlook: `smtp.office365.com` |
| `SMTP_PORT` | `465` (Gmail) · `587` (Outlook) |
| `SMTP_USER` | the sending mailbox, e.g. `yourname@gmail.com` |
| `SMTP_PASS` | Gmail needs an **App Password** (Google Account → Security → 2-Step Verification → App passwords) |
| `MAIL_FROM` | optional, e.g. `Cyrus Website <yourname@gmail.com>` |

**B) Resend** (https://resend.com) — instead of the SMTP lines set `RESEND_API_KEY`, `MAIL_TO`, and `MAIL_FROM` (must use a domain verified in Resend).

The guest's email is set as *Reply-To*, so you can just hit Reply.

## Option 2 — Google Sheet

1. Open your Google Sheet → **Extensions → Apps Script**, paste the contents of `apps-script/Code.gs`, and set `SECRET` to a long random text. Save.
2. **Deploy → New deployment → Web app** → Execute as **Me**, Who has access **Anyone** → Deploy → copy the **Web app URL**.
3. In Vercel add `SHEET_WEBHOOK_URL` (that URL) and `SHEET_SECRET` (same secret as in the script).

Each form gets its own tab — **Contact, Reservations, Events, Banquets** — created automatically with a header row. Times are saved in Central time.

## Notes
- With **both** options on, a submission counts as successful if at least one of them worked (failures are logged in Vercel → Logs).
- With neither configured, the API answers `not_configured` and the form shows the "something went wrong, please call us" message.
- Spam: a hidden honeypot field silently drops bots.
- On a plain static preview (no `/api`), the forms run in demo mode — nothing is sent, but you still land on the thank-you page.
