import sys;sys.path.insert(0,'/tmp/claude-0/s/158498998712/scratchpad/b3')
import lib;from lib import *
pi=math.pi;H={}
def item(f): H[f.__name__]=f;return f
def brim(r0,r1,z=0,curl=0,n=10): return [(r0+(r1-r0)*i/n,z+curl*(i/n)**2) for i in range(n+1)]
felt=lambda c,**k:mat(c,.85,sheen=.6,bump=('noise',90,.25,.01),**k)
satin=lambda c:mat(c,.32,sheen=.3,bump=(('noise'),(3,3,40),.12,.02))
GOLD=lambda:mat('#e2a32b',.22,1);SILV=lambda:mat('#d9dde3',.2,1)
# --- rabbit
@item
def mag():
    b=mat('#0c0b0f',.38,sheen=.35,bump=('noise',120,.12,.01));lathe([(0,1.62),(.55,1.64),(.86,1.63),(.95,1.58),(.93,1.4),(.86,.9),(.82,.4),(.84,.06),(.9,0)]+brim(.95,1.5,0,.0)[1:]+[(1.53,-.02),(1.5,-.05),(.86,-.05)],b,fn=lambda r,z,a,t:(r*math.cos(a),r*math.sin(a),z+(.16*(r-.9)/.6*math.cos(a)**2 if r>.9 and z<.1 else 0)))
    lathe([(.875,.05),(.885,.1),(.86,.34),(.845,.36)],satin('#c4162b'));sph((.0,-.9,.2),.09,GOLD(),(1,.5,1))
@item
def boa():
    s=mat('#e8c779',.7,bump=('uvweave',(150,46,1),.8,.02),tex=('uvweave',(150,46,1)),c2='#c99a45');lathe([(0,.72),(.5,.72),(.84,.71),(.9,.66),(.9,.3),(.91,0)]+brim(.95,1.55)+[(1.57,-.03),(1.52,-.06),(.9,-.06)],s)
    lathe([(.915,.05),(.925,.08),(.925,.36),(.912,.38)],mat('#f4f0e6',.5,tex=('uvrows',(1,3.,1),(.45,.55)),c2='#e0567f',bump=('noise',60,.1)))
@item
def cbn():# carrot beanie
    k=mat('#ef7a1c',.85,sheen=.5,bump=('uvknit',(56,34,1),1,.05));lathe([(1.0,0),(1.05,.1),(1.03,.3),(.93,.75),(.74,1.15),(.45,1.5),(.18,1.68),(0,1.72)],k)
    lathe([(1.02,-.05),(1.1,0),(1.12,.12),(1.1,.26),(1.02,.3)],mat('#f08a30',.9,sheen=.5,bump=('uvrib',(110,1,1),1,.06)))
    g=mat('#3f9b34',.7,sheen=.4,sss=.2)
    for i in range(11):
        a=i*2*pi/11+.3;R=.06+.1*(i%2);tube([(0,0,1.66),(R*math.cos(a)*2,R*math.sin(a)*2,2.0),(math.cos(a)*(.25+.18*(i%3)),math.sin(a)*(.25+.18*(i%3)),2.35+.12*(i%4))],.055,g,taper=lambda t:1.1-.8*t)
@item
def ber():# pink beret
    lathe([(.8,0),(.84,.03),(.86,.13),(1.0,.2),(1.32,.3),(1.42,.42),(1.32,.56),(.9,.68),(.4,.73),(0,.74)],felt('#e58bab'),fn=lambda r,z,a,t:(r*math.cos(a)+.16*max(0,z-.1),r*math.sin(a),z+.13*r*math.cos(a+2.8)*min(1,z*3)+.012*math.sin(a*9)*min(1,z*2)))
    lathe([(.81,-.03),(.88,0),(.89,.1),(.85,.13)],felt('#c96a8d'));tube([(.12,0,.72),(.13,.0,.84),(.17,0,.9)],.035,felt('#e58bab'))
