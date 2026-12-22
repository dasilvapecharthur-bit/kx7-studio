from lib import *
SKIN = '#f0b48a'
def hw(uz): return 1 + .02 * math.exp(-((uz + .10) / .45) ** 2) - .15 * ss(-uz, .25, 1.) - .03 * ss(uz, .3, 1)
def head_mesh(R):
    me = sphere_mesh(56, 40); co = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
    w = np.array([hw(z) for z in co[:, 2]]); co = np.stack([co[:, 0] * w * R[0], co[:, 1] * w * R[1], co[:, 2] * R[2]], -1); me.vertices.foreach_set('co', co.ravel()); me.update(); return me
def skin_mat(col, blush, cx, cy, cz, r=.085):
    m = mat(col, .58, .1, 7, sheen=.2, var=.03, key=('skin', col, cx, cz)); nt = m.node_tree; N = nt.nodes; L = nt.links; p = [n for n in N if n.type == 'BSDF_PRINCIPLED'][0]
    if 'blush' in N: return m
    tc = N.new('ShaderNodeTexCoord'); tc.name = 'blush'; ab = N.new('ShaderNodeVectorMath'); ab.operation = 'ABSOLUTE'; sp = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], sp.inputs[0]); ax = N.new('ShaderNodeMath'); ax.operation = 'ABSOLUTE'; L.new(sp.outputs['X'], ax.inputs[0])
    cb = N.new('ShaderNodeCombineXYZ'); L.new(ax.outputs[0], cb.inputs[0]); L.new(sp.outputs['Y'], cb.inputs[1]); L.new(sp.outputs['Z'], cb.inputs[2]); d = N.new('ShaderNodeVectorMath'); d.operation = 'DISTANCE'; d.inputs[1].default_value = (cx, cy, cz); L.new(cb.outputs[0], d.inputs[0])
    rr = N.new('ShaderNodeMapRange'); rr.interpolation_type = 'SMOOTHSTEP'; rr.inputs['From Min'].default_value = r * .25; rr.inputs['From Max'].default_value = r * 1.25; rr.inputs['To Min'].default_value = .20; rr.inputs['To Max'].default_value = 0; L.new(d.outputs['Value'], rr.inputs[0])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; q = [i for i in mx.inputs if i.type == 'RGBA']; L.new(p.inputs['Base Color'].links[0].from_socket, q[0]); q[1].default_value = srgb(blush); L.new(rr.outputs[0], mx.inputs[0]); L.new([o for o in mx.outputs if o.type == 'RGBA'][0], p.inputs['Base Color']); return m
