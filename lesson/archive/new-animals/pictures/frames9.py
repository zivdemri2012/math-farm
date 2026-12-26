import cv2,numpy as np,sys,os
W,H=1000,660
# id, scale, head-top point in the photo, where it lands on the canvas, contact shadow y (or 0)
C={
'rabbit':[('16af',.9,(540,262),(500,212),0),('be97',.9,(470,300),(480,216),0),('6dbc',1.05,(545,80),(500,212),0),('1783',1.6,(475,232),(480,212),0),('1b75',.82,(505,100),(500,206),0),('3bea',1.02,(505,195),(520,214),0),('db29',.85,(470,98),(450,206),0)],
'hamster':[('406d',.8,(520,115),(500,206),0),('496d',.82,(560,80),(500,206),0),('3a1f',.95,(500,170),(440,212),0),('3519',.95,(530,140),(500,212),0),('3bd3',1.22,(515,110),(500,212),0),('52db',.85,(470,120),(470,212),0),('14cf',1.05,(390,195),(480,212),0)],
'panda':[('da0f',.95,(615,165),(500,212),0),('7fb7',1.05,(680,125),(520,212),0),('6981',.88,(470,205),(480,212),0),('8804',1.0,(470,295),(500,212),0),('00ae',1.35,(455,103),(480,212),0),('61fa',.98,(640,182),(500,212),0),('3ede',1.1,(385,190),(520,212),0)],
'parrot':[('0a8a',1.0,(520,155),(500,212),0),('a34a',1.1,(590,172),(540,212),0),('867f',1.15,(390,230),(500,212),0),('2ce1',1.2,(390,110),(500,212),0),('9dd5',1.3,(500,145),(500,212),0),('db92',.9,(500,125),(500,212),0),('4d7e',1.0,(560,75),(500,212),0)],
'duck':[('695a',.85,(470,72),(500,212),0),('16e2',.85,(600,105),(540,212),0),('3e90',.85,(500,72),(480,212),0),('5e0a',1.5,(610,115),(480,212),0),('ea78',1.05,(570,95),(500,212),0),('76bf',1.6,(560,185),(480,212),0),('7f69',1.5,(285,300),(400,212),0)]}
import glob
for _a in C: C[_a]=[(os.path.basename(glob.glob(f'src/{_a}_{t[0]}*.jpg')[0])[:-4].split('_')[1],*t[1:]) for t in C[_a]]
import json
if not os.path.exists('frames.json'): json.dump({a:[t[3] for t in C[a]] for a in C},open('frames.json','w'))
if os.path.exists('move.json'):
    _m=json.load(open('move.json'))
    for a in C: C[a]=[(t[0],t[1]*m[0],t[2],tuple(m[2][q]+(t[3][q]-m[1][q])*m[0] for q in(0,1)),t[4]) for t,m in zip(C[a],_m[a])]
SH={'14cf'}
def erase(a,poly,soft=5):
    m=np.zeros(a.shape[:2],np.uint8);cv2.fillPoly(m,[np.array(poly,np.int32)],255);m=cv2.GaussianBlur(m,(soft,soft),0)/255.;a[...,3]*=1-m
def close(a,k,poly=None):
    m=(a[...,3]>128).astype(np.uint8);q=cv2.copyMakeBorder(m,k,k,k,k,cv2.BORDER_CONSTANT);q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)))[k:-k,k:-k].astype(np.float32)
    if poly is not None: z=np.zeros_like(m);cv2.fillPoly(z,[np.array(poly,np.int32)],1);q*=z
    q=cv2.GaussianBlur(q,(0,0),1.2)*255;a[...,3]=np.maximum(a[...,3],q)
def big(a):
    n,l,st,_=cv2.connectedComponentsWithStats((a[...,3]>60).astype(np.uint8));b=1+np.argmax(st[1:,4]);a[...,3]*=cv2.dilate((l==b).astype(np.uint8),np.ones((5,5)))
def fix(i,a):
    k=i[:4]
    if k in('da0f','7fb7','61fa','9e7b'): close(a,71)
    if k=='52db': a[...,3]=np.where(cv2.fillPoly(np.zeros(a.shape[:2],np.uint8),[np.array([(300,500),(520,480),(560,640),(520,700),(420,720),(300,690),(255,600)],np.int32)],1)>0,np.maximum(a[...,3],0),a[...,3]);close(a,301,[(255,480),(530,470),(570,640),(520,690),(270,650)])
    if k=='3519': erase(a,[(200,528),(640,528),(655,560),(700,600),(700,768),(200,768)],7)
    if k=='3bd3': erase(a,[(0,417),(385,417),(395,428),(735,428),(745,417),(1024,417),(1024,768),(0,768)],5)
    if k=='3a1f': pass
    big(a)
    return a
def frame(an,k):
    i,s,(hx,hy),(cx,cy),sh=C[an][k];f=f'{an}_{i}'
    q=cv2.imread(f'cut/{f}.png',cv2.IMREAD_UNCHANGED).astype(np.float32);sr=cv2.imread(f'src/{f}.jpg').astype(np.float32);e=(q[...,3:]<200).astype(np.float32);al=q[...,3].copy();a=fix(i,q);up=((a[...,3]>al+40).astype(np.float32))[...,None];a[...,:3]=a[...,:3]*(1-up)+sr*up;raw=a.copy()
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
    if i[:4]=='db92': p=cv2.imread('dress/parrot_p3.jpg').astype(np.float32)
    if i[:4] in SH:# soft shadow under the paws, so that it does not float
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
