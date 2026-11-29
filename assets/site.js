// FulltimeMasha — shared form handling
const LANG = (document.documentElement.lang || 'en').slice(0, 2);
const MSG = {
  en: { joining: 'Joining…', joined: 'You’re on the list! I’ll write to you first when Kompot Club opens. 💛', sending: 'Sending…', sent: 'Done! You’ll be the first to get the media kit. 💛', error: 'Something went wrong — please try again.' },
  ru: { joining: 'Добавляю…', joined: 'Ты в списке! Я напишу тебе первой, когда Kompot Club откроется. 💛', sending: 'Отправляю…', sent: 'Готово! Ты первой получишь медиакит. 💛', error: 'Что-то пошло не так — попробуй ещё раз.' },
  it: { joining: 'Ti aggiungo…', joined: 'Sei in lista! Ti scriverò per prima quando Kompot Club aprirà. 💛', sending: 'Invio…', sent: 'Fatto! Riceverai il media kit per prima. 💛', error: 'Qualcosa è andato storto — riprova.' },
};
const T = MSG[LANG] || MSG.en;
async function postJSON(url, data) {
  const r = await fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) });
  const j = await r.json().catch(() => ({}));
  if (!r.ok || !j.ok) throw new Error(j.error || T.error);
  return j;
}
document.addEventListener('DOMContentLoaded', () => {
  // Kompot waitlist: reveal form
  const reveal = document.getElementById('wl-open');
  const wform = document.getElementById('wl-form');
  if (reveal && wform) reveal.addEventListener('click', () => { wform.style.display='flex'; reveal.style.display='none'; const i = wform.querySelector('input'); if (i) i.focus(); });
  if (wform) wform.addEventListener('submit', async (e) => {
    e.preventDefault();
    const msg = wform.querySelector('.form-msg'); const btn = wform.querySelector('button[type=submit]');
    const name = wform.querySelector('[name=name]').value.trim();
    const contact = wform.querySelector('[name=contact]').value.trim();
    btn.disabled = true; msg.textContent = T.joining; msg.className = 'form-msg';
    try { await postJSON('/api/waitlist', { name, contact, source: 'kompot' }); wform.innerHTML = '<p class="form-msg ok">' + T.joined + '</p>'; }
    catch (err) { msg.textContent = err.message; msg.classList.add('err'); btn.disabled = false; }
  });
  // Media kit form
  const mform = document.getElementById('mediakit-form');
  if (mform) mform.addEventListener('submit', async (e) => {
    e.preventDefault();
    const msg = document.getElementById('mediakit-msg'); const btn = mform.querySelector('button[type=submit]');
    const email = mform.querySelector('[name=email]').value.trim();
    btn.disabled = true; if (msg) { msg.textContent = T.sending; msg.className = 'form-msg'; }
    try { await postJSON('/api/mediakit', { email }); if (msg) msg.textContent = ''; mform.innerHTML = '<p class="form-msg ok" style="color:#2e7d32">' + T.sent + '</p>'; }
    catch (err) { if (msg) { msg.textContent = err.message; msg.classList.add('err'); } btn.disabled = false; }
  });
});
