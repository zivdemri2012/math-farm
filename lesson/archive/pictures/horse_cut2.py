import sys
from rembg import remove,new_session
from PIL import Image
s=new_session('birefnet-general-lite')
for f in sys.argv[1:]:
    n=f.split('/')[-1][:-4];remove(Image.open(f).convert('RGB'),session=s).save(f'cut/B_{n}.png');print(n,flush=True)
