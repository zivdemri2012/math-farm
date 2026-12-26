// Runs the real worker on this machine, with a pretend PayPal and a pretend Google, and walks through it in a browser.
import http from 'node:http'; import { spawn } from 'node:child_process'; import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
const PORT = +process.env.PORT || 8790, FP = PORT + 1, O = `https://localhost:${PORT}`, SHOTS = process.env.SHOTS, ADMIN = 'test-admin-key-123';
const orders = {}, caps = {}, F = { amount: null, cap: 'COMPLETED', down: false, captures: 0 }, goog = {}; let seq = 0;
const srv = http.createServer(async (q, r) => {
  let b = ''; for await (const c of q) b += c; const u = new URL(q.url, 'http://x'), J = (d, s = 200) => { r.writeHead(s, { 'content-type': 'application/json' }); r.end(JSON.stringify(d)); };
  if (u.pathname === '/google') { const f = new URLSearchParams(b), g = goog[f.get('code')]; return g ? J({ id_token: 'x.' + Buffer.from(JSON.stringify(g)).toString('base64url') + '.x' }) : J({}, 400); }
  if (F.down) return J({}, 500);
  if (u.pathname === '/v1/oauth2/token') return J({ access_token: 't', expires_in: 3600 });
  let m;
  if (u.pathname === '/v2/checkout/orders') { const id = 'ORDER' + ++seq, d = JSON.parse(b); orders[id] = { id, status: 'CREATED', body: d, purchase_units: [{}] }; return J({ id, links: [{ rel: 'payer-action', href: `http://localhost:${FP}/approve?token=${id}` }] }, 201); }
  if (u.pathname === '/approve') { r.writeHead(200, { 'content-type': 'text/html' }); return r.end(`<h1>pretend PayPal</h1><a id=yes href="/yes?token=${u.searchParams.get('token')}">pay</a> <a id=no href="${O}/pay?e=cancel">cancel</a>`); }
  if (u.pathname === '/yes') { const id = u.searchParams.get('token'); orders[id].status = 'APPROVED'; if (F.stay) return J({}); r.writeHead(302, { location: `${O}/api/paid?token=${id}&PayerID=P` }); return r.end(); }
  if ((m = /^\/v2\/checkout\/orders\/(\w+)(\/capture)?$/.exec(u.pathname))) { const o = orders[m[1]]; if (!o) return J({}, 404);
    if (m[2]) { if (o.status !== 'APPROVED') return J({}, 422); F.captures++; const c = { id: 'CAP' + o.id, status: F.cap, amount: F.amount || o.body.purchase_units[0].amount }; caps[c.id] = c; o.status = 'COMPLETED'; o.purchase_units = [{ payments: { captures: [c] } }]; } return J(o); }
  if ((m = /^\/v2\/payments\/captures\/(\w+)$/.exec(u.pathname))) return caps[m[1]] ? J(caps[m[1]]) : J({}, 404);
  J({}, 404);
}).listen(FP);
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'mf-')), V = { PAYPAL_CLIENT_ID: 'a', PAYPAL_SECRET: 'b', PAYPAL_BASE: `http://localhost:${FP}`, ADMIN_KEY: ADMIN, GOOGLE_CLIENT_ID: 'gid', GOOGLE_SECRET: 'gs', GOOGLE_TOKEN_URL: `http://localhost:${FP}/google`, MAX_DEVICES: '3' };
const env = { ...process.env, WRANGLER_SEND_METRICS: 'false', NO_PROXY: 'localhost,127.0.0.1' };
let w, log = ''; const start = async () => { log = ''; w = spawn('npx', ['wrangler', 'dev', '--port', PORT, '--inspector-port', PORT + 2, '--local-protocol', 'https', '--persist-to', tmp, '--show-interactive-dev-session=false', ...Object.entries(V).flatMap(([k, v]) => ['--var', `${k}:${v}`])], { cwd: new URL('..', import.meta.url).pathname, env, detached: true }); w.stdout.on('data', d => log += d); w.stderr.on('data', d => log += d); for (let i = 0; !/Ready on/.test(log); i++) { if (i > 80) throw new Error('worker did not start'); await new Promise(r => setTimeout(r, 500)); } };
const stop = () => new Promise(r => { w.on('exit', r); try { process.kill(-w.pid) } catch { r() } });
let ok = 0, bad = 0; const t = (n, c, x = '') => { c ? ok++ : bad++; console.log(c ? 'ok  ' : 'FAIL', n, c ? '' : JSON.stringify(x)); };
const br = await chromium.launch();
try {
  await start();
  let ipn = 1; const errs = [];
  const ctx = async (o = {}) => { const c = await br.newContext({ ignoreHTTPSErrors: true, viewport: { width: 390, height: 800 }, locale: 'he-IL', ...o }); c.on('page', p => p.on('pageerror', e => errs.push(p.url() + ' ' + e.message))); return c; };
  const st = async (c, u) => (await c.request.get(O + u, { maxRedirects: 0 })), post = (c, u, d, h = {}) => c.request.post(O + '/api/' + u, { data: d, headers: { origin: O, ...h }, maxRedirects: 0 });
  const adm = (act, arg) => post(A, 'admin', { key: ADMIN, act, arg }).then(r => r.json());
  const shot = async (p, n) => SHOTS && p.screenshot({ path: `${SHOTS}/${n}.png` });
  const join = async (p, n, pw = 'sod-gadol-1') => { await p.goto(O + '/join'); await p.fill('#n', n); await p.fill('#p', pw); await p.fill('#p2', pw); await shot(p, 'join'); await p.click('form .go'); };
  const login = async (p, n, pw = 'sod-gadol-1') => { await p.goto(O + '/login'); await p.fill('#n', n); await p.fill('#p', pw); await p.click('form .go'); };
  const A = await ctx(), p = await A.newPage(), LOCK = ['/app/', '/app/index.html', '/app/packs/horse.js', '/app/lang/en.js', '/app/me.js', '/app//packs/horse.js', '/app/%70acks/horse.js', '/%61pp/index.html', '/App/', '//app/index.html', '/app/../app/packs/dog.js'];
  const leak = async c => { const o = []; for (const u of LOCK) { const r = await st(c, u), b = await r.text(); if (b.length > 5000 || (r.status() === 200)) o.push([u, r.status(), b.length]); } return o; };
  t('lesson is closed to strangers', !(await leak(A)).length, await leak(A));

  await p.goto(O + '/'); await shot(p, 'home'); t('home shows the price', (await p.textContent('.price')).includes('100'));
  t('no sideways scroll', await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  await join(p, 'סוסה7'); await p.waitForURL('**/pay'); await p.waitForFunction(() => document.querySelector('#who').textContent); await p.waitForTimeout(300); await shot(p, 'pay');
  t('lesson is closed before paying', !(await leak(A)).length, await leak(A)); t('progress is closed before paying', (await post(A, 'progress', { w: {} })).status() === 401);
  const pay = async p => { await p.check('#f .chk input'); await p.click('#go'); await p.waitForURL('**/approve**'); };
  await pay(p); const od = orders.ORDER1.body; t('order is 100 ILS', od.purchase_units[0].amount.value === '100.00' && od.purchase_units[0].amount.currency_code === 'ILS', od);
  await p.click('#no'); await p.waitForURL('**/pay?e=cancel'); await p.waitForTimeout(300); t('cancelled payment says so', /לא חויבתם/.test(await p.textContent('#say')));
  t('returning without approval opens nothing', (await st(A, '/api/paid?token=ORDER1')).headers().location === '/pay?e=failed' && (await st(A, '/app/')).status() === 303);
  await pay(p); await p.click('#yes'); await p.waitForURL('**/account?new=1'); await p.waitForSelector('#rec:not([hidden])'); await shot(p, 'account'); const rec = await p.textContent('#code');
  t('recovery code is shown', /^[A-Z2-9]{4}-[A-Z2-9]{4}-[A-Z2-9]{4}$/.test(rec), rec); await p.reload(); await p.waitForTimeout(500); t('recovery code is shown once', await p.isHidden('#rec'));
  const n1 = F.captures; await st(A, '/api/paid?token=ORDER2'); t('same order is not charged twice', F.captures === n1);

  // an update must reach people who were here before it
  for (const u of ['/site.js?v=5', '/app/packs/horse.js']) { const r1 = await st(A, u), e = r1.headers().etag, r2 = await A.request.get(O + u, { headers: { 'if-none-match': e || 'x' } }); t('files are checked for a newer version ' + u, /no-cache/.test(r1.headers()['cache-control']) && !!e && r2.status() === 304, [r1.headers(), r2.status()]); }
  // the lesson
  const csp = []; p.on('console', m => /Content Security|Refused/.test(m.text()) && csp.push(m.text()));
  await p.goto(O + '/app/'); await p.waitForSelector('#app *'); await p.waitForTimeout(1200); await shot(p, 'lesson');
  t('lesson opens after paying', (await p.title()).includes('חוות')); t('name is on the page', (await p.textContent('#prv')).includes('סוסה7'), await p.textContent('#prv'));
  t('packs and languages load', (await st(A, '/app/packs/horse.js')).status() === 200 && (await st(A, '/app/lang/ru.js')).status() === 200); t('page is not kept by caches', /no-store/.test((await st(A, '/app/')).headers()['cache-control'])); t('nothing blocked by the page policy', !csp.length, csp);

  // progress on a second device, one at a time
  const prog = { w: { horse: { u: {}, car: 41, own: {}, wear: {}, cake: 0, ck: {}, fed: {}, sel: 0 } }, an: 'horse', nm: '</script><b>', t: Date.now() + 1e4 };
  t('progress is saved', (await post(A, 'progress', prog)).ok()); t('wrong progress is refused', (await post(A, 'progress', [1])).status() === 400);
  const B = await ctx(), pb = await B.newPage(); await login(pb, 'סוסה7'); await pb.waitForURL('**/app/'); await pb.waitForTimeout(1200);
  t('progress follows the account', (await pb.waitForFunction(() => JSON.parse(localStorage.getItem('farm8:' + ACCT.id) || '{}').car)).toString() === '41'); t('a name cannot break the page', !(await (await st(B, '/app/me.js')).text()).includes('</script>'));
  t('first device is signed out', (await st(A, '/app/')).headers().location === '/login' && (await st(A, '/app/packs/horse.js')).status() === 401);
  await p.evaluate(() => document.dispatchEvent(new Event('visibilitychange'))); await p.waitForSelector('#lgd'); await shot(p, 'other-device'); t('first device is told why', /מכשיר אחר/.test(await p.textContent('#lgd')));
  const C = await ctx(), pc = await C.newPage(); await login(pc, 'סוסה7'); await pc.waitForURL('**/app/'); const D = await ctx(), pd = await D.newPage(); await login(pd, 'סוסה7'); await pd.waitForTimeout(2500); await shot(pd, 'fourth');
  t('fourth device is refused', /מספר המכשירים/.test(await pd.textContent('#say')) && (await st(D, '/app/')).status() === 303); t('refused device does not disturb', (await st(C, '/app/')).status() === 200);

  // passwords
  const E = await ctx(), pe = await E.newPage(); await join(pe, 'סוסה7'); await pe.waitForSelector('#say:not([hidden])'); t('taken name is refused', /תפוס/.test(await pe.textContent('#say')));
  await login(pe, 'סוסה7', 'not-it-123'); await pe.waitForSelector('#say:not([hidden])'); t('wrong password is refused', /לא נכונים/.test(await pe.textContent('#say')));
  await pc.goto(O + '/reset'); await pc.fill('#n', 'סוסה7'); await pc.fill('#c', rec.toLowerCase().replaceAll('-', ' ')); await pc.fill('#p', 'new-sod-22'); await pc.click('form .go'); await pc.waitForURL('**/login?e=reset');
  t('reset signs everyone out', (await st(C, '/app/')).status() === 303); await login(pc, 'סוסה7', 'new-sod-22'); await pc.waitForURL('**/app/'); t('new password works', true);
  t('recovery code works once', (await post(C, 'reset', { name: 'סוסה7', code: rec, key: 'A'.repeat(43) })).status() === 401);
  let last; for (let i = 0; i < 12; i++) last = await post(E, 'login', { name: 'someone', key: 'A'.repeat(43) }); t('guessing is slowed down', last.status() === 429);
  t('requests from other sites are refused', (await post(C, 'logout', {}, { origin: 'https://evil.example' })).status() === 403);

  // pressing the button before the page is ready
  const Q = await ctx(), pq = await Q.newPage(), seen = []; pq.on('request', r => seen.push(r.url())); await pq.route('**/api/info', async r => { await new Promise(z => setTimeout(z, 1500)); r.continue(); });
  await pq.goto(O + '/join', { waitUntil: 'commit' }); await pq.waitForSelector('form .go'); await pq.fill('#n', 'quick1'); await pq.fill('#p', 'sod-gadol-1'); await pq.fill('#p2', 'sod-gadol-1'); await pq.click('form .go');
  await pq.waitForURL('**/pay'); t('an early press still signs up', true); t('password never appears in an address', !seen.some(u => u.includes('sod-gadol')), seen);
  // payments that go wrong
  const G = await ctx(), pg = await G.newPage(); await join(pg, 'parent_two'); await pg.waitForURL('**/pay'); await pay(pg); F.stay = 1; await pg.click('#yes'); F.stay = 0; await pg.goto(O + '/pay'); await pg.waitForURL('**/account?new=1'); t('closed tab: paid order is picked up later', (await st(G, '/app/')).status() === 200);
  const H = await ctx(), ph = await H.newPage(); await join(ph, 'cheap'); await ph.waitForURL('**/pay'); await pay(ph); F.amount = { value: '1.00', currency_code: 'ILS' }; await ph.click('#yes'); await ph.waitForURL('**/pay?e=failed'); F.amount = null; t('wrong amount opens nothing', (await st(H, '/app/')).status() === 303);
  await ph.goto(O + '/pay'); await pay(ph); F.cap = 'PENDING'; await ph.click('#yes'); await ph.waitForURL('**/pay?e=pending'); t('pending payment opens nothing yet', (await st(H, '/app/')).status() === 303);
  const cid = Object.keys(caps).pop(); caps[cid].status = 'COMPLETED'; F.cap = 'COMPLETED'; await A.request.post(O + '/api/paypal', { data: { resource: { id: cid } } }); t('notice from PayPal opens it', (await st(H, '/app/')).status() === 200);
  await A.request.post(O + '/api/paypal', { data: { event_type: 'PAYMENT.CAPTURE.REFUNDED', resource: { id: 'X', links: [{ href: 'https://api/v2/payments/captures/' + cid }] } } }); t('fake refund notice does nothing', (await st(H, '/app/')).status() === 200);
  caps[cid].status = 'REFUNDED'; await A.request.post(O + '/api/paypal', { data: { resource: { id: 'X', links: [{ href: 'https://api/v2/payments/captures/' + cid }] } } }); t('real refund closes the account', (await st(H, '/app/')).status() === 303);
  F.down = true; const I = await ctx(), pi = await I.newPage(); await join(pi, 'unlucky'); await pi.waitForURL('**/pay'); await pi.check('#f .chk input'); await pi.click('#go'); await pi.waitForSelector('#say:not([hidden])'); t('PayPal down is explained', /השתבש/.test(await pi.textContent('#say'))); F.down = false;

  // Google
  const goo = async (c, pg, sub, mode = '', nonce) => { const r = await st(c, '/api/oauth/google/start' + mode), u = new URL(r.headers().location), k = 'c' + Math.random(); goog[k] = { aud: 'gid', iss: 'https://accounts.google.com', exp: Date.now() / 1000 + 600, sub, nonce: nonce || u.searchParams.get('nonce') }; await pg.goto(`${O}/api/oauth/google/back?code=${k}&state=${u.searchParams.get('state')}`); return u; };
  const K = await ctx(), pk = await K.newPage(); await pk.goto(O + '/login'); await pk.waitForSelector('#soc a'); await shot(pk, 'login'); t('only configured sign-ins are shown', (await pk.locator('#soc a').count()) === 1);
  const u = await goo(K, pk, '111'); t('Google is asked for no personal details', u.searchParams.get('scope') === 'openid'); await pk.waitForURL('**/pay'); t('Google account must pay too', (await st(K, '/app/')).status() === 303);
  await pay(pk); await pk.click('#yes'); await pk.waitForURL('**/account?new=1'); const L = await ctx(), pl = await L.newPage(); await goo(L, pl, '111'); await pl.waitForURL('**/app/'); t('Google sign-in returns to the paid account', true);
  await goo(E, pe, '222', '', 'forged'); t('forged Google answer is refused', pe.url().includes('e=oauth')); await pe.goto(O + '/api/oauth/google/back?code=x&state=y'); t('foreign state is refused', pe.url().includes('e=oauth'));
  await goo(C, pc, '333', '?link=1'); t('Google can be added to a password account', pc.url().includes('e=linked'), pc.url()); await goo(C, pc, '111', '?link=1'); t('a paid Google account cannot be taken over', pc.url().includes('e=used'));

  await pe.goto(O + '/join'); await pe.fill('#p', 'abc12345'); await pe.locator('.pw button').first().click(); t('password can be shown', await pe.getAttribute('#p', 'type') === 'text'); await shot(pe, 'show'); await pe.locator('.pw button').first().click(); t('and hidden again', await pe.getAttribute('#p', 'type') === 'password');
  // terms, cancellation and requests
  t('no payment without agreeing to the terms', (await post(I, 'pay', {})).status() === 400);
  await pl.goto(O + '/account'); await pl.waitForSelector('#deal:not([hidden])'); await shot(pl, 'deal'); t('buyer gets the details of the purchase', /100.*CAPORDER/s.test(await pl.textContent('#deal')), await pl.textContent('#deal'));
  const say = async (p, u, k) => { await p.goto(O + u); await p.waitForTimeout(300); if (k) await p.selectOption('#mk', k); await p.fill('#mn', 'הורה'); await p.fill('#mr', '050-0000000'); await p.fill('#mu', 'parent_two'); await p.fill('#mt', '<img src=x onerror=alert(1)>'); await p.click('form .go'); await p.waitForSelector('#done:not([hidden])'); return p.textContent('#code'); };
  const m1 = await say(pe, '/cancel'); await shot(pe, 'cancel'); const m2 = await say(pe, '/contact', 'privacy'); const l1 = (await adm('list')).msgs; t('requests reach the management page', l1.length === 2 && l1[0].id === m1 && l1[0].kind === 'cancel' && l1[1].kind === 'privacy', l1);
  await adm('done', m2); t('a handled request leaves the list', (await adm('list')).msgs.length === 1); t('empty request is refused', (await post(E, 'msg', { kind: 'cancel' })).status() === 400);
  const X = await ctx(), px = await X.newPage(); await join(px, 'tomhak'); await px.waitForURL('**/pay'); await adm('erase', 'tomhak'); t('an account can be erased', (await st(X, '/api/me')).ok() && !(await (await st(X, '/api/me')).json()).name);
  // gift codes and management
  t('management needs the key', (await post(E, 'admin', { key: 'nope', act: 'list' })).status() === 401); const gc = (await adm('gift')).code;
  const M = await ctx(), pm = await M.newPage(); await join(pm, 'teacher'); await pm.waitForURL('**/pay'); await pm.click('summary'); await pm.fill('#gi', gc); await pm.check('#g .chk input'); await pm.click('#g button'); await pm.waitForURL('**/account?new=1'); t('gift code opens an account', (await st(M, '/app/')).status() === 200);
  await post(I, 'pay', { gift: gc, terms: 1 }).then(async r => t('gift code works once', r.status() === 400)); await adm('block', 'teacher'); t('blocking closes the account', (await st(M, '/app/')).status() === 303);
  await adm('devices', 'סוסה7'); await login(pd, 'סוסה7', 'new-sod-22'); await pd.waitForURL('**/app/'); t('devices can be reset', true);
  const pa = await (await ctx({ viewport: { width: 1200, height: 800 } })).newPage(); await pa.goto(O + '/admin'); await pa.fill('#k', ADMIN); await pa.click('#in .go'); await pa.waitForSelector('#us tr'); await shot(pa, 'admin'); t('management page lists accounts', (await pa.textContent('#us')).includes('סוסה7'));
  for (const vw of [360, 768, 1280]) for (const x of ['/', '/join', '/login', '/reset', '/terms', '/privacy', '/accessibility', '/cancel', '/contact']) { await pa.setViewportSize({ width: vw, height: 800 }); await pa.goto(O + x); if (!await pa.evaluate(() => document.documentElement.scrollWidth <= innerWidth)) t(`fits ${x} ${vw}`, false); }
  if (SHOTS) { await pa.goto(O + '/'); await pa.waitForTimeout(400); await pa.screenshot({ path: SHOTS + '/home-wide.png', fullPage: true }); }
  // moving from pretend money to real payments
  const gc2 = (await adm('gift')).code; await post(I, 'pay', { gift: gc2, terms: 1 }); await stop(); V.PAYPAL_ENV = 'live'; await start();
  t('accounts opened with pretend money close when real payments start', (await st(G, '/app/')).headers().location === '/pay'); t('gift accounts stay open', (await st(I, '/app/')).status() === 200);
  t('no selling without the owner\'s details', !(await (await st(A, '/api/info')).json()).open && (await post(G, 'pay', { terms: 1 })).status() === 503);
  t('no page errors', !errs.length, errs);
} catch (e) { bad++; console.log('STOPPED', e.message, log.slice(-1500)); }
await br.close(); await stop(); srv.close(); fs.rmSync(tmp, { recursive: true, force: true }); console.log(`${ok} passed, ${bad} failed`); process.exit(bad ? 1 : 0);
