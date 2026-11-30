"""qc_ours.py — OURS, the motion & objects inspector (Arthur 01/12).  Two jobs, run in the episode work dir:

  RSCALE=.5 python3 qc_ours.py sheets [step=0.6] [t0] [t1]
      renders a frame every `step` s (true colours) into ours/sheet_NN.png (12 frames per sheet, 4x3, labelled
      "sNN  t=12.3") + ours/frames/ — what the OURS agent looks at, image by image.
  python3 qc_ours.py check [step=0.2] [t0] [t1]
      automatic geometry check WITHOUT rendering pixels (fast): hooks person() + the scene, and reports
        PEOPLE_OVERLAP   two bodies closer than allowed (not part of an interact.* move)
        BODY_IN_OBJECT   a body (torso/legs column) inside a table/counter/box/prop that is not a wall
        HAND_IN_VOID     a 'grab' hand with no object within 0.22 (miming in the void)
        FLOATING / SUNK  feet above the floor / legs through the floor (except kneel/jump/piggyback)
      -> ours/report.txt with time, shot, who, what, where, and an exact fix suggestion.
The OURS agent brief is OURS.md (repo root).  Nothing here replaces looking at the images.
"""
import os, sys, json, math, collections
os.environ.setdefault('RSCALE', '.5')
sys.path.insert(0, os.getcwd())
import numpy as np
mode = sys.argv[1] if len(sys.argv) > 1 else 'check'
step = float(sys.argv[2]) if len(sys.argv) > 2 else (.6 if mode == 'sheets' else .2)
import cshots as C
import c2lib as CL
import person as PM
T0 = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
T1 = float(sys.argv[4]) if len(sys.argv) > 4 else C.DUR - .05
os.makedirs('ours/frames', exist_ok=True)

def shot_at(t):
    n, lt, _ = C.at(t); return n, lt

