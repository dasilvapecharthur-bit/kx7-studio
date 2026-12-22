from lib import *
import lib
def SNOW():
    k = 'snowR'
    if k in lib._M: return lib._M[k]
    m = mat('#eaf0fc', .62, .0, 5, sheen=.25, var=.04, key=k); nt = m.node_tree; N, L = nt.nodes, nt.links; p = [n for n in N if n.type == 'BSDF_PRINCIPLED'][0]; tc = N.new('ShaderNodeTexCoord'); prev = None
    for sc, st, di in ((3.2, .45, .10), (17, .30, .03), (170, .35, .006)):
        n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = sc; n.inputs['Detail'].default_value = 3; L.new(tc.outputs['Object'], n.inputs['Vector']); b = N.new('ShaderNodeBump'); b.inputs['Strength'].default_value = st; b.inputs['Distance'].default_value = di; L.new(n.outputs[0], b.inputs['Height'])
        if prev: L.new(prev, b.inputs['Normal'])
        prev = b.outputs[0]
    L.new(prev, p.inputs['Normal']); p.inputs['Subsurface Weight'].default_value = 0.; return m
def wood(col, sc=1., rough=.65):
    k = ('wood', col, sc)
    if k in lib._M: return lib._M[k]
    m = mat(col, rough, 0, 6, var=.25, key=k); nt = m.node_tree; N, L = nt.nodes, nt.links; p = [n for n in N if n.type == 'BSDF_PRINCIPLED'][0]; tc = N.new('ShaderNodeTexCoord'); ge = N.new('ShaderNodeObjectInfo'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (34 * sc, 34 * sc, 2.2 * sc); L.new(tc.outputs['Object'], mp.inputs[0]); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.; n.inputs['Detail'].default_value = 4; n.inputs['Distortion'].default_value = .8; L.new(mp.outputs[0], n.inputs['Vector'])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; q = [i for i in mx.inputs if i.type == 'RGBA']; L.new(p.inputs['Base Color'].links[0].from_socket, q[0]); c = srgb(col); q[1].default_value = tuple(x * .28 for x in c[:3]) + (1,); r = N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = .46; r.inputs['From Max'].default_value = .66; L.new(n.outputs[0], r.inputs[0]); L.new(r.outputs[0], mx.inputs[0]); L.new([o for o in mx.outputs if o.type == 'RGBA'][0], p.inputs['Base Color']); b = N.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .5; b.inputs['Distance'].default_value = .015; L.new(n.outputs[0], b.inputs['Height']); L.new(b.outputs[0], p.inputs['Normal']); return m
def plaster(col):
    k = ('plas', col)
    if k in lib._M: return lib._M[k]
    m = mat(col, .9, 0, 2.5, var=.22, key=k); nt = m.node_tree; N, L = nt.nodes, nt.links; p = [n for n in N if n.type == 'BSDF_PRINCIPLED'][0]; tc = N.new('ShaderNodeTexCoord'); c = srgb(col)
    def mixc(b, f): mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; q = [i for i in mx.inputs if i.type == 'RGBA']; L.new(p.inputs['Base Color'].links[0].from_socket, q[0]); q[1].default_value = b; L.new(f, mx.inputs[0]); L.new([o for o in mx.outputs if o.type == 'RGBA'][0], p.inputs['Base Color'])
    n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 4.; n.inputs['Detail'].default_value = 6; n.inputs['Roughness'].default_value = .7; L.new(tc.outputs['Object'], n.inputs['Vector']); r = N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = .50; r.inputs['From Max'].default_value = .72; r.inputs['To Max'].default_value = .6; L.new(n.outputs[0], r.inputs[0]); mixc(tuple(x * .45 + .02 for x in c[:3]) + (1,), r.outputs[0])
    v = N.new('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = 1.9; wv = N.new('ShaderNodeMix'); wv.data_type = 'RGBA'; q = [i for i in wv.inputs if i.type == 'RGBA']; L.new(tc.outputs['Object'], q[0]); L.new(n.outputs[1] if len(n.outputs) > 1 else n.outputs[0], q[1]); wv.inputs[0].default_value = .18; L.new([o for o in wv.outputs if o.type == 'RGBA'][0], v.inputs['Vector']); g = N.new('ShaderNodeMath'); g.operation = 'LESS_THAN'; g.inputs[1].default_value = .008; L.new(v.outputs[0], g.inputs[0]); g2 = N.new('ShaderNodeMath'); g2.operation = 'MULTIPLY'; g2.inputs[1].default_value = .55; L.new(g.outputs[0], g2.inputs[0]); mixc(tuple(x * .15 for x in c[:3]) + (1,), g2.outputs[0])
    n2 = N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 28; n2.inputs['Detail'].default_value = 5; L.new(tc.outputs['Object'], n2.inputs['Vector']); b = N.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .55; b.inputs['Distance'].default_value = .02; L.new(n2.outputs[0], b.inputs['Height']); L.new(b.outputs[0], p.inputs['Normal']); return m
DETAIL = [True]; STEEP = [False]
PAL = ['#a8483c', '#c98a3a', '#4c7a70', '#56709e', '#99607c', '#d4c6a2', '#7d9160', '#94543c']
ROOF = ['#5c3038', '#343f5c', '#523a2e', '#2f4848', '#443352']
def window(p, x, y, z, w=.32, h=.42, lit=True, rot=0.):
    g = empty((x, y, z), p, (0, 0, rot)); mw = wood('#d8cbb2', 1.4)
    box((0, 0, 0), (w, .05, h), mat('#ffb347', emit=3.2) if lit else mat('#22305a', .15, 0, coat=1), g, bev=.02)
    for zz in (-h / 2, h / 2): box((0, -.03, zz), (w + .1, .07, .06), mw, g, bev=.02)
    for xx in (-w / 2, 0, w / 2): box((xx, -.03, 0), (.045 if xx == 0 else .06, .06, h), mw, g, bev=.015)
    box((0, -.03, 0), (w, .05, .04), mw, g, bev=.012); box((0, -.06, -h / 2 + .06), (w + .14, .12, .07), SNOW(), g, bev=.033)
def gable(p, w, d, z, rh, m, over=.18, snow=True, rnd=None):
    """roof: two thick slabs + snow slabs"""
    a = math.atan2(rh, w / 2 + over * .3); L = math.hypot(w / 2 + over, rh * (1 + 2 * over / w))
    for sg in (-1, 1):
        c = (sg * (w / 4 + over / 2), 0, z + rh / 2 - over * rh / w); box(c, (L, d + 2 * over, .12), m, p, (0, sg * a, 0), .04)
        if snow and not DETAIL[0]: box((c[0] - sg * .05 + sg * math.sin(a) * .1, 0, c[2] + math.cos(a) * .12 + .03), (L * .86, d + 2 * over - .06, .16), SNOW(), p, (0, sg * a, 0), .075)
        if DETAIL[0]:
            rg_ = random.Random(int(w * 977 + sg)); ux, uz = sg * math.cos(a), -math.sin(a); nx, nz = sg * math.sin(a), math.cos(a); nr, nc = 9, max(6, int((d + 2 * over) / .19)); ms = [m, mat_dark(m, .72, w), mat_dark(m, 1.3, w)]; x0, z0 = c[0] - ux * L / 2, c[2] - uz * L / 2
            for i in range(nr):
                for j in range(nc):
                    if i < 5 and rg_.random() < .5: continue
                    k = (i + .6) / nr * L; y = -(d / 2 + over) + (j + .5 + (.5 if i % 2 else 0) - .25) * (d + 2 * over) / nc; box((x0 + ux * k + nx * .085, min(max(y, -(d / 2 + over) + .05), d / 2 + over - .05), z0 + uz * k + nz * .085), (L / nr * 1.35, (d + 2 * over) / nc * .92, .035), rg_.choice(ms), p, (rg_.uniform(-.03, .03), sg * (a - .07) + rg_.uniform(-.03, .03), rg_.uniform(-.05, .05)), .010)
            if snow:
                n1, n2 = 15, 15; V, F = [], []
                for i in range(n1):
                    for j in range(n2):
                        y = lerp(-(d / 2 + over), d / 2 + over, j / (n2 - 1)); e = .74 + .20 * mnoise.noise(Vector((y * 1.9 + w * 31, sg * 5, 0))); k = L * e * i / (n1 - 1); h_ = .13 * (1 - (i / (n1 - 1)) ** 6) * (1 - abs(2 * j / (n2 - 1) - 1) ** 8) + .10 + .03 * mnoise.noise(Vector((y * 3, k * 3, w))); V.append((x0 + ux * k + nx * h_, y, z0 + uz * k + nz * h_))
                from lib import _mk
                F = [(i * n2 + j, i * n2 + j + 1, (i + 1) * n2 + j + 1, (i + 1) * n2 + j) if sg < 0 else (i * n2 + j, (i + 1) * n2 + j, (i + 1) * n2 + j + 1, i * n2 + j + 1) for i in range(n1 - 1) for j in range(n2 - 1)]; o = bpy.data.objects.new('sn', _mk('sn', V, F)); o.data.materials.append(SNOW()); link(o, p)
            for i in range(7): y = rg_.uniform(-(d / 2 + over) + .1, d / 2 + over - .1); l = rg_.uniform(.10, .30); ex, ez = x0 + ux * L, z0 + uz * L - .03; Tube([(ex, y, ez), (ex, y, ez - l * .5), (ex, y, ez - l)], [.024, .015, .003], mat('#cfe4f6', .08, .15, 12, coat=1), p, 6, 2)
    if snow: ell((0, 0, z + rh + .10), (.15, d / 2 + over, .12), SNOW(), p, seg=16, rings=10)
def mat_dark(m, f, w):
    k = ('dk', m.name, f)
    if k in lib._M: return lib._M[k]
    c = [n for n in m.node_tree.nodes if n.type == 'MIX' and n.data_type == 'RGBA'][0]; col = [i for i in c.inputs if i.type == 'RGBA'][0].default_value; h = '#%02x%02x%02x' % tuple(int(255 * min(1, max(0, (x * f * 1.13)) ** (1 / 2.2))) for x in col[:3]); lib._M[k] = mat(h, .72, .5, 14, var=.2); return lib._M[k]
def stones(p, w, d, seed):
    rg = random.Random(seed); ms = [mat(c, .85, .8, 9, var=.2) for c in ('#6f6a70', '#5b5863', '#837a76')]
    for sx, sy, n, ax in ((0, -d / 2 - .02, int(w / .2), 0), (-w / 2 - .02, 0, int(d / .2), 1), (w / 2 + .02, 0, int(d / .2), 1)):
        for r_ in range(2):
            for i in range(n): u = (i + .5 + .5 * (r_ % 2) - .25) / n - .5; x, y = (sx + u * w, sy) if ax == 0 else (sx, sy + u * d); box((x, y, .09 + .16 * r_), (.19 if ax == 0 else .10, .10 if ax == 0 else .19, .145), rg.choice(ms), p, (rg.uniform(-.06, .06), rg.uniform(-.06, .06), rg.uniform(-.06, .06)), .03)
def house(p, loc, rot=0., w=1.6, d=1.5, h=1.7, seed=0, col=None, chim=True, lit=1.):
    rg = random.Random(seed); g = empty(loc, p, (0, 0, rot)); c = col or rg.choice(PAL); m = plaster(c); mt = wood('#553626')
    box((0, 0, h / 2), (w, d, h), m, g, bev=.06, taper=1.05, wob=.03, seed=seed)
    rh = rg.uniform(.8, 1.25) * w / 1.6; gab = _mkgable(w * 1.02, d * .98, rh, m); gab.parent = g; gab.location = (0, 0, h - .02); gable(g, w * 1.05, d, h - .02, rh, mat(rg.choice(ROOF), .7, .4, 8))
    y = -d / 2 * 1.03
    if DETAIL[0]: stones(g, w, d, seed)
    for sx in (-1, 1): box((sx * w * .5, y, h / 2), (.09, .07, h), mt, g, bev=.02)
    box((0, y, h * .56), (w, .06, .08), mt, g, bev=.02); dx = rg.choice((-.25, .25)) * w; box((dx, y - .02, .36), (.42, .09, .72), wood(rg.choice(['#33564a', '#6e3026', '#2f3f66'])), g, bev=.05); ell((dx + .13, y - .08, .36), .03, mat('#e8c05a', .3, 0, metal=.8), g, seg=10, rings=6)
    torus((dx, y - .09, .52), .1, .035, mat('#2f6b3c', .8, .9, 20), g, (pi / 2, 0, 0), s1=20, s2=8); window(g, -dx, y - .01, .42, lit=rg.random() < lit)
    for sx in (-.25, .25): window(g, sx * w, y - .01, h * .78, .28, .36, rg.random() < lit)
    window(g, 0, y * .97, h + rh * .32, .26, .3, rg.random() < lit)
    for sg in (-1, 1): window(g, sg * w * .52, 0, h * .55, .32, .42, rg.random() < lit, sg * pi / 2)
    if chim: box((w * .28, .1, h + rh * .75), (.24, .24, .7), mat('#a2503c', .8, .5, 10), g, bev=.03); box((w * .28, .1, h + rh * .75 + .38), (.3, .3, .1), SNOW(), g, bev=.045)
    ell((0, 0, .0), (w * .72, d * .74, .16), SNOW(), g, seg=24, rings=10); lights(g, w, y, h, seed); return g
def lights(g, w, y, h, seed):
    n = 9; cs = ['#ff4a3a', '#ffd040', '#3adf7a', '#4aa8ff', '#ff6ad0']
    for i in range(n): k = i / (n - 1); ell((lerp(-w * .54, w * .54, k), y - .1, h + .02 - .14 * math.sin(pi * ((k * 2) % 1.0001))), .032, mat(cs[(i + seed) % 5], emit=5), g, seg=8, rings=6)
def _mkgable(w, d, rh, m):
    x, y = w / 2, d / 2; o = bpy.data.objects.new('gab', _mk_flat([(-x, -y, 0), (x, -y, 0), (0, -y, rh), (-x, y, 0), (x, y, 0), (0, y, rh)], [(0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)])); o.data.materials.append(m); link(o); return o
def _mk_flat(V, F):
    me = bpy.data.meshes.new('f'); me.from_pydata(V, [], F); me.update(); return me
def pine(p, loc, s=1., seed=0):
    rg = random.Random(seed); g = empty(loc, p, (0, 0, rg.uniform(0, 6)), s); m = mat('#1f5a48', .8, .9, 9, sheen=.4); cyl((0, 0, .15), .1, .4, mat('#5a3a28', .8, .5, 9), g)
    for i in range(4):
        r = .62 - .13 * i; z = .3 + .38 * i; lathe([(r * .3, z), (r, z - .02), (r * .96, z + .06), (r * .5, z + .32), (.05, z + .58)], m, parent=g, seg=18); lathe([(r * .5, z + .20), (r * .78, z + .13), (r * .74, z + .20), (r * .42, z + .40), (.03, z + .62)], SNOW(), (0, 0, .015), g, seg=18)
    return g
def lamp(p, loc):
    g = empty(loc, p); mi = mat('#20283c', .4, .2, 9, metal=.5); cyl((0, 0, .85), .04, 1.7, mi, g); cyl((0, 0, .08), .11, .16, mi, g); ell((0, 0, 1.82), .15, mat('#ffcf7a', emit=9), g, seg=16, rings=10); cyl((0, 0, 1.98), .17, .06, mi, g, r2=.05); ell((0, 0, 2.02), (.14, .14, .06), SNOW(), g, seg=14, rings=8); return g
def church(p, loc, rot=0.):
    g = empty(loc, p, (0, 0, rot)); m = plaster('#c9beaa'); mr = mat('#343f5c', .7, .4, 8); box((0, .7, 1.1), (1.8, 2.6, 2.2), m, g, bev=.06); q = _mkgable(1.84, 2.56, 1.3, m); q.parent = g; q.location = (0, .7, 2.18); gable(g, 1.9, 2.6, 2.18, 1.3, mr) if False else None
    h = empty((0, .7, 0), g); gable(h, 1.9, 2.6, 2.18, 1.3, mr); box((0, -.8, 1.8), (1.05, 1.05, 3.6), m, g, bev=.06); lathe([(.86, 3.55), (.84, 3.66), (.42, 4.6), (.1, 5.7), (.02, 5.8)], mr, (0, -.8, 0), g, seg=8); lathe([(.60, 4.32), (.68, 4.30), (.64, 4.42), (.47, 4.95), (.26, 5.58), (.12, 5.80), (.02, 5.84)], SNOW(), (0, -.8, .02), g, seg=28) if STEEP[0] else lathe([(.52, 4.35), (.60, 4.32), (.56, 4.42), (.36, 4.95), (.14, 5.62), (.03, 5.75)], SNOW(), (0, -.8, .06), g, seg=20)
    if DETAIL[0]:
        rg = random.Random(3); ms = [mr, mat_dark(mr, .7, 1), mat_dark(mr, 1.35, 1)]
        for i in range(15):
            z = 3.66 + i * .135; R = float(np.interp(z, [3.66, 4.6, 5.7], [.86, .44, .12])); n = max(6, int(R * 34))
            for j in range(n): a_ = 2 * pi * (j + .5 * (i % 2)) / n; box((R * math.cos(a_), -.8 + R * math.sin(a_), z), (.04, 2 * pi * R / n * .92, .19), rg.choice(ms), g, (0, -.40, a_), .010)
    mg = mat('#ffcf3a', .25, 0, metal=.8); ell((0, -.8, 5.85), .09, mg, g); box((0, -.8, 6.12), (.05, .05, .5), mg, g, bev=.02); box((0, -.8, 6.2), (.3, .05, .05), mg, g, bev=.02)
    cyl((0, -1.35, 2.75), .28, .05, mat('#ffb347', emit=3.2), g, (pi / 2, 0, 0)); torus((0, -1.36, 2.75), .3, .05, mat('#6b4430', .8, .4, 8), g, (pi / 2, 0, 0)); box((0, -1.34, .5), (.56, .1, 1.), mat('#6b4430', .8, .6, 8), g, bev=.06); ell((0, -1.34, 1.0), (.28, .05, .25), mat('#6b4430', .8, .6, 8), g)
    for y in (0.1, .8, 1.5):
        for sg in (-1, 1): window(g, sg * .92, y, 1.2, .28, .8, True, sg * pi / 2)
    ell((0, .4, 0), (1.35, 2.2, .18), SNOW(), g); return g
def bakery(p, loc, rot=0.):
    g = house(p, loc, rot, 2.2, 1.8, 1.8, seed=3, col='#e9a23b'); y = -.95; mc = mat('#c98a3c', .55, .6, 7, coat=.3)
    for i in range(7): cyl((-.96 + .32 * i, y - .32, 1.22), .17, .85, mat('#d8322c' if i % 2 else '#fff4e4', .8, .4, 14, sheen=.4), g, (1.05, 0, 0))
    P = [(.62 * math.cos(a), 0, .55 * math.sin(a)) for a in np.linspace(-.35, pi + .35, 7)]; Tube([(x, y - .35, z + 2.75) for x, _, z in P], [.06, .15, .21, .24, .21, .15, .06], mc, g, 14, 6)   # giant croissant
    text('BAKERY', .34, mat('#fff4d8', emit=2.5), (0, y - .62, 1.82), g, ext=.04); return g
def clock_tower(p, loc, rot=0., mins=0.):
    g = empty(loc, p, (0, 0, rot)); m = plaster('#a55c50'); mt = mat('#cfc2aa', .8, .5, 8); box((0, 0, 2.1), (1.5, 1.5, 4.2), m, g, bev=.08); [box((0, 0, z), (1.7, 1.7, .18), mt, g, bev=.06) for z in (.3, 2.6, 4.2)]
    for sg in (0, 1, 2, 3): window(g, .77 * math.sin(sg * pi / 2), -.77 * math.cos(sg * pi / 2), 1.6, .36, .7, True, sg * pi / 2)
    box((0, 0, 5.05), (1.7, 1.7, 1.6), m, g, bev=.08); lathe([(1.35, 5.8), (1.33, 5.95), (.6, 7.0), (.06, 8.0)], mat('#2f5a5a', .7, .4, 8), parent=g, seg=4, rot=(0, 0, pi / 4)); lathe([(.92, 6.35), (.98, 6.3), (.9, 6.45), (.45, 7.15), (.05, 7.6)], SNOW(), (0, 0, .08), g, seg=4, rot=(0, 0, pi / 4)); ell((0, 0, 8.05), .12, mat('#ffcf3a', .25, 0, metal=.8), g)
    f = empty((0, -.88, 5.05), g); cyl((0, 0, 0), .68, .08, mat('#fff0c8', emit=1.9), f, (pi / 2, 0, 0), seg=40); torus((0, -.02, 0), .7, .07, mat('#e8b83a', .3, .1, metal=.8), f, (pi / 2, 0, 0)); mk = mat('#241a1c', .5, 0)
    for i in range(12): a = i * pi / 6; box((.55 * math.sin(a), -.055, .55 * math.cos(a)), (.045, .03, .13 if i % 3 == 0 else .07), mk, f, (0, a, 0), .01)
    hh = []
    for L, w in ((.34, .07), (.5, .045)): e = empty((0, -.075, 0), f); box((0, 0, L / 2 - .05), (w, .03, L), mk, e, bev=.012); hh.append(e)
    sec = empty((0, -.1, 0), f); box((0, 0, .2), (.022, .02, .62), mat('#e8322c', .4, 0), sec, bev=.008); ell((0, 0, 0), .05, mat('#e8322c', .4, 0), sec); return g, hh, sec
def car(p, loc, rot=(0, 0, 0), col='#3fa7a0'):
    g = empty(loc, p, rot); m = mat(col, .35, .3, 6, coat=.6); mk = mat('#1c1c22', .7, .3, 9); mc = mat('#d8d8dc', .25, .1, metal=.9)
    ell((0, 0, .38), (.48, .95, .3), m, g, seg=36, rings=20); ell((0, .08, .68), (.40, .52, .32), m, g, seg=32, rings=20); gl = mat('#ffe6a8', emit=.9)
    ell((0, .08, .70), (.41, .40, .235), gl, g); ell((0, .08, .70), (.33, .535, .235), gl, g)
    for x in (-.43, .43):
        for y in (-.55, .55): cyl((x, y, .16), .19, .15, mk, g, (0, pi / 2, 0)); cyl((x * 1.12, y, .16), .1, .1, mc, g, (0, pi / 2, 0))
        ell((x * .62, -.86, .44), .1, mat('#fff2c0', emit=6), g, seg=14, rings=8); ell((x * .7, .88, .42), .06, mat('#ff3020', emit=3), g, seg=12, rings=8)
    box((0, -.96, .22), (.75, .08, .09), mc, g, bev=.04); ell((0, .08, .98), (.3, .4, .09), SNOW(), g); return g
def snowman(p, loc):
    g = empty(loc, p); parts = [empty((0, 0, z), g) for z in (.32, .85, 1.25)]; m = SNOW()
    for e, r in zip(parts, (.38, .28, .21)): ell((0, 0, 0), r, m, e)
    h = parts[2]; k = mat('#18161c', .4, .1); [ell((sg * .08, -.185, .05), .032, k, h, seg=10, rings=8) for sg in (-1, 1)]; Tube([(0, -.18, -.01), (0, -.32, -.02), (0, -.44, -.03)], [.045, .03, .008], mat('#f0762a', .6, .3), h, 10, 3)
    cyl((0, 0, .18), .24, .04, k, h); cyl((0, 0, .32), .16, .28, k, h); torus((0, 0, .22), .16, .03, mat('#d8322c', .8, .3), h); torus((0, 0, .22), .24, .06, mat('#d8322c', .85, .5, 18), parts[1], sc=(1, 1, .8))
    for sg in (-1, 1): Tube([(sg * .24, 0, .05), (sg * .42, 0, .2), (sg * .6, 0, .3)], [.025, .02, .015], mat('#5a3a28', .8, .5), parts[1], 8, 3)
    return g, parts
def snow_ground(p, r=16, seed=0, hill=.12, m=None):
    n = 90; V, F = [(0, 0, 0)], []
    for i in range(1, 46):
        rr = r * (i / 45) ** 1.3
        for j in range(n):
            a = 2 * pi * j / n; x, y = rr * math.cos(a), rr * math.sin(a); h = hill * mnoise.noise(Vector((x * .35 + seed, y * .35, 0))) * ss(rr, 1, 4); V.append((x, y, h))
    F += [(0, 1 + j, 1 + (j + 1) % n) for j in range(n)]
    for i in range(44):
        for j in range(n): a, b = 1 + i * n + j, 1 + i * n + (j + 1) % n; F.append((a, a + n, b + n, b))
    from lib import _mk
    o = bpy.data.objects.new('gnd', _mk('g', V, F)); o.data.materials.append(m or SNOW()); link(o, p); return o
def path(p, pts, w=1.1, seed=0, n=150):
    rg = random.Random(seed); ms = [mat(c, .75, .5, 8) for c in ('#8c93b8', '#747ca6', '#a2a5c0')]
    for i in range(n):
        k = rg.random() * (len(pts) - 1); a = int(k); q = Vector(pts[a]).lerp(Vector(pts[a + 1]), k - a); r = rg.uniform(.10, .18); ell((q.x + rg.uniform(-w, w), q.y + rg.uniform(-w, w), .02), (r, r * .8, .05), rg.choice(ms), p, (0, 0, rg.uniform(0, 3)), 18, 10)
def town_square(p, tower=True, dens=1., mins=0):
    """square centred on (0,0), tower behind at y=+6"""
    snow_ground(p, 26); path(p, [(0, -9, 0), (0, 5, 0)], 1.5, n=260); st = empty(parent=p); r = random.Random(2); i = 0
    for x, y, rot, w, h in ((-4.6, .6, .95, 1.8, 1.9), (-4.4, 3.4, .5, 1.7, 2.3), (4.5, 3.6, -.5, 1.8, 2.0), (-2.8, 6.6, .15, 1.8, 2.2), (6.9, 6.0, -.4, 1.9, 2.4), (-6.9, 6.0, .4, 2, 2.6), (3.2, 7.8, -.1, 1.8, 2.7), (-7.6, -1.6, 1.2, 1.8, 2.1), (-4.8, 9.5, .1, 2, 2.7), (6.0, 10, -.1, 2, 3)):
        house(p, (x, y, 0), rot, w, 1.6, h, seed=10 + i); i += 1
    bakery(p, (4.7, .2, 0), -.95); church(p, (.9, 11.5, 0), .1) if tower else None
    for x, y in ((-2.3, -2.2), (2.3, -2.2), (-2.4, 3.2), (2.4, 3.2)): lamp(p, (x, y, 0))
    for k in range(int(16 * dens)): a = r.uniform(0, 2 * pi); q = r.uniform(11, 16); pine(p, (q * math.cos(a), q * math.sin(a), 0), r.uniform(1, 1.8), k)
    for x, y, s in ((-3.2, -3.6, 1.1), (3.4, -3.3, 1.2), (-2.9, 1.9, .8), (6.3, -3.0, 1.3)): pine(p, (x, y, 0), s, int(x * 10))

# ------------------------------------------------------------ clouds
def cloud_meshes(n=4, seed=1, m=None):
    """cotton puffs: radial envelope of random overlapping balls"""
    out = []; m = m or mat('#f4f3ff', .95, .6, 5, sheen=.5, var=.03)
    for q in range(n):
        rg = np.random.RandomState(seed * 17 + q); me = sphere_mesh(64, 44); co = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
        N = 26; C = rg.normal(size=(N, 3)); C /= np.linalg.norm(C, axis=1)[:, None]; C *= rg.uniform(.42, .66, N)[:, None]; R = rg.uniform(.28, .46, N); d = np.full(len(co), .62)
        for c, r_ in zip(C, R): b_ = co @ c; h = r_ ** 2 - (c @ c - b_ ** 2); d = np.maximum(d, np.where((h > 0) & (b_ > 0), b_ + np.sqrt(np.maximum(h, 0)), 0))
        me.vertices.foreach_set('co', (co * d[:, None]).ravel()); me.update(); me.materials.append(m); out.append(bpy.data.objects.new('cl', me))
    return out
def cloud_sea(p, src, R=120, n=420, seed=3, rmin=0, s=(5, 13), z=0., flat=.55, hole=None):
    rg = random.Random(seed); L = []
    for i in range(n):
        a = rg.uniform(0, 2 * pi); r = math.sqrt(rg.uniform((rmin / R) ** 2, 1)) * R; x, y = r * math.cos(a), r * math.sin(a); k = rg.uniform(*s) * (1 + r / R)
        if hole and math.hypot(x - hole[0], y - hole[1]) < hole[2]: continue
        L.append(instance(rg.choice(src), (x, y, z + rg.uniform(-.25, .1) * k), (0, 0, rg.uniform(0, 6)), (k, k * rg.uniform(.8, 1.2), k * flat), p))
    return L
def moon(p, loc, r, em=1.25, col='#ffeec4'):
    k = ('moon', em, col); new = k not in lib._M; m = mat(col, emit=em, key=k)
    if new:
        nt = m.node_tree; N = nt.nodes; L = nt.links; b = [n for n in N if n.type == 'BSDF_PRINCIPLED'][0]; tc = N.new('ShaderNodeTexCoord'); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.7; n.inputs['Detail'].default_value = 3; L.new(tc.outputs['Object'], n.inputs['Vector']); r_ = N.new('ShaderNodeValToRGB'); e = r_.color_ramp.elements; e[0].position = .42; e[0].color = srgb('#d8bd90'); e[1].position = .56; e[1].color = srgb(col); L.new(n.outputs[0], r_.inputs[0]); L.new(r_.outputs[0], b.inputs['Emission Color']); b.inputs['Base Color'].default_value = (0, 0, 0, 1)
    return ell(loc, r, m, p, seg=96, rings=64)

# ------------------------------------------------------------ whale
def whale_mat(back, belly):
    m = mat(back, .55, .5, 1.3, coat=.25, var=.16, key=('wm', back, belly)); nt = m.node_tree; N = nt.nodes; L = nt.links; p = [n for n in N if n.type == 'BSDF_PRINCIPLED'][0]
    a = N.new('ShaderNodeAttribute'); a.attribute_name = 'bel'; mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; q = [i for i in mx.inputs if i.type == 'RGBA']; L.new(p.inputs['Base Color'].links[0].from_socket, q[0]); q[1].default_value = srgb(belly); L.new(a.outputs['Fac'], mx.inputs[0]); L.new([o for o in mx.outputs if o.type == 'RGBA'][0], p.inputs['Base Color']); return m
class Whale:
    """length ~20 along X (nose at -X), back at z~+2.6. town island on the back. bend>0 = arched (nose & tail down)."""
    def __init__(s, parent=None, back='#22407e', belly='#e9e2d6', glow='#7ff0ff', L=20., town=True, seed=0, houses=30, gn=170):
        from lib import _mk
        s.root = empty(parent=parent); s.L = L; s.nu, s.nv = 96, 64; U = np.linspace(0, 1, s.nu); A = np.linspace(0, 2 * pi, s.nv, endpoint=False); s.U, s.A = U, A
        r = np.interp(U, [0, .015, .05, .12, .22, .35, .5, .65, .8, .9, .96, 1.], [.02, .75, 1.35, 2.05, 2.65, 2.95, 2.8, 2.2, 1.3, .7, .45, .32]); k = np.ones(7) / 7; r2 = np.convolve(np.pad(r, 3, 'edge'), k, 'valid'); r = np.where((U > .04) & (U < .97), r2, r); s.r = r
        s.base = np.zeros((s.nu, s.nv, 3)); mk = lambda n, *a, **b: mat(*a, **b)
        for i in range(s.nu):
            u = U[i]
            for j, a in enumerate(A):
                c, sn = math.cos(a), math.sin(a); ry = r[i] * 1.02; rz = r[i] * (.86 if sn > 0 else (1.0 + .10 * math.exp(-((u - .2) / .16) ** 2)))
                g = 0
                if sn < -.12 and u < .52: g = -.085 * (0.5 + .5 * math.cos(a * 34)) ** 2 * ss(-sn, .12, .35) * ss(.52 - u, 0, .1) * ss(u, .02, .08)
                x = -L / 2 + u * L; s.base[i, j] = (x, (ry + g) * c, (rz + g) * sn + (.35 * math.sin(pi * u) if 0 else 0) + (u > .7) * (u - .7) * 2.2)
        F = [(i * s.nv + j, (i + 1) * s.nv + j, (i + 1) * s.nv + (j + 1) % s.nv, i * s.nv + (j + 1) % s.nv) for i in range(s.nu - 1) for j in range(s.nv)]; F += [tuple(range(s.nv)), tuple((s.nu - 1) * s.nv + j for j in range(s.nv - 1, -1, -1))]
        me = _mk('wh', s.base.reshape(-1, 3), F); s.o = bpy.data.objects.new('whale', me); link(s.o, s.root); me.materials.append(whale_mat(back, belly)); mi = []
        col = np.zeros((s.nu * s.nv, 4)); col[:, 3] = 1
        for i in range(s.nu):
            for j in range(s.nv): u = U[i]; e = lerp(-.22, -.70, ss(u, .1, .75)) + .05 * math.sin(u * 26) - .5 * ss(u, .72, .9); col[i * s.nv + j, :3] = 1 - ss(math.sin(A[j]), e - .05, e + .05)
        at = me.attributes.new('bel', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', col.ravel()); s.att = []; mb = mat(back, .55, .55, 1.3, coat=.25, var=.16)
        # eye
        s.eyes = []
        for sg in (-1, 1):
            e = s.attach(.165, .03, side=sg); g = empty((0, 0, 0), e, (0, 0, pi if sg > 0 else 0), 1); ell((0, .10, .01), (.50, .24, .45), mb, g, seg=64, rings=40); eb = ell((0, .02, 0), .33, eye_mat('#ffb43a'), g, seg=72, rings=48); up = ell((0, .02, 0), .365, mb, g, zmin=0., seg=64, rings=24); lo = ell((0, .02, 0), .36, mb, g, zmin=0., seg=64, rings=24); ell((sg * -.08, -.29, .13), .04, mat('#ffffff', emit=2.5), g, seg=12, rings=8); s.eyes.append((eb, up, lo))
        # mouth line
        s.mouth = [Tube([(0, 0, 0)] * 9, [.05] * 9, mat('#101a3a', .7, .2, 5), s.root, 10, 4) for _ in (0, 1)]
        # flippers & flukes (flattened tubes)
        s.fl = []
        for sg in (-1, 1): e = s.attach(.31, -.42, side=sg); t = Tube([(0, 0, 0), (.9, -1.2, -.25), (2.1, -2.5, -.5), (3.5, -3.5, -.5)] if 0 else [(0, .3, 0), (.5, -1.1, -.1), (1.5, -2.6, -.2), (2.9, -3.8, -.1)], [.75, .8, .6, .16], mb, e, 18, 8); t.o.scale = (1, 1, .38); s.fl.append((e, sg, t))
        s.tail = empty((0, 0, 0), s.root)
        for sg in (-1, 1): t = Tube([(-.5, 0, 0), (.6, sg * .9, .1), (1.5, sg * 2.1, .1), (2.5, sg * 3.3, -.05)], [.55, .85, .62, .08], mb, s.tail, 18, 8); t.o.scale = (1, 1, .3)
        rg = random.Random(seed + 9); gm = mat(glow, emit=6, key=('glow', glow))
        for i in range(gn):     # bioluminescent freckles
            u = rg.uniform(.05, .93); a = rg.uniform(-.38, .55); u += .10 * (abs(u - .165) < .06 and a < .30); sg = rg.choice((-1, 1)); e = s.attach(u, a, side=sg); ell((0, 0, 0), rg.choice((.035, .05, .05, .08)), gm, e, seg=8, rings=6)
        for i in range(12): u = rg.uniform(.01, .10); a = rg.uniform(.45, 1.2); e = s.attach(u, a, side=rg.choice((-1, 1))); lathe([(.12, -.03), (.11, .05), (.06, .1), (.04, .09)], mat('#d8d2c4', .8, .6, 8), parent=e, rot=(pi / 2, 0, 0), seg=10)
        # town island
        s.isl = empty((0, 0, 0), s.root); s.town = None
        if town:
            DETAIL[0] = False; t = empty(parent=s.isl); lathe([(3.7, -1.3), (4.1, -.6), (3.95, -.1), (3.4, .12), (2.0, .2), (.02, .22)], SNOW(), parent=t, seg=40, sc=(1.0, .56, 1)); lathe([(1.0, -1.7), (3.4, -1.25), (4.0, -.65), (3.7, -.3)], mat('#6a4a3a', .85, .8, 2), parent=t, seg=40, sc=(1.0, .56, 1))
            q = empty((0, 0, .2), t, sc=.27); cl, _, _ = clock_tower(q, (0, 1.0, 0)); church(q, (-6.2, .8, 0), .2); bakery(q, (3.4, -1.2, 0), -.2); rr = random.Random(seed + 3); used = [(0, 1.0), (-6.2, .8), (3.4, -1.2)]
            for i in range(400):
                a = rr.uniform(0, 2 * pi); r_ = math.sqrt(rr.random()); x, y = 12.3 * r_ * math.cos(a), 6.2 * r_ * math.sin(a)
                if all(math.hypot(x - a_, y - b_) > 2.35 for a_, b_ in used) and len(used) < houses: used.append((x, y)); house(q, (x, y, -.25 * r_ ** 3), rr.uniform(-.5, .5), rr.uniform(1.5, 1.9), 1.6, rr.uniform(1.7, 2.8), seed=seed * 50 + i) if rr.random() < .78 else pine(q, (x, y, 0), rr.uniform(1.3, 2.2), i)
            for i in range(26): a = rr.uniform(0, 2 * pi); lamp(q, (13.0 * math.cos(a) * rr.uniform(.6, .95), 6.6 * math.sin(a) * rr.uniform(.6, .95), 0))
            bake_join(t); DETAIL[0] = True; s.town = t; light('POINT', (0, -.6, 1.4), 260, '#ffb060', .5, parent=t); light('POINT', (-1.8, -1, 1.), 120, '#ffb060', .4, parent=t); light('POINT', (1.8, -1, 1.), 120, '#ffb060', .4, parent=t)
        s.set()
    def attach(s, u, a, side=1):
        e = empty((0, 0, 0), s.root); s.att.append((e, u, a, side)); return e
    def warp(s, P, bend, wag=0.):
        """bend along x in the xz plane"""
        P = np.asarray(P, float); x = P[..., 0]; z = P[..., 2]; L = s.L; kx = bend / L * 1.0
        th = kx * x + wag * np.clip((x / L - .12), 0, 1) ** 2 * 4
        if not hasattr(s, '_q') or s._q[0] != (bend, wag):
            X = np.linspace(-L * .7, L * .7, 561); T = kx * X + wag * np.clip((X / L - .12), 0, 1) ** 2 * 4; dx = X[1] - X[0]; cx = np.cumsum(np.cos(T)) * dx; cz = np.cumsum(-np.sin(T)) * dx; s._q = ((bend, wag), X, cx - cx[280], cz - cz[280])
        _, X, cx, cz = s._q; bx = np.interp(x, X, cx); bz = np.interp(x, X, cz); return np.stack([bx + z * np.sin(th), P[..., 1], bz + z * np.cos(th)], -1), th
    def surf(s, u, a, side):
        i = u * (s.nu - 1); i0 = min(int(i), s.nu - 2); f = i - i0; ang = a if side > 0 else pi - a; rr = lerp(s.r[i0], s.r[i0 + 1], f); sn = math.sin(ang); return np.array([-s.L / 2 + u * s.L, rr * 1.02 * math.cos(ang), rr * (.86 if sn > 0 else 1.03) * sn + max(0, u - .7) * 2.2]), ang
    def set(s, bend=.0, wag=0., flip=0., lid=.12, look=(0, 0), smile=1.):
        V, _ = s.warp(s.base, bend, wag); s.o.data.vertices.foreach_set('co', V.ravel()); s.o.data.update()
        for e, u, a, side in s.att:
            p, ang = s.surf(u, a, side); w, th = s.warp(p, bend, wag); e.location = w; e.rotation_euler = (Matrix.Rotation(float(th), 3, 'Y') @ Matrix.Rotation(-pi / 2 * -side * 0 + (0 if side < 0 else 0), 3, 'X')).to_euler()
        for (eb, up, lo) in s.eyes:
            eb.rotation_euler = (-look[1] * .5, 0, look[0] * .5); up.rotation_euler = (lerp(-.7, 1.5, lid), 0, 0); lo.rotation_euler = (pi + lerp(.9, -.1, lid), 0, 0)
        for q, sg in zip(s.mouth, (-1, 1)):
            P = [];
            for k in range(9): u = lerp(.004, .20, k / 8); a = lerp(-.10, -.46, ss(k / 8)) + .16 * smile * ss(k / 8, .62, 1); p, _ = s.surf(u, a, sg); p[1] *= 1.012; P.append(s.warp(p, bend, wag)[0])
            q.set(P, [.05] * 7 + [.06, .07])
        for e, sg, t in s.fl:
            e.scale = (1, sg * -1, 1); r = Matrix(e.rotation_euler.to_matrix()); e.rotation_euler = (r @ Matrix.Rotation(sg * (.35 + flip), 3, 'X')).to_euler()
        p = np.array([s.L / 2 - .1, 0, .66]); w, th = s.warp(p, bend, wag); s.tail.location = w; s.tail.rotation_euler = (0, float(th) + wag * .5, 0)
        p = np.array([-.3, 0, 2.45]); w, th = s.warp(p, bend, 0.); s.isl.location = w; s.isl.rotation_euler = (0, float(th), 0)
