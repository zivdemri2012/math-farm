# find golden-light / sunset photos of one animal: warm.py animal lo hi
import sys,json,io,random,urllib.request,subprocess
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image
a,N=sys.argv[1],int(sys.argv[2])
random.seed(8)
M=[json.loads(l) for l in open('meta.jsonl')]
L=[m['id'] for m in M for k,d in m['an'] if k==a and d['n']<=2 and not d['p'] and not d['dep'] and .02<d['a']<.42]
random.shuffle(L);L=L[int(sys.argv[3]):int(sys.argv[3])+N]
import requests
s=requests.Session();s.mount('https://',requests.adapters.HTTPAdapter(pool_maxsize=40))
def g(i):
    try:
        b=s.get(f'https://s3.amazonaws.com/open-images-dataset/train/{i}.jpg',timeout=15).content
        im=Image.open(io.BytesIO(b));w,h=im.size
        if w<h*1.2: return
        im.draft('RGB',(160,120));im=im.convert('HSV').resize((48,32));x=np.asarray(im).astype(float)
        H,S,V=x[...,0]*360/255,x[...,1]/255,x[...,2]/255
        warm=((H<48)|(H>345))&(S>.42)&(V>.42);top=warm[:14].mean();contrast=V.std()
        return (top*1.2+warm.mean())*(.4+contrast),i,b
    except Exception as e: return
import os;os.makedirs("warm/"+a+"2",exist_ok=True);best=[]
with ThreadPoolExecutor(32) as e:
    for r in e.map(g,L):
        if r: best.append(r);best.sort(key=lambda t:-t[0]);best=best[:24]
for sc,i,b in best: open(f'warm/{a}2/{i}.jpg','wb').write(b)
print(a,len(L),[round(x[0],2) for x in best[:5]])
