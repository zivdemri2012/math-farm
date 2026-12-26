const acorn=require('acorn'),walk=require('acorn-walk'),fs=require('fs');const he=/[א-ת]/;
for(const f of ['gen','units']){const s=fs.readFileSync('../src8/'+f+'.js','utf8'),a=acorn.parse(s,{ecmaVersion:2022});const seen=new Set();
 walk.fullAncestor(a,(n,anc)=>{const isH=(n.type=='Literal'&&typeof n.value=='string'&&he.test(n.value))||(n.type=='TemplateLiteral'&&n.quasis.some(q=>he.test(q.value.raw)));if(!isH)return;
  // is it inside another Hebrew template, or a + with something?
  let top=null;for(let i=anc.length-2;i>=0;i--){const p=anc[i];if(p.type=='TemplateLiteral'||p.type=='BinaryExpression'||p.type=='ConditionalExpression'||p.type=='LogicalExpression')top=p;else if(['ArrowFunctionExpression','CallExpression','ArrayExpression','MemberExpression','Property','ObjectExpression'].includes(p.type)){if(p.type=='ArrowFunctionExpression'||p.type=='Property')break}else break}
  if(top&&!seen.has(top.start)){seen.add(top.start);const src=s.slice(top.start,top.end);console.log(f+':'+s.slice(0,top.start).split('\n').length+' '+src)}})}
