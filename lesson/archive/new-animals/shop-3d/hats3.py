import sys;sys.path.insert(0,'/tmp/claude-0/s/158498998712/scratchpad/b3')
import lib;from lib import *
import hats1;from hats1 import satin,brim,pi
from hats2 import petal
H={}
def item(f): H[f.__name__]=f;return f
@item
def wre():# spring flower wreath
    G=[mat(c,.5,sss=.2) for c in('#4c9a45','#7cbd5a')];C=['#f58fb8','#fff6f0','#f2b3d0','#fffaf4','#e86a9c'];random.seed(6)
    for i in range(44): a=2*pi*i/44;leaf((1.08*math.cos(a),1.08*math.sin(a),0),(random.uniform(.2,1.1),random.uniform(-.4,.4),a-pi/2+random.uniform(-.7,.7)),.38,.10,G[i%2],-.2)
    for i in range(18):
        a=-pi/2+(i-8.5)*2*pi/18;p=(1.17*math.cos(a),1.17*math.sin(a),.10+.07*(i%2));petal(C[i%5],.27,.10,7,p,.35,yaw=a+pi/2,rot=i);d=Vector((math.cos(a),math.sin(a),.3));sph(Vector(p)+d*.05,.065,mat('#f6c62b',.7,bump=('voronoi',20,.8)))
@item
def lif():# lifeguard straw hat
    s=mat('#e9c67a',.7,bump=('uvweave',(130,44,1),.9,.03),tex=('uvweave',(130,44,1)),c2='#c0924a');lathe([(0,.80),(.4,.82),(.7,.76),(.86,.58),(.92,.05)]+brim(.97,1.9,0,-.16)+[(1.89,-.21)],s,fn=lambda r,z,a,t:(r*math.cos(a),r*math.sin(a),z+(.10*math.cos(2*a)*(r-.95) if r>.95 else 0)))
    lathe([(.93,.02),(.95,.06),(.925,.28),(.905,.30)],satin('#d8202a'))
    w=mat('#ffffff',.5);y=-.955
    for sx,sz in((.075,.20),(.20,.075)):
        bpy.ops.mesh.primitive_cube_add(size=1,location=(0,y-.01,.17));o=bpy.context.object;o.scale=(sx,.03,sz);o.data.materials.append(w)
if __name__=='__main__':
    for k in H: reset();H[k]();shot(k,hats1.W,hats1.W,{'wre':24}.get(k,13))
