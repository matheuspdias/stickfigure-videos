import sys
from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter
import numpy as np
S=800
def grad(a,b):
    y,x=np.mgrid[0:S,0:S];d=np.clip(np.hypot(x-S/2,y-S*.45)/(S*.62),0,1)[...,None];return Image.fromarray((np.array(a)*(1-d)+np.array(b)*d).astype('uint8')).convert('RGBA')
G={'A':((60,170,225),(12,84,150)),'B':((60,170,225),(12,84,150)),'C':((60,175,228),(10,80,148))}
ics=[]
for o in 'ABC':
    im=Image.open(f'ic{o}.png').convert('RGBA').resize((S,S),Image.LANCZOS);al=im.split()[3];c=ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(1.25)).enhance(1.1);c.putalpha(al);b=grad(*G[o])
    sh=Image.new('RGBA',(S,S),(0,0,0,0));sh.putalpha(al.filter(ImageFilter.GaussianBlur(18)).point(lambda v:int(v*.45)));b.alpha_composite(sh,(0,0));b.alpha_composite(c);b.convert('RGB').save(f'Foto {o}.jpg',quality=95);ics.append(b.convert('RGB'))
F=lambda s:(lambda f:(f.set_variation_by_axes([700]),f)[1])(ImageFont.truetype('/home/claude/rev/test/reverse-engineer-video/work/itaipu/src/fonts/Montserrat.ttf',s))
W=Image.new('RGB',(1800,1020),'white');d=ImageDraw.Draw(W);d.rectangle((0,800,1800,1020),fill=(15,15,15))
def circ(im,s):
    m=Image.new('L',(s*4,s*4));ImageDraw.Draw(m).ellipse((0,0,s*4-1,s*4-1),fill=255);return im.resize((s,s),Image.LANCZOS),m.resize((s,s),Image.LANCZOS)
for i,(o,im) in enumerate(zip('ABC',ics)):
    x=i*600;a,m=circ(im,500);W.paste(a,(x+50,80),m);d.text((x+300,40),f'Opção {o}',font=F(36),fill=(20,20,20),anchor='mm')
    for y,c in((690,(20,20,20)),(905,(240,240,240))):
        a,m=circ(im,96);W.paste(a,(x+60,y-48),m);a,m=circ(im,48);W.paste(a,(x+190,y-24),m);d.text((x+255,y),'Chão Aberto',font=F(30),fill=c,anchor='lm')
W.save('Opcoes de foto.jpg',quality=93)