class Face:
    """front = -Y. painted cheeks, flush glossy eyes with lash line, small nose, replacement mouth."""
    def __init__(s, head, R, skin, iris='#2f7fd6', er=.060, ex=.100, ez=.035, brow='#8a3a12', mouth_z=-.150, nose=None, nr=.040, lashes=False, brow_r=.015, blush='#e0806a', ey=1.18, brow_h=.0):
        s.h, s.R, s.er = head, R, er; s.mz = mouth_z; s.br = brow_r; s.bh = brow_h; s.eyes, s.lids, s.low, s.brows, s.cl = [], [], [], [], []
        def surf(x, z):
            uz = max(-.98, min(.98, z / R[2])); w = hw(uz); return -R[1] * w * math.sqrt(max(.02, 1 - (x / R[0] / w) ** 2 - uz ** 2))
        s.surf = surf; cx, cz = R[0] * .64, ez - .135; s.skin = skin_mat(skin, blush, cx, surf(cx, cz), cz); s.hm = bpy.data.objects.new('head', head_mesh(R)); s.hm.data.materials.append(s.skin); link(s.hm, head); lm = mat('#2a1614', .5, 0, var=0)
        for sg in (-1, 1):
            x = sg * ex; y = surf(x, ez) + er * .50; g = empty((x, y, ez), head, (0, 0, sg * .16), (1, .82, ey)); s.eyes.append(ell((0, 0, 0), er, eye_mat(iris, 1), g, seg=36, rings=24))
            up = empty((0, 0, 0), empty((0, 0, 0), g, (0, sg * .16, 0))); ell((0, 0, 0), er * 1.05, s.skin, up, zmin=0., seg=36, rings=14); P = [(er * 1.05 * math.cos(q), er * 1.05 * math.sin(q), 0) for q in np.linspace(pi * 1.02, pi * 1.98, 9)]; Tube(P, [.002] + [.0062] * 7 + [.002], lm, up, 8, 3)
            if lashes:
                for q in (.10, .24, .38): qq = pi * 2 - q * 1.2 if sg > 0 else pi + q * 1.2; c, n = math.cos(qq), math.sin(qq); Tube([(er * c, er * n, 0), (er * 1.28 * c, er * 1.28 * n, .02), (er * 1.45 * c, er * 1.42 * n, .055)], [.0048, .0036, .001], lm, up, 6, 3)
            s.lids.append(up); lo = empty((0, 0, 0), g); ell((0, 0, 0), er * 1.045, s.skin, lo, zmin=0., seg=36, rings=14); s.low.append(lo)
            s.brows.append((Tube([(-.1, 0, 0), (0, -.02, .02), (.1, 0, 0)], [brow_r] * 3, mat(brow, .7, .3, 20), head, 10, 5), sg))
            for dx, dz, r in ((-.24, .30, .12),): s.cl.append((ell((0, 0, 0), er * r, mat('#ffffff', emit=2.4), g, seg=12, rings=8), dx, dz))
        nm = mat(nose or skin, .5, .05, 10, var=.03, key=('nose', nose, skin)); z1, z0 = ez + .012, ez - .082; Tube([(0, surf(0, z1) + .012, z1), (0, surf(0, (z0 + z1) / 2) - nr * .28, (z0 + z1) / 2), (0, surf(0, z0) - nr * .95, z0)], [nr * .30, nr * .52, nr * .86], nm, head, 18, 6); [ell((sg * nr * .72, surf(nr * .7, z0) - nr * .20, z0 - nr * .12), (nr * .48, nr * .55, nr * .42), nm, head, seg=16, rings=12) for sg in (-1, 1)]
        s.nu = 25; nv = 7; s.nv = nv
        def grid(m):
            Fc = [(j * s.nu + i, j * s.nu + i + 1, (j + 1) * s.nu + i + 1, (j + 1) * s.nu + i) for j in range(nv - 1) for i in range(s.nu - 1)]
            me = _mk2(s.nu * nv, Fc); o = bpy.data.objects.new('m', me); me.materials.append(m); link(o, head); return o
        s.mo = grid(mat('#4a0f18', .5, 0, var=0)); s.te = grid(mat('#fff6e6', .35, 0, var=0)); s.to = grid(mat('#f0707a', .45, .1, 14, var=.04)); s.set()
    def wink(s, k):
        if k > 0: s.lids[1].rotation_euler = (lerp(-.8, 1.42, k), 0, 0); s.cl[1][0].hide_render = True
    def _g(s, o, W, zt, zb, off):
        P = []
        for j in range(s.nv):
            k = j / (s.nv - 1)
            for i in range(s.nu):
                u = -1 + 2 * i / (s.nu - 1); x = u * W; z = lerp(zt(u), zb(u), k); P.append((x, s.surf(x, z) - off, z))
        o.data.vertices.foreach_set('co', np.array(P).ravel()); o.data.update()
    def set(s, look=(0, 0), lid=.0, low=-1., brow=0., tilt=.1, smile=.5, open=0., wide=.080, round=0.):
        for e in s.eyes: e.rotation_euler = (-look[1] * .5, 0, look[0] * .5)
        for c, dx, dz in s.cl: v = Vector((dx + look[0] * .12, 0, dz + look[1] * .1)); v.y = -math.sqrt(max(.05, 1 - v.x ** 2 - v.z ** 2)); c.location = v * s.er * .985; c.hide_render = lid > .42
        for l, b in zip(s.lids, s.low):
            l.rotation_euler = (lerp(-.80, 1.42, clamp(lid)) if lid >= 0 else lerp(-.80, -1.2, -lid), 0, 0); b.rotation_euler = (pi - lerp(-1.25, .3, clamp((low + 1) / 2)), 0, 0)
        for b, sg in s.brows:
            ox = sg * (abs(s.eyes[0].parent.location.x) + .012); z0 = s.eyes[0].parent.location.z + s.er * 1.35 + .034 + .034 * brow + s.bh; pts = []
            for q in (-1, 0, 1): x = ox + q * .056; z = z0 + (.011 if q == 0 else 0) - tilt * .022 * (q * sg); pts.append((x, s.surf(x, z) - s.br * .4, z))
            r = s.br; b.set(pts, [r * .65, r * 1.15, r * .65])
        W = lerp(wide, wide * .5, round); th = .0065; e = .55 if open > .02 else 0
        zt = lambda u: s.mz + smile * .034 * abs(u) ** 1.9 + round * open * wide * .5 * (1 - u * u) + th * math.sqrt(max(0, 1 - u * u))
        zb = lambda u: s.mz + smile * .034 * abs(u) ** 1.9 - open * wide * 1.15 * math.sqrt(max(0, 1 - abs(u) ** 2.1)) - th * math.sqrt(max(0, 1 - u * u))
        s._g(s.mo, W, zt, zb, .006); s.te.hide_render = open < .3 or round > .5; s.to.hide_render = open < .25
        if not s.te.hide_render: s._g(s.te, W * .78, lambda u: zt(u * .78) - .005, lambda u: zt(u * .78) - .005 - min(.019, open * .03) * math.sqrt(max(.02, 1 - u ** 4)), .010)
        if not s.to.hide_render: s._g(s.to, W * .62, lambda u: zb(u * .62) + open * wide * .5 * math.sqrt(max(0, 1 - u * u)) + .006, lambda u: zb(u * .62) + .010, .009)
