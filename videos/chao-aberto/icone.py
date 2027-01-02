exec(open('/home/claude/capas3d/lib3.py').read());random.seed(2);OP=A[3]
def cam(ct,d,esc,el=30,az=-45):
    solcam((0,0,1),(0,1,0),50,42,-8 if OP!='B' else -12,4.2)
    c=S.camera;c.data.type='ORTHO';c.data.ortho_scale=esc;a,e=math.radians(az),math.radians(el);p=Vector((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)))*d+Vector(ct);c.location=p;c.rotation_euler=(Vector(ct)-p).to_track_quat('-Z','Y').to_euler()
    area(-9,-9,5,0,0,0,7,500,(1,.93,.85))
gr=proc('gr',[(.3,(.10,.42,.03)),(.7,(.24,.66,.07))],1.6,.8,.5,.06)
c1=proc('c1',[(.3,(.86,.50,.13)),(.7,(1,.68,.24))],1.2,.85,.5,.05);c2=proc('c2',[(.3,(.62,.17,.035)),(.7,(.82,.28,.06))],1.2,.85,.6,.06);c3=proc('c3',[(.3,(.035,.07,.13)),(.7,(.09,.16,.26))],1.4,.7,.7,.08)
am=mat('am',(1,.50,.005),.3);bs(am).inputs['Coat Weight'].default_value=.7;br=mat('br',(.94,.94,.93),.5);vid=mat('vid',(.02,.10,.18),.06);pr=mat('pr',(.02,.022,.03),.45);ino=mat('ino',(.85,.88,.9),.15,1);lar=mat('lar',(.95,.22,.02),.4);luz=mat('luz',(1,.62,.08),.5,em=(1,.55,.05),es=2.2)
H=2.1
def onda(z,k): return lambda q:z+.13*math.sin(q*1.9+k)+.06*math.sin(q*4.1+k)
def bloco(z0,z1,m,f0=None,f1=None,furo=None):
    """camada com bordas onduladas; furo=(x0,x1,y0,y1) recorta o canto da frente"""
    n=48;v=[];f=[]
    per=[(-H+2*H*i/n,-H) for i in range(n)]+[(H,-H+2*H*i/n) for i in range(n)]+[(H-2*H*i/n,H) for i in range(n)]+[(-H,H-2*H*i/n) for i in range(n)]
    for x,y in per: v.append((x,y,f0(x+y) if f0 else z0))
    for x,y in per: v.append((x,y,f1(x+y) if f1 else z1))
    N_=len(per);f=[(i,(i+1)%N_,N_+(i+1)%N_,N_+i) for i in range(N_)]
    return mesh('b',v,f,m)
def terra(topo=True,z=0):
    a,b=onda(-1.05,0),onda(-1.95,2)
    if topo: bloco(0,0,c1,a,lambda q:-.3)
    bloco(0,0,c2,b,a);bloco(-3.0,0,c3,None,b)
    if topo: o=box(0,0,-.12,2*H+.16,2*H+.16,.42,gr,.12)
if OP=='A':
    terra();x0,y0=.35,-.35
    for s in(0,1):
        pass
    # prédio
    B=1.25;box(x0,y0,.25,2*B+.5,2*B+.5,.3,br,.05)
    for k in range(3):
        z=.4+k*.95;box(x0,y0,z+.5,2*B,2*B,.95,am,.03);box(x0,y0,z+.05,2*B+.18,2*B+.18,.13,br,.03)
        for j in(-1,1): box(x0+j*.58,y0-B,z+.55,.78,.1,.52,vid,.02);box(x0+B,y0+j*.58,z+.55,.1,.78,.52,vid,.02)
    box(x0,y0,3.35,2*B+.2,2*B+.2,.18,br,.04)
    for q in(-1.35,-.1,1.15): cyl((q,-H,-.3),(q,-H,-2.6),.3,br,32);cyl((H,-q,-.3),(H,-q,-2.6),.3,br,32)
    cam((0,0,.35),40,8.6)
