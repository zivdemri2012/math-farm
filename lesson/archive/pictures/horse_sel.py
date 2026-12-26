import csv,json
from collections import defaultdict
out=[]
for s in('validation','test'):
    B=defaultdict(list)
    for r in csv.DictReader(open(s+'-bb.csv')): B[r['ImageID']].append(r)
    people={'/m/01g317','/m/04yx4','/m/03bt1vf','/m/01bl7v','/m/05r655','/m/0dzct','/m/04hgtk'}
    im={r['ImageID']:r for r in csv.DictReader(open(s+'-im.csv'))}
    for i,b in B.items():
        h=[x for x in b if x['LabelName']=='/m/03k3r']
        if not h or i not in im: continue
        p=any(x['LabelName'] in people for x in b)
        a=max((float(x['XMax'])-float(x['XMin']))*(float(x['YMax'])-float(x['YMin'])) for x in h)
        r=im[i];out.append(dict(id=i,s=s,n=len(h),p=p,a=a,dep=any(x['IsDepiction']=='1' for x in h),t=r['Title'],au=r['Author'],lic=r['License'],url=r['OriginalLandingURL'],rot=r['Rotation']))
json.dump(out,open('cand.json','w'))
g=[c for c in out if not c['p'] and not c['dep'] and c['n']==1 and c['a']>.18]
print(len(out),len(g))
