// Hebrew must stay word for word as in v7 (same seeds), apart from the animal sentences
const fs=require('fs'),vm=require('vm');const S='../';
const ld=(files,extra)=>{const c=vm.createContext({console,Math});vm.runInContext(files.map(f=>fs.readFileSync(S+f,'utf8')).join('\n')+extra,c);return c};
const a=ld(['src7/gen.js','src7/units.js'],';globalThis.X={G,U,exam,exam4,seed,set:f=>rnd=f}');
const b=ld(['src8/i18n.js','src8/gen.js','src8/units.js'],';globalThis.X={G,U:mkU(),exam,exam4,seed,set:f=>rnd=f,MISS}');
const A=a.X,B=b.X;let n=0,d=0,ex={};const strip=o=>JSON.stringify(o,(k,v)=>k=='chk'?undefined:typeof v=='string'?v.replace(/\u200f/g,''):v);
for(const u in A.G)for(const g in A.G[u])for(const l of[1,2,3])for(let s=0;s<60;s++){A.set(A.seed(s*7+l));B.set(B.seed(s*7+l));const x=strip(A.G[u][g](l)),y=strip(B.G[u][g](l));n++;if(x!=y){d++;(ex[u+'.'+g]=ex[u+'.'+g]||[]).push([x,y])}}
console.log('exercises',n,'different',d,Object.entries(ex).map(([k,v])=>k+':'+v.length).join(' '));
for(const k in ex){const[x,y]=ex[k][0];let i=0;while(x[i]==y[i])i++;console.log(k,'\n  ',x.slice(Math.max(0,i-30),i+90),'\n  ',y.slice(Math.max(0,i-30),i+90))}
let t=Date.now();const e1=strip(A.exam4());const t1=Date.now()-t;t=Date.now();const e2=strip(B.exam4());console.log('exam4 same',e1==e2,t1,Date.now()-t,'ms');
for(const[s,l]of[[101,1],[202,2],[303,3],[404,2],[9,2]]){const x=strip(A.exam(s,l)),y=strip(B.exam(s,l));let i=0;while(x[i]==y[i]&&i<x.length)i++;console.log('exam',s,x==y||x.slice(i-20,i+60)+' | '+y.slice(i-20,i+60))}
const u1=strip(A.U),u2=strip(B.U);let i=0,c=0;console.log('units same',u1==u2);A.U.forEach((u,j)=>{const x=strip(u),y=strip(B.U[j]);if(x!=y){let i=0;while(x[i]==y[i])i++;console.log('  ',x.slice(i-20,i+60),'|',y.slice(i-20,i+60))}});
