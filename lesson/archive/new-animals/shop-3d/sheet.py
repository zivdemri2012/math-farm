import cv2,numpy as np,sys,os
O='/tmp/claude-0/s/158498998712/scratchpad/b3/out/';L=sys.argv[2].split(',') if len(sys.argv)>2 else sorted(f[:-4] for f in os.listdir(O) if f.endswith('.png'));Z=int(sys.argv[3]) if len(sys.argv)>3 else 260;T=[]
for k in L:
    a=cv2.imread(O+k+'.png',-1).astype(np.float32);A=a[...,3:]/255;b=a[...,:3]*A+np.array([150,190,160])*(1-A);q=min(Z/b.shape[1],Z/b.shape[0]);b=cv2.resize(b,None,fx=q,fy=q,interpolation=cv2.INTER_AREA);t=np.full((Z,Z,3),60,np.uint8);t[:b.shape[0],:b.shape[1]]=b;cv2.putText(t,k,(4,Z-6),0,.5,(0,0,0),2);T.append(t)
C=6
while len(T)%C: T.append(np.zeros_like(T[0]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(T[a:a+C]) for a in range(0,len(T),C)]),[1,88])
