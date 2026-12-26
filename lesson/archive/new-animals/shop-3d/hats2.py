import sys;sys.path.insert(0,'/tmp/claude-0/s/158498998712/scratchpad/b3')
import lib;from lib import *
import hats1;from hats1 import brim,felt,satin,GOLD,SILV,pi
H={}
def item(f): H[f.__name__]=f;return f
def crown(R,h,metal,gem,n=8,ball=None):
    v=[];f=[];N=n*16;K=8
    for j in range(N):
        a=2*pi*j/N-pi/2;u=(j%16)/16;p=abs(u-.5)*2;top=h*(.42+.58*p**1.7)
        for i in range(K): t=i/(K-1);r=R*(1+.10*t);v.append((r*math.cos(a),r*math.sin(a),top*t))
    for j in range(N):
        for i in range(K-1): q=((j+1)%N)*K;f.append((j*K+i,q+i,q+i+1,j*K+i+1))
    mesh(v,f,metal,None,1,1,.05);tor((0,0,.0),R*1.01,.055,metal);tor((0,0,h*.26),R*1.035,.03,metal)
    for j in range(n):
        a=2*pi*j/n-pi/2;b=a+pi/n;sph((R*1.12*math.cos(a),R*1.12*math.sin(a),h*1.04),.075,ball or metal)
        sph((R*1.06*math.cos(a),R*1.06*math.sin(a),h*.55),.10,gem,(1,1,1.35));sph((R*1.05*math.cos(b),R*1.05*math.sin(b),h*.13),.058,gem);sph((R*1.05*math.cos(a),R*1.05*math.sin(a),h*.13),.058,ball or gem)
# --- panda
@item
def bam():
    s=mat('#dcb45f',.65,bump=('uvweave',(90,26,1),1,.05),tex=('uvweave',(90,26,1)),c2='#b3802f');lathe([(0,1.0),(.06,.98),(.5,.68),(1.0,.36),(1.5,.06),(1.62,0),(1.6,-.03)],s);tor((0,0,.01),1.61,.04,mat('#8a5a22',.6));tor((0,0,.92),.13,.03,mat('#8a5a22',.6))
    for q in(.33,.62): tor((0,0,1-q*.985),1.62*q+.02,.016,mat('#9c6a28',.6))
@item
def jad(): crown(1.0,.85,GOLD(),mat('#1f9d63',.12,coat=1,sss=.3),8)
@item
def bkt():
    c=mat('#4f8f4a',.85,sheen=.4,bump=('uvweave',(220,70,1),.5,.01));lathe([(0,.86),(.6,.86),(.84,.83),(.88,.76),(.97,.12),(.98,.06),(1.0,.02),(1.2,-.14),(1.42,-.34),(1.44,-.37),(1.41,-.37)],c)
    for z,r in((.10,.982),(.72,.89)): tor((0,0,z),r,.012,mat('#dff0cf',.8))
    for r,z in((1.12,-.075),(1.24,-.175),(1.35,-.27)): tor((0,0,z),r,.008,mat('#3a6e37',.8))
    g=mat('#e9f5d8',.7);d=mat('#cfe8b0',.7)
    for i in range(9):
        a=-pi/2+(i-4)*.42;x,y=.945*math.cos(a),.945*math.sin(a)
        for k,(t,w) in enumerate(((.5,0),(-.45,0),(.05,.0))): leaf((x*1.0,y*1.0,.42+(.1 if i%2 else -.05)),(pi/2-.12,t+pi*0,a+pi/2),.27,.055,g if k<2 else d,-.05,.05)
@item
def hdp():# headphones
    k=mat('#17181d',.35,coat=.4);r=mat('#d8262f',.25,coat=.7);s=SILV();P=[(1.12*math.cos(t),0,1.05*math.sin(t)) for t in [pi*i/24 for i in range(25)]]
    tube(P,.085,k);tube([(x*1.03,y,z*1.03+.02) for x,y,z in P[5:20]],.11,r)
    for q in(-1,1): cyl((q*1.12,0,-.12),.40,.16,r,(0,pi/2,0),.05);cyl((q*1.03,0,-.12),.36,.14,k,(0,pi/2,0),.06);cyl((q*1.215,0,-.12),.22,.05,s,(0,pi/2,0),.015);cyl((q*1.13,0,.24),.05,.3,s)
