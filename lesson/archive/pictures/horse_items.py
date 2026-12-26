import cv2,numpy as np,glob
rd=lambda p:cv2.imread(p,cv2.IMREAD_UNCHANGED)
def webp(p,a,q): cv2.imwrite(p,a,[cv2.IMWRITE_WEBP_QUALITY,q])
# horses + shade maps
for k in range(7):
    a=rd(f'dress/h{k}.png');webp(f'dress/h{k}.webp',a,80)
    A=a[...,3:].astype(np.float32)/255;g=cv2.cvtColor(a[...,:3],cv2.COLOR_BGR2GRAY).astype(np.float32);al=A[...,0]
    bl=lambda v,s:cv2.GaussianBlur(v*al,(0,0),s)/np.maximum(cv2.GaussianBlur(al,(0,0),s),.02)
    s=bl(g,5);r=s/np.maximum(bl(g,70),8);r=128+np.clip((r-1)*(45 if k in(1,6) else 85),-60,26)
    cv2.imwrite(f'dress/s{k}.jpg',cv2.resize(np.where(al>.05,r,128).astype(np.uint8),(250,165),interpolation=cv2.INTER_AREA),[1,72])
for n in 'cow crown tiara top bee cap fed flo'.split():
    a=rd(f'dress/i/{n}.png');w=360;a=cv2.resize(a,(w,round(a.shape[0]*w/a.shape[1])),interpolation=cv2.INTER_AREA);webp(f'dress/{n}.webp',a,82)
# sunglasses: front view without the arms, and a side view with one lens and an arm
a=rd('dress/i/sun0.png');m=np.zeros(a.shape[:2],np.uint8)
cv2.fillPoly(m,[np.array([(30,112),(70,118),(170,143),(314,184),(450,230),(538,226),(714,207),(945,186),(972,192),(985,570),(0,570)],np.int32)],255)
f=a.copy();f[...,3]=np.minimum(f[...,3],cv2.GaussianBlur(m,(3,3),0));H,W=f.shape[:2]
f=cv2.warpAffine(f,cv2.getRotationMatrix2D((W/2,H/2),4.2,1),(W,H),flags=cv2.INTER_AREA)
def trim(a): ys,xs=np.where(a[...,3]>20);return a[ys.min():ys.max()+1,xs.min():xs.max()+1]
f=trim(f);h,w=f.shape[:2];sd=np.zeros((h+40,int(w*.98),4),np.uint8);half=cv2.resize(f[:,int(w*.485):],(int(w*.40),h),interpolation=cv2.INTER_AREA)
hw=half.shape[1];hy=int(np.where(half[:,int(hw*.93),3]>120)[0].min())
arm=np.array([(hw-26,hy+4),(int(w*.93),hy-6),(int(w*.975),hy+26),(int(w*.95),hy+44),(int(w*.85),hy+30),(hw-22,hy+48)],np.int32)
col=f[int(h*.2):int(h*.3),int(w*.04):int(w*.08),:3].reshape(-1,3).mean(0) if False else np.array([222,92,112])
cv2.fillPoly(sd,[arm],(int(col[0]),int(col[1]),int(col[2]),255),cv2.LINE_AA);cv2.polylines(sd,[arm[:3]+[0,5]],False,(250,150,165,255),5,cv2.LINE_AA)
al=half[...,3:]/255.;sd[:h,:hw]=(sd[:h,:hw]*(1-al)+half*al).astype(np.uint8);sd[:h,:hw,3]=np.maximum(sd[:h,:hw,3],half[...,3]);sd=trim(sd)
def hue(a,d,s=1.):
    o=a.copy();q=cv2.cvtColor(a[...,:3],cv2.COLOR_BGR2HSV).astype(np.float32);q[...,0]=(q[...,0]+d)%180;q[...,1]=np.clip(q[...,1]*s,0,255);o[...,:3]=cv2.cvtColor(q.astype(np.uint8),cv2.COLOR_HSV2BGR);return o
for n,d in(('gv',0),('gp',38),('gt',-38)):
    for v,t,ww in((f,'f',300),(sd,'s',260)):
        z=cv2.resize(v,(ww,round(v.shape[0]*ww/v.shape[1])),interpolation=cv2.INTER_AREA);webp(f'dress/{n}{t}.webp',hue(z,d),82)
# cake
a=rd('cut/B_Tcarrot_b366faae0b4db7ca.png');a=trim(a);b=a[...,:3].astype(np.float32);b*=np.array([.9,1.04,1.06]);a[...,:3]=np.clip(b*1.06,0,255).astype(np.uint8);w=520;webp('dress/cake.webp',cv2.resize(a,(w,round(a.shape[0]*w/a.shape[1])),interpolation=cv2.INTER_AREA),80)
a=rd('cut/Tcarrot_a1b34b0e00e4fc5a.png')
p=np.array([(104,205),(124,178),(118,165),(216,136),(222,108),(286,106),(340,98),(345,70),(380,70),(385,92),(445,85),(450,122),(520,130),(530,215),(520,240),(524,392),(400,416),(108,452),(100,300)],np.float32)+[180,20]
m=np.zeros(a.shape[:2],np.uint8);cv2.fillPoly(m,[p.astype(np.int32)],255);a[...,3]=np.minimum(a[...,3],cv2.GaussianBlur(m,(5,5),0));a=trim(a);w=240;webp('dress/slice.webp',cv2.resize(a,(w,round(a.shape[0]*w/a.shape[1])),interpolation=cv2.INTER_AREA),82)
# fabrics
def tex(n,f,x,y,w,h,gray=False,flat=40):
    t=rd(f'it/{f}.jpg')[y:y+h,x:x+w].astype(np.float32);t=cv2.resize(t,(200,200),interpolation=cv2.INTER_AREA)
    L=cv2.GaussianBlur(t,(0,0),flat);t=t/np.maximum(L,10)*L.mean((0,1)) if gray or n in('tb','to') else t
    if gray: g=t.mean(2);g=(g-g.mean())/g.std();t=np.clip(205+g*30,60,255)
    cv2.imwrite(f'dress/{n}.jpg',np.clip(t,0,255).astype(np.uint8),[1,74])
tex('tk','Tscarf_495f1270342b4e35',430,260,260,260,True,25)

tex('td','scarf_bf084a228e50e254',330,400,310,290)
tex('tb','scarf_9753f539eccd17a7',450,350,190,190)
tex('to','Tscarf_d56ea7f1669475ea',130,190,180,150)
