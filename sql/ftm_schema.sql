-- FulltimeMasha (fulltimemasha.com) — run once in Supabase SQL editor. Service-role only.
create table if not exists public.ftm_kompot_waitlist (
  id uuid primary key default gen_random_uuid(),
  name text not null,
  contact text not null,
  created_at timestamptz not null default now()
);
create table if not exists public.ftm_mediakit_requests (
  id uuid primary key default gen_random_uuid(),
  email text unique not null,
  created_at timestamptz not null default now()
);
alter table public.ftm_kompot_waitlist enable row level security;
alter table public.ftm_mediakit_requests enable row level security;
-- No public policies: access only via SUPABASE_SERVICE_ROLE_KEY from /api/* functions.

create table if not exists public.kompot_applications (
  id uuid primary key default gen_random_uuid(),
  created_at timestamptz not null default now(),
  status text not null default 'новая',
  notes text,
  name text,
  age text,
  city text,
  time_in_us text,
  instagram text,
  contact text,
  occupation text,
  about text,
  closer jsonb,
  proud text,
  frequency text,
  source text,
  bring_text text,
  bring_pills jsonb,
  consent boolean,
  utm_source text,
  utm_medium text,
  utm_campaign text
);
alter table public.kompot_applications enable row level security;
-- No public policies: access only via SUPABASE_SERVICE_ROLE_KEY from /api/* functions.
