exec(open('/home/claude/capas3d/lib3.py').read());random.seed(11)
conc=proc('conc',[(.3,(.46,.44,.40)),(.7,(.74,.71,.65))],.7,.8,.25,.05);cinza=mat('cz',(.50,.58,.64),.38,.15);bs(cinza).inputs['Coat Weight'].default_value=.4
verm=mat('vm',(.78,.045,.02),.34);bs(verm).inputs['Coat Weight'].default_value=.7;am=mat('am',(1,.55,.01),.35);pr=mat('pr',(.03,.03,.035),.5);br=mat('br',(.9,.92,.94),.4)
mar=mat('mar',(.004,.10,.17),.07);n=N(mar,'ShaderNodeTexNoise',Scale=.55,Detail=8.);pos(mar,n,(.8,1.5,1));b=N(mar,'ShaderNodeBump',Strength=.75,Distance=.6);L(mar,n.outputs[0],b.inputs['Height']);L(mar,b.outputs[0],bs(mar).inputs['Normal']);bs(mar).inputs['Emission Color'].default_value=(0,.22,.34,1);bs(mar).inputs['Emission Strength'].default_value=.22
mesh('mar',[(-600,-80,0),(600,-80,0),(600,900,0),(-600,900,0)],[(0,1,2,3)],mar)
ZT=17.0
def viga(x0,x1,dep,zt,m1,m2,cy,wd=3.0,ns=40,corte=.45):
    """caixão: topo plano, fundo em curva dep(x); cor m1 em cima e m2 embaixo"""
    v=[];f=[];mi=[]
    for i in range(ns+1):
        x=x0+(x1-x0)*i/ns;d=dep(x);zc=zt-d*corte
        v+=[(x,cy-wd/2,zt),(x,cy+wd/2,zt),(x,cy+wd/2,zc),(x,cy+wd/2,zt-d),(x,cy-wd/2,zt-d),(x,cy-wd/2,zc)]
    for i in range(ns):
        for j in range(6): a=i*6;q=(j+1)%6;f.append((a+j,a+6+j,a+6+q,a+q));mi.append(0 if j in(0,1,5) else 1)
    for a in(0,ns*6): f+=[(a,a+1,a+2,a+5),(a+5,a+2,a+3,a+4)];mi+=[0,1]
    o=mesh('vg',v,f,[m1,m2])
    for p,k in zip(o.data.polygons,mi): p.material_index=k
    for i in range(2,ns,3): # nervuras
        x=x0+(x1-x0)*i/ns;d=dep(x);box(x,cy-wd/2-.04,zt-d*corte/2,.09,.1,d*corte*.94,m1);box(x,cy-wd/2-.04,zt-d*corte-(d*(1-corte))/2,.09,.1,d*(1-corte)*.94,m2)
G=11.2
dep=lambda x:2.3+2.9*max(0,(abs(x)-G)/11)**1.5 if abs(x)<22.5 else 2.3+2.9*max(0,1-(abs(x)-22)/22)**1.5
for s in(-1,1):
    for cy in(-2.6,2.6): viga(s*G,s*75,dep,ZT,cinza,cinza,cy)
    box(s*(G+75)/2,0,ZT+.12,75-G,9.4,.26,conc);
    for y in(-4.6,4.6): box(s*(G+75)/2,y,ZT+.5,75-G,.16,.6,br)
    for x in(22.3,62): # pilares
        for cy in(-2.6,2.6):
            p=poli([(s*x-1.7,-1),(s*x+1.7,-1),(s*x+1.35,ZT-(5.1 if x<30 else 2.4)),(s*x-1.35,ZT-(5.1 if x<30 else 2.4))],cy-1.4,cy+1.4,conc)
        box(s*x,0,.6,8.5,12,2.4,conc,.2)
# peça central
ZP=9.6
for cy in(-2.6,2.6): viga(-G+.25,G-.25,lambda x:3.1,ZP,cinza,verm,cy,3.4,30,.42)
box(0,0,ZP+.1,2*G-.5,9.4,.24,cinza);
for s in(-1,1): box(0,s*4.6,ZP+.45,2*G-.5,.12,.08,am);[box(-G+.8+k*1.6,s*4.6,ZP+.25,.08,.08,.45,am) for k in range(14)]
# colunas de içamento
for sx in(-1,1):
    for sy in(-1,1):
        x=sx*(G-.9);y=sy*4.95
        for a in(-.35,.35):
            for c in(-.35,.35): cyl((x+a,y+c,ZP-1),(x+a,y+c,ZT+3),.1,am,8)
        z=ZP-1
        while z<ZT+2.6: cyl((x-.35,y-.35,z),(x+.35,y-.35,z+.7),.06,am,6);cyl((x-.35,y+.35,z),(x-.35,y-.35,z+.7),.06,am,6);cyl((x+.35,y-.35,z),(x+.35,y+.35,z+.7),.06,am,6);z+=.7
        box(x,y,ZP+.1,1.7,1.7,1.0,verm,.08);cyl((x,y,ZP+.5),(x,y,ZP+1.5),.3,mat('ino%d%d'%(sx,sy),(.85,.86,.88),.18,1),20)
        box(sx*(G+1.6),y,ZT+1.0,6.2,.8,1.0,am,.08);box(x,y,ZT+3,1.2,1.2,.3,am,.05)
