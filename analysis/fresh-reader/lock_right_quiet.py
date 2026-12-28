"""LOCK's right channel: where are the blocks that the count of changes treats as silent, and how loud are they? Blocks as in analysis/lock-right/screen.py.
python -B lock_right_quiet.py FOLDER [DOOM3.EXE]      FOLDER holds lock.f32; a second name may be DOOM3.exe, which is only read"""
import sys
import numpy as np
y = np.asarray(np.memmap(sys.argv[1] + '/lock.f32', '<f4', 'r').reshape(-1, 2)[:, 1], float)
P = 11815.4 / 160; e = np.arange(15 * P, len(y), P); c = np.r_[0, np.cumsum(y)]; v = np.diff(np.interp(e, np.arange(len(c)), c)) / P; v[1:] -= .9535 * v[:-1]; v = np.convolve(v, np.ones(3) / 3, 'same'); b = v[:len(v) // 160 * 160].reshape(-1, 160)
E = np.sqrt((b * b).sum(1)); q = E < .02; t = lambda i: (15 * P + i * 11815.4) / 48000
loud = np.array([np.sqrt((y[int(t(i) * 48000):][:11815] ** 2).mean()) for i in range(len(b))]); db = 20 * np.log10(np.maximum(loud, 1e-9)); end = np.flatnonzero(~q)[-1] + 1
print('blocks', len(b), '| silent', q.sum(), '| of them after the last heard block', len(b) - end, '(from %.1f s)' % t(end), '| before it, from block 140 on', q[140:end].sum())
print('loudness, dB below full: heard blocks, middle %.1f; silent ones before the end, middle %.1f, loudest %.1f; after the end, middle %.1f' % (np.median(db[~q]), np.median(db[140:end][q[140:end]]), db[140:end][q[140:end]].max(), np.median(db[end:])))
d = np.diff(np.r_[0, q[140:end].astype(int), 0]); a, z = np.flatnonzero(d == 1) + 140, np.flatnonzero(d == -1) + 140
print('silent stretches', len(a), '| longest:', ', '.join('%.1f to %.1f s' % (t(a[i]), t(z[i])) for i in np.sort(np.argsort(a - z)[:12]))); print('silent time before the end, from 0:34: %.1f s' % ((z - a).sum() * 11815.4 / 48000))
g = np.sort(E[140:end]); print('strength of a block, 5 10 15 20 25 30 50 90 of 100:', np.percentile(g, [5, 10, 15, 20, 25, 30, 50, 90]).round(4))
# a second way, without blocks: the greatest height in every tenth of a second
k = abs(y[:len(y) // 4800 * 4800]).reshape(-1, 4800).max(1) < .001; d = np.diff(np.r_[0, k.astype(int), 0]); a, z = np.flatnonzero(d == 1) / 10, np.flatnonzero(d == -1) / 10; o = z - a >= 1
print('greatest height under 0.001 for a second or more:', ', '.join('%.1f to %.1f s' % p for p in zip(a[o], z[o])), '| together %.1f s' % (z - a)[o].sum())
# how often does a valid piece of a real program decode to silence? The valid pieces of DOOM3.exe (first four bits 1101, all 33 beginnings), decoded one after another
import subprocess
if len(sys.argv) > 2:
    d = np.fromfile(sys.argv[2], np.uint8)
    for o2 in (0, 11, 22):
        f = d[o2:o2 + (len(d) - o2) // 33 * 33].reshape(-1, 33); f = f[f[:, 0] >> 4 == 13]
        w = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-f', 'gsm', '-i', '-', '-f', 's16le', '-'], input=f.tobytes(), capture_output=True).stdout, '<i2').reshape(-1, 160).astype(float); m = abs(w).max(1)
        print('DOOM3.exe from byte %d: valid pieces %d | decoded, greatest height under 0.001 of full: %d, under 0.01: %d, middle of all %.3f' % (o2, len(f), (m < 33).sum(), (m < 328).sum(), np.median(m) / 32768), '| one unchanging height through the block (spread under 0.001): %d, %.1f%%' % ((np.ptp(w, 1) < 33).sum(), 100 * (np.ptp(w, 1) < 33).mean()))
# at the edges of the silent stretches: does the wave fall back slowly, as a constant height does after a filter that removes slow waves, or stop at once?
for i in np.flatnonzero(o)[1:]:
    s = int(a[i] * 48000) - 14400; seg = np.array([y[s + j * 960:s + (j + 1) * 960].mean() for j in range(15)]); print('  before %.1f s, mean height every 0.02 s:' % a[i], seg.round(3).tolist())
