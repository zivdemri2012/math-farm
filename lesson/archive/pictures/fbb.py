import sys
T={'/m/0bt9lr':'dog','/m/01yrx':'cat','/m/01xq0k1':'cow','/m/06mf6':'rabbit','/m/07bgp':'sheep'}
P={'/m/01g317','/m/04yx4','/m/03bt1vf','/m/01bl7v','/m/05r655','/m/0dzct','/m/04hgtk','/m/0k0pj','/m/0k65p','/m/014sv8','/m/0dzf4'}
out=open('train-an.csv','w');cur=None;rows=[]
def flush():
    if cur and rows:
        a=[r for r in rows if r[2] in T]
        if a:
            p=sum(r[2] in P for r in rows)
            for r in a: out.write(','.join([cur,T[r[2]],*r[4:12],str(len([x for x in a if x[2]==r[2]])),str(p)])+'\n')
for l in sys.stdin:
    r=l.rstrip('\n').split(',')
    if r[0]!=cur: flush();cur=r[0];rows=[]
    if len(r)>11 and (r[2] in T or r[2] in P): rows.append(r)
flush();out.close()