@item
def fez():
    c=felt('#b8162a');lathe([(0,1.08),(.55,1.08),(.68,1.06),(.72,1.0),(.95,.02),(.95,0),(.92,-.01)],c);lathe([(.945,.02),(.965,.05),(.94,.17),(.925,.19)],mat('#e2a32b',.35,1,bump=('uvweave',(60,3,1),.6)))
    g=mat('#1d1a1c',.6,sheen=.5);y=mat('#e2a32b',.5,.3,bump=('uvrib',(30,1,1),.8));sph((0,0,1.1),.06,y);tube([(0,0,1.1),(.3,-.2,1.17),(.62,-.42,1.08),(.72,-.52,.8)],.022,y);sph((.72,-.53,.78),.075,y)
    for i in range(16): a=i*2*pi/16;tube([(.72+.03*math.cos(a),-.53+.03*math.sin(a),.76),(.72+.07*math.cos(a),-.54+.07*math.sin(a),.55),(.72+.075*math.cos(a),-.55+.07*math.sin(a),.36)],.02,y)
@item
def pom():
    W,B='#f4f2ee','#24242a';M=[mat(c,.9,sheen=.6,bump=('uvknit',(60,30,1),1,.05)) for c in(W,B)]
    lathe([(1.0,.15),(1.03,.3),(1.0,.6),(.88,.95),(.62,1.24),(.3,1.38),(0,1.4)],M[0],n=96,mats=([M[1]],lambda u,v:int(v*6)%2));lathe([(1.0,-.1),(1.09,-.06),(1.12,.08),(1.09,.24),(1.0,.28)],mat(B,.9,sheen=.6,bump=('uvrib',(100,1,1),1,.06)))
    f=mat(W,.95,sheen=1);random.seed(3);sph((0,0,1.62),.24,f)
    for i in range(420):
        z=random.uniform(-1,1);a=random.uniform(0,2*pi);q=math.sqrt(1-z*z);d=Vector((q*math.cos(a),q*math.sin(a),z));L=random.uniform(.30,.40);w=Vector((random.uniform(-1,1),random.uniform(-1,1),random.uniform(-1,1)))*.05;tube([Vector((0,0,1.62))+d*.2,Vector((0,0,1.62))+d*(L*.8)+w*.4,Vector((0,0,1.62))+d*L+w],.014,f)
# --- parrot
@item
def pir():
    k=mat('#15131a',.75,sheen=.3,bump=('noise',70,.3));g=mat('#e2a32b',.35,1,bump=('noise',60,.3))
    lathe([(0,.78),(.4,.78),(.72,.68),(.86,.4),(.92,0)],k)
    def f(r,z,a,t):
        q=(r-.92)/.75;w=(.5+.5*math.cos(3*(a-pi/2+pi)))
        up=(1-w)**1.0;return(r*math.cos(a)*(1-.28*q*up),r*math.sin(a)*(1-.28*q*up),.78*q*up-.05*q*w)
    p=[(.92+.75*i/9,0) for i in range(10)];lathe(p,k,fn=f,thick=.05,n=120)
    pts=[f(1.67,0,a,1) for a in [2*pi*i/60 for i in range(60)]];tube(pts,.04,g,True)
    w=mat('#f3efe4',.6,sss=.2);Y=-1.22;b=mat('#15131a',.8);C=.42
    sph((0,Y,C+.05),.17,w,(1,.5,.9));sph((0,Y-.0,C-.09),.10,w,(1,.5,.8))
    for s in(-1,1):
        sph((s*.066,Y-.085,C+.045),.045,b,(1,.5,1.1));tube([(-s*.3,Y+.02,C-.26),(s*.3,Y+.02,C-.06)],.032,w)
        for d in((.3,-.06),(-.3,-.26)): sph((s*d[0]+.02,Y+.02,C+d[1]+.03),.045,w);sph((s*d[0]-.0,Y+.02,C+d[1]-.03),.045,w)