def _mk2(n, Fc):
    me = bpy.data.meshes.new('g'); me.from_pydata([(0, 0, 0)] * n, [], Fc); me.polygons.foreach_set('use_smooth', [True] * len(Fc)); me.update(); return me

def bend(a, c, L, hint):
    a, c = Vector(a), Vector(c); d = c - a; l = d.length; mid = (a + c) / 2
    if l < L: h = Vector(hint); h = h - d.normalized() * h.dot(d.normalized()) if l > 1e-6 else h; mid += h.normalized() * math.sqrt(max(0, (L / 2) ** 2 - (l / 2) ** 2)) * .85
    return mid
def fingers(h, sg, m):
    """4-finger cartoon hand, pointing along +Z of h (h is oriented along the forearm)"""
    ell((0, 0, .030), (.050, .028, .055), m, h, seg=20, rings=14)
    for i, x in enumerate((-.032, 0, .032)): l = (.068, .078, .066)[i]; Tube([(x * .85, 0, .060), (x * 1.15, -.006, .060 + l * .55), (x * 1.25, -.022, .060 + l)], [.0175, .0165, .0145], m, h, 10, 4)
    Tube([(-sg * .036, -.006, .020), (-sg * .066, -.014, .048), (-sg * .074, -.022, .082)], [.0185, .0175, .0150], m, h, 10, 4)
