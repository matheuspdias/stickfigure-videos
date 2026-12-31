exec(open('/home/claude/capas3d/lib3.py').read());random.seed(8)
terra=proc('terra',[(.28,(.30,.10,.03)),(.5,(.56,.24,.085)),(.72,(.76,.45,.20))],.35,.95,.7,.12)
pedra=proc('pedra',[(.3,(.14,.09,.07)),(.55,(.34,.22,.15)),(.75,(.52,.38,.27))],.7,.9,.8,.12)
conc=proc('conc',[(.3,(.42,.41,.38)),(.7,(.70,.68,.63))],.9,.8,.25,.05);org=mat('org',(1,.25,.02),em=(1,.22,.01),es=1.4)
X0,X1,HZ=-11,15,17.5
def fz(x):
    k=min(1,max(0,(x-X0)/(X1-X0)));return HZ*k
def ang(x): return math.atan2(HZ,X1-X0) if X0<x<X1 else 0
nx,ny=300,230;v=[];f=[]
def alt(x,y):
    h=fz(x);k=max(0,-6-y);p=Vector((x*.13,y*.13,0));h-=k*.55*min(1,h/8+.12);n=noise.fractal(p,1,2,7);far=max(0,y-9);w=min(1,(abs(y-1)-5)/4) if abs(y-1)>5 else 0
    if y<-5 and x>X1+2: h-=min(1,(x-X1-2)/1.6)*3.9;n*=.4
    return h+n*1.5*w+far*.12*min(1,max(0,x+6)/12)*(1 if far<60 else 60/far)
for i in range(nx+1):
    for j in range(ny+1): x=-34+90*i/nx;y=-38+148*(j/ny)**1.4;v.append((x,y,alt(x,y)-(3.2*min(1,max(0,x-X1-3.5)) if -7<y<9 else 0)))
for i in range(nx):
    for j in range(ny): a=i*(ny+1)+j;f.append((a,a+ny+1,a+ny+2,a+1))
mesh('chao',v,f,terra,True)
P=[]
for k in range(5): P=pedras(pedra)
for i in range(520):
    x=-20+random.random()*46;y=-15+random.random()*60
    if x>X1+1 and y<2: continue
    if -6.4<y<8.5 or (x<X0+4 and y<16): continue
    inst(random.choice(P),x,y,alt(x,y)+.05,.18+random.random()**4*1.7)
# tubos
aco=mat('aco',(.86,.88,.90),.28,.25);bs(aco).inputs['Coat Weight'].default_value=.7
R_=2.45;N_=72
def tubo(cy,cort):
    path=[(X0-3.2,1.0+R_),(X0,1.0+R_)];th=ang(0);
    pts=[(-17,3.1),(X0-.6,3.1)]+[(X0+.6+(X1-X0-.9)*k/40,fz(X0+.6+(X1-X0-.9)*k/40)+3.3) for k in range(41)]+[(X1+1.4,HZ+3.0),(X1+4.5,HZ+2.7)]
    return pts
def varre(pts,cy,r,m,a0=0,a1=2*math.pi,n=72,smooth=True,flip=False):
    v=[];f=[];full=abs(a1-a0-2*math.pi)<1e-6;c=n if full else n+1
    for i,(x,z) in enumerate(pts):
        p=pts[max(0,i-1)];q=pts[min(len(pts)-1,i+1)];t=math.atan2(q[1]-p[1],q[0]-p[0])
        for j in range(c):
            a=a0+(a1-a0)*j/n;u=math.sin(a)*r;w=math.cos(a)*r;v.append((x-math.sin(t)*u,cy+w,z+math.cos(t)*u))
    for i in range(len(pts)-1):
        for j in range(n): b=(j+1)%c;f.append((i*c+j,i*c+b,(i+1)*c+b,(i+1)*c+j))
    return mesh('tb',v,f,m,smooth)
pts=tubo(0,0)
varre(pts,5.2,R_,aco)
# tubo da frente: corte (abre para a câmera e para cima): ângulo pi = lado da câmera (y-)
cA,cB=math.radians(108),math.radians(222);ia,ib=6,41
varre(pts[:ia+1],-1.6,R_,aco);varre(pts[ib:],-1.6,R_,aco)
for r in(R_,R_-.2): varre(pts[ia:ib+1],-1.6,r,aco,cB,cA+2*math.pi)
varre(pts[ia:ib+1],-1.6,R_-.21,mat('int',(.02,.08,.12),.5),cB,cA+2*math.pi)
# borda laranja
def ponto(i,a,r):
    x,z=pts[i];p=pts[max(0,i-1)];q=pts[min(len(pts)-1,i+1)];t=math.atan2(q[1]-p[1],q[0]-p[0]);u=math.sin(a)*r;w=math.cos(a)*r;return(x-math.sin(t)*u,-1.6+w,z+math.cos(t)*u)
