import cv2,numpy as np,base64,json,sys,os
sys.argv=[sys.argv[0]]+sys.argv[1:]
import frames8 as F
import subprocess
AN=json.loads(subprocess.check_output(['node','-e','process.stdout.write(JSON.stringify(require("./anchors.js")))']))
U=lambda b,t:f'data:{t};base64,'+base64.b64encode(b).decode()
def jpg(i,q=74): return U(cv2.imencode('.jpg',np.clip(i,0,255).astype(np.uint8),[1,q,cv2.IMWRITE_JPEG_OPTIMIZE,1,cv2.IMWRITE_JPEG_PROGRESSIVE,1])[1].tobytes(),'image/jpeg')
def webp(i,q=80): return U(cv2.imencode('.webp',np.clip(i,0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,q])[1].tobytes(),'image/webp')
rs=lambda i,w,h:cv2.resize(i,(w,h),interpolation=cv2.INTER_AREA if w<i.shape[1] else cv2.INTER_CUBIC)
bl=lambda g,s:cv2.GaussianBlur(g,(0,0),s)
SC={'dog':('warm/dog/a767050068910c08',(62,0,900,600),'act/dog/497fea5ccaacddca',(25,88,973,649),'strip/dog/933ccab0d635e81c',220),
'cat':('warm/cat/901068c24bcdedf4',(0,0,1024,683),'act/cat/ef25b160872b3d41',(264,0,760,507),'strip/cat/00a75c9413948f9b',120),
'cow':('bgc/db71056640321b7a',(0,0,1024,683),'bgc/2ce1335f46db4ce6',(230,290,700,467),'strip/cow/11de6c94bc3ebd97',250),
'sheep':('warm/sheep/b181d2797c5cec35',(0,0,1024,683),'strip/sheep/7c68d5eaff52efb5',(100,64,924,616),'strip/sheep/c7f08b3176a59186',200)}
SPR={'dog':['det','avi','pol','grn','fir','she','cat','v_gog','v_rnd','v_coo','bok','v_bon'],'cat':['mus','v_wiz','tur','eme','gli','v_par','v_cey','v_sta','v_mon','bow','bok','v_prl','v_bel','v_fis'],
'cow':['str','sun','som','pit','dai','mix','v_flo','v_hip','v_yel','v_cbl','fl_sf','fl_pk','fl_wh','fl_or','fl_pu','fl_dy','fl_rd'],'sheep':['bwb','ear','otb','tri','pht','v_nig','v_hea','v_rpk','v_clo','bop','v_clv']}
TIL={'dog':['he','ra','sa','tw','br','bs','lb'],'cat':['st','le','hr','mu','lr','lg'],'cow':['pi','da','ha','de','gi','lb'],'sheep':['no','pj','ps','pa','cp','sn']}
def load(p): return cv2.imread(p,-1).astype(np.float32)
def fit(a,w): 
    a=a.copy();a[...,:3]*=a[...,3:]/255;h=max(1,round(a.shape[0]*w/a.shape[1]));o=np.clip(cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA),0,255);o[...,:3]=np.clip(o[...,:3]*255/np.maximum(o[...,3:],1e-3),0,255);return o
def trim(a,p=3): ys,xs=np.where(a[...,3]>10);return a[max(0,ys.min()-p):ys.max()+p,max(0,xs.min()-p):xs.max()+p]
def cakes(an):
    import items8c as I
    return I.cake(an)
def eyes(p):
    v=p[...,:3].astype(np.float32);B,G,R=v[...,0],v[...,1],v[...,2]
    m=((B>70)&(B>1.45*G)&(B>1.3*R)).astype(np.uint8);n,l,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)))
    H,W=m.shape;keep=np.zeros_like(m)
    for i in range(1,n):
        x,y,w,h,ar=st[i]
        if ar>.00004*H*W and .6<w/h<1.7 and ar>.55*w*h: keep[l==i]=1;print('eye',x,y,w,h,ar)
    k=bl(cv2.dilate(keep,np.ones((3,3),np.uint8)).astype(np.float32),max(1,W/900))[...,None]
    g=np.minimum(G,R)[...,None];d=np.concatenate([g*.55+10,g*.6+12,g*.7+16],2);hi=np.clip((np.minimum(np.minimum(R,G),B)[...,None]-120)/60,0,1);d=d*(1-hi)+v*hi
    o=p.copy();o[...,:3]=np.clip(v*(1-k)+d*k,0,255).astype(np.uint8);return o
