import { rand, sha, same, code, cleanCode } from './util.js';
import { ready, startOrder, finish, notice } from './paypal.js';
import * as oauth from './oauth.js';
export { Store } from './store.js';

const TERMS = '2026-12-27'; // change together with the date in public/terms.html
const PAGES = new Set(['/', '/join', '/login', '/pay', '/account', '/reset', '/terms', '/privacy', '/accessibility', '/cancel', '/contact', '/admin']);
const FILES = /^\/(?:site\.(?:css|js)|cover\.jpg|(?:img|fonts)\/[a-z0-9-]+\.(?:jpg|svg|woff2))$/;
const LESSON = /^\/app\/(?:(?:packs|lang)\/[a-z]+\.js)?$/;
const CSP = "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; media-src 'self' data:; font-src 'self' data:; connect-src 'self'; object-src 'none'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'";
const SAFE = { 'content-security-policy': CSP, 'x-content-type-options': 'nosniff', 'referrer-policy': 'same-origin', 'strict-transport-security': 'max-age=31536000', 'cross-origin-resource-policy': 'same-origin' };

const json = (d, status = 200, h = {}) => new Response(JSON.stringify(d), { status, headers: { ...SAFE, 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store', ...h } });
const go = (to, cookies = []) => { const h = new Headers({ ...SAFE, location: to, 'cache-control': 'no-store' }); cookies.forEach(c => h.append('set-cookie', c)); return new Response(null, { status: 303, headers: h }); };
const set = (k, v, age) => `__Host-${k}=${v}; Path=/; Secure; HttpOnly; SameSite=Lax; Max-Age=${age}`;
const cookies = r => Object.fromEntries((r.headers.get('cookie') || '').split(/;\s*/).map(c => { const i = c.indexOf('='); return [c.slice(0, i), c.slice(i + 1)]; }));
const cleanName = s => String(s || '').normalize('NFC').trim().toLowerCase();
const NAME = /^[a-z0-9א-ת\u0621-\u064aа-яё][a-z0-9א-ת\u0621-\u064aа-яё._-]{2,19}$/, KEY = /^[A-Za-z0-9_-]{43}$/;

// browsers keep a copy but always ask whether it changed, so a page never runs with files of an older version
async function asset(env, url, path, cache, req) {
  const tag = req.headers.get('if-none-match'), r = await env.ASSETS.fetch(new Request(url.origin + path, { headers: tag ? { 'if-none-match': tag } : {} })), h = new Headers(r.headers);
  for (const k in SAFE) h.set(k, SAFE[k]);
  h.set('cache-control', cache); return new Response(r.body, { status: r.status, headers: h });
}

export default {
  async fetch(req, env, ctx) {
    const url = new URL(req.url), path = url.pathname, get = req.method === 'GET' || req.method === 'HEAD';
    try {
      if (get && PAGES.has(path)) return await asset(env, url, path, 'no-cache', req);
      if (get && FILES.test(path)) return await asset(env, url, path, /^\/site\./.test(path) ? 'no-cache' : 'public, max-age=3600', req);
      if (path === '/app') return go('/app/');
      if (path.startsWith('/app/') || path.startsWith('/api/')) return await inside(req, env, url, path, get);
      return new Response('לא נמצא', { status: 404, headers: { ...SAFE, 'content-type': 'text/plain; charset=utf-8' } });
    } catch (e) { console.error(path, e?.message); return path.startsWith('/api/') && !get ? json({ error: 'server' }, 502) : go('/?e=server'); }
  },
};

async function inside(req, env, url, path, get) {
  const store = env.STORE.get(env.STORE.idFromName('main')), ck = cookies(req), ip = await sha('ip' + (req.headers.get('cf-connecting-ip') || '')), max = +env.MAX_DEVICES || 3;
  const tok = ck['__Host-s'] ? await sha(ck['__Host-s']) : null, me = tok ? await store.who(tok) : null;
  const dev = /^[\w-]{20,40}$/.test(ck['__Host-d'] || '') ? ck['__Host-d'] : rand(18), devH = await sha(dev), devC = set('d', dev, 34e6);
  const open = async uid => { const s = rand(32), r = await store.open(uid, await sha(s), devH, max); return { ...r, cookies: [set('s', s, 5184000), devC] }; };
  const withC = (d, cs) => { const r = json(d); cs.forEach(c => r.headers.append('set-cookie', c)); return r; };

  // ---- the lesson itself: only a signed-in account that paid ----
  if (path.startsWith('/app/')) {
    if (!get) return json({ error: 'method' }, 405);
    if (!me) return path === '/app/' ? go('/login') : json({ error: 'login' }, 401);
    if (!me.paid) return path === '/app/' ? go('/pay') : json({ error: 'pay' }, 402);
    if (path === '/app/me.js') return new Response('window.ACCT=' + JSON.stringify({ id: me.id, user: me.name || '', st: JSON.parse(await store.load(me.id) || 'null') }).replace(/[<\u2028\u2029]/g, c => '\\u' + c.charCodeAt(0).toString(16).padStart(4, '0')), { headers: { ...SAFE, 'content-type': 'text/javascript; charset=utf-8', 'cache-control': 'private, no-store' } });
    if (!LESSON.test(path)) return json({ error: 'none' }, 404);
    return asset(env, url, path, path === '/app/' ? 'private, no-store' : 'private, no-cache', req);
  }

  // ---- places the browser comes back to from PayPal, Google and Microsoft ----
  if (get) {
    if (path === '/api/me') return json(me ? { name: me.name, paid: !!me.paid, rec: !!me.rec, pw: !!me.pw, idents: me.idents, deal: me.paid ? await store.deal(me.id) : null } : {});
    if (path === '/api/info') return json({ price: +env.PRICE, cur: env.CURRENCY, open: ready(env), test: env.PAYPAL_ENV !== 'live', google: oauth.has(env, 'google'), microsoft: oauth.has(env, 'microsoft'), devices: max, owner: env.OWNER_NAME || '', ownerId: env.OWNER_ID || '', address: env.OWNER_ADDRESS || '', contact: env.OWNER_CONTACT || '' });
    if (path === '/api/paid') {
      const o = await store.getOrder(url.searchParams.get('token') || ''); if (!o) return go('/pay?e=failed');
      const r = await finish(env, store, o), mine = me?.id === o.uid;
      if (r === 'paid' || (r === 'gone' && mine && me.paid)) { if (mine) await store.seat(me.id, devH, max); return go(mine ? '/account?new=1' : '/login?e=paid', [devC]); }
      return go('/pay?e=' + (r === 'pending' ? 'pending' : 'failed'));
    }
    const m = /^\/api\/oauth\/(google|microsoft)\/(start|back)$/.exec(path);
    if (m && oauth.has(env, m[1])) {
      if (!await store.hit('oauth' + ip, 40, 36e5)) return go('/login?e=slow');
      if (m[2] === 'start') { const s = await oauth.start(env, m[1], url.origin, url.searchParams.get('link') && me?.paid ? 'link' : 'in'); return go(s.go, [set('o', s.cookie, 600)]); }
      const b = await oauth.back(env, m[1], url.origin, url.searchParams, ck['__Host-o']), off = set('o', '', 0);
      if (!b) return go('/login?e=oauth', [off]);
      const id = `${m[1]}:${await sha(b.ident)}`;
      if (b.mode === 'link') { if (!me?.paid) return go('/login', [off]); const r = await store.link(id, me.id); return go('/account?e=' + (r.error || 'linked'), [off]); }
      const u = await store.ident(id, rand(16)), r = await open(u.uid);
      return r.error ? go('/login?e=' + r.error, [off, devC]) : go(r.paid ? '/app/' : '/pay', [off, ...r.cookies]);
    }
    return json({ error: 'none' }, 404);
  }

  // ---- everything below changes something ----
  if (path === '/api/paypal' && req.method === 'POST') { const t = await req.text(); if (t.length < 1e5 && ready(env)) { let ev; try { ev = JSON.parse(t); } catch { return json({ error: 'bad' }, 400); } await notice(env, store, ev); } return json({ ok: 1 }); }
  if (req.headers.get('origin') !== url.origin || !(req.headers.get('content-type') || '').startsWith('application/json')) return json({ error: 'origin' }, 403);
  const raw = await req.text(); if (raw.length > 3e5) return json({ error: 'big' }, 413);
  let b; try { b = JSON.parse(raw); } catch { return json({ error: 'bad' }, 400); } if (!b || typeof b !== 'object') return json({ error: 'bad' }, 400);

  if (path === '/api/progress') {
    if (!me?.paid) return json({ error: 'login' }, 401);
    if (Array.isArray(b) || !b.w || typeof b.w !== 'object') return json({ error: 'bad' }, 400);
    await store.keep(me.id, raw); return json({ ok: 1 });
  }
  if (path === '/api/logout') { if (tok) await store.close(tok); return withC({ ok: 1 }, [set('s', '', 0)]); }

  if (path === '/api/join') {
    const name = cleanName(b.name); if (!NAME.test(name) || !KEY.test(b.key || '')) return json({ error: 'name' }, 400);
    if (!await store.hit('join' + ip, 15, 36e5)) return json({ error: 'slow' }, 429);
    const id = rand(16), salt = rand(16), r = await store.join({ id, name, salt, pass: await sha(salt + b.key) });
    if (r.error) return json(r, 409);
    return withC({ ok: 1, go: '/pay' }, (await open(id)).cookies);
  }
  if (path === '/api/login') {
    const name = cleanName(b.name), k = 'login' + ip + name;
    if (!await store.hit(k, 10, 9e5) || !await store.hit('login' + name, 100, 36e5)) return json({ error: 'slow' }, 429);
    const u = NAME.test(name) && KEY.test(b.key || '') ? await store.byName(name) : null;
    if (!u?.pass || await sha(u.salt + b.key) !== u.pass) return json({ error: 'wrong' }, 401);
    await store.unhit(k); const r = await open(u.id);
    return r.error ? json({ error: r.error }, 403) : withC({ ok: 1, go: r.paid ? '/app/' : '/pay' }, r.cookies);
  }
  if (path === '/api/reset') {
    const name = cleanName(b.name), k = 'reset' + ip;
    if (!await store.hit(k, 10, 36e5)) return json({ error: 'slow' }, 429);
    const u = NAME.test(name) && KEY.test(b.key || '') ? await store.byName(name) : null, salt = rand(16);
    if (!u?.rec || !await store.reset(u.id, await sha(u.rsalt + cleanCode(b.code)), salt, await sha(salt + b.key))) return json({ error: 'wrong' }, 401);
    return json({ ok: 1, go: '/login?e=reset' });
  }
  if (path === '/api/pay') {
    if (!me) return json({ error: 'login' }, 401); if (me.paid) return json({ ok: 1, go: '/app/' });
    // somebody who paid and closed the tab too early is let in here, without paying twice
    if (ready(env)) for (const o of await store.openOrders(me.id)) { const r = await finish(env, store, o); if (r === 'paid') { await store.seat(me.id, devH, max); return withC({ ok: 1, go: '/account?new=1' }, [devC]); } if (r === 'pending') return json({ error: 'pending' }, 409); }
    if (b.check) return json({ ok: 1 });
    if (!b.terms) return json({ error: 'terms' }, 400);
    await store.accept(me.id, TERMS);
    if (b.gift) {
      if (!await store.hit('gift' + ip, 10, 36e5)) return json({ error: 'slow' }, 429);
      if (!await store.redeem(cleanCode(b.gift), me.id)) return json({ error: 'gift' }, 400);
      await store.seat(me.id, devH, max); return withC({ ok: 1, go: '/account?new=1' }, [devC]);
    }
    if (!ready(env)) return json({ error: 'closed' }, 503);
    if (!await store.hit('pay' + ip, 20, 36e5)) return json({ error: 'slow' }, 429);
    const o = await startOrder(env, url.origin); await store.order(o.id, me.id, env.PRICE, env.CURRENCY); return json({ ok: 1, go: o.go });
  }
  if (path === '/api/msg') { // cancellation notices and other requests, handled in /admin
    const s = (v, n) => String(v ?? '').trim().slice(0, n), m = { kind: s(b.kind, 10), who: s(b.who, 80), reply: s(b.reply, 120), ref: s(b.ref, 80), text: s(b.text, 1500) };
    if (!['cancel', 'access', 'privacy', 'rights', 'other'].includes(m.kind) || !m.who || !m.reply || (m.kind === 'cancel' ? !m.ref : !m.text)) return json({ error: 'bad' }, 400);
    if (!await store.hit('msg' + ip, 6, 36e5)) return json({ error: 'slow' }, 429);
    const id = code(8); await store.message({ id, uid: me?.id || null, ...m }); return json({ ref: id });
  }
  if (path === '/api/recovery') { // shown once
    if (!me?.paid || !me.pw) return json({ error: 'login' }, 401);
    const c = code(12), s = rand(16); return await store.setRec(me.id, s, await sha(s + c)) ? json({ code: c }) : json({ error: 'shown' }, 409);
  }
  if (path === '/api/admin') {
    if (!await store.hit('admin' + ip, 60, 9e5)) return json({ error: 'slow' }, 429);
    if (!env.ADMIN_KEY || env.ADMIN_KEY.length < 12 || !await same(String(b.key || ''), env.ADMIN_KEY)) return json({ error: 'wrong' }, 401);
    if (b.act === 'gift') { const c = code(12); await store.admin('gift', c); return json({ code: c }); }
    if (b.act === 'recovery') { const c = code(12), s = rand(16); return await store.setRecAdmin(String(b.arg), s, await sha(s + c)) ? json({ code: c }) : json({ error: 'none' }, 404); }
    return json(await store.admin(String(b.act), b.arg == null ? null : String(b.arg)));
  }
  return json({ error: 'none' }, 404);
}
