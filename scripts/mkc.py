# Current-affairs builder: python3 mkc.py items_ca.txt urdu_ca.txt   (item = question~A~B~C~D~L ; urdu line = spoken Urdu question)
import json,sys
U="ایک دو تین چار پانچ چھ سات آٹھ نو دس گیارہ بارہ تیرہ چودہ پندرہ سولہ سترہ اٹھارہ انیس بیس اکیس بائیس تئیس چوبیس پچیس چھبیس ستائیس اٹھائیس انتیس تیس اکتیس بتیس تینتیس چونتیس پینتیس چھتیس سینتیس اڑتیس انتالیس چالیس اکتالیس بیالیس تینتالیس چوالیس پینتالیس چھیالیس سینتالیس اڑتالیس انچاس پچاس".split()
LET=['اے','بی','سی','ڈی']
it=[l for l in open(sys.argv[1],encoding='utf-8').read().split('\n') if l.strip()]
ur=[l.strip() for l in open(sys.argv[2],encoding='utf-8').read().split('\n') if l.strip()]
assert len(it)==len(ur)>0 and (len(it)==50 or len(it)<=10),(len(it),len(ur))
out=[]
for n,(l,u) in enumerate(zip(it,ur),1):
    p=l.split('~'); q,opts,a=p[0],p[1:5],p[5]; k='ABCD'.index(a); ans=opts[k]
    out.append(dict(n=n,en=q,opts=opts,k=k,uq=u,ans=ans,full=f"سوال نمبر {U[n-1]}۔ {u}"))
json.dump(out,open('script.json','w'),ensure_ascii=False,indent=1)
json.dump([[o['full'],f"درست جواب، آپشن {LET[o['k']]}، {o['ans']}"] for o in out],open('tts.json','w'),ensure_ascii=False)
print(len(out))
