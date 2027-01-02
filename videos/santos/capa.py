exec(open('/home/claude/capas3d/lib3.py').read());random.seed(5)
conc=proc('conc',[(.3,(.42,.40,.37)),(.7,(.72,.69,.63))],.9,.85,.3,.05)
par=proc('par',[(.25,(.74,.60,.38)),(.75,(.93,.82,.60))],.35,.8,.15,.03);br=mat('br',(.92,.93,.94),.45);lar=mat('lar',(.86,.20,.04),.4);bs(lar).inputs['Coat Weight'].default_value=.4
vid=mat('vid',(.02,.07,.11),.05);bs(vid).inputs['Coat Weight'].default_value=1
verm=mat('vm',(.80,.03,.015),.28);bs(verm).inputs['Coat Weight'].default_value=.9;am=mat('am',(1,.52,.01),.3);ino=mat('ino',(.86,.88,.90),.12,1);pr=mat('pr',(.025,.025,.03),.45)
qu=[mat('q%d'%i,c,.8,em=c,es=.28) for i,c in enumerate([(.95,.50,.12),(1,.62,.22),(.90,.42,.10)])]
areia=proc('areia',[(.3,(.62,.42,.20)),(.7,(.93,.74,.44))],.8,.95,.6,.12);arg=proc('arg',[(.3,(.035,.06,.085)),(.7,(.12,.17,.21))],.45,.75,.8,.2);grama=proc('gr',[(.3,(.06,.22,.02)),(.7,(.22,.48,.07))],1.4,.95,.9,.15)
# solo em corte
def borda(y0,a,f): return [(x,y0+a*math.sin(x*f)+a*.5*math.sin(x*f*2.7+1)) for x in np.linspace(-40,40,90)]
b1=borda(-4.2,.35,.25);poli([(-40,0),*b1,(40,0)][::-1],-3.2,60,areia);poli([*b1,(40,-20),(-40,-20)],-3.2,60,arg)
mesh('g',[(-90,-3.0,.03),(90,-3.0,.03),(90,200,.03),(-90,200,.03)],[(0,1,2,3)],areia)
mesh('g2',[(-90,16,.06),(90,16,.06),(90,30,.06),(-90,30,.06)],[(0,1,2,3)],grama)
# pedras na borda e gotas de água na argila
pd=pedras(areia,4);[inst(random.choice(pd),random.uniform(-25,25),-3.1+random.random()*.4,-.05,.08+random.random()*.16) for _ in range(160)]
ag=mat('ag',(.25,.75,1),.08,em=(.2,.7,1),es=.5)
for i in range(170):
    x=random.gauss(3,6);bpy.ops.mesh.primitive_uv_sphere_add(radius=.05+random.random()*.13,location=(x,-3.25,-5.2-random.random()*4.5),segments=12,ring_count=8);bpy.context.object.data.materials.append(ag)
# mar
mar=rio('mar',(.005,.17,.26));mesh('mar',[(-400,34,.09),(400,34,.09),(400,900,.09),(-400,900,.09)],[(0,1,2,3)],mar)
ANG=math.radians(13);XB=3.6;ZB=3.5
e=bpy.data.objects.new('pred',None);S.collection.objects.link(e)
ant=set(bpy.data.objects)
W2=5.6;NF=9;H=2.95
box(0,4.6,.25,2*W2+1.0,11.2,.9,conc,.06)
def gente(x,z,c,ac):
    z-=.25
    K=1.3;sk=pm('pl%d'%(ac),((.62,.34,.20) if ac%2 else (.30,.14,.07)),.6);cb=pm('cb',(.03,.015,.01),.9);ro=pm('ro%s'%(c,),c,.7)
    Z=z+.25;T=lambda a,b,c:(x+a*K,-.9+b*K,Z+c*K)
    box(*T(0,0,.95),.5*K,.3*K,.9*K,ro,.12);bpy.ops.mesh.primitive_uv_sphere_add(radius=.2*K,location=T(0,0,1.6),segments=24);bpy.context.object.data.materials.append(sk);bpy.ops.mesh.primitive_uv_sphere_add(radius=.215*K,location=T(0,.05,1.67),segments=24);bpy.context.object.data.materials.append(cb)
    for s in(-1,1):
        up=ac in(1,2) and (s>0 or ac==2);q=T(s*(.6 if up else .42),-.08,1.9 if up else .85);cyl(T(s*.24,0,1.25),q,.075*K,sk if up else ro,12);bpy.ops.mesh.primitive_uv_sphere_add(radius=.1*K,location=q,segments=12);bpy.context.object.data.materials.append(sk)
