import csv,gzip,re,collections,json
A={}
for l in open('train-an.csv'):
    r=l.rstrip('\n').split(',')
    if len(r)<12: continue
    k=(r[0],r[1]);x0,x1,y0,y1=map(float,r[2:6]);a=(x1-x0)*(y1-y0)
    d=A.setdefault(k,dict(n=int(r[10]),p=int(r[11]),a=0,grp=0,dep=0));d['a']=max(d['a'],a);d['grp']|=r[8]=='1';d['dep']|=r[9]=='1'
ids=collections.defaultdict(list)
for (i,k),d in A.items(): ids[i].append((k,d))
out=open('meta.jsonl','w');T=open('title2.csv','w');tw=csv.writer(T)
pat=re.compile(r'sushi.{0,12}cake|cake.{0,20}sushi|taiyaki|(gold)?fish.{0,20}(cake|cookie|biscuit)|(cake|cookie|biscuit).{0,20}(shape|like).{0,20}(fish|bone|sheep|cat|dog)|sheep cake|cat cake|dog cake|birthday cake|cream cake|cheese ?cake|flower cake|chef.{0,4}hat|toque|deerstalker|sherlock|police (hat|cap|helmet)|fire (hat|helmet)|bearskin|feather(ed)? hat|musketeer|viking helmet|sleeping cap|night ?cap|jester|sailor hat|sailor cap|captain.{0,4}hat|graduation|pilot|goggles|cat.?eye glasses|3d glasses|round glasses|monocle|heart.{0,12}glasses|bandana|neckerchief|bell collar|cape\b|superhero|tutu|poncho|sweater|hawaiian|lei\b',re.I)
for r in csv.reader(gzip.open('train-im.csv.gz','rt')):
    if r[0] in ids: out.write(json.dumps(dict(id=r[0],t=r[7],au=r[6],url=r[3],lic=r[4],an=ids[r[0]]))+'\n')
    if len(r)>7 and pat.search(r[7]): tw.writerow(r[:8])
