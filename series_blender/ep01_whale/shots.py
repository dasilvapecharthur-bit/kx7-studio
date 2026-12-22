from lib import *; import chars as C, sets as S
V = Vector
CUTS = [0, 3.1, 4.8, 7.22, 8.0, 8.93, 12.42, 15.3, 16.42, 17.75, 18.75, 21.72, 22.83, 26.25, 27.6, 29.08, 34.42, 38.2, 40.12, 41.6, 44.5, 46.68, 49.25, 50.5833, 52.5833, 55.25, 58.15, 61.75, 62.25]
FPS = 12
def fl(h, dz=.80):
    c = empty(); h.root.parent = c; h.root.location = (0, 0, -dz); return c
class Snow:
    """drifting flakes; v>0 rises"""
    def __init__(s, n, box_, r=(.012, .03), v=.5, seed=1, em=.6):
        s.rg = rg = random.Random(seed); s.b = box_; s.v = v; m = mat('#ffffff', emit=em, key=('sn', em)); src = ell((0, 0, -999), 1, m, seg=8, rings=6); s.o = []
        for i in range(n): r_ = rg.uniform(*r); p = V([rg.uniform(a, b) for a, b in box_]); o = instance(src, p, sc=r_); s.o.append((o, p, rg.uniform(.6, 1.5), rg.uniform(0, 6)))
    def set(s, t):
        z0, z1 = s.b[2]
        for o, p, k, ph in s.o: o.location = (p.x + .12 * math.sin(t * 1.3 + ph), p.y + .1 * math.cos(t + ph), z0 + (p.z - z0 + s.v * k * t) % (z1 - z0))
def swim(h, t, sp=5., spread=1.):
    a = math.sin(t * sp); b = math.cos(t * sp); h.set(L=(-.5, -.12 + .12 * a, .32 + .16 * b), R=(.5, -.12 - .12 * a, .32 - .16 * b), fl=(-.17, .05 + .12 * a, -.30), fr=(.17, .05 - .12 * a, -.30), head=(.05, 0, .06 * a))
def night(aur=.0, moon=(-8, 60, 34), mr=8, sun=1.6, frm=(-5, -4, 9), st=1.):
    world(aurora=aur, stars=1, strength=st)
    if moon: S.moon(None, moon, mr)
    light('SUN', frm, sun, '#9dbcff', .05, (0, 0, 0))
def gift(loc, col, s=.3, rib='#ffd23a'):
    g = empty(loc); box((0, 0, 0), (s, s, s), mat(col, .5, .3, 9, coat=.2), g, bev=.03); mr = mat(rib, .4, .2, 9); box((0, 0, 0), (s * 1.04, s * .22, s * 1.04), mr, g, bev=.012); box((0, 0, 0), (s * .22, s * 1.04, s * 1.04), mr, g, bev=.012); [torus((sg * s * .2, 0, s * .6), s * .16, s * .05, mr, g, (pi / 2, sg * .6, 0), s1=18, s2=8) for sg in (-1, 1)]; return g
def town(mins=0, tw=True):
    p = empty(); S.town_square(p); bake_join(p); r = S.clock_tower(None, (0, 6.5, 0)); light('POINT', (0, -2, 3), 260, '#ffb060', .5); light('POINT', (-3, 2, 2), 200, '#ffb060', .4); light('POINT', (3, 2, 2), 200, '#ffb060', .4); return r
def rope(pts, r=.035): return Tube(pts, r, mat('#e0b878', .85, .9, 26), None, 10, 6)

def s0(T):   # hook: everything lifts off
    night(); _, hh, sec = town(); car = S.car(None, (0, 0, 0)); sm, parts = S.snowman(None, (-1.25, -3.0, 0)); cow = C.Cow(); G = [gift((0, 0, 0), c, s) for c, s in (('#e0483a', .34), ('#4a7fe0', .28), ('#3fb07a', .3), ('#b05ad0', .24), ('#f0a030', .3))]; sn = Snow(110, ((-4, 4), (-8, 5), (0, 7)), v=.9)
    light('AREA', (-3, -9, 5), 260, '#ffe0c0', 3, (0, -3, 1.5)); cam = Cam(25)
    def u(t):
        k = t / T; l = t + .55
        cow.root.location = (.62 - .1 * t, -5.2 + .5 * t, 1.15 + .62 * l ** 1.15); cow.root.rotation_euler = (.25 * l, .28 * math.sin(l * 1.2), -.62 + .35 * l); cow.set(l, kick=.8, lid=0, head=(-.15, 0, .2 * math.sin(l * 3)))
        car.location = (-.9 + .1 * t, .3, .45 + .85 * l); car.rotation_euler = (.35 * l, .22 * l, .5 + .3 * l)
        for i, e in enumerate(parts): e.location = (.10 * i * l * math.sin(i * 2.1), 0, (.32, .85, 1.25)[i] + l * (.35 + .28 * i)); e.rotation_euler = (.2 * l * i, .25 * l * (i - 1), 0)
        for i, g in enumerate(G): a = i * 1.9; g.location = (1.9 * math.cos(a) + (-.2 if i != 2 else .2), -3.2 + 1.6 * math.sin(a), .25 + l * (.45 + .17 * (i % 3))); g.rotation_euler = (l * (.8 - .3 * i), l * .7, l * .4 * i)
        for e, a in zip(hh, (0, .02 * t)): e.rotation_euler = (0, a, 0)
        sec.rotation_euler = (0, t * pi / 5, 0); sn.set(t); z = .75 + 1.1 * ss(k); cam.set((.1, -9.3 + 1.5 * k, z), (.05, 0, 2.55 + 1.35 * ss(k)), .03 * math.sin(t))
    return u
def s1(T):   # clock
    night(moon=(16, 60, 30), mr=9); _, hh, sec = town(); cow = C.Cow(); G = [gift((0, 0, 0), c, .26) for c in ('#e0483a', '#4a7fe0')]; light('AREA', (2.5, 1.5, 7), 170, '#ffd8a8', 1.5, (0, 5.6, 5)); cam = Cam(32); sn = Snow(50, ((-3, 3), (1, 5), (2, 9)), v=1.)
    def u(t):
        k = t / T; sec.rotation_euler = (0, .4 + t * 1.6 * pi, 0); hh[0].rotation_euler = (0, 0, 0); hh[1].rotation_euler = (0, .03 + .05 * t, 0); cow.root.location = (-1.65 + 1.5 * t, 4.3, 4.05 + .22 * t); cow.root.rotation_euler = (.2 * t, pi + .25 - .5 * t, 1.1); cow.set(t, kick=.7, lid=.05, look=(.3, 0)); cow.root.scale = (.62,) * 3
        for i, g in enumerate(G): g.location = (1.0 - i * 2.1, 4.2, 5.8 - i * 1.6 + .5 * t); g.rotation_euler = (t, t * .8, i)
        sn.set(t); cam.set((.5 - .5 * k, .2 + .9 * k, 4.3), (0, 5.6, 5.0), .05 - .06 * k)
    return u
def bedroom(open_=True):
    p = empty(); mw = mat('#35508c', .85, .3, 6); mf = S.wood('#8f5733', 1., .5); [box((0, y, -.06), (7, .46, .12), mf, p, bev=.02) for y in np.arange(-4, 3, .48)]; wt = mat('#5673b8', .85, .3, 7)
    box((0, 2.6, 2.), (7, .2, 9), mw, p, bev=0); box((-3.2, 0, 2), (.2, 7, 9), mw, p, bev=0); box((3.2, 0, 2), (.2, 7, 9), mw, p, bev=0); rg = random.Random(3)
    for i in range(40): x, z = rg.uniform(-3, 3), rg.uniform(.9, 4); ell((x, 2.49, z), rg.choice((.035, .05)), mat('#ffe08a', .5, .1), p, seg=10, rings=6)
    box((0, 2.48, .12), (7, .08, .3), mat('#f0e6d6', .7, .3), p, bev=.02); g = empty((1.75, 2.46, 2.1), p); box((0, .02, 0), (1.25, .06, 1.5), mat('#16245e', emit=.7), g, bev=0); S.moon(g, (.28, -.03, .38), .15, 2.5); [box((x, -.05, z), s, mat('#f7ecd8', .7, .3), g, bev=.02) for x, z, s in ((0, .78, (1.45, .12, .12)), (0, -.78, (1.55, .22, .12)), (-.66, 0, (.12, .12, 1.6)), (.66, 0, (.12, .12, 1.6)), (0, 0, (.06, .08, 1.5)), (0, 0, (1.3, .08, .06)))]
    box((-2.4, 2.2, .5), (.8, .6, 1.), mat('#8a4a3a', .6, .5), p, bev=.05); torus((0, -1.0, .02), 1.15, .12, mat('#c8485a', .9, .8, 14, sheen=.5), p, sc=(1, .8, .3)); ell((0, -1.0, .0), (1.1, .9, .05), mat('#e8a08a', .9, .8, 14, sheen=.5), p); bake_join(p)
