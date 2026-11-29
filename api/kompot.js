// POST /api/kompot {form fields} -> kompot_applications (Supabase REST, service role)
import { notifyTelegram } from './_telegram.js';

const str = (v, max = 2000) => (typeof v === 'string' ? v.trim().slice(0, max) : '');
const arr = (v) => (Array.isArray(v) ? v.filter((x) => typeof x === 'string').map((x) => x.trim().slice(0, 200)).slice(0, 20) : []);

export default async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).json({ ok: false, error: 'Метод не поддерживается' });
  let body = req.body || {};
  if (typeof body === 'string') { try { body = JSON.parse(body); } catch { body = {}; } }

  // Honeypot: bots fill the hidden `website` field — pretend success, save nothing.
  if (str(body.website, 200)) return res.status(200).json({ ok: true });

  const data = {
    name: str(body.name, 200),
    age: str(body.age, 50),
    city: str(body.city, 100),
    time_in_us: str(body.time_in_us, 100),
    instagram: str(body.instagram, 300),
    contact: str(body.contact, 300),
    occupation: str(body.occupation, 1000),
    about: str(body.about, 3000),
    closer: arr(body.closer),
    proud: str(body.proud, 3000),
    frequency: str(body.frequency, 100),
    source: str(body.source, 100),
    bring_text: str(body.bring_text, 3000),
    bring_pills: arr(body.bring_pills),
    consent: body.consent === true,
    utm_source: str(body.utm_source, 200),
    utm_medium: str(body.utm_medium, 200),
    utm_campaign: str(body.utm_campaign, 200),
  };

  const required = ['name', 'age', 'city', 'time_in_us', 'instagram', 'contact', 'occupation', 'about', 'frequency', 'source'];
  const missing = required.filter((k) => !data[k]);
  if (missing.length || !data.consent) {
    return res.status(400).json({ ok: false, error: 'Заполни, пожалуйста, все обязательные поля и отметь согласие с правилами клуба.' });
  }

  const url = process.env.SUPABASE_URL, key = process.env.SUPABASE_SERVICE_ROLE_KEY;
  if (!url || !key) return res.status(500).json({ ok: false, error: 'Сервер ещё не настроен — попробуй позже.' });
  const r = await fetch(`${url}/rest/v1/kompot_applications`, {
    method: 'POST',
    headers: { apikey: key, Authorization: `Bearer ${key}`, 'Content-Type': 'application/json', Prefer: 'return=minimal' },
    body: JSON.stringify(data),
  });
  if (!r.ok) return res.status(502).json({ ok: false, error: 'Не получилось отправить анкету — попробуй ещё раз.' });

  const lines = [
    'Новая анкета Компот клуба (fulltimemasha.com/kompot)',
    '',
    `Имя: ${data.name}`,
    `Возраст: ${data.age}`,
    `Где живёт: ${data.city}`,
    `Как давно в США: ${data.time_in_us}`,
    `Инстаграм: ${data.instagram}`,
    `Как связаться: ${data.contact}`,
    `Чем занимается: ${data.occupation}`,
    `Расскажи о себе: ${data.about}`,
  ];
  if (data.closer.length) lines.push(`Что тебе ближе: ${data.closer.join(', ')}`);
  if (data.proud) lines.push(`Чем гордится: ${data.proud}`);
  lines.push(`Как часто планирует приходить: ${data.frequency}`);
  lines.push(`Как узнала о клубе: ${data.source}`);
  if (data.bring_text) lines.push(`Хочет принести в клуб: ${data.bring_text}`);
  if (data.bring_pills.length) lines.push(`Принести в клуб (варианты): ${data.bring_pills.join(', ')}`);
  lines.push(`Согласие 18+ и правила: ${data.consent ? 'да' : 'нет'}`);
  const utm = [data.utm_source, data.utm_medium, data.utm_campaign].filter(Boolean).join(' / ');
  if (utm) lines.push(`UTM: ${utm}`);
  await notifyTelegram(lines.join('\n'));
  return res.status(200).json({ ok: true });
}
