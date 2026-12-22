import sys; from lib import *; import lib; import shots as Q; from shots import *
from PIL import ImageFont
_g = S.gable; S.gable = lambda *a, **k: _g(*a, **{**k, 'snow': False})
def setleaf(): lib._M['snowR'] = mat('#9ed67c', .75, .4, 9, key='leafy')
def planet(loc, R, parent=None, look=(0, 0), lid=.22, seed=2, nh=13):
    S.DETAIL[0] = False; g = empty(loc, parent, sc=R); land = mat('#4fae5c', .8, .35, 5, col2='#2b7fd4', spots=1.7, key='land'); ell((0, 0, 0), 1., land, g, seg=80, rings=56); rg = random.Random(seed); t = empty(parent=g)
    for i in range(nh * 2):
        a = 2 * pi * i / (nh * 2) + rg.uniform(-.05, .05); y = rg.uniform(-.10, .22); n = V((math.sin(a) * math.cos(y), math.sin(y), math.cos(a) * math.cos(y))); q = empty(n * .97, t, sc=1.); q.rotation_euler = (Matrix.Rotation(a, 3, 'Y') @ Matrix.Rotation(-y, 3, 'X')).to_euler()
        if i % 2 == 0: h = empty((0, 0, 0), q, sc=rg.uniform(.125, .150)); S.house(h, (0, 0, -.1), rg.uniform(-.25, .25), rg.uniform(1.4, 1.8), 1.5, rg.uniform(1.6, 2.7), seed=seed * 40 + i)
        else: h = empty((0, 0, 0), q, sc=rg.uniform(.10, .15)); S.pine(h, (0, 0, -.1), rg.uniform(1., 1.5), i)
    for i in range(26):
        a = rg.uniform(0, 2 * pi); r_ = rg.uniform(.74, .93); y = -math.sqrt(max(0, 1 - r_ * r_)); n = V((r_ * math.sin(a), y, r_ * math.cos(a))); ell(n, rg.uniform(.03, .055), mat(rg.choice(('#3f8f4c', '#6cc46a', '#e86a8a', '#ffd23a')), .8, .4, 9), t, seg=12, rings=8)
    bake_join(t); e = empty((0, -.50, .0), g); lm = mat('#e8764e', .7, .4, 7, sheen=.3); torus((0, -.18, 0), .565, .075, lm, e, (pi / 2, 0, 0)); eb = ell((0, 0, 0), .60, eye_mat('#ffb02e'), e, seg=96, rings=64); up = ell((0, 0, 0), .635, lm, e, zmin=0., seg=64, rings=24); lo = ell((0, 0, 0), .63, lm, e, zmin=0., seg=64, rings=24); eb.rotation_euler = (-look[1] * .5, 0, look[0] * .5); up.rotation_euler = (lerp(-.7, 1.5, lid), 0, 0); lo.rotation_euler = (pi + lerp(1.05, -.1, lid), 0, 0); ell((-.17, -.585, .19), .055, mat('#ffffff', emit=2.5), e, seg=16, rings=10); S.DETAIL[0] = True; return g
def puffs(L, src):
    for x, y, z, s in L: o = instance(src[int(abs(x * 7)) % len(src)], (x, y, z)); o.scale = (s, s * .8, s * .55)
def pdp():
    world(aurora=.45); setleaf(); light('SUN', (-4, -3, 8), 1.6, '#cfdcff', .1, (0, 0, 0)); planet((0, 0, 0), 1.12, look=(.10, .06), lid=.0)
    light('AREA', (-3, -5, 3.6), 420, '#ffe6cc', 2, (0, 0, 0)); light('AREA', (3.4, 2.2, 1.6), 520, '#5fb8ff', 2, (0, 0, 0)); light('AREA', (-3.2, 2.2, -1), 420, '#ff6ab8', 2, (0, 0, 0)); src = S.cloud_meshes(); puffs([(-1.25, -.6, -1.15, .42), (-.55, -.9, -1.38, .36), (.35, -.8, -1.42, .42), (1.2, -.5, -1.2, .46), (1.55, .8, .75, .20), (-1.6, .8, .85, .22)], src); sn = Snow(50, ((-2, 2), (-1, 6), (-2, 2)), r=(.008, .02)); sn.set(.4); cam = Cam(56); cam.set((0, -5.2, .1), (0, 0, .0), -.10)
