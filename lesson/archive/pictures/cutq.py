import sys,os,glob,time
from rembg import remove,new_session
from PIL import Image
s=new_session('birefnet-general-lite')
while 1:
    L=[f for f in sorted(glob.glob('src/*.jpg')) if not os.path.exists('cut/'+os.path.basename(f)[:-4]+'.png')]
    if not L:
        if os.path.exists('src/STOP'): break
        time.sleep(3);continue
    f=L[0];t=time.time();n=os.path.basename(f)[:-4]
    remove(Image.open(f).convert('RGB'),session=s).save(f'cut/{n}.tmp.png');os.rename(f'cut/{n}.tmp.png',f'cut/{n}.png');print(n,round(time.time()-t,1),flush=True)
