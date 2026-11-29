// POST /api/mediakit {email} -> ftm_mediakit_requests (Supabase REST, service role, unique email)
import { notifyTelegram } from './_telegram.js';
export default async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).json({ ok: false, error: 'Method not allowed' });
  let body = req.body || {};
  if (typeof body === 'string') { try { body = JSON.parse(body); } catch { body = {}; } }
  const email = typeof body.email === 'string' ? body.email.trim().toLowerCase() : '';
  if (!email || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
    return res.status(400).json({ ok: false, error: 'Please enter a valid email.' });
  }
  const url = process.env.SUPABASE_URL, key = process.env.SUPABASE_SERVICE_ROLE_KEY;
  if (!url || !key) return res.status(500).json({ ok: false, error: 'Server is not configured yet.' });
  const r = await fetch(`${url}/rest/v1/ftm_mediakit_requests`, {
    method: 'POST',
    headers: { apikey: key, Authorization: `Bearer ${key}`, 'Content-Type': 'application/json', Prefer: 'resolution=ignore-duplicates,return=minimal' },
    body: JSON.stringify({ email }),
  });
  if (!r.ok) return res.status(502).json({ ok: false, error: 'Could not save — please try again.' });
  await notifyTelegram(`Запрос медиакита (fulltimemasha.com)\n\nEmail: ${email}`);
  return res.status(200).json({ ok: true });
}
