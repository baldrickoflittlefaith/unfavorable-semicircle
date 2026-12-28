"""Typeface, whole line, filling of 2022, sensitivity, other places. python -B analysis/golden-line/rest.py PICTURE_2022.png FONTLIST"""
import sys; sys.path.insert(0, 'analysis/golden-line')
from verdana import *
rng = np.random.default_rng(7); by = words(); g, v, M = halves(); T = targets(M); t0 = SAY; T0, S = harvest(); B = lambda: until(lambda: rnd(rng, by, (5, 2, 6, 4)))
print('== TYPEFACES'); RG = []; RH = []
for p in open(sys.argv[2]).read().split('\n'):
    try:
        if not p or font(p, 40).getmask('T').getbbox() is None or font(p, 40).getmask('T').getbbox() == font(p, 40).getmask('E').getbbox(): continue
        n = os.path.basename(p)
        for s in range(3, 9):
            for t in (SAY, SAY + ' '):
                if sum(step(c, p, s) for c in t) == P:
                    gg, w = line(t, p, s); r = gg[:, 8:8 + w].copy(); r[:, :8] = np.minimum(255, r[:, :8] + gg[:, 8 + w:16 + w]); r[:, w - 8:] += gg[:, :8]; o = marks(r > LIMIT).astype(float)
                    c = unit(np.array([o[FOOT - 6 - y:FOOT + 3 - y] for y in range(-4, 5)])); RG.append((round(float(np.fft.ifft(np.conj(np.fft.fft(c, axis=2) * T[2]), axis=2).real.sum(1).max()), 3), n, s, 'space' if t[-1] == ' ' else 'no space', 'I = %d' % step('I', p, s)))
            if 310 <= sum(step(c, p, s) for c in S) <= 335: RH.append((compare(S, T0, p, s, LIMIT)[0], n, s))
        letter.cache_clear()
    except (OSError, ValueError): continue
