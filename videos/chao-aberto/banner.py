import sys
src0=open('/home/claude/capas3d/icone.py').read();sys.argv=sys.argv[:4]+['N'] if len(sys.argv)>3 else sys.argv+['N']
exec(src0[:src0.index("if OP=='A':")])
i=src0.index("    def esc(x,y,z,s):");j=src0.index("    e=esc(-.95");import textwrap;exec(textwrap.dedent(src0[i:j]))
def w(f,a,k=0): return lambda x:f+a*math.sin(x*.55+k)+a*.5*math.sin(x*1.3+k*2)
XS=list(np.linspace(-24,24,140));D=7
def faixa(f0,f1,m,gaps=()):
    poli([(x,f0(x)) for x in XS]+[(x,f1(x)) for x in XS[::-1]],0,D,m)
vale=lambda x:-1.7*max(0,1-((x+15.2)/3.1)**4) if abs(x+15.2)<3.1 else 0
dam=lambda x:0
t0=lambda x:vale(x);l1=lambda x:min(t0(x)-.45,w(-1.25,.16)(x));l2=lambda x:min(l1(x)-.25,w(-2.5,.2,2)(x))
faixa(lambda x:t0(x)-.28,t0,gr);faixa(l1,lambda x:t0(x)-.28,c1);faixa(l2,l1,c2);faixa(lambda x:-16,l2,c3)
ag=mat('ag',(.02,.42,.72),.12);bs(ag).inputs['Coat Weight'].default_value=1;esp=mat('esp',(.85,.96,1),.5)
# ponte sobre o rio
poli([(-18,-.75),(-12.4,-.75),(-12.4,-1.68),(-18,-1.68)],.06,D-.1,ag)
box(-15.2,2.6,1.42,8.6,1.5,.3,br,.05);box(-15.2,1.86,1.68,8.6,.1,.28,lar,.02)
for x in(-17.1,-13.3): box(x,2.6,1.2,.55,1.0,6.0,br,.06);box(x,2.6,2.9,.4,1.2,3.4,br,.06)
for x in(-17.1,-13.3):
    for s in(-1,1):
        for k in(1,2,3): cyl((x,1.95,4.5-.35*(k-1)*1.2),(x+s*(.62*k),1.95,1.6),.035,br,8)
for x in(-19.3,-11.1): box(x,2.6,.6,.9,1.6,1.6,br,.05)
# barragem
poli([(13.0,0),(13.0,3.1),(13.7,3.1),(15.7,0)],.4,6,br);box(13.35,3.2,3.2,1.0,5.8,.22,br,.03)
box(11.9,3.2,0,.01,.01,.01,br)
poli([(13.82,2.95),(15.95,.03),(23,.03),(23,.2),(16.2,.2),(14.0,3.05)],1.4,5,ag)
for k in range(4): poli([(13.85,3.02),(15.98,.1),(16.25,.24),(14.05,3.12)],1.55+k*.9,1.85+k*.9,esp)
for q in range(5): box(14.55,1.3+q*.94,1.75,2.3,.12,.2,br).rotation_euler=(0,math.radians(57),0)
box(18.9,3,1.0,2.2,1.6,1.9,am,.05);box(18.9,2.15,1.25,1.7,.1,.6,vid);box(18.9,3,2.0,2.4,1.8,.18,br,.04)
# prédio com fundações
bx=10.0
for k in range(4):
    z=.25+k*.88;box(bx,1.9,z+.44,2.5,2.2,.88,am,.02);box(bx,1.9,z+.02,2.7,2.4,.13,br,.03)
    for q in(-.78,0,.78): box(bx+q,.79,z+.5,.56,.08,.5,vid,.02)
box(bx,1.9,3.85,2.75,2.45,.2,br,.04)
for q in(-.95,0,.95): cyl((bx+q,.0,-.1),(bx+q,.0,-4.4),.2,br,28)
# túnel e trem
box(0,-.0,-1.45,15,.3,1.4,br,.05);tu=mat('tu',(.03,.035,.05),.7);box(0,-.1,-1.45,14.6,.2,1.14,tu)
for k in range(9): box(-6.4+k*1.6,-.22,-.97,.6,.05,.07,luz)
for k in range(4): x=-4.6+k*2.45;box(x,-.3,-1.53,2.32,.3,.86,br,.08);box(x,-.46,-1.78,2.32,.04,.16,am,.01);[box(x+q,-.47,-1.41,.42,.04,.34,vid,.02) for q in(-.72,-.18,.36,.84)]
# escavadeira e árvores
esc(-10.1,1.6,0,.74)
fo=mat('fo',(.05,.38,.03),.7);tr=mat('tr',(.3,.16,.07),.9);cop=bolhas([fo],4)
for x,y,s in((-7.0,5.5,.6),(-5.6,5.8,.75),(-3.8,5.6,.6),(-1.5,6,.7),(.8,5.7,.6),(2.9,5.9,.72),(5.2,5.6,.62),(7.2,5.8,.75),(-20.4,4,.8),(-22,3,.9),(-12,5.8,.7),(12.2,5.5,.7),(21.3,5,.8),(-23.2,5,.7),(22.6,4,.7)): cyl((x,y,0),(x,y,s),.1,tr,10);inst(random.choice(cop),x,y,s*1.45,s*.75)
solcam((0,0,1),(0,1,0),50,46,-24,4.2)
c=S.camera;c.data.type='ORTHO';c.data.ortho_scale=40;e=math.radians(14);ct=Vector((0,0,1.13));p=ct+Vector((0,-math.cos(e),math.sin(e)))*60;c.location=p;c.rotation_euler=(ct-p).to_track_quat('-Z','Y').to_euler();area(-6,-14,8,0,0,0,10,900,(1,.95,.88))
S.render.resolution_x=W;S.render.resolution_y=W*9//16;S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA'
final()