@item
def gar():# garden sun hat
    s=mat('#9fc46a',.8,bump=('uvweave',(120,40,1),.8,.02),tex=('uvweave',(120,40,1)),c2='#7da548');lathe([(0,.86),(.35,.84),(.68,.72),(.86,.45),(.92,.05)]+brim(.97,1.75,0,-.28)+[(1.74,-.33)],s,fn=lambda r,z,a,t:(r*math.cos(a),r*math.sin(a),z+(.07*math.sin(a*5+1)*(r-.95) if r>.95 else 0)))
    lathe([(.93,.02),(.945,.06),(.92,.26),(.90,.28)],satin('#fff3d4'))
    r=mat('#d8202a',.2,coat=1);k=mat('#17120f',.3,coat=.5);p=(.42,-.86,.24)
    sph(p,.15,r,(1,.7,.85));sph((p[0]+.12,p[1]+.02,p[2]+.02),.08,k)
    for d in((-.05,.05),(.03,-.05),(-.07,-.04),(.04,.06)): sph((p[0]+d[0],p[1]-.1,p[2]+d[1]),.026,k)
    y=mat('#f6c62b',.6,sss=.3);w=mat('#ffffff',.6,sss=.3)
    for cx,cz in((-.35,.2),(-.05,.13)):
        for i in range(9): a=i*2*pi/9;sph((cx+.1*math.cos(a),-.94,cz+.1*math.sin(a)),.055,w,(1,.35,.6),(0,-a,0))
        sph((cx,-.97,cz),.05,y)
# --- hamster
@item
def rch():# racing helmet
    r=mat('#d3141f',.12,coat=1);w=mat('#f7f7f5',.12,coat=1);pr=[(1.16*math.sin(t),1.2*math.cos(t)+.12) for t in [i*pi*.62/22 for i in range(23)]]
    lathe(pr,r,mats=([w],lambda u,v:1 if (abs(u-.0)<.028 or abs(u-1)<.028 or abs(u-.5)<.028) else 0),n=108,fn=lambda q,z,a,t:(q*math.cos(a),q*math.sin(a)*1.08,z))
    k=mat('#101216',.4);lathe([(1.03,-.42),(1.1,-.46),(1.14,-.40),(1.12,-.3)],k,fn=lambda q,z,a,t:(q*math.cos(a),q*math.sin(a)*1.08,z))
    v=mat('#1b2a44',.05,coat=1);n=[(1.2*math.sin(t),1.22*math.cos(t)+.12) for t in [pi*(.40+.16*i/10) for i in range(11)]]
    lathe(n,v,n=108,fn=lambda q,z,a,t:(q*math.cos(a)*1.005,q*math.sin(a)*1.1 if math.sin(a)<-.12 else q*math.sin(a)*1.0-.0,z if math.sin(a)<-.12 else .3+.0*z))
    for s in(-1,1): cyl((s*1.16,-.12,.1),.17,.1,mat('#e9c54a',.25,1),(0,pi/2,0))
    lathe([(.0,.02),(.2,.02),(.24,0),(.2,-.02)],w).location=(0,-1.19,.86)
@item
def chf():
    w=mat('#fbfaf6',.8,sheen=.4,bump=('noise',40,.1));lathe([(.9,0),(.94,.03),(.95,.35),(.94,.62),(.9,.66)],mat('#fbfaf6',.8,sheen=.4,bump=('uvrib',(60,1,1),.35,.04)))
    def f(r,z,a,t): q=1+.07*math.sin(a*11+2*t)*math.sin(pi*min(1,t*1.15))+.05*math.sin(a*4+1)*t;return(r*q*math.cos(a)+.08*t,r*q*math.sin(a),z+.07*math.cos(a*3)*t*(r>.2)+.05*math.sin(a*7)*t*(r>.3))
    lathe([(.9,.58),(1.0,.75),(1.28,1.0),(1.42,1.3),(1.36,1.58),(1.05,1.78),(.6,1.82),(.25,1.74),(0,1.7)],w,n=132,fn=f)
@item
def aco():# acorn cap
    b=mat('#8a5a2c',.75,bump=('uvknit',(40,13,1),1,.12),tex=('uvknit',(40,13,1),(0,.8)),c2='#b98548');b.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.3
    lathe([(.95,-.08),(1.12,-.06),(1.22,.08),(1.2,.3),(1.05,.62),(.75,.9),(.4,1.05),(.12,1.1),(0,1.1)],b);tube([(0,0,1.05),(.02,0,1.3),(.12,0,1.5),(.26,-.02,1.62)],.085,mat('#6b4420',.8,bump=('noise',14,.6)),taper=lambda t:1.15-.35*t)
    g=mat('#5f9a35',.55,sss=.2);leaf((.12,-.1,1.22),(.4,.3,-1.15),.75,.2,g)
