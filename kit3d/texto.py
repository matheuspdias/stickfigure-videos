import sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance,ImageChops
import numpy as np
src,out=sys.argv[1:3];linhas=[l.split('|') for l in sys.argv[3].split('/')];x,y,s=map(int,sys.argv[4:7])
im=Image.open(src).convert('RGB').resize((1920,1080),Image.LANCZOS)
# brilho dos pontos claros, contraste e cor
a=np.asarray(im).astype(float);m=np.clip((a.min(2)-242)/13,0,1)[...,None]*a;g=Image.fromarray(m.astype('uint8')).filter(ImageFilter.GaussianBlur(26));im=ImageChops.screen(im,ImageEnhance.Brightness(g).enhance(1.3))
im=ImageEnhance.Color(im).enhance(1.28);im=ImageEnhance.Contrast(im).enhance(1.14);im=im.filter(ImageFilter.UnsharpMask(2,70,2))
F=ImageFont.truetype('/home/claude/rev/test/reverse-engineer-video/work/itaipu/src/fonts/Montserrat.ttf',s);F.set_variation_by_axes([900])
sh=Image.new('L',im.size);ds=ImageDraw.Draw(sh);yy=y
for t,c in linhas: ds.text((x+6,yy+12),t,font=F,fill=255,stroke_width=16,stroke_fill=255);yy+=int(s*.98)
im.paste((0,0,0),(0,0),sh.filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.85)));d=ImageDraw.Draw(im);yy=y
for t,c in linhas: d.text((x,yy),t,font=F,fill=c,stroke_width=9,stroke_fill=(8,8,10));yy+=int(s*.98)
im.resize((1280,720),Image.LANCZOS).save(out,quality=93)
