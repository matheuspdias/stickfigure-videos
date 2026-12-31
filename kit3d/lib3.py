import bpy,math,random,sys,os,numpy as np
from mathutils import Vector,noise,Matrix
import warnings;warnings.filterwarnings('ignore')
src=open('/home/claude/capas3d/metro.py').read()
A=sys.argv[1:];W=int(A[0]);SPP=int(A[1]);OUT=A[2]
# reaproveita cabeçalho e ajudantes
exec(src[src.index("bpy.ops.wm.read"):src.index("# ---- rocha em corte")])
def pos(m,n,sc=None):
    g=N(m,'ShaderNodeNewGeometry')
    if sc: q=N(m,'ShaderNodeMapping');q.inputs['Scale'].default_value=sc;L(m,g.outputs['Position'],q.inputs[0]);L(m,q.outputs[0],n.inputs['Vector'])
    else: L(m,g.outputs['Position'],n.inputs['Vector'])
def proc(nm,st,scale=1.,rough=.85,bump=.5,dist=.1,det=12.,sc=None,rug=.62):
    m=mat(nm,rough=rough);n=N(m,'ShaderNodeTexNoise',Scale=scale,Detail=det,Roughness=rug);pos(m,n,sc);r=ramp(m,st);L(m,n.outputs[0],r.inputs[0]);L(m,r.outputs[0],bs(m).inputs['Base Color']);f=N(m,'ShaderNodeTexNoise',Scale=scale*7,Detail=6.);pos(m,f);b=N(m,'ShaderNodeBump',Strength=bump,Distance=dist);L(m,f.outputs[0],b.inputs['Height']);L(m,b.outputs[0],bs(m).inputs['Normal']);return m
def poli(pts,y0,y1,m,div=0,amp=0,front=None):
    """extrusão de um perfil (x,z) entre y0 e y1"""
    n=len(pts);v=[(a,y0,b) for a,b in pts]+[(a,y1,b) for a,b in pts];f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)];o=mesh('pl',v,f,m);
    import bmesh;q=bmesh.new();q.from_mesh(o.data);bmesh.ops.recalc_face_normals(q,faces=q.faces);q.to_mesh(o.data);q.free();return o
def linha(P,r,m):
    c=bpy.data.curves.new('l','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=4;s=c.splines.new('POLY');s.points.add(len(P)-1)
    for p,q in zip(s.points,P): p.co=(*q,1)
    o=bpy.data.objects.new('l',c);S.collection.objects.link(o);c.materials.append(m);return o
def area(x,y,z,tx,ty,tz,s,e,c=(1,1,1)):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=s;l.color=c;o=bpy.data.objects.new('a',l);S.collection.objects.link(o);o.visible_glossy=False;o.location=(x,y,z);o.rotation_euler=(Vector((tx,ty,tz))-Vector((x,y,z))).to_track_quat('-Z','Y').to_euler()
def solcam(cp,ct,lens,rx=48,rz=-38,e=4.6,sh=0):
    exec(src[src.index("w=bpy.data.worlds.new('w')"):src.index("sun=bpy.data")],globals())
    sun=bpy.data.lights.new('s','SUN');sun.energy=e;sun.angle=.02;sun.color=(1,.92,.78);so=bpy.data.objects.new('s',sun);S.collection.objects.link(so);so.rotation_euler=(math.radians(rx),0,math.radians(rz))
    cam=bpy.data.cameras.new('c');cam.lens=lens;cam.shift_y=sh;co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co;co.location=cp;co.rotation_euler=(Vector(ct)-co.location).to_track_quat('-Z','Y').to_euler()
MOD={}
def glb(nm):
    a=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath='/home/claude/capas3d/%s.glb'%nm);n=[o for o in bpy.data.objects if o not in a];bpy.context.view_layer.update()
    ms=[(o.data,o.matrix_world.copy()) for o in n if o.type=='MESH']
    for o in n: bpy.data.objects.remove(o)
    MOD[nm]=ms
def veic(nm,x,y,z,rz,s=1):
    if nm not in MOD: glb(nm)
    T=Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')@Matrix.Scale(s,4)
    for d,mw in MOD[nm]: o=bpy.data.objects.new('v',d);S.collection.objects.link(o);o.matrix_world=T@mw
_p={}
def pm(n,*a,**k):
    if n not in _p:_p[n]=mat(n,*a,**k)
    return _p[n]