def s2(T):   # tied bed
    world(stars=0, strength=.25); bedroom(); b = empty(); mw = S.wood('#8a4f2e', 1., .5); q = mat('#e9574a', .9, .6, 7, sheen=.5, col2='#ffd9a0', stripes=1.2)
    box((0, 0, .32), (1.5, 2.3, .22), mw, b, bev=.05); box((0, 1.15, .85), (1.6, .14, 1.25), mw, b, bev=.07); box((0, -1.15, .5), (1.6, .12, .55), mw, b, bev=.05); [ell((x, y, z), .11, mw, b) for x in (-.75, .75) for y, z in ((1.15, 1.55), (-1.15, .85))]; box((0, 0, .52), (1.4, 2.15, .3), mat('#fdf6ea', .9, .4, 6, sheen=.4), b, bev=.12); box((0, .8, .78), (1.0, .5, .26), mat('#ffffff', .9, .4, 5, sheen=.4), b, (.35, 0, 0), bev=.12); box((0, -.35, .74), (1.52, 1.5, .30), q, b, bev=.14)
    m = C.milo(b); m.root.location = (-.12, .42, .50); m.face.set(); d = C.Dog(b); d.root.location = (.45, -.15, 1.02); d.root.rotation_euler = (0, 0, .35); R = [rope([(0, 0, 0)] * 3) for _ in range(4)]; H = [(-1.35, -.9), (1.35, -.9), (-1.35, .6), (1.35, .6)]; W = [Tube([(-.80, y, .35), (-.72, y, .90), (0, y, .95 if y < 0 else .95), (.72, y, .90), (.80, y, .35)], .04, mat('#e0b878', .85, .9, 26), b, 10, 6) for y in (-.72,)]
    for x, y in H: torus((x, y, .02), .09, .03, mat('#50545e', .3, 0, metal=.9), None, (0, pi / 2, 0))
    bk = empty(); box((0, 0, 0), (.34, .26, .07), mat('#3f9f8a', .6, .3), bk, bev=.02); lp = [ell((0, 0, 0), (.1, .16, .07), mat('#5aa0e8', .8, .5, 14, sheen=.5)) for _ in (0, 1)]; light('AREA', (-2.2, -3.2, 3.6), 130, '#ffd0a0', 1.4, (0, 0, .9)); light('AREA', (2.6, 1.6, 3), 90, '#7fa8ff', 1.2, (0, 0, .9)); light('POINT', (-2.3, 2., 1.7), 45, '#ffb060', .2); cam = Cam(33)
    def u(t):
        z = .55 * back(t, .05, .7) + .06 * math.sin(t * 6); b.location = (.05 * math.sin(t * 4), 0, z); b.rotation_euler = (.05 * math.sin(t * 5), .10 * math.sin(t * 3.2), 0); w = ss(t, 0, .5)
        m.face.set(lid=-.7 * w, brow=1.2 * w, tilt=.8, open=.55 * w, round=.6, smile=.1, look=(.4 * math.sin(t * 5), .2)); m.set(L=(-.36, -.38, .13), R=(.36, -.38, .13), fl=(-.12, -.5, -.05), fr=(.12, -.5, -.05), head=(.05, .08 * math.sin(t * 4), .12 * math.sin(t * 3))); m.setcap(.1, .1, .6 + .4 * w, t); m.setscarf(t, (.6, .5, .6), .4)
        d.set(t, paddle=0, lid=1, ear=.2 * w, wag=.3, head=(.15, 0, .4)); bpy.context.view_layer.update()
        for r, (x, y) in zip(R, H): a = b.matrix_world @ V((.80 * (1 if x > 0 else -1), y, .35)); r.set([(x, y, .08), ((x + a.x) / 2 + .02 * math.sin(t * 20 + x), (y + a.y) / 2, (a.z + .08) / 2), a], .04)
        bk.location = (-1.35, -.2, .5 + .65 * t); bk.rotation_euler = (t, t * .7, .5); [setattr(o, 'location', (.95 + .3 * i, -1.5 + .2 * i, .1 + (.4 + .15 * i) * t)) or setattr(o, 'rotation_euler', (t * .8, .5 * t, i)) for i, o in enumerate(lp)]; k = t / T; cam.set((-1.2 + .8 * k, -4.6 + .35 * k, 2.25), (0, .1, 1.22 + .15 * k), .03)
    return u
def s3(T):   # cows on ropes
    night(moon=(10, 60, 26), mr=9); p = empty(); S.snow_ground(p, 24, 4); [S.pine(p, (x, y, 0), s, i) for i, (x, y, s) in enumerate(((-5, 7, 2), (-3, 10, 2.4), (5, 8, 2.2), (7, 11, 2.6), (2.6, 12, 2.2), (-8, 11, 2.4)))]; big(S.house(p, (-1.4, 12, 0), .2, 2.0, 1.8, 1.8, seed=4), 1.7); mw = S.wood('#74492e')
    for i in range(9): x = -4 + i; box((x, 0, .45), (.14, .14, .95), mw, p, bev=.03); ell((x, 0, .95), (.1, .1, .05), S.SNOW(), p)
    [box((0, -.06, z), (8.4, .06, .13), mw, p, bev=.02) for z in (.35, .7)]; bake_join(p); cows = [C.Cow(seed=i) for i in range(3)]; R = [rope([(0, 0, 0)] * 4) for _ in range(3)]; light('AREA', (-3, -6, 5), 420, '#ffe0c0', 3, (0, 0, 2.5)); light('POINT', (-1.2, 9.5, 1.5), 150, '#ffb060', .4); cam = Cam(28); sn = Snow(50, ((-4, 4), (-4, 5), (0, 7)), v=1.)
    P = ((-1.35, 0, 2.5, .5), (1.35, -.3, 3.3, -.7), (.1, .8, 4.7, .2)); F = ((-1, 0), (1, 0), (0, 0))
    def u(t):
        for i, (c, r, (x, y, z, a), (fx, fy)) in enumerate(zip(cows, R, P, F)): q = V((x + .16 * math.sin(t * 2 + i * 2), y, z + .13 * math.sin(t * 3 + i))); c.root.location = q; c.root.rotation_euler = (.18 * math.sin(t * 2.2 + i), .22 * math.sin(t * 1.9 + i * 1.4), a + .15 * t); c.set(t + i * .37, kick=.45, lid=.3, look=(.2, 0)); e = q + V((0, 0, -.5)); r.set([(fx, fy, .85), V((fx, fy, .85)).lerp(e, .4) + V((.1 * math.sin(t * 6 + i), 0, 0)), V((fx, fy, .85)).lerp(e, .75), e], .032)
        sn.set(t); cam.set((.4 - .5 * t, -6.6, 1.1), (0, 0, 2.75), -.04)
    return u
def s4(T):   # grandma kite
    night(moon=(-9, 60, 34), mr=9); p = empty(); S.snow_ground(p, 24, 2); big(S.house(p, (-3.2, 6.2, 0), .35, 1.9, 1.6, 1.7, seed=12)); big(S.house(p, (2.7, 7.8, 0), -.3, 1.8, 1.6, 1.9, seed=15)); S.lamp(p, (1.7, 1.6, 0)); [S.pine(p, (x, y, 0), s, i) for i, (x, y, s) in enumerate(((-5, 8, 2), (0, 9, 2.4), (5.5, 7, 2.2)))]; bake_join(p); a = C.grandpa(); a.root.location = (-.75, 0, 0); a.root.rotation_euler = (0, 0, .35); g = C.grandma(); c = fl(g, .68); r = rope([(0, 0, 0)] * 5); an = lathe([(.26, 0), (.24, .06), (.12, .12), (.12, .24), (.3, .3), (.3, .42)], mat('#3a3f4e', .35, .2, metal=.8), (-1.45, -.2, 0), None); light('AREA', (-3, -6, 4), 330, '#ffe0c0', 3, (0, 0, 1.6)); light('POINT', (1.7, 1.2, 2.2), 120, '#ffb060', .3); cam = Cam(30); sn = Snow(40, ((-3, 3), (-3, 4), (0, 6)), v=1.); rope([(-1.2, -.18, .15), (-1.05, -.1, .08), (-.85, 0, .12)], .035)
    yarn = ell((0, 0, 0), .13, mat('#ff6a7a', .9, .9, 30, sheen=.6))
    def u(t):
        q = V((.62 + .15 * math.sin(t * 2.4), 0, 2.65 + .1 * math.sin(t * 3.3))); c.location = q; c.rotation_euler = (-.10 + .1 * math.sin(t * 3), .25 * math.sin(t * 2), -.25); g.set(L=(-.55, -.05, .5 + .1 * math.sin(t * 6)), R=(.55, -.1, .62 + .14 * math.sin(t * 12)), fl=(-.16, .1 * math.sin(t * 6), -.24), fr=(.16, -.1 * math.sin(t * 6), -.24), head=(.30, 0, 0)); g.face.set(smile=1, open=.7, wide=.11, brow=.8, lid=.0); a.set(L=(-.1, -.42, .42), R=(.18, -.42, .52), head=(-.32, 0, -.25), torso=(.08, 0, 0)); a.face.set(lid=.28, brow=-.2, smile=0, look=(.3, .7)); bpy.context.view_layer.update(); h = a.hands[1].matrix_world.translation; e = c.matrix_world @ V((0, .1, -.33)); r.set([a.hands[0].matrix_world.translation, h, h.lerp(e, .35) + V((.05 * math.sin(t * 15), 0, 0)), h.lerp(e, .7), e], .03)
        yarn.location = q + V((.85, -.1, .25 * t)); sn.set(t); cam.set((-.1, -5.6 + .3 * t, 1.0), (.0, 0, 1.75), .05)
    return u
