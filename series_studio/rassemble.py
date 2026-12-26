"""python3 rassemble.py DOSSIER : recupere les parties deposees, remet les images dans DOSSIER, dit ce qui manque."""
import sys,os,json,subprocess as sp,glob
S=os.path.dirname(os.path.abspath(__file__));os.chdir(S);J=json.load(open('travail.json'));D=sys.argv[1];os.makedirs(D,exist_ok=True);M=[]
sh=lambda c:sp.run(c,shell=True,capture_output=True,text=True)
for k,q in enumerate(J['parties'],1):
    q=q if isinstance(q[0],list) else [q];T=sum(b-a for a,b in q)
    t=f'/home/claude/rendu/{J["nom"]}/recu{k}';os.makedirs(t,exist_ok=True);r=sh(f'git fetch -q origin video/{J["nom"]}/partie-{k} && git -C .. archive FETCH_HEAD | tar x -C {t}');n=0
    for p in sorted(glob.glob(t+'/f_*.mkv')):
        x,y=[int(v) for v in os.path.basename(p)[2:-4].split('_')]
        if not all(os.path.exists(f'{D}/{f:04d}.png') for f in range(x,y)):sh(f'ffmpeg -v error -y -i {p} -vf scale=in_color_matrix=bt709:in_range=full -pix_fmt rgb24 -compression_level 1 -start_number {x} {D}/%04d.png')
        n+=y-x
    m=[f for a,b in q for f in range(a,b) if not os.path.exists(f'{D}/{f:04d}.png')];M+=m;print(f'partie {k} : {n}/{T} deposees',f'manque {len(m)}' if m else 'OK',flush=True)
M=sorted(set(M));M=[f for f in M if not os.path.exists(f'{D}/{f:04d}.png')]
print('TOUT EST LA' if not M else f'IL MANQUE {len(M)} IMAGES')
