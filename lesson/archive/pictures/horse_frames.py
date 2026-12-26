import cv2,numpy as np
W,H=1000,660
def load(i): return cv2.imread(f'cut/B_{i}.png',cv2.IMREAD_UNCHANGED).astype(np.float32)
def prem(a): a=a.copy(); a[...,:3]*=a[...,3:]/255; return a
def stretch(a,x0,x1,n,left=False):
    # columns spread out gradually, so there is no visible seam
    if left: return stretch(a[:,::-1],a.shape[1]-x1,a.shape[1]-x0,n)[:,::-1].copy()
    L=x1-x0-1;u=np.arange(n)/n;src=x0+L*(1-(1-u)**(n/L));H0=a.shape[0]
    mx=np.tile(src.astype(np.float32),(H0,1));my=np.tile(np.arange(H0,dtype=np.float32)[:,None],(1,n))
    t=cv2.remap(a,mx,my,cv2.INTER_CUBIC);b=cv2.remap(cv2.GaussianBlur(a,(0,0),6),mx,my,cv2.INTER_CUBIC)
    b[...,:3]*=(t[...,3]/np.maximum(b[...,3],1)).clip(0,1.3)[...,None];b[...,3]=t[...,3]
    w=np.clip(u*3,0,1)[None,:,None];t=t*(1-w)+b*w
    nz=cv2.GaussianBlur(np.random.default_rng(3).normal(0,1,t.shape[:2]).astype(np.float32),(0,0),1.1)*16
    t[...,:3]+=nz[...,None]*(t[...,3:]/255)*w
    return np.concatenate([a[:,:x0],t.astype(np.float32)],1)
def erase(a,poly):
    m=np.zeros(a.shape[:2],np.uint8);cv2.fillPoly(m,[np.array(poly,np.int32)],255);m=cv2.GaussianBlur(m,(5,5),0)/255.;a[...,3]*=1-m
C=[('06c17b79bde56cd3',.76,0,43,135,None,None),
('9ade6cee425f7bf8',.62,46,46,110,(712,785,330),None),
('6e2b4fbbf9e49944',1.0,0,387,130,None,None),
('adf7c8a6104d1d7c',.5,0,0,118,(0,60,400,True),None),
('d8766f5ce909e95c',.53,0,0,122,None,None),
('60824d978c0906a8',.56,0,106,128,(744,768,170),None),
('405bd80086a4588d',1.02,0,56,128,None,None)]
# left x of the image on the 1000-wide canvas, or 'R' to touch the right edge
OX=[50,'R',-110,-2,'R',290,10]
for k,(i,s,_,ear,top,st,_) in enumerate(C):
    a=load(i)
    if k==3:
        m=np.zeros(a.shape[:2],np.uint8);cv2.polylines(m,[np.array([(0,916),(36,922),(160,946),(300,970),(420,988)],np.int32)],False,255,13)
        a[...,:3]=cv2.inpaint(a[...,:3].astype(np.uint8),m,4,cv2.INPAINT_TELEA);cl=cv2.morphologyEx(a[...,3],cv2.MORPH_CLOSE,np.ones((23,1)));a[900:,:,3]=cl[900:]
        erase(a,[(670,785),(676,820),(678,860),(675,905),(666,940),(690,950),(690,780)]);erase(a,[(608,328),(599,356),(592,428),(593,504),(603,556),(622,612),(645,680),(690,680),(690,322)])
        erase(a,[(172,911),(182,904),(235,899),(262,925),(278,960),(290,1024),(138,1024),(146,950)]);a[1000:,140:290,3]=0
        erase(a,[(0,898),(40,912),(52,1024),(0,1024)]);erase(a,[(392,900),(376,960),(360,1024),(480,1024),(480,985),(420,930)])
        erase(a,[(170,-3),(196,8),(232,24),(262,30),(300,-3)]);erase(a,[(561,-3),(543,10),(526,34),(500,30),(500,-3)])
    if k==5: erase(a,[(575,680),(577,697),(621,729),(662,768),(700,813),(736,864),(780,915),(780,680)])
    if k==4:
        n=110;L=70;h0=a.shape[0]-L;y=h0+(L-1)*(1-(1-np.arange(n)/n)**(n/L));X=np.arange(a.shape[1],dtype=np.float32)[None]-.62*(np.arange(n)-(y-h0))[:,None]
        t=cv2.remap(a,X.astype(np.float32),np.tile(y.astype(np.float32)[:,None],(1,a.shape[1])),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);t[:,:480,3]=np.where(np.arange(n)[:,None]>L-2,0,t[:,:480,3]);a=np.concatenate([a[:h0],t],0).astype(np.float32)
    a=prem(a)
    if st: a=stretch(a,*st)
    if k==5: erase(a,[(736,864),(824,970),(960,970),(960,700)]);a[968:,860:]=0;a[...,:3]=np.minimum(a[...,:3],a[...,3:])
    ox=OX[k]; w=a.shape[1]*s
    if ox=='R': ox=W-w+1
    M=np.float32([[s,0,ox],[0,s,top-ear*s]])
    o=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC,borderValue=(0,0,0,0))
    o=np.clip(o,0,255);al=np.maximum(o[...,3:],1e-3);o[...,:3]=np.clip(o[...,:3]*255/al,0,255)
    # slightly tighter edge, removes the light halo
    o[...,3]=np.clip((o[...,3]-26)*255/215,0,255)
    cv2.imwrite(f'dress/h{k}.png',o.astype(np.uint8))
    # background plate: the photo's own background, horse painted out, blurred
    p=cv2.imread(f'pick/{i}.jpg');m=(load(i)[...,3]>20).astype(np.uint8)*255
    p=cv2.resize(p,(150,150*p.shape[0]//p.shape[1]),interpolation=cv2.INTER_AREA);m=cv2.dilate(cv2.resize(m,(p.shape[1],p.shape[0]),interpolation=cv2.INTER_AREA),np.ones((7,7)));m=(m>10).astype(np.uint8)*255
    p=cv2.inpaint(p,m,5,cv2.INPAINT_TELEA);hh=min(p.shape[0],100);p=cv2.resize(p[:hh],(150,100));p=cv2.GaussianBlur(p,(0,0),4.5)
    cv2.imwrite(f'dress/p{k}.jpg',p,[1,82])
    v=cv2.resize(p,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32);A=o[...,3:]/255;v=np.ascontiguousarray((v*(1-A)+o[...,:3]*A).clip(0,255).astype(np.uint8))
    for x in range(0,W,100): cv2.line(v,(x,0),(x,H),(255,255,255) if x%500 else (0,0,255),1);cv2.putText(v,str(x),(x+2,12),0,.42,(255,255,255),1)
    for y in range(0,H,100): cv2.line(v,(0,y),(W,y),(255,255,255),1);cv2.putText(v,str(y),(2,y-3),0,.42,(255,255,255),1)
    cv2.rectangle(v,(50,0),(950,600),(0,255,255),1)
    cv2.imwrite(f'dress/g{k}.jpg',v)
