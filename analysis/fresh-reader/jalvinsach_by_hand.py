"""JALVINSACH: size, marks, moved rows, grid and first row, with only the words of the page (as it stood on 25 December 2026, morning).
FOLDER holds jal.rgb, one colour a frame, made with
ffmpeg -nostdin -i JALVINSACH.webm -map 0:v -fps_mode passthrough -vf scale=1:1:flags=area -pix_fmt rgb24 -f rawvideo jal.rgb </dev/null
HARVEST and 574016 are the same kind of file for these two videos.      python -B jalvinsach_by_hand.py FOLDER HARVEST.rgb 574016.rgb [put_back2.txt]"""
import sys
import numpy as np
load = lambda p: np.fromfile(p, np.uint8).reshape(-1, 3).astype(float); like = lambda a, b: float(np.corrcoef(np.ravel(a), np.ravel(b))[0, 1])
p, h, t = load(sys.argv[1] + '/jal.rgb'), load(sys.argv[2]), load(sys.argv[3]); g = p.mean(1)
print('== SIZE\nframes', len(p), '| pairs of equal lit neighbours', int(((p[1:] == p[:-1]).all(1) & (g[1:] > 40)).sum()), 'of', int((g[1:] > 40).sum()))
smooth = lambda v, n: np.convolve(v, np.ones(n) / n, 'same')
for n in (101, 51, 31): q = g - smooth(g, n); print('  drift removed over %d: likeness at distance' % n, {k: round(like(q[k:], q[:-k]), 3) for k in (250, 500, 995, 999, 1000, 1001, 1500, 2000)})
q = smooth(g, 7) - smooth(g, 101); r = {k: like(q[k:], q[:-k]) for k in range(100, 2100)}; print('  over 7 frames smoothed, best distances from 100 to 2,099:', sorted(r, key=r.get)[::-1][:6], 'at %.2f, middle %.3f' % (max(r.values()), np.median(list(r.values()))))
P = p.reshape(250, 1000, 3)
print('== MARKS'); H = h.reshape(-1, 750, 3)[0]; H = np.delete(H, np.arange(8, 750, 15), 0); white = H.mean(1) > 128; print('marks', len(white), 'white', int(white.sum()))
W2 = np.tile(white, 3)
def place(row, mark, on, n=700, reach=40):
    x = np.flatnonzero(P[row - 1, :, on].T.max(-1) > mark if isinstance(on, list) else P[row - 1, :, on] > mark); best = []
    for s in range(-reach, reach + 1): y = x - s; y = y[(y >= 0) & (y < n)]; best.append((W2[y].mean() if len(y) else 1, len(y), s))
    m = min(b[0] for b in best); return [b for b in best if b[0] == m]
for mark in (30, 64, 128):
    B = {r: place(r, mark, [0, 1, 2]) for r in range(2, 60)}; sh = {r: int(np.median([b[2] for b in B[r]])) for r in B}
    one = [B[r][0] for r in range(2, 30)]; hit, all_ = sum(round(b[0] * b[1]) for b in one), sum(b[1] for b in one)
    print('dots brighter than %d: rows 2 to 29: %d of %d under white, %.1f%% | rows 2 to 44 from %d to %d | share by row 30 to 50' % (mark, hit, all_, 100 * hit / all_, min(sh[r] for r in range(2, 45)), max(sh[r] for r in range(2, 45))), [round(100 * B[r][0][0]) for r in range(30, 51)])