bd=[ponto(i,cA,R_-.08) for i in range(ia,ib+1)]+[ponto(ib,cA+(cB-cA)*k/24,R_-.08) for k in range(25)]+[ponto(i,cB,R_-.08) for i in range(ib,ia-1,-1)]+[ponto(ia,cB+(cA-cB)*k/24,R_-.08) for k in range(25)]
linha(bd,.13,org)
# água dentro, com espuma correndo morro acima
ag=mat('ag',(.0,.30,.62),.12);n=N(ag,'ShaderNodeTexNoise',Scale=1.0,Detail=9.,Roughness=.7);g=N(ag,'ShaderNodeNewGeometry');mp=N(ag,'ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,math.atan2(HZ,X1-X0),0);mp.inputs['Scale'].default_value=(.32,1.9,1.9);L(ag,g.outputs['Position'],mp.inputs[0]);L(ag,mp.outputs[0],n.inputs['Vector']);rr_=ramp(ag,[(.36,(.0,.12,.42)),(.5,(.0,.36,.74)),(.6,(.10,.70,.92)),(.68,(.95,1,1))]);L(ag,n.outputs[0],rr_.inputs[0]);L(ag,rr_.outputs[0],bs(ag).inputs['Base Color']);L(ag,rr_.outputs[0],bs(ag).inputs['Emission Color']);bs(ag).inputs['Emission Strength'].default_value=.38;b=N(ag,'ShaderNodeBump',Strength=.7,Distance=.25);L(ag,n.outputs[0],b.inputs['Height']);L(ag,b.outputs[0],bs(ag).inputs['Normal'])
varre(pts[ia-1:ib+2],-1.6,R_-.42,ag)
# setas brancas na água
br=mat('br',(1,1,1),.35,em=(1,1,1),es=.55)
th=math.atan2(HZ,X1-X0)
for k in range(4):
    x=X0+5.4+k*5.1;z=fz(x)+3.3;q=[(-1.5,.42),(.05,.42),(.05,1.05),(1.55,0),(.05,-1.05),(.05,-.42),(-1.5,-.42)];y=-1.6-R_-.02
    o=poli([(a,b) for a,b in q],-.12,.12,br);o.location=(x,y,z);o.rotation_euler=(0,-th,0)
# anéis e berços
fl=mat('fl',(.55,.58,.62),.3,.8)
for cy in(-1.6,5.2):
    for i in(3,ia-1,ib+1,ib+2) if cy<0 else range(3,43,5):
        i=min(i,len(pts)-2);x,z=pts[i];x2,z2=pts[i+1];t=math.atan2(z2-z,x2-x);d=Vector((math.cos(t),0,math.sin(t)))*.18;c=Vector((x,cy,z));cyl(c-d,c+d,R_+.22,fl,64)
    for k in range(6):
        x=X0+2+k*4.6;z=fz(x);o=box(x,cy,z+.55,1.5,5.6,2.6,conc,.08,ry=-th)
# escada/caminho e guarda corpo ao lado
am=mat('am',(1,.60,.01),.35)
for k in range(38):
    x=X0+1.5+k*.66;box(x,-6.0,fz(x)+.12,.62,1.5,.3,conc)
for y in(-6.75,):
    linha([(X0+1.5+k*.66,y,fz(X0+1.5+k*.66)+1.35) for k in range(38)],.055,am)
    for k in range(0,38,3): x=X0+1.5+k*.66;cyl((x,y,fz(x)),(x,y,fz(x)+1.35),.05,am,8)
# casa de bombas em corte
box(-19.5,2,.3,17,16,.8,conc);box(-19.5,9.6,5.6,17,.7,10,conc);box(-27.8,2,5.6,.7,16,10,conc);box(-19.5,3.2,10.9,18,13.6,.8,conc);linha([(-28.4,-3.7,10.9),(-10.6,-3.7,10.9)],.12,org)
azul=mat('azul',(.01,.16,.72),.28);bs(azul).inputs['Coat Weight'].default_value=1;ino=mat('ino',(.8,.82,.85),.2,1);am2=mat('am2',(1,.62,.02),.3)
for bx_ in(-22.3,-15.6):
    by=-1.6 if bx_>-20 else -.6;cyl((bx_,by,.6),(bx_,by,1.2),2.1,conc,48);cyl((bx_,by,1.2),(bx_,by,4.4),1.75,azul,56);cyl((bx_,by,4.4),(bx_,by,4.7),2.05,ino,56);cyl((bx_,by,4.7),(bx_,by,6.0),.42,ino,32);cyl((bx_,by,6),(bx_,by,6.3),1.8,ino,48);cyl((bx_,by,6.3),(bx_,by,9.3),1.6,azul,56);cyl((bx_,by,9.3),(bx_,by,9.6),1.75,am2,56)
    for k in range(20): a=k*math.pi/10;box(bx_+1.66*math.cos(a),by+1.66*math.sin(a),7.8,.1,.22,2.6,azul,rz=a)
    for k in range(18): a=k*math.pi/9;cyl((bx_+1.9*math.cos(a),by+1.9*math.sin(a),4.7),(bx_+1.9*math.cos(a),by+1.9*math.sin(a),4.86),.1,fl,8)
area(-19,-1,10,-19,-1,0,6,700,(1,.94,.82))
# canal lá em cima
rio_=rio('cn',(.01,.30,.36));
yc=1.8;ZW=HZ+.9;box(X1+22,yc,HZ-3.1,36,13.6,1.0,conc);
box(X1+22,yc+6.4,HZ-.6,36,1.0,4.6,conc,.08);linha([(X1+4.4,-5.1,HZ-2.65),(X1+40,-5.1,HZ-2.65)],.13,org)
af=aguaf('af',HZ-2.6,ZW);v=[];f=[]
for i in range(141): x=X1+4.3+i*.25;v+=[(x,-4.9,HZ-2.6),(x,-4.9,ZW+.13*math.sin(x*1.7)+.07*math.sin(x*4.1))]
f=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(140)];mesh('af',v,f,af)
qd=[(X1+4.3,HZ+3.0),(X1+5.6,HZ+2.75),(X1+6.7,HZ+1.9),(X1+7.4,HZ+.7)];varre(qd,-1.6,2.1,ag)
P2=mat('esp',(.95,1,1),.5,em=(.8,.97,1),es=.45)
for i in range(150):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.1+random.random()*.26,location=(X1+7.4+random.gauss(0,1.1),-1.8+random.gauss(0,1.5),ZW+abs(random.gauss(0,.55))));bpy.context.object.data.materials.append(P2)
box(X1+3.9,yc,HZ-1.1,1.0,13.4,3.6,conc,.06);mesh('cw',[(X1+4.3,-4.9,ZW),(X1+40,-4.9,ZW),(X1+40,yc+6,ZW),(X1+4.3,yc+6,ZW)],[(0,1,2,3)],rio_)
# caatinga
B=bolhas([mat('l%d'%i,c,.85) for i,c in enumerate([(.10,.20,.03),(.17,.27,.05),(.24,.30,.08)])]);tr=mat('tr',(.16,.10,.06),.9)
for i in range(300):
    x=-34+random.random()*88;y=-15+random.random()**.8*85
    if (-7.6<y<9.8 and x>-30) or (x>X1+1 and y<2): continue
    if x<-8 and y<14: continue
    z=alt(x,y);r=.45+random.random()*.9
    for k in range(3): inst(random.choice(B),x+random.random()-.5,y+random.random()-.5,z+r*.7+random.random()*.4,r,r*.75)
