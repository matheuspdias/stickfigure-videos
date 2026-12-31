exec(open('/home/claude/capas3d/lib3.py').read());random.seed(5)
basalto=proc('bas',[(.3,(.035,.03,.032)),(.5,(.10,.085,.08)),(.72,(.24,.20,.17))],.5,.8,.8,.15)
leito=proc('leito',[(.28,(.055,.045,.04)),(.5,(.20,.145,.10)),(.7,(.40,.29,.19))],.28,.8,.7,.12)
aterro=proc('ater',[(.3,(.20,.075,.03)),(.5,(.42,.17,.065)),(.72,(.62,.33,.15))],.6,.95,.8,.15)
barro=proc('bar',[(.3,(.30,.07,.02)),(.5,(.55,.17,.05)),(.7,(.72,.32,.12))],.12,.95,.7,.4,sc=(1,1,2.5))
org=mat('org',(1,.25,.02),em=(1,.22,.01),es=1.4)
HA=20.5
# chão do rio, com relevo
nx,ny=380,220;v=[];f=[]
for i in range(nx+1):
    for j in range(ny+1):
        x=-60+112*i/nx;y=-34+150*(j/ny)**1.5;h=.9*noise.fractal(Vector((x*.12,y*.12,0)),1,2,6)+.35*abs(noise.noise(Vector((x*.5,y*.5,3))));h*=.35 if (abs(x-4-(-y)*.05)<8 and y<20) else 1;v.append((x,y,h))
for i in range(nx):
    for j in range(ny): a=i*(ny+1)+j;f.append((a,a+ny+1,a+ny+2,a+1))
mesh('chao',v,f,leito,True)
# água presa e muralha em corte
af=aguaf('af',0,HA);v=[];f=[]
zz=lambda x:max(-3,-3+(x+25)/8.8*(HA+5.4)) if x>-25 else -3
for i in range(121): x=-52+i*.2925;v+=[(x,-.4,min(zz(x),HA)),(x,-.4,HA+.12*math.sin(x*1.4)+.06*math.sin(x*3.3))]
f=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(120)];mesh('af',v,f,af);mesh('lago',[(-52,-.4,HA),(-10,-.4,HA),(-10,110,HA),(-120,110,HA)],[(0,1,2,3)],rio('lg'))
per=[(-25,-3),(-16.2,HA+2.4),(-11.6,HA+2.4),(1.2,-3)]
poli(per,0,96,aterro)
# frente rugosa do corte
v=[];f=[];NX,NZ=200,170
def lim(z): k=(z+3)/(HA+5.4);return -25+8.8*k,1.2-12.8*k
for j in range(NZ+1):
    z=-3+(HA+5.4)*j/NZ;a,b=lim(z)
    for i in range(NX+1):
        x=a+(b-a)*i/NX;p=Vector((x,z,0));v.append((x,-1.0-.7*max(-.9,noise.fractal(p*.5,1,2.1,6))-.4*abs(noise.noise(p*1.1)),z))
for j in range(NZ):
    for i in range(NX): a=j*(NX+1)+i;f.append((a,a+1,a+NX+2,a+NX+1))
mesh('corte',v,f,aterro);nu=[(-20.2,-3),(-14.9,HA+1.2),(-13.1,HA+1.2),(-9.2,-3)];poli(nu,-2.0,-.5,proc('nuc',[(.3,(.22,.04,.015)),(.7,(.42,.10,.035))],.8,.95,.4,.06))
linha([(a,-1.9,b) for a,b in per],.13,org)
P=pedras(basalto)
for i in range(420):
    y=random.random()**1.4*92;k=random.random();x=1.0-12.4*k;z=-2.8+(HA+5.2)*k;inst(random.choice(P),x+.2,y,z+.1,.25+random.random()*.65)
for i in range(130):
    x=-2+random.random()*44;y=-16+random.random()*80
    if abs(x-6)<9 and y<10: continue
    inst(random.choice(P),x,y,.1,.2+random.random()**3*1.5)
for i in range(7): # poças
    x=2+i*5+random.random()*3;y=-9+random.random()*26;n=26;mesh('poca',[(x+(2.6+math.sin(k*1.1+i)*.7)*math.cos(k*2*math.pi/n),y+(1.1+math.cos(k*1.7)*.25)*math.sin(k*2*math.pi/n),.42) for k in range(n)],[tuple(range(n))],mat('poca%d'%i,(.03,.09,.13),.03))
