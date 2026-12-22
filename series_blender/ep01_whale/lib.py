"""Clay stop-motion toolkit for Blender (bpy module), Cycles CPU."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, Euler, noise as mnoise
pi = math.pi
def lerp(a, b, k): return a + (b - a) * k
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ss(x, a=0., b=1.):
    k = clamp((x - a) / (b - a)); return k * k * (3 - 2 * k)
def eo(x, a=0., b=1.): return 1 - (1 - clamp((x - a) / (b - a))) ** 3
def back(x, a=0., b=1., s=1.7):
    k = clamp((x - a) / (b - a)) - 1; return 1 + (s + 1) * k ** 3 + s * k * k
def srgb(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c) + (1.,)

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); _M.clear()
    return bpy.context.scene
_M = {}
def link(o, parent=None):
    bpy.context.scene.collection.objects.link(o)
    if parent: o.parent = parent
    return o
def empty(loc=(0, 0, 0), parent=None, rot=(0, 0, 0), sc=1.):
    o = bpy.data.objects.new('e', None); link(o, parent); o.location = loc; o.rotation_euler = rot
    o.scale = (sc,) * 3 if not hasattr(sc, '__len__') else sc
    return o

# ------------------------------------------------------------ materials
def mat(col, rough=.62, bump=.25, bscale=9., emit=0., coat=0., sheen=0., metal=0., var=.12, col2=None, stripes=0., spots=None, key=None, coord='Object'):
    k = key or (col, rough, bump, bscale, emit, coat, sheen, metal, var, col2, stripes, spots, coord)
    if k in _M: return _M[k]
    m = bpy.data.materials.new('m'); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links
    p = N.get('Principled BSDF') or [n for n in N if n.type == 'BSDF_PRINCIPLED'][0]
    p.inputs['Roughness'].default_value = rough; p.inputs['Metallic'].default_value = metal
    p.inputs['Coat Weight'].default_value = coat; p.inputs['Coat Roughness'].default_value = .25
    p.inputs['Sheen Weight'].default_value = sheen; p.inputs['Sheen Roughness'].default_value = .4
    c = srgb(col)
    if emit:
        p.inputs['Base Color'].default_value = c; p.inputs['Emission Color'].default_value = c; p.inputs['Emission Strength'].default_value = emit
        _M[k] = m; return m
    tc = N.new('ShaderNodeTexCoord'); out = tc.outputs[coord]
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = bscale; nz.inputs['Detail'].default_value = 3.
    L.new(out, nz.inputs['Vector'])
    base = N.new('ShaderNodeMix'); base.data_type = 'RGBA'
    A = [s for s in base.inputs if s.type == 'RGBA']; F = base.inputs[0]; O = [s for s in base.outputs if s.type == 'RGBA'][0]
    A[0].default_value = tuple(x * (1 - var) for x in c[:3]) + (1,); A[1].default_value = tuple(min(1, x * (1 + var)) for x in c[:3]) + (1,)
    L.new(nz.outputs[0], F); src = O
    if col2:
        mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; B = [s for s in mx.inputs if s.type == 'RGBA']
        L.new(src, B[0]); B[1].default_value = srgb(col2); rmp = N.new('ShaderNodeValToRGB')
        if stripes:
            w = N.new('ShaderNodeTexWave'); w.bands_direction = 'Z'; w.inputs['Scale'].default_value = stripes; w.inputs['Distortion'].default_value = .6; w.inputs['Detail'].default_value = 0
            L.new(out, w.inputs['Vector']); L.new(w.outputs[0], rmp.inputs[0]); lo, hi = .48, .52
        else:
            w = N.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value = spots or 1.5; w.inputs['Detail'].default_value = 0
            L.new(out, w.inputs['Vector']); L.new(w.outputs[0], rmp.inputs[0]); lo, hi = .53, .55
        rmp.color_ramp.elements[0].position = lo; rmp.color_ramp.elements[1].position = hi
        L.new(rmp.outputs[0], mx.inputs[0]); src = [s for s in mx.outputs if s.type == 'RGBA'][0]
    L.new(src, p.inputs['Base Color'])
    if bump:
        b = N.new('ShaderNodeBump'); b.inputs['Strength'].default_value = bump; b.inputs['Distance'].default_value = .05
        L.new(nz.outputs[0], b.inputs['Height']); L.new(b.outputs[0], p.inputs['Normal'])
    _M[k] = m; return m

def eye_mat(iris='#2f7fd6', small=0):
    k = ('eye', iris, small)
    if k in _M: return _M[k]
    m = bpy.data.materials.new('eye'); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links
    p = [n for n in N if n.type == 'BSDF_PRINCIPLED'][0]
    p.inputs['Roughness'].default_value = .08; p.inputs['Coat Weight'].default_value = 1.; p.inputs['Coat Roughness'].default_value = .02
    tc = N.new('ShaderNodeTexCoord'); sp = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], sp.inputs[0])
    r = N.new('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'LINEAR'
    mr = N.new('ShaderNodeMath'); mr.operation = 'MULTIPLY_ADD'; mr.inputs[1].default_value = -.5; mr.inputs[2].default_value = .5
    L.new(sp.outputs['Y'], mr.inputs[0]); L.new(mr.outputs[0], r.inputs[0])   # y=-1 -> 1 (front)
    cr = r.color_ramp; cr.elements[0].position = 0; cr.elements[0].color = (.92, .92, .9, 1); cr.elements[1].position = 1; cr.elements[1].color = (.004, .004, .006, 1)
    c = srgb(iris)
    P_ = (.900, .905, .918, .945, .952) if small else (.850, .857, .875, .920, .926)
    for pos, col in zip(P_, ((.88, .88, .86, 1), tuple(x * .18 for x in c[:3]) + (1,), tuple(x * .8 for x in c[:3]) + (1,), tuple(min(1, x * 1.5) for x in c[:3]) + (1,), (.004, .004, .006, 1))):
        e = cr.elements.new(pos); e.color = col
    L.new(r.outputs[0], p.inputs['Base Color'])
    _M[k] = m; return m

# ------------------------------------------------------------ meshes
_meshc = {}
def _mk(name, verts, faces, smooth=True):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in verts], [], faces); me.update()
    if smooth: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    return me
def sphere_mesh(seg=28, rings=18, zmin=-1.):
    k = ('sph', seg, rings, zmin)
    if k in _meshc and _meshc[k].name in bpy.data.meshes: return _meshc[k].copy()
    V, Fc = [], []; th1 = math.acos(zmin)
    for i in range(rings + 1):
        th = th1 * i / rings
        for j in range(seg):
            a = 2 * pi * j / seg; V.append((math.sin(th) * math.cos(a), math.sin(th) * math.sin(a), math.cos(th)))
    for i in range(rings):
        for j in range(seg):
            a, b = i * seg + j, i * seg + (j + 1) % seg; Fc.append((a, a + seg, b + seg, b))
    return _mk('sph', V, Fc)
def ell(loc, sc, m, parent=None, rot=(0, 0, 0), seg=28, rings=18, zmin=-1.):
    o = bpy.data.objects.new('ell', sphere_mesh(seg, rings, zmin)); o.data.materials.append(m); link(o, parent)
    o.location = loc; o.scale = sc if hasattr(sc, '__len__') else (sc,) * 3; o.rotation_euler = rot; return o
def box(loc, size, m, parent=None, rot=(0, 0, 0), bev=.04, taper=1., wob=0., seed=0):
    x, y, z = [s / 2 for s in size]; rg = random.Random(seed); t = taper
    V = [(-x, -y, -z), (x, -y, -z), (x, y, -z), (-x, y, -z), (-x * t, -y * t, z), (x * t, -y * t, z), (x * t, y * t, z), (-x * t, y * t, z)]
    if wob: V = [tuple(c + rg.uniform(-wob, wob) for c in v) for v in V]
    me = _mk('box', V, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], True)
    o = bpy.data.objects.new('box', me); me.materials.append(m); link(o, parent); o.location = loc; o.rotation_euler = rot
    if bev:
        b = o.modifiers.new('b', 'BEVEL'); b.width = min(bev, min(size) * .49); b.segments = 3; b.limit_method = 'NONE'; b.harden_normals = False
    return o
def lathe(prof, m, loc=(0, 0, 0), parent=None, rot=(0, 0, 0), seg=28, sc=(1, 1, 1)):
    """prof: [(r,z)...] bottom->top"""
    V, Fc = [], []; n = len(prof)
    for r, z in prof:
        for j in range(seg): a = 2 * pi * j / seg; V.append((r * math.cos(a), r * math.sin(a), z))
    for i in range(n - 1):
        for j in range(seg): a, b = i * seg + j, i * seg + (j + 1) % seg; Fc.append((a, b, b + seg, a + seg))
    Fc.append(tuple(range(seg - 1, -1, -1))); Fc.append(tuple((n - 1) * seg + j for j in range(seg)))
    o = bpy.data.objects.new('lathe', _mk('lathe', V, Fc)); o.data.materials.append(m); link(o, parent); o.location = loc; o.rotation_euler = rot; o.scale = sc; return o
def cyl(loc, r, h, m, parent=None, rot=(0, 0, 0), r2=None, seg=24, bev=.02):
    r2 = r if r2 is None else r2; b = min(bev, h * .3, max(r, r2) * .5)
    pr = [(max(r - b, .001), -h / 2), (r, -h / 2 + b), (max(r2, .001), h / 2 - b), (max(r2 - b, .001), h / 2)]
    return lathe(pr, m, loc, parent, rot, seg)
def torus(loc, R, r, m, parent=None, rot=(0, 0, 0), sc=(1, 1, 1), s1=36, s2=14):
    V, Fc = [], []
    for i in range(s1):
        a = 2 * pi * i / s1
        for j in range(s2): b = 2 * pi * j / s2; V.append(((R + r * math.cos(b)) * math.cos(a), (R + r * math.cos(b)) * math.sin(a), r * math.sin(b)))
    for i in range(s1):
        for j in range(s2): Fc.append((i * s2 + j, ((i + 1) % s1) * s2 + j, ((i + 1) % s1) * s2 + (j + 1) % s2, i * s2 + (j + 1) % s2))
    o = bpy.data.objects.new('tor', _mk('tor', V, Fc)); o.data.materials.append(m); link(o, parent); o.location = loc; o.rotation_euler = rot; o.scale = sc; return o

class Tube:
    """smooth catmull-rom tube with per-point radius, updatable (fixed topology)."""
    def __init__(s, pts, rad, m, parent=None, seg=12, sub=6, cap=True):
        s.seg, s.sub, s.n = seg, sub, len(pts); s.R = (len(pts) - 1) * sub + 1
        cp = 3 if cap else 0; s.cp = cp; tot = s.R + 2 * cp
        Fc = [(i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j) for i in range(tot - 1) for j in range(seg)]
        Fc += [tuple(range(seg - 1, -1, -1)), tuple((tot - 1) * seg + j for j in range(seg))]
        V = s._verts(pts, rad); s.o = bpy.data.objects.new('tube', _mk('tube', V, Fc)); s.o.data.materials.append(m); link(s.o, parent)
    def _verts(s, pts, rad):
        P = np.array([tuple(p) for p in pts], float); n = len(P); rad = np.array([rad] * n if not hasattr(rad, '__len__') else rad, float)
        E = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); T = np.linspace(0, n - 1, s.R); i = np.minimum(T.astype(int), n - 2); f = (T - i)[:, None]
        p0, p1, p2, p3 = E[i], E[i + 1], E[i + 2], E[i + 3]
        C = .5 * (2 * p1 + (p2 - p0) * f + (2 * p0 - 5 * p1 + 4 * p2 - p3) * f ** 2 + (3 * p1 - p0 - 3 * p2 + p3) * f ** 3)
        r = rad[i] * (1 - f[:, 0]) + rad[i + 1] * f[:, 0]
        D = np.gradient(C, axis=0); D /= np.linalg.norm(D, axis=1)[:, None] + 1e-9
        if s.cp:
            a = np.array([.15, .6, .9]); b = np.sqrt(1 - (1 - a) ** 2)
            C = np.vstack([C[0] - D[0] * (r[0] * (1 - a))[:, None], C, C[-1] + D[-1] * (r[-1] * (1 - a[::-1]))[:, None]])
            D = np.vstack([[D[0]] * 3, D, [D[-1]] * 3]); r = np.concatenate([r[0] * b, r, r[-1] * b[::-1]])
        u = np.array([0, 0, 1.]) if abs(D[0][2]) < .9 else np.array([1., 0, 0]); U = np.zeros_like(D)
        for k in range(len(D)):
            u = u - D[k] * u.dot(D[k]); u = u / (np.linalg.norm(u) + 1e-9); U[k] = u
        W = np.cross(D, U); A = np.linspace(0, 2 * pi, s.seg, endpoint=False)
        V = C[:, None] + r[:, None, None] * (np.cos(A)[None, :, None] * U[:, None] + np.sin(A)[None, :, None] * W[:, None])
        return V.reshape(-1, 3)
    def set(s, pts, rad):
        s.o.data.vertices.foreach_set('co', s._verts(pts, rad).ravel()); s.o.data.update()

def text(txt, size, m, loc=(0, 0, 0), parent=None, rot=(pi / 2, 0, 0), ext=.02, font='/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf'):
    c = bpy.data.curves.new('t', 'FONT'); c.body = txt; c.size = size; c.extrude = ext; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.bevel_depth = ext * .25
    c.font = bpy.data.fonts.load(font, check_existing=True); o = bpy.data.objects.new('t', c); c.materials.append(m); link(o, parent); o.location = loc; o.rotation_euler = rot; return o

def children(o):
    r = [];
    for c in o.children: r += [c] + children(c)
    return r
def bake_join(root):
    """join every mesh/font under root into one mesh object expressed in root's space (static sets => fast sync)."""
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); inv = root.matrix_world.inverted()
    V, Fl, Fs, Mi, Sm, mats = [], [], [], [], [], []; nv = 0; objs = [c for c in children(root)]
    for o in objs:
        if o.type not in ('MESH', 'FONT'): continue
        me = o.evaluated_get(dg).to_mesh(); M = np.array(inv @ o.matrix_world); n = len(me.vertices)
        if not n: continue
        co = np.empty(n * 3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]; V.append(co)
        ml = np.empty(len(me.loops), int); me.loops.foreach_get('vertex_index', ml); Fl.append(ml + nv)
        ls = np.empty(len(me.polygons), int); me.polygons.foreach_get('loop_total', ls); Fs.append(ls)
        mi = np.empty(len(me.polygons), int); me.polygons.foreach_get('material_index', mi); mp = []
        for q in o.data.materials:
            if q not in mats: mats.append(q)
            mp.append(mats.index(q))
        Mi.append(np.array(mp or [0])[np.minimum(mi, max(0, len(mp) - 1))])
        s_ = np.empty(len(me.polygons), bool); me.polygons.foreach_get('use_smooth', s_); Sm.append(s_); nv += n
    V = np.vstack(V); Fl = np.concatenate(Fl); Fs = np.concatenate(Fs); Mi = np.concatenate(Mi); Sm = np.concatenate(Sm)
    me = bpy.data.meshes.new('joined'); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel())
    me.loops.add(len(Fl)); me.loops.foreach_set('vertex_index', Fl); me.polygons.add(len(Fs))
    me.polygons.foreach_set('loop_start', np.concatenate([[0], np.cumsum(Fs)[:-1]])); me.polygons.foreach_set('loop_total', Fs)
    for q in mats: me.materials.append(q)
    me.polygons.foreach_set('material_index', Mi); me.polygons.foreach_set('use_smooth', Sm); me.update(); me.validate()
    for o in objs: bpy.data.objects.remove(o, do_unlink=True)
    j = bpy.data.objects.new('joined', me); link(j, root); return j