def s5(T):   # the rule
    world(stars=0, strength=.22); p = empty(); mw = mat('#4a3a6c', .85, .4, 6); box((0, 1.1, 2), (9, .2, 9), mw, p, bev=0); [box((0, y, -.06), (7, .46, .12), S.wood('#8f5733', 1., .5), p, bev=.02) for y in np.arange(-4, 1.2, .48)]; md = S.wood('#8a3f2c'); mi = mat('#3c4150', .35, .2, 9, metal=.85); mt = S.wood('#553626')
    [box((-.6 + .3 * i, .95, 1.35), (.29, .12, 2.7), md, p, bev=.03) for i in range(5)]; [box((x, .9, 1.4), (.2, .22, 2.95), mt, p, bev=.04) for x in (-.88, .88)]; box((0, .9, 2.85), (2.0, .24, .22), mt, p, bev=.05); [box((0, .87, z), (1.5, .06, .14), mi, p, bev=.02) for z in (.5, 2.45)]
    for z in (.95, 1.2, .72): box((.45, .84, z), (.28, .12, .2), mat('#e0ac3a', .3, .1, metal=.85), p, bev=.05); torus((.45, .84, z + .12), .09, .025, mi, p, (pi / 2, 0, 0))
    for i in range(13): torus((-.7 + .115 * i, .80, 1.42 - .10 * math.sin(pi * i / 12)), .06, .02, mi, p, (pi / 2 if i % 2 else 0, .3, 0), sc=(1.3, 1, 1), s1=18, s2=8)
    bake_join(p); sg = empty((0, .74, 2.05)); [box((0, 0, .26 - .26 * i), (1.72, .08, .25), S.wood('#d9b67c'), sg, (0, (.02, -.015, .012)[i], 0), bev=.03) for i in range(3)]; ink = mat('#b01c24', .6, .2); [text(w, z, ink, (0, -.055, y), sg, ext=.012) for w, z, y in (('NEVER', .36, .27), ('GO OUTSIDE', .215, .02), ('AT MIDNIGHT', .205, -.22))]; [ell((x, -.06, y), .025, mi, sg, seg=10, rings=6) for x in (-.8, .8) for y in (.26, -.26)]
    d = C.Dog(); d.root.location = (.42, -.35, .33); d.root.rotation_euler = (0, 0, 2.2); m = C.milo(); m.root.location = (-.62, -.15, 0); m.root.rotation_euler = (0, 0, .45); light('AREA', (-1.6, -3.4, 3.4), 170, '#ffcf98', 1., (0, .8, 1.5)); light('AREA', (2.4, -1.5, 3), 110, '#86a4ff', 1., (0, .5, 1)); cam = Cam(35)
    def u(t):
        k = t / T; j = max(0, math.sin(t * 9)) * ss(t, 1.4, 1.7) * (1 - ss(t, 2.9, 3.2)); sg.rotation_euler = (0, .03 * math.sin(t * 26) * j, 0); m.face.set(brow=.3, tilt=.2, lid=.05, smile=-.2, open=.35 * abs(math.sin(t * 11)) * (1 - ss(t, 2.9, 3.1)), look=(.5, .2) if t < 2.6 else (.9, -.7)); f = .12 * math.sin(t * 8); m.set(R=(.30, -.36, .62 + f * (t < 2.9)), L=(-.34, -.08, .02), head=(0, .06 * math.sin(t * 5), .12)); m.setcap(-.35, .15, .1, t, .02); m.setscarf(t, (-.1, .3, -1), .35, .01)
        q = ss(t, 1.9, 2.3); d.root.rotation_euler = (0, 0, lerp(2.5, .35, q)); d.set(t, paddle=0, head=(-.55 * (1 - q), .28 * ss(t, 2.4, 2.7), 0), lid=0, wag=1, ear=.05); cam.set((.25 - .2 * k, -5.2 + 1.35 * ss(k), 1.35 + .1 * k), (0, .6, 1.42 + .12 * k), -.02 + .04 * k)
    return u
def facade():
    p = empty(); mw = S.plaster('#bd6f3a'); mt = S.wood('#4f3324'); w, h = 1.7, 1.7
    [box(l, s, mw, p, bev=.02) for l, s in (((-2.35, 0, 0), (3, .3, 8)), ((2.35, 0, 0), (3, .3, 8)), ((0, 0, -2.85), (1.75, .3, 4)), ((0, 0, 2.85), (1.75, .3, 4)))]; [box((x, -.2, 0), (.16, .14, 8), mt, p, bev=.03) for x in (-2.0, 2.0)]; [box((0, -.2, z), (8, .13, .18), mt, p, bev=.03) for z in (-2.1, 2.0)]; box((0, 1.9, 0), (3.6, .1, 3.6), mat('#ffb860', emit=1.1), p, bev=0); [box(l, s, mat('#f7ecd8', .7, .3), p, bev=.03) for l, s in (((0, -.18, .93), (2.0, .2, .16)), ((0, -.24, -.93), (2.1, .42, .16)), ((-.93, -.18, 0), (.16, .2, 1.9)), ((.93, -.18, 0), (.16, .2, 1.9)))]
    for sg in (-1, 1):
        g = empty((sg * 1.03, -.28, 0), p, (0, 0, sg * -.55)); box((sg * .42, 0, 0), (.84, .08, 1.8), S.wood('#2f6f63'), g, bev=.03); [box((sg * .42, -.05, z), (.66, .05, .09), S.wood('#255a50'), g, bev=.02) for z in np.linspace(-.7, .7, 7)]
    ell((0, -.42, -.84), (1.1, .2, .13), S.SNOW(), p); box((0, -.35, 2.12), (8, .5, .2), S.SNOW(), p, bev=.09); cs = ['#ff4a3a', '#ffd040', '#3adf7a', '#4aa8ff', '#ff6ad0']; [ell((x, -.42, 1.86 - .16 * abs(math.sin(x * 1.6))), .06, mat(cs[i % 5], emit=5), p, seg=10, rings=8) for i, x in enumerate(np.linspace(-3.6, 3.6, 26))]; [Tube([(x, -.45, 2.05), (x, -.45, 1.9 - l * .5), (x, -.45, 1.9 - l)], [.05, .035, .006], mat('#d8ecff', .12, .1, coat=1), p, 8, 3) for x, l in ((-2.6, .5), (-1.5, .3), (1.3, .35), (2.2, .55), (2.7, .3))]; bake_join(p)
    light('POINT', (0, 1.0, .5), 55, '#ffb060', .3); light('AREA', (-2.5, -5, 3), 210, '#cfdcff', 2, (0, 0, 0)); light('AREA', (2.5, -4, -2.5), 90, '#ff9ac8', 2, (0, 0, 0))
def s6(T):   # dog floats out
    night(moon=None); facade(); d = C.Dog(); m = C.milo(); m.root.location = (.05, .75, -1.35); cam = Cam(30); sn = Snow(45, ((-2, 2), (-3.5, -.6), (-3, 3)), v=1.)
    def u(t):
        k = t / T; q = ss(t, 0, T * 1.05); d.root.location = V((.05, .1, -.35)).lerp(V((-.35, -2.5, .35)), q); d.root.rotation_euler = (-.25 + .2 * math.sin(t * 2), .35 * math.sin(t * 1.7), .45 * math.sin(t * 1.3)); d.set(t, 1, (-.15, .2 * math.sin(t * 3), 0), ear=.7, wag=1.3, lid=-.2, sp=11)
        w = ss(t, .75, 1.05); m.root.location = (.05, .75 - .55 * w, -1.30 + .22 * w); m.face.set(lid=lerp(.55, -.9, w), brow=1.4 * w, tilt=.9, open=.95 * w, round=.75, smile=0, wide=.12, look=(-.2, .1)); m.set(L=(-.52, -.2 - .15 * w, .30 + .25 * w), R=(.52, -.2 - .15 * w, .30 + .25 * w), head=(.05, 0, .1 * math.sin(t * 9) * w)); m.setcap(.1, -.1 * w, .4 + .6 * w, t); m.setscarf(t, (.3, -.3, .8), .4); sn.set(t); cam.set((.35 - .5 * k, -5.0 - .5 * k, .25), (-.05, 0, .05 + .1 * k), .03 * math.sin(t))
    return u
def s7(T):   # jump
    night(moon=None); facade(); m = C.milo(); c = fl(m, .80); cam = Cam(24); sn = Snow(50, ((-2, 2), (-2.3, -.6), (-3, 3)), v=1.2)
    def u(t):
        q = eo(t, .12, T + .15); c.location = V((0, .4, -.75)).lerp(V((.12, -3.05, .55)), q) + V((0, 0, .5 * math.sin(pi * q))); c.rotation_euler = (lerp(.1, .95, q), .15 * q, .1); m.set(L=(-.5, -.3, .62), R=(.42, -.38, .72), fl=(-.2, .22 * q, -.24), fr=(.2, .10 * q, -.32), head=(-.65 * q, 0, 0)); m.face.set(open=.95, smile=.9, wide=.135, brow=1, tilt=.4, lid=-.5); m.setcap(0, .5, .4, t); m.setscarf(t * 1.5, (0, .8, .5), .6); sn.set(t); cam.set((-.2, -4.7, -.35 + .2 * t), (0, 0, .15 + .3 * q), -.08 + .1 * t)
    return u
def s8(T):   # over the bakery
    S.STEEP[0] = True
    night(moon=(-14, 60, 26), mr=9); town(); m = C.milo(); c = fl(m, .80); br = [Tube([(-.18, 0, 0), (0, 0, .03), (.18, 0, 0)], [.07, .12, .07], mat('#d08a3e', .5, .5, 8, coat=.3), None, 12, 5) for _ in range(7)]; light('AREA', (4, -6, 9), 420, '#ffe0c0', 3, (3, 0, 5)); cam = Cam(25); sn = Snow(60, ((-1, 7), (-6, 2), (2, 9)), v=1.)
    def u(t):
        k = t / T; p = V((1.9 + 1.0 * t, -2.5 - .25 * t, 5.0 + .1 * math.sin(t * 4))); c.location = p; c.rotation_euler = (.95, .2 * math.sin(t * 3), .95); a = math.sin(t * 6); m.set(L=(-.55, -.12 - .1 * a, .45 + .2 * a), R=(.55, -.12 - .1 * a, .45 + .2 * a), fl=(-.16, .1 * a, -.32), fr=(.16, -.1 * a, -.32), head=(-.85, .0, -.45 + .1 * a)); m.face.set(open=.8, smile=1, brow=.8, lid=-.3, look=(0, 0)); m.setcap(0, .5, .35, t); m.setscarf(t * 1.4, (0, .5, .8), .6)
        for i, b in enumerate(br): b.o.location = (4.35 + .45 * math.sin(i * 2.4), -.6 + .5 * math.cos(i * 1.9), 2.9 + .38 * i + .9 * t - (.0 if i else .2)); b.o.rotation_euler = (t * 1.2 + i, i + t, t)
        sn.set(t); cam.set((2.6 + .7 * k, -6.9, 6.7), (2.9 + .6 * k, -.6, 3.9), .06 - .1 * k)
    return u
