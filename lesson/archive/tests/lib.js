// shared start of the v8 tests: node t8/x.js "w,h" lang animal
const{chromium}=require('playwright');const FILE=process.env.PAGE||'file:///home/user/kishur/v8/index.html';
module.exports=async(name,f)=>{const[sz='1000,900',lang='he',an='horse']=process.argv.slice(2),[w,h]=sz.split(',').map(Number),b=await chromium.launch();let n=0,bad=0;const fails=[];
const ok=(t,v)=>{n++;if(!v){bad++;fails.push(t)}};const x=await b.newContext({viewport:{width:w,height:h},reducedMotion:'no-preference',isMobile:w<600,hasTouch:w<600}),g=await x.newPage();g.setDefaultTimeout(8000);g.on('pageerror',e=>ok('page error '+e.message,0));g.on('console',m=>{if(m.type()=='error')ok('console '+m.text(),0)});
await g.addInitScript(()=>{window.PN=0;const o=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){window.PN++;window.A1=this;return o.call(this)};window.print=()=>{window.PRD=1}});
const S=()=>g.evaluate(()=>JSON.parse(localStorage.farm8||'null')),W=()=>g.evaluate(()=>document.documentElement.scrollWidth<=innerWidth);
const T=(he,...a)=>g.evaluate(k=>_t(Object.assign([k],{raw:[k]})),he);
const enter=async a=>{await g.click(`[data-a="${a}"]`);await g.waitForSelector('.hero')};
try{await f({g,x,b,ok,S,W,T,w,h,lang,an,enter,url:FILE+'?lang='+lang,FILE})}catch(e){ok('stopped: '+e.message.split('\n').slice(0,3).join(' '),0)}
try{const m=await g.evaluate(()=>typeof MISS=='undefined'?[]:[...MISS]);ok('untranslated '+m.slice(0,3),!m.length)}catch(e){}
console.log(`${bad?'BAD ':'ok  '}${name} ${sz} ${lang} ${an}: ${n-bad}/${n}`+(bad?'\n   - '+fails.join('\n   - '):''));await b.close()};
