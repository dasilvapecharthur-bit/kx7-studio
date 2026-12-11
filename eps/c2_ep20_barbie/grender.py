import sys, subprocess, time
T_START = time.time()
sys.path.insert(0, '/home/claude/c2e20')
import numpy as np
from cshots import frame, DUR
RS = float(__import__('os').environ.get('RSCALE', '1.0')); FW, FH = int(round(720 * RS)), int(round(1280 * RS))
FPS = 30; N = int(DUR * FPS) + 1
a0 = int(sys.argv[1]); a1 = min(N, int(sys.argv[2]))
for s0 in range(a0, a1, 300):
    s1 = min(a1, s0 + 300); fn = '/home/claude/c2e20/out/seg_%05d.mp4' % s0
    import os
    if os.path.exists(fn): continue
    tmp = fn + '.part.mp4'
    if time.time() - T_START > 12000: print('TIME LIMIT', flush=True); break
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (FW, FH), '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '12', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    t0 = time.time()
    for f in range(s0, s1):
        try: im = frame(f / FPS)
        except Exception as e:
            print('ERR', f, e, flush=True); im = np.zeros((FH, FW, 3), np.uint8)
        p.stdin.write(np.ascontiguousarray(im, dtype=np.uint8).tobytes())
    p.stdin.close(); p.wait(); os.replace(tmp, fn); print('done', fn, round(time.time() - t0), 's', flush=True)
print('CHUNK DONE', a0, a1, 'N', N, flush=True)
