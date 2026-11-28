import sys, os; os.environ['RSCALE']='1'; sys.path.insert(0,'/home/claude/c2e1')
from c2lib import *; from sets_c2 import *
import cv2
S=scene2(((0.0,3.0,7.6),(0.0,2.55,0),32),NIGHT)
try: night_light(S)
except Exception: pass
office2(S,1.0)
blocky(S,'arthur',(0,0,0),0.0,pz(armR=(1.0,.35,1.6),armL=(.15,.1,.3),head=(-.04,.08,.03)),smile=1.0,blink=0,look=(0,0),brow=.2)
img=sat(out(S,office_floor2(1.0),dof=(7.6,.14)),1.12)
cv2.imwrite('/tmp/pfp_full.png',img[...,::-1]); sq=img[250:970,:]; cv2.imwrite('/mnt/user-data/outputs/photo_profil_arthur.png',cv2.resize(sq,(1080,1080),interpolation=cv2.INTER_CUBIC)[...,::-1]); cv2.imwrite('/tmp/pfp_sq.png',cv2.resize(sq,(480,480))[...,::-1])