def s9(T):   # church
    S.STEEP[0] = True
    night(moon=(-24, 60, 24), mr=11); town(); m = C.milo(); c = fl(m, .80); light('AREA', (4, 5, 9), 330, '#ffe0c0', 2.5, (.9, 10.6, 6)); cam = Cam(30); sn = Snow(50, ((-3, 4), (5, 11), (3, 10)), v=1.); ch = V((1.0, 10.7, 6.05))
    def u(t):
        a = -2.4 + 3.4 * t; o = V((math.cos(a), math.sin(a), 0)) * .95; c.location = ch + o + V((0, 0, .15)); c.rotation_euler = (.35, .9 * math.cos(a) * -1, .25 * math.sin(a)); m.set(L=(-.42, -.1, .62), R=(.42, -.1, .62), fl=(-.2, .12, -.3), fr=(.2, .0, -.33), head=(-.1, 0, 0)); m.face.set(open=.95, smile=1, brow=1, lid=-.6, wide=.13); m.setcap(-.4 * math.sin(a), .3, .6, t); m.setscarf(t * 1.5, (math.sin(a), .4, .3), .6); sn.set(t); cam.set((3.3 - .3 * t, 6.0, 5.3), (1.0, 10.6, 5.85), -.12 + .12 * t)
    return u
def s10(T):   # Bob
    night(moon=(-3, 60, 14), mr=13, aur=.35); p = empty(); [S.house(p, (x, 13, -7.5), 0, 2.4, 2, h, seed=30 + i) for i, (x, h) in enumerate(((-7, 2.6), (-4, 3.2), (-1, 2.5), (2, 3.3), (5, 2.7), (8, 3)))]; S.snow_ground(p, 26, 3).location = (0, 13, -7.5); [S.pine(p, (x, 9.5, -7.5), 1.4, x) for x in (-6, -2, 3, 6)]; bake_join(p); c0 = empty(); w = mat('#f4f6fa', .18, .06, 5, coat=1, var=.02)
    lathe([(.30, -.62), (.30, -.55), (.17, -.45), (.17, -.25), (.33, -.05), (.40, .05), (.40, .10), (.30, .10)], w, parent=c0, sc=(1, 1.12, 1), seg=40); torus((0, 0, .12), .33, .07, mat('#d9a55c', .45, .5, 7, coat=.4), c0, sc=(1, 1.14, .6)); box((0, .52, .42), (.78, .30, .72), w, c0, bev=.08); box((0, .52, .82), (.86, .38, .1), w, c0, bev=.045); Tube([(.42, .45, .7), (.47, .38, .7), (.47, .28, .69)], [.03, .025, .035], mat('#e0ac3a', .25, 0, metal=.9), c0, 10, 4); Tube([(0, .5, -.3), (.05, .7, -.6), (.0, .75, -.95), (.12, .7, -1.2)], [.07, .07, .07, .08], mat('#9aa0ac', .3, .1, metal=.9), c0, 12, 5)
    b = C.bob(c0); b.root.location = (0, .06, -.23); nw = empty((0, -.62, .55), c0, (-.35, 0, 0)); pp = mat('#efe8d8', .85, .3, 9); [box((sg * .22, 0, 0), (.44, .015, .56), pp, nw, (0, 0, sg * -.22), bev=.006) for sg in (-1, 1)]; [text('NEWS', .15, mat('#222228', .8, 0), (0, -.07, .18), nw, ext=.002)]; [box((sg * .22, -.045, .03 - .09 * i), (.32, .006, .03), mat('#8a8a90', .8, 0), nw, (0, 0, sg * -.22), bev=.002) for sg in (-1, 1) for i in range(3)]
    ro = empty(); torus((0, 0, 0), .10, .075, mat('#ffffff', .9, .3, 9, sheen=.4), ro, (0, pi / 2, 0)); rib = Tube([(0, 0, 0)] * 8, .06, mat('#ffffff', .9, .3, 9, sheen=.4, key='tp'), None, 10, 5); m = C.milo(); mc = fl(m, .80); light('AREA', (-3, -6, 3), 380, '#ffe0c8', 2.5, (0, 0, .5)); light('AREA', (3, 3, 3), 260, '#7fa8ff', 2, (0, 0, .5)); cam = Cam(34); sn = Snow(50, ((-3, 3), (-3, 5), (-3, 4)), v=.8); duck = empty(); my = mat('#ffd23a', .4, .1, coat=.5); ell((0, 0, 0), (.16, .2, .13), my, duck); ell((0, -.12, .15), .11, my, duck); ell((0, -.24, .13), (.06, .07, .025), mat('#f0762a', .5, 0), duck); [ell((sg * .06, -.2, .19), .02, mat('#111111', .2, 0), duck, seg=10, rings=8) for sg in (-1, 1)]
    def u(t):
        k = t / T; c0.location = (.12 * math.sin(t * 1.4), 0, -.15 + .12 * math.sin(t * 2)); c0.rotation_euler = (.16 * math.sin(t * 1.5), -.30 + .28 * t, .28 * math.sin(t * .9)); lk = ss(t, 1.0, 1.25); n = math.sin(t * 7); b.set(L=(-.33, -.60, .34), R=(.33, -.60, .34), fl=(-.2, -.52 + .04 * n, -.28), fr=(.2, -.52 - .04 * n, -.28), khint=(0, -.4, 1), head=(.18 * (1 - lk), 0, .1 * math.sin(t * 5) * lk)); b.face.set(lid=lerp(.35, -.8, lk), brow=1.3 * lk, tilt=.8 * lk, look=(0, lerp(-.9, 0, lk)), open=.75 * lk * abs(math.cos(t * 5)), round=.7, smile=0); nw.location = (0, -.68, .50 - .14 * lk)
        ro.location = (.95 + .1 * t, -.2, .1 + .25 * math.sin(t)); ro.rotation_euler = (t * 5, .3, .2); rib.set([ro.location + V((-.05 * i, .02 * i, .24 * i + 0)) + V((.16 * math.sin(i * .9 - t * 5) * min(1, i * .4), .05, 0)) for i in range(8)], [.05] * 7 + [.03]); rib.o.scale = (1, 1, 1); duck.location = (-1.0, -.3, -.75 + .3 * t); duck.rotation_euler = (t, .5 * t, .6)
        q = ss(t, .1, T); mc.location = V((2.9, 2.4, -.7)).lerp(V((-2.7, 2.6, 2.2)), q); mc.rotation_euler = (.3, 1.0 - .4 * q, .1); a = math.sin(t * 9); m.set(L=(-.5, -.15, .45), R=(.45, -.1, .62 + .12 * a), fl=(-.16, .1 * a, -.3), fr=(.16, -.1 * a, -.3)); m.face.set(smile=1, open=.6, look=(0, -.3), brow=.5); m.setcap(.4, .1, .4, t); m.setscarf(t, (.9, .2, -.3), .6); sn.set(t); cam.set((.1, -6.0 + .8 * ss(k), .35), (-.05, 0, .25), .04 * math.sin(t))
    return u
def s11(T):   # hug
    night(moon=(4, 60, 10), mr=15, aur=.4); m = C.milo(); c = fl(m, .80); d = C.Dog(); d.root.scale = (.86,) * 3; light('AREA', (-3, -5, 3), 260, '#ffe0c8', 2, (0, 0, .3)); light('AREA', (3, 3, 2), 260, '#8fb0ff', 2, (0, 0, .3)); cam = Cam(36); sn = Snow(60, ((-2, 2), (-1.2, 4), (-2, 3)), v=.8); S.cloud_sea(None, S.cloud_meshes(), 90, 200, z=-13, s=(5, 10))
    def u(t):
        k = t / T; q = back(t, 0, .35, 2); r = .5 - .5 * k; c.location = (0, 0, .1); c.rotation_euler = (.1, .22 * math.sin(t * 4), -.45 + .5 * k); m.set(L=(-.12, -.52, .22), R=(.30, -.50, .12), fl=(-.2, -.12, -.27), fr=(.2, .12, -.28), head=(.02, -.16, .1)); m.face.set(lid=.12, look=(-.35, -.35), smile=1.1, open=.75, brow=.7, wide=.12); m.setcap(-.35, .2, .6, t); m.setscarf(t, (.8, .5, .5), .6); bpy.context.view_layer.update(); w = c.matrix_world @ V((lerp(1.1, .06, q), -.46, -.40)); d.root.location = w; d.root.rotation_euler = (-.75, .25, c.rotation_euler.z - .95); d.set(t, .8, (.35, .1 * math.sin(t * 14), .45), ear=.4, wag=1.6, lid=.0); sn.set(t); cam.set((.15, -4.1 + .4 * k, .15), (.1, 0, .12), .08 - .12 * k)
    return u
