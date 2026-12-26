// The account side of the lesson: progress is kept on the server, and one device is open at a time.
if(!window.ACCT)location.replace('/login');else{
const T={he:['ההתקדמות נשמרת בחשבון','החשבון שלי','יציאה','החשבון נפתח במכשיר אחר','כל חשבון פתוח במכשיר אחד בכל פעם. ההתקדמות שמורה.','להמשיך כאן'],
ar:['يُحفظ التقدّم في الحساب','حسابي','خروج','فُتح الحساب على جهاز آخر','كلّ حساب يعمل على جهاز واحد في كلّ مرّة. تقدّمكم محفوظ.','المتابعة هنا'],
en:['Progress is saved in the account','My account','Sign out','The account was opened on another device','Each account works on one device at a time. Your progress is saved.','Continue here'],
ru:['Прогресс сохраняется в аккаунте','Мой аккаунт','Выйти','Аккаунт открыт на другом устройстве','Аккаунт работает только на одном устройстве одновременно. Прогресс сохранён.','Продолжить здесь']};
const tx=()=>T[document.documentElement.lang]||T.he,B='farm8b:'+ACCT.id,H={'content-type':'application/json'};let wait='',tm=0,dead=0;
const base=t=>{try{localStorage.setItem(B,t)}catch(e){}};
// what the server has wins, unless this device holds newer work that was never sent
ACCT.pick=l=>{const s=ACCT.st;let b=null;try{b=localStorage.getItem(B)}catch(e){}if(!s)return l;if(l&&(l.t||0)>(s.t||0)&&b==String(s.t))return l;base(s.t);return s};
const push=async k=>{clearTimeout(tm);tm=0;if(dead||!wait)return;const d=wait;wait='';try{const r=await fetch('/api/progress',{method:'POST',headers:H,body:d,keepalive:!!k&&d.length<3e4});if(r.status==401)out();else if(r.ok)base(JSON.parse(d).t);else wait=wait||d}catch(e){wait=wait||d}if(wait&&!dead&&!tm)tm=setTimeout(push,15e3)};
ACCT.save=st=>{wait=JSON.stringify(st);if(!tm)tm=setTimeout(push,6e3)};
const out=()=>{if(dead)return;dead=1;const x=tx(),d=document.createElement('dialog');d.id='lgd';d.style.cssText='text-align:center;padding:24px';d.innerHTML='<h2></h2><p></p><button class="btn go"></button>';d.children[0].textContent=x[3];d.children[1].textContent=x[4];d.children[2].textContent=x[5];d.children[2].onclick=()=>location.href='/login';d.oncancel=e=>e.preventDefault();document.querySelectorAll('dialog').forEach(e=>e.remove());document.querySelector('main').remove();document.querySelector('header').remove();document.body.append(d);d.showModal()};
const look=async()=>{if(dead||document.hidden)return;try{const r=await fetch('/api/me');if(r.ok&&!(await r.json()).paid)out()}catch(e){}};
setInterval(look,12e4);document.addEventListener('visibilitychange',()=>document.hidden?push(1):look());addEventListener('pagehide',()=>push(1));
ACCT.foot=e=>{const x=tx();e.textContent=x[0]+(ACCT.user?' ':'');if(ACCT.user){const b=document.createElement('bdi');b.textContent=ACCT.user;e.append(b)}
 const a=document.createElement('a');a.href='/account';a.textContent=x[1];const o=document.createElement('a');o.href='#';o.textContent=x[2];o.onclick=async v=>{v.preventDefault();await push();dead=1;try{await fetch('/api/logout',{method:'POST',headers:H,body:'{}'})}catch(z){}location.href='/'};for(const l of[a,o]){l.style.cssText='color:inherit;padding:0 6px';e.append(' · ',l)}};
}
