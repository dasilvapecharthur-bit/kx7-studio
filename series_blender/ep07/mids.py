import re,sys
s=[float(x) for x in re.findall(r'^sh\(([\d.]+)',open('/home/claude/e7/shots.js').read(),re.M)]+[114.62]
f=float(sys.argv[1]) if len(sys.argv)>1 else .55
a,b=(int(x) for x in (sys.argv[2:4] or (0,999)))
print(','.join(f'{s[i]+(s[i+1]-s[i])*f:.2f}' for i in range(len(s)-1))if a==0 and b==999 else ','.join(f'{s[i]+(s[i+1]-s[i])*f:.2f}' for i in range(a,min(b,len(s)-1))))
