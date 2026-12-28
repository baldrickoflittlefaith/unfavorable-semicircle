"""HARVEST's frames read from the words of its wiki page alone: one frame of 50 x 50 pixels gives one colour,
the middle value of its 2,500 pixels. Also counts the stray dots (more than 60 levels from the middle value) and,
for each pair of neighbouring frames that both have three or more, the share of dots common to both.
python -B analysis/fresh-reader/harvest_picture_frames.py VIDEO OUT.rgb OUT.dots   (the video is read as a stream)"""
import subprocess, sys
import numpy as np
video, out, dots = sys.argv[1:4]
p = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-i', video, '-map', '0:v:0', '-fps_mode', 'passthrough',
                      '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE)
N, size = 1000, 50 * 50 * 3
colours, counts, shares, last = [], [], [], None
while True:
    b = p.stdout.read(N * size)
    if not b: break
    f = np.frombuffer(b, np.uint8).reshape(-1, 2500, 3)
    m = np.median(f, 1)
    d = (np.abs(f - m[:, None]) > 60).any(2)
    c = d.sum(1)
    e = np.concatenate([last if last is not None else np.zeros((1, 2500), bool), d])
    n = e.sum(1); low = np.minimum(n[1:], n[:-1])
    s = np.where(low >= 3, (e[1:] & e[:-1]).sum(1) / np.maximum(low, 1), -1)
    colours.append(m.astype(np.uint8)); counts.append(c); shares.append(s); last = d[-1:]
colours = np.concatenate(colours); colours.tofile(out)
np.stack([np.concatenate(counts), np.concatenate(shares)]).astype(np.float32).tofile(dots)
print('frames', len(colours), 'exit', p.wait())
