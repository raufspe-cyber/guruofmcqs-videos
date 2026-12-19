import subprocess,re,json,glob,sys
def sil(f):
    o=subprocess.run(['ffmpeg','-i',f,'-af','silencedetect=noise=-38dB:d=0.18','-f','null','-'],capture_output=True,text=True).stderr
    r=[];st=None
    for l in o.split('\n'):
        m=re.search(r'silence_start: ([\d.]+)',l)
        if m:st=float(m.group(1))
        m=re.search(r'silence_end: ([\d.]+) \| silence_duration: ([\d.]+)',l)
        if m and float(m.group(2))>=0.85:r.append((st,float(m.group(1))))
    return r
def dur(f):return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
def split(blob,first,n,out,mode):
    f=glob.glob('/tmp/claude-tool-results/*/mcp-Speko-blob-'+blob+'.wav')[0]; s=sil(f); T=dur(f)
    if mode=='q': cuts=[(s[2*i+1][0]+s[2*i+1][1])/2 for i in range(n-1)]
    else: cuts=[(a+b)/2 for a,b in s[:n-1]]
    print(blob[-8:],mode,'sil',len(s))
    pts=[0]+cuts+[T]
    for i in range(n):
        subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-ss',str(pts[i]),'-to',str(pts[i+1]),'-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse',f'{out}/{first+i:02d}.wav'],check=True)
if __name__=='__main__':
    Q=open('qblobs.txt').read().split()
    A=open('ablobs.txt').read().split()
    for b in range(5):
        split(Q[b],b*10+1,10,'aud','q'); split(A[b],b*10+1,10,'ans','a')
    t=json.load(open('tts.json'))
    for i in range(50):
        for k,d in ((0,'aud'),(1,'ans')):
            x=dur(f'{d}/{i+1:02d}.wav'); c=len(t[i][k]); r=x/c
            if not .05<r<.13: print('CHECK',d,i+1,round(x,2),c,round(r,3))
    print('done')
