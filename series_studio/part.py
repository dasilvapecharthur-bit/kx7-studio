"""Une conversation = une partie du film. python3 part.py K   (K = 1 a 6), a relancer tant que ce n'est pas FINI.
Installe, controle que l'image est identique a celle du studio, calcule les images, les depose sur GitHub par paquets."""
import sys,os,json,subprocess as sp,time,glob,signal
S=os.path.dirname(os.path.abspath(__file__));os.chdir(S);J=json.load(open('travail.json'));K=int(sys.argv[1]);NOM=J['nom'];W,H=J['taille'];RG=J['parties'][K-1];RG=RG if isinstance(RG[0],list) else [RG];TOT=sum(b-a for a,b in RG)# un ou plusieurs morceaux
T0=time.time();MAX=int(os.environ.get('MAX','560'));OUT=f'/home/claude/rendu/{NOM}/p{K}';ET=OUT+'_etalon';GIT=f'/home/claude/rendu/{NOM}/git{K}';BR=f'video/{NOM}/partie-{K}';PQ=J.get('paquet',30);os.makedirs(OUT,exist_ok=True)
PIP=['bpy==5.3.1','numpy==2.5.3','opencv-python-headless==5.0.0.93','pycairo==1.29.2','scipy==1.18.1','pocketsphinx==5.1.1','pillow==13.0.0']
def sh(c,**k):return sp.run(c,shell=True,capture_output=True,text=True,**k)
def dire(*a):print(*a,flush=True)
def installe():
    if sh(f'{sys.executable} -c "import bpy,cv2,cairo,scipy,pocketsphinx,PIL"').returncode:
        dire('installation...');r=sh(f'{sys.executable} -m pip install -q --break-system-packages '+' '.join(PIP))
        if sh(f'{sys.executable} -c "import bpy,cv2,cairo,scipy,pocketsphinx,PIL"').returncode:dire('ERREUR installation',r.stderr[-1500:]);sys.exit(2)
    if len(glob.glob('tex/*.png'))<36:dire('matieres...');os.makedirs('tex',exist_ok=True);r=sh(f'{sys.executable} tex.py');dire(len(glob.glob('tex/*.png')),'matieres',r.stderr[-300:] if r.returncode else '')
def lance(d,r):
    log=open(d+'.log','a');p=sp.Popen([sys.executable,J['scene'],'anim',d,str(W),str(H),str(J['echantillons']),'1',str(int(J['flou'])),r],stdout=log,stderr=log,cwd=S,start_new_session=True);open(d+'.pid','w').write(str(p.pid));return p
def vivant(d):
    try:
        p=int(open(d+'.pid').read())
        return 'anim' in open(f'/proc/{p}/cmdline').read() and open(f'/proc/{p}/stat').read().split()[2]!='Z'
    except Exception:return False
def etalon():# les images de reference du studio, recalculees ici : elles doivent etre les memes
    if os.path.exists(ET+'.ok'):return
    import cv2;os.makedirs(ET,exist_ok=True);dire('controle de qualite sur',J['etalons']);res=[]
    for f in J['etalons']:
        p=f'{ET}/{f:04d}.png'
        if not os.path.exists(p):lance(ET,f'{f}-{f+1}').wait()
        if not os.path.exists(p):dire('ERREUR calcul',open(ET+'.log').read()[-1500:]);sys.exit(2)
        q=cv2.PSNR(cv2.imread(p),cv2.imread(f'etalons/{NOM}_{f:04d}.png'));res.append(q);dire('  image',f,'ressemblance %.1f dB'%q)
    if min(res)<J.get('seuil',34):dire('STOP : la qualite n est pas identique au studio. Ne pas continuer.');sys.exit(3)
    open(ET+'.ok','w').write(str(res));dire('QUALITE IDENTIQUE')
def g(c):return sh(f'git -C {GIT} {c}')
def depot():
    if not os.path.isdir(GIT+'/.git'):
        u=sh('git config --get remote.origin.url').stdout.strip();os.makedirs(GIT,exist_ok=True);g('init -q');g(f'remote add origin {u}')
        for k in('user.name','user.email'):
            v=sh(f'git config {k}').stdout.strip() or {'user.name':'Claude','user.email':'noreply@anthropic.com'}[k];g(f'config {k} "{v}"')
        if g(f'fetch -q origin {BR}').returncode==0:g(f'checkout -q -b travail FETCH_HEAD')# reprise d'une conversation arretee
        else:g('checkout -q --orphan travail')
paquets=lambda:[(a,min(a+PQ,B)) for A,B in RG for a in range(A,B,PQ)];nomp=lambda a,b:f'{GIT}/f_{a:05d}_{b:05d}.mkv'
def envoie(attendre=True):
    n=0
    for a,b in paquets():
        if os.path.exists(nomp(a,b)) or not all(os.path.exists(f'{OUT}/{f:04d}.png') for f in range(a,b)):continue
        t='/tmp/paq%d.mkv'%K;r=sh(f'ffmpeg -v error -y -framerate 30 -start_number {a} -i {OUT}/%04d.png -frames:v {b-a} -c:v libx264 -preset veryfast -crf 10 -pix_fmt yuv444p -vf scale=out_color_matrix=bt709:out_range=full -color_range pc -colorspace bt709 {t}')
        c=sh(f'ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 {t}').stdout.strip().strip(',')
        if c!=str(b-a):dire('ERREUR paquet',a,b,c,r.stderr[-300:]);continue
        sh(f'mv {t} {nomp(a,b)}');n+=1
    g('add -A')
    if g('diff --cached --quiet').returncode:g(f'commit -qm "{NOM} partie {K}"')
    if g(f'rev-parse -q --verify HEAD').returncode:return
    for i in range(4):
        r=g(f'push -q origin travail:refs/heads/{BR}')
        if r.returncode==0:return
        time.sleep(4*2**i)
    dire('ENVOI REFUSE',r.stderr[-400:])
if __name__=='__main__':
    if J['etat'] not in('PRET','TEST'):dire('RIEN A FAIRE : etat',J['etat']);sys.exit(0)
    installe();etalon();depot()
    for a,b in paquets():# deja depose par une conversation precedente
        if os.path.exists(nomp(a,b)):
            for f in range(a,b):
                if not os.path.exists(f'{OUT}/{f:04d}.png'):open(f'{OUT}/{f:04d}.png','w').close()
    la=lambda A,B:sum(os.path.exists(f'{OUT}/{f:04d}.png') for f in range(A,B));fait=lambda:sum(la(*q) for q in RG)
    while 1:
        n=fait()
        if n<TOT and not vivant(OUT):A,B=[q for q in RG if la(*q)<q[1]-q[0]][0];dire('calcul lance',A,B);lance(OUT,f'{A}-{B}')
        envoie();reste=[p for p in paquets() if not os.path.exists(nomp(*p))]
        if not reste:
            ok=g(f'ls-remote origin {BR}').stdout[:12]==g('rev-parse HEAD').stdout[:12]
            dire(f'PARTIE {K} FINIE : {TOT} images deposees' if ok else 'images finies, envoi a refaire : relancer');sys.exit(0 if ok else 1)
        if time.time()-T0>MAX:dire(f'partie {K} : {n}/{TOT} images. RELANCER la meme commande.');sys.exit(1)
        time.sleep(10)