# paredão ao fundo e mata
v=[];f=[];
for i in range(161):
    for j in range(41):
        x=-30+130*i/160;z=-2+30*j/40;y=74+10*math.sin(x*.05)-z*.0+(30-z)*-.32+5*noise.fractal(Vector((x*.07,z*.09,1)),1,2,6);v.append((x,y,z))
for i in range(160):
    for j in range(40): a=i*41+j;f.append((a,a+41,a+42,a+1))
mesh('par',v,f,barro,True);verde=mat('vd',(.05,.16,.02),.9);mesh('top',[(-160,76,28),(120,76,28),(160,260,30),(-160,260,30)],[(0,1,2,3)],verde)
B=bolhas([mat('l%d'%i,c,.8) for i,c in enumerate([(.03,.14,.015),(.06,.22,.025),(.10,.29,.04)])])
for i in range(330): x=-30+random.random()*130;y=76+10*math.sin(x*.05)+random.random()*22;inst(random.choice(B),x,y,29+random.random()*2.5,1.6+random.random()*1.7)
# obra
veic('caminhao',7.2,-9.5,.3,math.radians(-124),1.62)
veic('caminhao',18.5,5,.3,math.radians(-120),1.25);veic('caminhao',11,24,.3,math.radians(60),1.2);veic('caminhao',27,30,.3,math.radians(-100),1.2);veic('caminhao',17,46,.3,math.radians(70),1.2);veic('caminhao',36,14,.3,math.radians(-140),1.2)
am=mat('am',(1,.42,.01),.3);bs(am).inputs['Coat Weight'].default_value=1;pr=mat('pr',(.03,.03,.035),.5);vd=mat('vid',(.01,.03,.05),.05)
def escav(x,y,z,rz,s):
    e=bpy.data.objects.new('e',None);S.collection.objects.link(e);q=[]
    for k in(-1,1): q.append(box(0,k*1.25,.5,4.4,.7,1,pr,.35))
    q+=[box(-.4,0,1.65,3.6,2.7,1.3,am,.18),box(.75,.85,2.7,1.6,1.1,1.6,vd,.12),box(-1.8,0,1.8,.9,2.7,1.5,am,.2)]
    q+=[cyl((1.2,-.3,2),(4.4,-.3,5.2),.32,am),cyl((4.4,-.3,5.2),(7.2,-.3,2.4),.24,am),cyl((2,-.3,2.0),(3.7,-.3,4.2),.12,pr),box(7.4,-.3,1.7,1.4,1.5,1.3,pr,.2,ry=.4)]
    for o in q:o.parent=e
    e.location=(x,y,z);e.rotation_euler=(0,0,rz);e.scale=(s,s,s)
escav(25,-1,.3,2.9,1.05);escav(4.5,34,.3,-.4,1.1);escav(30,40,.3,3.2,1.1)
verm=mat('verm',(.75,.05,.02),.4)
def guindaste(x,y,h):
    for a in(-1,1):
        for b in(-1,1): cyl((x+a*.9,y+b*.9,0),(x+a*.9,y+b*.9,h),.14,verm,8)
    z=0
    while z<h-2:
        for a in(-1,1): cyl((x-.9,y+a*.9,z),(x+.9,y+a*.9,z+2),.08,verm,6);cyl((x+a*.9,y-.9,z),(x+a*.9,y+.9,z+2),.08,verm,6)
        z+=2
    for a in(-.7,.7): cyl((x-9,y+a,h),(x+24,y+a,h),.13,verm,8)
    cyl((x,y,h),(x,y,h+5),.2,verm,8);cyl((x,y,h+5),(x+20,y,h),.06,pr,6);cyl((x,y,h+5),(x-8,y,h),.06,pr,6);box(x-8,y,h-.8,3,2,2,mat('cp',(.5,.5,.48),.8));cyl((x+15,y,h),(x+15,y,h-9),.05,pr,6);box(x+15,y,h-10,2,2,1.6,am,.2)
guindaste(13,56,21);guindaste(37,60,23)
for x,y,r in((-.6,-11,.6),(15.6,-7,-1),(17,-6.4,2),(21,-4,0),(3,2,1),(23,12,0),(13,10,2),(9,14,0),(29,4,1)): pessoa(x,y,.35,1.35,r,random.choice([(1,.28,.02),(.02,.12,.5),(1,.28,.02)]),1 if x==15.6 else 0)
area(-6,-30,16,8,-10,3,10,3200,(1,.95,.86));area(30,-26,10,8,-10,2,8,1200,(.8,.9,1))
solcam((1.2,-33.5,5.4),(-3.6,0,8.9),23.5,50,34,4.8)
final()
