import sys
def sub(f,L):
    s=open(f).read()
    for a,b in L:
        if a not in s:print(f,'??',a[:80])
        s=s.replace(a,b)
    open(f,'w').write(s)
