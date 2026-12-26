import sys;sys.path.insert(0,'/tmp/claude-0/s/158498998712/scratchpad/b3')
import lib;from lib import *
import hats1;from hats1 import satin,SILV,pi
GOLD=lambda:mat('#f2b632',.42,.75,coat=.5)
from hats2 import petal
from mathutils import Matrix
H={}
def item(f): H[f.__name__]=f;return f
def ring(z,m,r=.13): tor((0,0,z),r,.035,m,(pi/2,0,0))
def disc(r,h,m,z=0,y=0): return cyl((0,y,z),r,h,m,(pi/2,0,0),.03,72)
@item
def med():# medal
    g=GOLD();ring(1.12,g);disc(.95,.14,g);tor((0,-.08,0),.86,.05,g,(pi/2,0,0));p=[((.5 if i%2==0 else .21)*math.sin(i*pi/5),(.5 if i%2==0 else .21)*math.cos(i*pi/5)) for i in range(10)];plate(p,.06,mat('#fff0b8',.25,1),(0,-.12,0),(pi/2,0,0),.03)
    for i in range(24): a=i*2*pi/24;sph((.72*math.cos(a),-.08,.72*math.sin(a)),.035,g)
@item
def cpd():# carrot pendant
    g=GOLD();o=mat('#f07a18',.25,coat=.7);ring(1.18,g);lathe([(0,-1.05),(.10,-.95),(.26,-.45),(.38,.15),(.40,.5),(.30,.68),(0,.74)],o)
    for z,r in((-.4,.27),(-.05,.345),(.3,.392)): lathe([(r,z-.02),(r+.012,z),(r,z+.02)],mat('#c85c0c',.4))
    v=mat('#38a03a',.25,coat=.6)
    for t in(-.6,-.2,.2,.6): tube([(0,0,.7),(math.sin(t)*.25,0,.95),(math.sin(t)*.55,0,1.14-abs(t)*.2)],.07,v,taper=lambda q:1.2-.5*q)
@item
def jde():# jade ring with a red knot
    g=GOLD();j=mat('#2fae78',.12,coat=1,sss=.4,bump=('noise',3,.05));tor((0,0,-.15),.62,.26,j,(pi/2,0,0),(1,1,.6));r=mat('#c4162b',.5,sheen=.4)
    ring(1.18,g);sph((0,0,.88),.17,r);tube([(0,0,1.05),(0,-.1,.75),(0,-.2,.47)],.05,r)
    for i in range(14): x=(i-6.5)*.035;tube([(x*.3,0,-1.0),(x,-.02,-1.25),(x*1.35,0,-1.6)],.022,r)
    sph((0,0,-1.0),.1,g)
@item
def coi():
    g=GOLD();ring(1.12,g);disc(.95,.16,g);tor((0,-.09,0),.84,.06,g,(pi/2,0,0))
    y=-.12;sph((0,y,.12),.34,g,(1,.35,.9));sph((0,y,-.18),.2,g,(1,.35,.8));b=mat('#4a2c06',.6)
    for s in(-1,1): sph((s*.13,y-.11,.1),.085,b,(1,.4,1.1));tube([(-s*.5,y,-.5),(s*.5,y,-.28)],.05,g)
@item
def whi():
    r=mat('#e2281f',.15,coat=1);g=SILV();cyl((-.25,0,-.1),.55,.62,r,(pi/2,0,0),.08);bpy.ops.mesh.primitive_cube_add(size=1,location=(.45,0,.26));o=bpy.context.object;o.scale=(1.15,.46,.34);o.data.materials.append(r);q=o.modifiers.new('b','BEVEL');q.width=.07;q.segments=4
    cyl((-.25,-.33,-.1),.3,.03,mat('#ffffff',.2,coat=1),(pi/2,0,0));bpy.ops.mesh.primitive_cube_add(size=1,location=(.28,0,.43));o=bpy.context.object;o.scale=(.26,.36,.1);o.data.materials.append(mat('#2a0806',.8));ring(.68,g,.15)
