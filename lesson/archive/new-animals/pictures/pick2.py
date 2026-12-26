import random,os,subprocess,json,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
random.seed(7);C={}
for l in open('train-an2.csv'):
    r=l.rstrip('\n').split(',')
    if len(r)<12 or r[1] not in('rabbit','hamster','panda','parrot','duck'): continue
    i,k=r[0],r[1];x0,x1,y0,y1=map(float,r[2:6]);occ,tr,grp,dep=r[6:10];n,p=int(r[10]),int(r[11])
    if n!=1 or p or grp!='0' or dep!='0': continue
    a=(x1-x0)*(y1-y0)
    if not(.13<a<.72 and y0>.08 and x0>.02 and x1<.985): continue
    C.setdefault(k,[]).append((i,a,x0,x1,y0,y1))
for k in C: random.shuffle(C[k]);print(k,len(C[k]));C[k]=C[k][:112]
json.dump(C,open('cand.json','w'))
def g(t):
    k,i=t;f=f'c/{k}_{i}.jpg'
    if not os.path.exists(f): subprocess.run(['curl','-s','-o',f,f'https://s3.amazonaws.com/open-images-dataset/train/{i}.jpg'])
with ThreadPoolExecutor(24) as e: list(e.map(g,[(k,x[0]) for k in C for x in C[k]]))
for k in C:
    for s in range(0,len(C[k]),56):
        T=[]
        for j,x in enumerate(C[k][s:s+56]):
            im=cv2.imread(f'c/{k}_{x[0]}.jpg');t=np.full((190,240,3),40,np.uint8)
            if im is not None:
                q=min(240/im.shape[1],190/im.shape[0]);im=cv2.resize(im,None,fx=q,fy=q,interpolation=3);t[:im.shape[0],:im.shape[1]]=im[:190,:240]
            cv2.putText(t,x[0][:4],(3,184),0,.62,(0,0,0),4);cv2.putText(t,x[0][:4],(3,184),0,.62,(0,255,255),1);T.append(t)
        while len(T)%8: T.append(np.zeros_like(T[0]))
        cv2.imwrite(f'sheet_{k}_{s//56}.jpg',np.vstack([np.hstack(T[a:a+8]) for a in range(0,len(T),8)]),[1,82])