class Hum:
    """clay human. root origin = feet. total height ~1.75 for h=1"""
    def __init__(s, parent=None, skin=SKIN, top='#3f7fd0', top2=None, stripes=0, pants='#28406e', pants2=None, shoes='#c8362e', body=(.27, .23, .36), head=(.36, .33, .35), leg=.42, face={}, sleeve=.075, mitt=None):
        s.ob, s.ol = body, leg; leg = leg * 1.38; body = (body[0] * .84, body[1] * .86, body[2] * 1.26); head = (head[0] * .76, head[1] * .80, head[2] * .90); sleeve *= .86
        s.root = empty(parent=parent); s.leg = leg; s.hip = empty((0, 0, leg), s.root); b = body; s.b = b
        s.mtop = mat(top, .8, .45, 16, sheen=.5, col2=top2, stripes=stripes) ; mp = mat(pants, .8, .45, 16, sheen=.4, col2=pants2, stripes=stripes) ; s.msk = mat(skin, .58, .1, 7, sheen=.2, var=.03); ms = mat(shoes, .45, .25, 9, coat=.3)
        s.torso = empty((0, 0, 0), s.hip)
        lathe([(b[0] * .80, -.05), (b[0] * 1.0, .03), (b[0] * 1.02, .14), (b[0] * .92, b[2] * .6), (b[0] * .70, b[2] * .92), (b[0] * .42, b[2] * 1.08), (.02, b[2] * 1.12)], s.mtop, parent=s.torso, sc=(1, b[1] / b[0], 1))
        lathe([(.02, -.13), (b[0] * .6, -.12), (b[0] * .98, -.05), (b[0] * 1.0, .02), (b[0] * .9, .05)], mp, parent=s.torso, sc=(1, b[1] / b[0], 1))
        s.head = empty((0, 0, b[2] * 1.12 + head[2] * .93), s.torso); s.H = head; cyl((0, .01, b[2] * 1.10), .078, .20, s.msk, s.torso)
        s.face = Face(s.head, head, skin, **face)
        for sg in (-1, 1): ell((sg * head[0] * 1.0, .03, -.05), (.045, .065, .08), s.msk, s.head, (0, 0, sg * -.3), 18, 12)
        s.sh = [Vector((sg * b[0] * .74, 0, b[2] * .80)) for sg in (-1, 1)]; s.arms, s.hands = [], []; mh = mat(mitt, .8, .45, 16, sheen=.5) if mitt else s.msk
        for i, sg in enumerate((-1, 1)):
            s.arms.append(Tube([s.sh[i], s.sh[i] + Vector((sg * .2, 0, -.1)), s.sh[i] + Vector((sg * .3, 0, -.3))], [sleeve * 1.05, sleeve, sleeve * .95], s.mtop, s.torso))
            h = empty((0, 0, 0), s.torso); fingers(h, sg, mh); s.hands.append(h)
        s.legs, s.feet = [], []
        for i, sg in enumerate((-1, 1)):
            s.legs.append(Tube([(sg * .12, 0, 0), (sg * .13, 0, -leg / 2), (sg * .13, 0, -leg + .08)], [.105, .09, .08], mp, s.hip))
            f = empty((sg * .13, 0, -leg), s.hip); ell((0, -.045, .055), (.074, .135, .064), ms, f, seg=24, rings=14); box((0, -.045, .012), (.135, .255, .026), mat('#2a211c', .8, .3, 20), f, bev=.012); s.feet.append(f)
        s.set()
    def set(s, L=(-.42, -.08, .05), R=(.42, -.08, .05), fl=None, fr=None, head=(0, 0, 0), torso=(0, 0, 0), hr=((0, 0, 0), (0, 0, 0)), fro=((0, 0, 0), (0, 0, 0)), hint=(0, .3, -1), khint=(0, -1, 0)):
        """hand targets in torso space, feet in hip space"""
        s.head.rotation_euler = head; s.torso.rotation_euler = torso; ao = .52 * (s.ob[2] / .36) ** .3; al = ao * 1.16; kl = s.leg / s.ol
        for i, (t, sg) in enumerate(((L, -1), (R, 1))):
            a = s.sh[i]; t = a + (Vector(t) - Vector((sg * s.ob[0] * .74, 0, s.ob[2] * .80))) * (al / ao); d = t - a
            if d.length > al: t = a + d * al / d.length
            hh = Vector((sg * .6, hint[1], hint[2])); s.arms[i].set([a, bend(a, t, al, hh), t], [.074, .062, .055]); m_ = bend(a, t, al, hh); dr = (t - m_).normalized(); s.hands[i].location = t + dr * .012; q_ = dr.to_track_quat('Z', 'Y'); s.hands[i].rotation_euler = (q_.to_matrix() @ Euler(hr[i]).to_matrix()).to_euler()
        for i, (t, sg) in enumerate(((fl, -1), (fr, 1))):
            a = Vector((sg * .12, 0, 0)); t = Vector((t[0], t[1] * kl, t[2] * kl)) if t is not None else Vector((sg * .115, 0, -s.leg)); an = t + Vector((0, 0, .1)); s.legs[i].set([a * 1., bend(a, an, s.leg * .95, khint), an], [.092, .074, .064]); s.feet[i].location = t; s.feet[i].rotation_euler = fro[i]
def hairshell(head, H, m, fit=(1.06, 1.05, 1.06), line=.30, back=-.45, groove=0., n=26, loc=(0, .02, .02), seed=0):
    """closed hair cap following the head; hairline height: front `line` (in units of rz), back `back`."""
    V, F = [], []; A, R_ = 72, 26
    for i in range(R_ + 1):
        for j in range(A):
            a = 2 * pi * j / A; f = .5 - .5 * math.sin(a); f = f ** 1.5   # 1 at front (-y)
            zc = lerp(back, line, f) + .035 * math.sin(a * 9 + seed); th = math.acos(max(-1, min(1, zc))) * i / R_; w = hw(math.cos(th)); k = 1 + groove * math.cos(a * n) * math.sin(th) + .0
            if i == R_: k *= .955
            V.append((math.sin(th) * math.cos(a) * H[0] * fit[0] * w * k + loc[0], math.sin(th) * math.sin(a) * H[1] * fit[1] * w * k + loc[1], math.cos(th) * H[2] * fit[2] * k + loc[2]))
    for i in range(R_):
        for j in range(A): a, b = i * A + j, i * A + (j + 1) % A; F.append((a, a + A, b + A, b))
    from lib import _mk
    o = bpy.data.objects.new('hair', _mk('hair', V, F)); o.data.materials.append(m); link(o, head); return o
