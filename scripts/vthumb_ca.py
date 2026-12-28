# usage: python3 vthumb_ca.py "December 2026"   -> thumb.jpg (1280x720) for long current-affairs video
import sys
from PIL import Image,ImageDraw,ImageFont
W,H=1280,720
def F(p,s): return ImageFont.truetype(p,s,layout_engine=ImageFont.Layout.RAQM)
EN='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; UR='fonts/NotoNastaliqUrdu-Regular.ttf'
mon=sys.argv[1] if len(sys.argv)>1 else ''
im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
for y in range(H):
    t=y/H; d.line([(0,y),(W,y)],fill=(int(8+20*t),int(14+30*t),int(60+70*t)))
d.rectangle([0,0,26,H],fill=(255,196,46))
d.text((70,50),'GURU OF MCQs',font=F(EN,58),fill=(255,196,46))
d.text((70,140),'CURRENT',font=F(EN,125),fill=(255,255,255))
d.text((70,280),'AFFAIRS',font=F(EN,125),fill=(255,255,255))
d.text((70,430),'PAKISTAN & WORLD',font=F(EN,52),fill=(255,196,46))
d.rounded_rectangle([70,520,700,630],radius=24,fill=(255,196,46))
d.text((385,575),'50 MCQs',font=F(EN,62),fill=(10,18,48),anchor='mm')
fu=F(UR,80); t='کرنٹ افیئرز'; w=d.textlength(t,font=fu,direction='rtl')
d.text((W-60-w,40),t,font=fu,fill=(255,255,255),direction='rtl',language='ur')
d.text((W-60,285),mon,font=F(EN,44),fill=(190,200,230),anchor='ra')
t2='اردو آواز کے ساتھ'; fu2=F(UR,60); w2=d.textlength(t2,font=fu2,direction='rtl')
d.rounded_rectangle([W-80-w2-30,540,W-50,670],radius=24,fill=(22,120,70))
d.text((W-65-w2,520),t2,font=fu2,fill=(255,255,255),direction='rtl',language='ur')
im.convert('RGB').save('thumb.jpg',quality=88)