@item
def shl():# scallop shell
    c=mat('#f7b9a6',.35,coat=.4,sss=.3,tex=('uvrows',(1,7,1)),c2='#fff1e6');v=[];f=[];N=66;K=14
    for i in range(N):
        a=-1.15+2.3*i/(N-1)
        for j in range(K): t=j/(K-1);r=t*(1.0+.035*math.cos(a*22));v.append((r*math.sin(a)*1.02,-.30*math.sin(pi*t**.8)*(1-.3*abs(a))-.045*math.cos(a*22)*t,r*math.cos(a)-.45))
    luv=[(i/(N-1),j/(K-1)) for i in range(N) for j in range(K)]
    for i in range(N-1):
        for j in range(K-1): q=i*K+j;f.append((q,q+K,q+K+1,q+1))
    me=mesh(v,f,c,luv,1,1,.03);plate([(-.3,0),(.3,0),(.2,.22),(-.2,.22)],.08,mat('#f3a893',.4,coat=.4),(0,-.02,-.55),(pi/2,0,0),.03)
@item
def acn():
    n=mat('#c4843a',.3,coat=.5,bump=('noise',5,.1));lathe([(0,-1.0),(.05,-.93),(.3,-.75),(.5,-.3),(.52,.05),(.45,.2)],n);lathe([(.5,.05),(.62,.08),(.62,.25),(.45,.5),(.15,.62),(0,.63)],mat('#7a4c22',.8,bump=('uvknit',(26,8,1),1,.1)));tube([(0,0,.6),(.03,0,.78),(.12,0,.92)],.06,mat('#6b4420',.8))
@item
def blf():# bamboo twig
    g=[mat(c,.45,sss=.2) for c in('#4fa03c','#6dbb4a','#3b8a35')];st=mat('#6aa83a',.4,coat=.3);d=mat('#4a7d28',.5)
    for k in range(3): cyl((0,0,-.95+k*.66),.10,.62,st);tor((0,0,-.62+k*.66),.10,.03,d)
    for i,(z,t,L) in enumerate(((.95,.35,.8),(.70,-.75,.95),(.05,.95,1.0),(-.05,1.9,.75),(-.60,-1.15,.95),(-.66,-2.1,.7))): leaf((.05*(1 if t>0 else -1),-.08-.01*i,z),(pi/2,t,0),L,.11,g[i%3],-.08,.25)
def flower(c1,c2,n,L,W,tilt,cr=.12):
    petal(c1,L,W,n,(0,0,0),tilt);petal(c2,L*.72,W*.85,n,(0,-.05,0),tilt+.25,rot=pi/n);sph((0,-.12,0),cr,mat('#f6c62b',.7,bump=('voronoi',20,.8)))
@item
def fpk(): flower('#f07bb0','#fbc3dc',7,1,.3,.35)
@item
def fvi(): flower('#8a63d2','#c4aef2',7,1,.3,.35)
@item
def fcr(): flower('#fff3df','#ffd9a8',7,1,.3,.35)
def hb(c,d):
    petal(c,1.1,.52,5,(0,0,0),.4);sph((0,-.06,0),.16,mat(d,.6,sss=.2),(1,.6,1));tube([(0,-.05,0),(.05,-.5,.12),(.1,-.75,.28)],.05,mat('#fff0a0',.5))
    for i in range(9): a=i*.7;sph((.08+.07*math.cos(a),-.66-.02*i,.2+.07*math.sin(a)),.045,mat('#f6c62b',.6))
