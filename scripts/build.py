import json,subprocess,os,textwrap
from PIL import Image,ImageDraw,ImageFont
W,H=1920,1080
S=json.load(open('v1_script.json')); SP=json.load(open('splits.json'))
EN='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; ENR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
UR='fonts/NotoNastaliqUrdu-Regular.ttf'
def F(p,s): return ImageFont.truetype(p,s,layout_engine=ImageFont.Layout.RAQM)
def bg():
    im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; d.line([(0,y),(W,y)],fill=(int(10+14*t),int(18+22*t),int(48+40*t)))
    return im
def wrap(d,text,font,maxw,rtl=False):
    words=text.split(' '); lines=[];cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textlength(t,font=font,direction='rtl' if rtl else None)<=maxw: cur=t
        else: lines.append(cur);cur=w
    if cur: lines.append(cur)
    return lines
def header(d,n,total=50):
    d.rectangle([0,0,W,92],fill=(8,12,30))
    d.text((48,22),'GURU OF MCQs',font=F(EN,46),fill=(255,196,46))
    d.text((520,34),'Current Affairs  |  December 2026',font=F(ENR,30),fill=(190,200,230))
    t=f'Q {n} / {total}'; f=F(EN,44); d.text((W-48-d.textlength(t,font=f),24),t,font=f,fill=(255,255,255))
    d.rectangle([0,92,int(W*n/total),100],fill=(255,196,46))
def slide(s,reveal,path):
    im=bg(); d=ImageDraw.Draw(im); header(d,s['n'])
    fq=F(EN,50); lines=wrap(d,s['en'],fq,W-160)
    if len(lines)>3: fq=F(EN,42); lines=wrap(d,s['en'],fq,W-160)
    y=130
    for l in lines: d.text((80,y),l,font=fq,fill=(255,255,255)); y+=int(fq.size*1.3)
    y0=max(y+24,380); bw=(W-160-40)//2; bh=130; fo=F(ENR,38)
    for k,o in enumerate(s['opts']):
        x=80+(k%2)*(bw+40); yy=y0+(k//2)*(bh+28)
        ok=(k==s['k']); 
        if reveal: fill=(22,120,70) if ok else (30,38,70); outl=(90,230,150) if ok else (60,70,110)
        else: fill=(30,44,92); outl=(90,110,180)
        d.rounded_rectangle([x,yy,x+bw,yy+bh],radius=22,fill=fill,outline=outl,width=4)
        d.ellipse([x+18,yy+bh//2-34,x+86,yy+bh//2+34],fill=(255,196,46) if (not reveal or ok) else (90,100,140))
        d.text((x+52,yy+bh//2),'ABCD'[k],font=F(EN,40),fill=(10,18,48),anchor='mm')
        ol=wrap(d,o,fo,bw-140)[:2]; ty=yy+bh//2-(len(ol)*26)
        for l in ol: d.text((x+108,ty),l,font=fo,fill=(255,255,255)); ty+=52
    # urdu caption
    cap=(s['at'] if reveal else s['uq']); fu=F(UR,40)
    d.rounded_rectangle([60,H-250,W-60,H-30],radius=26,fill=(6,10,26),outline=(255,196,46),width=3)
    ls=wrap(d,cap,fu,W-220,rtl=True)
    if len(ls)>3: fu=F(UR,34); ls=wrap(d,cap,fu,W-220,rtl=True)
    lh=int(fu.size*1.95); ty=H-250+(220-lh*len(ls))//2
    for l in ls:
        w=d.textlength(l,font=fu,direction='rtl'); d.text((W-110-w+ (W-220-w)*0 ,ty),l,font=fu,fill=(255,255,255),direction='rtl',language='ur'); ty+=lh
    im.save(path)
os.makedirs('slides',exist_ok=True)
for s in S:
    slide(s,False,f"slides/q{s['n']:02d}.png"); slide(s,True,f"slides/a{s['n']:02d}.png")
print('slides ok')
