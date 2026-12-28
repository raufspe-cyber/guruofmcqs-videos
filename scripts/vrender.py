import json,subprocess,os
exec(open('build.py').read().split("os.makedirs('slides'")[0])
def header(d,n,total=50):
    d.rectangle([0,0,W,92],fill=(8,12,30))
    d.text((48,22),'GURU OF MCQs',font=F(EN,46),fill=(255,196,46))
    d.text((520,34),(open('label.txt',encoding='utf-8').read().strip() if os.path.exists('label.txt') else 'English Vocabulary  |  Daily'),font=F(ENR,30),fill=(190,200,230))
    t=f'Q {n} / {total}'; f=F(EN,44); d.text((W-48-d.textlength(t,font=f),24),t,font=f,fill=(255,255,255))
    d.rectangle([0,92,int(W*n/total),100],fill=(255,196,46))
S=json.load(open('script.json'))
LET=['اے','بی','سی','ڈی']
THINK=3; HOLD=0.6
f70=ImageFont.truetype(EN,70)
def run(c): subprocess.run(c,check=True,capture_output=True)
for d_ in ('sv','cdv','segv'): os.makedirs(d_,exist_ok=True)
def ts(x):
    h=int(x//3600);m=int(x%3600//60);s=x%60
    return f"{h:02d}:{m:02d}:{int(s):02d},{int((s-int(s))*1000):03d}"
srt=[];t=0.0
for i,s in enumerate(S,1):
    n=s['n']; s=dict(s); s['at']=f"درست جواب، آپشن {LET[s['k']]}"
    slide(s,False,f'sv/q{n}.png'); slide(s,True,f'sv/a{n}.png')
    for k in range(THINK,0,-1):
        im=Image.open(f'sv/q{n}.png').convert('RGB'); dr=ImageDraw.Draw(im)
        dr.ellipse([960-52,745-52,960+52,745+52],fill=(255,196,46),outline=(255,255,255),width=5)
        dr.text((960,745),str(k),font=f70,fill=(10,18,48),anchor='mm'); im.save(f'cdv/{n}_{k}.png')
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'aud/{i:02d}.wav']))
    dq=d+0.4
    da=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'ans/{i:02d}.wav']))
    HOLD=da+0.7
    run(['ffmpeg','-y','-i',f'aud/{i:02d}.wav','-f','lavfi','-t',str(THINK),'-i','anullsrc=r=24000:cl=mono','-i',f'ans/{i:02d}.wav','-filter_complex','[0:a]aresample=24000,apad=pad_dur=0.4[a];[2:a]aresample=24000,apad=pad_dur=0.7[c];[a][1:a][c]concat=n=3:v=0:a=1[o]','-map','[o]',f'segv/{n}.wav'])
    L=[(f'sv/q{n}.png',dq)]+[(f'cdv/{n}_{k}.png',1) for k in range(THINK,0,-1)]+[(f'sv/a{n}.png',HOLD),(f'sv/a{n}.png',0.04)]
    with open(f'segv/{n}.txt','w') as fh:
        for p,du in L: fh.write(f"file '../{p}'\nduration {du}\n")
    run(['ffmpeg','-y','-f','concat','-safe','0','-i',f'segv/{n}.txt','-i',f'segv/{n}.wav','-vf','fps=15,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','23','-c:a','aac','-b:a','128k','-shortest',f'segv/{n}.mp4'])
    tot=dq+THINK+HOLD
    srt.append((t,t+dq,s['full']))
    srt.append((t+dq+THINK,t+tot,s['at']+'\n'+s['ans']))
    t+=tot
with open('listv.txt','w') as fh:
    for s in S: fh.write(f"file 'segv/{s['n']}.mp4'\n")
run(['ffmpeg','-y','-f','concat','-safe','0','-i','listv.txt','-c','copy','video.mp4'])
with open('video_Urdu.srt','w',encoding='utf-8') as fh:
    for i,(a,b,x) in enumerate(srt,1): fh.write(f"{i}\n{ts(a)} --> {ts(b)}\n{x}\n\n")
print('done',t)