def ledge(p, w=9, back_=True):
    """snowy cliff edge: ground y>0, void y<0"""
    rg = random.Random(3); ms = mat('#5d4a5e', .85, 1., 2.6, var=.35); V_, F = [], []; n = 60
    prof = [(9, .06), (3, .04), (.7, .02), (.12, -.03), (-.02, -.18), (.02, -.35)]
    for i in range(n): x = -w + 2 * w * i / (n - 1); o = .28 * mnoise.noise(V((x * .6, 0, 0))) ; V_ += [(x, y + (o if y < 2 else 0), z) for y, z in prof]
    m_ = len(prof); F = [(i * m_ + j, (i + 1) * m_ + j, (i + 1) * m_ + j + 1, i * m_ + j + 1) for i in range(n - 1) for j in range(m_ - 1)]; from lib import _mk; o = bpy.data.objects.new('led', _mk('l', V_, F)); o.data.materials.append(S.SNOW()); link(o, p)
    for i in range(120): x = rg.uniform(-w, w); z = rg.uniform(.95, 3.8); r = rg.uniform(.35, .8); ell((x, .55 + z * .35, -z), (r, r * .8, r * .7), ms, p, (rg.uniform(0, 3), rg.uniform(0, 3), 0), 26, 16)
    box((0, 1.75, -2.7), (2 * w, 1.6, 4.9), ms, p, bev=.2)
    for i in range(9): x = rg.uniform(-w * .6, w * .6); l = rg.uniform(.25, .7); Tube([(x, .1, -.2), (x, .1, -.2 - l * .5), (x, .1, -.2 - l)], [.07, .045, .008], mat('#d8ecff', .12, .1, coat=1), p, 8, 3)
def fence(p, xs, y=.35):
    mw = S.wood('#74492e')
    for x in xs: box((x, y, .4), (.13, .13, .85), mw, p, (0, .04 * math.sin(x * 9), 0), bev=.03); ell((x, y, .85), (.1, .1, .05), S.SNOW(), p)
    [box(((xs[0] + xs[-1]) / 2, y - .08, z), (xs[-1] - xs[0] + .5, .05, .11), mw, p, (0, .015, 0), bev=.02) for z in (.3, .62)]
def big(g, k=1.9): g.scale = (k,) * 3; return g
def backtown(p, y=5, seed=0):
    rg = random.Random(seed); [big(S.house(p, (x, y + rg.uniform(.6, 2.2), 0), rg.uniform(-.25, .25), 1.9, 1.7, rg.uniform(1.7, 2.4), seed=seed * 9 + i)) for i, x in enumerate((-9.6, -5.4, -1.7, 2.4, 6.4, 10.4))]; big(S.church(p, (4.4, y + 9, 0), -.1)); [S.pine(p, (x, y - 1.2, 0), s, i) for i, (x, s) in enumerate(((-4.9, 1.2), (-2.4, 1.0), (2.7, 1.1), (5.3, 1.3)))]; [S.lamp(p, (x, y - 1.6, 0)) for x in (-3, 3.4)]; light('POINT', (-1, y - 2.2, 2), 160, '#ffb060', .4); light('POINT', (3, y - 2.2, 2), 130, '#ffb060', .4)
def s12(T):   # over the edge, from behind (void at y<0 → camera looks -Y : rotate set by pi)
    world(aurora=.5); S.moon(None, (-9, 100, 27), 20, 1.3); light('SUN', (-4, 12, 8), 2.6, '#b8ccff', .05, (0, 0, 0)); src = S.cloud_meshes(); S.cloud_sea(None, src, 130, 420, z=-20, s=(5, 12)); p = empty(rot=(0, 0, pi)); ledge(p); fence(p, [-2.6, -1.7, -.8]); fence(p, [1.6, 2.5, 3.4]); bake_join(p); m = C.milo(); m.root.location = (-.12, -.42, .02); m.root.rotation_euler = (0, 0, pi + .15); d = C.Dog(); light('AREA', (-3, -5, 4), 200, '#ffc890', 2, (0, 0, .6)); cam = Cam(24, 0); sn = Snow(60, ((-3, 3), (-3, 8), (-6, 5)), v=1.4)
    def u(t):
        k = t / T; st = ss(t, .1, 1.5); m.root.location = (-.12, -1.9 + 1.55 * st, .04 + .03 * abs(math.sin(t * 9)) * (1 - st)); b = ss(t, 1.7, 2.3); w = math.sin(t * 9) * (1 - ss(t, 1.3, 1.6)); m.set(L=(-.48, -.15 + .15 * w, .10 + .15 * b), R=(.48, -.15 - .15 * w, .10 + .15 * b), fl=(-.13, -.16 * w, -.34 + .05 * max(0, w)), fr=(.13, .16 * w, -.34 + .05 * max(0, -w)), torso=(.42 * b, 0, 0), head=(.25 * b, 0, 0)); m.setcap(.15, .1, .8, t); m.setscarf(t, (.4, .6, .9), .6); d.root.location = (.72, -1.9 + 1.5 * st, .34); d.root.rotation_euler = (.12 * b, 0, pi - .2); d.set(t, 1 - st, (.35 * b, 0, 0), ear=.4, wag=.8 * (1 - b)); sn.set(t); e = ss(t, 1.3, T); cam.set((.1, -5.2 + 2.6 * e, 1.5 + 2.4 * e), (0, 2.2 + 1.0 * e, .7 - 4.4 * e), .02)
    return u
def s13(T):   # faces peeking
    night(moon=None, sun=1.); p = empty(); ledge(p); backtown(p, 4.5, 3); bake_join(p); m = C.milo(); d = C.Dog(); light('AREA', (-1.5, -3.5, -2.5), 120, '#bfd4ff', 2, (0, 0, .5)); light('AREA', (2.5, -3, 2.5), 90, '#ffc8a0', 1.5, (0, 0, .5)); cam = Cam(26); sn = Snow(70, ((-1.8, 1.8), (-1.2, -.2), (-3, 3)), r=(.010, .024), v=2.6)
    def u(t):
        k = t / T; m.root.location = (-.35, .50, .02); w = ss(t, .1, .4); m.set(torso=(.62, 0, 0), L=(-.30, -.26, .02), R=(.36, -.26, .02), fl=(-.13, .3, -.2), fr=(.13, .3, -.2), head=(.0, .06 * math.sin(t * 5), .05)); m.face.set(lid=-.9, brow=1.3 * w, tilt=1, look=(.25 * math.sin(t * 6), -.7), open=.5 * w, round=.8, smile=0); m.setcap(.1, .0, 1, t, .08); m.setscarf(t * 1.4, (.6, .2, 1), .5); d.root.location = (.58, .55, .36); d.root.rotation_euler = (.35, 0, -.15); d.set(t, 0, (.35, .15 * math.sin(t * 3), .2), ear=.9, lid=-.5, look=(0, -.8), wag=0); sn.set(t); cam.set((.0, -2.9, -.75 + .1 * k), (.05, .15, .78), .05)
    return u
def s14(T):   # the eye
    world(aurora=0, strength=.7); w = S.Whale(town=False, gn=120); p, _ = w.surf(.165, .03, -1); light('AREA', (p[0] - 3, p[1] - 5, p[2] + 3), 420, '#cfe0ff', 2.5, p); light('AREA', (p[0] + 3.5, p[1] - 3, p[2] - 2.5), 160, '#ff8ac0', 2, p); m = C.milo(); c = fl(m, .80); d = C.Dog(); c.scale = (.11,) * 3; d.root.scale = (.11,) * 3; cam = Cam(38); sn = Snow(50, ((p[0] - 1, p[0] + 1), (p[1] - 2.4, p[1] - .6), (p[2] - 1.4, p[2] + 1.4)), r=(.004, .010), v=.7)
    def u(t):
        k = t / T; o = back(t, .55, .85, 1.); w.set(lid=lerp(1.0, .02, o), look=(lerp(0, .25, ss(t, 1.0, 1.2)), lerp(0, -.35, ss(t, 1., 1.2)))); c.location = (p[0] + .22, p[1] - .95, p[2] - .52); c.rotation_euler = (.1, .1 * math.sin(t * 3), pi - .3); m.set(L=(-.5, -.1, .5), R=(.5, -.1, .5), head=(-.35, 0, 0)); m.setcap(.1, .2, .7, t); d.root.location = (p[0] + .38, p[1] - .97, p[2] - .55); d.root.rotation_euler = (0, 0, pi); d.set(t, 1); sn.set(t); cam.set((p[0] + .02, p[1] - 3.35 + .55 * ss(k), p[2] - .03), (p[0], p[1], p[2] - .04), .03 * math.sin(t * 2))
    return u
def sky(cl=True, z=-22, aur=.55, n=380, moon=(26, 150, 46), mr=24, seed=3):
    world(aurora=aur); S.moon(None, moon, mr, 1.35); light('SUN', (0, 0, 9), 2.0, '#a8c4ff', .06, (-3, 5, 2)); src = S.cloud_meshes(); return S.cloud_sea(None, src, 130, n, z=z, seed=seed) if cl else src