@item
def prp():# propeller cap
    C=[mat(c,.7,sheen=.4,bump=('noise',70,.15)) for c in('#e23b34','#f7c325','#2f7fd6','#3aa655')];pr=[(1.02*math.sin(t),.92*math.cos(t)) for t in [i*pi*.5/16 for i in range(17)]]
    lathe(pr,C[0],n=96,mats=(C[1:],lambda u,v:int(u*8+.5)%4));lathe([(1.0,-.03),(1.04,.0),(1.04,.09),(1.01,.11)],mat('#2360b8',.7,sheen=.3))
    v=[];f=[]
    for i in range(21):
        a=pi+pi*(.12+.76*i/20)
        for j in range(5): r=1.0+.62*j/4*math.sin(pi*(i/20*.9+.05))**.6;v.append((r*math.cos(a),r*math.sin(a),.02-.12*(j/4)**1.6))
    for i in range(20):
        for j in range(4): q=i*5+j;f.append((q,q+5,q+6,q+1))
    mesh(v,f,mat('#e23b34',.6,sheen=.3),None,1,1,.04)
    s=mat('#c9ced6',.3,1);cyl((0,0,1.05),.035,.3,s,bev=0);sph((0,0,1.2),.07,mat('#f7c325',.25,coat=1))
    for d in(0,1): o=plate([(.05,-.03),(.35,-.15),(.72,-.13),(.8,0),(.72,.09),(.35,.07),(.05,.04)],.02,mat('#e23b34' if d else '#2f7fd6',.25,coat=1),(0,0,1.18),(.35 if d else -.35,0,pi*d+.18))
@item
def bsb():# baseball cap
    c=mat('#1f9c94',.75,sheen=.4,bump=('noise',80,.2));pr=[(1.02*math.sin(t),.98*math.cos(t)) for t in [i*pi*.5/16 for i in range(17)]]
    lathe(pr,c,n=96,mats=([mat('#fdf6e6',.75,sheen=.4,bump=('noise',80,.2))],lambda u,v:1 if (u<.125 or u>.875) else 0));sph((0,0,.98),.07,c,(1,1,.6))
    v=[];f=[]
    for i in range(25):
        a=pi+pi*(.1+.8*i/24)
        for j in range(6): k=j/5;r=1.0+.8*k*math.sin(pi*(i/24*.9+.05))**.55;x=r*math.cos(a);v.append((x,r*math.sin(a),.05-.10*k-.14*x*x))
    for i in range(24):
        for j in range(5): q=i*6+j;f.append((q,q+6,q+7,q+1))
    mesh(v,f,c,None,1,1,.05)
    n=mat('#c98a3b',.6,bump=('noise',9,.4));sph((0,-.93,.42),.2,n,(.85,.35,1.0));sph((0,-.92,.58),.2,mat('#6b4420',.8,bump=('voronoi',18,.8)),(1.02,.42,.5))
@item
def lau():# laurel wreath
    g=mat('#e0a92e',.28,1,bump=('noise',8,.15))
    for s in(-1,1):
        for i in range(12):
            a=-pi/2+s*(.16+i*.235);x,y=math.cos(a)*1.02,math.sin(a)*1.02
            for u in(-1,1): leaf((x,y,.02*i),(.5*u+.5,0,a+(pi/2 if s>0 else -pi/2)-pi/2+u*.5),.5,.12,g,.15,.3)
    tor((0,0,.02),1.02,.03,g);b=satin('#c4162b')
SEL=(sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1]!='all' else list(H));lib.SPP=int(sys.argv[2]) if len(sys.argv)>2 else 16;W=int(sys.argv[3]) if len(sys.argv)>3 else 260
if __name__=='__main__':
    for k in SEL:
        try: reset();H[k]();shot(k,W,W,14 if k!='lau' else 24)
        except Exception as e: print('ERR',k,repr(e))
