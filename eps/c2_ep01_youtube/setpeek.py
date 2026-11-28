"""preview: python3 setpeek.py <set> [cam] [t] [out.png]  (RSCALE env, default .5)"""
import sys, os, time; os.environ.setdefault('RSCALE', '.5'); sys.path.insert(0, '/home/claude/c2e1')
from c2lib import *
from sets_c2 import *
def build(name, camk='main', t=1.0, chars=True):
    t0 = time.time()
    cams = CAMS[name]; cam = cams[camk] if isinstance(camk, str) else camk
    if name in ('office2', 'celebration'):
        S = scene2(cam, NIGHT)
        if name == 'office2': office2(S, t, fg_desk=(camk == 'mascot_fg'))
        else: celebration(S, t)
        g = office_floor2(t)
        if chars:
            for nm, p, y in (('chad', (-1.5, 0, .4), .3), ('steve', (0, 0, .8), 0), ('jawed', (1.5, 0, .4), -.3)): blocky(S, nm, p, y, REST)
        dof = (8, .08)
    elif name == 'pizzeria_ext2':
        S = scene2(cam, NIGHT_STREET); pizzeria_ext2(S, t); g = street_ground(t)
        if chars: blocky(S, 'steve', (1.0, 0, 0.0), 0, REST)
        dof = (14, .06)
    elif name == 'pizzeria_int':
        S = scene2(cam, WARM_INT); pizzeria_int(S, t); g = pizzeria_floor()
        if chars:
            blocky(S, 'steve', (-.8, 0, .6), .2, REST); blocky(S, 'chad', (1.2, 0, .9), -.3, REST)
        dof = (9, .06)
    elif name == 'zoo2':
        S = scene2(cam, DAY2); zoo2(S, t, elephants=True); g = zoo_ground2(t)
        if chars: blocky(S, 'jawed', (-.6, 0, 4.2), 2.8, REST)
        dof = (7, .06)
    elif name == 'google_hq':
        S = scene2(cam, NIGHT_CAMPUS); google_hq(S, t); g = campus_ground()
        if chars: blocky(S, 'chad', (-.8, 0, 2.0), .2, REST); blocky(S, 'steve', (.9, 0, 2.2), -.2, REST)
        dof = (10, .06)
    t1 = time.time()
    img = out(S, g, dof=dof)
    t2 = time.time()
    return img, (t1 - t0, t2 - t1, len(S.rs.prims))
if __name__ == '__main__':
    name = sys.argv[1]; camk = sys.argv[2] if len(sys.argv) > 2 else 'main'; t = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
    o = sys.argv[4] if len(sys.argv) > 4 else '/tmp/peek_%s.png' % name
    img, tm = build(name, camk, t)
    print('build %.2fs render %.2fs prims %d' % tm)
    cv2.imwrite(o, img[..., ::-1])
