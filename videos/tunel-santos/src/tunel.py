exec(open('/home/claude/capas3d/lib3.py').read());random.seed(7)
conc=proc('conc',[(.3,(.34,.33,.30)),(.7,(.60,.58,.53))],.9,.8,.3,.05);areia=proc('areia',[(.3,(.62,.40,.15)),(.7,(.95,.72,.36))],.5,.95,.6,.14);argila=proc('argila',[(.3,(.06,.075,.09)),(.6,(.16,.19,.215)),(.8,(.25,.27,.28))],.35,.95,.7,.25,sc=(1,1,2.2))
verm=mat('vm',(.80,.04,.02),.3);bs(verm).inputs['Coat Weight'].default_value=.7;am=mat('am',(1,.55,.01),.32);pr=mat('pr',(.02,.02,.025),.45);br=mat('br',(.9,.92,.94),.4);azul=mat('azl',(.01,.06,.24),.35);bs(azul).inputs['Coat Weight'].default_value=.5;asf=mat('asf',(.05,.055,.065),.5);luz=mat('luz',(1,.9,.7),.5,em=(1,.86,.58),es=9);par=mat('par',(.85,.84,.80),.5,em=(1,.85,.6),es=.10);fx=mat('fx',(1,1,1),.5,em=(1,1,1),es=.7);verde=mat('vd',(.05,.4,.14),.7)
mar=mat('mar',(.004,.11,.19),.07);n=N(mar,'ShaderNodeTexNoise',Scale=.5,Detail=8.);pos(mar,n,(.8,1.5,1));b=N(mar,'ShaderNodeBump',Strength=.7,Distance=.6);L(mar,n.outputs[0],b.inputs['Height']);L(mar,b.outputs[0],bs(mar).inputs['Normal']);bs(mar).inputs['Emission Color'].default_value=(0,.25,.38,1);bs(mar).inputs['Emission Strength'].default_value=.25
mesh('mar',[(-600,0,0),(600,0,0),(600,900,0),(-600,900,0)],[(0,1,2,3)],mar)
fu=aguaf('fu',-15,0);bs(fu).inputs['Emission Strength'].default_value=1.15;mesh('f',[(-90,44,-30),(90,44,-30),(90,44,-.02),(-90,44,-.02)],[(0,1,2,3)],fu)
esp=mat('esp',(.95,1,1),.5,em=(.85,.98,1),es=.5);box(0,-.05,0,180,.16,.12,esp)
# chão em corte com a vala
FZ=-9.2;VB=-15.6
for s in(-1,1):
    poli([(s*18,FZ),(s*80,FZ),(s*80,FZ-2.2),(s*15.6,FZ-2.2)],0,46,areia)
poli([(-80,FZ-2.2),(-15.6,FZ-2.2),(-12.4,VB),(12.4,VB),(15.6,FZ-2.2),(80,FZ-2.2),(80,-40),(-80,-40)],0,46,argila);box(0,23,VB+.12,24,46,.3,areia)
# peça do túnel
W=10.2;H=5.4;e=bpy.data.objects.new('e',None);S.collection.objects.link(e);q=[];a0=set(bpy.data.objects)
def quadro(x0,x1,z0,z1,y0,y1,m): return box((x0+x1)/2,(y0+y1)/2,(z0+z1)/2,x1-x0,y1-y0,z1-z0,m,.06)
D=30
quadro(-W,W,H/2-.75,H/2,0,D,conc);quadro(-W,W,-H/2,-H/2+.8,0,D,conc)
for a,c in((-W,-W+.8),(W-.8,W),(-1.75,-1.15),(1.15,1.75)): quadro(a,c,-H/2+.5,H/2-.5,0,D,conc)
for s in(-1,1):
    cx=s*5.55;quadro(cx-3.8,cx+3.8,-H/2+.78,-H/2+.84,.1,D-.1,asf);box(cx,D-.2,0,7.6,.2,4,par)
    box(cx-3.78,D/2,.1,.05,D-.3,3.4,par);box(cx+3.78,D/2,.1,.05,D-.3,3.4,par)
    for k in range(8):
        for o in(-1.9,1.9): box(cx+o,1.6+k*3.7,H/2-.82,.34,2.2,.1,luz)
        for o in(-1.27,1.27): box(cx+o,1.3+k*3.7,-H/2+.86,.1,1.7,.02,fx)
quadro(-1.15,1.15,-H/2+.78,-H/2+.84,.1,D-.1,verde);box(0,D-.2,0,2.3,.2,4,par)
for k in range(8): box(0,1.6+k*3.7,H/2-.82,.4,2,.1,luz)
for y in(2,7,12): 
    pass
gk=mat('gk',(.012,.012,.014),.4)
for z in(H/2+.02,-H/2-.02): box(0,.35,z,2*W+.3,.45,.3,gk,.1)
for x in(-W,W): box(x,.35,0,.3,.45,H+.2,gk,.1)
for s in(-1,1): box(s*6.3,3,H/2+.25,1.3,1.3,.6,am,.08)
for i,(x,y) in enumerate(((-6.9,3.2),(-4.2,8.5),(-7.0,14),(4.2,2.4),(6.9,7),(5.5,13))): veic('carro',x,y,-H/2+.85,-math.pi/2 if x<0 else math.pi/2,.86)
pessoa(-.35,2.6,-H/2+.84,.85,0,(1,.28,.02));pessoa(.4,4.6,-H/2+.84,.85,0,(.02,.12,.5))
new=[o for o in bpy.data.objects if o not in a0]
ZM=-5.1;TL=math.radians(-5)
bpy.context.view_layer.update();T=Matrix.Translation((0,1.2,ZM))@Matrix.Rotation(-TL,4,'Y')
for o in new:
    if o.parent is None: o.matrix_world=T@o.matrix_world
