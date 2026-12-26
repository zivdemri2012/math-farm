import cv2,numpy as np,os,random
O='it8/'
def load(n): return cv2.imread(n if '/' in n else f'cut/{n}.png',cv2.IMREAD_UNCHANGED).astype(np.float32)
def er(a,*ps,soft=3):
    for p in ps:
        m=np.zeros(a.shape[:2],np.uint8);cv2.fillPoly(m,[np.array(p,np.int32)],255);a[...,3]*=1-cv2.GaussianBlur(m,(soft,soft),0)/255.
    return a
def tight(a): a[...,3]=np.clip((a[...,3]-26)*255/215,0,255);return a
def rot(a,d):
    a=a.copy();a[...,:3]*=a[...,3:]/255;h,w=a.shape[:2];M=cv2.getRotationMatrix2D((w/2,h/2),-d,1);c,s=abs(M[0,0]),abs(M[0,1]);W,H=int(h*s+w*c),int(h*c+w*s);M[0,2]+=W/2-w/2;M[1,2]+=H/2-h/2
    o=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_CUBIC);o=np.clip(o,0,255);o[...,:3]=np.clip(o[...,:3]*255/np.maximum(o[...,3:],1e-3),0,255);return o
def crop(a,p=2):
    # keep the biggest blob only
    m=(a[...,3]>40).astype(np.uint8);n,l,st,_=cv2.connectedComponentsWithStats(m);
    if n>2:
        big=1+np.argmax(st[1:,4]);keep=np.isin(l,[i for i in range(1,n) if st[i,4]>.02*st[big,4]]);a[...,3]*=cv2.dilate(keep.astype(np.uint8),np.ones((5,5)))
    ys,xs=np.where(a[...,3]>12);return a[max(0,ys.min()-p):ys.max()+p+1,max(0,xs.min()-p):xs.max()+p+1]
def size(a,w,sy=1):
    a=a.copy();a[...,:3]*=a[...,3:]/255;s=w/a.shape[1];o=cv2.resize(a,(w,max(1,round(a.shape[0]*s*sy))),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC);o=np.clip(o,0,255);o[...,:3]=np.clip(o[...,:3]*255/np.maximum(o[...,3:],1e-3),0,255);return o
def sharp(a,k=.5): g=cv2.GaussianBlur(a[...,:3],(0,0),1.1);a[...,:3]=np.clip(a[...,:3]+(a[...,:3]-g)*k,0,255);return a
def save(k,a,w=340,sy=1,sh=.5): a=sharp(size(crop(tight(a)),w,sy),sh);cv2.imwrite(f'{O}{k}.png',a.astype(np.uint8));return a
def hsv(a,h=0,s=1,v=1,g=1):
    x=cv2.cvtColor(np.clip(a[...,:3],0,255).astype(np.uint8),cv2.COLOR_BGR2HSV).astype(np.float32);x[...,0]=(x[...,0]+h/2)%180;x[...,1]=np.clip(x[...,1]*s,0,255);x[...,2]=np.clip(255*(x[...,2]/255)**g*v,0,255);a=a.copy();a[...,:3]=cv2.cvtColor(x.astype(np.uint8),cv2.COLOR_HSV2BGR);return a