@item
def hbr(): hb('#e8274a','#7c0f22')
@item
def hbo(): hb('#ff8a1f','#b3370a')
@item
def hby(): hb('#fbd23a','#c4481a')
# ---------- cakes
def shell(R,h,m,drip=None,seed=1):
    pr=[(0,h),(R*.5,h),(R*.86,h),(R*.95,h-.02),(R*.99,h-.07),(R,h-.16),(R,.12),(R*.985,.03),(R*.95,0)]
    lathe(pr,m,n=120,sub=2,fn=lambda r,z,a,t:((r+.012*math.sin(a*7+z*5)+.008*math.sin(a*17))*math.cos(a),(r+.012*math.sin(a*7+z*5)+.008*math.sin(a*17))*math.sin(a),z+.01*math.sin(a*5+r*4)))
    if drip:
        random.seed(seed);D=[random.uniform(.25,.62) for _ in range(18)]
        def f(r,z,a,t):
            q=(a/(2*pi)*18)%18;i=int(q);u=q-i;w=max(0,math.cos((u-.5)*pi*1.25))**1.4;d=D[i]*w+.08
            if t>.55: s=(t-.55)/.45;return((R+.05-.03*s*s)*math.cos(a),(R+.05-.03*s*s)*math.sin(a),h-.04-d*s)
            return(r*math.cos(a),r*math.sin(a),z)
        lathe([(0,h+.05),(R*.4,h+.05),(R*.8,h+.05),(R*.93,h+.045),(R*1.0,h+.02),(R*1.03,h-.03)]+[(R*1.03,h-.1-.05*i) for i in range(7)],drip,n=216,fn=f)
def plateS(m='#ffffff',R=2.05): lathe([(0,-.04),(R*.7,-.04),(R*.86,-.02),(R*.98,.07),(R,.09),(R*.98,.05),(R*.85,-.07),(R*.5,-.09),(0,-.09)],mat(m,.12,coat=1))
def wedge(R,h,A,bands,ice,cut,topm=None):
    """bands: [(z0,z1,material index)] of the inside"""
    v=[];f=[];mi=[];n=14;zs=sorted({0,h-.07,h,*[b[0] for b in bands],*[b[1] for b in bands]});zs=[z for z in zs if z<=h];K=len(zs);M=9
    P=lambda r,a,z:(r*math.sin(a),-r*math.cos(a)+R*.55,z)
    def add(q,m): b=len(v);v.extend(q);f.append(tuple(range(b,b+len(q))));mi.append(m)
    which=lambda z:next((b[2] for b in bands if b[0]<=z<b[1]),0)
    for s in(0,1):
        a=A*s
        for i in range(M):
            for k in range(K-1):
                r0,r1=R*.98*i/M,R*.98*(i+1)/M;m=which((zs[k]+zs[k+1])/2) if zs[k]<h-.07 else 0
                add([P(r0,a,zs[k]),P(r1,a,zs[k]),P(r1,a,zs[k+1]),P(r0,a,zs[k+1])],m)
        for k in range(K-1): add([P(R*.98,a,zs[k]),P(R,a,zs[k]),P(R,a,zs[k+1]),P(R*.98,a,zs[k+1])],0)
    for j in range(n):
        a0,a1=A*j/n,A*(j+1)/n
        for k in range(K-1): add([P(R,a0,zs[k]),P(R,a1,zs[k]),P(R,a1,zs[k+1]),P(R,a0,zs[k+1])],0)
        for i in range(M): add([P(R*i/M,a0,h),P(R*(i+1)/M,a0,h),P(R*(i+1)/M,a1,h),P(R*i/M,a1,h)],len(cut)+1 if topm else 0)
    o=mesh(v,f,ice,None,0)
    for q in cut: o.data.materials.append(q)
    if topm: o.data.materials.append(topm)
    for p,m in zip(o.data.polygons,mi): p.material_index=m
    import bmesh;b=bmesh.new();b.from_mesh(o.data);bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-4);b.normal_update();bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(o.data);b.free()
    return lambda r,q,z:P(R*r,A*q,z)
cream=lambda c='#fff6ea':mat(c,.45,sss=.25,bump=('noise',4,.12,.05));sponge=lambda c:mat(c,.9,sss=.1,bump=('noise',22,.9,.05))
def swirl(p,s,m):
    pts=[];N=44
    for i in range(N): t=i/(N-1);r=s*(1-t)**.8;a=t*4.2*pi;pts.append((p[0]+r*math.cos(a),p[1]+r*math.sin(a),p[2]+s*1.35*t+.02))
    tube(pts,s*.42,m,taper=lambda t:1.05-.8*t)
