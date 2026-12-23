import re,sys
s=open('/home/claude/bl/chars6.py').read();i=s.index("if __name__=='__main__':");exec(s[:i])
p=open('/home/claude/bl/plead.py').read();p=p[p.index("P='/home"):]
for n,f,kw in CH:
    if not kw:continue
    faces(n,['nomouth'],**kw)
    if n in('leo','mia'):
        q=p.replace("/home/claude/fast/face_plead.png",f"/home/claude/fast/face_{n}_plead.png");q=re.sub(r"hair='#[0-9a-f]+'","hair='#3a2016'"+(",lash=1,frk=1" if n=='mia' else ''),q);exec(q)