def s15(T):   # reveal
    sky(); w = S.Whale(); p, _ = w.surf(.165, .03, -1); light('AREA', (-14, -26, 10), 9000, '#ffa0cc', 14, (0, 0, 0)); light('AREA', (18, 20, 14), 12000, '#9fd0ff', 12, (0, 0, 2)); k1 = light('AREA', (p[0] - 3, p[1] - 5, p[2] + 3), 300, '#dfe8ff', 2.5, p); m = C.milo(); c = fl(m, .80); d = C.Dog(); c.scale = (.11,) * 3; d.root.scale = (.11,) * 3; cam = Cam(30)
    def u(t):
        k = t / T; w.root.rotation_euler = (0, lerp(0, -.16, ss(k)), lerp(0, .72, ss(k, .1, 1))); w.set(bend=.25 * math.sin(t * 1.1), wag=.28 * math.sin(t * 1.5), flip=.35 * math.sin(t * 1.5 + 1), lid=1 if 1.0 < t < 1.12 else .05, look=(.25 - .2 * ss(k), -.35 + .3 * ss(k))); bpy.context.view_layer.update(); e = w.eyes[0][0].matrix_world.translation; c.location = e + V((.22, -.75, -.50)); c.rotation_euler = (.1, 0, pi - .3); m.set(L=(-.5, -.1, .5), R=(.5, -.1, .5), head=(-.35, 0, 0)); d.root.location = e + V((.38, -.77, -.53)); d.root.rotation_euler = (0, 0, pi); d.set(t); z = ss(t, .15, T * .98) ** .85; D = 2.7 * (26 / 2.7) ** z; tg = e.lerp(V((0, 0, 1.0)), ss(z, .1, .9)); cam.set(tg + V((-.18 * D * z, -D, -.05 * D + .16 * D * z)), tg, .06 * (1 - z))
    return u
def burst(src, n, seed=5):
    rg = random.Random(seed); return [(instance(rg.choice(src), (0, 0, -99), sc=1), rg.uniform(0, 2 * pi), rg.uniform(.4, 1.), rg.uniform(.5, 1.), rg.uniform(.5, 1.3)) for _ in range(n)]
def s16(T):   # breach
    world(aurora=.55); S.moon(None, (6, 150, 34), 26, 1.35); light('SUN', (0, 0, 9), 2.0, '#a8c4ff', .06, (-3, 5, 2)); src = S.cloud_meshes(); S.cloud_sea(None, src, 130, 420, z=-14, seed=5, hole=(-3, -34, 13)); w = S.Whale(); light('AREA', (-14, -28, 14), 11000, '#ffa0cc', 14, (0, 0, 4)); light('AREA', (18, 20, 14), 12000, '#9fd0ff', 12, (0, 0, 4)); B = burst(src, 34); cam = Cam(28)
    def u(t):
        k = t / T; q = .10 + .52 * k; X = lerp(15, -17, q); f = lambda q: -20 + 32 * (4 * q * (1 - q)); z = f(q); sl = math.atan2(f(q + .01) - f(q - .01), .02 * 32); w.root.location = (X, 0, z); w.root.rotation_euler = (0, sl, 0); w.set(bend=lerp(-.55, .55, ss(k)), wag=.45 * math.sin(t * 3.2), flip=.5 * math.sin(t * 2.2), lid=.1)
        for o, a, sp, up, s in B: l = max(0, t - .45); r = 3 + 9 * sp * eo(l, 0, 2.2); zz = -12 + 15 * up * l - 5.2 * l * l; o.location = (9 + r * math.cos(a), r * math.sin(a) * .8, zz if t > .45 else -30); s_ = s * 1.7 * (1 - .5 * ss(l, .6, 2.6)); o.scale = (s_,) * 3; o.rotation_euler = (l * 2 * sp, l, a)
        cam.set((-4 + 2 * k, -33, -3.0 + 3 * k), (lerp(8, -1.0, ss(k)), 0, lerp(-3, 8.0, ss(k))), .05 - .08 * k)
    return u
def s17(T):   # free fall on the back
    world(aurora=.4); S.moon(None, (30, 120, 30), 20, 1.3); light('SUN', (0, 0, 9), 2.0, '#a8c4ff', .06, (-3, 5, 2)); src = S.cloud_meshes(); w = S.Whale(houses=30); w.root.rotation_euler = (0, -.62, 0); light('AREA', (-10, -16, 14), 4500, '#ffb0cc', 10, (0, 0, 2)); rg = random.Random(2); C_ = [(instance(rg.choice(src), (0, 0, 0), (0, 0, rg.uniform(0, 6)), rg.uniform(1.2, 3.8)), rg.uniform(-26, 26), rg.uniform(6, 34), rg.uniform(0, 60)) for _ in range(46)] + [(instance(rg.choice(src), (0, 0, 0), (0, 0, rg.uniform(0, 6)), rg.uniform(.5, .9)), rg.choice((-1, 1)) * rg.uniform(4, 8), rg.uniform(-9, -6), rg.uniform(0, 60)) for _ in range(6)]; bg = S.cloud_sea(None, src, 130, 300, z=-34, seed=8); cam = Cam(30); fx = [S.car(None, (0, 0, 0)), gift((0, 0, 0), '#e0483a', .7), gift((0, 0, 0), '#4a7fe0', .6)]; cw = C.Cow(); cw.root.scale = (.55,) * 3
    for f in fx: f.scale = (.5,) * 3
    def u(t):
        k = t / T; w.set(bend=.55, wag=.4 * math.sin(t * 4), flip=.7 + .3 * math.sin(t * 6), lid=.1); w.root.location = (0, 0, .3 * math.sin(t * 5))
        for o, x, y, z in C_: o.location = (x - .5 * t * 14 * .3, y, -26 + (z + 34 * t) % 60)
        for o in bg: pass
        for i, f in enumerate(fx + [cw.root]): f.location = (-2.6 + 1.7 * i, -1.6 + .4 * i, 5.6 + .5 * math.sin(i * 2) + .5 * t + (0 if i < 3 else .2)); f.rotation_euler = (t * 1.5 + i, t, i + t)
        cw.set(t, 1, lid=0); cam.set((-7.5 + 1.2 * k, -13.5, 8.6), (-.6, 0, 2.4), .22 - .08 * k)
    return u
def s18(T):   # why?
    world(aurora=.45); S.moon(None, (9, 60, 9), 11, 1.3); light('SUN', (-4, 6, 8), 2.2, '#b8ccff', .05, (0, 0, 0)); p = empty(); ledge(p); fence(p, [-1.9, -1.1]); bake_join(p); src = S.cloud_meshes(); S.cloud_sea(None, src, 90, 160, z=-6, seed=6, rmin=22, s=(4, 9)); m = C.milo(); d = C.Dog(); light('AREA', (-2.5, -4.5, 3), 190, '#ffdcc0', 1.6, (0, 0, .8)); light('AREA', (3, 2.5, 2.5), 150, '#8fb0ff', 1.6, (0, 0, .8)); cam = Cam(38); sn = Snow(50, ((-2, 2), (-.7, 4), (-1, 3)), v=1.)
    def u(t):
        k = t / T; m.root.location = (-.22, .5, .015); m.root.rotation_euler = (0, 0, .12); a = math.sin(t * 16) * .03; m.set(R=(.40 + a, -.10, .74 + a), L=(-.36, -.1, .02), head=(.0, lerp(0, .22, ss(t, .1, .5)), -.1)); m.face.set(look=(.55, .75), brow=.7, tilt=.5, smile=.05, open=.18 * abs(math.sin(t * 9)), round=.5, lid=0); m.setcap(-.3, .2, .6, t); m.setscarf(t, (-.8, .4, .5), .5); d.root.location = (.62, .35, .31); d.root.rotation_euler = (0, 0, -.35); d.set(t, 0, (-.12, -.35 * back(t, .5, .8), .1), ear=.25, look=(-.3, .1), wag=.5); sn.set(t); cam.set((.1, -3.6 + .3 * k, .8), (.08, .4, .86), -.03)
    return u
PINK = dict(back='#a8447e', belly='#ffe6d0', glow='#ffe37a', seed=4)
def s19(T):   # far away
    world(aurora=.6); S.moon(None, (0, 130, 27), 27, 1.3); light('SUN', (-6, 14, 8), 2.4, '#b8ccff', .05, (0, 0, 0)); src = S.cloud_meshes(); S.cloud_sea(None, src, 140, 420, z=-14, s=(5, 12)); p = empty(rot=(0, 0, pi)); ledge(p); fence(p, [-3.4, -2.5, -1.6]); bake_join(p); m = C.milo(); m.root.location = (-.35, -.42, .04); m.root.rotation_euler = (0, 0, pi - .1); d = C.Dog(); d.root.location = (.45, -.45, .36); d.root.rotation_euler = (0, 0, pi + .1); w = S.Whale(**PINK, houses=20); w.root.scale = (1.35,) * 3; light('AREA', (-10, 30, 30), 26000, '#ffc0d8', 16, (0, 80, 12)); light('AREA', (-2, -4, 3), 140, '#ffc890', 2, (0, 0, .6)); cam = Cam(33); sn = Snow(50, ((-3, 3), (-2, 8), (-2, 5)), v=1.2)
    def u(t):
        k = t / T; q = lerp(.20, .62, k); f = lambda q: -24 + 48 * (4 * q * (1 - q)); w.root.location = (lerp(-26, 24, q), 88, f(q)); w.root.rotation_euler = (0, -math.atan2(f(q + .01) - f(q - .01), .02 * 50), pi); w.set(bend=lerp(-.4, .6, k), wag=.4 * math.sin(t * 3), flip=.4 * math.sin(t * 2)); pt = ss(t, .5, .75); m.set(R=(.42, -.42 * pt - .05, .10 + .50 * pt), L=(-.42, -.05, .05), head=(-.12, 0, 0)); m.setcap(.2, .15, .7, t); m.setscarf(t, (.7, .4, .5), .6); d.set(t, 0, (-.2, 0, 0), ear=.4, wag=1.6 * pt); sn.set(t); cam.set((.05, -4.6 + .5 * k, 1.0), (0, 2, 1.72 + .25 * k), .0)
    return u