@item
def cpt():
    w=mat('#f8f8f6',.75,sheen=.4,bump=('noise',80,.12));n=mat('#152347',.6,sheen=.4,bump=('uvweave',(200,20,1),.4,.01));g=GOLD()
    lathe([(.98,.36),(1.06,.42),(1.34,.62),(1.4,.72),(1.3,.80),(.8,.86),(0,.88)],w,fn=lambda r,z,a,t:(r*math.cos(a),r*math.sin(a),z+.10*r*(-math.sin(a))*(z>.4)));tube([(1.395*math.cos(a),1.395*math.sin(a),.71-.14*math.sin(a)) for a in [i*2*pi/50 for i in range(50)]],.025,n,True)
    lathe([(.98,0),(1.0,.02),(1.0,.36),(.98,.38)],n)
    v=[];f=[]
    for i in range(25):
        a=pi+pi*(.12+.76*i/24)
        for j in range(6): k=j/5;r=1.0+.55*k*math.sin(pi*(i/24*.9+.05))**.6;v.append((r*math.cos(a),r*math.sin(a),.03-.30*k**1.2))
    for i in range(24):
        for j in range(5): q=i*6+j;f.append((q,q+6,q+7,q+1))
    mesh(v,f,mat('#0b0c10',.08,coat=1),None,1,1,.04)
    tube([(1.03*math.cos(a),1.03*math.sin(a),.10) for a in [pi+pi*(.1+.8*i/20) for i in range(21)]],.032,g)
    for s in(-1,1): sph((s*.98,-.33,.1),.055,g)
    y=-1.04;tube([(0,y-.02,.2),(0,y-.05,.5)],.028,g);tor((0,y-.06,.56),.05,.018,g,(pi/2,0,0));tube([(-.12,y-.05,.44),(.12,y-.05,.44)],.022,g);tube([(-.19,y,.32),(-.15,y-.03,.22),(0,y-.04,.17),(.15,y-.03,.22),(.19,y,.32)],.03,g)
@item
def pin():# pineapple hat
    b=mat('#e0a21f',.5,bump=('uvknit',(26,14,1),1,.14),tex=('uvknit',(26,14,1),(0,.75)),c2='#f6cf4a');lathe([(1.0,0),(1.1,.12),(1.16,.5),(1.08,1.0),(.8,1.42),(.4,1.62),(0,1.66)],b)
    random.seed(2)
    for ring,(n,L,t) in enumerate(((11,.62,.95),(9,.85,.6),(7,1.05,.28),(3,1.1,.08))):
        for i in range(n): a=2*pi*i/n+ring*.35;leaf((.13*math.cos(a)*(3-ring)/2,.13*math.sin(a)*(3-ring)/2,1.56),(pi/2-t,0,a-pi/2),L,.10,mat('#4d9a2f' if (i+ring)%2 else '#2f7d33',.5,sss=.15),-.25*(1 if ring<3 else 0),.35)
def petal(c,L,W,n,p,tilt=.7,m=None,rot=0,yaw=0,cen='#f6c62b',R=0):
    M=m or mat(c,.55,sss=.35,bump=('noise',9,.2));from mathutils import Matrix
    for i in range(n):
        a=2*pi*i/n+rot;o=leaf((0,0,0),(0,0,0),L,W,M,.18,.22,10);o.matrix_world=Matrix.Translation(p)@Matrix.Rotation(yaw,4,'Z')@Matrix.Rotation(pi/2,4,'X')@Matrix.Rotation(a,4,'Z')@Matrix.Rotation(tilt,4,'X')
@item
def hib():# hibiscus wreath
    G=[mat(c,.5,sss=.2) for c in('#2f8a3a','#4aa548')];C=['#e8274a','#ff8a1f','#f7c325','#e84a9a','#e8274a','#ff8a1f','#e84a9a'];random.seed(4)
    for i in range(40): a=2*pi*i/40;leaf((1.1*math.cos(a),1.1*math.sin(a),0),(random.uniform(.2,1.1),random.uniform(-.4,.4),a-pi/2+random.uniform(-.7,.7)),.5,.13,G[i%2],-.2)
    for i in range(12):
        a=-pi/2+(i-5.5)*.52;p=(1.2*math.cos(a),1.2*math.sin(a),.12+.05*(i%2));petal(C[i%7],.36,.17,5,p,.55,yaw=a+pi/2,rot=i)
        d=Vector((math.cos(a),math.sin(a),.25));tube([p,Vector(p)+d*.34],.02,mat('#fff0a0',.5));sph(Vector(p)+d*.36,.045,mat('#f6c62b',.6))
