// right-to-left texts: find left-to-right runs that swallow punctuation or several isolated numbers
const fs=require('fs');const t=JSON.parse(fs.readFileSync('texts_'+process.argv[2]+'.json','utf8'));const seen={};
for(const s of t){const x=s.replace(/<svg.*?<\/svg>/gs,'').replace(/<bdi[^>]*>.*?<\/bdi>/gs,'⟦').replace(/<span class="m"[^>]*>.*?<\/span>/gs,'⟦').replace(/\u2066[^\u2069]*\u2069/g,'⟦').replace(/<[^>]*>/g,' ').replace(/&\w+;/g,'>');if(!/[\u0590-\u06ff]/.test(x))continue;
 for(const m of x.matchAll(/[A-Za-zα-ω][^\u0590-\u06ff\u200f]*[A-Za-zα-ω0-9]/g)){const k=m[0];if(!/[⟦.:,،;?!]/.test(k))continue;const q=k.replace(/\d+/g,'9').replace(/[A-Z]+/g,'A');(seen[q]=seen[q]||[]).push(x)}}
for(const k in seen)console.log(JSON.stringify(k),seen[k].length,'|',seen[k][0].slice(0,170));console.log(process.argv[2],'texts',t.length,'suspicious',Object.keys(seen).length);
