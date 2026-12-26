// all keys used in the sources: node keys.js -> keys8.json
const acorn=require('acorn'),walk=require('acorn-walk'),fs=require('fs');const out=[];const seen=new Set();
for(const f of ['i18n','gen','units','animals','dress','app']){const p='../src8/'+f+'.js';const s=fs.readFileSync(p,'utf8'),a=acorn.parse(s,{ecmaVersion:2022});const l=[];
 walk.full(a,x=>{if(x.type=='TaggedTemplateExpression'&&x.tag.name=='_t'){const q=x.quasi.quasis.map(q=>q.value.cooked);l.push([x.start,q.reduce((r,c,i)=>r+`{${i-1}}`+c)])}});
 l.sort((a,b)=>a[0]-b[0]);for(const[,k]of l)if(!seen.has(k)){seen.add(k);out.push([f,k])}}
fs.writeFileSync('keys8.json',JSON.stringify(out,null,0));const c={};out.forEach(o=>c[o[0]]=(c[o[0]]||0)+1);console.log(out.length,out.reduce((a,o)=>a+o[1].length,0),c)
