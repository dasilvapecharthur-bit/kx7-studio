import numpy as np, math
from chars import *

def lerp(a,b,t): return a+(b-a)*t
def ease(t): t=min(max(t,0),1); return t*t*(3-2*t)
def eout(t): t=min(max(t,0),1); return 1-(1-t)**3

EX = {
 'angry':  dict(open=1.0, brow=-.9, smile=0),
 'neutral':dict(open=1.0, brow=-.1, smile=0),
 'smile':  dict(open=1.0, brow=.1, smile=1),
 'happy':  dict(open=1.0, brow=.3, mouth=.7, smile=1, blush=1),
 'laugh':  dict(open=.35, brow=.4, mouth=1.0, smile=1, blush=1),
 'shock':  dict(open=1.3, big=1.0, brow=.9, mouth=.9, pupil=.6),
 'smug':   dict(open=.55, brow=-.1, smile=1.6),
 'sleep':  dict(open=.06, brow=.2, mouth=.35),
 'cry':    dict(open=.5, brow=1.0, mouth=.9, blush=1),
 'worry':  dict(open=1.1, big=.6, brow=.9, mouth=.2),
 'dead':   dict(open=.7, brow=-.2, smile=-1),
 'deter':  dict(open=.9, brow=-1.0, smile=-.6),
 'squint': dict(open=.3, brow=-.5, smile=-.5),
 'oops':   dict(open=1.2, big=.7, brow=.7, mouth=.5, smile=-.5),
}
def ex(name, **k):
    d = dict(EX[name]); d.update(k); return d

def A(name, t, ph=0.0, sp=1.0, **kw):
    """returns dict of Pose kwargs"""
    s = math.sin; c = math.cos; T = t * sp + ph
    d = {}
    if name == 'idle':
        d = dict(hop=.02 * s(T * 3), armL=(.05 * s(T * 2), .08), armR=(-.05 * s(T * 2), .08))
    elif name == 'freeze':
        d = dict(armL=(0, .04), armR=(0, .04))
    elif name == 'walk':
        a = .55 * s(T * 6)
        d = dict(legL=a, legR=-a, armL=(-a * .9, .05), armR=(a * .9, .05), hop=.05 * abs(s(T * 6)))
    elif name == 'run':
        a = .95 * s(T * 10)
        d = dict(legL=a, legR=-a, armL=(-a * 1.2, .1), armR=(a * 1.2, .1), hop=.12 * abs(s(T * 10)), lean=.22)
    elif name == 'runslow':
        a = .35 * s(T * 3)
        d = dict(legL=a, legR=-a, armL=(-a * 1.3, .1), armR=(a * 1.3, .1), hop=.03 * abs(s(T * 3)), lean=-.1)
    elif name == 'cheer':
        d = dict(armL=(-2.8 + .3 * s(T * 9), .25), armR=(-2.8 - .3 * s(T * 9), .25), hop=.18 * abs(s(T * 6)), head=(0, -.15, 0))
    elif name == 'shock':
        d = dict(armL=(-1.2, .5), armR=(-1.2, .5), hop=.03 * s(T * 30), lean=-.12)
    elif name == 'point':
        d = dict(armR=(-1.55, .0), armL=(0, .1), hop=.02 * s(T * 3))
    elif name == 'wave':
        d = dict(armR=(-2.6 + .0, .5 + .45 * s(T * 9)), armL=(0, .08))
    elif name == 'dance':
        d = dict(armL=(-1.9 + 1.2 * s(T * 6), .6), armR=(-1.9 - 1.2 * s(T * 6), .6), legL=.45 * s(T * 6), legR=-.45 * s(T * 6),
                 hop=.14 * abs(s(T * 6)), torsoyaw=.35 * s(T * 3), roll=.1 * s(T * 3), head=(.3 * s(T * 3), 0, .1 * s(T * 6)))
    elif name == 'flop':   # lying face-up / down flat (use lie)
        d = dict(lie=-1.5, armL=(0, .6), armR=(0, .6))
    elif name == 'sleepstand':
        d = dict(head=(0, .5, .1), lean=.12, hop=.015 * s(T * 2), armL=(.1, .05), armR=(.1, .05))
    elif name == 'think':
        d = dict(armR=(-2.2, -.1), armL=(0, .1), head=(.2, .1, .12), hop=.01 * s(T * 2))
    elif name == 'shrug':
        d = dict(armL=(-.5, .9 + .1 * s(T * 4)), armR=(-.5, .9 + .1 * s(T * 4)), head=(0, 0, .15 * s(T * 3)))
    elif name == 'thumb':
        d = dict(armR=(-1.5, .2), armL=(0, .1), head=(0, -.1, .05), hop=.03 * abs(s(T * 4)))
    elif name == 'tripfall':
        k = min(max((T - ph * 1.12) / 1.1, 0), 1)
        d = dict(lean=ease(k * 1.5) * 1.5, legL=.5 * ease(k), armL=(-2.4 * ease(k), .4), armR=(-2.4 * ease(k), .4), hop=0)
    elif name == 'stretch':
        d = dict(armL=(-2.9, .3), armR=(-2.9, .3), head=(0, -.3, 0), lean=-.15 + .05 * s(T * 3), hop=.02 * s(T * 4))
    elif name == 'cry':
        d = dict(armL=(-2.0, -.1), armR=(-2.0, -.1), head=(0, .3, 0), hop=.03 * abs(s(T * 12)))
    elif name == 'sit':
        d = dict(legL=-1.45, legR=-1.45, armL=(-.5, .1), armR=(-.5, .1))
    elif name == 'hands_up':
        d = dict(armL=(-2.7, .15), armR=(-2.7, .15), hop=.04 * abs(s(T * 5)))
    d.update(kw)
    return d

def mkpose(base, a, e=None, **extra):
    k = dict(a); k.update(extra)
    p = Pose(**k); p.p = base
    if e is not None: p.expr = e
    return p