def lock(head, F, m, pts, r):
    """hair lock hugging the head: pts = (x, z, lift)"""
    return Tube([(x * .76, F.surf(x * .76, z * .93) - l * .8, z * .93) for x, z, l in pts], [q * .80 for q in r], m, head, 14, 6)
def milo(parent=None):
    s = Hum(parent, top='#f4efe2', top2='#3a78c9', stripes=4.2, pants='#f4efe2', pants2='#3a78c9', shoes='#d8402f', body=(.235, .205, .33), head=(.385, .355, .36), leg=.34, face=dict(iris='#2f9e6e', brow='#c2571a'))
    mh = mat('#e0691f', .5, .35, 12, sheen=.35); H = s.H; F = s.face
    hairshell(s.head, H, mh, line=.62, back=-.55, groove=.012, n=22)
    for p, r in (([(.16, .27, .0), (.02, .235, .035), (-.13, .17, .035), (-.23, .085, .02)], [.05, .075, .06, .012]), ([(.12, .27, .0), (.16, .22, .03), (.23, .15, .03), (.28, .06, .015)], [.05, .065, .05, .012]), ([(.10, .28, .0), (.03, .24, .04), (.0, .19, .045), (-.045, .13, .03)], [.05, .06, .045, .01])): lock(s.head, F, mh, p, r)
    for sg in (-1, 1): Tube([(sg * H[0] * .93, -.06, .12), (sg * H[0] * 1.05, -.05, .0), (sg * H[0] * 1.04, -.07, -.11)], [.045, .040, .010], mh, s.head, 12, 5)
    mc = mat('#d4352c', .85, .45, 18, sheen=.6); mw = mat('#fdf8ee', .9, .6, 22, sheen=.5)
    s.capg = empty((0, .055, H[2] * .72), s.head, (-.30, 0, 0)); torus((0, 0, 0), H[0] * .84, .046, mw, s.capg, sc=(1, .94, 1)); s.cap = Tube([(0, 0, 0)] * 2 + [(0, 0, .1 * i) for i in range(1, 5)], [.3] * 6, mc, s.capg, 24, 5); s.pom = ell((0, 0, 0), .070, mw, s.capg, seg=20, rings=14); s.setcap()
    my = mat('#f7bd34', .85, .5, 20, sheen=.5); torus((0, 0, s.b[2] * .98), .122, .048, my, s.torso, (.08, 0, 0), sc=(1.05, 1, .85)); s.scarf = Tube([(0, .1 * i, 0) for i in range(5)], [.06] * 5, my, s.torso, 12, 5); s.setscarf(0); return s
def _cap(s, dx=0., dy=.15, up=1., t=0., amp=.05):
    P = []; n = 6
    for i in range(n):
        k = i / (n - 1); w = amp * math.sin(t * 5 - k * 4) * k; P.append((dx * k * k * .66 + w, dy * k * k * .66 + w * .5, .24 * k ** .8 + up * .34 * k * k - (1 - up) * .21 * k ** 3))
    s.cap.set(P, [.236, .220, .176, .124, .072, .028]); s.pom.location = Vector(P[-1]) + Vector((dx, dy, up)).normalized() * .05
Hum.setcap = _cap
def _scarf(s, t, d=(0, 1, 0), L=.55, amp=.06, base=(.08, .10, None)):
    d = Vector(d).normalized(); u = d.cross(Vector((1, 0, 0))); u = u.normalized() if u.length > .1 else Vector((0, 0, 1)); b = Vector((base[0], base[1], s.b[2] * .98)); P = []
    for i in range(5): k = i / 4; P.append(b + d * L * k + u * amp * math.sin(t * 7 - k * 5) * (k + .15))
    s.scarf.set(P, [.036, .043, .046, .049, .052])
