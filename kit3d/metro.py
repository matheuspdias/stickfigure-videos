import bpy,math,random,sys,numpy as np
from mathutils import Vector,noise
random.seed(3)
A=sys.argv[1:];W=int(A[0]);SPP=int(A[1]);OUT=A[2]
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;S.render.engine='CYCLES'
C=S.cycles;C.device='CPU';C.samples=SPP;C.use_adaptive_sampling=True;C.adaptive_threshold=.03;C.use_denoising=True;C.max_bounces=6;C.sample_clamp_indirect=6;C.caustics_reflective=C.caustics_refractive=False
S.render.resolution_x=W;S.render.resolution_y=W*9//16;S.render.filepath=OUT;S.render.image_settings.file_format='PNG'
S.view_settings.view_transform='Standard';S.view_settings.look='Medium High Contrast' if 0 else 'None';S.view_settings.exposure=-.35
def mat(n,c=(.8,.8,.8),rough=.5,metal=0,em=None,es=0,alpha=1,trans=0,ior=1.45):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Alpha'].default_value=alpha;b.inputs['Transmission Weight'].default_value=trans;b.inputs['IOR'].default_value=ior
    if em: b.inputs['Emission Color'].default_value=(*em,1);b.inputs['Emission Strength'].default_value=es
    return m
def N(m,t,**k):
    n=m.node_tree.nodes.new(t)
    for a,v in k.items():
        if a in n.inputs: n.inputs[a].default_value=v
        else: setattr(n,a,v)
    return n
def L(m,a,b): m.node_tree.links.new(a,b)
def bs(m): return m.node_tree.nodes['Principled BSDF']
def ramp(m,st):
    n=m.node_tree.nodes.new('ShaderNodeValToRGB');r=n.color_ramp
    while len(r.elements)<len(st): r.elements.new(.5)
    for e,(p,c) in zip(r.elements,st): e.position=p;e.color=(*c,1)
    return n
def mesh(n,v,f,m,smooth=False):
    me=bpy.data.meshes.new(n);me.from_pydata(v,[],f);me.update();o=bpy.data.objects.new(n,me);S.collection.objects.link(o)
    for x in (m if isinstance(m,list) else [m]): me.materials.append(x)
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
def box(x,y,z,sx,sy,sz,m,bev=0,rz=0,ry=0):
    v=[(a*sx/2,b*sy/2,c*sz/2) for a in(-1,1) for b in(-1,1) for c in(-1,1)];o=mesh('b',v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m);o.location=(x,y,z);o.rotation_euler=(0,ry,rz)
    if bev: q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=3
    return o
def cyl(p,q,r,m,n=24):
    p=Vector(p);q=Vector(q);d=q-p;u=d.orthogonal().normalized();w=d.cross(u).normalized();v=[];
    for e in(p,q): v+=[tuple(e+(u*math.cos(i*2*math.pi/n)+w*math.sin(i*2*math.pi/n))*r) for i in range(n)]
    return mesh('c',v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))],m,True)
# ---- rocha em corte
CX,CZ,RT=9.3,-12.6,7.5
def tun(x,z,r):   # ferradura
    dx=x-CX;dz=z-CZ
    return (dx*dx+dz*dz<r*r) if dz>0 else (abs(dx)<r-.0*dz and dz>-r*.92)