cv=mat('cv',(.05,.25,.06),.6)
def cacto(x,y,s):
    z=alt(x,y)-.2;
    def br_(p,h,r):
        o=cyl(p,(p[0],p[1],p[2]+h),r,cv,20)
        for q in range(10): a=q*math.pi/5;cyl((p[0]+r*math.cos(a),p[1]+r*math.sin(a),p[2]),(p[0]+r*math.cos(a),p[1]+r*math.sin(a),p[2]+h),r*.16,cv,6)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r*1.08,location=(p[0],p[1],p[2]+h));bpy.context.object.data.materials.append(cv)
    br_((x,y,z),5*s,.38*s)
    for a,h,l in((.2,1.6,2.6),(3.3,2.1,2.0),(1.9,2.6,1.7)): q=(x+1.25*s*math.cos(a),y+.6*s*math.sin(a),z+h*s);cyl((x,y,z+h*s),q,.26*s,cv,16);br_(q,l*s,.27*s)
cacto(-6.5,-11.5,1.0);cacto(9,-12.5,1.05);cacto(3,14,1.3);cacto(13.2,-9.5,.75);cacto(-3,20,1.2)
pessoa(-3.6,-6.1,fz(-3.6)+.25,1.25,.5,(1,.28,.02));pessoa(-14.0,-4.6,.7,1.25,-.6,(.02,.12,.5));pessoa(10.5,-6.1,fz(10.5)+.25,1.25,.9,(1,.28,.02),1)
area(-14,-30,20,0,-2,8,12,3000,(1,.95,.86))
solcam((1.6,-41,13.5),(2.9,0,10.9),26,52,-32,4.8)
final()