Hum.setscarf = _scarf
def glasses(s, r=.125, m=None):
    r = r * .60
    mg = m or mat('#d8a83a', .28, 0, metal=.8); F = s.face; ex = abs(F.eyes[0].parent.location.x); ez = F.eyes[0].parent.location.z; y = F.surf(ex, ez) - .052
    for sg in (-1, 1): torus((sg * ex, y, ez), r, .0065, mg, s.head, (pi / 2, 0, sg * .12), sc=(1, 1.06, 1), s1=48); Tube([(sg * (ex + r), y + .02, ez + .01), (sg * (s.H[0] * 1.05), y + .18, ez)], .006, mg, s.head, 8, 3)
    if r < ex: Tube([(-(ex - r), y, ez + .01), (0, y - .010, ez + .02), (ex - r, y, ez + .01)], .006, mg, s.head, 8, 4)
def grandma(parent=None):
    s = Hum(parent, top='#8f5ab8', pants='#8f5ab8', shoes='#f090b0', body=(.32, .27, .38), head=(.355, .33, .33), leg=.24, face=dict(iris='#4a8fd0', er=.050, ex=.094, brow='#b9bac4', brow_r=.014, nr=.042, mouth_z=-.150, blush='#e08a86'))
    mh = mat('#dfe0ea', .6, .3, 14, sheen=.5); H = s.H; hairshell(s.head, H, mh, line=.50, back=-.55, groove=.03, n=20); ell((0, .06, H[2] * 1.16), (.115, .11, .10), mh, s.head); torus((0, .06, H[2] * 1.04), .085, .018, mat('#f090b0', .6, .2), s.head); glasses(s, .118)
    [ell((.07 * 0, -s.b[1] * (.97 - .05 * i), .12 + .09 * i), .02, mat('#ffe9b8', .3, 0, coat=.5), s.torso, seg=12, rings=8) for i in range(3)]
    for i in range(17): a = pi * 2 * i / 17; ell((.135 * math.sin(a), -.125 * math.cos(a), s.b[2] * 1.03), .021, mat('#fdf6ee', .2, 0, coat=.6, var=0), s.torso, seg=14, rings=10)
    return s
def stache(s, m, w=.17, r=.045, z=None):
    F = s.face; z = z or F.mz + .045
    for sg in (-1, 1): Tube([(sg * .01, F.surf(0, z) - .02, z), (sg * w * .45, F.surf(w * .45, z) - .025, z - .004), (sg * w * .85, F.surf(w * .8, z) - .02, z - .012), (sg * w * 1.12, F.surf(w * .98, z) - .015, z + .035)], [r * .75, r, r * .65, r * .15], m, s.head, 14, 6)
def grandpa(parent=None):
    s = Hum(parent, top='#5a8f58', pants='#7a5c3e', shoes='#4a3020', body=(.31, .27, .40), head=(.35, .33, .35), leg=.36, face=dict(iris='#7a6238', er=.046, ex=.090, brow='#e6e6ea', brow_r=.024, nr=.055, mouth_z=-.180))
    mh = mat('#f0f0f5', .7, .4, 14, sheen=.5); H = s.H
    for sg in (-1, 1): ell((sg * H[0] * .93, .09, .02), (.060, .135, .115), mh, s.head)
    stache(s, mh, .115, .034, -.138); glasses(s, .11, mat('#3a2c28', .4, 0)); return s
def bob(parent=None):
    s = Hum(parent, skin='#e0a27a', top='#7fc4e8', top2='#fdfbf4', stripes=3.4, pants='#7fc4e8', pants2='#fdfbf4', shoes='#f2f0ea', body=(.36, .33, .42), head=(.36, .34, .36), leg=.40, sleeve=.085, face=dict(iris='#7a4a22', er=.054, ex=.096, brow='#2a1a12', brow_r=.021, nr=.056, mouth_z=-.180))
    m = mat('#2a1a12', .55, .3, 14, sheen=.3); H = s.H
    for sg in (-1, 1): ell((sg * H[0] * .94, .09, .03), (.050, .135, .105), m, s.head)
    stache(s, m, .115, .031, -.138); Tube([(0, .02, H[2] * .98), (.02, .0, H[2] * 1.16), (.09, -.02, H[2] * 1.22)], [.012, .012, .004], m, s.head, 8, 5); return s