rock=mat('rock',rough=.78);g=N(rock,'ShaderNodeNewGeometry');n1=N(rock,'ShaderNodeTexNoise',Scale=.35,Detail=12.,Roughness=.68);v1=N(rock,'ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE',Scale=.33);n3=N(rock,'ShaderNodeTexNoise',Scale=9.,Detail=6.)
r1=ramp(rock,[(.3,(.030,.028,.034)),(.5,(.095,.088,.095)),(.62,(.19,.165,.15)),(.75,(.33,.27,.22))]);r2=ramp(rock,[(0,(.25,.25,.25)),(.025,(1,1,1))]);mx=N(rock,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY');mx.inputs[0].default_value=.75
for n in(n1,n3): L(rock,g.outputs['Position'],n.inputs['Vector'])
ad=N(rock,'ShaderNodeVectorMath',operation='MULTIPLY_ADD');L(rock,n1.outputs['Color'],ad.inputs[0]);ad.inputs[1].default_value=(3,3,3);L(rock,g.outputs['Position'],ad.inputs[2]);L(rock,ad.outputs[0],v1.inputs['Vector'])
L(rock,n1.outputs[0],r1.inputs[0]);L(rock,v1.outputs[0],r2.inputs[0]);L(rock,r1.outputs[0],mx.inputs[6]);L(rock,r2.outputs[0],mx.inputs[7]);L(rock,mx.outputs[2],bs(rock).inputs['Base Color'])
bp=N(rock,'ShaderNodeBump',Strength=.7,Distance=.12);L(rock,n3.outputs[0],bp.inputs['Height']);L(rock,bp.outputs[0],bs(rock).inputs['Normal'])
def bed(x): return -4.0+.35*math.sin(x*.21+1)+.3*math.sin(x*.63)
def soil(x): return bed(x)+1.0+.25*math.sin(x*.4+2)
def grid(x0,x1,nx,nz,zt,zb,y,m,amp,name,hole=False):
    v=[];f=[];
    for i in range(nx+1):
        x=x0+(x1-x0)*i/nx
        for j in range(nz+1):
            z=zb(x)+(zt(x)-zb(x))*j/nz;p=Vector((x,z,0));a=amp*(noise.fractal(p*.45,1,2.1,6)*.9+.55*abs(noise.noise(p*.9)))
            v.append((x,y-a,z))
    for i in range(nx):
        for j in range(nz):
            a=i*(nz+1)+j;q=[a,a+nz+1,a+nz+2,a+1]
            if hole:
                c=[sum(v[k][t] for k in q)/4 for t in(0,2)]
                if tun(c[0],c[1],RT+.25): continue
            f.append(q)
    return mesh(name,v,f,m,False)
grid(-34,42,850,300,bed,lambda x:-34,0,rock,.95,'rock',True)
sand=mat('sand',(.62,.36,.13),.9);n=N(sand,'ShaderNodeTexNoise',Scale=3.,Detail=10.);r=ramp(sand,[(.3,(.36,.17,.05)),(.7,(.78,.50,.22))]);g=N(sand,'ShaderNodeNewGeometry');L(sand,g.outputs['Position'],n.inputs['Vector']);L(sand,n.outputs[0],r.inputs[0]);L(sand,r.outputs[0],bs(sand).inputs['Base Color'])
grid(-34,42,440,14,soil,bed,-.1,sand,.4,'sand');grid(-34,34,120,60,lambda x:soil(x),lambda x:soil(x)-.01,0,sand,0,'x')
v=[];f=[]
for i in range(121):
    x=-60+i;v+=[(x,-.3,soil(x)),(x,60,soil(x)+.5)]
f=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(120)];mesh('leito',v,f,sand)
org=mat('org',(1,.25,.02),em=(1,.20,.01),es=1.3)
def linha(P,r):
    c=bpy.data.curves.new('l','CURVE');c.dimensions='3D';c.bevel_depth=r;s=c.splines.new('POLY');s.points.add(len(P)-1)
    for p,q in zip(s.points,P): p.co=(*q,1)
    o=bpy.data.objects.new('l',c);S.collection.objects.link(o);c.materials.append(org)
# ---- tunel
con=mat('con',(.42,.40,.37),.75);n=N(con,'ShaderNodeTexNoise',Scale=2.2,Detail=10.);r=ramp(con,[(.3,(.26,.25,.24)),(.7,(.58,.56,.52))]);g=N(con,'ShaderNodeNewGeometry');L(con,g.outputs['Position'],n.inputs['Vector']);L(con,n.outputs[0],r.inputs[0]);L(con,r.outputs[0],bs(con).inputs['Base Color']);b=N(con,'ShaderNodeBump',Strength=.25);L(con,n.outputs[0],b.inputs['Height']);L(con,b.outputs[0],bs(con).inputs['Normal'])
def perf(r):
    p=[(CX+r*math.cos(a),CZ+r*math.sin(a)) for a in np.linspace(0,math.pi,49)];h=r*.92
    return [(CX+r,CZ-h)]+p+[(CX-r,CZ-h)]
