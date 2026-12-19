from PIL import Image,ImageDraw,ImageFont
W,H=1280,720
def F(p,s): return ImageFont.truetype(p,s,layout_engine=ImageFont.Layout.RAQM)
EN='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; UR='fonts/NotoNastaliqUrdu-Regular.ttf'
im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
for y in range(H):
    t=y/H; d.line([(0,y),(W,y)],fill=(int(8+20*t),int(14+30*t),int(60+70*t)))
d.rectangle([0,0,26,H],fill=(255,196,46))
d.text((70,50),'GURU OF MCQs',font=F(EN,58),fill=(255,196,46))
d.text((70,150),'ENGLISH',font=F(EN,130),fill=(255,255,255))
d.text((70,300),'VOCAB',font=F(EN,130),fill=(255,255,255))
d.rounded_rectangle([70,500,700,610],radius=24,fill=(255,196,46))
d.text((385,555),'50 MCQs',font=F(EN,62),fill=(10,18,48),anchor='mm')
fu=F(UR,70); t='انگلش ورڈز'
w=d.textlength(t,font=fu,direction='rtl')
d.text((W-60-w,40),t,font=fu,fill=(255,255,255),direction='rtl',language='ur')
t2='اردو آواز کے ساتھ'; fu2=F(UR,60); w2=d.textlength(t2,font=fu2,direction='rtl')
d.rounded_rectangle([W-80-w2-30,540,W-50,670],radius=24,fill=(22,120,70))
d.text((W-65-w2,520),t2,font=fu2,fill=(255,255,255),direction='rtl',language='ur')
d.text((1100,400),'?',font=F(EN,300),fill=(255,196,46),anchor='mm')
im.save('thumb.png')