# água escorrendo da peça
ag=mat('ag',(.75,.93,1),.15,em=(.7,.92,1),es=.35)
for i in range(620):
    x=-G+.5+random.random()*(2*G-1);y=random.choice([-4.35,-.9,-4.4,-4.3])+random.random()*.12;t=random.random()**1.3;z=(ZP-3.1)*(1-t);bpy.ops.mesh.primitive_uv_sphere_add(radius=.035+random.random()*.07,location=(x,y,z),segments=8,ring_count=6);o=bpy.context.object;o.scale=(1,1,2.4+t*5);o.data.materials.append(ag)
for i in range(60): x=-G+.6+random.random()*(2*G-1.2);h=1.2+random.random()*4;cyl((x,-4.36,ZP-3.05),(x+.02,-4.36,ZP-3.05-h),.03+random.random()*.035,ag,8)
esp=mat('esp',(.95,1,1),.6,em=(.85,.97,1),es=.3)
for i in range(900):
    x=random.gauss(0,G*.55);y=-4.4+random.gauss(0,1.7);bpy.ops.mesh.primitive_uv_sphere_add(radius=.04+random.random()**2*.17,location=(x,y,.02+abs(random.gauss(0,.13))),segments=10,ring_count=7);bpy.context.object.data.materials.append(esp)
# rebocadores
def rebo(x,y,rz,s,c):
    e=bpy.data.objects.new('e',None);S.collection.objects.link(e);q=[]
    v=[];ca=[(-3,1.15),(-2.6,1.35),(1,1.4),(2.6,.9),(3.6,.0)];
    top=[(a,w) for a,w in ca]+[(a,-w) for a,w in ca[::-1][1:]];n=len(top);v=[(a,w,1.25+.35*max(0,a-1)*.4) for a,w in top]+[(a*.9,w*.8,-.4) for a,w in top];o=mesh('cs',v,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)],c);q.append(o)
    q+=[box(-.2,0,1.9,2.6,1.7,1.4,br,.12),box(.25,0,3.1,1.5,1.4,1.1,br,.12),box(1.02,0,3.2,.06,1.2,.5,mat('vv',(.01,.03,.05),.05),.02),box(.25,-.72,3.2,1.2,.04,.5,mat('vv',(.01,.03,.05),.05),.02),cyl((-1.1,0,2.5),(-1.1,0,4.0),.32,verm,20),cyl((-1.1,0,3.6),(-1.1,0,3.85),.34,pr,20)]
    for k in range(7): bpy.ops.mesh.primitive_torus_add(major_radius=.24,minor_radius=.1,location=(-2.5+k*.7,-1.4,.75),rotation=(1.57,0,0));o=bpy.context.object;o.data.materials.append(pr);q.append(o)
    for o in q:o.parent=e
    e.location=(x,y,0);e.rotation_euler=(0,0,rz);e.scale=(s,s,s)
rebo(-15.5,-6.5,.35,1.3,verm);rebo(14.5,-6.0,2.75,1.2,mat('azr',(.01,.13,.5),.35))
for x,y in((-6,-3.6),(-4.8,-3.9),(5.5,-3.7),(1,-4)): pessoa(x,y,ZP+.2,1.05,random.random()*3,(1,.28,.02))
for x in(-14.5,-13,14,16.3): pessoa(x,-3.9,ZT+.25,1.05,0,(1,.28,.02) if x>0 else (.02,.12,.5))
# morros e Pão de Açúcar
mata=proc('mata',[(.3,(.012,.055,.012)),(.6,(.04,.13,.025)),(.8,(.11,.19,.06))],.12,.95,.6,1.2);roc=proc('roc',[(.3,(.10,.095,.09)),(.6,(.24,.215,.19)),(.8,(.10,.17,.06))],.09,.9,.6,.8,sc=(1.6,1.6,.35))
def morro(cx,cy,w,h,m,pw=1.0,na=72,nr=40):
    v=[];f=[]
    for i in range(nr+1):
        r=i/nr;z=h*(1-r**pw)**(1/ (1.9 if pw>1.5 else 1.1)) if r<1 else -1
        for j in range(na): a=j*2*math.pi/na;q=1+.16*noise.noise(Vector((math.cos(a)*1.6+cx,math.sin(a)*1.6,r*2)));v.append((cx+w*r*q*math.cos(a),cy+w*r*q*math.sin(a),z+(h*.09*noise.fractal(Vector((cx+r*3*math.cos(a),r*3*math.sin(a),0)),1,2,5) if r<1 else 0)))
    for i in range(nr):
        for j in range(na): f.append((i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j))
    mesh('mo',v,f,m,True)
morro(24,250,29,66,roc,2.6);morro(-12,255,36,23,roc,2.2)
for x,h,w in((-190,34,90),(-120,46,80),(-65,28,60),(85,30,60),(140,52,90),(215,38,100)): morro(x,330,w,h,mata,1.5)
random.seed(4)
for i in range(120): x=-150+random.random()*300;box(x,232+random.random()*10,2,2.5+random.random()*3,3,4+random.random()*9,random.choice([br,conc,cinza]))
area(-16,-34,18,0,-3,8,14,3600,(1,.95,.86));area(0,-8,1.2,0,-3,7,8,500,(.6,.9,1))
solcam((-5.5,-41,7.2),(-.6,0,6.9),25,50,-34,4.8)
final()
