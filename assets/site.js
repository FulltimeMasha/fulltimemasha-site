// FulltimeMasha — shared form handling
async function postJSON(url, data) {
  const r = await fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) });
  const j = await r.json().catch(() => ({}));
  if (!r.ok || !j.ok) throw new Error(j.error || 'Something went wrong — please try again.');
  return j;
}
document.addEventListener('DOMContentLoaded', () => {
  // Kompot waitlist: reveal form
  const reveal = document.getElementById('waitlist-reveal');
  const wform = document.getElementById('waitlist-form');
  if (reveal && wform) reveal.addEventListener('click', () => { wform.classList.remove('hidden'); reveal.classList.add('hidden'); const i = wform.querySelector('input'); if (i) i.focus(); });
  if (wform) wform.addEventListener('submit', async (e) => {
    e.preventDefault();
    const msg = wform.querySelector('.form-msg'); const btn = wform.querySelector('button[type=submit]');
    const name = wform.querySelector('[name=name]').value.trim();
    const contact = wform.querySelector('[name=contact]').value.trim();
    btn.disabled = true; msg.textContent = 'Joining…'; msg.className = 'form-msg';
    try { await postJSON('/api/waitlist', { name, contact, source: 'kompot' }); wform.innerHTML = '<p class="form-msg ok">You\u2019re on the list! I\u2019ll write to you first when Kompot Club opens. \uD83D\uDC9B</p>'; }
    catch (err) { msg.textContent = err.message; msg.classList.add('err'); btn.disabled = false; }
  });
  // Media kit form
  const mform = document.getElementById('mediakit-form');
  if (mform) mform.addEventListener('submit', async (e) => {
    e.preventDefault();
    const msg = document.getElementById('mediakit-msg'); const btn = mform.querySelector('button[type=submit]');
    const email = mform.querySelector('[name=email]').value.trim();
    btn.disabled = true; if (msg) { msg.textContent = 'Sending…'; msg.className = 'form-msg'; }
    try { await postJSON('/api/mediakit', { email }); if (msg) msg.textContent = ''; mform.innerHTML = '<p class="form-msg ok" style="color:#2e7d32">Done! You\u2019ll be the first to get the media kit. \uD83D\uDC9B</p>'; }
    catch (err) { if (msg) { msg.textContent = err.message; msg.classList.add('err'); } btn.disabled = false; }
  });
});