def banner():
    world(aurora=.6); setleaf(); S.moon(None, (0, 200, 6), 36, 1.45); light('SUN', (0, 0, 9), 2.0, '#c4d4ff', .06, (0, 5, 0)); src = S.cloud_meshes(); S.cloud_sea(None, src, 160, 460, z=-15, seed=11, s=(5, 12))
    light('AREA', (-4, -14, 8), 1700, '#ffe6cc', 5, (0, 0, 0)); light('AREA', (8, 6, 5), 900, '#6fb4ff', 4, (0, 0, 0)); light('AREA', (-14, -12, 7), 1300, '#ffc8dc', 4, (-13, 4, 0)); light('AREA', (15, -12, 7), 1300, '#ffe0c0', 4, (13, 3, 0))
    T_ = 'VERYBOUNCE'; f = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf', 100); sz = 2.55; adv = [f.getlength(c) / 100 * sz + .06 for c in T_]; adv[5] = 2.35; x = -sum(adv) / 2; my, mc = mat('#ffa800', .4, .15, 8, coat=.5, emit=.22), mat('#ffffff', .4, .15, 8, coat=.5, emit=.16); hop = [0, .10, 0, .10, .04, .30, .1, 0, .08, 0]; X = []; tl = [-.05, .04, -.03, .05, -.04, 0, .05, -.05, .04, -.04]
    for i, c in enumerate(T_):
        cx = x + adv[i] / 2; x += adv[i]; X.append(cx)
        if i == 5: planet((cx, -.2, -1.18), 1.08, look=(-.05, .05), lid=.10, nh=10); continue
        text(c, sz, my if i > 3 else mc, (cx, 0, -1.45 + hop[i]), None, (pi / 2, tl[i], 0), ext=.22); q_ = text(c, sz, mat('#101648', .5, .1, 8), (cx, .24, -1.45 + hop[i]), None, (pi / 2, tl[i], 0), ext=.10); q_.data.offset = .085
    # 1 the door in the sky
    d = empty(((X[0] + X[1]) / 2, 1.6, -.95), rot=(0, .03, -.12)); dw = S.wood('#7a3f8e'); [box((sg * .82, 0, 1.45), (.26, .4, 3.0), dw, d, bev=.05) for sg in (-1, 1)]; box((0, 0, 3.0), (2.1, .5, .30), dw, d, bev=.06); box((0, .12, 1.45), (1.45, .05, 2.85), mat('#ffe9a0', emit=3.2), d); hd = empty((-.70, -.12, 0), d, (0, 0, -2.25)); box((.70, 0, 1.45), (1.38, .12, 2.8), S.wood('#2fa89a'), hd, bev=.04); [box((.70, -.07, z), (.95, .05, .95), S.wood('#23877c'), hd, bev=.03) for z in (.85, 2.05)]; ell((1.22, -.14, 1.4), .09, mat('#ffd23a', .25, 0, metal=.8), hd); light('POINT', (0, -.5, 1.4), 90, '#ffd070', .4, parent=d)
    # 2 upside-down island
    S.DETAIL[0] = False
    def island(loc, sc, rot, seed):
        p = empty(loc, None, rot, sc); t = empty(parent=p); lathe([(.05, -2.3), (.7, -1.7), (1.3, -.9), (1.9, -.35), (2.1, -.05), (1.9, .12), (.02, .2)], mat('#8a5a3c', .85, .9, 3), parent=t, seg=36); lathe([(2.0, -.22), (2.16, -.02), (1.95, .16), (1., .24), (.02, .25)], mat('#5cba5e', .85, .5, 9), parent=t, seg=36); r = random.Random(seed)
        for i, (x_, y_) in enumerate(((-.9, .1), (.55, .5), (1.1, -.6), (0, -.9))): S.house(empty((x_, y_, .2), t, sc=.62), (0, 0, 0), r.uniform(-.3, .3), 1.6, 1.5, r.uniform(1.6, 2.6), seed=seed + i)
        for i, (x_, y_) in enumerate(((-1.6, -.4), (1.6, .3), (-.3, .9))): S.pine(t, (x_, y_, .2), .8, i)
        bake_join(t); return p
    island(((X[3] + X[4]) / 2 - .1, 1.8, 1.5), .74, (.10, .08, 0), 5)
    # 3 tentacle stealing a house
    tm = mat('#d8456a', .5, .4, 6, coat=.4, sheen=.2); sm = mat('#ffc0c8', .5, .2, 8); cx = (X[7] + X[8]) / 2 + .1; P = [(cx + 1.4, 2.4, -3.2), (cx + 1.55, 2.2, -1.4), (cx + 1.35, 1.9, .6), (cx + .3, 1.7, 1.15), (cx - .75, 1.4, .7), (cx - .7, 1.0, .05), (cx + .25, .95, -.05), (cx + .75, 1.2, .45)]; Tube(P, [.62, .52, .42, .34, .27, .21, .16, .07], tm, None, 20, 8); [ell((lerp(P[2][0], P[1][0], k) - .40, 1.62, lerp(P[2][2], P[1][2], k)), (.13, .09, .13), sm, None) for k in (0, .28, .56)]
    S.house(empty((cx - .02, 1.65, .12), None, (0, -.16, 0), .92), (0, .1, -.1), .1, 1.45, 1.3, 1.5, seed=3, col='#e0a83a')
    # 4 town in a jar
    j = empty((13.4, 2, -.55), None, (.05, -.24, 0), 1.08); gl = mat('#cfeaff', .04, 0, coat=1, var=0, key='glass'); [n for n in gl.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'][0].inputs['Alpha'].default_value = .14; lathe([(.02, -1.75), (1.35, -1.75), (1.6, -1.5), (1.6, .8), (1.35, 1.2), (1.05, 1.35), (1.05, 1.6)], gl, parent=j, seg=48); cyl((0, 0, 1.72), 1.18, .5, S.wood('#b8793a'), j); isl = island((0, 0, 0), .66, (0, 0, 0), 14); isl.parent = j; isl.location = (0, 0, -.55); light('POINT', (0, -.8, .4), 70, '#ffd080', .3, parent=j)
    puffs([(-11.2, 3, -4.0, 2.6), (-8.3, 1.6, -3.75, 2.5), (-5.2, 2.6, -3.9, 2.9), (-2.2, 1.8, -3.8, 2.3), (.9, 2.8, -3.95, 2.8), (3.9, 1.9, -3.8, 2.4), (cx + 1.2, 1.2, -3.55, 2.5), (10.4, 2.6, -3.9, 2.7)], src)
    # 5 the whale, far away
    S.DETAIL[0] = True; w = S.Whale(houses=24); w.root.scale = (.62,) * 3; w.root.location = (-22.5, 26, 1.6); w.root.rotation_euler = (0, .16, pi - .25); w.set(bend=.5, wag=.2, flip=.4, lid=.05)
    sn = Snow(160, ((-18, 18), (-6, 16), (-9, 9)), r=(.03, .08)); sn.set(.4); cam = Cam(74); cam.set((0, -40, 0), (0, 0, 0), 0)
k, w, h, spp, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
reset(); s = setup(w, h, spp); s.cycles.transparent_max_bounces = 8; dict(pdp=pdp, banner=banner)[k](); s.render.filepath = out; bpy.ops.render.render(write_still=True)