def girl(parent=None):
    s = Hum(parent, skin='#9a6240', top='#f884b8', top2='#fff2f8', stripes=4.2, pants='#f884b8', pants2='#fff2f8', shoes='#7a5fe0', body=(.225, .20, .33), head=(.375, .345, .355), leg=.34, face=dict(iris='#8a5524', brow='#2a1812', blush='#e8604e', lashes=True))
    m = mat('#2c1a14', .75, .5, 20, sheen=.4); H = s.H; hairshell(s.head, H, m, line=.56, back=-.55, groove=.0); s.puffs = []; from sets import cloud_meshes
    for sg in (-1, 1):
        g = empty((sg * H[0] * .80, .05, H[2] * .86), s.head); o = cloud_meshes(1, 5 + sg, m)[0]; link(o, g); o.scale = (.150,) * 3; torus((-sg * .062, 0, -.075), .055, .018, mat('#ffd23a', .5, .2), g, (0, sg * .75, 0)); s.puffs.append(g)
    my = mat('#5fd8cc', .85, .5, 20, sheen=.5); torus((0, 0, s.b[2] * .98), .122, .048, my, s.torso, (.08, 0, 0), sc=(1.05, 1, .85)); s.scarf = Tube([(0, .1 * i, 0) for i in range(5)], [.06] * 5, my, s.torso, 12, 5); s.setscarf(0); return s

class Dog:
    """sausage dog; origin = body centre; faces -Y ... body along Y."""
    def __init__(s, parent=None, col='#b5682c'):
        s.root = empty(parent=parent); m = mat(col, .75, .5, 14, sheen=.5); m2 = mat('#7a3f18', .75, .5, 14, sheen=.5); mc = mat('#f0d2a4', .75, .4, 14, sheen=.4); s.body = Tube([(0, -.42, .02), (0, -.2, 0), (0, .05, -.02), (0, .3, 0), (0, .45, .02)], [.15, .185, .175, .18, .14], m, s.root, 18, 6)
        s.head = empty((0, -.52, .22), s.root); ell((0, 0, 0), (.185, .19, .18), m, s.head); ell((0, -.2, -.05), (.095, .15, .08), mc, s.head); ell((0, -.345, -.01), (.045, .04, .036), mat('#120c0c', .2, 0, coat=1, var=0), s.head); Tube([(0, -.3, .12), (0, -.36, .1)], [.0, .0], m, s.head, 4, 1)
        s.eyes, s.lids = [], []
        for sg in (-1, 1):
            g = empty((sg * .085, -.135, .065), s.head, (0, 0, sg * .2)); s.eyes.append(ell((0, 0, 0), .06, eye_mat('#5a3210'), g, seg=20, rings=14)); s.lids.append(ell((0, 0, 0), .064, m, g, zmin=0., seg=20, rings=10)); ell((sg * .092 + .012, -.193, .086), .011, mat('#ffffff', emit=2.2), s.head, seg=8, rings=5)
        s.ears = []
        for sg in (-1, 1): e = empty((sg * .15, .02, .09), s.head); ell((sg * .03, 0, -.13), (.035, .085, .16), m2, e); s.ears.append(e)
        s.tongue = Tube([(0, -.26, -.1), (0, -.3, -.13), (0, -.3, -.18)], [.03, .035, .03], mat('#f0707a', .4, .1), s.head, 8, 3)
        s.tail = Tube([(0, .5, .05), (0, .6, .1), (0, .7, .2)], [.05, .04, .02], m, s.root, 10, 4); torus((0, -.4, .09), .15, .03, mat('#d8322c', .5, .2), s.root, (1.05, 0, 0)); cyl((0, -.55, .0), .05, .02, mat('#ffcf3a', .25, 0, metal=.7), s.root, (pi / 2, 0, 0))
        s.legs = []
        for x, y in ((-.11, -.3), (.11, -.3), (-.11, .32), (.11, .32)): s.legs.append((Tube([(x, y, -.08), (x, y, -.18), (x, y, -.28)], [.06, .055, .06], m, s.root, 10, 4), x, y))
        s.set(0)
    def set(s, t=0., paddle=1., head=(0, 0, 0), ear=0., wag=1., lid=0., look=(0, 0), sp=9.):
        s.head.rotation_euler = head
        for i, (l, x, y) in enumerate(s.legs):
            a = paddle * math.sin(t * sp + i * pi * .5 + (pi if i in (1, 2) else 0)); l.set([(x, y, -.08), (x * 1.15, y + a * .06, -.19), (x * 1.2, y + a * .17, -.27 + abs(a) * .03)], [.062, .055, .062])
        s.tail.set([(0, .5, .05), (wag * .1 * math.sin(t * 16), .6, .12), (wag * .22 * math.sin(t * 16 - .6), .68, .24)], [.05, .04, .022])
        for e, sg in zip(s.ears, (-1, 1)): e.rotation_euler = (0, -sg * (.1 + ear * 1.9 + .15 * ear * math.sin(t * 8 + sg)), 0)
        for e, l in zip(s.eyes, s.lids): e.rotation_euler = (-look[1] * .5, 0, look[0] * .5); l.rotation_euler = (lerp(-.7, 1.4, clamp(lid)) if lid >= 0 else -1.1, 0, 0)

