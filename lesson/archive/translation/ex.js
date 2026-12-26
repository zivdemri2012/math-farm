const a=require('acorn'),fs=require('fs'),w=require('acorn-walk');
const H=/[\u0590-\u05ff]/;let n=0,ch=0;const U=new Map();
for(const f of ['gen','units','app','dress']){const s=fs.readFileSync(`../src7/${f}.js`,'utf8');let c=0;
 w.full(a.parse(s,{ecmaVersion:2022,sourceType:'script'}),x=>{let k;if(x.type=='Literal'&&typeof x.value=='string'&&H.test(x.value))k=x.value;else if(x.type=='TemplateLiteral'&&x.quasis.some(q=>H.test(q.value.cooked)))k=x.quasis.map((q,i)=>q.value.cooked+(i<x.quasis.length-1?`{${i}}`:'')).join('');if(k!=null){c++;U.set(k,(U.get(k)||0)+1)}});console.log(f,c)}
console.log(U.size,[...U.keys()].join('').length);fs.writeFileSync('keys.json',JSON.stringify([...U.keys()],0,1));
