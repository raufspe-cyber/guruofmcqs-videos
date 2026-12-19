import re,sys,json
# usage: python3 meta.py video.srt DAY "Topic line"
srt=open(sys.argv[1],encoding='utf-8').read().strip().split('\n\n'); day=sys.argv[2]; topics=sys.argv[3]
def t(i):
    h,m,s=srt[i].split('\n')[1].split(' --> ')[0].replace(',','.').split(':'); x=int(h)*3600+int(m)*60+float(s); return f"{int(x//60)}:{int(x%60):02d}"
n=len(srt)//2
ch="\n".join(f"{t(2*k)} MCQs {k+1}-{k+10}" for k in range(0,n,10))
title=f"English Vocabulary MCQs Day {day} | {topics} | Urdu Voice | GURU OF MCQs"
if len(title)>100: title=f"English Vocabulary MCQs Day {day} | Urdu Voice | FPSC PPSC NTS | GURU OF MCQs"
desc=f"""English Vocabulary MCQs Day {day} ({n} MCQs) with Urdu voice: {topics}. Useful for PPSC, FPSC, SPSC, NTS, CSS and other one-paper exams.
Urdu voice reads each question. Think of the answer during the 3-second countdown, then the correct answer turns green and is read out.

Chapters:
{ch}

More English vocabulary MCQs: https://guruofmcqs.com/english-vocabulary-mcqs/
Write your score in the comments and subscribe to GURU OF MCQS.

#EnglishVocabulary #MCQs #FPSC #PPSC #NTS #CSS #GuruOfMCQs"""
tags=["English vocabulary MCQs","synonyms and antonyms","phrasal verbs","FPSC English MCQs","PPSC English MCQs","NTS English MCQs","CSS English","one paper MCQs","Urdu English MCQs","GURU OF MCQs"]
json.dump(dict(title=title,description=desc,tags=tags),open('meta.json','w'),ensure_ascii=False,indent=1)
print(title);print(desc)
