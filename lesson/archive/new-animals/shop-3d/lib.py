# small kit for rendering hats, pendants and cakes with Cycles
import bpy,math,random,sys,os
from mathutils import Vector
OUT='/tmp/claude-0/s/158498998712/scratchpad/b3/out/';os.makedirs(OUT,exist_ok=True)
def rgb(h,a=1):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple(((x+.055)/1.055)**2.4 if x>.04045 else x/12.92 for x in c)+(a,)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
    s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=SPP;s.cycles.use_denoising=True;s.render.film_transparent=True;s.cycles.max_bounces=5
    s.render.threads_mode='FIXED';s.render.threads=THR;s.view_settings.view_transform='Standard';s.render.image_settings.color_mode='RGBA'
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links
    bg=n['Background'];g=n.new('ShaderNodeTexGradient');t=n.new('ShaderNodeTexCoord');m=n.new('ShaderNodeMapping');m.inputs['Rotation'].default_value=(0,math.pi/2,0);r=n.new('ShaderNodeValToRGB')
    l.new(t.outputs['Generated'],m.inputs['Vector']);l.new(m.outputs['Vector'],g.inputs['Vector']);l.new(g.outputs['Color'],r.inputs['Fac']);l.new(r.outputs['Color'],bg.inputs['Color'])
    r.color_ramp.elements[0].color=(.30,.29,.27,1);r.color_ramp.elements[1].color=(.80,.87,.95,1);bg.inputs['Strength'].default_value=.6
    def area(p,e,sz,c=(1,1,1)):
        d=bpy.data.lights.new('a','AREA');d.energy=e;d.size=sz;d.color=c;o=bpy.data.objects.new('a',d);o.location=p;o.rotation_euler=(-Vector(p)).to_track_quat('-Z','Y').to_euler();s.collection.objects.link(o)
    area((-3.2,-4,5),255,2.2,(1,.97,.92));area((4,-3,2),50,3,(.9,.95,1));area((1,4,4),120,2)