def berry(p,r=.15):
    b=mat('#2c3a78',.45,sheen=.5,bump=('noise',9,.1));sph(p,r,b);t=random.uniform(0,6);c=mat('#141c42',.7);d=Vector((.35*math.cos(t),.35*math.sin(t)-.35,.85)).normalized();q=Vector(p)+d*r*.93
    o=tor(q,r*.34,r*.12,c);o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
mint=lambda:mat('#4fae4a',.5,sss=.2)
def tops(k,P,z,full):
    random.seed(11)
    if k=='blu':
        c=cream()
        S=[(1.22*math.cos(a),1.22*math.sin(a)) for a in [i*2*pi/12 for i in range(12)]] if full else [P(.82,.28,0)[:2],P(.82,.75,0)[:2]]
        for x,y in S: swirl((x,y,z),.21,c);berry((x,y,z+.36),.13)
        L=[(random.uniform(0,.78),random.uniform(0,2*pi)) for _ in range(46)] if full else []
        for i,(r,a) in enumerate(L): berry((r*math.cos(a),r*math.sin(a),z+.12+.17*(1-r)*random.random()),random.uniform(.12,.16))
        if not full:
            for r,q in((.22,.5),(.40,.3),(.42,.72),(.56,.5),(.60,.15),(.62,.88)): x,y,_=P(r,q,0);berry((x,y,z+.12),.13)
        x,y=(0,-.1) if full else P(.35,.5,0)[:2]
        for t in(-.6,.5,1.6): leaf((x,y,z+.28),(.55,0,t),.36,.13,mint(),.1,.3)
    if k=='nut':
        a1=mat('#a9682f',.45,bump=('noise',6,.6,.06));a2=mat('#d9a566',.5,bump=('noise',5,.4,.05));g=mat('#7a3d10',.4)
        S=[(r*1.45*math.cos(a),r*1.45*math.sin(a)) for r,a in [(math.sqrt(random.random())*.92,random.uniform(0,2*pi)) for _ in range(95)]] if full else [P(random.uniform(.2,.93),random.uniform(.14,.86),0)[:2] for _ in range(15)]
        for i,(x,y) in enumerate(S):
            r=random.uniform(.10,.15);w=random.uniform(0,3)
            if i%3==0: sph((x,y,z+.1),r,a2,(1.5,.85,.7),(0,random.uniform(-.4,.4),w))# almond
            elif i%3==1: sph((x,y,z+.11),r*.95,a1)# hazelnut
            else:
                for s in(-1,1): sph((x+s*.06*math.cos(w),y+s*.06*math.sin(w),z+.1),r*.9,g,(1.25,.6,.8),(0,0,w+pi/2))
    if k=='mat':
        c=cream('#fbf7e8');S=[(1.18*math.cos(a),1.18*math.sin(a)) for a in [i*2*pi/10 for i in range(10)]] if full else [P(.80,.5,0)[:2]]
        for x,y in S: swirl((x,y,z),.23,c)
        b=mat('#5fae4a',.35,coat=.3,sss=.2);d=mat('#3d8a35',.4)
        for i in range(3 if full else 1):
            x,y,hh=((-.28,.12,1.0),(.02,.0,1.3),(.3,.1,.8))[i] if full else (*P(.42,.5,0)[:2],.62)
            for q in range(int(hh/.27)): cyl((x,y,z+.14+q*.27),.095,.26,b,(0,0,0),.02);tor((x,y,z+.28+q*.27),.095,.018,d)
            for t in(-.9,.7): leaf((x,y,z+hh*.8),(.7,0,t),.55,.09,mint(),-.15,.25)
    if k=='tro':
        K=[mat('#ff9a1f',.3,coat=.6,sss=.35),mat('#ffc93a',.3,coat=.6,sss=.35),mat('#8ecb45',.3,coat=.6,sss=.3,tex=('noise',6),c2='#c4e88a'),mat('#f0405a',.3,coat=.6,sss=.3)]
        N=70 if full else 13
        for i in range(N):
            if full: r=math.sqrt((i+.5)/N)*1.32;a=i*2.399;x,y=r*math.cos(a),r*math.sin(a)
            else: r=[.25,.42,.42,.60,.60,.60,.60,.78,.78,.78,.78,.92,.92][i];q=[.5,.3,.72,.14,.40,.64,.88,.12,.36,.62,.88,.25,.72][i];x,y=P(r,q,0)[:2]
            j=(i*7)%4;t=random.uniform(0,3)
            if j==3: sph((x,y,z+.13),.14,K[3],(1,1,1.15))
            else: bpy.ops.mesh.primitive_cube_add(size=.25,location=(x,y,z+.12),rotation=(random.uniform(-.3,.3),random.uniform(-.3,.3),t));o=bpy.context.object;o.data.materials.append(K[j]);q=o.modifiers.new('b','BEVEL');q.width=.05;q.segments=3
        for t in((.2,1.9,3.4) if full else (.4,)): x,y=(.9*math.cos(t),.9*math.sin(t)) if full else P(.5,.5,0)[:2];leaf((x,y,z+.22),(.6,0,t),.4,.14,mint(),.1,.3)
    if k=='lem':
        c=cream('#fffaf0');y1=mat('#ffd91f',.35,coat=.4,sss=.3);w=mat('#fffbe4',.5);p2=mat('#ffe766',.3,coat=.5,sss=.4)
        def slicel(x,y,yaw,s=.34,z0=0):
            R=Matrix.Translation((x,y,z+s*.95+z0))@Matrix.Rotation(yaw,4,'Z')@Matrix.Rotation(pi/2-.25,4,'X')
            for r,h,m in((s,.07,y1),(s*.90,.078,w)): o=cyl((0,0,0),r,h,m,bev=.012);o.matrix_world=R
            for i in range(8):
                a=i*pi/4;q=[(.16,0),(.80,-.29),(.86,0),(.80,.29)]
                for h in(1,): o=plate([(s*(u*math.cos(a)-v*math.sin(a)),s*(u*math.sin(a)+v*math.cos(a))) for u,v in q],.09,p2,bev=.006);o.matrix_world=R
        S=[(1.18*math.cos(a),1.18*math.sin(a),a) for a in [i*2*pi/12-pi/2 for i in range(12)]] if full else [(*P(.80,.5,0)[:2],-pi/2+.4)]
        for i,(x,y,a) in enumerate(S):
            swirl((x,y,z),.2,c)
            if i%2==0: slicel(x*(1.0 if full else 1),y,(a+pi/2 if full else .35),.27,.16)
        if full: slicel(-.2,-.05,.2,.42);slicel(.3,.15,-.35,.38)
        else: slicel(*P(.42,.5,0)[:2],.35,.3)
