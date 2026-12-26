import cv2,numpy as np,sys,os
W,H=1000,660
# id, scale, head-top point in the photo, where it lands on the canvas, contact shadow y (or 0)
C={
'dog':[('1d8e818f5b6fa57b',.95,(575,96),(470,212),0),('28bce0f777dde437',.9,(506,176),(500,206),0),('0053d29a7c0a2938',1.0,(590,207),(480,214),0),('979a2a1db196c6e3',.75,(377,351),(500,212),0),('b0512831be89e7ec',1.0,(680,96),(560,212),0),('1bec20990cc0e598',1.0,(395,100),(400,212),0),('f5e50e02c7e22c5f',1.08,(383,170),(420,212),0)],
'cat':[('a88d9da7c242c0af',.72,(545,88),(490,214),0),('d4a47e6d8dbb3e41',.96,(500,189),(450,212),0),('144731d34c7fc64a',1.12,(490,272),(520,212),1),('e73beeec8f62cfa2',.77,(505,165),(500,206),0),('ce08d5f9c192c1f8',.95,(315,270),(480,212),0),('d4d47ce986ee8f20',1.25,(405,185),(490,212),0),('c1079b8b9dd15af2',.96,(565,285),(500,212),0)],
'cow':[('0e9a42597f2861b3',1.5,(686,129),(500,212),0),('51942081dbaab1de',.86,(506,78),(470,206),1),('7d8e3b8e4a916187',1.45,(608,166),(520,212),0),('8717a483a0156955',.95,(456,191),(420,212),0),('6bada46302fca3d5',1.08,(221,211),(650,212),0),('14ab45230966dab7',1.06,(506,315),(410,214),0),('57ddea7acfaa2f2d',1.2,(513,72),(500,206),0)],
'sheep':[('61eddcfb26ded6fd',1.6,(690,152),(470,212),0),('8831d75759c88a60',.85,(546,129),(480,212),0),('75f6944466291056',1.75,(571,238),(560,206),0),('0b8b0d1fae0c14d6',1.6,(659,260),(400,212),0),('c2fe1a41b2962df9',1.05,(238,86),(420,214),0),('f5b4f737fc34a333',1.3,(645,78),(560,212),0),('efe693e0f5def5d5',1.35,(739,76),(560,212),0)]}
def erase(a,poly,soft=5):
    m=np.zeros(a.shape[:2],np.uint8);cv2.fillPoly(m,[np.array(poly,np.int32)],255);m=cv2.GaussianBlur(m,(soft,soft),0)/255.;a[...,3]*=1-m
def fix(i,a):
    k=i[:4]
    if k=='e73b':
        erase(a,[(686,180),(790,180),(790,520),(704,520),(690,560),(688,470),(691,400),(684,330),(680,270)],9)
        b,g,r=[a[...,j] for j in range(3)];blue=np.clip((b-r-18)/22,0,1);al=a[...,3];ed=cv2.erode((al>200).astype(np.uint8),np.ones((3,3)),iterations=28);blue=blue*(1-ed);a[...,3]=al*(1-cv2.GaussianBlur(blue.astype(np.float32),(3,3),0))
    if k=='ce08':
        c=a[...,:3];l=c/255.;l=l**.66;g=l.mean(2,keepdims=True);l=g+(l-g)*.7;l*=np.array([1.0,.98,1.04]);a[...,:3]=np.clip(l*255*1.12,0,255)
    if k=='57dd':# only the dark cow stays, the brown ones behind it go
        b,r=a[...,0],a[...,2];h,w=b.shape;X,Y=np.meshgrid(np.arange(w),np.arange(h));z=((X>652)&(Y>60))|((X<428)&(Y>262));z=z&~((X>390)&(X<720)&(Y>440))
        q=np.clip((cv2.GaussianBlur(r-b,(0,0),2)-22)/22,0,1);q=np.maximum(q,((X>742)|(X<352)).astype(np.float32));q=cv2.morphologyEx((q*z).astype(np.float32),cv2.MORPH_CLOSE,np.ones((15,15)));a[...,3]*=1-cv2.GaussianBlur(q,(0,0),1.5)
        erase(a,[(654,88),(800,88),(800,205),(708,205),(692,180),(664,142),(653,120)],3)
    if k=='1d8e':# violet reflection in the eyes -> dark brown
        for ex,ey in ((531,225),(642,225)):
            h,w=a.shape[:2];X,Y=np.meshgrid(np.arange(w),np.arange(h));z=np.clip((26-np.hypot(X-ex,Y-ey))/6,0,1);b,g,r=a[...,0],a[...,1],a[...,2];v=np.clip((b-np.maximum(r,g)*1.02)/14,0,1)*z;l=(r+g+b)/3
            for j,c in enumerate((.30,.42,.62)): a[...,j]=a[...,j]*(1-v)+l*c*v
    if k=='f5e5':# very orange evening light -> closer to daylight
        l=(a[...,:3]/255.)**.8;g=l.mean(2,keepdims=True);l=g+(l-g)*.62;l*=np.array([1.12,1.02,.97]);a[...,:3]=np.clip(l*255*1.05,0,255)
    return a
