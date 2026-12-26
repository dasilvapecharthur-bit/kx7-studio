# the edited voice line : silences shortened, no word changed
import json,os
W={k:json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'mots',f'{k}_w.json'))) for k in('max_b','sam_a','sam_b','mom_a','mayor_a')}
M=W['max_b'];S=[];c=[]
for w in M:
    c.append(w)
    if w['text'][-1] in '.!?' and not w['text'].endswith('...'):S.append(c);c=[]
# sentences of Max, by index ; then the order of the film with the gap BEFORE each one
if __name__=='__main__':
    for i,s in enumerate(S):print(i,'%.2f'%(s[-1]['end']-s[0]['start']),' '.join(w['text'] for w in s))
SAM=W['sam_a'];MOM=W['mom_a'];MAY=W['mayor_a']
ORD=[(0,.25),(1,.18),(2,.30),(3,.14),(4,.28),(5,.12),(6,.14),(7,.30),(8,.14),(9,.12),(10,.30),(11,.16),(12,.30),(13,.18),(14,.18),(15,.30),('mayor',MAY[:4],.25),('mayor',MAY[4:9],.20),('mayor',MAY[9:],.18),(16,.28),('sam',SAM[:5],.12),('sam',SAM[5:8],.12),(17,.20),(18,.14),(19,.28),(20,.75),(21,.16),(22,.16),(23,.30),(24,.20),(25,.22),(26,.18),(27,.24),(28,.18),(29,.20),(30,.32),(31,.18),(32,.24),(33,.34),(34,.14),(35,.26),(36,.34),(37,.16),('sam',SAM[8:15],.24),(38,.40),(39,.18),('sam',SAM[15:],.30),(40,.28),(41,.20),(42,.75),(43,.26),('mom',MOM[:5],.35)]
SRC=dict(max='max_b',sam='sam_a',mom='mom_a',mayor='mayor_a')
TEMPO=1.08
def build():
    """-> cuts [(who,src start,src end,film t)], words [(who,sentence key,text,start,end)], total"""
    t=0;C=[];O=[];k={}
    for q in ORD:
        if isinstance(q[0],int):who,ws,g,key=('max',S[q[0]],q[1],q[0])
        else:who,ws,g=q;k[who]=k.get(who,0)+1;key=f'{who}{k[who]}'
        t+=g;i=0
        while i<len(ws):# cut inside when the voice waits more than .24
            j=i
            while j+1<len(ws) and ws[j+1]['start']-ws[j]['end']<.20:j+=1
            a,b=ws[i]['start'],ws[j]['end'];C.append((who,a,b,t))
            for w in ws[i:j+1]:O.append((who,key,w['text'],t+w['start']-a,t+w['end']-a))
            t+=b-a
            if j+1<len(ws):t+=min(.20,ws[j+1]['start']-ws[j]['end'])
            i=j+1
    k=1/TEMPO;return [(w,a,b,x*k) for w,a,b,x in C],[(w,y,z,p*k,q*k) for w,y,z,p,q in O],t*k+1.1
C,O,TOT=build()
def at(key,word=0):return [w for w in O if w[1]==key][word][3]
def end(key):return [w for w in O if w[1]==key][-1][4]
if __name__=='__main__':print('TOTAL',round(TOT,2));[print(k,round(at(k),2),' '.join(w[2] for w in O if w[1]==k)) for k in dict.fromkeys(w[1] for w in O)]
