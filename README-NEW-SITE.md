# FulltimeMasha — new site (variant A)

Built 2026-11-29, **not yet pushed/deployed**.

## Pages
- `/` — `index.html` — Home: hero, About, Projects (6 cards), Kompot Club (black, waitlist form), UGC teaser, Media kit teaser, footer.
- `/ugc` — `ugc/index.html` — UGC portfolio: hero, stats, Selected work (4 placeholders), What I Make, How It Works, Rates CTA (mailto).
- `/mediakit` — `mediakit/index.html` — stub: email capture form. Redirects: `/media-kit` and `/media_kit` → `/mediakit`.

Shared: `/assets/site.css`, `/assets/site.js` (root-relative). Fonts: Google Fonts (Instrument Serif, Inter Tight, Inter, Jost, Ms Madi). Photos are beige placeholders (`#E7DDC6`) with captions — replace with real photos.

Old subfolders (`branddeal/`, `steps/`, `step1/`, etc.) left on disk untouched; old CSS/JS (`main.css`, `css/`, `js/`) also left in place.

## Forms / backend
- Kompot waitlist: `POST /api/waitlist {name, contact, source:'kompot'}` → Supabase `ftm_kompot_waitlist`. Contact validated as email OR phone (≥7 digits).
- Media kit: `POST /api/mediakit {email}` → Supabase `ftm_mediakit_requests` (unique email, ignore-duplicates).
- Both send a best-effort Telegram notification; Telegram failure does not fail the request.
- SQL: run `sql/ftm_schema.sql` once in the Supabase SQL editor (creates both tables, RLS on, no public policies — service role only).

## Env vars needed in Vercel
- `SUPABASE_URL`
- `SUPABASE_SERVICE_ROLE_KEY` (new `sb_secret_...` key, not legacy)
- `TELEGRAM_BOT_TOKEN`
- `TELEGRAM_CHAT_ID`

## Next steps (Masha / parent agent)
1. Run the SQL, set env vars, push to `main` (Vercel deploys from git).
2. End-to-end test both forms on the live site (check Supabase rows + Telegram).
3. Send real photos to replace placeholders.
