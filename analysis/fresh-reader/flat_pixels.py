"""One colour a frame, by average and by median, for a video named on the wiki page.
python -B analysis/fresh-reader/flat_pixels.py VIDEO OUT.npz"""
import subprocess, sys
import numpy as np
p = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-i', sys.argv[1], '-an', '-fps_mode',
    'passthrough', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
size, n = 7500, 500
mean, med, stray, same = [], [], [], []
last = None
while True:
    b = p.stdout.read(size * n)
    if not b: break
    f = np.frombuffer(b, np.uint8).reshape(-1, 2500, 3)
    m = np.median(f, axis=1)
    mean.append(f.mean(1)); med.append(m)
    far = (np.abs(f - m[:, None]).max(2) > 60)
    stray.append(far.sum(1))
    if last is None: last = np.zeros(2500, bool)
    prev = np.concatenate([last[None], far[:-1]])
    same.append((far & prev).sum(1)); last = far[-1]
np.savez(sys.argv[2], mean=np.concatenate(mean).astype(np.float32), med=np.concatenate(med).astype(np.float32),
         stray=np.concatenate(stray), same=np.concatenate(same))
print('frames', sum(map(len, med)))
