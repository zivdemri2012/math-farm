import random,os,sys,subprocess,json
from concurrent.futures import ThreadPoolExecutor
random.seed(5);C={}
for l in open('train-an.csv'):
    r=l.rstrip('\n').split(',')
    if len(r)<12: continue
    i,k=r[0],r[1];x0,x1,y0,y1=map(float,r[2:6]);occ,tr,grp,dep=r[6:10];n,p=int(r[10]),int(r[11])
    if n!=1 or p or grp!='0' or dep!='0': continue
    a=(x1-x0)*(y1-y0);w,h=x1-x0,y1-y0
    if k in('dog','cat') and not(.22<a<.6 and y0>.13 and y1>.9 and x0>.08 and x1<.92 and occ=='0' and h>w*.8): continue
    if k in('cow','sheep') and not(.14<a<.7 and y0>.09 and x0>.02 and x1<.985): continue
    if k=='rabbit': continue
    C.setdefault(k,[]).append((i,a,x0,x1,y0,y1))
os.makedirs('c',exist_ok=True)
L=[]
for k,v in C.items():
    print(k,len(v));random.shuffle(v);C[k]=v[:80 if k!='sheep' else 80];L+=[(k,x[0]) for x in C[k]]
json.dump(C,open('cand.json','w'))
def g(t):
    k,i=t;f=f'c/{k}_{i}.jpg'
    if not os.path.exists(f): subprocess.run(['curl','-s','-o',f,f'https://s3.amazonaws.com/open-images-dataset/train/{i}.jpg'])
with ThreadPoolExecutor(24) as e: list(e.map(g,L))
