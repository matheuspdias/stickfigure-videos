from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter
import numpy as np,math
W,H=2560,1440
y=np.linspace(0,1,H)[:,None,None];k=np.clip(y/.56,0,1);b=Image.fromarray((np.broadcast_to(np.array((16,98,178))*(1-k)+np.array((120,205,240))*k,(H,W,3))).astype('uint8')).convert('RGBA')
d=ImageDraw.Draw(b,'RGBA')
for base,a,c in((735,60,(92,178,214,255)),(770,42,(70,158,178,255))): d.polygon([(0,H)]+[(x,base-a*(math.sin(x/210+a)+.5*math.sin(x/90+a*2)+.6)) for x in range(0,W+8,8)]+[(W,H)],fill=c)
cl=Image.new('RGBA',(W,H),(255,255,255,0));q=ImageDraw.Draw(cl)
for x,yy,s in((300,250,1.5),(1150,180,1.8),(2050,290,1.6),(700,420,1),(1700,430,1.1),(2380,480,.9)):
    for dx,dy,r in((-90,10,45),(-40,-18,60),(25,-28,68),(85,0,50)): q.ellipse((x+(dx-r)*s,yy+(dy-r*.72)*s,x+(dx+r)*s,yy+(dy+r*.72)*s),fill=(255,255,255,235))
b.alpha_composite(cl.filter(ImageFilter.GaussianBlur(7)))
im=Image.open('ban.png').convert('RGBA').resize((W,H),Image.LANCZOS);al=im.split()[3];c=ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(1.25)).enhance(1.1);c.putalpha(al);b.alpha_composite(c);b=b.convert('RGB')
def F(s,w=900): f=ImageFont.truetype('/home/claude/rev/test/reverse-engineer-video/work/itaipu/src/fonts/Montserrat.ttf',s);f.set_variation_by_axes([w]);return f
def T(t,y,s,c,st,w=900):
    sh=Image.new('L',(W,H));ImageDraw.Draw(sh).text(((W/2+12),y+6),t,font=F(s,w),fill=255,anchor='mm',stroke_width=st+4,stroke_fill=255);b.paste((6,20,40),(0,0),sh.filter(ImageFilter.GaussianBlur(9)).point(lambda v:int(v*.5)));ImageDraw.Draw(b).text(((W/2+12),y),t,font=F(s,w),fill=c,anchor='mm',stroke_width=st,stroke_fill=(10,18,32))
T('CHÃO ABERTO',610,112,'#FFC814',9);T('Engenharia desvendada em 3D',702,42,'#FFFFFF',6,800)
b.save('Banner novo.jpg',quality=93)
g=Image.new('RGB',(1600,1000),'white');g.paste(b.crop((0,508,2560,931)).resize((1600,264)),(0,10));m=b.crop((507,508,2053,931));g.paste(m.resize((1100,301)),(250,290));g.paste(b.resize((650,366)),(475,610));g.save('ban_ver.jpg')
