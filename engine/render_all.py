import sys; sys.path.insert(0, '/home/claude/v3')
import sys, subprocess, time
T_START = time.time()
import shots_a, shots_b, shots_c
from rend import *
FPS = 30
N = int(DUR * FPS) + 1
srt = sorted(SH.items(), key=lambda x: x[1])
starts = [t for _, t in srt]; names = [n for n, _ in srt]
def at(t):
    i = max(j for j in range(len(starts)) if starts[j] <= t + 1e-6) if t >= starts[0] else 0
    st = starts[i]; en = starts[i + 1] if i + 1 < len(starts) else DUR
    T = en - st; lt = t - st
    return names[i], min(lt / T, 1.0), lt, T
seg = 300
a0 = int(sys.argv[1]) if len(sys.argv) > 1 else 0
N = min(N, int(sys.argv[2])) if len(sys.argv) > 2 else N
for s0 in range(a0, N, seg):
    s1 = min(N, s0 + seg); fn = 'out/seg_%05d.mp4' % s0
    import os
    if os.path.exists(fn): continue
    if time.time() - T_START > 5400: print('TIME LIMIT', flush=True); break
    tmp = fn + '.part.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W_, H_), '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    t0 = time.time()
    for f in range(s0, s1):
        n, u, lt, T = at(f / FPS)
        try:
            im = SHOTS[n](u, lt, T)
        except Exception as e:
            print('ERR', n, f, e, flush=True); im = np.zeros((H_, W_, 3), np.uint8)
        p.stdin.write(np.ascontiguousarray(im, dtype=np.uint8).tobytes())
    p.stdin.close(); p.wait(); os.replace(tmp, fn)
    print('done', fn, round(time.time() - t0), 's', flush=True)
print('ALL DONE', flush=True)
