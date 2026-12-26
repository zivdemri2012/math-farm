# gridv.py name... out.jpg : each cutout at source size on grey with a 100px grid
import sys,cv2,numpy as np
out=sys.argv[-1];T=[]
for n in sys.argv[1:-1]:
    a=cv2.imread(f'cut/{n}.png',cv2.IMREAD_UNCHANGED).astype(np.float32);A=a[...,3:]/255
    v=(a[...,:3]*A+np.array([150,138,127])*(1-A)).astype(np.uint8).copy();h,w=v.shape[:2]
    for x in range(0,w,100): cv2.line(v,(x,0),(x,h),(255,255,255),1);cv2.putText(v,str(x),(x+2,14),0,.5,(0,255,255),1,cv2.LINE_AA)
    for y in range(0,h,100): cv2.line(v,(0,y),(w,y),(255,255,255),1);cv2.putText(v,str(y),(2,y-3),0,.5,(0,255,255),1,cv2.LINE_AA)
    cv2.putText(v,n[:9],(w//2-60,h-8),0,.7,(0,0,255),2,cv2.LINE_AA)
    ys,xs=np.where(A[...,0]>.1);x0,x1,y0=max(0,xs.min()-20)//100*100,min(w,xs.max()+20),max(0,ys.min()-20)//100*100
    v=v[y0:min(h,ys.max()+20),x0:x1];T.append(v)
H=max(v.shape[0] for v in T)
T=[cv2.copyMakeBorder(v,0,H-v.shape[0],0,10,cv2.BORDER_CONSTANT) for v in T]
cv2.imwrite(out,cv2.hconcat(T),[1,85]);print(out,[v.shape for v in T])
