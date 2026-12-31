-- v204: đình làng, cả xóm góp chung. Anh Ares cho tạo 31/12/2026 ("Tạo đi").
-- Thêm bốn bảng mới và sáu hàm mới (game chỉ gọi được hai). Không sửa bảng cũ, không đụng vườn của ai.
-- Vườn TEST (mv2_is_test) nằm ở xóm 0, vườn thật ở xóm 1.

create table if not exists public.mv2_dinh (
  xom int primary key,
  st int not null default 1 check (st between 1 and 6),      -- chặng đang góp, 6 là đình xong
  st_tu timestamptz not null default now(),                  -- chặng này bắt đầu lúc nào (tính phần bà con trong truyện góp)
  xay_den timestamptz                                        -- thợ làm tới lúc nào, trống là đang gom
);
create table if not exists public.mv2_dinh_gop (
  id uuid primary key,                                       -- số riêng của lần góp: gửi lại không tính hai lần
  xom int not null references public.mv2_dinh(xom),
  farm uuid not null references public.mv2_farms(id) on delete cascade,
  st int not null,
  kind text not null check (kind in ('xu', 'mon')),
  n int not null check (n >= 0),
  at timestamptz not null default now()
);
create index if not exists mv2_dinh_gop_i on public.mv2_dinh_gop (xom, st, kind);
create index if not exists mv2_dinh_gop_f on public.mv2_dinh_gop (farm);
create table if not exists public.mv2_dinh_ten (             -- hai bảng: góp cây, tay câu cá quý
  xom int not null references public.mv2_dinh(xom),
  farm uuid not null references public.mv2_farms(id) on delete cascade,
  kind text not null check (kind in ('cay', 'ca')),
  k text not null,
  at timestamptz not null default now(),
  primary key (xom, farm, kind, k)
);
create table if not exists public.mv2_dinh_so (              -- số của năm chặng
  st int primary key, xu int not null, mon int not null, ngay int not null
);
insert into public.mv2_dinh_so values (1, 40000, 60, 1), (2, 60000, 80, 1), (3, 80000, 100, 2), (4, 110000, 120, 2), (5, 150000, 140, 3) on conflict (st) do nothing;
insert into public.mv2_dinh (xom) values (0), (1) on conflict (xom) do nothing;

alter table public.mv2_dinh enable row level security;
alter table public.mv2_dinh_gop enable row level security;
alter table public.mv2_dinh_ten enable row level security;
alter table public.mv2_dinh_so enable row level security;
revoke all on public.mv2_dinh, public.mv2_dinh_gop, public.mv2_dinh_ten, public.mv2_dinh_so from anon, authenticated;

-- bà con trong truyện góp 2% mỗi ngày (ngày tính theo giờ Việt Nam)
create or replace function public.mv2_dinh_npc(p_tu timestamptz, p_can int)
returns int language sql stable set search_path to 'public' as $$
  select floor(greatest(0, (now() at time zone 'Asia/Ho_Chi_Minh')::date - (p_tu at time zone 'Asia/Ho_Chi_Minh')::date) * 0.02 * p_can)::int
$$;

-- đủ hai phần thì thợ khởi công; tới ngày xong thì qua chặng sau
create or replace function public.mv2_dinh_toi(p_xom int)
returns public.mv2_dinh language plpgsql security definer set search_path to 'public' as $$
declare d mv2_dinh; s mv2_dinh_so; x bigint; m bigint;
begin
  select * into d from mv2_dinh where xom = p_xom for update;
  loop
    exit when d.st > 5;
    if d.xay_den is not null then
      exit when now() < d.xay_den;
      d.st := d.st + 1; d.st_tu := d.xay_den; d.xay_den := null; continue;
    end if;
    select * into s from mv2_dinh_so where st = d.st;
    select coalesce(sum(n) filter (where kind = 'xu'), 0), coalesce(sum(n) filter (where kind = 'mon'), 0) into x, m from mv2_dinh_gop where xom = p_xom and st = d.st;
    exit when x + mv2_dinh_npc(d.st_tu, s.xu) < s.xu or m + mv2_dinh_npc(d.st_tu, s.mon) < s.mon;
    d.xay_den := now() + make_interval(days => s.ngay);
  end loop;
  update mv2_dinh set st = d.st, st_tu = d.st_tu, xay_den = d.xay_den where xom = p_xom;
  return d;
end $$;

