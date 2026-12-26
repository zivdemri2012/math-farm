import re,os
src=open('../an/tiles8.py').read();src=src[:src.index('# dog\n')].replace("O='it8/'","O='it9/'");exec(src)
C=lambda b,x,y,r,w=-1:cv2.circle(b,(int(2*x),int(2*y)),int(2*r),255,w if w<0 else int(2*w),cv2.LINE_AA)
def ell(b,x,y,a,c,t,w=-1): cv2.ellipse(b,(int(2*x),int(2*y)),(int(2*a),int(2*c)),math.degrees(t),0,360,255,w,cv2.LINE_AA)
def poly(b,x,y,P,r=1,t=0,w=0):
    c,s=math.cos(t),math.sin(t);Q=np.array([(2*x+2*r*(u*c-v*s),2*y+2*r*(u*s+v*c)) for u,v in P],np.int32)
    cv2.fillPoly(b,[Q],255,cv2.LINE_AA) if not w else cv2.polylines(b,[Q],False,255,int(2*w),cv2.LINE_AA)
silk=lambda a,s=1,k=.05:sh(a,noise(.7,2,s),k)
def soft(a,m,k=.25,d=2): g=np.roll(cv2.GaussianBlur(np.tile(m,(3,3)),(0,0),2.5)[N:2*N,N:2*N],(d,d),(0,1));return a*(1-k*(g*(1-m))[...,None])
def lay(a,m,c,op=1,k=.25): return put(soft(a,m,k),m,c,op)
# ---- rabbit
a=weave(flat('#bfe3c4'),.05);P=[(36,40,.5),(116,24,-.4),(196,58,.3),(66,122,-.6),(150,116,.7),(224,150,-.3),(30,196,.25),(112,204,-.5),(186,206,.45)]
CR=[(-.30,-.55),(0,-.66),(.30,-.55),(.24,-.1),(.08,.62),(0,.74),(-.08,.62),(-.24,-.1)]
a=lay(a,many(lambda b,x,y,t:[ell(b,x+30*math.sin(t)+7*math.cos(t+q),y-30*math.cos(t)+7*math.sin(t+q)-0,4,12,t+q*.6) for q in(-.8,0,.8)],P),'#3d9440');a=lay(a,many(lambda b,x,y,t:poly(b,x,y,CR,36,t),P),'#f07f22')
a=put(a,many(lambda b,x,y,t:[poly(b,x,y,[(-.2+.03*q,-.35+.3*q),(.02,-.3+.3*q)],36,t,1.2) for q in(0,1,2)],P),'#b9540c',.8);save('ca',a)
a=sh(flat('#f7e6ef'),noise(18,18,2),.03);R=random.Random(3);F=[(36,40,17),(120,28,13),(200,52,18),(70,112,14),(156,118,19),(226,136,12),(28,186,16),(108,196,18),(190,206,14)]
a=lay(a,many(lambda b,x,y,r:[ell(b,x+1.55*r*math.cos(t),y+1.55*r*math.sin(t),r*.62,r*.24,t) for t in(x%6,x%6+2.3)],F),'#74b36a',1,.12)
for j,c in enumerate(('#ef6fa4','#f9b03c','#9a78dd')):
    f=[q for i,q in enumerate(F) if i%3==j];a=lay(a,many(lambda b,x,y,r:[ell(b,x+.62*r*math.cos(t+x),y+.62*r*math.sin(t+x),r*.52,r*.36,t+x) for t in[i*2*math.pi/5 for i in range(5)]],f),c);a=put(a,many(lambda b,x,y,r:C(b,x,y,r*.28),f),'#fff3c0')
save('fl',silk(a,4,.03))
a=sh(flat('#4a1d74'),noise(1.4,1.4,5)*.5+noise(16,16,6)*.8,.13)
def orn(b,x,y,s):
    for i in range(4): t=i*math.pi/2;ell(b,x+.52*s*math.cos(t),y+.52*s*math.sin(t),s*.42,s*.17,t);C(b,x+.95*s*math.cos(t),y+.95*s*math.sin(t),s*.09)
    for i in range(4): t=i*math.pi/2+.785;ell(b,x+.42*s*math.cos(t),y+.42*s*math.sin(t),s*.26,s*.09,t)
