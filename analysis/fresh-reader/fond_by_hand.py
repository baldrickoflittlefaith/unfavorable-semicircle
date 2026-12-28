"""The picture of FOND with only the words of its page. FOLDER holds fond0.rgb to fond7.rgb (made as in fend_by_hand.py) and fond.f32, the sound of FOND 0.
python -B fond_by_hand.py FOLDER"""
import sys
import warnings
import numpy as np
warnings.simplefilter("ignore")
D = sys.argv[1] + '/'; like = lambda a, b: float(np.corrcoef(np.ravel(a), np.ravel(b))[0, 1])
v = [np.fromfile(D + 'fond%d.rgb' % n, np.uint8).reshape(-1, 3).astype(float) for n in range(8)]
f = np.concatenate([a[(np.arange(5700) * 7.5 + 3.75).astype(int)] for a in v]); g = f - f.mean(0); print('frames', {len(a) for a in v}, '| pixels', len(f))
r = {k: like(g[k:], g[:-k]) for k in range(1, 1001)}; print('likeness k places later:', {k: round(r[k], 2) for k in (199, 200, 201, 400, 600)}, '| best', max(r, key=r.get))
p = f.reshape(228, 200, 3); q = g.reshape(228, 200, 3); print('columns: neighbours %.2f, two apart %.2f | rows: %.2f, %.2f' % (like(q[:, 1:], q[:, :-1]), like(q[:, 2:], q[:, :-2]), like(q[1:], q[:-1]), like(q[2:], q[:-2])))
low = f.min(1); print('least of the three numbers 12 or more: %d | under 8: %d | between %d' % ((low >= 12).sum(), (low < 8).sum(), ((low >= 8) & (low < 12)).sum()), '| with 6 in place of 8, not on the page: %d, %d' % ((low < 6).sum(), ((low >= 6) & (low < 12)).sum()))
u = f / np.maximum(np.linalg.norm(f, axis=1), 1)[:, None]; ok = low >= 12
def turn(i, j): k = ok[i] & ok[j]; return round(float(np.median(np.degrees(np.arccos((u[i] * u[j]).sum(1)[k].clip(-1, 1))))), 2)
for st in range(6): b = np.arange(22800 + st, 45594, 6); print('FOND 4 to 7, groups begun', st, 'later: steps 1-2 to 5-6', [turn(b + a, b + a + 1) for a in range(5)], 'first and sixth', turn(b, b + 5))
print('row 48, pixels 111 to 116, counted from 1:', p[47, 110:116].astype(int).tolist())
for name, i, j, k in (('red and green', 0, 1, 2), ('green and blue', 1, 2, 0), ('red and blue', 0, 2, 1)):
    a = np.where((p[..., i] >= 12) & (p[..., j] >= 12) & (p[..., k] < 8), np.degrees(np.arctan2(p[..., j], p[..., i])), np.nan)
    for rest, d in (('rest: middle of the whole column', a - np.nanmedian(np.where(np.isfinite(a).sum(0) >= 30, a, np.nan), axis=0)), ('rest: middle of rows 101 to 228, steady columns (not on the page)', a - np.array([np.nanmedian(c) if np.isfinite(c).sum() >= 30 and np.subtract(*np.nanpercentile(c, [75, 25])) <= 4 else np.nan for c in a[100:].T]))):
        w = d[:, 100:] if i == 0 and j == 1 else d; s, t = w[:-1], w[1:]; o = np.isfinite(s) & np.isfinite(t) & (abs(s) >= 3) & (abs(s) <= 30) & ((abs(t) <= 35) | ('whole' in rest)); print('  %s, %s: %d pixels, error with 0.75 %.2f, as above %.2f' % (name, rest, o.sum(), np.median(abs(.75 * s[o] - t[o])), np.median(abs(s[o] - t[o]))))
x = np.memmap(D + 'fond.f32', '<f4', 'r').reshape(-1, 2)[:, 0]; T = 11386434; a = 100 * 44100; n = 4 * 44100
c = {k: like(x[a:a + n], x[a + T + k:a + T + k + n]) for k in range(-30, 31)}; k = max(c, key=c.get); print('left channel, four seconds from 1:40 against one turn later: best %.3f s, likeness %.3f; against a place ten seconds later still %.3f' % ((T + k) / 44100, c[k], like(x[a:a + n], x[a + T + k + 441000:a + T + k + 441000 + n])))
