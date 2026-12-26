import cv2,numpy as np,base64,json,sys,os,glob
import frames9 as F
sys.path.insert(0,'../an')
S='/tmp/claude-0/s/158498998712/scratchpad/'
AN=json.load(open('anchors9.json'))
U=lambda b,t:f'data:{t};base64,'+base64.b64encode(b).decode()
def jpg(i,q=74): return U(cv2.imencode('.jpg',np.clip(i,0,255).astype(np.uint8),[1,q,cv2.IMWRITE_JPEG_OPTIMIZE,1,cv2.IMWRITE_JPEG_PROGRESSIVE,1])[1].tobytes(),'image/jpeg')
def webp(i,q=80): return U(cv2.imencode('.webp',np.clip(i,0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,q])[1].tobytes(),'image/webp')
rs=lambda i,w,h:cv2.resize(i,(w,h),interpolation=cv2.INTER_AREA if w<i.shape[1] else cv2.INTER_CUBIC)
bl=lambda g,s:cv2.GaussianBlur(g,(0,0),s)
# background, exam picture, strip: photo and crop
SC={'rabbit':('33c1',(0,40,1024,683),'6349',(40,150,930,620),'01c9',150),'hamster':('b2af',(0,85,1024,683),'0eb9',(120,60,900,600),'b2af',400),
'panda':('28fb',(0,0,1024,683),'46d8',(60,60,960,640),'4774',110),'parrot':('6f7b',(0,60,1024,683),'4c21',(130,180,700,467),'275a',220),'duck':('079c',(0,70,1024,683),'829d',(0,30,1024,683),'7747',260)}
HAT={'rabbit':['mag','boa','cbn','ber','gar','wre'],'hamster':['rch','chf','aco','prp','bsb','lau'],'panda':['bam','jad','bkt','hdp','fez','pom'],'parrot':['pir','cpt','pin','hib','rob','lif'],'duck':['rai','sai','shw','umb','swn','lot']}
EYE={'rabbit':['ovl','btf','org'],'hamster':['spo','blk','woo'],'panda':['bmb','avg','pix'],'parrot':['pat','fra','mir'],'duck':['swg','div','drp']}
SM={'rabbit':[('bwp',240),('cpd',150),('fpk',110),('fvi',110),('fcr',110)],'hamster':[('bwg',240),('med',170),('acn',90)],'panda':[('jde',170),('blf',130)],'parrot':[('coi',170),('hbr',130),('hbo',130),('hby',130)],'duck':[('bwy',240),('whi',180),('shl',110)]}
TIL={'rabbit':['ca','fl','ve','gk','gp','lo'],'hamster':['rc','cs','au','ws','ch'],'panda':['wv','sl','kf','bb','cl','su'],'parrot':['pr','tl','fe','nv','sk','rb'],'duck':['rd','sm','lv','sw','ss']}
CK={'rabbit':'blu','hamster':'nut','panda':'mat','parrot':'tro','duck':'lem'}
def load(p): 
    a=cv2.imread(p,-1);assert a is not None,p;return a.astype(np.float32)
def fit(a,w):
    a=a.copy();a[...,:3]*=a[...,3:]/255;h=max(1,round(a.shape[0]*w/a.shape[1]));o=np.clip(cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA),0,255);o[...,:3]=np.clip(o[...,:3]*255/np.maximum(o[...,3:],1e-3),0,255);return o
def trim(a,p=2): ys,xs=np.where(a[...,3]>10);return a[max(0,ys.min()-p):ys.max()+p,max(0,xs.min()-p):xs.max()+p]
def pic(an,i): return cv2.imread((glob.glob(f'c/{an}_{i}*.jpg')+glob.glob(f'c2/{i}*.jpg'))[0])
def crop(i,x,y,w,h): H,W=i.shape[:2];return i[y:min(H,y+h),x:min(W,x+w)]
def build(an):
    o={'h':[],'D':{}};bg,b,rc,r,st,sy=SC[an]
    o['bg']=jpg(rs(crop(pic(an,bg),*b),1024,682),70);o['race']=jpg(rs(crop(pic(an,rc),*r),780,520),74);o['strip']=jpg(pic(an,st)[sy:sy+300],70)
    for k,(n,s,(hx,hy),(cx,cy),_) in enumerate(F.C[an]):
        A=AN[an][k];p=cv2.imread(f'src/{an}_{n}.jpg');H,W=p.shape[:2]
        if n[:4]=='406d': H=int(H*.93);p=p[:H]
        fx=((A['eye'][1]+A['m'][0])/2-cx)/s+hx;fy=((A['eye'][2]*.6+A['m'][1]*.4)-cy)/s+hy
        cw=min(W,840/s);ch=cw*2/3
        if ch>H: ch=H;cw=ch*1.5
        x0=min(max(0,fx-cw/2),W-cw);y0=min(max(0,fy-ch*(.60 if an=='rabbit' else .46)),H-ch);c=p[int(y0):int(y0+ch),int(x0):int(x0+cw)];w8=min(800,max(640,int(cw)));o['h'].append(jpg(rs(c,w8,w8*2//3),70))
        a=load(f'dress/{an}_h{k}.png');o['D'][f'h{k}']=webp(a,78)
        g=cv2.cvtColor(a[...,:3].astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32);m=a[...,3]/255;g=g*m+np.median(g[m>.5])*(1-m)
        t=128+np.clip((bl(g,5)/np.maximum(bl(g,70),8)-1)*85,-60,26);o['D'][f's{k}']=U(cv2.imencode('.jpg',cv2.resize(t,(250,165),interpolation=cv2.INTER_AREA).astype(np.uint8),[1,70])[1].tobytes(),'image/jpeg')
        o['D'][f'p{k}']=U(open(f'dress/{an}_p{k}.jpg','rb').read(),'image/jpeg')
    for n in HAT[an]: a=trim(load(S+f'b3/out/{n}.png'));o['D'][n]=webp(fit(a,min(a.shape[1],400)),82)
    for n in EYE[an]:
        for v in 'fs': o['D'][n+v]=webp(fit(load(f'it9/{n}{v}.png'),380 if v=='f' else 330),82)
    for n,w in SM[an]: p=f'it9/{n}.png';a=trim(load(p if os.path.exists(p) else S+f'b3/out/{n}.png'));o['D'][n]=webp(fit(a,min(a.shape[1],w)),82)
    for n in TIL[an]: o['D']['t_'+n]=webp(cv2.imread(f'it9/t_{n}.png'),72)
    o['D']['cake']=webp(fit(trim(load(S+f'b3/out/c_{CK[an]}.png')),520),82);o['D']['slice']=webp(fit(trim(load(S+f'b3/out/s_{CK[an]}.png')),230),82)
    sp=f'snd9/{an}.mp3';o['snd']=U(open(sp,'rb').read(),'audio/mpeg') if os.path.exists(sp) else ''
    json.dump(o,open(f'pk/{an}.json','w'));print(an,'KB',len(json.dumps(o))//1024)
if __name__=='__main__': build(sys.argv[1])