k=0
for f in range(NF):
    z=.7+f*H
    box(0,4.6,z+.06,2*W2+.25,10.6,.24,br)
    box(0,4.9,z+H/2,2*W2,9.6,H-.1,par)
    for s in(-1,1):
        cx=s*2.75;box(cx,.02,z+1.45,4.5,.2,2.3,br,.03);luz=random.random()<.62
        for w in(-1,1): box(cx+w*1.07,-.10,z+1.45,2.0,.1,2.08,(random.choice(qu) if luz else vid))
        if luz: [box(cx+random.uniform(-1.6,1.6),-.17,z+1.0,.5,.04,1.1,mat('cort%d'%k,(.9,.3,.15),.9)) for _ in range(1)]
        box(cx,-.75,z+.12,5.1,1.7,.18,br,.02);box(cx,-1.55,z+.62,5.1,.1,.82,lar,.02);box(cx,-1.55,z+1.10,5.14,.14,.09,br,.02)
        for w in(-1,1): box(cx+w*2.53,-.75,z+.62,.08,1.6,.82,lar,.02)
        k+=1
    for j in range(4): box(-W2-.03,2+j*2.3,z+1.5,.1,1.5,1.3,vid);box(W2+.03,2+j*2.3,z+1.5,.1,1.5,1.3,vid)
for (f,s,dx,c,ac) in [(0,-1,.3,(.05,.28,.80),1),(1,1,-.5,(.85,.10,.06),2),(2,-1,-.8,(.95,.70,.05),3),(2,-1,.7,(.10,.55,.20),1),(3,1,.6,(.50,.12,.65),4),(4,-1,.2,(.9,.25,.05),2),(1,-1,1.2,(.9,.9,.9),3),(0,1,1.0,(.95,.45,.05),4)]: gente(s*2.75+dx,.7+f*H+.05,c,ac)
for o in set(bpy.data.objects)-ant: o.parent=e
e.location=(XB,0,ZB);e.rotation_euler=(0,ANG,0)
# viga e macacos
box(XB,2.4,-.05,16.5,5.2,1.1,conc,.08);[cyl((XB+s*7.3,-2.2,-.3),(XB+s*7.3,-2.2,-20),1.0,conc,40) for s in(-1,1)]
def macaco(x,y,h,r=1.12):
    z=.5;cyl((x,y,z),(x,y,z+.22),r*1.25,pr,48);cyl((x,y,z+.2),(x,y,z+1.45),r,verm,64);cyl((x,y,z+.34),(x,y,z+.50),r*1.05,am,64);cyl((x,y,z+1.3),(x,y,z+1.5),r*1.07,am,64);cyl((x,y,z+1.25),(x,y,h-.2),r*.66,ino,48);cyl((x,y,h-.25),(x,y,h+.1),r*.95,pr,48)
    c=[(x+r,y-.3,z+.6),(x+r+.4,y-.7,z+.5),(x+r+.6,y-1.1,z+.05),(x+r+.9,y-1.6,z-.9)];linha(c,.07,pr)
for x in(-4.6,-1.7,1.5,4.6):
    for y in(.6,3.6): macaco(XB+x,y,ZB+.25-.45-x*math.tan(ANG)+.05)
for x,r,c in((-8.3,0,(.95,.2,.02)),(9.6,2.6,(.02,.18,.7)),(-10,.5,(1,.55,.02))): pessoa(XB+x-.9 if x<0 else XB+x-1,-1.6,.05,1.35,r,c,1 if x>0 else 0)
# cidade e vizinho reto
for i in range(26):
    x=-95+i*7.6+random.random()*3;h=8+random.random()*9
    if -2<x<24: continue
    m=pm('cid%d'%(i%4),[(.86,.82,.74),(.62,.72,.78),(.84,.66,.52),(.75,.78,.66)][i%4],.8);y=10.5+random.random()*1.5;box(x,y+20,h/2,4.6,5,h,m)
    for a in range(int(h/2.2)): box(x,y+17.45,1.4+a*2.2,3.9,.1,1.0,vid)
fol=mat('fol',(.05,.30,.03),.6);tr=mat('tr',(.36,.24,.13),.9)
def palm(x,y,h):
    P=[(x+.012*i*i*h*.12,y,h*i/8) for i in range(9)];linha(P,.17,tr);a0=P[-1]
    for i in range(13):
        a=i*.483;L_=2.9+random.random()*.6;v=[];f=[]
        for j in range(9):
            t=j/8;r=L_*t;z=a0[2]+.9*math.sin(t*2)-2.0*t**3;w=.42*math.sin(math.pi*(t*.95+.03));c,s=math.cos(a),math.sin(a);v+=[(a0[0]+r*c-w*s,y+r*s+w*c,z-.25*w),(a0[0]+r*c,y+r*s,z),(a0[0]+r*c+w*s,y+r*s-w*c,z-.25*w)]
            if j: k_=j*3;f+=[(k_-3,k_-2,k_+1,k_),(k_-2,k_-1,k_+2,k_+1)]
        mesh('fo',v,f,fol)
for x,y,h in((-13,12,8),(-20,17,9),(-7.5,20,8.5),(17,12,9),(22,18,8)): palm(x,y,h)
solcam((-4.5,-31,4.6),(-1.0,0,7.9),33,50,-32,4.6)
final()
