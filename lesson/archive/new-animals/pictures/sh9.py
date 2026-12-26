import cv2,numpy as np,sys,glob,os
F=sys.argv[2:];Z=250;T=[]
for f in F:
    a=cv2.imread(f,-1)
    if a.ndim<3 or a.shape[2]==3: b=np.tile(a,(2,2,1))[:Z,:Z].astype(np.uint8)
    else:
        a=a.astype(np.float32);A=a[...,3:]/255;b=a[...,:3]*A+np.array([150,190,160])*(1-A);q=min(Z/b.shape[1],Z/b.shape[0]);b=cv2.resize(b,None,fx=q,fy=q,interpolation=cv2.INTER_AREA).astype(np.uint8)
    t=np.full((Z,Z,3),60,np.uint8);t[:b.shape[0],:b.shape[1]]=b;cv2.putText(t,os.path.basename(f)[:-4],(4,Z-6),0,.6,(255,255,255),3);cv2.putText(t,os.path.basename(f)[:-4],(4,Z-6),0,.6,(0,0,0),1);T.append(t)
while len(T)%6:T.append(np.zeros_like(T[0]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(T[a:a+6]) for a in range(0,len(T),6)]),[1,88])