@item
def rob():
    c=felt('#2f7d3a');d=felt('#256430')
    v=[];f=[];N=48;K=12
    for j in range(N):
        a=2*pi*j/N
        for i in range(K):
            t=i/(K-1);x=1.12*(1-t**2.4)*math.cos(a)-.25*t;y=.95*(1-t**1.5)*math.sin(a);v.append((x,y,.15+1.05*t**.9*(1-.18*math.cos(a)*(1-t))))
    for j in range(N):
        for i in range(K-1): q=((j+1)%N)*K;f.append((j*K+i,q+i,q+i+1,j*K+i+1))
    mesh(v,f,c,None,1,1)
    lathe([(.98,0),(1.06,.04),(1.2,.3),(1.22,.42),(1.2,.44)],d,fn=lambda r,z,a,t:((r+.1+(.45*t if math.cos(a)>0 else 0)*max(0,math.cos(a))**3)*math.cos(a),r*.92*math.sin(a),z+(-.18*t if math.cos(a)>.6 else 0)*(math.cos(a)-.6)*2.5),thick=.04)
    R=mat('#d8262f',.5,sheen=.5);w=mat('#f4efe2',.4);P=[(-.75,-.72,.2),(-.95,-.78,.75),(-1.25,-.72,1.35),(-1.75,-.62,1.8)];tube(P,.022,w)
    for i in range(46):
        t=i/45;k=t*3;a=min(2,int(k));u=k-a;q=Vector(P[a]).lerp(Vector(P[a+1]),u)
        for s in(-1,1): L=.34*math.sin(pi*(t*.88+.08))**.6;tube([q,q+Vector((s*L*.6-.10,-.02,.12)),q+Vector((s*L-.24,-.03,.30))],.017,R,taper=lambda z:1.2-.9*z)
# --- duck
@item
def rai():
    y=mat('#f7c51a',.22,coat=.6);lathe([(0,.95),(.3,.93),(.62,.78),(.84,.48),(.92,.1),(.96,.03),(1.2,-.12),(1.5,-.36),(1.52,-.40),(1.49,-.40)],y,fn=lambda r,z,a,t:(r*math.cos(a),r*math.sin(a)*(1+.10*(r>1)*(math.sin(a)>0)),z-(r>1)*(r-1)*.35*math.sin(a)))
    for i in range(6): a=i*pi/3+pi/6;tube([(.02*math.cos(a),.02*math.sin(a),.96),(.315*math.cos(a),.315*math.sin(a),.935),(.64*math.cos(a),.64*math.sin(a),.785),(.86*math.cos(a),.86*math.sin(a),.48),(.935*math.cos(a),.935*math.sin(a),.12)],.016,mat('#d99f0c',.3,coat=.5))
    lathe([(.925,.08),(.95,.1),(.93,.24),(.91,.26)],mat('#2a4f8f',.3,coat=.5))
@item
def sai():
    w=mat('#fbfbf8',.7,sheen=.4,bump=('uvweave',(220,40,1),.3,.01));b=mat('#1f4fa8',.6,sheen=.3);lathe([(0,.62),(.5,.6),(.8,.5),(.94,.25),(.96,0)],w);lathe([(.97,-.05),(1.06,-.04),(1.2,.34),(1.19,.42),(1.15,.42)],w)
    for z,r in((.10,1.115),(.2,1.15)): tor((0,0,z),r,.018,b)
    y=-1.13;tube([(.0,y,.03),(.0,y-.06,.3)],.022,b);tor((0,y-.08,.335),.035,.012,b,(pi/2,0,0));tube([(-.08,y-.06,.26),(.08,y-.06,.26)],.016,b);tube([(-.14,y-.03,.14),(-.1,y-.02,.06),(0,y-.02,.02),(.1,y-.02,.06),(.14,y-.03,.14)],.022,b)
