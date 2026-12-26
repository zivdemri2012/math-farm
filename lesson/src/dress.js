// ---------- dressing: layers of real photos on a canvas ----------
const DW=1000,DH=660;
let IT={},CATS=[];const PACKS={},DR=()=>DRS[AN];
// [width relative to the head, how much of the height sits on the head, 1 = ears stay in front]
const LEN={cow:[1.06,.88],crown:[.72,.98,1],tiara:[.74,.97,1],top:[.96,.9],bee:[.8,.97],cap:[.84,.95],fed:[.92,.86],flo:[.92,.95],
det:[1.16,.84],avi:[1.42,.60],pol:[1.08,.80],grn:[1.12,.86],fir:[1.02,.84],she:[1.34,.78],cat:[1,.86],
mus:[1.36,.84],wiz:[1.04,.88],tur:[.98,.93,1],eme:[1.02,.92,1],gli:[1.22,.82],par:[.72,.95],
str:[1.42,.72],sun:[1.4,.80],som:[1.95,.86],pit:[1.28,.82],dai:[1.02,.42,1],mix:[1.02,.42,1],
bwb:[1.04,.74],ear:[1.22,.60],otb:[1.14,.74],tri:[.94,.76],pht:[.98,.84,1],nig:[1.24,.80],
mag:[1.12,.87,1],boa:[1.22,.80,1],cbn:[.92,.92,1],ber:[1.12,.86,1],gar:[1.36,.76,1],wre:[1.06,.50,1],
rch:[1.02,.88],chf:[1.0,.94,1],aco:[1.0,.90,1],prp:[1.0,.90,1],bsb:[1.06,.86,1],lau:[1.02,.55,1],
bam:[1.52,.80],jad:[.80,.94,1],bkt:[1.18,.80,1],hdp:[1.42,.22,1],fez:[.74,.95,1],pom:[.94,.93,1],
pir:[1.22,.84],cpt:[1.06,.86],pin:[.80,.95],hib:[1.06,.50],rob:[1.26,.86],lif:[1.42,.76],
rai:[1.26,.80],sai:[1.0,.88],shw:[1.04,.90],umb:[1.34,.95],swn:[.80,.94],lot:[1.0,.90]};
// ready made fabric tiles: size on the canvas, colour of the trim
const TS={he:[210,'#ffd24a'],ra:[260,'#1f3f7a'],sa:[150,'#1b2f5c'],tw:[190,'#3c2616'],br:[120],bs:[130],lb:[110],lr:[110],lg:[110],st:[230,'#f0c04a'],le:[190,'#1d120a'],hr:[190,'#fff'],mu:[200,'#f0c04a'],pi:[170,'#fff'],da:[220,'#2f6b2a'],ha:[250,'#ff8a3a'],de:[230,'#e39a35'],gi:[120],no:[190,'#fff'],pj:[210,'#fff'],ps:[230,'#ff9cc0'],pa:[230,'#e8658e'],cp:[120],sn:[150],
ca:[230,'#f07f22'],fl:[230,'#ef6fa4'],ve:[190,'#e8bd55'],gk:[190,'#f6f1e0'],gp:[110],lo:[110],rc:[190,'#f3c63a'],cs:[200,'#f6c63c'],au:[210,'#8a3b1c'],ws:[170,'#fff'],ch:[130],wv:[230,'#f0c258'],sl:[230,'#c4405e'],kf:[210,'#e8bd55'],bb:[220,'#3f8a3c'],cl:[150],su:[130],pr:[170,'#17161b'],tl:[230,'#8ccf4a'],fe:[210,'#f2a71b'],nv:[200,'#e8bd55'],sk:[130],rb:[150],rd:[210,'#f7c325'],sm:[170,'#1f56a8'],lv:[230,'#eef1f0'],sw:[210,'#fff'],ss:[130]};
const im={},pic=(k,an=AN)=>im[an+k]||(im[an+k]=new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=no;i.src=PACKS[an].D[k]}));
const mk=(w=DW,h=DH)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
// a smooth closed outline through the middles of the sides
const shape=(x,p)=>{const n=p.length/2,q=i=>[p[2*(i%n)],p[2*(i%n)+1]],mid=(a,b)=>[(a[0]+b[0])/2,(a[1]+b[1])/2];x.beginPath();x.moveTo(...mid(q(0),q(1)));for(let i=1;i<=n;i++)x.quadraticCurveTo(...q(i),...mid(q(i),q(i+1)));x.closePath()};
async function cloth(k,s=1,an=AN){
 if(TS[k]){const t=await pic('t_'+k,an),z=Math.round(TS[k][0]*s),c=mk(z,z);c.getContext('2d').drawImage(t,0,0,z,z);return c}
 const raw=k.length==2,t=await pic(raw?k:'tk',an),z=Math.round((raw?120:64)*s),c=mk(z*2,z*2),x=c.getContext('2d');for(const[a,b]of[[1,1],[-1,1],[1,-1],[-1,-1]]){x.save();x.translate(a<0?2*z:0,b<0?2*z:0);x.scale(a,b);x.drawImage(t,0,0,z,z);x.restore()}
 if(raw)return c;
 const S={P:[72,['#ff3fa8',36],['#2c2a30',36]],B:[116,['#ffc81e',58],['#2a2522',58]],R:[210,['#f0453e',35],['#ff9a2e',35],['#ffd93b',35],['#4cb85a',35],['#3f8fe0',35],['#9a5fd0',35]],T:[120],Q:[120,['#6a2a9c',120]],W:[120,['#c4202c',120]]}[k],P=Math.round(S[0]*s),o=mk(P*2,P*2),y=o.getContext('2d');
 y.fillStyle=y.createPattern(c,'repeat');y.fillRect(0,0,P*2,P*2);y.globalCompositeOperation='multiply';
 if(k=='T'){y.fillStyle='#d8322c';y.fillRect(0,0,P*2,P*2);for(let i=0;i<2;i++)for(const[a,w,f]of[[0,34,'#1f5a3aaa'],[34,5,'#f6f0d8'],[60,8,'#262330cc'],[92,3,'#ffd34d']]){y.globalCompositeOperation=f.length>7?'multiply':'source-over';y.globalAlpha=f.length>7?1:.75;y.fillStyle=f;y.fillRect(i*P+a*s,0,w*s,P*2);y.fillRect(0,i*P+a*s,P*2,w*s)}y.globalAlpha=1}
 else{const n=S.length-1;for(let i=0;i<2*n;i++){const a=Math.round(i*P/n),b=Math.round((i+1)*P/n)-a;y.fillStyle=S[1+i%n][0];k=='R'?y.fillRect(0,a,P*2,b):y.fillRect(a,0,b,P*2)}}
 y.globalCompositeOperation='source-over';
 if(k=='Q')for(const[a,b]of[[30,30],[90,90],[150,30],[210,90],[30,150],[90,210],[150,150],[210,210]])star(y,a*s,b*s,11*s,'#ffd45a');
 return o}