class Cow:
    def __init__(s, parent=None, seed=0):
        s.root = empty(parent=parent); m = mat('#f6f0e6', .8, .45, 8, sheen=.4, col2='#241c1e', spots=1.6 , coord='Generated', key=None); mp = mat('#f0a0a4', .6, .3, 9); md = mat('#3a2a24', .6, .3, 9)
        ell((0, 0, 0), (.5, .78, .5), m, s.root, seg=36, rings=24); s.head = empty((0, -.88, .32), s.root); ell((0, 0, 0), (.27, .28, .29), m, s.head); ell((0, -.2, -.12), (.22, .17, .15), mp, s.head)
        for sg in (-1, 1):
            ell((sg * .085, -.355, -.09), (.035, .02, .045), md, s.head, seg=12, rings=8); ell((sg * .33, .05, .08), (.14, .05, .07), m, s.head, (0, sg * .4, 0), 16, 10); Tube([(sg * .13, .03, .23), (sg * .2, .02, .33), (sg * .17, -.02, .43)], [.05, .04, .012], mat('#e8d8b0', .4, .2), s.head, 10, 4)
        s.eyes, s.lids = [], []
        for sg in (-1, 1):
            g = empty((sg * .12, -.2, .1), s.head, (0, 0, sg * .2)); s.eyes.append(ell((0, 0, 0), .085, eye_mat('#4a2a18'), g, seg=20, rings=14)); s.lids.append(ell((0, 0, 0), .091, mat('#f6f0e6', .8, .4, 8, sheen=.4), g, zmin=0.)); ell((sg * .12 + .02, -.281, .128), .015, mat('#ffffff', emit=2.2), s.head, seg=8, rings=5)
        s.jaw = ell((0, -.2, -.24), (.13, .11, .055), mp, s.head); s.legs = []
        for x, y in ((-.27, -.45), (.27, -.45), (-.27, .45), (.27, .45)): g = empty((x, y, -.3), s.root); cyl((0, 0, -.22), .12, .4, m, g, r2=.13); cyl((0, 0, -.45), .13, .12, md, g); s.legs.append(g)
        ell((0, .3, -.45), (.2, .2, .13), mp, s.root); s.tail = Tube([(0, .75, .15), (0, .95, .1), (0, 1.05, -.1)], [.04, .03, .05], m, s.root, 8, 4)
        torus((0, -.62, .1), .27, .035, mat('#c8322c', .5, .2), s.root, (1.2, 0, 0)); lathe([(.1, -.09), (.085, -.02), (.05, .06), (.01, .08)], mat('#f0b83a', .25, .1, metal=.8), (0, -.78, -.2), s.root)
    def set(s, t=0., kick=.5, chew=1., head=(0, 0, 0), lid=.25, look=(0, 0)):
        for i, g in enumerate(s.legs): g.rotation_euler = (kick * .7 * math.sin(t * 5 + i * 1.7), kick * .25 * math.sin(t * 3.3 + i), 0)
        s.head.rotation_euler = head; s.jaw.location = (.04 * chew * math.sin(t * 9), -.2, -.235 - .02 * abs(math.cos(t * 9)) * chew); w = math.sin(t * 4)
        s.tail.set([(0, .75, .15), (.12 * w, .95, .2), (.25 * w, 1.05, .32)], [.04, .03, .055])
        for e, l in zip(s.eyes, s.lids): e.rotation_euler = (-look[1] * .5, 0, look[0] * .5); l.rotation_euler = (lerp(-.7, 1.4, clamp(lid)), 0, 0)