def build(an):
    o={'h':[],'D':{}}
    bg,b,rc,r,st,sy=SC[an];i=cv2.imread(bg+'.jpg').astype(np.float32)
    if an=='dog':# two flash spots in the eyes
        for ex,ey in ((527,331),(603,333)):
            Y,X=np.mgrid[:i.shape[0],:i.shape[1]];z=np.hypot(X-ex,Y-ey);m=np.clip((17-z)/4,0,1)*np.clip((i.max(2)-60)/40,0,1);m=bl(m.astype(np.float32),1.6)[...,None];i=i*(1-m)+np.array([18,26,38])*m
            q=np.clip((2.2-np.hypot(X-ex-3,Y-ey+4))/1.2,0,1)[...,None];i=i*(1-q)+215*q
    x,y,w,h=b;o['bg']=jpg(rs(i[y:y+h,x:x+w],1024,682),70);i=cv2.imread(rc+'.jpg');x,y,w,h=r;o['race']=jpg(rs(i[y:y+h,x:x+w],780,520),74)
    i=cv2.imread(st+'.jpg');o['strip']=jpg(i[sy:sy+300],70)
    for k,(n,s,(hx,hy),(cx,cy),_) in enumerate(F.C[an]):
        A=AN[an][k];p=cv2.imread(f'src/{an}_{n}.jpg');H,W=p.shape[:2]
        if an=='dog' and k==0: p=eyes(p)
        if n[:4] in('ce08','f5e5'): p=F.fix(n,np.dstack([p,np.full((H,W),255,np.uint8)]).astype(np.float32))[...,:3] if n[:4]=='ce08' else p
        fx=((A['eye'][0]+A['m'][0])/2-cx)/s+hx;fy=((A['eye'][1]*.6+A['m'][1]*.4)-cy)/s+hy
        cw=min(W,840/s);ch=cw*2/3
        if ch>H: ch=H;cw=ch*1.5
        x0=min(max(0,fx-cw/2),W-cw);y0=min(max(0,fy-ch*.46),H-ch);c=p[int(y0):int(y0+ch),int(x0):int(x0+cw)];w8=min(800,max(640,int(cw)));o['h'].append(jpg(rs(c,w8,w8*2//3),70))
        a=load(f'dress/{an}_h{k}.png');o['D'][f'h{k}']=webp(a,78)
        g=cv2.cvtColor(a[...,:3].astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32);m=a[...,3]/255;g=g*m+np.median(g[m>.5])*(1-m)
        t=128+np.clip((bl(g,5)/np.maximum(bl(g,70),8)-1)*85,-60,26);o['D'][f's{k}']=U(cv2.imencode('.jpg',cv2.resize(t,(250,165),interpolation=cv2.INTER_AREA).astype(np.uint8),[1,70])[1].tobytes(),'image/jpeg')
        o['D'][f'p{k}']=U(open(f'dress/{an}_p{k}.jpg','rb').read(),'image/jpeg')
    for n in SPR[an]:
        a=load(f'it8/{n}.png');k=n.replace('v_','').replace('fl_','');
        if n[:2]=='v_' and k not in('gog','rnd','coo','cey','sta','mon','flo','hip','yel','hea','rpk','clo'): a=trim(a)
        o['D'][k]=webp(fit(a,min(a.shape[1],{'fl':96,'v_':330}.get(n[:2],330) if k not in('prl','clv') else 84)),80)
    for n in TIL[an]: o['D']['t_'+n]=webp(cv2.imread(f'it8/t_{n}.png'),72)
    ck,sl=cakes(an);o['D']['cake']=webp(fit(ck,500),80);o['D']['slice']=webp(fit(sl,230),80)
    o['snd']=U(open(f'../snd/{an}.mp3','rb').read(),'audio/mpeg')
    json.dump(o,open(f'../pk/{an}.json','w'));sz=lambda v:len(v)*3//4000
    print(an,'total KB',sum(map(sz,o['h']))+sum(map(sz,o['D'].values()))+sz(o['bg'])+sz(o['race'])+sz(o['strip']),'h',sum(map(sz,o['h'])),'bg',sz(o['bg']),'race',sz(o['race']),'strip',sz(o['strip']),'layers',sum(sz(v) for k,v in o['D'].items() if k[0]=='h' and k[1:].isdigit()),'items',sum(sz(o['D'][n.replace('v_','').replace('fl_','')]) for n in SPR[an]),'tiles',sum(sz(o['D']['t_'+n]) for n in TIL[an]))
if __name__=='__main__':
    import os
    build(sys.argv[1])