Pi,Po=perf(7),perf(8.0);n=len(Pi);v=[];Yf=-1.35
for y in(Yf,60):
    v+=[(a,y,b) for a,b in Pi]+[(a,y,b) for a,b in Po]
f=[]
for i in range(n-1): f+=[(i,i+1,n+i+1,n+i),(i,2*n+i,2*n+i+1,i+1),(n+i,n+i+1,3*n+i+1,3*n+i)]
mesh('tun',v,f,con,False);linha([(a,Yf-.02,b) for a,b in Pi],.09);linha([(a,Yf-.02,b) for a,b in Po],.06)
fz=CZ-7*.92;box(CX,28.5,fz-.6,16,61,1.2,con);box(CX,-7.5,fz-.9,16,13,1.0,con,.1)
for k in range(1,14): # aneis e luz
    y=k*2.6;P=perf(7)
    for i in range(n-1): pass
    lm=mat('lum%d'%k,em=(1,.93,.8),es=9);box(CX-4.9,y,CZ+4.5,.25,1.5,.14,lm,ry=-.75);box(CX+4.9,y,CZ+4.5,.25,1.5,.14,lm,ry=.75)
steel=mat('steel',(.75,.76,.78),.22,1);dark=mat('dark',(.03,.03,.035),.6)
for s in(-1,1): box(CX+s*1.8,24,fz+.36,.16,70,.26,steel,.03)
for i in range(64): box(CX,-12+i*.72,fz+.12,5.6,.3,.24,con,.04)
for i in range(4): cyl((CX-6.7+i*.02,Yf+.3,CZ-1.6+i*.5),(CX-6.8,50,CZ-1.6+i*.5),.13,mat('cb%d'%i,[(.02,.02,.02),(.6,.05,.02),(.02,.02,.02),(.02,.12,.5)][i],.4),12)
# ---- trem
def tex(m,f,cs='sRGB'):
    t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load('/home/claude/capas3d/'+f);t.image.colorspace_settings.name=cs;t.interpolation='Cubic';return t
def pele(n,q,es):
    m=mat(n,rough=.3);a=tex(m,q+'.png');e=tex(m,q+'_e.png');r=tex(m,q+'_r.png','Non-Color');B=bs(m);L(m,a.outputs[0],B.inputs['Base Color']);L(m,e.outputs[0],B.inputs['Emission Color']);B.inputs['Emission Strength'].default_value=es;L(m,r.outputs[0],B.inputs['Roughness']);B.inputs['Coat Weight'].default_value=.6;B.inputs['Coat Roughness'].default_value=.05;return m
mf=pele('front','front',2.2);ms=pele('side','side',2.0)
Yn=-13;Zb=fz+.6;SX=1.55
NU,NV=150,120;v=[];uvf=[];uvs_=[]
def sec(y): # largura, topo, base
    t=min(1,max(0,y/3.2));e=math.sqrt(1-(1-t)**2.2) if t<1 else 1
    return 2.35+.75*e, 4.6+1.65*e**.9, .55-.55*e
