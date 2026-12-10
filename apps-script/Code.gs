/**
 * Google Apps Script — saves every website form into this Google Sheet.
 * Each form type gets its own tab (Contact / Reservations / Events / Banquets), created automatically.
 *
 * SETUP (2 minutes)
 *  1. Open your Google Sheet → Extensions → Apps Script → paste this whole file → Save.
 *  2. Change SECRET below to any long random text (same text goes into Vercel as SHEET_SECRET).
 *  3. Deploy → New deployment → type "Web app" → Execute as: Me → Who has access: Anyone → Deploy → copy the Web app URL.
 *  4. In Vercel → Settings → Environment Variables add:  SHEET_WEBHOOK_URL = (that URL)   and   SHEET_SECRET = (your secret)
 *  If you change this script later: Deploy → Manage deployments → edit → New version.
 */
const SECRET = 'CHANGE-ME-to-a-long-random-text';

const COLUMNS = {
  Contact:      ['Received', 'First name', 'Last name', 'Email', 'Subject', 'Message'],
  Reservations: ['Received', 'Date', 'Time', 'Guests', 'Guest name', 'Phone', 'Email', 'Message'],
  Events:       ['Received', 'Event', 'Date', 'Time', 'Guests', 'Guest name', 'Phone', 'Email', 'Message'],
  Banquets:     ['Received', 'Event date', 'Time', 'Guests', 'Name', 'Phone', 'Email', 'Message'],
};
const KEYS = {
  Contact:      ['first', 'last', 'email', 'subject', 'message'],
  Reservations: ['date', 'time', 'guests', 'name', 'phone', 'email', 'message'],
  Events:       ['event', 'date', 'time', 'guests', 'name', 'phone', 'email', 'message'],
  Banquets:     ['date', 'time', 'guests', 'name', 'phone', 'email', 'message'],
};

function doPost(e) {
  try {
    const data = JSON.parse(e.postData.contents);
    if (data.secret !== SECRET) return out({ ok: false, error: 'bad secret' });
    const tab = COLUMNS[data.tab] ? data.tab : null;
    if (!tab) return out({ ok: false, error: 'unknown tab' });

    const ss = SpreadsheetApp.getActiveSpreadsheet();
    let sh = ss.getSheetByName(tab);
    if (!sh) {
      sh = ss.insertSheet(tab);
      sh.appendRow(COLUMNS[tab]);
      sh.getRange(1, 1, 1, COLUMNS[tab].length).setFontWeight('bold').setBackground('#ffc477');
      sh.setFrozenRows(1);
    }
    const f = data.fields || {};
    const stamp = Utilities.formatDate(new Date(), 'America/Chicago', 'yyyy-MM-dd HH:mm:ss');
    // leading apostrophe keeps phone numbers / dates as plain text (no auto-formatting)
    const row = [stamp].concat(KEYS[tab].map(k => (f[k] == null ? '' : "'" + String(f[k]))));
    sh.appendRow(row);
    return out({ ok: true });
  } catch (err) {
    return out({ ok: false, error: String(err) });
  }
}

function doGet() { return out({ ok: true, info: 'Cyrus forms endpoint is live' }); }
function out(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
