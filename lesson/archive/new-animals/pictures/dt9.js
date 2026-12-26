// contact sheet: node dt9.js <animal> '<json list of [c,{hat,eye,neck,coat}]>' out.jpg [cols]
const {chromium}=require('playwright'),fs=require('fs'),L=require('./len9.js'),R='/home/user/math-farm-site/lesson/src/';
(async()=>{const[an,l,out,cols='3']=process.argv.slice(2),b=await chromium.launch(),p=await b.newPage({viewport:{width:1500,height:900}});p.on('pageerror',e=>console.log('ERR',e.message));
 let d=fs.readFileSync(R+'dress.js','utf8');if(!d.includes('mag:['))d=d.replace('nig:[1.24,.80]};','nig:[1.24,.80],\n'+L.LEN+'};').replace('sn:[150]};','sn:[150],\n'+L.TS+'};');
 await p.setContent('<body style="margin:0;background:#222"><div id="g" style="display:grid;grid-template-columns:repeat('+cols+',1fr);gap:4px"></div>');
 await p.addScriptTag({content:'let AN="horse";const DRS={'+fs.readFileSync('anchors9.txt','utf8')+'};'+d+';window.go=async(an,P,it,l)=>{AN=an;PACKS[an]=P;IT=it;for(const[c,w]of l){const s=await scene(c,w);s.style.width="100%";document.querySelector("#g").append(s)}}'});
 await p.evaluate(([an,P,it,l])=>window.go(an,P,it,l),[an,JSON.parse(fs.readFileSync('pk/'+an+'.json')),require('./items9.js')[an],JSON.parse(l)]);await p.locator('#g').screenshot({path:out,type:'jpeg',quality:86});await b.close()})().catch(e=>{console.log(e.message);process.exit(1)});
