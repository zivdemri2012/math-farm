import sys,os,subprocess
from concurrent.futures import ThreadPoolExecutor
d=sys.argv[1]
def g(i):
    f=f'{d}/{i}.jpg'
    if not os.path.exists(f): subprocess.run(['curl','-s','-o',f,f'https://s3.amazonaws.com/open-images-dataset/train/{i}.jpg'])
with ThreadPoolExecutor(24) as e: list(e.map(g,sys.stdin.read().split()))
