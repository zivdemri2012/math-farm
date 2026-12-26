import cv2,numpy as np,random,math
N=240;rng=np.random.default_rng(5);random.seed(5);O='it8/'
def noise(sx,sy,seed=0):# periodic, mean 0, std 1
    r=np.random.default_rng(seed).normal(size=(N,N));fy=np.fft.fftfreq(N)[:,None];fx=np.fft.fftfreq(N)[None];g=np.exp(-2*(np.pi**2)*((fx*sx)**2+(fy*sy)**2));n=np.real(np.fft.ifft2(np.fft.fft2(r)*g));return (n-n.mean())/n.std()
Y,X=np.mgrid[:N,:N].astype(np.float32)
rgb=lambda h:np.array([int(h[i:i+2],16) for i in (5,3,1)],np.float32)
def flat(h): return np.ones((N,N,3),np.float32)*rgb(h)
def sh(img,m,k): return np.clip(img*(1+k*m[...,None]),0,255)
def weave(img,k=.07,p=3): return sh(img,np.sin(X*2*np.pi/p*1.0)*np.sin(Y*2*np.pi/p)+.7*noise(.6,.6,3),k)
def mask(draw,ss=4):# anti-aliased, wrapped mask
    m=np.zeros((N*3*ss//2*2//1,)*2,np.uint8) if 0 else np.zeros((N*3,N*3),np.uint8);b=cv2.resize(m,None,fx=2,fy=2)
    for dx in (0,1,2):
        for dy in (0,1,2): draw(b,dx*N*2,dy*N*2)
    b=b[N*2:N*4,N*2:N*4];return cv2.resize(b,(N,N),interpolation=cv2.INTER_AREA).astype(np.float32)/255
def star(b,x,y,r,a=0,n=5,k=.42):
    p=[(x*2+2*(r if i%2==0 else r*k)*math.cos(a-math.pi/2+i*math.pi/n),y*2+2*(r if i%2==0 else r*k)*math.sin(a-math.pi/2+i*math.pi/n)) for i in range(2*n)];cv2.fillPoly(b,[np.array(p,np.int32)],255,cv2.LINE_AA)
def heart(b,x,y,r,a=0):
    P=[]
    for i in range(60):
        t=i/60*2*math.pi;u=16*math.sin(t)**3;v=-(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t));P.append((2*x+2*r/16*(u*math.cos(a)-v*math.sin(a)),2*y+2*r/16*(u*math.sin(a)+v*math.cos(a))))
    cv2.fillPoly(b,[np.array(P,np.int32)],255,cv2.LINE_AA)
def moon(b,x,y,r,a=0):
    m=np.zeros_like(b);cv2.circle(m,(int(2*x),int(2*y)),int(2*r),255,-1,cv2.LINE_AA);cv2.circle(m,(int(2*x+r*1.0*math.cos(a)),int(2*y+r*1.0*math.sin(a))),int(1.62*r),0,-1,cv2.LINE_AA);np.maximum(b,m,out=b)
def put(img,m,h,op=1): c=rgb(h) if isinstance(h,str) else h;return img*(1-m[...,None]*op)+c*m[...,None]*op
def many(f,pts): 
    def d(b,ox,oy):
        for q in pts: f(b,q[0]+ox/2,q[1]+oy/2,*q[2:])
    return mask(d)
k=cv2.imread('/tmp/claude-0/s/158498998712/scratchpad/ph/dress/tk.jpg') 
if k is None:
    import glob;print(glob.glob('/tmp/claude-0/s/158498998712/scratchpad/ph/dress/*tk*'),glob.glob('/tmp/claude-0/s/158498998712/scratchpad/ph/**/tk*',recursive=True))
k=cv2.resize(k,(60,60),interpolation=cv2.INTER_AREA).astype(np.float32).mean(2);k=np.hstack([k,k[:,::-1]]);k=np.vstack([k,k[::-1]]);k=np.tile(k,(2,2));KN=(k-k.mean())/k.std()
knit=lambda img,q=.2:np.clip(img*(1+q*KN[...,None]),0,255)
def save(n,img): cv2.imwrite(f'{O}t_{n}.png',np.clip(img,0,255).astype(np.uint8))
# dog
s=noise(1.2,38,1)*.6+noise(6,60,2)*.6;save('he',sh(sh(flat('#c9182b'),s,.11),noise(.7,.7,4),.03))
save('ra',sh(sh(flat('#f7c415'),noise(26,26,6),.05),noise(.8,.8,7),.018))
st=((Y%48)<17).astype(np.float32);st=cv2.GaussianBlur(st,(0,0),.7);a=flat('#f4f1e8')*(1-st[...,None])+rgb('#1b2f5c')*st[...,None];save('sa',sh(a,np.sin(X*2*np.pi/4)*.6+.5*noise(.6,2,8),.06))
P=24;zig=np.abs((X%P)-P/2);hb=(np.sin((Y+zig*1.0)*2*np.pi/8)>0).astype(np.float32);hb=cv2.GaussianBlur(hb,(0,0),.6);a=flat('#6d4b32')*(1-hb[...,None])+rgb('#a98d6a')*hb[...,None]
for p,w,c in ((20,2,'#c8502a'),(140,2,'#d8b45a')):
    m=((np.abs(X-p)<w)|(np.abs(Y-p)<w)).astype(np.float32);a=put(a,m,c,.5)
save('tw',sh(a,noise(.8,.8,9)+.5*noise(3,3,10),.13))
a=flat('#c81e2a');dots=[(x*40+20*(y%2)+20,y*20+10,4.6 if (x+y)%2 else 3.2) for y in range(12) for x in range(6)];a=put(a,many(lambda b,x,y,r:cv2.circle(b,(int(2*x),int(2*y)),int(2*r),255,-1,cv2.LINE_AA),dots),'#fff7ee');a=put(a,many(lambda b,x,y,r:cv2.circle(b,(int(2*x),int(2*y)),int(2*r),255,2,cv2.LINE_AA),[(x*80+40*(y%2),y*40+20,11) for y in range(6) for x in range(3)]),'#fff7ee',.8);save('br',weave(a,.05))
a=flat('#1c3f7c');a=put(a,many(star,[(x*60+30*(y%2)+15,y*40+20,13,(x*7+y*3)%5*.3) for y in range(6) for x in range(4)]),'#ffffff');save('bs',weave(a,.05))
# cat
a=sh(flat('#141a52'),noise(24,24,11),.22);a=put(a,many(star,[(40,44,17,.2),(158,30,12,0),(206,110,18,.4),(96,132,13,.1),(24,176,12,.5),(150,196,18,-.2),(220,214,10,0)]),'#ffd45a');a=put(a,many(moon,[(110,66,20,-.5),(66,214,15,2.6)]),'#ffeaa6');a=put(a,many(lambda b,x,y,r:cv2.circle(b,(int(2*x),int(2*y)),max(1,int(2*r)),255,-1,cv2.LINE_AA),[(random.uniform(0,240),random.uniform(0,240),random.choice([.8,1.2,1.7])) for _ in range(70)]),'#e8ecff',.9);save('st',sh(a,noise(.7,2,12),.05))
a=sh(flat('#cf9550'),noise(20,20,13),.10);rs=[];tries=0
while len(rs)<30 and tries<4000:
    tries+=1;x,y=random.uniform(0,240),random.uniform(0,240)
    if all((min(abs(x-u),240-abs(x-u))**2+min(abs(y-v),240-abs(y-v))**2)>37**2 for u,v,_ in rs): rs.append((x,y,random.uniform(12,17)))
a=put(a,many(lambda b,x,y,r:cv2.circle(b,(int(2*x),int(2*y)),int(1.5*r),255,-1,cv2.LINE_AA),rs),'#a5662c',.8)
def ros(b,x,y,r):
    rr=random.Random(int(x*7%240)*31+int(y*5%240));q=rr.uniform(0,6.28)
    for i in range(4):
        a0=q+i*1.57+rr.uniform(-.2,.2);cv2.ellipse(b,(int(2*x),int(2*y)),(int(2*r),int(1.75*r)),math.degrees(q),math.degrees(a0),math.degrees(a0+rr.uniform(.8,1.25)),255,int(r*.62),cv2.LINE_AA)
def d(b,ox,oy):
    for i,(x,y,r) in enumerate(rs):
        rr=random.Random(i);q=rr.uniform(0,6.28)
        n=rr.choice([3,4,4,5])
        for j in range(n):
            a0=q+j*6.283/n+rr.uniform(-.28,.28);rd=2*r*rr.uniform(.86,1.1);w=r*rr.uniform(.9,1.45);P=[]
            for z in range(14):
                u=z*6.283/14;e=1+rr.uniform(-.22,.22);px,py=w*math.cos(u)*e,w*.52*math.sin(u)*e;v=a0+math.pi/2;P.append((2*x+ox+rd*math.cos(a0)+px*math.cos(v)-py*math.sin(v),2*y+oy+rd*.88*math.sin(a0)+px*math.sin(v)+py*math.cos(v)))
            cv2.fillPoly(b,[np.array(P,np.int32)],255,cv2.LINE_AA)
a=put(a,mask(d),'#2a170c');save('le',sh(a,noise(.6,3.2,14),.09))
a=sh(flat('#f7a9c4'),noise(1.4,34,15),.05);a=put(a,many(heart,[(x*80+40*(y%2)+20,y*60+30,17 if (x+y)%2 else 12,(-.25 if x%2 else .2)) for y in range(4) for x in range(3)]),'#d1183f');save('hr',sh(a,noise(.7,.7,16),.03))
FS=None
def fleur(b,x,y,s):
    global FS
    if FS is None:
        g=np.zeros((400,400),np.uint8);f=lambda P:cv2.fillPoly(g,[np.array(P,np.int32)],255,cv2.LINE_AA)
        def bz(p0,p1,p2,p3,n=24): return [tuple((1-t)**3*np.array(p0)+3*(1-t)**2*t*np.array(p1)+3*(1-t)*t*t*np.array(p2)+t**3*np.array(p3)) for t in np.linspace(0,1,n)]
        f(bz((200,20),(170,80),(150,130),(182,232))+[(200,232),(200,20)])
        f(bz((178,232),(150,150),(60,90),(30,170))+bz((30,170),(24,214),(70,226),(84,196))+bz((84,196),(60,196),(62,160),(92,166))+bz((92,166),(130,176),(140,210),(150,240)))
        f([(120,240),(200,240),(200,270),(120,270)]);f(bz((184,270),(180,310),(150,330),(120,330))+bz((120,330),(150,350),(180,340),(200,384))+[(200,270)])
        g=np.maximum(g,g[:,::-1]);FS=g
    w=int(4*s);q=cv2.resize(FS,(w,w),interpolation=cv2.INTER_AREA);x0,y0=int(2*x-w/2),int(2*y-w/2)
    X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(b.shape[1],x0+w),min(b.shape[0],y0+w)
    if X1>X0 and Y1>Y0: b[Y0:Y1,X0:X1]=np.maximum(b[Y0:Y1,X0:X1],q[Y0-y0:Y1-y0,X0-x0:X1-x0])
a=sh(flat('#1c3fa6'),noise(20,20,17),.16);a=put(a,many(fleur,[(x*80+40*(y%2)+20,y*60+28,19) for y in range(4) for x in range(3)]),'#f0c04a');save('mu',sh(a,noise(.7,1.6,18),.06))
# cow
def ging(c,q=40):
    v=((X%q)<q/2).astype(np.float32);h=((Y%q)<q/2).astype(np.float32);t=cv2.GaussianBlur((v+h)/2,(0,0),.5)[...,None];return flat('#fbf7ee')*(1-t)+rgb(c)*t
save('pi',weave(ging('#cf1f2e',60),.07));save('gi',weave(ging('#2357b5',34),.07))
fl={n:cv2.imread(f'it8/fl_{n}.png',-1).astype(np.float32) for n in ('dw','dy','sf','pk','pu','or','wh','rd')}
def sprite(img,n,x,y,w,ang):
    s=fl[n];M=cv2.getRotationMatrix2D((75,75),ang,w/150);M[0,2]+=w/2-75;M[1,2]+=w/2-75;q=s.copy();q[...,:3]*=q[...,3:]/255;q=cv2.warpAffine(q,M,(int(w),int(w)),flags=cv2.INTER_AREA);A=q[...,3:]/255;g=cv2.GaussianBlur(A[...,0],(0,0),2)
    for i in range(int(w)):
        for j in range(int(w)):
            yy,xx=(int(y-w/2)+i)%N,(int(x-w/2)+j)%N;ys=(yy+2)%N;img[ys,xx]*=1-.22*g[i,j]
    for i in range(int(w)):
        for j in range(int(w)):
            yy,xx=(int(y-w/2)+i)%N,(int(x-w/2)+j)%N;img[yy,xx]=img[yy,xx]*(1-A[i,j,0])+q[i,j,:3]
    return img
a=sh(flat('#4d9a3f'),noise(1.2,7,19),.13);a=sh(a,noise(12,12,20),.08)
for i,(x,y,w) in enumerate([(40,40,58),(150,30,48),(214,96,60),(96,112,62),(24,160,46),(170,170,64),(90,210,50),(222,222,44),(60,90,30),(140,96,28),(120,170,28),(200,30,30)]): a=sprite(a,'dw',x,y,w,i*47)
save('da',a)
a=sh(flat('#12a3a8'),noise(16,16,21),.08)
def lf(b,x,y,r,t): cv2.ellipse(b,(int(2*x),int(2*y)),(int(2*r),int(.62*r)),math.degrees(t),0,360,255,-1,cv2.LINE_AA)
a=put(a,many(lf,[(30+60*i%240,(40+97*i)%240,30,i*1.1) for i in range(11)]),'#0b6a5c');a=put(a,many(lf,[((70+83*i)%240,(10+61*i)%240,24,i*.8+.5) for i in range(9)]),'#6fd08a')
for i,(n,x,y,w) in enumerate([('pk',46,46,82),('or',170,40,74),('wh',110,120,70),('rd',214,140,80),('dy',40,176,72),('pu',140,206,78)]): a=sprite(a,n,x,y,w,i*61)
save('ha',weave(a,.03))
tw=np.sin((X+Y)*2*np.pi/6);a=sh(flat('#33598f'),tw,.10);a=sh(a,noise(.6,5,22)*.6+noise(18,18,23)*.6,.12)
for p in (118,): 
    m=((np.abs(X-p)<1.6)&((Y%14)<9)).astype(np.float32);m=np.maximum(m,((np.abs(X-p-9)<1.6)&((Y%14)<9)).astype(np.float32));a=sh(a,-((np.abs(X-p-4.5)<9)).astype(np.float32),.10);a=put(a,cv2.GaussianBlur(m,(0,0),.5),'#f0a437',.95)
save('de',a)
# sheep
def flake(b,x,y,r):
    for i in range(6):
        t=i*math.pi/3;c,s=math.cos(t),math.sin(t);cv2.line(b,(int(2*x),int(2*y)),(int(2*x+2*r*c),int(2*y+2*r*s)),255,max(2,int(r*.24)),cv2.LINE_AA)
        for q in (.55,.8):
            for e in (-1,1):
                u=t+e*.9;cv2.line(b,(int(2*x+2*r*q*c),int(2*y+2*r*q*s)),(int(2*x+2*r*q*c+.62*r*math.cos(u)),int(2*y+2*r*q*s+.62*r*math.sin(u))),255,max(2,int(r*.18)),cv2.LINE_AA)
a=flat('#b3202e');bnd=((Y%120)>104).astype(np.float32);a=put(a,bnd,'#f6f0e4');zz=(np.abs((X%24)-12)*1.0+(Y%120)-90);a=put(a,((zz>0)&(zz<5)).astype(np.float32),'#f6f0e4');zz2=((Y%120)-10-np.abs((X%24)-12));a=put(a,((zz2>-12)&(zz2<-7)).astype(np.float32),'#f6f0e4');a=put(a,many(flake,[(x*80+40*(y%2)+20,y*120+52,21) for y in range(2) for x in range(3)]),'#fbf6ec');save('no',knit(a,.22))
a=flat('#9cc4ee');a=put(a,many(moon,[(50,50,20,-.4),(170,170,20,-.4)]),'#fff6cf');a=put(a,many(star,[(130,34,11,.2),(206,70,14,.1),(100,110,13,-.2),(20,132,10,.3),(66,190,14,.1),(120,222,10,0),(226,214,11,.2),(170,106,9,0)]),'#fffdf2');a=put(a,many(star,[(150,66,7,.2),(36,96,7,.1),(216,136,7,-.2),(96,160,7,.3)]),'#ffd76a');save('pj',sh(a,noise(.9,.9,24)+.8*noise(3,3,25),.045))
cs=['#ff8fba','#ffe06a','#7fdcab','#82baff','#bd95f0','#ffb377'];a=flat('#ffffff')
for i,c in enumerate(cs): a[i*40:(i+1)*40]=rgb(c)
save('ps',knit(a,.2))
pc=[('#f39ab5','dot'),('#8cc6ec','gin'),('#ffe08a','plain'),('#a5d9a0','dot'),('#d9b3ee','str'),('#ffb98a','plain'),('#7fc6bf','str'),('#f6c1d6','gin'),('#c7dd8a','dot')];a=flat('#ffffff')
for i in range(3):
    for j in range(3):
        c,ty=pc[(i*3+j)];y0,x0=i*80,j*80;b=np.ones((80,80,3),np.float32)*rgb(c);yy,xx=np.mgrid[:80,:80]
        if ty=='dot': m=(((xx%20)-10)**2+((yy%20)-10)**2<14).astype(np.float32);b=b*(1-m[...,None]*.85)+255*m[...,None]*.85
        if ty=='gin': m=(((xx%16)<8).astype(np.float32)+((yy%16)<8))/2;b=b*(1-m[...,None]*.6)+255*m[...,None]*.6
        if ty=='str': m=((xx+yy)%16<5).astype(np.float32);b=b*(1-m[...,None]*.75)+255*m[...,None]*.75
        e=np.minimum(np.minimum(xx,79-xx),np.minimum(yy,79-yy));b*=(1-.28*np.exp(-e/2.4))[...,None];q=((np.abs(e-6)<.9)&(((xx+yy)%9)<5));b[q]=250;a[y0:y0+80,x0:x0+80]=b
save('pa',weave(sh(a,noise(9,9,26),.05),.05))
a=flat('#ff86b2');w=(noise(14,3,27)>.55).astype(np.float32);a=put(a,cv2.GaussianBlur(w,(0,0),2),'#fff8fb');save('cp',knit(a,.2))
a=flat('#3b7fc4');a=put(a,many(flake,[(x*80+40*(y%2)+20,y*60+30,19) for y in range(4) for x in range(3)]),'#ffffff');save('sn',knit(a,.2))
# leather for the collars, from the real photos
save('lb',sh(sh(flat('#8a4a26'),noise(1.6,1.6,31),.10),noise(9,9,32),.09))
for n,f,bx in (('lg','it2/collar_b3aa335a667394e8.jpg',(120,640,130)),):
    p=cv2.imread(f)
    x,y,w=bx;c=cv2.resize(p[y:y+w,x:x+w],(120,120)).astype(np.float32);c=c-cv2.GaussianBlur(c,(0,0),18)+c.mean((0,1));c=np.hstack([c,c[:,::-1]]);c=np.vstack([c,c[::-1]]);save(n,c)
save('lr',sh(sh(flat('#a3182a'),noise(1.6,1.6,28),.09),noise(9,9,29),.07))
import glob,os
T=[]
for f in sorted(glob.glob('it8/t_*.png')):
    a=cv2.imread(f);v=np.tile(a,(2,2,1))[:300,:300];v=cv2.resize(v,(230,230),interpolation=cv2.INTER_AREA);v=cv2.copyMakeBorder(v,0,22,0,8,cv2.BORDER_CONSTANT,value=(230,230,230));cv2.putText(v,os.path.basename(f)[2:-4],(4,246),0,.5,(0,0,0),1,cv2.LINE_AA);T.append(v)
while len(T)%9:T.append(T[0]*0+90)
cv2.imwrite('s_t8.jpg',cv2.vconcat([cv2.hconcat(T[i:i+9]) for i in range(0,len(T),9)]),[1,88]);print(len(T))