const star=(x,a,b,r,f)=>{x.beginPath();for(let i=0;i<10;i++){const q=i*Math.PI/5-Math.PI/2,d=i%2?r*.42:r;x.lineTo(a+d*Math.cos(q),b+d*Math.sin(q))}x.closePath();x.fillStyle=f;x.fill()};
const over=(x,c)=>{x.save();x.globalCompositeOperation='source-atop';x.shadowColor='rgba(0,0,0,.6)';x.shadowBlur=16;x.shadowOffsetY=7;x.drawImage(c,0,0);x.restore();x.drawImage(c,0,0)};
async function dress(c,w){const an=AN,I=IT,D=DRS[an][c],pi=k=>pic(k,an),cl=(k,s)=>cloth(k,s,an),o=mk(),x=o.getContext('2d'),h=await pi('h'+c),K=D.hat[2]/236;x.drawImage(h,0,0);
 const back=ps=>{for(const p of ps){const a=mk(),y=a.getContext('2d');y.shadowColor='#000';y.shadowBlur=5;shape(y,p);y.fill();y.shadowBlur=0;y.shadowColor='transparent';y.globalCompositeOperation='source-in';y.drawImage(h,0,0);x.drawImage(a,0,0)}};
 const put=(i,cx,cy,W,rot,fx,ay,ax=.5,to=x)=>{const a=mk(),y=a.getContext('2d'),H=W*i.height/i.width;y.translate(cx,cy);y.rotate(rot*Math.PI/180);if(fx)y.scale(-1,1);y.drawImage(i,-W*ax,-H*ay,W,H);over(to,a)};
 if(w.coat){const t=I[w.coat][2],a=mk(),y=a.getContext('2d'),p=await cl(t,Math.max(.62,K)),g=TS[t]?TS[t][1]:{Q:'#f2c14e',W:'#f2c14e',B:'#2a2522',R:'#fff4dc',T:'#1f3d2c'}[t];y.fillStyle=y.createPattern(p,'repeat');y.fillRect(0,0,DW,DH);
  y.globalCompositeOperation='hard-light';y.drawImage(await pi('s'+c),0,0,DW,DH);y.globalCompositeOperation='source-over';
  shape(y,D.coat);y.lineJoin='round';y.strokeStyle='rgba(0,0,0,.28)';y.lineWidth=44*K;y.stroke();y.strokeStyle=g;y.lineWidth=24*K;y.stroke();y.strokeStyle='rgba(0,0,0,.3)';y.lineWidth=5*K;y.stroke();
  y.globalCompositeOperation='destination-in';shape(y,D.coat);y.fill();y.drawImage(h,0,0);
  if(t=='W'){y.globalCompositeOperation='source-atop';const n=[[250,540],[880,410],[640,350],[110,400],[930,560],[620,570],[480,380]][c];star(y,n[0],n[1],46*K,'#f2c14e');y.font=`700 ${44*K}px Rubik,Arial`;y.textAlign='center';y.textBaseline='middle';y.fillStyle='#7c1219';y.fillText('1',n[0],n[1]+3*K)}
  over(x,a)}
 if(w.neck){const[,,fab,ty='S',more]=I[w.neck],a=mk(),y=a.getContext('2d'),N=[...D.neck],T=N[6],[kx,ky]=D.knot,pat=async(k,s)=>k[0]=='#'?k:y.createPattern(await cl(k,s),'repeat'),p=await pat(fab,Math.max(.55,T/64)*(TS[fab]?1:.8));
  const at=t=>{const u=1-t;return[0,1].map(i=>u*u*N[i]+2*u*t*N[2+i]+t*t*N[4+i])};
  const fat=mk(),fx=fat.getContext('2d');for(let i=0;i<8;i++)fx.drawImage(h,7*Math.cos(i*Math.PI/4),7*Math.sin(i*Math.PI/4));
  const tail=(ang,len,wd)=>{const b=mk(),z=b.getContext('2d');z.translate(kx,ky);z.rotate(ang);z.fillStyle=p;z.beginPath();z.moveTo(-wd*.28,0);z.quadraticCurveTo(-wd*.62,len*.5,-wd*.5,len);z.lineTo(wd*.5,len);z.quadraticCurveTo(wd*.5,len*.4,wd*.28,0);z.fill();z.strokeStyle=p;z.lineWidth=2.6*T/60;for(let i=0;i<=11;i++){const u=-wd*.5+wd*i/11;z.beginPath();z.moveTo(u,len-2);z.lineTo(u+(i%3-1)*2,len+wd*.36);z.stroke()}
   z.globalCompositeOperation='source-atop';const g=z.createLinearGradient(-wd*.55,0,wd*.55,0);for(const[s,l]of[[0,.5],[.22,.05],[.4,.28],[.6,0],[.85,.18],[1,.5]])g.addColorStop(s,`rgba(0,0,0,${l})`);z.fillStyle=g;z.fillRect(-wd,0,wd*2,len*1.6);const v=z.createLinearGradient(0,0,0,len*.5);v.addColorStop(0,'rgba(0,0,0,.45)');v.addColorStop(1,'rgba(0,0,0,0)');z.fillStyle=v;z.fillRect(-wd,0,wd*2,len);over(y,b)};
  const band=(dy,t,p1=p,st)=>{const b=mk(),z=b.getContext('2d'),q=(e,l,s,e1=0)=>{z.beginPath();z.moveTo(N[0],N[1]+dy+e1);z.quadraticCurveTo(N[2],N[3]+dy+e,N[4],N[5]+dy+e1);z.lineWidth=l;z.strokeStyle=s;z.stroke()};q(0,t,p1);z.globalCompositeOperation='source-atop';q(0,t,'rgba(0,0,0,.42)');for(let i=1;i<8;i++)q(-t*.05*i,t*(1-i/8),'rgba(255,255,255,.055)',-t*.03*i);
   if(st){z.setLineDash([T*.12,T*.09]);for(const e of[-.33,.33])q(t*e,T*.035,'rgba(255,240,214,.85)',t*e);z.setLineDash([])}else{q(t*.34,3,'rgba(0,0,0,.25)',-t*.1);q(-t*.3,3,'rgba(0,0,0,.22)',t*.12)}z.globalCompositeOperation='destination-in';z.drawImage(fat,0,0);over(y,b)};
  const ball=()=>{const b=mk(),z=b.getContext('2d');z.translate(kx,ky);z.rotate(-.15);z.fillStyle=p;z.beginPath();z.ellipse(0,0,T*.46,T*.56,0,0,7);z.fill();z.globalCompositeOperation='source-atop';const g=z.createRadialGradient(-T*.12,-T*.18,T*.05,0,0,T*.6);g.addColorStop(0,'rgba(255,255,255,.22)');g.addColorStop(.5,'rgba(0,0,0,.05)');g.addColorStop(1,'rgba(0,0,0,.55)');z.fillStyle=g;z.fillRect(-T,-T,2*T,2*T);over(y,b)};
  if(ty=='S'){tail(.24,T*2.1,T*.95);tail(-.14,T*2.5,T);band(T*.34,T*.9);band(-T*.3,T*.85);ball()}
  if(ty=='W'){band(0,T*.42,more[1]);put(await pi(more[0]),kx,ky,T*3.7,-3,0,.31,.47,y)}
  if(ty=='C'){const i=await pi(more[0]),W=T*more[1],up=Math.min(34,Math.max(0,at(.5)[1]+W*i.height/i.width-594));N[3]-=2*up;band(0,T*.5,p,1);const[u,v]=at(.5);put(i,u,v+T*.05,W,0,0,.03,.5,y)}
  if(ty=='G'){if(more[2])band(0,T*.16,more[2]);const L=Math.hypot(N[2]-N[0],N[3]-N[1])*.62+Math.hypot(N[4]-N[2],N[5]-N[3])*.62,is=await Promise.all(more[0].map(k=>pi(k))),b=mk(),z=b.getContext('2d'),rows=more[3]||[0];for(const r of rows){const sz=T*more[1]*(r?.86:1),n=Math.max(5,Math.round(L*(1+Math.abs(r)*.12)/(sz*(more[4]||.8))));for(let i=0;i<=n;i++){const j=i%2?n-(i>>1):i>>1,t=j/n,[u,v]=at(t),W=sz*(.8+.2*Math.sin(Math.PI*t));put(is[j%is.length],u,v+r*T*(.55+.45*Math.sin(Math.PI*t)),W,rows.length>1?0:(j*67)%360,0,.5,.5,z)}}z.globalCompositeOperation='destination-in';for(let i=0;i<8;i++)fx.drawImage(h,16*Math.cos(i*Math.PI/4),16*Math.sin(i*Math.PI/4));z.drawImage(fat,0,0);over(y,b)}
  if(ty=='B'){const A0=at(.08),B0=at(.92),m0=at(.5),dx=B0[0]-A0[0],dy=B0[1]-A0[1],l=Math.hypot(dx,dy),nx=-dy/l,ny=dx/l,ln=Math.min(l*.62,T*2.5),ex=m0[0]+nx*ln*.95,ey=m0[1]+ny*ln*.95,b=mk(),z=b.getContext('2d');z.beginPath();z.moveTo(...A0);for(let i=1;i<=12;i++)z.lineTo(...at(.08+.84*i/12));z.quadraticCurveTo((B0[0]+ex)/2+nx*T*.22,(B0[1]+ey)/2+ny*T*.22,ex,ey);z.quadraticCurveTo((A0[0]+ex)/2+nx*T*.22,(A0[1]+ey)/2+ny*T*.22,...A0);z.fillStyle=p;z.fill();z.strokeStyle='rgba(0,0,0,.3)';z.lineWidth=3;z.stroke();
   z.globalCompositeOperation='source-atop';for(const[t0,al,wd]of[[.3,.26,.34],[.5,.2,.26],[.72,.3,.36]]){const s=at(t0);z.strokeStyle=`rgba(0,0,0,${al})`;z.lineWidth=T*wd;z.filter='blur(7px)';z.beginPath();z.moveTo(...s);z.quadraticCurveTo((s[0]+ex)/2+(t0-.5)*T*.5,(s[1]+ey)/2,ex+(t0-.5)*T*.6,ey);z.stroke()}z.filter='none';const g=z.createLinearGradient(m0[0],m0[1],ex,ey);g.addColorStop(0,'rgba(0,0,0,.34)');g.addColorStop(.35,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(255,255,255,.1)');z.fillStyle=g;z.fillRect(0,0,DW,DH);over(y,b);band(0,T*.5)}
  over(x,a)}
 if(w.coat||w.neck)back([D.head]);
 if(w.eye){const[t,a,b,W,r,f]=D.eye,D1=PACKS[an].D,k=w.eye;put(await pi(D1[k]?k:k+t),a,b,W*(D1[k]?1.04:1),r,D1[k]?0:f,k=='mon'?.373:D1[k]?.478:.45)}
 if(w.hat){const[a,b,W,r]=D.hat,[s,ay,e]=LEN[w.hat];put(await pi(w.hat),a,b,W*s,r,0,ay);if(D.ears.length&&e)back(D.ears)}
 return o}
async function scene(c,w){const o=mk(900,600),x=o.getContext('2d'),an=AN;x.imageSmoothingQuality='high';const d=await dress(c,w);x.drawImage(await pic('p'+c,an),0,0,900,600);x.drawImage(d,-50,0);return o}