SPP,THR=48,3
def mat(c,rough=.6,metal=0,sheen=0,coat=0,bump=None,sss=0,tex=None,c2=None,trans=0,spec=.5):
    """bump: (kind,scale,strength); tex: (kind,scale) mixes c and c2"""
    m=bpy.data.materials.new('m');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF']
    b.inputs['Base Color'].default_value=rgb(c) if isinstance(c,str) else c;b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    b.inputs['Sheen Weight'].default_value=sheen;b.inputs['Coat Weight'].default_value=coat;b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Transmission Weight'].default_value=trans;b.inputs['Specular IOR Level'].default_value=spec
    if sss: b.inputs['Subsurface Radius'].default_value=(.12,.08,.05)
    tc=n.new('ShaderNodeTexCoord')
    def node(kind,scale):
        mp=n.new('ShaderNodeMapping');uv=kind.startswith('uv');l.new(tc.outputs['UV' if uv else 'Object'],mp.inputs['Vector']);sc=scale if isinstance(scale,tuple) else (scale,)*3;mp.inputs['Scale'].default_value=sc;k=kind[2:] if uv else kind
        if k=='noise': t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=1;t.inputs['Detail'].default_value=6;l.new(mp.outputs[0],t.inputs['Vector']);return t.outputs[0]
        if k=='voronoi': t=n.new('ShaderNodeTexVoronoi');t.inputs['Scale'].default_value=1;l.new(mp.outputs[0],t.inputs['Vector']);return t.outputs[0]
        if k=='checker': t=n.new('ShaderNodeTexChecker');t.inputs['Scale'].default_value=1;l.new(mp.outputs[0],t.inputs['Vector']);return t.outputs[1]
        # woven / knitted: product of two sines
        sp=n.new('ShaderNodeSeparateXYZ');l.new(mp.outputs[0],sp.inputs[0])
        def mth(op,a,bv=None):
            q=n.new('ShaderNodeMath');q.operation=op
            for i,v in enumerate((a,bv)):
                if v is None: continue
                if hasattr(v,'links') or hasattr(v,'is_output'): l.new(v,q.inputs[i])
                else: q.inputs[i].default_value=v
            return q.outputs[0]
        x,y=mth('MULTIPLY',sp.outputs[0],2*math.pi),mth('MULTIPLY',sp.outputs[1],2*math.pi)
        if k=='weave': return mth('ADD',mth('MULTIPLY',mth('MULTIPLY',mth('SINE',x),mth('SINE',y)),.5),.5)
        if k=='rib': return mth('ABSOLUTE',mth('SINE',mth('MULTIPLY',x,.5)))
        if k=='rows': return mth('ABSOLUTE',mth('SINE',mth('MULTIPLY',y,.5)))
        if k=='knit': return mth('ABSOLUTE',mth('MULTIPLY',mth('SINE',mth('MULTIPLY',x,.5)),mth('SINE',mth('ADD',mth('MULTIPLY',y,.5),mth('ABSOLUTE',mth('SINE',mth('MULTIPLY',x,.5)))))))
        if k=='stripe': return mth('GREATER_THAN',mth('SINE',x),0)
        if k=='hstripe': return mth('GREATER_THAN',mth('SINE',y),0)
        if k=='dots':
            fx=mth('SUBTRACT',mth('FRACT',mth('ADD',sp.outputs[0],mth('MULTIPLY',mth('FLOOR',sp.outputs[1]),.5))),.5);fy=mth('SUBTRACT',mth('FRACT',sp.outputs[1]),.5)
            return mth('LESS_THAN',mth('ADD',mth('MULTIPLY',fx,fx),mth('MULTIPLY',fy,fy)),.06)
    if tex:
        f=node(*tex[:2]);r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=rgb(c);r.color_ramp.elements[1].color=rgb(c2)
        if len(tex)>2: r.color_ramp.elements[0].position,r.color_ramp.elements[1].position=tex[2]
        l.new(f,r.inputs['Fac']);l.new(r.outputs[0],b.inputs['Base Color'])
    if bump:
        f=node(*bump[:2]);bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump[2];bp.inputs['Distance'].default_value=bump[3] if len(bump)>3 else .02;l.new(f,bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    return m
def mesh(v,f,m,uv=None,smooth=1,sub=0,thick=0):
    me=bpy.data.meshes.new('o');me.from_pydata(v,[],f);me.update();o=bpy.data.objects.new('o',me);bpy.context.scene.collection.objects.link(o)
    if uv:
        L=me.uv_layers.new()
        for p in me.polygons:
            for li,vi in zip(p.loop_indices,p.vertices): L.data[li].uv=uv[li] if len(uv)==len(me.loops) else uv[vi]
    for p in me.polygons: p.use_smooth=bool(smooth)
    if thick: q=o.modifiers.new('t','SOLIDIFY');q.thickness=thick;q.offset=0
    if sub: q=o.modifiers.new('s','SUBSURF');q.levels=q.render_levels=sub
    o.data.materials.append(m);return o
def lathe(pr,m,n=96,fn=None,sub=1,thick=0,mats=None):
    """pr: [(r,z)] profile; fn(r,z,a,t)->(x,y,z) deforms"""
    v=[];uv=[];f=[];K=len(pr)
    for j in range(n+1):
        a=2*math.pi*j/n-math.pi/2
        for i,(r,z) in enumerate(pr):
            v.append(fn(r,z,a,i/(K-1)) if fn else (r*math.cos(a),r*math.sin(a),z));uv.append((j/n,i/(K-1)))
    # weld the seam by reusing the first column
    idx=lambda j,i:(j%n)*K+i;luv=[]
    v=v[:n*K]
    for j in range(n):
        for i in range(K-1):
            f.append((idx(j,i),idx(j+1,i),idx(j+1,i+1),idx(j,i+1)));luv+=[(j/n,i/(K-1)),((j+1)/n,i/(K-1)),((j+1)/n,(i+1)/(K-1)),(j/n,(i+1)/(K-1))]
    o=mesh(v,f,m,luv,1,sub,thick)
    if mats:
        for q in mats[0]: o.data.materials.append(q)
        for k,p in enumerate(o.data.polygons): j,i=divmod(k,K-1);p.material_index=mats[1](j/n,i/(K-1))
    return o
def sph(p,r,m,s=(1,1,1),rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=18,radius=r,location=p,rotation=rot);o=bpy.context.object;o.scale=s;o.data.materials.append(m);bpy.ops.object.shade_smooth();return o
def cyl(p,r,h,m,rot=(0,0,0),bev=.02,n=48):
    bpy.ops.mesh.primitive_cylinder_add(vertices=n,radius=r,depth=h,location=p,rotation=rot);o=bpy.context.object;o.data.materials.append(m)
    if bev: q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=3
    bpy.ops.object.shade_smooth_by_angle(angle=.7);return o
def tor(p,R,r,m,rot=(0,0,0),s=(1,1,1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=72,minor_segments=18,location=p,rotation=rot);o=bpy.context.object;o.scale=s;o.data.materials.append(m);bpy.ops.object.shade_smooth();return o
def tube(pts,r,m,cyc=False,taper=None):
    c=bpy.data.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=5;s=c.splines.new('NURBS');s.points.add(len(pts)-1)
    for i,(q,w) in enumerate(zip(s.points,pts)): q.co=(*w,1);q.radius=taper(i/(len(pts)-1)) if taper else 1
    s.use_endpoint_u=not cyc;s.use_cyclic_u=cyc;s.order_u=3;o=bpy.data.objects.new('c',c);bpy.context.scene.collection.objects.link(o);c.materials.append(m);return o
def plate(pts,h,m,p=(0,0,0),rot=(0,0,0),bev=.02,s=1):
    """flat shape (x,y) extruded"""
    c=bpy.data.curves.new('p','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=h/2;c.bevel_depth=bev;c.bevel_resolution=4;q=c.splines.new('POLY');q.points.add(len(pts)-1);q.use_cyclic_u=True
    for a,w in zip(q.points,pts): a.co=(w[0]*s,w[1]*s,0,1)
    o=bpy.data.objects.new('p',c);o.location=p;o.rotation_euler=rot;bpy.context.scene.collection.objects.link(o);c.materials.append(m);return o
def leaf(p,rot,L,W,m,bend=.25,fold=.15,n=9):
    v=[];f=[]
    for i in range(n):
        t=i/(n-1);w=W*math.sin(math.pi*min(1,t*.94+.06))**.8*(1 if t<.97 else .3);z=bend*L*t*t
        for x in(-1,-.5,0,.5,1): v.append((x*w,t*L,z+fold*W*abs(x)*1.6))
    for i in range(n-1):
        for k in range(4): a=i*5+k;f.append((a,a+1,a+6,a+5))
    o=mesh(v,f,m,None,1,1,.008);o.location=p;o.rotation_euler=rot;return o
def shot(name,w=420,h=420,pitch=12,fit=1.04,yaw=0,lens=70):
    s=bpy.context.scene;bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
    pts=[]
    for o in s.objects:
        if o.type in('MESH','CURVE'):
            e=o.evaluated_get(dg);me=e.to_mesh()
            pts+=[e.matrix_world@q.co for q in me.vertices][::3];e.to_mesh_clear()
    a,b=math.radians(pitch),math.radians(yaw);d=Vector((math.sin(b)*math.cos(a),-math.cos(b)*math.cos(a),math.sin(a)))
    c=Vector([(min(p[i] for p in pts)+max(p[i] for p in pts))/2 for i in range(3)])
    cam=bpy.data.cameras.new('c');cam.lens=lens;o=bpy.data.objects.new('c',cam);s.collection.objects.link(o);s.camera=o;s.render.resolution_x=w;s.render.resolution_y=h
    q=(-d).to_track_quat('-Z','Y');o.rotation_euler=q.to_euler();R=q.to_matrix().inverted()
    D=12.;P=[R@(p-c) for p in pts];ww=max(abs(p.x)/(D-p.z) for p in P)*2;hh=[p.y/(D-p.z) for p in P];my=(max(hh)+min(hh))/2;HH=max(hh)-min(hh)
    fov=max(ww,HH*w/h)*fit;cam.angle_x=2*math.atan(fov/2);cam.shift_y=my/fov;o.location=c+d*D;cam.clip_end=100
    if w<h: cam.sensor_fit='HORIZONTAL'
    s.render.filepath=OUT+name+'.png';bpy.ops.render.render(write_still=True)