if OP=='B':
    terra(False)
    # caixa aberta: paredes de areia e luz dentro
    w=.42;a=onda(-1.05,0);bloco(0,0,c1,a,lambda q:-.06)
    for x,y,sx,sy in((0,-H+w/2,2*H-.01,w-.01),(0,H-w/2,2*H-.01,w-.01),(-H+w/2,0,w-.01,2*H-2*w),(H-w/2,0,w-.01,2*H-2*w)): box(x,y,-.55,sx,sy,1.0,c1,0)
    box(0,0,-.98,2*H-.5,2*H-.5,.1,luz)
    l=bpy.data.lights.new('p','POINT');l.energy=300;l.color=(1,.6,.15);l.shadow_soft_size=.6;o=bpy.data.objects.new('p',l);S.collection.objects.link(o);o.location=(0,0,.2)
    # tampa de grama girada na aresta de trás
    e=bpy.data.objects.new('t',None);S.collection.objects.link(e);ant=set(bpy.data.objects)
    box(0,-H,.2,2*H+.16,2*H+.16,.34,gr,.1);box(0,-H,-.12,2*H,2*H,.34,c1,.03)
    # casinha e árvore sobre a tampa
    for q in set(bpy.data.objects)-ant: q.parent=e
    e.location=(0,H,.05);e.rotation_euler=(math.radians(-52),0,0)
    # macaco/engrenagem dentro
    def eng(cx,cy,z,r,n,m):
        cyl((cx,cy,z),(cx,cy,z+.42),r,m,64);cyl((cx,cy,z+.40),(cx,cy,z+.47),r*.42,luz,40)
        for i in range(n): a_=i*2*math.pi/n;box(cx+math.cos(a_)*r*1.1,cy+math.sin(a_)*r*1.1,z+.21,r*.5,r*.42,.42,m,.04,a_)
    eng(-.05,-.15,-.6,1.12,9,mat('az',(.012,.03,.075),.35))
    cam((0,.5,.0),40,8.3)
if OP=='C':
    terra()
    # escavadeira grande
    def esc(x,y,z,s):
        e=bpy.data.objects.new('e',None);S.collection.objects.link(e);ant=set(bpy.data.objects)
        for q in(-1,1):
            box(0,q*.82,.42,3.1,.62,.78,pr,.3)
            for k in range(5): cyl((-1.1+k*.55,q*1.12,.42),(-1.1+k*.55,q*1.18,.42),.2,ino,24)
        box(0,0,.75,1.6,1.3,.35,pr,.08);box(-.35,0,1.45,2.5,1.9,1.05,am,.16);box(-1.35,0,1.5,.7,1.94,1.1,pr,.14)
        box(.45,.5,2.1,1.15,.92,1.45,am,.1);box(.62,.5,2.25,.95,.98,.95,vid,.06)
        def viga(a,b,w,h,m=am):
            a,b=Vector(a),Vector(b);d=b-a;o=box(0,0,0,d.length+h*.6,w,h,m,.08);o.location=(a+b)/2;o.rotation_euler=(0,-math.atan2(d.z,d.x),0);return o
        viga((.7,-.35,1.6),(2.0,-.35,3.55),.42,.55);viga((2.0,-.35,3.55),(3.15,-.35,3.15),.42,.5);viga((3.15,-.35,3.3),(3.45,-.35,1.35),.34,.42)
        cyl((1.25,-.35,1.55),(2.35,-.35,3.0),.1,ino,20);cyl((2.2,-.35,3.95),(3.1,-.35,3.55),.1,ino,20)
        o=poli([(3.05,1.45),(3.75,1.35),(3.95,.75),(3.55,.15),(2.75,.1),(3.1,.55)],-.95,.25,pr)
        for k in range(4): box(2.72,-.82+k*.31,.12,.3,.12,.1,ino,.02)
        for q in set(bpy.data.objects)-ant: q.parent=e
        e.location=(x,y,z);e.scale=(s,s,s);return e
    e=esc(-.95,.5,.1,.98);e.rotation_euler=(0,0,math.radians(-12))
    cam((.0,0,.2),40,7.9)
S.render.resolution_x=S.render.resolution_y=W;S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA'
final()