B={'blu':('#fff6ea','#b9a2dd',None,'#f6dfae','#8f7cc4'),'nut':('#c98a4a',None,'#7a3d12','#d9a566','#f6e3c4'),'mat':('#a9c97a',None,None,'#7fa84e','#fbf7e8'),'tro':('#fff6ea',None,None,'#ffe08a','#ffb03a'),'lem':('#fff2a8',None,'#ffd84a','#fff0b4','#ffe24a')}
def mk(k,full):
    ic,_,dr,sp,fl=B[k];I=cream(ic);D=mat(dr,.15,coat=.7,sss=.2) if dr else None;R,h=1.5,1.0
    if full: plateS();shell(R,h,I,D);tops(k,None,h+(.05 if dr else 0),1)
    else:
        P=wedge(R*1.15,h,.72,[(.05,.30,1),(.30,.38,2),(.38,.62,1),(.62,.70,2),(.70,.93,1)],I,[sponge(sp),cream(fl)],D);tops(k,P,h,0)
for k in B:
    H['c_'+k]=(lambda k:lambda:mk(k,1))(k);H['s_'+k]=(lambda k:lambda:mk(k,0))(k)
if __name__=='__main__':
    for k in hats1.SEL if sys.argv[1]!='all' else list(H):
        if k not in H: continue
        try:
            reset();H[k]();c=k[:2]=='c_';s=k[:2]=='s_';shot(k,hats1.W,int(hats1.W*(.72 if c else .85 if s else 1)),26 if c else 24 if s else 4,yaw=-32 if s else 0,fit=1.03)
        except Exception as e: import traceback;print('ERR',k,traceback.format_exc()[-400:])