def s20(T):   # pink whale close
    world(aurora=.55); S.moon(None, (-30, 150, 40), 22, 1.35); light('SUN', (0, 0, 9), 2.0, '#a8c4ff', .06, (-3, 5, 2)); src = S.cloud_meshes(); S.cloud_sea(None, src, 130, 380, z=-22, seed=9); w = S.Whale(**PINK, houses=30); light('AREA', (14, -26, 10), 9000, '#ffd0a0', 14, (0, 0, 0)); light('AREA', (-18, 20, 14), 12000, '#b0a8ff', 12, (0, 0, 2)); cam = Cam(30)
    def u(t):
        k = t / T; w.root.rotation_euler = (0, lerp(-.25, .12, k), pi - .55); w.root.location = (-1.5 * k, 0, .6 * math.sin(t)); w.set(bend=.45, wag=.4 * math.sin(t * 2.6), flip=.5 * math.sin(t * 2.2), lid=1 if 1.2 < t < 1.33 else .05, look=(-.1, 0)); cam.set((4 - 3 * k, -29 + 6 * ss(k), -2 + 4 * k), (0, 0, 1.0), -.06 + .08 * k)
    return u
def s21(T):   # girl
    world(aurora=.5); S.moon(None, (-10, 60, 17), 9, 1.3); light('SUN', (-4, 6, 8), 2.0, '#b8ccff', .05, (0, 0, 0)); p = empty(); ledge(p); backtown(p, 4.2, 7); fence(p, [-2.2, -1.4]); fence(p, [1.3, 2.1]); bake_join(p); g = C.girl(); light('AREA', (2.5, -5, 3.2), 230, '#ffdcc0', 1.8, (0, 0, .8)); light('AREA', (-3, 2.5, 2.5), 150, '#ff9ad0', 1.6, (0, 0, .8)); cam = Cam(32); sn = Snow(60, ((-2.5, 2.5), (-.7, 4), (-1, 4)), v=1.)
    def u(t):
        k = t / T; hop = abs(math.sin(t * 7)) * .10 * ss(t, .9, 1.1); g.root.location = (0, .55, .015 + hop); a = math.sin(t * 13) * ss(t, .7, 1.); g.set(R=(.46 + .14 * a, -.1, .70), L=(-.42, -.1, .10 + .4 * hop), head=(-.03, .1 * a, 0), torso=(0, .04 * a, 0)); g.face.set(smile=1.1, open=.85 * ss(t, .7, .9), wide=.12, brow=.8, lid=.9 if 1.9 < t < 2.02 else -.1, look=(0, .1)); g.setscarf(t, (-.8, .4, .5), .6); sn.set(t); cam.set((.25 - .2 * k, lerp(-7.2, -3.6, eo(t, .0, 1.5)), 1.05), (0, .4, lerp(1.2, .93, eo(t, 0, 1.5))), .03 * math.sin(t))
    return u
def sA(T):   # I waved back!
    world(aurora=.5); S.moon(None, (10, 60, 17), 9, 1.3); light('SUN', (4, 6, 8), 2.0, '#b8ccff', .05, (0, 0, 0)); p = empty(); ledge(p); backtown(p, 4.4, 5); fence(p, [-2.3, -1.5]); fence(p, [1.5, 2.3]); bake_join(p); m = C.milo(); d = C.Dog(); light('AREA', (-2.5, -5, 3.2), 230, '#ffdcc0', 1.8, (0, 0, .8)); light('AREA', (3, 2.5, 2.5), 150, '#8fb0ff', 1.6, (0, 0, .8)); cam = Cam(31); sn = Snow(60, ((-2.5, 2.5), (-.7, 4), (-1, 4)), v=1.)
    def u(t):
        k = t / T; l = t + .2; hop = abs(math.sin(l * 8)) * .17; a = math.sin(l * 17); m.root.location = (-.22, .5, .015 + hop); m.root.rotation_euler = (0, .05 * a, .08); m.set(L=(-.44 - .16 * a, -.12, .74), R=(.44 + .16 * a, -.12, .74), fl=(-.15, .05, -.33 + .8 * hop), fr=(.15, -.05, -.33 + .5 * hop), head=(-.06, .10 * a, 0)); m.face.set(smile=1.15, open=.95, wide=.12, brow=.9, lid=-.2, look=(0, .15)); m.setcap(-.3, .3, .6, t); m.setscarf(t, (-.8, .4, .6), .7)
        dh = abs(math.sin(l * 8 + 1.2)) * .22; d.root.location = (.72, .4, .31 + dh); d.root.rotation_euler = (-.35, 0, -.35); d.set(t, .9, (.1, .1 * a, .1), ear=.5 + 2 * dh, wag=1.8, sp=20); sn.set(t); cam.set((.30 - .15 * k, lerp(-5.0, -3.9, ss(k)), .72), (.10, .4, 1.0), .035 * math.sin(l * 4))
    return u
def sB(T):   # jump to her town, from behind
    world(aurora=.6); S.moon(None, (-16, 130, 25), 17, 1.35); light('SUN', (-6, 14, 8), 2.4, '#b8ccff', .05, (0, 0, 0)); src = S.cloud_meshes(); S.cloud_sea(None, src, 140, 420, z=-14, s=(5, 12)); p = empty(rot=(0, 0, pi)); ledge(p); fence(p, [-2.8, -2.0, -1.2]); bake_join(p); m = C.milo(); d = C.Dog(); d.root.location = (-.75, -.55, .36); w = S.Whale(**PINK, houses=20); w.root.scale = (1.5,) * 3; light('AREA', (-10, 30, 30), 30000, '#ffc0d8', 16, (6, 70, 10)); light('AREA', (-2, -4, 3), 160, '#ffc890', 2, (0, 0, .8)); R = rope([(0, 0, 0)] * 7, .035); mr = mat('#e0b878', .85, .9, 26); [torus((0, 0, .02 + .06 * i), .27, .036, mr, m.torso, (.04 * i, .03, 0), sc=(1, .9, 1)) for i in range(3)]; cam = Cam(30); sn = Snow(60, ((-3, 3), (-2, 10), (-2, 6)), v=1.2)
    def u(t):
        k = t / T; w.root.location = (5 - 3 * k, 68, 6 + 3 * math.sin(k * 2)); w.root.rotation_euler = (0, .16 - .3 * k, pi - .25); w.set(bend=.3 * math.sin(t * 2), wag=.4 * math.sin(t * 3), flip=.4 * math.sin(t * 2.4)); r = ss(t, 0, .55); f = max(0, (t - .55) / (T - .55)); fj = ss(f, 0, .25); st = math.sin(t * 21) * (1 - fj)
        m.root.location = (-.1 + .9 * f, -2.7 + 2.5 * min(1, t / .55) + 6.5 * f, .04 + .06 * abs(st) * (t < .55) + 3.4 * f - .9 * f * f); m.root.rotation_euler = (.62 * fj, .12 * math.sin(t * 3) * fj, pi - .08); m.set(L=lerp3((-.44, -.25 * st - .05, .2), (-.40, -.32, .86), fj), R=lerp3((.44, .25 * st - .05, .2), (.40, -.32, .86), fj), fl=lerp3((-.13, -.24 * st, -.36 + .12 * max(0, st)), (-.15, .22 + .06 * math.sin(t * 14), -.36), fj), fr=lerp3((.13, .24 * st, -.36 + .12 * max(0, -st)), (.15, .12 - .06 * math.sin(t * 14), -.40), fj), head=(-.25 * fj, 0, 0)); m.setcap(.2, .3, .7, t); m.setscarf(t * 1.5, (-.9, .3, -.3), .7)
        bpy.context.view_layer.update(); a = m.torso.matrix_world @ V((0, .22, .1)); b = V((1.2, -.35, .55)); sg = 1.0 - .75 * f; R.set([b, b.lerp(a, .17) + V((.10, 0, -.45 * sg)), b.lerp(a, .34) + V((.2, 0, -.7 * sg)), b.lerp(a, .5) + V((.1, 0, -.75 * sg)), b.lerp(a, .67) + V((0, 0, -.6 * sg)), b.lerp(a, .84) + V((0, 0, -.3 * sg)), a], .035); d.root.rotation_euler = (0, 0, pi - .25); d.set(t, 0, (-.3 * fj, 0, 0), ear=.5, wag=1.6); sn.set(t); cam.set((.35, -5.6 + 1.4 * k, 1.15), (.15 + .4 * f, 3, 1.35 + 1.5 * ss(f)), -.03 + .05 * k)
    return u