def instance(src, loc, rot=(0, 0, 0), sc=1., parent=None):
    o = bpy.data.objects.new('i', src.data); link(o, parent); o.location = loc; o.rotation_euler = rot; o.scale = (sc,) * 3 if not hasattr(sc, '__len__') else sc; return o

# ------------------------------------------------------------ lights / world / camera / render
def light(kind, loc, energy, col='#ffffff', size=1., target=None, parent=None, spread=None):
    l = bpy.data.lights.new('l', kind); l.energy = energy; l.color = srgb(col)[:3]
    if kind == 'AREA': l.size = size
    elif kind == 'SUN': l.angle = size
    else: l.shadow_soft_size = size
    o = bpy.data.objects.new('l', l); link(o, parent); o.location = loc
    if target is not None: aim(o, target)
    return o
def aim(o, target, roll=0.):
    d = Vector(target) - Vector(o.location); q = d.to_track_quat('-Z', 'Y'); o.rotation_euler = (q.to_matrix() @ Matrix.Rotation(roll, 3, 'Z')).to_euler()
def world(top='#0a1240', mid='#2c3f9a', hor='#c06a9a', stars=1., strength=1., aurora=0., low=None):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; N = nt.nodes; L = nt.links
    bg = [n for n in N if n.type == 'BACKGROUND'][0]; tc = N.new('ShaderNodeTexCoord'); sp = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'], sp.inputs[0])
    m = N.new('ShaderNodeMath'); m.operation = 'MULTIPLY_ADD'; m.inputs[1].default_value = .5; m.inputs[2].default_value = .5; L.new(sp.outputs['Z'], m.inputs[0])
    r = N.new('ShaderNodeValToRGB'); L.new(m.outputs[0], r.inputs[0]); e = r.color_ramp.elements
    e[0].position = 0; e[0].color = srgb(low or '#8a8fd0'); e[1].position = 1; e[1].color = srgb(top)
    for pos, c in ((.40, low or '#8a8fd0'), (.5, hor), (.60, mid), (.80, top)): x = e.new(pos); x.color = srgb(c)
    src = r.outputs[0]
    def add(col, fac):
        a = N.new('ShaderNodeMix'); a.data_type = 'RGBA'; a.blend_type = 'ADD'; a.clamp_result = False; q = [s for s in a.inputs if s.type == 'RGBA']
        L.new(src, q[0]); q[1].default_value = col; L.new(fac, a.inputs[0]); return [s for s in a.outputs if s.type == 'RGBA'][0]
    if stars:
        for sc, th, st in ((38, .045, 1.), (90, .05, .6)):
            v = N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = sc; L.new(tc.outputs['Generated'], v.inputs['Vector'])
            g = N.new('ShaderNodeMath'); g.operation = 'LESS_THAN'; g.inputs[1].default_value = th; L.new(v.outputs['Distance'], g.inputs[0])
            u = N.new('ShaderNodeMath'); u.operation = 'MULTIPLY'; u.inputs[1].default_value = stars * st; L.new(g.outputs[0], u.inputs[0])
            z = N.new('ShaderNodeMath'); z.operation = 'MULTIPLY'; L.new(u.outputs[0], z.inputs[0]); k = N.new('ShaderNodeMath'); k.operation = 'GREATER_THAN'; k.inputs[1].default_value = .1; L.new(sp.outputs['Z'], k.inputs[0]); L.new(k.outputs[0], z.inputs[1])
            src = add((2.2, 2.3, 2.6, 1), z.outputs[0])
    if aurora:
        mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (2.2, 2.2, .5); L.new(tc.outputs['Generated'], mp.inputs[0])
        n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 2.; n.inputs['Detail'].default_value = 2; n.inputs['Distortion'].default_value = 1.6; L.new(mp.outputs[0], n.inputs['Vector'])
        rr = N.new('ShaderNodeValToRGB'); L.new(n.outputs[0], rr.inputs[0]); q = rr.color_ramp.elements; q[0].position = .5; q[0].color = (0, 0, 0, 1); q[1].position = .68; q[1].color = (0, 0, 0, 1); x = q.new(.57); x.color = (1, 1, 1, 1)
        hb = N.new('ShaderNodeValToRGB'); L.new(sp.outputs['Z'], hb.inputs[0]); q = hb.color_ramp.elements; q[0].position = .08; q[0].color = (0, 0, 0, 1); q[1].position = .8; q[1].color = (0, 0, 0, 1); x = q.new(.3); x.color = (1, 1, 1, 1)
        u = N.new('ShaderNodeMath'); u.operation = 'MULTIPLY'; L.new(rr.outputs[0], u.inputs[0]); L.new(hb.outputs[0], u.inputs[1])
        u2 = N.new('ShaderNodeMath'); u2.operation = 'MULTIPLY'; u2.inputs[1].default_value = aurora; L.new(u.outputs[0], u2.inputs[0]); src = add((.05, .9, .62, 1), u2.outputs[0])
    L.new(src, bg.inputs[0]); bg.inputs[1].default_value = strength; w.cycles.sample_map_resolution = 256; return w
