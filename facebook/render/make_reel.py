# Run from a work folder holding a copy of scripts/ plus script.json (from mkc.py).
# usage: python3 make_reel.py QBLOB ABLOB "General Knowledge Quiz" /path/to/channels.json  -> reel.mp4
import os,sys,json
QB,AB,TITLE,CH=sys.argv[1:5]
exec(open('vsplit.py').read().split("if __name__")[0])
os.makedirs('aud',exist_ok=True); os.makedirs('ans',exist_ok=True)
N=len(json.load(open('script.json')))
split(QB,1,N,'aud','q'); split(AB,1,N,'ans','a')
C=json.load(open(CH))
src=open('vshort.py').read().replace('THINK=2','THINK=3').replace('fps=15,','fps=30,')
src=src.replace("'Current Affairs Quiz'",repr(TITLE))
src=src.replace("    if count is not None:","    d.text((W//2,H-450),"+repr(C['website'])+",font=F(EN,40),fill=(255,196,46),anchor='mm')\n    if count is not None:")
src=src.replace("cx,cyy=W//2,cy-60","cx,cyy=W-110,cy-30")
exec(src)
im=Image.new('RGB',(W,H),(12,20,52)); d=ImageDraw.Draw(im)
rows=[('GURU OF MCQs',480,100,(255,196,46)),('How many did you get right?',660,54,(255,255,255)),('Write your score in the comments',750,42,(190,200,230)),
      ('Website',950,38,(190,200,230)),(C['website'],1015,64,(255,196,46)),('YouTube',1150,38,(190,200,230)),(C['youtube'],1215,60,(255,255,255))]
if C.get('tiktok'): rows+=[('TikTok',1350,38,(190,200,230)),(C['tiktok'],1415,60,(255,255,255))]
for text,y,sz,col in rows: d.text((W//2,y),text,font=F(EN,sz),fill=col,anchor='mm')
im.save('end.png')
run(['ffmpeg','-y','-loop','1','-t','4','-i','end.png','-f','lavfi','-t','4','-i','anullsrc=r=24000:cl=mono','-vf','fps=30,format=yuv420p','-c:v','libx264','-crf','23','-c:a','aac','-b:a','128k','-shortest','end.mp4'])
run(['ffmpeg','-y','-i','video.mp4','-i','end.mp4','-filter_complex','[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]','-map','[v]','-map','[a]','-r','30','-c:v','libx264','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-ar','44100','-movflags','+faststart','reel.mp4'])
# Owner's talking intro (he approved daily use on 2 Jan 2027). Skipped if the reel would reach Facebook's 90 s limit.
INTRO=os.path.join(os.path.dirname(os.path.abspath(CH)),'intro','intro.mp4')
if os.path.exists(INTRO) and dur(INTRO)+dur('reel.mp4')<89:
    os.replace('reel.mp4','quiz.mp4')
    v='scale=1080:1920,fps=30,format=yuv420p,setsar=1'; a='aformat=sample_rates=44100:channel_layouts=mono'
    run(['ffmpeg','-y','-i',INTRO,'-i','quiz.mp4','-filter_complex',f'[0:v]{v}[v0];[1:v]{v}[v1];[0:a]{a}[a0];[1:a]{a}[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]','-map','[v]','-map','[a]','-c:v','libx264','-crf','21','-c:a','aac','-b:a','128k','-movflags','+faststart','reel.mp4'])
    print('intro added')
else: print('intro NOT added')
print('reel.mp4',dur('reel.mp4'))
