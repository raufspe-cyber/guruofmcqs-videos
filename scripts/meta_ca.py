# usage: python3 meta_ca.py video.srt DAY "December 2026"  -> meta.json (long current-affairs video)
import sys,json
srt=open(sys.argv[1],encoding='utf-8').read().strip().split('\n\n'); day=sys.argv[2]; mon=sys.argv[3]
def t(i):
    h,m,s=srt[i].split('\n')[1].split(' --> ')[0].replace(',','.').split(':'); x=int(h)*3600+int(m)*60+float(s); return f"{int(x//60)}:{int(x%60):02d}"
n=len(srt)//2
ch="\n".join(f"{t(2*k)} MCQs {k+1}-{k+10}" for k in range(0,n,10))
title=f"Current Affairs MCQs {mon} | Pakistan and World | Urdu Voice | GURU OF MCQs"
desc=f"""Current Affairs MCQs ({n} questions) with Urdu voice: Pakistan and International news of {mon}. Useful for PPSC, FPSC, SPSC, NTS, CSS and other one-paper exams.
Urdu voice reads each question. Think of the answer during the 3-second countdown, then the correct answer turns green and is read out.

Chapters:
{ch}

More current affairs MCQs: https://guruofmcqs.com/current-affairs-mcqs/
Write your score in the comments and subscribe to GURU OF MCQS.

#CurrentAffairs #PakistanCurrentAffairs #MCQs #FPSC #PPSC #NTS #CSS #GuruOfMCQs"""
tags=["current affairs MCQs","Pakistan current affairs","international current affairs","current affairs 2026","FPSC current affairs","PPSC current affairs","NTS current affairs","CSS current affairs","Urdu current affairs MCQs","GURU OF MCQs"]
json.dump(dict(title=title,description=desc,tags=tags),open('meta.json','w'),ensure_ascii=False,indent=1)
print(title)
