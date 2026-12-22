"""render.py shot [w spp k1,k2..]  -> preview stills   |  render.py all part nparts  -> frames"""
import sys, os, time, traceback; from lib import *; import shots as Q
def nf(i): return int(round(Q.CUTS[i] * Q.FPS)), int(round(Q.CUTS[i + 1] * Q.FPS))
def build(i, w, spp):
    Q.S.STEEP[0] = False; reset(); s = setup(w, w * 16 // 9, spp); T = Q.CUTS[i + 1] - Q.CUTS[i]; return s, Q.SHOTS[i](T), T
if sys.argv[1] != 'all':
    i = int(sys.argv[1]); w = int(sys.argv[2]); spp = int(sys.argv[3]); ks = [float(x) for x in sys.argv[4].split(',')]; s, u, T = build(i, w, spp)
    for j, k in enumerate(ks): u(k * T); s.render.filepath = f'/home/claude/whale/out/p{i:02d}_{j}.png'; t = time.time(); bpy.ops.render.render(write_still=True); print('T', i, j, round(time.time() - t, 1), flush=True)
else:
    order = [int(x) for x in sys.argv[2].split(',')]; hf = len(sys.argv) > 5; od = '/home/claude/whale/' + ('half' if hf else 'frames'); W, SP = int(sys.argv[3]), int(sys.argv[4])
    for i in order:
        a, b = nf(i); todo = [f for f in range(a, b) if not os.path.exists(f'{od}/{f:04d}.png')]
        if not todo: continue
        try:
            s, u, T = build(i, W, SP)
            for f in todo:
                if os.path.exists(f'{od}/{f:04d}.png'): continue
                t = time.time(); u((f - a + (.5 if hf else 0)) / Q.FPS); s.render.filepath = f'{od}/{f:04d}.png'; bpy.ops.render.render(write_still=True); print('F', i, f, round(time.time() - t, 1), flush=True)
        except Exception: print('ERR', i); traceback.print_exc()