Ys=list(np.linspace(0,1,NU//2)**1.8*3.2)+list(np.linspace(3.3,42,NU//2));
for y in Ys:
    w,t,b=sec(y);h=(t-b)/2;cz=(t+b)/2
    for j in range(NV):
        a=2*math.pi*j/NV;c,s=math.cos(a),math.sin(a);p=2/5.2;x=w*math.copysign(abs(c)**p,c);z=cz+h*math.copysign(abs(s)**p,s)
        yy=y+ (max(0,z-2.2)*.30*(1-min(1,y/3.2)) )
        v.append((x,yy,z))
f=[];mi=[]
for i in range(len(Ys)-1):
    for j in range(NV): f.append((i*NV+j,i*NV+(j+1)%NV,(i+1)*NV+(j+1)%NV,(i+1)*NV+j))
f.append(tuple(range(NV))[::-1])
o=mesh('trem',v,f,[mf,ms],True);me=o.data;uv=me.uv_layers.new(name='UV')
for p in me.polygons:
    nn=p.normal;front=(p.center.y<3.3 and abs(nn.y)>.30) or len(p.vertices)>4
    p.material_index=0 if front else 1
    for li in p.loop_indices:
        q=me.vertices[me.loops[li].vertex_index].co
        uv.data[li].uv=((q.x+3.2)/6.4,q.z/6.4) if front else (((q.y)%20)/20 if q.y<19.9 else ((q.y-17.3)%17.3+2)/20,q.z/6.4)
o.location=(CX,Yn,Zb);o.scale=(SX,1.4,1.5)
for i in range(6): box(CX,Yn+3+i*6.5,fz+.55,3.3,3.2,.8,dark,.1)
cyl((CX,Yn-.55,Zb+1),(CX,Yn+.6,Zb+1),.24,steel);box(CX,Yn-.6,Zb+1,.8,.35,.6,dark,.08)
for s in(-1,1):
    for k in(-.27,.27):
        l=bpy.data.lights.new('f','SPOT');l.energy=2600;l.spot_size=1.0;l.shadow_soft_size=.15;l.color=(1,.96,.88);lo=bpy.data.objects.new('f',l);S.collection.objects.link(lo);lo.location=(CX+(s*2.05+k)*SX,Yn-.25,Zb+1.42*1.5);lo.rotation_euler=(math.radians(80),0,0)
# ---- agua
ag=mat('agua',(.01,.22,.36),.6);t=ag.node_tree;B=bs(ag);g=N(ag,'ShaderNodeNewGeometry');sx=N(ag,'ShaderNodeSeparateXYZ');mr=N(ag,'ShaderNodeMapRange');mr.inputs[1].default_value=-5.2;mr.inputs[2].default_value=0;L(ag,g.outputs['Position'],sx.inputs[0]);L(ag,sx.outputs[2],mr.inputs[0]);r=ramp(ag,[(0,(.0,.045,.14)),(.55,(.0,.19,.36)),(.93,(.05,.52,.62)),(1,(.55,.95,.98))]);L(ag,mr.outputs[0],r.inputs[0]);L(ag,r.outputs[0],B.inputs['Base Color']);L(ag,r.outputs[0],B.inputs['Emission Color']);B.inputs['Specular IOR Level'].default_value=0;B.inputs['Emission Strength'].default_value=.55;B.inputs['Alpha'].default_value=.86
v=[];f=[]
for i in range(381):
    x=-34+i*.2;z=.12*math.sin(x*1.3)+.07*math.sin(x*3.1+1);v+=[(x,-.55,soil(x)-.1),(x,-.55,z)]
f=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(380)];mesh('agf',v,f,ag);
rio=mat('rio',(.015,.16,.20),.06);n=N(rio,'ShaderNodeTexNoise',Scale=1.1,Detail=5.);m2=N(rio,'ShaderNodeMapping');m2.inputs['Scale'].default_value=(.55,1.6,1);g=N(rio,'ShaderNodeNewGeometry');L(rio,g.outputs['Position'],m2.inputs[0]);L(rio,m2.outputs[0],n.inputs['Vector']);b=N(rio,'ShaderNodeBump',Strength=.55,Distance=.35);L(rio,n.outputs[0],b.inputs['Height']);L(rio,b.outputs[0],bs(rio).inputs['Normal']);bs(rio).inputs['Emission Color'].default_value=(.0,.30,.36,1);bs(rio).inputs['Emission Strength'].default_value=.12
mesh('rio',[(-34,-.55,0),(42,-.55,0),(90,60,0),(-90,60,0)],[(0,1,2,3)],rio)
bol=mat('bol',(.9,1,1),.1,em=(.7,.95,1),es=.6)
# ---- margem, avenida, cidade
gr=mat('gr',(.07,.20,.03),.9);asf=mat('asf',(.06,.06,.065),.85);wh=mat('wh',(.85,.85,.85),.5)
box(0,64,.2,260,8,1.6,con);box(0,72,.6,260,14,1,gr);box(0,85,1.15,260,13,.1,asf)
for i in range(60): box(-118+i*4,85,1.22,1.8,.18,.02,wh)
box(0,150,.6,400,118,1,gr)
cars=[(.7,.02,.02),(.02,.12,.6),(.9,.9,.9),(.95,.55,.02),(.05,.05,.06),(.6,.62,.65)]
for i in range(26):
    x=-75+i*5.9+random.random()*2;y=82 if i%2 else 88;c=mat('car',random.choice(cars),.2);bs(c).inputs['Coat Weight'].default_value=1;box(x,y,1.95,4.3,1.8,.8,c,.25);box(x-.1,y,2.55,2.3,1.6,.7,mat('gl',(.02,.03,.04),.05),.25)
def predio(x,y,w,d,h,c,gl):
    m=mat('p',c,.35);b=N(m,'ShaderNodeTexBrick');b.offset=0;b.inputs['Scale'].default_value=1;b.inputs['Brick Width'].default_value=.8;b.inputs['Row Height'].default_value=1.0;b.inputs['Mortar Size'].default_value=.13 if gl else .28;b.inputs['Mortar Smooth'].default_value=0
    k=random.random();b.inputs['Color1'].default_value=(.03+.05*k,.13+.1*k,.24+.14*k,1);b.inputs['Color2'].default_value=(.05,.2,.34,1);b.inputs['Mortar'].default_value=(*c,1)
    g=N(m,'ShaderNodeNewGeometry');s=N(m,'ShaderNodeSeparateXYZ');co=N(m,'ShaderNodeCombineXYZ');a=N(m,'ShaderNodeMath',operation='ADD');L(m,g.outputs['Position'],s.inputs[0]);L(m,s.outputs[0],a.inputs[0]);L(m,s.outputs[1],a.inputs[1]);L(m,a.outputs[0],co.inputs[0]);L(m,s.outputs[2],co.inputs[1]);L(m,co.outputs[0],b.inputs['Vector']);L(m,b.outputs['Color'],bs(m).inputs['Base Color']);mr=N(m,'ShaderNodeMapRange');mr.inputs[3].default_value=.06;mr.inputs[4].default_value=.6;L(m,b.outputs['Fac'],mr.inputs[0]);L(m,mr.outputs[0],bs(m).inputs['Roughness'])
    box(x,y,h/2+1,w,d,h,m);box(x,y,h+1.6,w*.55,d*.55,2.6,con)
x=-118
while x<118:
    w=4+random.random()*3;h=6+random.random()*7;predio(x,112+random.random()*14,w,9,h,random.choice([(.75,.74,.7),(.55,.62,.68),(.8,.72,.6),(.62,.62,.64)]),random.random()<.6);x+=w+1.2+random.random()*3
x=-150
while x<150: 
    w=7+random.random()*6;predio(x,150+random.random()*20,w,9,10+random.random()*8,(.6,.66,.72),True);x+=w+3
lv=[mat('lv%d'%i,c,.8) for i,c in enumerate([(.04,.16,.02),(.07,.23,.03),(.10,.28,.05)])]
tm=[]
for q in range(5):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1);o=bpy.context.object
    for vv in o.data.vertices: vv.co*=1+.45*noise.fractal(vv.co*2.4+Vector((q*9,0,0)),1,2,4)
    o.data.materials.append(lv[q%3]);tm.append(o.data);S.collection.objects.unlink(o) if o.name in S.collection.objects else None
