# provisional timings so the shots can be framed before the real voice exists
import re,json
s=re.sub(r'\[.*?\]','',open('/home/claude/kx7-studio/relais/town/2026-12-23-lake/texte.txt').read());t=.1;o=[]
for w in s.split():
    d=.13+.045*len(re.sub(r'\W','',w));o.append(dict(text=w,start=round(t,3),end=round(t+d,3)));t+=d+.03+(.42 if w[-1] in '.!?' or w.endswith('."') or w.endswith('?"') else .16 if w[-1]==',' else 0)+(.3 if w.endswith('...') else 0)
json.dump(o,open('w2.json','w'));print(t,len(o))
