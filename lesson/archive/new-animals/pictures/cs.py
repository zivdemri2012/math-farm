import cv2,glob,numpy as np,os,sys
T=[]
for f in sorted(glob.glob('cut/*.png')):
    a=cv2.imread(f,-1).astype(np.float32);A=a[...,3:]/255;b=a[...,:3]*A+np.array([200,120,220])*(1-A);b=np.ascontiguousarray(b.clip(0,255).astype(np.uint8));H,W=b.shape[:2]
    for x in range(0,W,100): cv2.line(b,(x,0),(x,H),(255,255,255),1);cv2.putText(b,str(x),(x,22),0,.7,(0,0,0),2)
    for y in range(0,H,100): cv2.line(b,(0,y),(W,y),(255,255,255),1);cv2.putText(b,str(y),(0,y+20),0,.7,(0,0,0),2)
    q=min(380/W,300/H);b=cv2.resize(b,None,fx=q,fy=q,interpolation=3);t=np.full((320,384,3),60,np.uint8);t[:b.shape[0],:b.shape[1]]=b;cv2.putText(t,os.path.basename(f)[:-16]+' %dx%d'%(W,H),(2,314),0,.5,(0,255,255),1);T.append(t)
for s in range(0,len(T),15):
    U=T[s:s+15]
    while len(U)%5: U.append(np.zeros_like(U[0]))
    cv2.imwrite(f'cut{s//15}.jpg',np.vstack([np.hstack(U[a:a+5]) for a in range(0,len(U),5)]),[1,85])