SNAP = .42
def sC(T):   # ... too short
    world(aurora=.5); S.moon(None, (-10, 70, 22), 9, 1.3); light('SUN', (-4, 6, 8), 2.0, '#b8ccff', .05, (0, 0, 0)); p = empty((0, 4.2, .3)); ledge(p); backtown(p, 4.6, 6); fence(p, [-2.6, -1.8]); fence(p, [1.0, 1.8, 2.6]); bake_join(p); m = C.milo(); d = C.Dog(); light('AREA', (-2.5, -5, 3.2), 260, '#ffdcc0', 1.8, (0, 0, .8)); light('AREA', (3, 1.5, 2.8), 190, '#8fb0ff', 1.6, (0, 0, .8)); light('AREA', (0, .5, 4), 260, '#ffdcc0', 2, (0, 4.6, .8)); R = rope([(0, 0, 0)] * 7, .035); mr = mat('#e0b878', .85, .9, 26); [torus((0, 0, .02 + .06 * i), .27, .036, mr, m.torso, (.04 * i, .03, 0), sc=(1, .9, 1)) for i in range(3)]; box((2.1, 4.45, 1.2), (.17, .17, 2.3), S.wood('#74492e'), None, bev=.03); ell((2.1, 4.45, 2.36), (.13, .13, .07), S.SNOW()); torus((2.1, 4.45, 2.0), .13, .035, mr); torus((2.1, 4.45, 2.06), .13, .035, mr); cam = Cam(31); sn = Snow(70, ((-2.5, 2.5), (-1.5, 6), (-2, 4)), v=1.6)
    def u(t):
        l = max(0, t - SNAP); f = min(1, t / SNAP); s_ = ss(l, 0, .16); q = math.exp(-l * 3.2); os_ = math.sin(l * 13) * q * (l > 0); dr = ss(l, .1, .9)
        m.root.location = (-.05 + .03 * math.sin(l * 2.2), lerp(2.6, -1.3, f) + (1.15 * s_ + .28 * os_) * (l > 0), lerp(1.5, .62, f) + .16 * os_ - .28 * dr); m.root.rotation_euler = (lerp(.95, 1.15, f) - .35 * s_ - .25 * os_, .10 * math.sin(l * 2.2) * dr, .05); fw = 1 - s_
        ln = .05 * math.sin(l * 5) * dr; m.set(L=lerp3((-.36, -.55 - ln, .12), (-.34, -.18, .92), fw), R=lerp3((.36, -.55 + ln, .12), (.34, -.18, .92), fw), fl=lerp3((-.14, -.34 - ln, -.26), (-.14, .12, -.40), fw), fr=lerp3((.14, -.34 + ln, -.26), (.14, .02, -.40), fw), head=(lerp(-.62, -.85, f) + .55 * s_ * q - .0 * dr, .10 * dr, .12 * ss(l, 1.2, 1.5)))
        if l <= 0: m.face.set(smile=1.15, open=1., wide=.13, brow=1., lid=-.3, look=(0, .1))
        elif l < .75: m.face.set(smile=0, open=.8 * q, round=.9, wide=.06, brow=1.1, lid=-.7)
        else: b_ = ss(l, .75, 1.); m.face.set(smile=-.75 * b_, open=0, round=0, wide=.07, brow=.55, tilt=.75 * b_, lid=1 if 1.25 < l < 1.38 else .26 * b_, low=-.4, look=(.0, -.05) if l < 1.45 else (.55, -.1))
        m.setcap(-.2, .3 * q, .5, t); m.setscarf(t, (-.6, .8, .0) if l <= 0 else (.2, -.4, -.5), .7 * q + .15); bpy.context.view_layer.update(); a = m.torso.matrix_world @ V((0, .22, .1)); b = V((2.1, 4.35, 2.05)); sg = .55 * (1 - f) + .10 * dr; vb = .06 * math.sin(l * 60) * math.exp(-l * 5) * (l > 0); R.set([b] + [b.lerp(a, i / 6) + V((vb * (1 if i % 2 else -1) * math.sin(pi * i / 6), 0, -sg * math.sin(pi * i / 6))) for i in range(1, 6)] + [a], .035)
        d.root.location = (-.75, 4.75, .66); d.root.rotation_euler = (0, 0, .15); d.set(t, 0, (.2, .35 * ss(l, .9, 1.15), 0), ear=.3, wag=.5, look=(0, -.2)); sn.set(t); cam.set((.10, -4.7 + .55 * ss(l, .5, 2.2), .55), (0, .2, lerp(.98, .74, dr)), .05 * os_)
    return u
def s22(T):   # hi !
    world(aurora=.6); S.moon(None, (0, 150, 15), 37, 1.45); light('SUN', (0, 0, 9), 1.8, '#a8c4ff', .06, (-3, 5, 2)); src = S.cloud_meshes(); S.cloud_sea(None, src, 130, 420, z=-20, seed=11); a = S.Whale(houses=22, gn=120); b = S.Whale(**PINK, houses=22, gn=120); light('AREA', (-16, -30, 14), 13000, '#ffc0d8', 16, (0, 0, 0)); light('AREA', (18, 20, 14), 12000, '#9fd0ff', 12, (0, 0, 2)); rg = random.Random(1); hm = [mat(c, emit=1.5, key=('hp', c)) for c in ('#ff4f86', '#ff7aa8', '#ffb03a')]; HA = np.linspace(0, 2 * pi, 4000); HX, HZ = 16 * np.sin(HA) ** 3, 13 * np.cos(HA) - 5 * np.cos(2 * HA) - 2 * np.cos(3 * HA) - np.cos(4 * HA); HS = np.concatenate([[0], np.cumsum(np.hypot(np.diff(HX), np.diff(HZ)))]); NH = 84; H = [(ell((0, 0, -99), rg.uniform(.24, .40), rg.choice(hm), seg=16, rings=10), float(np.interp((n_ + .5) / NH * HS[-1], HS, HA)), rg.uniform(.5, 1), rg.uniform(-.4, .4)) for n_ in range(NH)]; cam = Cam(29)
    def u(t):
        k = t / T; q = eo(t, -.5, 1.75); 
        for w, sg in ((a, 1), (b, -1)):
            r = lerp(1.25, .60, q) ; w.root.location = (sg * lerp(17, 8.0, q), 0, lerp(-13, .6, q) + .3 * math.sin(t * 2)); w.root.rotation_euler = (0, r, 0) if sg > 0 else (0, r, pi); w.set(bend=.75 + .1 * math.sin(t * 2), wag=.35 * math.sin(t * 3 + sg), flip=.6 * math.sin(t * 3 + sg), lid=lerp(.05, .85, ss(t, 1.75, 2.0)), look=(-sg * .5, 0))
        l = max(0, t - 1.6)
        for o, an, sp, dp in H: hx, hz = 16 * math.sin(an) ** 3, 13 * math.cos(an) - 5 * math.cos(2 * an) - 2 * math.cos(3 * an) - math.cos(4 * an); e_ = back(l, sp * .25, .55 + sp * .35, 1.4); s_ = .40 * (1 + .05 * math.sin(t * 9)); o.location = (hx * s_ * e_, -3 + dp, lerp(5.0, 12.2, e_) + hz * s_ * e_) if l > 0 else (0, 0, -99)
        cam.set((0, -50 + 3 * k, 0), (0, 0, lerp(1.4, 4.2, ss(t, 1.2, 2.2))), 0)
    return u
def s23(T):   # rope
    world(aurora=.5); S.moon(None, (10, 60, 15), 9, 1.3); light('SUN', (-4, 6, 8), 2.0, '#b8ccff', .05, (0, 0, 0)); p = empty(); ledge(p); backtown(p, 4.6, 2); fence(p, [-2.4, -1.6]); mr = mat('#e0b878', .85, .9, 26); bake_join(p); [torus((1.25, 1.0, .09 + .15 * i), .52 - .02 * (i % 2), .085, mr, None, (.03 * math.sin(i * 2), .03 * math.cos(i * 3), 0)) for i in range(9)]; m = C.milo(); d = C.Dog(); g = m.capg
    ch = [torus((0, 0, 0), .33, .040, mr, m.torso, (pi / 2 - .1, .75 + .07 * i, 0), sc=(.92, 1.15, 1)) for i in range(3)]; [setattr(o, 'location', (.02 * i, .0, .17)) for i, o in enumerate(ch)]
    dr = torus((0, -.1, 0), .20, .035, mr, d.root, (pi / 2, 0, 0)); L = rope([(0, 0, 0)] * 6, .04); light('AREA', (-2.5, -5, 3.2), 230, '#ffdcc0', 1.8, (0, 0, .8)); light('AREA', (3, 2.5, 2.5), 160, '#8fb0ff', 1.6, (0, 0, .8)); cam = Cam(32); sn = Snow(60, ((-2.5, 2.5), (-.7, 4), (-1, 4)), v=1.)
    def u(t):
        k = t / T; j = ss(t, 3.05, 3.5); cr = ss(t, 2.75, 3.0) * (1 - j); m.root.location = (-.25, .6 - 2.6 * j, .015 + 1.6 * j - .10 * cr); m.root.rotation_euler = (.5 * j, 0, .1); pat = math.sin(t * 9) * (t < 1.2); m.set(R=lerp3((.40, -.22, .28 + .05 * pat), (.42, -.3, .75), j), L=lerp3((-.42, -.12, .05), (-.45, -.3, .72), j), fl=(-.14, .3 * j, -.34 + .1 * cr), fr=(.14, .2 * j, -.34 + .1 * cr), head=(-.05 - .3 * j, .08 * math.sin(t * 2.2), 0)); wk = .95 if 2.2 < t < 2.5 else 0; m.face.set(smile=1.15, open=.3 * abs(math.sin(t * 8)) * (t < 2.1) + .9 * j, brow=.45, tilt=-.1 + .4 * j, lid=.12 * (1 - j)); m.face.wink(wk); m.setcap(-.3, .2, .6, t); m.setscarf(t, (-.8, .4, .5), .6)
        d.root.location = (.62, .45 - 2.2 * j, .31 + 1.2 * j); d.root.rotation_euler = (-.3 * j, 0, -.3); d.set(t, j, (-.05, .25 * math.sin(t * 2), .1), ear=.3 + .5 * j, wag=1.5); bpy.context.view_layer.update(); a = d.root.matrix_world @ V((0, -.02, .2)); b = V((1.25, .5, 1.3)); L.set([b, b + V((-.05, -.15, -.15)), b.lerp(a, .4) + V((0, 0, -.35 * (1 - j))), b.lerp(a, .7) + V((0, 0, -.25 * (1 - j))), a + V((.05, .05, .05)), a], .04); sn.set(t); cam.set((.12, -4.6 + .55 * ss(k), .85 + .15 * j), (.12, .4, .82 + .25 * j), -.02 + .03 * k)
    return u
def s24(T):   # pre-roll of shot 0 : last frame flows into frame 0 (perfect loop)
    u0 = s0(3.1); return lambda t: u0(t - .5)
def lerp3(a, b, k): return tuple(lerp(x, y, k) for x, y in zip(a, b))
SHOTS = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, sA, sB, sC, s22, s23, s24]
