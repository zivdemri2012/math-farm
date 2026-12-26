// Builds the lesson page and its translations: npm run build
import fs from 'node:fs';
const D = new URL('.', import.meta.url).pathname, OUT = D + '../public/app/', r = f => fs.readFileSync(D + f, 'utf8'), b64 = f => fs.readFileSync(D + f).toString('base64');
const RG = { hebrew: 'U+0590-05FF,U+200C-2010,U+20AA,U+25CC,U+FB1D-FB4F', latin: 'U+0000-00FF,U+2000-206F,U+2212,U+2215', arabic: 'U+0600-06FF,U+0750-077F,U+200C-200E,U+2010-2011,U+FB50-FDFF,U+FE70-FE74,U+FE76-FEFC', cyrillic: 'U+0301,U+0400-045F,U+0490-0491,U+2116' };
const face = (fam, pk, s, w) => `@font-face{font-family:"${fam}";font-weight:${w};src:url(data:font/woff2;base64,${b64(`fonts/${pk}-${s}-${w}-normal.woff2`)}) format("woff2");unicode-range:${RG[s]}}\n`;
const both = s => face('Rubik', 'rubik', s, 400) + face('Rubik', 'rubik', s, 700), C = o => JSON.stringify(o).replaceAll('</', '<\\/'), J = f => 'data:image/jpeg;base64,' + b64(f);
const fonts = ['hebrew', 'latin'].map(s => both(s) + face('Suez One', 'suez-one', s, 400)).join('');
const lfont = { en: '', ar: both('arabic') + face('Lalezar', 'lalezar', 'arabic', 400), ru: both('cyrillic') + face('Yeseva One', 'yeseva-one', 'cyrillic', 400) };
const icon = { carrot: 'carrot', bone: 'bone', yarn: 'yarn', apple: 'red-apple', clover: 'four-leaf-clover', ros: 'rosette', note: 'musical-note', heart: 'red-heart', f_horse: 'horse-face', f_dog: 'dog-face', f_cat: 'cat-face', f_cow: 'cow-face', f_sheep: 'ewe',
  lettuce: 'leafy-green', seed: 'own-seed', bamboo: 'own-bamboo', mango: 'mango', corn: 'ear-of-corn', feather: 'feather', drop: 'droplet', f_rabbit: 'rabbit-face', f_hamster: 'hamster', f_panda: 'panda', f_parrot: 'parrot', f_duck: 'duck' };
const parts = { FONTS: fonts, CSS: r('src/style.css'), GATEBG: J('gate/bg.jpg'), PRINT: '1', ACCT: r('src/acct.js'),
  GATE: C(Object.fromEntries(['horse', 'dog', 'cat', 'cow', 'sheep', 'rabbit', 'hamster', 'panda', 'parrot', 'duck'].map(a => [a, J(`gate/${a}.jpg`)]))), ART: C(Object.fromEntries(Object.entries(icon).map(([k, v]) => [k, r(`icons/${v.startsWith('own-') ? v : 'noto-' + v}.svg`)]))),
  CRED: C(JSON.parse(r('credits.json'))), JS: ['i18n', 'gen', 'units', 'anchors', 'animals', 'dress', 'app'].map(f => r(`src/${f}.js`)).join('\n') };
let h = r('src/shell.html');
for (const k in parts) { if (h.split(`__${k}__`).length !== 2) throw new Error('placeholder ' + k); h = h.replace(`__${k}__`, () => parts[k]); }
fs.writeFileSync(OUT + 'index.html', h);
for (const l of ['en', 'ar', 'ru']) fs.writeFileSync(OUT + `lang/${l}.js`, `LANG("${l}",${C({ ...JSON.parse(r(`src/lang/${l}.json`)), css: lfont[l] })})`);
console.log('lesson', h.length);
