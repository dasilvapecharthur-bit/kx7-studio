import json
L=json.load(open('lines.json'));C=json.load(open('cues.json'))['c']['say'];O=[]
for i,t in sorted(C,key=lambda c:c[1]):
    w=L[i]['w']
    for k,(x,a,b) in enumerate(w):
        x=x.replace('...','.' if k==len(w)-1 else ',')
        O.append(dict(text=x,start=round(t+a,3),end=round(t+b,3),who=i[0]))
json.dump(O,open('words.json','w'));print(len(O),' '.join(o['text'] for o in O))
