"""Reconstructed base lib (original ep2lib.py missing from the repo): re-exports the v3 engine."""
import sys
sys.path.insert(0, '/home/claude/v3')
from props import *
from r3 import V, Rx, Ry, Rz, I3, norm, hexc, f32
from world import _m
import world
def _water_tex(*a, **k): raise NotImplementedError('ep2lib._water_tex not restored')
import char as C
C.CAST.setdefault('shop', dict(top='#3a6ea5', pants='#2a2a38', shoes='#2a1a14', hair='#5a3a22', mustache=True, girth=1.15))
def ch(S, nm, pos, yaw, pose, expr='neutral', *a, ex=None, sc=1.0, lod=0, **kw):
    p = dict(pose or {}); p.update(kw)
    p['pos'] = tuple(float(v) for v in pos); p['yaw'] = float(yaw); p['expr'] = expr
    if sc != 1.0: p['sc'] = sc
    if ex: e = dict(p.get('ex', {})); e.update(ex); p['ex'] = e
    for k in ('mouth', 'open', 'smile', 'brow'):   # face keys passed in the pose (e.g. talk()) go to ex
        if k in p and not isinstance(p[k], (tuple, list)):
            e = dict(p.get('ex', {})); e.setdefault(k, p.pop(k)); p['ex'] = e
    C.build(S.rs, nm, p, lod)
