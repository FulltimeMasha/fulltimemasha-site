// POST /api/legacy {name, email, family, package, message} -> Telegram + backup row in ftm_kompot_waitlist
import { notifyTelegram } from './_telegram.js';
const s = (v, n) => (typeof v === 'string' ? v.trim().slice(0, n) : '');
export default async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).json({ ok: false, error: 'Method not allowed' });
  let b = req.body || {};
  if (typeof b === 'string') { try { b = JSON.parse(b); } catch { b = {}; } }
  if (s(b.website, 100)) return res.status(200).json({ ok: true });
  const name = s(b.name, 200), email = s(b.email, 200), family = s(b.family, 200), pkg = s(b.package, 600), message = s(b.message, 3000);
  if (!name) return res.status(400).json({ ok: false, error: 'Please enter your name.' });
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return res.status(400).json({ ok: false, error: 'Please enter a valid email.' });
  const url = process.env.SUPABASE_URL, key = process.env.SUPABASE_SERVICE_ROLE_KEY;
  let saved = false;
  if (url && key) {
    try {
      const r = await fetch(`${url}/rest/v1/ftm_kompot_waitlist`, {
        method: 'POST',
        headers: { apikey: key, Authorization: `Bearer ${key}`, 'Content-Type': 'application/json', Prefer: 'return=minimal' },
        body: JSON.stringify({ name: `[Legacy] ${name}`.slice(0, 200), contact: email }),
      });
      saved = r.ok;
    } catch (e) { saved = false; }
  }
  await notifyTelegram(`Новая заявка The Legacy Project (fulltimemasha.com/legacy)\n\nИмя: ${name}\nEmail: ${email}\nФамилия семьи: ${family || '—'}\nПакет: ${pkg || '—'}\n\n${message || ''}`);
  if (!saved && !(process.env.TELEGRAM_BOT_TOKEN && process.env.TELEGRAM_CHAT_ID)) return res.status(500).json({ ok: false, error: 'Could not send. Please email fulltimemasha@gmail.com.' });
  return res.status(200).json({ ok: true });
}