B = {r: place(r, 64, [0, 1, 2]) for r in range(2, 45)}; moved = {r: B[r][0][2] for r in B}; print('amounts of rows 2 to 44', list(moved.values()))
print('red, green and blue separately, rows 2 to 28 with a common best place', sum(len({b[2] for b in place(r, 64, 0)} & {b[2] for b in place(r, 64, 1)} & {b[2] for b in place(r, 64, 2)} & {moved[r]}) > 0 for r in range(2, 29)), 'of 27')
print('chance, at the place of the next row:', '%.0f%%' % (100 * np.mean([W2[(lambda y: y[(y >= 0) & (y < 700)])(np.flatnonzero(P[r - 1].max(1) > 64) - moved[r] - 57)].mean() for r in range(2, 30)])))
print('== GRID'); D = P.max(2) > 64; gray = (P.max(2) - P.min(2) < 12) & D; v = gray[1:].sum(1).astype(float)
print('grey or white dots a row, by row number (counted from 1) in steps of 12:', {k: round(float(gray[[r for r in range(1, 250) if (r + 1) % 12 == k]].sum(1).mean()), 1) for k in range(12)})
c = D[60:].mean(0) - smooth(D[60:].mean(0), 25); c = c[100:900]; print('dots by column number in steps of 12, less the average around, in per cent:', {k: round(100 * float(c[[i for i in range(800) if (i + 101) % 12 == k]].mean()), 2) for k in range(12)})
print('== FIRST ROW'); keep = np.array([i for i in range(900) if not (i >= 15 and (i - 15) % 7 == 0)]); later = np.array([i for i in range(901) if not (i >= 16 and (i - 16) % 7 == 0)])
for k in (1,): print('the whole of 574016 one place later: difference %.1f' % abs(p[keep[:-1]] - t[1:]).mean(), 'one place earlier %.1f' % abs(p[keep[1:]] - t[:-1]).mean())
print('left out', 900 - len(keep), '| kept', len(keep), '| difference %.2f' % abs(p[keep] - t).mean(), '| gaps one pixel later', len(later), '%.1f' % abs(p[later[:773]] - t).mean())
print('lit share of row 1 %.0f%%, of rows 2 to 29 %.0f%%' % (100 * D[0].mean(), 100 * D[1:29].mean()), '| lit in the last 100 of row 1', int(D[0, 900:].sum()), 'white among them', int((P[0, 900:].min(1) > 200).sum()), '| the same columns of rows 2 to 29', int(D[1:29, 900:].sum()), 'white', int((P[1:29, 900:].min(1) > 200).sum()), '| rows without the 900', (len(p) - 900) / 1000)
print('== ROWS BELOW 44, each placed where the 12 rows on each side, smoothed over 9 pixels, predict its dots best; found on every second pixel, looked at on the others')
rng = np.random.default_rng(1)
def fit(U, start, known, turns=6):
    s = start.copy(); G = np.exp(-.5 * (np.arange(-12, 13) / 5.) ** 2); G[12] = 0; ker = np.ones(9) / 9
    for _ in range(turns):
        M = np.array([np.roll(U[r], -s[r]) for r in range(len(U))]).astype(float); M = np.array([np.convolve(m, ker, 'same') for m in M])
        for r in range(1, len(U)):
            if r + 1 in known: continue
            k = [i for i in range(r - 12, r + 13) if 1 <= i < len(U)]; w = G[[i - r + 12 for i in k]]; e = np.log((w @ M[k]) / w.sum() + .02); x = np.flatnonzero(U[r]); sc = [e[(x - a) % 1000][((x - a) >= 0) & ((x - a) < 1000)].sum() for a in range(-25, 26)]; s[r] = int(np.argmax(sc)) - 25
            M[r] = np.convolve(np.roll(U[r], -s[r]).astype(float), ker, 'same')
    return s
U = D & ~(np.isin((np.arange(1000) + 1) % 12, (7,)))[None]; U = U & ~(np.isin((np.arange(250) + 1) % 12, (7,)))[:, None]
ours = [int(v) for v in open(sys.argv[4]).read().split('shifts of rows 2 to 250: [')[1].split(']')[0].split(',')] if len(sys.argv) > 4 else None
half = (np.arange(1000) % 2 == 0)[None]; start = np.zeros(250, int)
for r in moved: start[r - 1] = moved[r]
s = fit(U & half, start, set(moved)); print('amounts below row 44 from', s[44:].min(), 'to', s[44:].max(), '| likeness of a row amount to the next %.2f' % like(s[45:], s[44:-1]))
def profile(U, s, lean):
    M = np.array([np.roll(U[r], -s[r]) for r in range(250)]).astype(float); out = np.zeros(400)
    for r in range(44, 250): c0 = int(round(79 + (286 - 79) * lean(r))); a = np.arange(c0 - 100, c0 + 300); ok = (a >= 0) & (a < 1000); out[ok] += M[r, a[ok]]
    return smooth(2 * 100 * out / 206, 7)
lean = lambda r: (r - 1) / 249
for n, a in (('as sent', start * 0), ('moved back', s), ('amounts in random order', np.r_[start[:44], rng.permutation(s[44:])])): f = profile(U & ~half, a, lean); print('  %-24s streak at most %.0f dots in 100, dark bands beside it %.1f and %.1f' % (n, f[40:160].max(), f[40:40 + int(f[40:160].argmax())].min(), f[40 + int(f[40:160].argmax()):200].min()))
hid = sorted(rng.choice(np.arange(6, 45), 20, False)); s2 = fit(U, np.array([0 if i + 1 in hid else v for i, v in enumerate(start)]), set(moved) - set(hid)); print('of 20 rows with known amounts, hidden, back within 4 pixels:', sum(abs(s2[r - 1] - moved[r]) <= 4 for r in hid))
if ours: full = fit(U, start, set(moved)); o = np.array(ours[43:]); print('against the amounts of the project, rows 45 to 250, within 4 pixels: %.0f%%; its amounts in 1,000 random orders at most %.0f%%' % (100 * np.mean(abs(full[44:] - o) <= 4), 100 * max(np.mean(abs(full[44:] - rng.permutation(o)) <= 4) for _ in range(1000))))
