// adds the _t tag to every Hebrew string: node wrap.js file...
const acorn=require('acorn'),walk=require('acorn-walk'),MS=require('magic-string'),fs=require('fs');const he=/[א-ת]/;
for(const f of process.argv.slice(2)){const s=fs.readFileSync(f,'utf8'),a=acorn.parse(s,{ecmaVersion:2022}),o=new (MS.default||MS)(s),skip=new Set();let n=0;
 walk.full(a,x=>{if(x.type=='TaggedTemplateExpression')skip.add(x.quasi.start)});
 walk.full(a,x=>{if(x.type=='Literal'&&typeof x.value=='string'&&he.test(x.value)){o.overwrite(x.start,x.end,'_t`'+x.value.replace(/[\\`]|\$\{/g,'\\$&')+'`');n++}
  if(x.type=='TemplateLiteral'&&!skip.has(x.start)&&x.quasis.some(q=>he.test(q.value.raw))){o.appendLeft(x.start,'_t');n++}});
 fs.writeFileSync(f,o.toString());console.log(f,n)}