a=lay(a,many(orn,[(x*80+40*(y%2)+20,y*60+30,23) for y in range(4) for x in range(3)]),'#e8bd55',1,.4);save('ve',silk(a,7,.05))
def ging2(c1,c2,q): v=((X%q)<q/2).astype(np.float32);h=((Y%q)<q/2).astype(np.float32);t=cv2.GaussianBlur((v+h)/2,(0,0),.5)[...,None];return flat(c1)*(1-t)+rgb(c2)*t
a=ging2('#e9f2dc','#4f8f45',60);m=((np.abs(X%60-45)<1.3)|(np.abs(Y%60-45)<1.3)).astype(np.float32);save('gk',weave(put(a,m,'#c9402e',.7),.07));save('gp',weave(ging2('#fffafc','#f07aa8',40),.07));save('lo',sh(sh(flat('#4f8a3c'),noise(1.6,1.6,31),.09),noise(9,9,32),.07))
# ---- hamster
q=30;m=(((X//q)+(Y//q))%2).astype(np.float32);m=cv2.GaussianBlur(m,(0,0),.6);a=flat('#f7f6f2')*(1-m[...,None])+rgb('#16171b')*m[...,None];b=((Y%240)>165).astype(np.float32);a=put(a,b,'#d3141f');a=put(a,(np.abs(Y%240-165)<4).astype(np.float32)+(np.abs(Y%240-237)<4).astype(np.float32),'#f3c63a');save('rc',silk(a,8,.04))
q=24;m=(((X//q)+(Y//q))%2).astype(np.float32);m=cv2.GaussianBlur(m,(0,0),.6);save('ch',knit(flat('#fbf9f2')*(1-m[...,None])+rgb('#1a1b20')*m[...,None],.16))
a=sh(flat('#c4162b'),noise(22,22,9),.10);S1=[(40,40,24,0),(160,40,24,.1),(100,100,24,-.1),(220,100,24,.1),(40,160,24,.1),(160,160,24,0),(100,220,24,.1),(220,220,24,-.1)];a=lay(a,many(star,S1),'#f6c63c',1,.4);a=put(a,many(lambda b,x,y,r,t:star(b,x,y,r*.55,t),S1),'#fff0b0',.8);save('cs',silk(a,10,.05))
a=flat('#c9772c');z=lambda o,h,p=24:(np.abs((X%p)-p/2)+(Y%120)-o);
for o,h,c in((8,9,'#fbeed6'),(26,6,'#8a3b1c'),(92,9,'#fbeed6'),(74,6,'#8a3b1c')): d=z(o,h);a=put(a,((d>0)&(d<h)).astype(np.float32),c)
LF=[(0,-1),(.22,-.55),(.62,-.62),(.46,-.2),(.9,0),(.42,.18),(.36,.6),(.06,.42),(.04,1),(-.04,1),(-.06,.42),(-.36,.6),(-.42,.18),(-.9,0),(-.46,-.2),(-.62,-.62),(-.22,-.55)]
a=put(a,many(lambda b,x,y,t:poly(b,x,y,LF,17,t),[(30+60*i,60+120*(j),.25*(-1)**i) for i in range(4) for j in range(2)]),'#fbeed6');save('au',knit(a,.22))
m=((X%40)<20).astype(np.float32);m=cv2.GaussianBlur(m,(0,0),.6);save('ws',weave(flat('#fdfcf8')*(1-m[...,None])+rgb('#5a86b8')*m[...,None],.07))
# ---- panda
a=flat('#b3121f')
def sei(b,x,y,r):
    for w in(1,.74,.48,.22): C(b,x,y,r*w,2.1)
W=40;rows=[]
img=flat('#b3121f')
for j in range(-1,14):
    for i in range(-1,8):
        cx,cy=i*W+(W/2 if j%2 else 0),j*W/2;d=np.hypot(X-cx,Y-cy);ins=(d<W/2).astype(np.float32);col=np.where(((d/(W/2)*4)%1<.30)[...,None],rgb('#f0c258'),rgb('#b3121f'));e=np.clip(W/2-d,0,1)[...,None];img=img*(1-e)+col*e
img[:,:]=img;save('wv',silk(np.vstack([img[120:240],img[0:0]]) if 0 else img,11,.05))
a=sh(flat('#f6cfd8'),noise(30,8,12),.05);BR=[(20,60),(80,40),(140,70),(210,40),(260,60)]
def br(b,ox,oy): 
    for dy in(0,120): cv2.polylines(b,[np.array([(2*x+ox,2*(y+dy)+oy) for x,y in BR],np.int32)],False,255,7,cv2.LINE_AA)
a=put(a,mask(br),'#7a4a3c',.9);BL=[(40,48,12),(84,34,14),(128,66,11),(172,50,14),(214,44,12),(60,98,9),(150,104,10),(30,166,13),(96,162,12),(140,190,14),(200,166,12),(226,214,9),(110,222,9),(180,226,10)]
a=lay(a,many(lambda b,x,y,r:[ell(b,x+.6*r*math.cos(t+x),y+.6*r*math.sin(t+x),r*.52,r*.42,t+x) for t in[i*2*math.pi/5 for i in range(5)]],BL),'#fffafc',1,.18);a=put(a,many(lambda b,x,y,r:C(b,x,y,r*.25),BL),'#e0507e');save('sl',silk(a,13,.03))
a=sh(flat('#17161b'),noise(18,18,14),.2)
def cloud(b,x,y,s):
    for dx,dy,r in((-.8,.1,.42),(-.25,-.18,.55),(.4,-.05,.5),(.95,.15,.34)): C(b,x+dx*s,y+dy*s,r*s,1.7);C(b,x+dx*s,y+dy*s,r*s*.5,1.5)
def drg(b,x,y,s): C(b,x,y,s,2.2);C(b,x,y,s*.72,1.2);[poly(b,x,y,[(.0,-.6),(.34,-.2),(.0,.2),(-.34,-.2)],s*.5,i*math.pi/2) for i in range(4)]
a=put(a,many(cloud,[(60,40,22),(180,100,22),(60,160,22),(180,220,22)]),'#d9a93a');a=put(a,many(drg,[(180,34,19),(60,100,19),(180,160,19),(60,220,19)]),'#e8bd55');save('kf',silk(a,15,.05))
a=weave(flat('#f3f1dc'),.05)
def bam(b,ox,oy):
    for x,w in((30,7),(110,9),(186,7)):
        for s in range(0,240,60): cv2.rectangle(b,(int(2*(x-w)+ox),2*s+oy+4),(int(2*(x+w)+ox),2*s+oy+114),255,-1,cv2.LINE_AA)
a=lay(a,mask(bam),'#7fb25a');L=[(52,30,.6),(60,48,1.0),(134,90,.5),(142,110,1.0),(84,84,2.5),(76,104,2.1),(210,140,.6),(218,160,1.0),(160,160,2.5),(150,182,2.1),(8,196,2.5),(236,214,2.1),(54,206,.7),(62,224,1.1)]
a=lay(a,many(lambda b,x,y,t:ell(b,x,y,21,4.6,t),L),'#3f8a3c');save('bb',a)
a=knit(flat('#c4162b'),0);a=put(a,many(cloud,[(x*80+40*(y%2)+20,y*60+30,17) for y in range(4) for x in range(3)]),'#fff1d6');save('cl',knit(a,.18))
a=weave(flat('#fffdf6'),.05);a=lay(a,many(lambda b,x,y,r:C(b,x,y,r),[(x*80+40*(y%2)+20,y*60+30,17) for y in range(4) for x in range(3)]),'#d3202c',1,.1);save('su',a)
# ---- parrot
def SKU(b,x,y,s): 
    for e in(-1,1): poly(b,x,y+.25*s,[(-e*1.0,-.42),(e*1.0,.42)],s,0,s*.13);[C(b,x+q*e*s*1.02,y+.25*s+q*.42*s+d*s*.12,s*.15) for q in(-1,1) for d in(-1,1)]
    ell(b,x,y-.25*s,s*.56,s*.52,0);cv2.rectangle(b,(int(2*(x-.3*s)),int(2*y)),(int(2*(x+.3*s)),int(2*(y+.42*s))),255,-1)
def EYE(b,x,y,s): [C(b,x+e*.22*s,y-.2*s,s*.15) for e in(-1,1)];poly(b,x,y,[(0,-.02),(.09,.13),(-.09,.13)],s);[cv2.line(b,(int(2*(x+q*s)),int(2*(y+.24*s))),(int(2*(x+q*s)),int(2*(y+.42*s))),255,2) for q in(-.12,.0,.12)]
m=((Y%80)<40).astype(np.float32);m=cv2.GaussianBlur(m,(0,0),.6);a=flat('#f4efe2')*(1-m[...,None])+rgb('#b3141f')*m[...,None];save('pr',weave(a,.07))
K=[(x*80+40*(y%2)+20,y*60+28,17) for y in range(4) for x in range(3)];a=weave(flat('#17161b'),.09);a=put(a,many(SKU,K),'#f6f1e4');a=put(a,many(EYE,K),'#17161b');save('sk',a)
a=sh(flat('#0f4a3c'),noise(18,18,17),.12)
def mon(b,x,y,s,t): 
    P=[];n=26
    for i in range(n+1): u=i/n*2*math.pi;r=(1-.25*abs(math.sin(u*4)))*(1.0-.25*math.cos(u));P.append((r*math.cos(u)*.9,r*math.sin(u)*.75))
    poly(b,x,y,P,s,t)
def palm(b,x,y,s,t):
    for i in range(-5,6): u=t+i*.27;ell(b,x+.55*s*math.cos(u),y+.55*s*math.sin(u),s*.52,s*.085,u)
a=lay(a,many(palm,[(30,60,52,.4),(150,20,52,2.0),(210,120,52,3.4),(90,150,52,5.2),(200,214,50,1.0)]),'#2f9a5a',1,.35);a=lay(a,many(palm,[(90,40,42,1.4),(20,170,44,5.6),(150,200,42,4.2),(222,40,40,2.6)]),'#8ccf4a',1,.35);a=lay(a,many(mon,[(120,96,24,.8),(40,116,20,3.2),(184,66,20,5.0),(110,222,20,2.2)]),'#f2673a',1,.35);save('tl',silk(a,18,.04))
W,H=48,40;CS=['#d8202a','#f2a71b','#1f7ac8','#2f9a4a','#e8482a','#f7cf3a','#2aa6c0'];img=flat('#d8202a')
for j in range(-1,8):
    for i in range(-1,7):
        c=CS[((i%5)*3+(j%6)*2)%7];cx,cy=i*W+(W/2 if j%2 else 0),j*H
        for ox in(0,240,-240):
            u=(X-cx-ox)/(W*.54);v=(Y-cy)/(H*1.45);e=np.clip((1-(np.abs(u)**2.2+np.clip(v,0,9)**2.6))*9,0,1)*(v>-.3)*(v<1.05)
            tex=1+.10*np.sin((v*9-np.abs(u)*3.2)*2*np.pi)-.35*np.clip(1-v*2.4,0,1)-.22*np.exp(-np.abs(u)*26);e=e[...,None];img=img*(1-e)+np.clip(rgb(c)*tex[...,None],0,255)*e
img=np.roll(img,0,0);save('fe',np.clip(img,0,255))
a=sh(flat('#16264f'),noise(1.2,1.2,19),.10);m=((np.abs(X-60)<9)|(np.abs(X-180)<9)).astype(np.float32);m2=((np.abs(X-60)<2)|(np.abs(X-180)<2)).astype(np.float32);a=put(a,m,'#d9a93a');a=put(a,m2,'#16264f')
def anc(b,x,y,s): C(b,x,y-.8*s,s*.18,1.8);poly(b,x,y,[(0,-.62),(0,.8)],s,0,2.4);poly(b,x,y,[(-.36,-.35),(.36,-.35)],s,0,2.2);cv2.ellipse(b,(int(2*x),int(2*y+.3*s)),(int(1.3*s),int(1.35*s)),0,15,165,255,5,cv2.LINE_AA)
a=put(a,many(anc,[(0,60,19),(120,0,19),(120,120,19),(0,180,19),(240,60,19),(240,180,19)]),'#e8bd55');save('nv',weave(a,.05))
a=flat('#ffffff')
for i,c in enumerate(['#e8303a','#ff8f2a','#ffd838','#45b758','#3a8ae0','#8f55cc']): a[i*40:(i+1)*40]=rgb(c)
save('rb',knit(a,.2))
# ---- duck
a=sh(flat('#1f6fc4'),noise(26,26,20),.06);DR=lambda b,x,y,s:(C(b,x,y,s),poly(b,x,y,[(-.94,-.3),(0,-2.0),(.94,-.3)],s));D=[(x*60+30*(y%2)+15,y*48+28,7 if (x+y)%2 else 9.5) for y in range(5) for x in range(4)]
D=[(x*60+30*(y%2)+15,y*60+34,7 if (x+y)%2 else 9.5) for y in range(4) for x in range(4)];a=lay(a,many(DR,D),'#a9e2fb',1,.3);a=put(a,many(lambda b,x,y,s:ell(b,x-.35*s,y+.1*s,s*.18,s*.4,.3),D),'#ffffff',.9);save('rd',sh(a,noise(.8,.8,7),.015))
m=((Y%40)<13).astype(np.float32);m=cv2.GaussianBlur(m,(0,0),.6);save('sm',weave(flat('#fbfaf5')*(1-m[...,None])+rgb('#1f56a8')*m[...,None],.07));m=((Y%60)<30).astype(np.float32);save('ss',knit(flat('#fbfaf5')*(1-m[...,None])+rgb('#1f4fa0')*m[...,None],.2))
a=sh(flat('#f26a14'),noise(16,16,21),.06);seam=np.exp(-((X%80)-40)**2/9);a=sh(a,-seam,.30);a=sh(a,np.exp(-((X%80)-30)**2/60),.07);m=(np.abs(Y%240-60)<15).astype(np.float32);a=put(a,m,'#eef1f0');a=put(a,(np.abs(Y%240-60)<4).astype(np.float32),'#c9d0d4');save('lv',weave(a,.04))
W=60;img=flat('#0f6aa8')
for j in range(-1,10):
    c=['#0f6aa8','#1f8fc8','#5cc0dc','#17789f'][j%4 if j>=0 else 3];y0=j*30+7*np.sin((X/120+j*.35)*4*np.pi);e=np.clip(Y-y0,0,1)[...,None]
    img=img*(1-e)+rgb(c)*e;f=np.clip(1-np.abs(Y-y0-2.5)/2.4,0,1)[...,None];img=img*(1-f)+np.array([252,250,244])*f
save('sw',silk(img,22,.04))
# bows, dyed from the photo of the pink one
p=cv2.imread('../an/it8/bop.png',-1).astype(np.float32);g=p[...,:3].max(2)
for n,c in(('bwp','#7a45c4'),('bwg','#2f9a45'),('bwy','#f2bd14')):
    k=rgb(c)/rgb(c).max();v=np.clip((g/np.percentile(g[p[...,3]>200],72))*rgb(c).max()/255,0,1.25)[...,None];o=p.copy();o[...,:3]=np.clip(k*255*np.minimum(v,1)+255*np.clip(v-1,0,1)*1.2,0,255);cv2.imwrite(f'it9/{n}.png',o.astype(np.uint8))