if mode == 'sheets':
    import cv2
    ts = list(np.arange(T0, T1, step))
    tiles = []
    for t in ts:
        im = C.frame(float(t)); n, lt = shot_at(t)
        im = cv2.resize(im, (360, 640))
        cv2.rectangle(im, (0, 0), (360, 30), (0, 0, 0), -1)
        cv2.putText(im, '%s  t=%.2f' % (n, t), (8, 22), cv2.FONT_HERSHEY_SIMPLEX, .7, (255, 255, 0), 2)
        cv2.imwrite('ours/frames/f_%06.2f.png' % t, im[..., ::-1])
        tiles.append(im)
    for k in range(0, len(tiles), 12):
        grp = tiles[k:k + 12]
        while len(grp) < 12: grp.append(np.zeros_like(tiles[0]))
        sheet = np.vstack([np.hstack(grp[r * 4:(r + 1) * 4]) for r in range(3)])
        cv2.imwrite('ours/sheet_%02d.png' % (k // 12), cv2.resize(sheet, (1440, 1920))[..., ::-1])
    print('SHEETS', (len(tiles) + 11) // 12, 'in ours/ (frames in ours/frames/)')
    sys.exit()

# ------------------------------------------------------------------ geometric check
LOG = []
_orig_person = PM.person
INTERACT_ALLOW = [False]
def _person(S, nm, pos, yaw=0.0, P=None, **kw):
    n0 = len(S.rs.prims)
    r = _orig_person(S, nm, pos, yaw, P, **kw)
    LOG.append(dict(nm=nm, pos=np.asarray(pos, np.float32), P=dict(P or {}), r=r, rng=(n0, len(S.rs.prims)), S=S))
    return r
PM.person = _person; CL.person = _person; C.person = _person
import interact as I
I.PM.person = PM.person if False else I.PM.person      # IK probes keep the original (not logged)
def _aabb(p):
    k = p[0]
    if k == 'box':
        c, R, h = p[1], p[2], p[3]; e = np.abs(R) @ h; return c - e, c + e
    if k == 'ell':
        c, R, h = p[1], p[2], p[3]; e = np.abs(R) @ h; return c - e, c + e
    if k == 'cap':
        a, b, r = p[1], p[2], p[3]; return np.minimum(a, b) - r, np.maximum(a, b) + r
    if k == 'cvx':
        c, R, shp = p[1], p[2], p[3]; v = shp.V @ R.T + c; return v.min(0), v.max(0)
    return None, None
issues = []
def add(t, kind, who, msg, fix):
    n, lt = shot_at(t)
    issues.append((round(float(t), 2), n, kind, who, msg, fix))
_orig_out = C.out
def _check_out(S, gfn=None, **kw):
    t = C.CUR[0]
    people = [L for L in LOG if L['S'] is S]
    pr = S.rs.prims
    person_idx = set()
    for L in people: person_idx.update(range(*L['rng']))
    nocast = getattr(S.rs, 'no_cast', set())
    # 1. people overlap
    for i in range(len(people)):
        for j in range(i + 1, len(people)):
            a, b = people[i], people[j]
            d = float(np.hypot(*(a['pos'][[0, 2]] - b['pos'][[0, 2]])))
            dy = abs(float(a['P'].get('bob', 0)) - float(b['P'].get('bob', 0)))
            lim = .55 if (a['P'].get('_ia') or b['P'].get('_ia')) else .78
            if d < lim and dy < .4:
                add(t, 'PEOPLE_OVERLAP', '%s+%s' % (a['nm'], b['nm']), 'bodies %.2f apart (min %.2f)' % (d, lim),
                    'move %s to x=%.2f (keep >= %.2f between body centres) or use an interact.* move' % (b['nm'], float(a['pos'][0]) + math.copysign(lim + .05, float(b['pos'][0] - a['pos'][0]) or 1), lim))
    # 2. body inside objects (not walls/background: no_cast or very big prims are skipped)
    for L in people:
        P = L['P']; bob = float(P.get('bob', 0)); kneel = bob < -.3
        x, z = float(L['pos'][0]), float(L['pos'][2])
        y0, y1 = (.15 + bob, 2.4 + bob) if not kneel else (.05, 1.7)
        rad = .26
        for k, p in enumerate(pr):
            if k in person_idx or id(p) in nocast: continue
            lo, hi = _aabb(p)
            if lo is None: continue
            ext = hi - lo
            if ext.max() > 6 or ext[1] < .03: continue              # walls/floors/huge set pieces
            if hi[1] < y0 or lo[1] > y1: continue
            if hi[0] < x - rad or lo[0] > x + rad or hi[2] < z - rad or lo[2] > z + rad: continue
            # prop held in this person's hand -> fine
            hr, hl = L['r']['hand_r'], L['r']['hand_l']
            cen = (lo + hi) / 2
            if min(np.linalg.norm(cen - hr), np.linalg.norm(cen - hl)) < .5: continue
            pen = min(hi[0] - (x - rad), (x + rad) - lo[0], hi[2] - (z - rad), (z + rad) - lo[2])
            if pen < .04: continue
            side = 'z' if (hi[0] - lo[0]) > (hi[2] - lo[2]) else 'x'
            if side == 'z':
                nz = hi[2] + rad + .08 if z > cen[2] else lo[2] - rad - .08
                fix = 'move %s to z=%.2f (object spans z %.2f..%.2f)' % (L['nm'], nz, lo[2], hi[2])
            else:
                nx = hi[0] + rad + .08 if x > cen[0] else lo[0] - rad - .08
                fix = 'move %s to x=%.2f (object spans x %.2f..%.2f)' % (L['nm'], nx, lo[0], hi[0])
            add(t, 'BODY_IN_OBJECT', L['nm'], '%s at (%.2f,%.2f) penetrates a %s [%.2f,%.2f,%.2f]-[%.2f,%.2f,%.2f] by %.2f' % (L['nm'], x, z, p[0], *lo, *hi, pen), fix)
            break
    # 3. hand in the void
    for L in people:
        P = L['P']
        for side, hk in (('r', 'handR'), ('l', 'handL')):
            if P.get(hk) != 'grab': continue
            h = L['r']['hand_' + side]; near = False
            for k, p in enumerate(pr):
                if k in person_idx: continue
                lo, hi = _aabb(p)
                if lo is None or (hi - lo).max() > 6: continue
                q = np.clip(h, lo, hi)
                if np.linalg.norm(q - h) < .22: near = True; break
            for M_ in people:            # holding another person (handshake/hug/piggyback) is fine
                if M_ is L: continue
                for key in ('hand_r', 'hand_l', 'chest', 'head'):
                    if np.linalg.norm(M_['r'][key] - h) < .45: near = True
            if not near:
                add(t, 'HAND_IN_VOID', L['nm'], '%s %s hand is closed on nothing at (%.2f,%.2f,%.2f)' % (L['nm'], side, *h),
                    'give it a prop: I.prop_in_hand(S, h, %r, ...) or use P = I.reach(..., %r, target) onto the object (pot, handle, keyboard)' % (side, side))
    # 4. feet: floating / sunk (standing poses)
    for L in people:
        bob = float(L['P'].get('bob', 0))
        if bob > .25 and not L['P'].get('_ia') and float(L['P'].get('squash', 0)) > -.05 and 'legL' in L['P'] and L['P']['legL'][1] < .8:
            add(t, 'FLOATING', L['nm'], 'bob=%.2f with straight legs (floating in the air)' % bob, 'remove bob or make it a jump()/piggyback')
    del LOG[:]
    return np.zeros((1280, 720, 3), np.uint8)
C.out = _check_out
C.done.__globals__['out'] = _check_out
ts = list(np.arange(T0, T1, step))
for t in ts:
    try: C.frame(float(t))
    except Exception as e: add(t, 'CRASH', '-', repr(e), 'fix the exception in this shot')
# merge consecutive identical issues into ranges
groups = collections.OrderedDict()
for (t, n, kind, who, msg, fix) in issues:
    key = (n, kind, who)
    g = groups.setdefault(key, dict(t0=t, t1=t, msg=msg, fix=fix, n=0)); g['t1'] = t; g['n'] += 1
lines = ['OURS geometry report — %d frames checked (step %.2f s), %d issues in %d groups' % (len(ts), step, len(issues), len(groups))]
for (n, kind, who), g in groups.items():
    lines.append('[%s] %s t=%.2f..%.2f  %s: %s\n      FIX: %s' % (kind, n, g['t0'], g['t1'], who, g['msg'], g['fix']))
open('ours/report.txt', 'w').write('\n'.join(lines) + '\n')
print('\n'.join(lines[:80]))
