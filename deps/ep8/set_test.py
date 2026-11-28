import sys; sys.path.insert(0, '/home/claude/ep8')
from crystal import *
ims = []
def go(cam, f, post=None):
    S = sc(cam, 'morning'); f(S); im = sat(out(S), 1.1)
    if post: im = post(S, im)
    ims.append(cv2.resize(im, (240, 427)))
def a(S):
    hall(S, 1.0)
    for i, (nm, x, c) in enumerate((('c3', -2, 'gold'), ('c10', 0, 'blue'), ('c9', 2, 'grey'))):
        ch(S, nm, (x, 0, 1.5), PI, C.idle(0), 'neutral'); halo(S, (x, 0, 1.5), c, 1.0)
    ch(S, 'otto', (0, .5, -5), 0, C.idle(0), 'worry'); halo(S, (0, .5, -5), 'black', 1.0)
go(((0, 3.5, 6), (0, 4.0, -5), 50), a, lambda S, im: crystal_beams2d(im, S, (0, 8, -5), 1.0))
def b(S):
    split_street(S, 1.0)
    ch(S, 'otto', (-.6, 0, 0), 0, C.idle(0), 'neutral'); ch(S, 'leo', (.6, 0, 0), 0, C.idle(0), 'worry'); halo(S, (.6, 0, 0), 'grey', 1.0, .8)
go(((0, 2.6, 7), (0, 2.6, -6), 50), b)
def c(S): corridor(S, 1.0); ch(S, 'otto', (0, 0, -3), PI, C.walk(1.0), 'focus')
go(((0, 2.0, 2.5), (0, 1.8, -12), 60), c)
def d(S): machine_room(S, 1.0, screen_img=name_list(2)); ch(S, 'otto', (1.5, 0, 0), PI * .9, C.idle(0), 'shock')
go(((3.5, 2.5, 6), (0, 4, -6), 55), d)
def e(S): leo_room(S, 1.0); ch(S, 'leo', (-1.2, .95, -2.4), 0, C.idle(0), 'worry')
go(((1.5, 2.4, 3.5), (-1, 1.5, -2.5), 50), e)
cv2.imwrite('chk/sets.png', cv2.cvtColor(np.hstack(ims), cv2.COLOR_RGB2BGR))
