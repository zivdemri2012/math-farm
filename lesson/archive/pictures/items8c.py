import cv2,numpy as np
def L(n): return cv2.imread(f'cut/{n}.png',-1).astype(np.float32)
def er(a,p,inv=0,s=3):
    m=np.zeros(a.shape[:2],np.uint8);cv2.fillPoly(m,[np.array(p,np.int32)],255);m=cv2.GaussianBlur(m,(s,s),0)/255.;a=a.copy();a[...,3]*=(m if inv else 1-m);return a
def trim(a,p=3): ys,xs=np.where(a[...,3]>20);return a[max(0,ys.min()-p):ys.max()+p,max(0,xs.min()-p):xs.max()+p]
def cake(an):
    if an=='dog':
        a=L('cake_ae0c85e3026129e7');s=er(a,[(470,318),(655,418),(648,505),(420,512),(395,430)],1)
        a[...,:3]=np.clip(a[...,:3]*1.08+4,0,255);return trim(a),trim(s)
    if an=='cat':
        a=er(L('cake_6ebd4583a0021271'),[(764,40),(1000,40),(990,132),(905,130),(805,122),(768,104)]);c=a[...,:3]/255;c=c**.82;g=c.mean(2,keepdims=True);c=g+(c-g)*.55;c=c*np.array([.92,.97,1.04]);a[...,:3]=np.clip(c*235+14,0,255);a[...,:3]=cv2.bilateralFilter(a[...,:3].astype(np.uint8),7,26,5);return trim(a),trim(a)
    if an=='cow':
        a=L('cake_7f4fe9ae895a2e0c');p=cv2.imread('src/cake_7f4fe9ae895a2e0c.jpg').astype(np.float32);h,w=p.shape[:2];cx,cy=522,342;R=432
        Y,X=np.mgrid[:h,:w];d=np.hypot(X-cx,Y-cy);al=np.where(d<R*.6,255,a[...,3]);N=2*R+20;o=np.zeros((N,N,4),np.float32);q=np.dstack([p,al]);C=N/2
        def lay(ang):
            M=cv2.getRotationMatrix2D((cx,cy),ang,1);M[0,2]+=C-cx;M[1,2]+=C-cy;z=q.copy();z[...,:3]*=z[...,3:]/255;return cv2.warpAffine(z,M,(N,N),flags=cv2.INTER_CUBIC)
        top=lay(0);und=lay(90);
        yy,xx=np.mgrid[:N,:N];e=np.minimum(yy-(C-cy),(C+(h-cy))-yy);f=np.clip(e/26,0,1)[...,None];top=top*f;A=top[...,3:]/255;o=top+und*(1-A);o=np.clip(o,0,255);o[...,:3]=np.clip(o[...,:3]*255/np.maximum(o[...,3:],1e-3),0,255)
        s=er(o,[(C-60,C-10),(C-300,C-250),(C-450,C-200),(C-460,C+60),(C-330,C+190)],1);return trim(o),trim(s)
    a=er(L('cake_a933fea871a2460a'),[(616,60),(716,60),(720,200),(705,160),(690,128),(642,124),(624,104)]);s=er(a,[(480,235),(575,395),(588,566),(480,574),(352,540),(348,385)],1);return trim(a),trim(s)