for i in range(150):
    x=-100+random.random()*200;y=random.choice([69,72,76,94,98]);h=.7+random.random()*.9
    for k in range(3):
        o=bpy.data.objects.new('a',random.choice(tm));S.collection.objects.link(o);r=.8+random.random()*.6;o.location=(x+random.random()*2-1,y,1.2+h+random.random()*1.4);o.scale=(r,r,r*.85);o.rotation_euler=(0,0,random.random()*6)
    cyl((x,y,.8),(x,y,1.2+h),.2,mat('tr',(.12,.07,.04),.9),8)
# ponte estaiada
px=-27;po=mat('po',(.85,.84,.8),.6);box(px,54,3.4,9,104,.8,po)
for s in(-1,1): cyl((px+s*6,46,-1),(px+s*1,46,20),.75,po)
cyl((px-3,46,10.5),(px+3,46,10.5),.5,po);ye=mat('ye',(1,.62,.02),.4)
for s in(-1,1):
    for k in range(1,13):
        for d in(-1,1): cyl((px+s*1.1,46,19.6-k*.7),(px+s*4,46+d*(50-k*3.5),3.9),.09,ye,6)
# ---- luz e camera
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;nt=w.node_tree;bg=nt.nodes['Background'];lp=nt.nodes.new('ShaderNodeLightPath');b2=nt.nodes.new('ShaderNodeBackground');ms_=nt.nodes.new('ShaderNodeMixShader');tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');cr=nt.nodes.new('ShaderNodeValToRGB');no=nt.nodes.new('ShaderNodeTexNoise');mp=nt.nodes.new('ShaderNodeMapping');cr2=nt.nodes.new('ShaderNodeValToRGB');mxx=nt.nodes.new('ShaderNodeMix');mxx.data_type='RGBA'
e=cr.color_ramp.elements;e[0].position=0;e[0].color=(.45,.74,.98,1);e[1].position=.45;e[1].color=(.025,.17,.62,1);mp.inputs['Scale'].default_value=(1.6,1.6,5);no.inputs['Scale'].default_value=2.4;no.inputs['Detail'].default_value=9;q=cr2.color_ramp.elements;q[0].position=.52;q[0].color=(0,0,0,1);q[1].position=.72;q[1].color=(1,1,1,1)
K=nt.links.new;K(tc.outputs['Generated'],sp.inputs[0]);K(sp.outputs[2],cr.inputs[0]);K(tc.outputs['Generated'],mp.inputs[0]);K(mp.outputs[0],no.inputs['Vector']);K(no.outputs[0],cr2.inputs[0]);K(cr2.outputs[0],mxx.inputs[0]);K(cr.outputs[0],mxx.inputs[6]);mxx.inputs[7].default_value=(1,1,1,1);K(mxx.outputs[2],bg.inputs[0]);bg.inputs[1].default_value=1.05
sun=bpy.data.lights.new('s','SUN');sun.energy=4.6;sun.angle=.02;sun.color=(1,.93,.8);so=bpy.data.objects.new('s',sun);S.collection.objects.link(so);so.rotation_euler=(math.radians(48),0,math.radians(-38))
def area(x,y,z,tx,ty,tz,s,e,c=(1,1,1)):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=s;l.color=c;o=bpy.data.objects.new('a',l);S.collection.objects.link(o);o.location=(x,y,z);o.rotation_euler=(Vector((tx,ty,tz))-Vector((x,y,z))).to_track_quat('-Z','Y').to_euler()
area(-14,-26,-4,CX,-6,-15,9,2600,(1,.95,.88));area(24,-14,-10,CX,-6,-15,6,900,(.75,.88,1));area(-24,-22,-6,-16,0,-15,10,900,(.7,.82,1))
cam=bpy.data.cameras.new('c');cam.lens=28.5;co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co;co.location=(-4.2,-41,1.9);co.rotation_euler=(Vector((.8,0,-7.9))-co.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.render.render(write_still=True)