create or replace function public.mv2_dinh_ve(p_xom int, p_farm uuid)
returns json language plpgsql security definer set search_path to 'public' as $$
declare d mv2_dinh; s mv2_dinh_so; x int; m int; mx int; mm int;
begin
  d := mv2_dinh_toi(p_xom);
  select * into s from mv2_dinh_so where st = d.st;
  select coalesce(sum(n) filter (where kind = 'xu'), 0), coalesce(sum(n) filter (where kind = 'mon'), 0),
         coalesce(sum(n) filter (where kind = 'xu' and farm = p_farm), 0), coalesce(sum(n) filter (where kind = 'mon' and farm = p_farm), 0)
    into x, m, mx, mm from mv2_dinh_gop where xom = p_xom and st = d.st;
  return json_build_object(
    'st', d.st,
    'xuCan', coalesce(s.xu, 0), 'monCan', coalesce(s.mon, 0),
    'xu', case when d.xay_den is not null then s.xu else least(coalesce(s.xu, 0), x + coalesce(mv2_dinh_npc(d.st_tu, s.xu), 0)) end,
    'mon', case when d.xay_den is not null then s.mon else least(coalesce(s.mon, 0), m + coalesce(mv2_dinh_npc(d.st_tu, s.mon), 0)) end,
    'tran', json_build_object('xu', floor(coalesce(s.xu, 0) * 0.4)::int, 'mon', floor(coalesce(s.mon, 0) * 0.4)::int),
    'me', json_build_object('xu', mx, 'mon', mm),
    'xay', case when d.xay_den is null then 0 else greatest(1, extract(epoch from d.xay_den - now())::int) end,
    -- tên lấy từ sổ vườn lúc coi, nên đổi tên vườn thì bảng đổi theo; xếp theo ngày góp, không ghi số
    'ten', coalesce((select json_object_agg(t.st, t.l) from (
        select q.st, json_agg(q.g order by q.a) l from (
          select p.st, f.garden g, min(p.at) a from mv2_dinh_gop p join mv2_farms f on f.id = p.farm where p.xom = p_xom and p.n > 0 group by p.st, f.id, f.garden) q group by q.st) t), '{}'::json),
    'cay', coalesce((select json_object_agg(t.k, t.l) from (select e.k, json_agg(f.garden order by e.at) l from mv2_dinh_ten e join mv2_farms f on f.id = e.farm where e.xom = p_xom and e.kind = 'cay' group by e.k) t), '{}'::json),
    'ca', coalesce((select json_object_agg(t.k, t.l) from (select e.k, json_agg(f.garden order by e.at) l from mv2_dinh_ten e join mv2_farms f on f.id = e.farm where e.xom = p_xom and e.kind = 'ca' group by e.k) t), '{}'::json),
    'toi', coalesce((select json_agg(e.kind || ':' || e.k) from mv2_dinh_ten e where e.xom = p_xom and e.farm = p_farm), '[]'::json));
end $$;

create or replace function public.mv2_dinh_xom(p_farm uuid)
returns int language sql stable security definer set search_path to 'public' as $$
  select case when mv2_is_test(f.name, f.garden) then 0 else 1 end from mv2_farms f where f.id = p_farm
$$;

-- hai hàm game gọi
create or replace function public.mv2_dinh_xem(p_code text, p_secret text)
returns json language plpgsql security definer set search_path to 'public' as $$
declare v uuid := mv2_auth(p_code, p_secret);
begin
  if v is null then raise exception 'not allowed' using errcode = '42501'; end if;
  return mv2_dinh_ve(mv2_dinh_xom(v), v);
end $$;

create or replace function public.mv2_dinh_gop(p_code text, p_secret text, p_id uuid, p_kind text, p_n int default 0, p_k text default null)
returns json language plpgsql security definer set search_path to 'public' as $$
declare v uuid := mv2_auth(p_code, p_secret); xm int; d mv2_dinh; s mv2_dinh_so; cu mv2_dinh_gop; can int; tong int; toi int; r int := 0;
begin
  if v is null then raise exception 'not allowed' using errcode = '42501'; end if;
  if p_id is null then raise exception 'dinh: thieu so'; end if;
  xm := mv2_dinh_xom(v);
  d := mv2_dinh_toi(xm);                                     -- khoá dòng của xóm: hai nhà góp cùng lúc thì xếp hàng
  if p_kind in ('cay', 'ca') then
    if d.st < 2 then raise exception 'dinh: chua mo'; end if;
    if p_k is null or not (case p_kind when 'cay' then p_k = any (array['vusua', 'khevang', 'duahau', 'tretramdot', 'traucau', 'sodua']) else p_k = any (array['cadua', 'hu', 'rodauvang', 'locbong', 'caho']) end) then raise exception 'dinh: la'; end if;
    insert into mv2_dinh_ten (xom, farm, kind, k) values (xm, v, p_kind, p_k) on conflict do nothing;
    return json_build_object('n', 0, 'xem', mv2_dinh_ve(xm, v));
  end if;
  if p_kind is null or p_kind not in ('xu', 'mon') or coalesce(p_n, 0) <= 0 then raise exception 'dinh: la'; end if;
  select * into cu from mv2_dinh_gop where id = p_id;
  if found then
    if cu.farm <> v then raise exception 'dinh: la'; end if;
    return json_build_object('n', cu.n, 'xem', mv2_dinh_ve(xm, v));
  end if;
  if d.st <= 5 and d.xay_den is null then
    select * into s from mv2_dinh_so where st = d.st;
    can := case p_kind when 'xu' then s.xu else s.mon end;
    select coalesce(sum(n), 0), coalesce(sum(n) filter (where farm = v), 0) into tong, toi from mv2_dinh_gop where xom = xm and st = d.st and kind = p_kind;
    r := greatest(0, least(p_n, can - tong - mv2_dinh_npc(d.st_tu, can), floor(can * 0.4)::int - toi));
  end if;
  insert into mv2_dinh_gop (id, xom, farm, st, kind, n) values (p_id, xm, v, least(d.st, 5), p_kind, r);   -- ghi cả lần nhận 0 để gửi lại vẫn ra 0
  return json_build_object('n', r, 'xem', mv2_dinh_ve(xm, v));
end $$;

-- chỉ hai hàm này mở cho game, mấy hàm phụ đóng lại
revoke all on function public.mv2_dinh_npc(timestamptz, int), public.mv2_dinh_toi(int), public.mv2_dinh_ve(int, uuid), public.mv2_dinh_xom(uuid) from public, anon, authenticated;
revoke all on function public.mv2_dinh_xem(text, text), public.mv2_dinh_gop(text, text, uuid, text, int, text) from public;
grant execute on function public.mv2_dinh_xem(text, text), public.mv2_dinh_gop(text, text, uuid, text, int, text) to anon, authenticated;
