// POST /api/waitlist {name, contact, source?} -> ftm_kompot_waitlist (Supabase REST, service role)
import { notifyTelegram } from './_telegram.js';
export default async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).json({ ok: false, error: 'Method not allowed' });
  let body = req.body || {};
  if (typeof body === 'string') { try { body = JSON.parse(body); } catch { body = {}; } }
  const name = typeof body.name === 'string' ? body.name.trim().slice(0, 200) : '';
  const contact = typeof body.contact === 'string' ? body.contact.trim().slice(0, 200) : '';
  const isEmail = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(contact);
  const isPhone = contact.replace(/\D/g, '').length >= 7;
  if (!name) return res.status(400).json({ ok: false, error: 'Please enter your name.' });
  if (!isEmail && !isPhone) return res.status(400).json({ ok: false, error: 'Please enter a valid email or phone.' });
  const source = typeof body.source === 'string' ? body.source.slice(0, 40) : '';
  if (typeof body.website === 'string' && body.website) return res.status(200).json({ ok: true });
  const isLoc = source.startsWith('loc');
  const club = isLoc ? 'Жизнь на камеру' : 'Kompot Club';
  const url = process.env.SUPABASE_URL, key = process.env.SUPABASE_SERVICE_ROLE_KEY;
  if (!url || !key) return res.status(500).json({ ok: false, error: 'Server is not configured yet.' });
  const r = await fetch(`${url}/rest/v1/ftm_kompot_waitlist`, {
    method: 'POST',
    headers: { apikey: key, Authorization: `Bearer ${key}`, 'Content-Type': 'application/json', Prefer: 'return=minimal' },
    body: JSON.stringify({ name: isLoc ? `[Life on Camera ${source.slice(4).toUpperCase()}] ${name}` : name, contact }),
  });
  if (!r.ok) return res.status(502).json({ ok: false, error: 'Could not save — please try again.' });
  const tg = isLoc && process.env.LOC_TELEGRAM_BOT_TOKEN && process.env.LOC_TELEGRAM_CHAT_ID
    ? { token: process.env.LOC_TELEGRAM_BOT_TOKEN, chatId: process.env.LOC_TELEGRAM_CHAT_ID } : {};
  await notifyTelegram(`Новая заявка ${club} (fulltimemasha.com)${source ? ' · ' + source : ''}\n\nИмя: ${name}\nКонтакт: ${contact}`, tg);
  return res.status(200).json({ ok: true });
}
