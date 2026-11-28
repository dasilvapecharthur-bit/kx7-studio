"""Render verification keyframes: for each shot, frames at 15/50/85 % (+ any extra shots) -> kf/<shot>_<pct>.png (full 720x1280)
usage: keyframes.py [shots comma list] [outdir]"""
import sys, os; sys.path.insert(0, '/home/claude/ep11')
import cv2, numpy as np
from cshots import *
from multiprocessing import Pool
names = sys.argv[1].split(',') if len(sys.argv) > 1 and sys.argv[1] != 'all' else [n for n, _ in ORDER]
od = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/ep11/kf'
os.makedirs(od, exist_ok=True)
jobs = [(n, f) for n in names for f in (.15, .5, .85)]
def run(j):
    n, f = j; st = SHT[n]; T_ = nxt(n) - st
    im = frame(st + f * T_)
    cv2.imwrite(f'{od}/{n}_{int(f * 100):02d}.png', cv2.cvtColor(im, cv2.COLOR_RGB2BGR))
    return n
if __name__ == '__main__':
    with Pool(2) as p: p.map(run, jobs)
    # per-shot strips (3 frames side by side, 360 px wide each) for fast review
    for n in names:
        ims = [cv2.imread(f'{od}/{n}_{p:02d}.png') for p in (15, 50, 85)]
        ims = [cv2.resize(i, (360, 640)) for i in ims]
        cv2.imwrite(f'{od}/strip_{n}.png', np.hstack(ims))
    print('ok', len(jobs))