@item
def shw():
    c=mat('#6fc3e8',.3,coat=.3,sheen=.2,tex=('uvdots',(26,9,1)),c2='#ffffff');lathe([(.88,.02),(.9,.05),(1.06,.12),(1.26,.36),(1.28,.62),(1.1,.92),(.7,1.1),(.3,1.14),(0,1.14)],c,n=160,fn=lambda r,z,a,t:(r*(1+.022*math.sin(a*34)*(1-t)**2)*math.cos(a),r*(1+.022*math.sin(a*34)*(1-t)**2)*math.sin(a),z))
    lathe([(.86,.06),(.95,.02),(1.06,-.10),(1.08,-.14)],mat('#6fc3e8',.35,coat=.3),n=200,fn=lambda r,z,a,t:(r*math.cos(a),r*math.sin(a),z+.05*math.sin(a*30)*t),thick=.02)
    b=mat('#f58ab0',.4,sheen=.4)
    for s in(-1,1): sph((s*.17,-.98,.12),.15,b,(1,.4,.75),(0,s*.3,0))
    sph((0,-1.02,.11),.06,b)
@item
def umb():
    C=[mat(c,.35,coat=.3) for c in('#e23b34','#ff8a1f','#f7c325','#3aa655','#2f7fd6','#8a4fc0','#e84a9a','#36b7b0')];N=8
    pr=[(1.6*math.sin(t),1.0*math.cos(t)) for t in [i*pi*.42/14 for i in range(15)]]
    def f(r,z,a,t): q=((a+pi/2)*N/(2*pi))%1;s=math.sin(pi*q);return(r*(1-.05*s*t)*math.cos(a),r*(1-.05*s*t)*math.sin(a),z+.13*s*t*t)
    lathe(pr,C[0],n=96,mats=(C[1:],lambda u,v:int(u*N)%N),fn=f,thick=.02);s=SILV();cyl((0,0,1.06),.03,.2,s,bev=0);sph((0,0,1.17),.05,s)
    for i in range(N): a=2*pi*i/N-pi/2;tube([f(r,z+.012,a,k/14) for k,(r,z) in enumerate(pr)],.012,s);p=f(*pr[-1],a,1);sph(p,.035,s)
    cyl((0,0,.32),.035,.7,s,bev=0);lathe([(.62,-.16),(.7,-.13),(.7,.02),(.64,.05)],mat('#2f7fd6',.6,sheen=.4))
@item
def swn(): crown(1.0,.95,SILV(),mat('#2f7fd6',.06,coat=1),8,mat('#f7f3ee',.18,coat=1,sss=.3))
@item
def lot():# lotus flower
    from mathutils import Matrix
    g=mat('#3f9a4a',.45,sss=.15,bump=('noise',5,.25));lathe([(0,.0),(.6,.0),(1.05,.06),(1.45,.02),(1.5,-.02)],g,fn=lambda r,z,a,t:(r*math.cos(a),r*math.sin(a),z+.04*math.sin(a*6)*r))
    for ring,(n,L,W,t,c) in enumerate(((11,1.15,.27,.42,'#f2a6c8'),(10,1.05,.26,.75,'#f7bcd6'),(8,.9,.24,1.05,'#fbd2e3'),(6,.72,.2,1.32,'#fde4ee'))):
        M=mat(c,.5,sss=.4,bump=('noise',7,.15))
        for i in range(n): o=leaf((0,0,0),(0,0,0),L,W,M,.16,.5,11);o.matrix_world=Matrix.Translation((0,0,.08+.03*ring))@Matrix.Rotation(2*pi*i/n+ring*.3,4,'Z')@Matrix.Rotation(t,4,'X')
    sph((0,0,.35),.2,mat('#f6c62b',.6,bump=('voronoi',12,.8)),(1,1,.8))
if __name__=='__main__':
    for k in hats1.SEL if sys.argv[1]!='all' else list(H):
        if k not in H: continue
        try: reset();H[k]();shot(k,hats1.W,hats1.W,{'jad':8,'swn':8,'hdp':4,'hib':24,'lot':16,'umb':6}.get(k,13))
        except Exception as e: import traceback;print('ERR',k,traceback.format_exc()[-300:])
