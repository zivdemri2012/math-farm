// every generator in one language with all animals: nothing missing, nothing broken, same numbers as in Hebrew
const fs=require('fs'),vm=require('vm');const S='../',lg=process.argv[2],N=+process.argv[3]||40;
const c=vm.createContext({console,Math});
vm.runInContext(['src8/i18n.js','src8/gen.js','src8/units.js'].map(f=>fs.readFileSync(S+f,'utf8')).join('\n')+';globalThis.X={G,mk:mkU,exam,exam4,seed,set:f=>rnd=f,MISS,LANGS,lg:l=>LG=l,an:a=>AN=a,ORDER,_t,pl:f=>f}',c);
const X=c.X;if(lg!='he')X.LANGS[lg]=JSON.parse(fs.readFileSync(S+'src8/lang/'+lg+'.json','utf8'));
// plural arguments must be plain numbers
vm.runInContext(`{const o=form;globalThis.PB=new Set();globalThis.pf=(s,n)=>{if(typeof n!='number'||n!=Math.trunc(n))PB.add(typeof n+' '+n+' in '+s);return o(s,n)}}`,c);
let src=['src8/i18n.js','src8/gen.js','src8/units.js'].map(f=>fs.readFileSync(S+f,'utf8')).join('\n').replace('f!=null?form(f,a[i])','f!=null?pf(f,a[i])');
const c2=vm.createContext({console,Math,PB:new Set()});vm.runInContext(src+`;function pf(s,n){if(typeof n!='number')PB.add(typeof n+' '+n+' in '+s);return form(s,+n)};globalThis.X={G,mk:mkU,exam,exam4,seed,set:f=>rnd=f,MISS,LANGS,lg:l=>LG=l,an:a=>AN=a,ORDER}`,c2);
const Y=c2.X;Y.LANGS[lg]=X.LANGS[lg];
const bad={},say=(k,t)=>{(bad[k]=bad[k]||[]).push(t)};const texts=new Set();
const walk=(o,w,f)=>{if(typeof o=='string'){f(o,w);return}if(o&&typeof o=='object')for(const k in o){walk(k,w+'#',f);walk(o[k],w+'.'+k,f)}};
const chk=(o,w)=>walk(o,w,(s,w)=>{texts.add(s);if(/undefined|NaN|\[object|null/.test(s))say('broken',w+': '+s);if(lg!='he'&&/[\u0590-\u05ff]/.test(s))say('hebrew',w+': '+s);if(/\{[=~\d]/.test(s))say('placeholder',w+': '+s);if(/ {2,}/.test(s.replace(/<[^>]*>/g,'')))say('spaces',w+': '+s)});
// same structure: numbers in fields
const sig=o=>JSON.stringify((o.f||[]).map(f=>{const r={};for(const k in f)if(typeof f[k]=='number'||typeof f[k]=='boolean')r[k]=f[k];else if(Array.isArray(f[k]))r[k]=f[k].length;return r}));
let n=0;
for(const a of Y.ORDER){Y.an(a);for(const u in Y.G)for(const g in Y.G[u])for(const l of[1,2,3])for(let s=0;s<N;s++){const r=s*7+l;Y.lg('he');Y.set(Y.seed(r));const h=Y.G[u][g](l);Y.lg(lg);Y.set(Y.seed(r));const e=Y.G[u][g](l);n++;chk(e,u+'.'+g);if(sig(h)!=sig(e))say('numbers',u+'.'+g+' '+sig(h)+' '+sig(e));
 (e.f||[]).forEach(f=>{const o=f.o||f.opts||f.c;if(Array.isArray(o)&&new Set(o.map(String)).size!=o.length)say('same options',u+'.'+g+': '+o.join(' / '))})}
 Y.lg(lg);chk(Y.mk(),'units');for(const[s,l]of[[101,1],[202,2],[303,3]])chk(Y.exam(s,l),'exam')}
chk(Y.exam4(),'exam4');
console.log(lg,'exercises',n,'texts',texts.size,'missing',Y.MISS.size,[...Y.MISS].slice(0,3),'plural',[...c2.PB].slice(0,8));
for(const k in bad)console.log(' ',k,bad[k].length,[...new Set(bad[k])].slice(0,4));
fs.writeFileSync('texts_'+lg+'.json',JSON.stringify([...texts]));