def frame(an,k):
    i,s,(hx,hy),(cx,cy),sh=C[an][k];f=f'{an}_{i}'
    a=fix(i,cv2.imread(f'cut/{f}.png',cv2.IMREAD_UNCHANGED).astype(np.float32));raw=a.copy()
    a[...,:3]*=a[...,3:]/255
    ox,oy=cx-hx*s,cy-hy*s;M=np.float32([[s,0,ox],[0,s,oy]])
    o=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC,borderValue=(0,0,0,0));o=np.clip(o,0,255)
    al=np.maximum(o[...,3:],1e-3);o[...,:3]=np.clip(o[...,:3]*255/al,0,255);o[...,3]=np.clip((o[...,3]-26)*255/215,0,255)
    if s>1.2: g=cv2.GaussianBlur(o[...,:3],(0,0),1.6);o[...,:3]=np.clip(o[...,:3]+(o[...,:3]-g)*.55,0,255)
    cv2.imwrite(f'dress/{an}_h{k}.png',o.astype(np.uint8))
    p=cv2.imread(f'src/{f}.jpg');m=(cv2.imread(f'cut/{f}.png',cv2.IMREAD_UNCHANGED)[...,3]>20).astype(np.uint8)*255
    p=cv2.resize(p,(150,150*p.shape[0]//p.shape[1]),interpolation=cv2.INTER_AREA);m=cv2.dilate(cv2.resize(m,(p.shape[1],p.shape[0]),interpolation=cv2.INTER_AREA),np.ones((7,7)));m=(m>10).astype(np.uint8)*255
    p=cv2.inpaint(p,m,5,cv2.INPAINT_TELEA);hh=min(p.shape[0],100);t=(p.shape[0]-hh)//3 if p.shape[0]>110 else 0;p=cv2.resize(p[t:t+hh],(150,100));p=cv2.GaussianBlur(p,(0,0),4.5).astype(np.float32)
    if i[:4]=='f5e5': q=(p/255.)**.8;g=q.mean(2,keepdims=True);p=np.clip((g+(q-g)*.6)*np.array([1.1,1.02,.98])*255,0,255).astype(np.float32)
    if p.mean()<60: p=np.clip(p*1.5+18,0,255)
    if sh:# soft shadow under the paws, so that it does not float
        A=cv2.resize(o[...,3],(167,110),interpolation=cv2.INTER_AREA)[:100,8:158]/255;q=np.zeros((130,150),np.float32);q[8:108]=A;q=cv2.GaussianBlur(q,(0,0),5)[:100];p*=(1-.55*q[...,None])
    p=p.astype(np.uint8);cv2.imwrite(f'dress/{an}_p{k}.jpg',p,[1,82])
    v=cv2.resize(p,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32);A=o[...,3:]/255;v=np.ascontiguousarray((v*(1-A)+o[...,:3]*A).clip(0,255).astype(np.uint8))
    for x in range(0,W,50): cv2.line(v,(x,0),(x,H),(255,255,255) if x%100==0 else (150,150,150),1)
    for y in range(0,H,50): cv2.line(v,(0,y),(W,y),(255,255,255) if y%100==0 else (150,150,150),1)
    for x in range(0,W,100): cv2.putText(v,str(x),(x+2,14),0,.55,(0,255,255),2)
    for y in range(100,H,100): cv2.putText(v,str(y),(2,y-3),0,.55,(0,255,255),2)
    cv2.rectangle(v,(50,0),(950,600),(0,0,255),2);cv2.putText(v,f'{an} {k} {i[:4]}',(700,640),0,1,(0,0,255),2);cv2.imwrite(f'dress/{an}_g{k}.jpg',v)
if __name__=='__main__':
    an=sys.argv[1];ks=[int(x) for x in sys.argv[2:]] or range(len(C[an]))
    for k in ks: frame(an,k)
