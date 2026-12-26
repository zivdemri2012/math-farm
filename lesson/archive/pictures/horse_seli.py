import csv,re
from collections import defaultdict
U='https://s3.amazonaws.com/open-images-dataset'
h='ImageID,Subset,OriginalURL,OriginalLandingURL,License,AuthorProfileURL,Author,Title,OriginalSize,OriginalMD5,Thumbnail300KURL,Rotation'.split(',')
want={'/m/025rp__':'cowboy','/m/02dl1y':'hat','/m/02jfl0':'sombrero','/m/02wbtzl':'sunhat','/m/0nl46':'crown','/m/01krhy':'tiara','/m/017ftj':'sung','/m/0jyfg':'glasses','/m/02h19r':'scarf','/m/01rkbr':'tie'}
people={'/m/01g317','/m/04yx4','/m/03bt1vf','/m/01bl7v','/m/05r655','/m/0dzct','/m/04hgtk','/m/0dzf4','/m/014sv8','/m/0k0pj','/m/015p6'}
out=[]
for s in('validation','test'):
    B=defaultdict(list)
    for r in csv.DictReader(open(s+'-bb.csv')): B[r['ImageID']].append(r)
    for i,b in B.items():
        w=[(x,want[x['LabelName']]) for x in b if x['LabelName'] in want and x['IsDepiction']=='0']
        if not w or any(x['LabelName'] in people for x in b): continue
        x,k=max(w,key=lambda t:(float(t[0]['XMax'])-float(t[0]['XMin']))*(float(t[0]['YMax'])-float(t[0]['YMin'])))
        a=(float(x['XMax'])-float(x['XMin']))*(float(x['YMax'])-float(x['YMin']))
        if a>.08: out.append((k,s,i))
print(len(out))
from collections import Counter;print(Counter(o[0] for o in out))
L=[(f'{U}/{s}/{i}.jpg',f'it/{k}_{i}.jpg') for k,s,i in out]
seen={}
for r in csv.reader(open('train-i.csv')):
    d=dict(zip(h,r));t=d.get('Title','').lower()
    for k,p in(('Tcarrot',r'carrot.?cake'),('Tcowboy',r'cowboy hat'),('Ttop',r'top hat'),('Tstraw',r'straw hat'),('Tsomb',r'sombrero'),('Ttiara',r'tiara'),('Tparty',r'party hat'),('Tsun',r'sunglasses'),('Tbow',r'bow.?tie'),('Tband',r'bandana'),('Tknit',r'(knit|knitted|crochet) hat|beanie'),('Twitch',r'witch.*hat|wizard hat|pirate hat'),('Tscarf',r'scarf'),('Tsunhat',r'sun.?hat'),('Tlei',r'\blei\b|flower crown'),('Tsanta',r'santa hat')):
        if re.search(p,t) and seen.get(k,0)<(26 if k=='Tcarrot' else 14):
            seen[k]=seen.get(k,0)+1;L.append((f'{U}/train/{d["ImageID"]}.jpg',f'it/{k}_{d["ImageID"]}.jpg'));break
print(seen,len(L));open('li','w').write('\n'.join(a+' '+b for a,b in L))
