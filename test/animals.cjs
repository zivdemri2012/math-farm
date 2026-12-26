// Every animal in the real lesson page: its own coin, its voice on a right answer, a cake for a finished topic,
// feeding, one purse for all of them, and no text without a translation. Run: node test/animals.cjs
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const D = path.join(__dirname, '../public/app/'), T = { '.js': 'text/javascript', '.html': 'text/html;charset=utf-8' };
const ALL = ['horse', 'dog', 'cat', 'cow', 'sheep', 'rabbit', 'hamster', 'panda', 'parrot', 'duck'];
let bad = 0, n = 0, ST = 'null';
const t = (name, ok, more = '') => { n++; if (!ok) { bad++; console.log('  FAIL', name, more); } };
const srv = http.createServer((q, a) => {
  const u = q.url.split('?')[0], f = D + (u === '/app/' ? 'index.html' : u.slice(5));
  if (u === '/app/me.js') { a.writeHead(200, { 'content-type': 'text/javascript' }); return a.end(`window.ACCT={id:"t",user:"t",st:${ST}}`); }
  if (u.startsWith('/api/')) { a.writeHead(200, { 'content-type': 'application/json' }); return a.end('{"paid":1}'); }
  if (!u.startsWith('/app/') || !fs.existsSync(f)) { a.writeHead(404); return a.end(); }
  a.writeHead(200, { 'content-type': T[path.extname(f)] || 'application/octet-stream' }); a.end(fs.readFileSync(f));
});
(async () => {
  await new Promise(r => srv.listen(0, r)); const url = `http://localhost:${srv.address().port}/app/`, b = await chromium.launch(), err = [];
  const page = async () => { const c = await b.newContext({ viewport: { width: 1280, height: 900 } }), p = await c.newPage(); p.on('pageerror', e => err.push(e.message));
    // the real sound file must load and play: keep what was asked to play, and how long the file is
    await p.addInitScript(() => { window.PLAYS = []; const o = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { const e = this; PLAYS.push(e.src); return o.call(e).catch(() => {}); }; });
    await p.goto(url); await p.waitForSelector('.an'); return p; };
  const J = p => p.evaluate(() => JSON.parse(localStorage.getItem('farm8:t')));
  const into = async (p, a) => { if (!(await p.$(`.gate [data-a=${a}]`))) { await p.click('#an-b'); await p.waitForSelector(`[data-a=${a}]`); } await p.click(`.gate [data-a=${a}]`); await p.waitForSelector('.barn'); };
  // the generators tell the test which exercise is on the screen, and the test fills in its answer like a pupil would
  const arm = p => p.evaluate(() => { if (window.TEST_solve) return; for (const u in G) for (const k in G[u]) { const o = G[u][k]; G[u][k] = (...a) => window.TEST_ex = o(...a); }
    window.TEST_solve = () => { const f = TEST_ex.f, z = document.querySelectorAll('#fs>.f1'); f.forEach((x, i) => { const put = (e, v) => { e.value = v; e.oninput(); }, n = z[i].querySelectorAll('input');
      if (x.k === 'num') put(n[0], String(x.a)); else if (x.k === 'pair') { put(n[0], String(x.s - x.kn + 2)); put(n[1], '-2'); } else if (x.k === 'plot') { for (const k in x.a) { const s = z[i].querySelector('svg.fig'), r = s.getBoundingClientRect(); s.onclick({ clientX: r.left + (200 + 22 * x.a[k][0]) * r.width / 400, clientY: r.top + (200 - 22 * x.a[k][1]) * r.height / 400 }); } } else z[i].querySelectorAll('.opts button')[x.a].click(); }); return f.length; }; });
  // old progress with a purse for each animal becomes one purse, once
  ST = JSON.stringify({ t: 5, lang: 'he', an: 'horse', g: {}, ex: {}, w: { horse: { u: {}, car: 41, own: {}, wear: {}, cake: 0, ck: {}, fed: {}, sel: 0 }, cat: { u: {}, car: 9, own: { wiz: 1 }, wear: { 0: { hat: 'wiz' } }, cake: 3, ck: {}, fed: {}, sel: 0 } } });
  let p = await page(); await into(p, 'horse'); t('old purses are added up', (await p.textContent('#car b')) === '50', await p.textContent('#car b'));
  await p.reload(); await p.waitForSelector('.an'); await into(p, 'cat'); t('added up only once', (await p.textContent('#car b')) === '50'); const s0 = await J(p); t('things and cakes stay', s0.w.cat.own.wiz === 1 && s0.w.cat.cake === 3 && s0.car === 50 && s0.w.cat.car === undefined);
  await p.context().close(); ST = 'null'; p = await page();
  let sum = 0; const icons = new Set(), voices = new Set();
  for (const a of ALL) {
    await into(p, a); t(a + ': the purse is the same', (await p.textContent('#car b')) === String(sum), await p.textContent('#car b')); icons.add(await p.getAttribute('#car img', 'src'));
    t(a + ': coin in words', !!(await p.getAttribute('#car', 'aria-label')).match(new RegExp('^' + (sum || 0) + ' |אחד|אחת')));
    // 8 right answers in one topic, typed in by the page's own answer key
    await arm(p); await p.click('.barn [data-u]'); let cake = 0;
    for (let k = 0; k < 8; k++) {
      await p.evaluate(() => { PLAYS.length = 0; }); const how = await p.evaluate(() => window.TEST_solve()); if (!how) { t(a + ': could not answer', 0); break; }
      await p.click('#ck'); sum += 3; const pl = await p.evaluate(() => PLAYS.slice()); t(`${a}: voice on a right answer ${k + 1}`, pl.length === 1 && pl[0].startsWith('data:audio/mpeg'), pl.length); if (k === 0) { voices.add(pl[0]); const du = await p.evaluate(s => new Promise(r => { const x = new Audio(s); x.onloadedmetadata = () => r(x.duration); x.onerror = () => r(0); }), pl[0]); t(a + ': the sound file is good', du > 0.2 && du < 4, du); }
      t(a + ': 3 coins', (await p.textContent('#car b')) === String(sum)); cake = await p.$('#cake'); if (k < 7) { t(a + ': no cake yet', !cake); await p.click('#nx1'); }
    }
    t(a + ': a cake at the end of the topic', !!cake); if (!cake) continue;
    t(a + ': cake picture', await p.evaluate(() => { const i = document.querySelector('#cake img'); return i.naturalWidth > 200 && i.alt.length > 5; }));
    await p.click('#cky'); await p.waitForSelector('#fd'); await p.waitForTimeout(300); const c0 = (await J(p)).w[a]; t(a + ': 8 slices', c0.cake === 8, c0.cake); await p.evaluate(() => { PLAYS.length = 0; }); await p.click('#fd');
    t(a + ': eating', await p.evaluate(() => document.querySelector('#sg').classList.contains('feed'))); await p.waitForTimeout(2350); const c1 = (await J(p)).w[a]; t(a + ': fed', c1.cake === 7 && Object.values(c1.fed)[0] === 1); t(a + ': voice while eating', (await p.evaluate(() => PLAYS.length)) === 1); t(a + ': thanks', /תודה/.test(await p.textContent('#bb')));
    // buying: cheaper for this animal, less for everyone
    const it = p.locator('.it2:not(.own)').first(); await it.click(); await p.click('#buy'); sum -= 10; t(a + ': paid from the shared purse', (await p.textContent('#car b')) === String(sum)); t(a + ': bought', Object.keys((await J(p)).w[a].own).length === 1);
    await p.waitForTimeout(120); t(a + ': dances after buying', await p.evaluate(() => document.querySelector('#sg').classList.contains('dance') && document.querySelector('.fx').children.length > 0));
    // every item of the shop can be tried on
    for (const tab of ['hat', 'eye', 'neck', 'coat']) { await p.click(`[data-t=${tab}]`); const ks = await p.$$eval('.it2', l => l.map(x => x.dataset.k)); t(`${a}: ${tab} shelf`, ks.length >= 3); for (const k of ks) await p.evaluate(k => { const s = document.querySelector('#sg'), v = s.dataset.ready; document.querySelector(`[data-k="${k}"]`).click(); return new Promise(r => { const i = setInterval(() => { if (s.dataset.ready !== v) { clearInterval(i); r(); } }, 15); }); }, k); await p.waitForFunction(() => [...document.querySelectorAll('.it2 img')].every(i => i.naturalWidth > 0)); }
  }
  t('ten different coins', icons.size === 10, icons.size); t('ten different voices', voices.size === 10, voices.size);
  await p.click('#an-b'); await p.waitForSelector('.an'); const g = await p.$$eval('.an', l => l.map(x => x.innerText)); t('ten animals at the entrance, all with the same number', g.length === 10 && g.every(x => new RegExp(`· ${sum} `).test(x)), g.join(' / '));
  for (const l of ['en', 'ar', 'ru']) for (const a of ALL) {
    await p.evaluate(l => document.querySelector(`.lgs [data-l=${l}]`)?.click(), l); await p.waitForFunction(l => document.documentElement.lang === l, l); await into(p, a); await p.evaluate(() => document.querySelector('header [data-v=shop]').click()); await p.waitForSelector('.it2');
    let x = await p.evaluate(() => document.body.innerText); for (const tab of ['eye', 'neck', 'coat']) { await p.click(`[data-t=${tab}]`); x += await p.innerText('#il'); } if (a === 'horse' || a === 'duck') { await p.evaluate(() => document.querySelector('#cr').open = true); await p.waitForTimeout(60); x += await p.innerText('#crd'); }
    t(`${l} ${a}: no Hebrew left`, !/[א-ת]/.test(x.replace(/עברית|עב/g, '')), (x.replace(/עברית|עב/g, '').match(/.{0,20}[א-ת]+.{0,20}/) || [''])[0]); t(`${l} ${a}: no holes`, !/undefined|\{=|NaN|null/.test(x)); await p.click('#an-b'); await p.waitForSelector('.an');
  }
  t('no errors in the page', !err.length, err.slice(0, 3).join(' | ')); console.log(`animals: ${n - bad} passed, ${bad} failed`); await b.close(); srv.close(); process.exit(bad ? 1 : 0);
})();