class Cam:
    def __init__(s, lens=35, fstop=0., ortho=None):
        c = bpy.data.cameras.new('c'); s.o = bpy.data.objects.new('c', c); link(s.o); bpy.context.scene.camera = s.o
        c.sensor_fit = 'VERTICAL'; c.sensor_height = 36; c.lens = lens; c.clip_end = 3000; c.clip_start = .02; s.c = c
        if fstop: c.dof.use_dof = True; c.dof.aperture_fstop = fstop
    def set(s, loc, tgt, roll=0., focus=None, lens=None):
        s.o.location = loc; aim(s.o, tgt, roll); s.c.dof.focus_distance = focus if focus else (Vector(tgt) - Vector(loc)).length
        if lens: s.c.lens = lens
def setup(w=720, h=1280, spp=10):
    s = bpy.context.scene; r = s.render; r.engine = 'CYCLES'; c = s.cycles; c.device = 'CPU'; c.samples = spp; c.use_adaptive_sampling = False
    c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = 'FAST'; c.denoising_quality = 'BALANCED'
    c.max_bounces = 3; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transmission_bounces = 1; c.transparent_max_bounces = 4; c.caustics_reflective = False; c.caustics_refractive = False
    c.sample_clamp_indirect = 3; c.sample_clamp_direct = 12; c.use_light_tree = False; c.seed = 1; c.blur_glossy = 1
    r.resolution_x = w; r.resolution_y = h; r.resolution_percentage = 100; r.use_persistent_data = True; r.image_settings.file_format = 'PNG'; r.image_settings.compression = 20
    s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.view_settings.exposure = 0.; return s