print('GOLDEN: %d of the right width' % len(RG), sorted(RG, reverse=True)[:8]); print('HARVEST: %d of 310 to 335 columns' % len(RH), sorted(RH, reverse=True)[:8])
print('== THE WHOLE LINE, NOT FOLDED'); X0 = 384 + 3; N = 769 - X0
def whole(t): x, w = vgrey(t * (N // P + 2)); return outline(np.pad(x > LIMIT, ((0, 0), (1, 1))))[:, 1:-1][FOOT - 6:FOOT + 3, 8:8 + N].astype(float)
def like(o, b, ok): k = np.maximum(ok.sum(1, keepdims=True), 1); c = np.where(ok, o - (o * ok).sum(1, keepdims=True) / k, 0); d = np.where(ok, b - (np.where(ok, b, 0)).sum(1, keepdims=True) / k, 0); return float((c * d).sum() / np.sqrt((c * c).sum() * (d * d).sum()))
b = v[R0:R1, X0:]; ok = np.isfinite(b); q = like(whole(t0), b, ok)
o = [max(like(np.roll(whole(t), k, 1), b, ok) for k in range(P)) for t in (B() for _ in range(200))]; print('columns %d to 768, %.1f rounds; hidden places %.3f; phrase %.3f; 200 others at their best place: highest %.3f' % (X0, N / P, 1 - ok.mean(), q, max(o)))
print('marks left of column %d in rows 363 to 368:' % X0, int(np.nansum(v[363:369, 384:X0])))
for k in range(0, N - P + 1, P): print('   round %d: hidden %.2f, likeness %.3f' % (k // P + 1, 1 - ok[:, k:k + P].mean(), like(whole(t0)[:, k:k + P], b[:, k:k + P], ok[:, k:k + P])))
print('== THE FILLING OF 2022'); A = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(int); d = (A - g)[..., 1]; fill = d[364:367, X0:] > 16; dark = v[364:367, X0:] == 0
print('filled places in rows 364 to 366 from column %d: %d; dark in the video: %d; the rule "every dark place between the outlines is letter" agrees in %.3f of %d' % (X0, fill.sum(), dark.sum(), (fill == dark)[ok[3:6]].mean(), ok[3:6].sum()))
E2 = np.where(ok[3:6], np.where(dark, d[364:367, X0:], np.nan), np.nan); G2 = np.array([[np.nanmean(E2[y, c::P]) if np.isfinite(E2[y, c::P]).any() else np.nan for c in range(P)] for y in range(3)]); u = np.isfinite(G2)
sd = np.nanmean([np.nanstd(E2[y, c::P]) for y in range(3) for c in range(P) if u[y, c]]); print('green added at letter places: %d to %d; spread between rounds %.2f, between places %.2f' % (np.nanmin(G2), np.nanmax(G2), sd, np.nanstd(G2)))
def grade(t, free=True): r = round_of(t)[FOOT - 3:FOOT]; return max(np.corrcoef(np.roll(r, k, 1)[u], G2[u])[0, 1] for k in (range(P) if free else (0,)))
o = [grade(B()) for _ in range(200)]; print('grey levels of the drawing against the greens: phrase %.3f; 200 others at their best place: highest %.3f' % (grade(t0, False), max(o)))
for t in ('THREE IS ALWAYS MORE', 'THEME IS ALWAYS MORE', 'THERE IS ALWAYS NONE', 'THERE IN ALWAYS MORE'): print('   ', t, '%.3f' % grade(t, False))
print('foot of S, S and O one row lower (row 367): green in 2022, first round', A[367, X0:X0 + P, 1].tolist()); print('   the video there', g[367, X0:X0 + P, 1].tolist())
print('== OUR OWN PHRASES IN ROWS 371 TO 379'); gr = g.max(2)[371:380, X0:]; print('ground: of the places under 16, the brightest %d; hidden by stripes %.3f' % (gr[gr < 16].max(), (gr >= 16).mean()))
oth = [B() for _ in range(200)]
for rounds in (7, 1):
    for q in (1, .5, .25, .125, .0625):
        ok3 = 0; hs = []
        for _ in range(20):
            t = B(); m = np.roll(whole(t), int(rng.integers(P)), 1) * (rng.random((9, N)) < q); z = np.where(gr < 16, m, np.nan); z = z[:, :rounds * P]; f2 = np.zeros((769, 769)) * np.nan; f2[361:370, 384:384 + z.shape[1]] = z
            tt = targets([fold(f2, np.ones_like(SECOND))[0]]); a = vfit(t, tt)[0][0]; hs.append(a); ok3 += a > max(vfit(x, tt)[0][0] for x in oth if x != t)
        print('  %d round(s), share of marks kept %.4f: found %d of 20, mean likeness %.3f' % (rounds, q, ok3, np.mean(hs)), flush=True)
print('== OTHER PLACES IN GOLDEN'); hi, lo = g.max(2), g.min(2); neu = ((hi >= 16) & (hi <= 60) & (hi - lo < 16)).astype(float); n = neu.sum(1); top = np.argsort(-n)[:12]; print('neutral pixels of 16 to 60: %d, by row (row, number):' % n.sum(), [(int(y), int(n[y])) for y in top])
from scipy.signal import fftconvolve as fc
def everywhere(t): o = marks(round_of(t) > LIMIT)[FOOT - 8:FOOT + 4].astype(float); o = np.hstack([o, o]); o -= o.mean(1, keepdims=True); o /= np.sqrt((o * o).sum()); return fc(neu, o[::-1, ::-1], 'valid')
rowsum = lambda a: fc(a, np.ones((1, 2 * P)), 'valid'); rv = rowsum(neu) - rowsum(neu) ** 2 / (2 * P); sdv = np.sqrt(np.maximum(fc(rv, np.ones((12, 1)), 'valid'), 1.)); R = everywhere(t0) / sdv; C = np.max([everywhere(until(lambda: mixed(rng))) / sdv for _ in range(20)], 0)
hit = (R >= .4) & (R - C >= .1); y, x = np.nonzero(hit); far = np.abs(y - 358) > 6; print('places that count: %d, of these outside the line itself: %d' % (hit.sum(), far.sum())); Rf = R.copy(); Rf[350:367] = -1; i = np.unravel_index(Rf.argmax(), R.shape); print('highest elsewhere %.3f at row %d, column %d, mixed letters there %.3f; in the line %.3f' % (Rf[i], *i, C[i], R.max()))