def pessoa(x,y,z,s=1,rz=0,col=(1,.28,.02),br=0):
    sk=pm('pele',(.35,.17,.09),.6);cl=pm('col%s'%(col,),col,.7);ca=pm('calca',(.03,.05,.14),.8);ho=pm('capa',(1,.72,.02),.25);bo=pm('bota',(.03,.02,.02),.6);rf=pm('refl',(.8,.85,.3),.3,em=(.8,.9,.2),es=.3)
    T=lambda a,b,c:(x+s*(a*math.cos(rz)-b*math.sin(rz)),y+s*(a*math.sin(rz)+b*math.cos(rz)),z+s*c)
    for q in(-1,1):
        cyl(T(q*.12,0,.08),T(q*.11,0,.88),.095*s,ca,12);b=box(*T(q*.12,-.05,.06),.14*s,.3*s,.13*s,bo,.04*s,rz);cyl(T(q*.27,0,1.42),T(q*(.36+.12*br),-.05-.1*br,1.0+.75*br),.06*s,cl,10);
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.065*s,location=T(q*(.36+.12*br),-.05-.1*br,.97+.8*br));bpy.context.object.data.materials.append(sk)
    box(*T(0,0,1.18),.46*s,.26*s,.64*s,cl,.1*s,rz);box(*T(0,0,1.12),.47*s,.27*s,.06*s,rf,.01*s,rz)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.135*s,location=T(0,0,1.66),segments=24);bpy.context.object.data.materials.append(sk);bpy.context.object.data.polygons.foreach_set('use_smooth',[True]*len(bpy.context.object.data.polygons))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.165*s,location=T(0,0,1.71),segments=24);o=bpy.context.object;o.scale=(1,1.1,.85);o.data.materials.append(ho);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));cyl(T(0,-.03,1.70),T(0,-.03,1.72),.2*s,ho,24)
def bolhas(cols,qtd=5):
    r=[]
    for q in range(qtd):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1);o=bpy.context.object
        for vv in o.data.vertices: vv.co*=1+.45*noise.fractal(vv.co*2.4+Vector((q*9,0,0)),1,2,4)
        o.data.materials.append(cols[q%len(cols)]);r.append(o.data);bpy.data.objects.remove(o)
    return r
def inst(d,x,y,z,s,sz=None): o=bpy.data.objects.new('i',d);S.collection.objects.link(o);o.location=(x,y,z);o.scale=(s,s,sz or s);o.rotation_euler=(0,0,random.random()*6);return o
def pedras(m,q=5):
    r=[]
    for k in range(q):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1);o=bpy.context.object
        for vv in o.data.vertices: vv.co*=.8+.5*noise.cell(vv.co*1.7+Vector((k*5,0,0)))+.25*noise.noise(vv.co*3)
        o.data.materials.append(m);r.append(o.data);bpy.data.objects.remove(o)
    return r
def aguaf(nm,z0,z1,top=(.55,.95,.98)):
    m=mat(nm,(.01,.22,.36),.6);g=N(m,'ShaderNodeNewGeometry');sx=N(m,'ShaderNodeSeparateXYZ');mr=N(m,'ShaderNodeMapRange');mr.inputs[1].default_value=z0;mr.inputs[2].default_value=z1;L(m,g.outputs['Position'],sx.inputs[0]);L(m,sx.outputs[2],mr.inputs[0]);r=ramp(m,[(0,(.0,.035,.12)),(.6,(.0,.17,.36)),(.95,(.04,.48,.62)),(1,top)]);L(m,mr.outputs[0],r.inputs[0]);B=bs(m);L(m,r.outputs[0],B.inputs['Base Color']);L(m,r.outputs[0],B.inputs['Emission Color']);B.inputs['Specular IOR Level'].default_value=0;B.inputs['Emission Strength'].default_value=.6;return m
def rio(nm,c=(.015,.16,.20)):
    m=mat(nm,c,.06);n=N(m,'ShaderNodeTexNoise',Scale=1.1,Detail=5.);pos(m,n,(.55,1.6,1));b=N(m,'ShaderNodeBump',Strength=.55,Distance=.35);L(m,n.outputs[0],b.inputs['Height']);L(m,b.outputs[0],bs(m).inputs['Normal']);bs(m).inputs['Emission Color'].default_value=(.0,.30,.36,1);bs(m).inputs['Emission Strength'].default_value=.15;return m
def final(): S.render.filepath=OUT;bpy.ops.render.render(write_still=True)
