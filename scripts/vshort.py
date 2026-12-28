# Vertical (1080x1920) YouTube Short renderer. Input: script.json (same format as mkc.py output, any number of items, use 4), aud/NN.wav, ans/NN.wav
# Output: video.mp4 (1080x1920) + video_Urdu.srt. usage: python3 vshort.py
import json,subprocess,os
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920
EN='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; ENR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; UR='fonts/NotoNastaliqUrdu-Regular.ttf'
def F(p,s): return ImageFont.truetype(p,s,layout_engine=ImageFont.Layout.RAQM)
S=json.load(open('script.json')); N=len(S); LET=['اے','بی','سی','ڈی']; THINK=2
def wrap(d,text,font,maxw,rtl=False):
    lines=[];cur=''
    for w in text.split(' '):
        t=(cur+' '+w).strip()
        if d.textlength(t,font=font,direction='rtl' if rtl else None)<=maxw: cur=t
        else: lines.append(cur);cur=w
    if cur: lines.append(cur)
    return lines
def slide(s,reveal,path,count=None):
    im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; d.line([(0,y),(W,y)],fill=(int(10+14*t),int(18+22*t),int(48+40*t)))
    d.rectangle([0,0,W,150],fill=(8,12,30)); d.text((40,28),'GURU OF MCQs',font=F(EN,54),fill=(255,196,46))
    d.text((40,96),'Current Affairs Quiz',font=F(ENR,32),fill=(190,200,230))
    t=f"Q {s['n']} / {N}"; f=F(EN,54); d.text((W-40-d.textlength(t,font=f),44),t,font=f,fill=(255,255,255))
    d.rectangle([0,150,int(W*s['n']/N),160],fill=(255,196,46))
    fq=F(EN,52); ls=wrap(d,s['en'],fq,W-100)
    if len(ls)>6: fq=F(EN,44); ls=wrap(d,s['en'],fq,W-100)
    y=210
    for l in ls: d.text((50,y),l,font=fq,fill=(255,255,255)); y+=int(fq.size*1.3)
    y0=max(y+30,620); bh=150; fo=F(ENR,42)
    for k,o in enumerate(s['opts']):
        yy=y0+k*(bh+24); ok=(k==s['k'])
        if reveal: fill=(22,120,70) if ok else (30,38,70); outl=(90,230,150) if ok else (60,70,110)
        else: fill=(30,44,92); outl=(90,110,180)
        d.rounded_rectangle([50,yy,W-50,yy+bh],radius=24,fill=fill,outline=outl,width=4)
        d.ellipse([75,yy+bh//2-40,155,yy+bh//2+40],fill=(255,196,46) if (not reveal or ok) else (90,100,140))
        d.text((115,yy+bh//2),'ABCD'[k],font=F(EN,44),fill=(10,18,48),anchor='mm')
        ol=wrap(d,o,fo,W-300)[:2]; ty=yy+bh//2-len(ol)*27
        for l in ol: d.text((190,ty),l,font=fo,fill=(255,255,255)); ty+=54
    cap=(f"درست جواب، آپشن {LET[s['k']]}" if reveal else s['uq']); fu=F(UR,42)
    cy=H-420; d.rounded_rectangle([40,cy,W-40,H-40],radius=28,fill=(6,10,26),outline=(255,196,46),width=3)
    ls=wrap(d,cap,fu,W-140,rtl=True)
    if len(ls)>4: fu=F(UR,36); ls=wrap(d,cap,fu,W-140,rtl=True)
    lh=int(fu.size*1.95); ty=cy+(380-lh*len(ls))//2
    for l in ls:
        w=d.textlength(l,font=fu,direction='rtl'); d.text((W-70-w,ty),l,font=fu,fill=(255,255,255),direction='rtl',language='ur'); ty+=lh
    if count is not None:
        cx,cyy=W//2,cy-60; d.ellipse([cx-48,cyy-48,cx+48,cyy+48],fill=(255,196,46),outline=(255,255,255),width=5)
        d.text((cx,cyy),str(count),font=F(EN,64),fill=(10,18,48),anchor='mm')
    im.save(path)
def run(c): subprocess.run(c,check=True,capture_output=True)
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
for d_ in ('sv','cdv','segv'): os.makedirs(d_,exist_ok=True)
def ts(x):
    h=int(x//3600);m=int(x%3600//60);s=x%60
    return f"{h:02d}:{m:02d}:{int(s):02d},{int((s-int(s))*1000):03d}"
srt=[];t=0.0
for i,s in enumerate(S,1):
    n=s['n']; slide(s,False,f'sv/q{n}.png'); slide(s,True,f'sv/a{n}.png')
    for k in range(THINK,0,-1): slide(s,False,f'cdv/{n}_{k}.png',count=k)
    dq=dur(f'aud/{i:02d}.wav')+0.4; HOLD=dur(f'ans/{i:02d}.wav')+0.9
    run(['ffmpeg','-y','-i',f'aud/{i:02d}.wav','-f','lavfi','-t',str(THINK),'-i','anullsrc=r=24000:cl=mono','-i',f'ans/{i:02d}.wav','-filter_complex','[0:a]aresample=24000,apad=pad_dur=0.4[a];[2:a]aresample=24000,apad=pad_dur=0.9[c];[a][1:a][c]concat=n=3:v=0:a=1[o]','-map','[o]',f'segv/{n}.wav'])
    L=[(f'sv/q{n}.png',dq)]+[(f'cdv/{n}_{k}.png',1) for k in range(THINK,0,-1)]+[(f'sv/a{n}.png',HOLD),(f'sv/a{n}.png',0.04)]
    with open(f'segv/{n}.txt','w') as fh:
        for p,du in L: fh.write(f"file '../{p}'\nduration {du}\n")
    run(['ffmpeg','-y','-f','concat','-safe','0','-i',f'segv/{n}.txt','-i',f'segv/{n}.wav','-vf','fps=15,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','23','-c:a','aac','-b:a','128k','-shortest',f'segv/{n}.mp4'])
    tot=dq+THINK+HOLD
    srt.append((t,t+dq,s['full'])); srt.append((t+dq+THINK,t+tot,f"درست جواب، آپشن {LET[s['k']]}\n"+s['ans'])); t+=tot
with open('listv.txt','w') as fh:
    for s in S: fh.write(f"file 'segv/{s['n']}.mp4'\n")
run(['ffmpeg','-y','-f','concat','-safe','0','-i','listv.txt','-c','copy','video.mp4'])
with open('video_Urdu.srt','w',encoding='utf-8') as fh:
    for i,(a,b,x) in enumerate(srt,1): fh.write(f"{i}\n{ts(a)} --> {ts(b)}\n{x}\n\n")
print('done',t)