# ---- dog
a=load('z_cowboy_f7d38899e430b3c9');er(a,[(255,668),(300,668),(400,666),(500,659),(620,641),(660,820),(240,820)],[(320,0),(390,0),(384,16),(338,38),(320,44)]);a=rot(a,6);l=a[...,:3].mean(2,keepdims=True)/255;l=np.clip(l*3.2,0,1)**.8;a[...,:3]=np.clip(np.array([96,88,84])*(.25+l*2.1),0,255);save('det',a)
a=load('z_hat_cc2fc2f77ec703e5');m=np.zeros(a.shape[:2],np.uint8);cv2.fillPoly(m,[np.array([(248,560),(345,555),(345,605),(306,650),(298,715),(250,715)],np.int32)],1);m=cv2.dilate((m&(a[...,:3].max(2)>120)).astype(np.uint8),np.ones((9,9)));a[...,:3]=cv2.inpaint(a[...,:3].astype(np.uint8),m,7,cv2.INPAINT_TELEA);er(a,[(322,690),(650,690),(650,1024),(322,1024)],[(630,846),(690,822),(1000,830),(1000,1024),(630,1024)],[(296,824),(330,796),(420,1024),(180,1024)],[(500,545),(535,545),(535,700),(500,700)]);save('avi',hsv(a,0,1,1.25,.85),360,.86)
save('pol',load('z_hat_beffa3cf1486f7b8'))
save('fir',rot(load('z_fire_fc1b7d2ca5a3d153'),-4),330)
save('she',rot(load('z_cowboy_705e6b544745c7e4'),9))
S='/tmp/claude-0/s/158498998712/scratchpad/ph/dress/i/'
save('grn',load(S+'green.png'))
a=load(S+'cat.png');h,w=a.shape[:2];z=np.zeros((h,w),np.uint8);cv2.fillPoly(z,[np.array([[8,16],[20,16],[78,46],[98,72],[40,112],[16,100]],np.int32)],255);m=(cv2.morphologyEx((a[...,3]>120).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((75,75)))&(z>0));pk=a[60:75,w-52:w-30,:3].mean((0,1));hole=m*(a[...,3]<160);a[hole>0,:3]=a[hole>0,:3]*0+np.array([128,96,196])*.8;a[m>0,3]=255;er(a,[(w*.62,h-14),(w,h-22),(w,h),(w*.62,h)]);save('cat',a,330)
# ---- cat
a=load('z_cowboy_ea125ffb737deb95');save('out',rot(a,13))
save('tur',load('z_tiara_ca10ce83e9f7f4de'))
a=load('z_tiara_b6987d0e57277c61');er(a,[(0,420),(232,380),(260,440),(200,520),(0,560)],[(815,330),(845,300),(900,300),(900,470),(800,470),(820,400)]);save('eme',rot(a,-2))
save('gli',rot(load('z_sunhat_97d27c40d713229e'),15))
a=load('z_tie_6c6c11b90a76c115');er(a,[(0,250),(56,268),(55,372),(0,390)],[(699,275),(768,265),(768,405),(695,388)],[(318,0),(434,0),(421,150),(402,244),(392,266),(330,272),(310,264)],[(374,455),(388,440),(394,560),(404,1024),(276,1024),(292,935),(318,880),(335,800),(345,700),(356,600)]);save('bow',a,330);save('bok',hsv(a,0,.12,.33,.8),330);save('bop',hsv(a,-28,.52,1.12,.72),330)
# ---- cow
a=load('z_Tstraw_1a72d439c943ddd6');ys,xs=np.where(a[...,3]>40);er(a,[(xs.min(),ys.max()-42),(xs.min()+(xs.max()-xs.min())*.30,ys.max()-42),(xs.min()+(xs.max()-xs.min())*.30,ys.max()+5),(xs.min(),ys.max()+5)]);save('str',a,350)
a=load('z_Tsomb_6bd333c948a9076e');h,w=a.shape[:2];Y,X=np.mgrid[:h,:w];a[...,3]*=((Y<238)|(((X-441)/181)**2+((Y-236)/71)**2<1));save('som',a,350)
a=load('z_sunhat_bfd43927cfd0e239');er(a,[(300,441),(345,442),(400,440),(460,431),(520,411),(572,387),(612,360),(642,335),(660,305),(661,280),(980,280),(980,660),(300,660)]);save('pit',rot(a,-2))
fl={'dw':'z_daisy_a8379580d2f08edd','dy':'z_daisy_acdb90f8786b71eb','sf':'z_sunflower_a770ce8a8d0d34fc'}
F={}
for k,n in fl.items():
    a=load(n)
    if k=='dw':
        ys,xs=np.where(a[...,3]>40);R=(xs.max()-xs.min())/2;cx,cy=(xs.max()+xs.min())/2,ys.max()-R*1.0;Y,X=np.mgrid[:a.shape[0],:a.shape[1]];a[...,3]*=np.clip((R*.99-np.hypot(X-cx,Y-cy))/2,0,1)
    a=crop(tight(a));h,w=a.shape[:2];q=max(h,w);b=np.zeros((q,q,4),np.float32);b[(q-h)//2:(q-h)//2+h,(q-w)//2:(q-w)//2+w]=a;F[k]=sharp(size(b,150))
F['pk']=hsv(F['dy'],-52,.62,1.05,.9);F['pu']=hsv(F['dy'],-128,.6,.95,.9);F['or']=hsv(F['dy'],-22,1,1.02);F['wh']=hsv(F['dy'],0,.12,1.05,.8);F['rd']=hsv(F['dy'],-48,1.02,.85)
for k in F: cv2.imwrite(f'{O}fl_{k}.png',F[k].astype(np.uint8))
def paste(c,s,x,y,w,ang=0,lt=1):
    s=rot(size(s,w),ang);h,ww=s.shape[:2];x0,y0=int(x-ww/2),int(y-h/2);X0,Y0=max(0,x0),max(0,y0);X1,Y1=min(c.shape[1],x0+ww),min(c.shape[0],y0+h)
    if X1<=X0 or Y1<=Y0:return
    q=s[Y0-y0:Y1-y0,X0-x0:X1-x0];r=c[Y0:Y1,X0:X1];sh=cv2.GaussianBlur(s[...,3],(0,0),3.2);sh=np.roll(sh,4,0)[Y0-y0:Y1-y0,X0-x0:X1-x0]/255*.55
    # soft shadow only over what is already there
    r[...,:3]*=1-(sh*(r[...,3]>0))[...,None];A=q[...,3:]/255;B=r[...,3:]/255;o=A+B*(1-A);r[...,:3]=np.where(o>0,(q[...,:3]*lt*A+r[...,:3]*B*(1-A))/np.maximum(o,1e-3),0);r[...,3:]=o*255
def leaf(w,c=(52,120,66)):
    h=w//2;a=np.zeros((h*4,w*4,4),np.float32);cv2.ellipse(a,(w*2,h*2),(w*2-4,h*2-8),0,0,360,(*c,255),-1,cv2.LINE_AA);X=np.linspace(-1,1,w*4);Y=np.linspace(-1,1,h*4)[:,None];d=np.abs(Y)**.7;tip=(np.abs(Y)<(1-X**2)**.9);a[...,3]*=tip;a[...,:3]*=(.72+.5*d*(Y<0)+.18*(1-np.abs(X)))[...,None];cv2.line(a,(6,h*2),(w*4-6,h*2),(70,160,100,255),5,cv2.LINE_AA);a[...,3]*=tip;return size(np.clip(a,0,255),w)
def wreath(k,fs,seed,big=100):
    random.seed(seed);c=np.zeros((300,760,4),np.float32);P=lambda t:(380+318*np.sin(t),20+158*np.cos(t)**.8 if np.cos(t)>0 else 20)
    for i in range(34):
        t=-1.45+i*2.9/33;x,y=P(t);paste(c,leaf(70,random.choice([(52,120,66),(40,104,52),(66,140,84)])),x+random.uniform(-8,8),y+random.choice([-26,24,0])+random.uniform(-6,6)+14,70,random.uniform(-80,80))
    od=sorted(range(11),key=lambda i:-abs(i-5))
    for i in od:
        t=-1.38+i*2.76/10;x,y=P(t);w=int(big*(.84+.30*np.cos(t)));paste(c,F[fs[i%len(fs)]],x,y+14+random.uniform(-7,7),w,random.uniform(0,360),1.0)
    save(k,c,360,1,.35)
wreath('dai',['dw'],3);wreath('mix',['pk','wh','or','pu','dy'],5,108)
a=rot(load('z_Tsunhat_66527a75006cc40a'),15);a=size(crop(tight(a)),700);pad=np.zeros((a.shape[0]+60,a.shape[1],4),np.float32);pad[30:-30]=a;H=pad.shape[0];sf=size(crop(tight(load(fl['sf']))),300);paste(pad,leaf(110),470,H*.60,110,-150);paste(pad,leaf(110),300,H*.60,110,-20);paste(pad,sf,385,H*.55,190,10);save('sun',pad,350)
# ---- sheep
save('bwb',load('z_hat_0e3407d7288bbf34'),320);save('otb',load('z_hat_23056f3d22960941'),330)
a=load('z_hat_d046f6b1b8299dba');er(a,[(60,858),(110,860),(200,861),(300,865),(400,869),(500,868),(610,861),(660,864),(660,1024),(60,1024)]);save('tri',a,320,.86)
a=load('z_Tknit_c532a7b7bf1dc558');er(a,[(200,590),(290,575),(345,556),(640,556),(700,560),(720,600),(760,1024),(200,1024)]);save('ear',a,340)
save('pht',load('z_tiara_381881ef24574958'))
from glob import glob
T=[]
for f in sorted(glob(O+'*.png')):
    a=cv2.imread(f,-1).astype(np.float32);A=a[...,3:]/255;v=(a[...,:3]*A+np.array([170,176,150])*(1-A)).astype(np.uint8);s=min(290/v.shape[1],230/v.shape[0],1);v=cv2.resize(v,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);c=np.full((262,300,3),(170,176,150),np.uint8);c[:v.shape[0],:v.shape[1]]=v;cv2.putText(c,os.path.basename(f)[:-4]+f' {a.shape[1]}x{a.shape[0]}',(4,256),0,.5,(0,0,0),1,cv2.LINE_AA);T.append(c)
while len(T)%8:T.append(T[0]*0+90)
cv2.imwrite('s_it8.jpg',cv2.vconcat([cv2.hconcat(T[i:i+8]) for i in range(0,len(T),8)]),[1,88])
