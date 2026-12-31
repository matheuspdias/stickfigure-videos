from PIL import Image,ImageDraw,ImageFont,ImageFilter
import glob,random
F=[f for f in glob.glob('/home/claude/rev/test/reverse-engineer-video/work/itaipu/src/fonts/*') if f.endswith(('ttf','otf'))]
def font(s):
    f=ImageFont.truetype(F[0],s)
    try: f.set_variation_by_axes([800])
    except Exception: pass
    return f
W=2048;H=2048
# frente: x -3.2..3.2, z 0..6.4 (z cresce p/ cima)
def P(x,z): return ((x+3.2)/6.4*W,(1-z/6.4)*H)
def R(x0,z0,x1,z1): a=P(x0,z1);b=P(x1,z0);return [a[0],a[1],b[0],b[1]]
col=Image.new('RGB',(W,H),(205,210,216));em=Image.new('RGB',(W,H));ro=Image.new('L',(W,H),70)
d=ImageDraw.Draw(col);e=ImageDraw.Draw(em);r=ImageDraw.Draw(ro)
def poly(D,pts,c): D.polygon([P(*p) for p in pts],fill=c)
def rr(D,box,rad,c,**k): D.rounded_rectangle(R(*box),rad,fill=c,**k)
# amarelo embaixo e nas laterais
Y=(255,176,0)
poly(d,[(-3.2,0),(3.2,0),(3.2,2.5),(2.75,2.5),(2.35,1.95),(-2.35,1.95),(-2.75,2.5),(-3.2,2.5)],Y)
rr(d,(-3.2,1.98,3.2,2.06),0,(30,32,36))
# para-brisa: moldura preta unica
rr(d,(-2.62,2.2,2.62,5.75),230,(8,9,11));rr(r,(-2.62,2.2,2.62,5.75),230,8)
# vidro com leve azul e interior
rr(d,(-2.4,2.55,2.4,4.85),150,(16,26,36));
for x in(-1.15,1.2):
    rr(e,(x-.42,2.6,x+.42,3.3),60,(20,24,30));a=P(x,3.62);e.ellipse([a[0]-70,a[1]-82,a[0]+70,a[1]+82],fill=(24,26,30))
rr(e,(-2.2,4.62,2.2,4.72),10,(70,80,85))
# letreiro
rr(d,(-1.55,5.0,1.55,5.55),30,(5,5,5));f=font(128)
a=P(0,5.275);e.text(a,'LINHA 4',font=f,fill=(255,170,20),anchor='mm')
# limpador
for s in(-1,1): d.line([P(s*.25,2.45),P(s*1.7,3.35)],fill=(2,2,2),width=16)
# farois
for s in(-1,1):
    rr(d,(s*2.05-.62,1.12,s*2.05+.62,1.72),110,(12,13,15));rr(r,(s*2.05-.62,1.12,s*2.05+.62,1.72),110,8)
    for k,c in((-.27,(255,255,255)),(.27,(255,255,255))):
        a=P(s*2.05+k,1.42);e.ellipse([a[0]-66,a[1]-66,a[0]+66,a[1]+66],fill=c)
    rr(e,(s*2.05-.56,1.78,s*2.05+.56,1.85),10,(255,255,255))
# juntas e grade
rr(d,(-1.0,.35,1.0,1.55),60,(38,40,45))
for i in range(7): rr(d,(-.9,.45+i*.15,.9,.51+i*.15),8,(12,13,15))
for s in(-1,1): d.line([P(s*1.25,.1),P(s*1.25,1.9)],fill=(170,115,0),width=6)
rr(d,(-3.2,0,3.2,.28),0,(28,30,34))
col.save('front.png');em.save('front_e.png');ro.save('front_r.png')
# lateral: y 0..20 , z 0..6.4
W2=6000;H2=2048
def Q(y,z): return (y/20*W2,(1-z/6.4)*H2)
def R2(a,b,c,dd): p=Q(a,dd);q=Q(c,b);return[p[0],p[1],q[0],q[1]]
col=Image.new('RGB',(W2,H2),(205,210,216));em=Image.new('RGB',(W2,H2));ro=Image.new('L',(W2,H2),75)
d=ImageDraw.Draw(col);e=ImageDraw.Draw(em);r=ImageDraw.Draw(ro);random.seed(4)
d.rectangle(R2(0,0,20,.35),fill=(35,37,42));d.rectangle(R2(0,1.55,20,2.35),fill=Y);d.rectangle(R2(0,2.35,20,2.42),fill=(30,32,36))
def win(a,b,z0=2.75,z1=4.6):
    d.rounded_rectangle(R2(a,z0,b,z1),60,fill=(10,12,15));r.rounded_rectangle(R2(a,z0,b,z1),60,fill=8)
    e.rounded_rectangle(R2(a+.08,z0+.08,b-.08,z1-.08),50,fill=(255,236,196))
    y=a+.35
    while y<b-.3:
        p=Q(y,z0+.95+random.random()*.25);c=random.choice([(70,40,30),(30,45,80),(90,30,30),(35,60,45),(40,40,45)])
        e.ellipse([p[0]-52,p[1]-62,p[0]+52,p[1]+62],fill=random.choice([(120,75,50),(70,42,28),(160,110,80)]));e.rounded_rectangle([p[0]-88,p[1]+66,p[0]+88,Q(0,z0+.08)[1]],40,fill=c);y+=.55+random.random()*.35
y=2.3
while y<19:
    win(y,y+2.2);y+=2.4
    d.rounded_rectangle(R2(y,.5,y+1.7,5),40,fill=(225,228,232),outline=(40,42,46),width=14);win(y+.12,y+.8,2.4,4.6);win(y+.9,y+1.58,2.4,4.6);y+=1.9
for i in range(10): d.line([Q(i*2.1,5.2),Q(i*2.1+2,5.2)],fill=(120,125,130),width=6)
col.save('side.png');em.save('side_e.png');ro.save('side_r.png')
