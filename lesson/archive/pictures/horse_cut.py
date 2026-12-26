import sys
from rembg import remove,new_session
from PIL import Image,ImageOps
s=new_session('isnet-general-use')
for f in sys.argv[1:]:
    n=f.split('/')[-1][:-4]; im=ImageOps.exif_transpose(Image.open(f)).convert('RGB')
    remove(im,session=s,post_process_mask=False).save(f'cut/{n}.png'); print(n,im.size,flush=True)