# pontões e cabos
for s in(-1,1):
    box(s*14.4,5,.9,5.4,9,2.6,am,.18);box(s*14.4,5,2.3,5.6,9.2,.3,pr,.05);box(s*14.4,7,3.5,2.6,3,2.2,br,.12);box(s*14.4,5.48,3.8,2.2,.06,.8,pr)
    for y in(2.4,):
        box(s*13,y,4.3,.9,.9,4.2,am,.06)
    p=T@Vector((s*6.3,1.8,H/2+.4));cyl((s*6.3,2.4,6.2),p,.17,pr,14);cyl((s*7.6,2.4,7.3),(s*5,2.4,7.3),.75,verm,26)
    pessoa(s*13.3,1.6,2.45,1.15,0,(1,.28,.02) if s>0 else (.02,.12,.5),1)
box(0,2.4,6.3,28,1.1,1.1,am,.08)
for k in range(13): box(-12+k*2,1.82,6.3,.12,.08,1.0,pr,0,0,.7 if k%2 else -.7)
# navio de contêineres atrás
def navio(x0,y,L_,B,Hh,s=1):
    v=[];f=[];n=20;rows=[(-2.4,.80),(0,.96),(Hh,1.0)]
    for zz,w in rows:
        for i in range(n+1):
            u=i/n;hw=B/2*w*min(1,((1-u)**.55)*1.8)*(1 if u>.04 else .9);xx=x0-L_/2+u*(L_*(1+.05*(zz+2.4)/Hh));up=(max(0,u-.72)/.28)**2*1.6 if zz==Hh else 0
            v+=[(xx,y-hw,zz+up),(xx,y+hw,zz+up)]
    m=(n+1)*2;mi=[]
    for r in range(2):
        for i in range(n):
            a=r*m+i*2;f+=[(a,a+2,a+m+2,a+m),(a+1,a+m+1,a+m+3,a+3)];mi+=[r,r]
        f.append((r*m,r*m+m,r*m+m+1,r*m+1));mi.append(r)
    for i in range(n): a=2*m+i*2;f.append((a,a+2,a+3,a+1));mi.append(1)
    o=mesh('nv',v,f,[verm,azul],False)
    for p,k in zip(o.data.polygons,mi): p.material_index=k
    cs=[mat('k%d'%i,c,.45) for i,c in enumerate(((.78,.05,.03),(.02,.16,.6),(1,.5,.01),(.04,.36,.12),(.85,.85,.82),(.95,.2,.02)))]
    for i in range(9):
        for j in range(4):
            for k in range(4):
                if k==3 and (i*7+j*3)%4==0: continue
                box(x0-L_*.27+i*L_*.083,y-B*.34+j*B*.225,Hh+.95+k*1.55,L_*.079,B*.21,1.48,cs[(i*5+j*3+k*7+i*k)%6],.04)
    bx=x0-L_*.40;box(bx,y,Hh+4.4,L_*.10,B*.9,8.8,br,.1);box(bx+.3,y,Hh+9.4,L_*.09,B*1.06,1.5,br,.1);box(bx+.1,y-B*.535,Hh+9.5,L_*.08,.05,.7,pr);box(bx+L_*.046+.3,y,Hh+9.5,.05,B,.7,pr);[box(bx,y-B*.455,Hh+2+k*1.7,L_*.08,.05,.6,pr) for k in range(4)];cyl((bx-1.5,y,Hh+9),(bx-1.5,y,Hh+12.4),1.1,verm)
navio(21,30,58,10,5.2)
mata=proc('mata',[(.3,(.012,.055,.012)),(.6,(.04,.13,.025)),(.8,(.11,.19,.06))],.12,.95,.6,1.2)
def morro(cx,cy,w,h,m,na=72,nr=40):
    v=[];f=[]
    for i in range(nr+1):
        r=i/nr;z=h*(1-r**1.5)**(1/1.1) if r<1 else -1
        for j in range(na): a=j*2*math.pi/na;k=1+.16*noise.noise(Vector((math.cos(a)*1.6+cx,math.sin(a)*1.6,r*2)));v.append((cx+w*r*k*math.cos(a),cy+w*r*k*math.sin(a),z+(h*.09*noise.fractal(Vector((cx+r*3*math.cos(a),r*3*math.sin(a),0)),1,2,5) if r<1 else 0)))
    for i in range(nr):
        for j in range(na): f.append((i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j))
    mesh('mo',v,f,m,True)
for x,h,w in((-190,34,90),(-110,40,80),(-40,26,70),(40,40,80),(130,52,90)): morro(x,320,w,h,mata)
cz=mat('pc',(.6,.62,.66),.6)
for i in range(130): x=-160+random.random()*320;box(x,222+random.random()*10,2,2.5+random.random()*3,3,5+random.random()*13,random.choice([br,conc,cz]))
# bolhas
bo=mat('bo',(.8,.96,1),.1,em=(.7,.95,1),es=.5)
for i in range(420):
    s=random.choice([-1,1]);x=s*(10.6+random.random()**2*2.0);z=-7+random.random()*6.8;bpy.ops.mesh.primitive_uv_sphere_add(radius=.04+random.random()**2*.17,location=(x,.5+random.random()*5,z),segments=12,ring_count=8);bpy.context.object.data.materials.append(bo)
area(-14,-26,6,0,2,-6,14,3600,(.85,.96,1));area(12,-22,-2,2,2,-8,9,1300,(.5,.85,1));area(0,-6,-14,0,3,-9,8,260,(.4,.8,1))
solcam((-7.0,-40,1.8),(.6,2,-3.6),31,48,-30,4.8)
final()
