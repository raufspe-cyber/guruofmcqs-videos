import json,sys
U="ایک دو تین چار پانچ چھ سات آٹھ نو دس گیارہ بارہ تیرہ چودہ پندرہ سولہ سترہ اٹھارہ انیس بیس اکیس بائیس تئیس چوبیس پچیس چھبیس ستائیس اٹھائیس انتیس تیس اکتیس بتیس تینتیس چونتیس پینتیس چھتیس سینتیس اڑتیس انتالیس چالیس اکتالیس بیالیس تینتالیس چوالیس پینتالیس چھیالیس سینتالیس اڑتالیس انچاس پچاس".split()
LET=['اے','بی','سی','ڈی']
raw=open(sys.argv[1],encoding='utf-8').read().strip().split('\n')   # T|word_or_phrase|opt/opt/opt/opt|L
out=[]
CAP={'S':'اس لفظ کا ہم معنی کون سا ہے؟','A':'اس لفظ کا متضاد، یعنی الٹ معنی، کون سا ہے؟','P':'اس فریزل ورب کا مطلب کیا ہے؟'}
for n,l in enumerate(raw,1):
    t,w,o,a=l.split('|'); opts=o.split('/'); k='ABCD'.index(a); ans=opts[k]
    if t=='S': en=f'Synonym of “{w}”'; spoken=f'لفظ {w} کا ہم معنی کون سا ہے؟'
    elif t=='A': en=f'Antonym (opposite) of “{w}”'; spoken=f'لفظ {w} کا متضاد کون سا ہے؟'
    else: en=f'Phrasal verb “{w}” means:'; spoken=f'فریزل ورب {w} کا مطلب کیا ہے؟'
    out.append(dict(n=n,en=en,opts=opts,k=k,uq=CAP[t],ans=ans,full=f"سوال نمبر {U[n-1]}۔ {spoken}"))
json.dump(out,open('script.json','w'),ensure_ascii=False,indent=1)
json.dump([[o['full'],f"درست جواب، آپشن {LET[o['k']]}، {o['ans']}"] for o in out],open('tts.json','w'),ensure_ascii=False)
print(len(out)); print(out[0]['full'],'|',out[-1]['full'])
