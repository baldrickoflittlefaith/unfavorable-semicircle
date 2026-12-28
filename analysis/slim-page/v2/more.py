"""Three questions left open by again.py (25 December 2026).   nice PYTHON -B analysis/slim-page/v2/more.py MP4FOLDER > analysis/slim-page/v2/more.txt
Written before the run, after again.py had shown that the last two frames of each file lie near the colours due if the list goes on (seen: 26, 6, 17, 6, 10, 4, 0 levels, where two random frames are 40 apart):
A. THE EXTRA FRAMES. For one common shift s of 0 to 14,129 places the seven frames (SLIM 3's last one has no other frame of its corner in round 7) are compared with the corners due at place + s. If the list goes on, s = 0 comes first of all shifts whose seven corners have
   other frames. Because of the tint the comparison allows each colour to be lowered by the factor 0.875 in the extra frame. Then: does the extra frame equal the FIRST frames of the next video, which show the same corner? If the four videos were cut from one finished film, they are equal to within about 3 levels.
B. IS THE SLOW WAVE ONLY THE TINT? Rival to "in the same rhythm all colours become darker and lighter": the tint lowers the colours in half of the wave, and by itself makes a wave of brightness. If so, (1) frames of the quiet part have the same brightness wherever they lie in it, (2) frames of the other part in which
   no colour is lowered are not darker than the quiet ones, and (3) raising the lowered colours again takes away at least 80% of the wave. If the wave is separate, it stays.
C. The corner test, the turn and the return of round 7 on the MP4 copies alone, and the share of tinted frames."""
import sys, io, contextlib, numpy as np
src = open("analysis/slim-page/v2/again.py").read().replace("import glob, subprocess", "import glob, subprocess", 1)
with contextlib.redirect_stdout(io.StringIO()): exec(compile(src, "again.py", "exec"), globals())     # the same frames, corners and quiet parts; its output is not printed again
f0 = 0.875; T3 = np.array([[1, 1, 1], [f0, 1, 1], [1, f0, 1], [1, 1, f0], [f0, f0, 1], [f0, 1, f0], [1, f0, f0]])
med = {}                                                                 # clean colour of a corner in a round, or the brightest third of its frames where none is clean
for r in range(7):
    for k, L in g.items():
        q = np.array(L) + 2 + r * R; q = q[q < len(V)]; u = q[run[q]]
        if len(u): med[r, k] = np.median(V[u], 0)
        elif len(q): med[r, k] = np.percentile(V[q], 75, 0)
def tdist(x, k): return dist(k * T3, x).min()
ex = [(v, f, *divmod(v * N + f - 2, R)) for v in range(4) for f in (21600, 21601)]; ex = [e for e in ex if (e[2], int(P[e[3]])) in med]
def score(s):
    z = []
    for v, f, r, p in ex:
        q = p + s; rr = r + q // R; k = (rr, int(P[q % R]))
        if k not in med: return np.nan
        z.append(np.log(3 + tdist(C[v][f], med[k])))
    return np.mean(z)
sc = np.array([score(s) for s in range(-7000, 7000)]); s0 = np.arange(-7000, 7000); fin = ~np.isnan(sc); o = np.argsort(np.where(fin, sc, 9))[:3]
print(f"A. {len(ex)} extra frames, distance to the due corner, tint allowed: {[round(float(tdist(C[v][f], med[r, int(P[p])])), 1) for v, f, r, p in ex]}"); print(f"   {fin.sum()} shifts of -7,000 to 6,999 can be scored; best {[(int(s0[i]), round(float(np.exp(sc[i])) - 3, 1)) for i in o]}; middle {np.exp(np.nanmedian(sc)) - 3:.1f}")
for v in range(3):
    for j in (0, 1): r, p = divmod((v + 1) * N + j - 2, R); print(f"   SLIM {v} frame {21600 + j} {C[v][21600 + j]} | SLIM {v + 1} frame {j} {C[v + 1][j]} | apart {dist(C[v][21600 + j], C[v + 1][j]):.1f} | corner without tint, as far as known {med[r, int(P[p])]} | phase of the wave {((v + 1) * N + j) / p0 % 1:.2f}, {'tinted' if on[(v + 1) * N + j] else 'quiet'} part")
Y = np.array([.299, .587, .114]); al = [(f, r, k) for r in range(6) for k, L in g.items() for f in np.array(L) + 2 + r * R if not np.isnan(clean[r, k, 0]) and sum(run[np.array(L) + 2 + r * R]) >= 2 - (0 if run[f] else 1)]
FF = np.array([x[0] for x in al]); KK = np.stack([clean[r, k] for _, r, k in al])
for i, (f, r, k) in enumerate(al):                                       # a quiet frame is compared with the OTHER quiet frames of its corner
    if run[f]: q = np.array(g[k]) + 2 + r * R; q = q[run[q] & (q != f)]; KK[i] = np.median(V[q], 0)
rat = V[FF] / KK; dY = (V[FF] - KK) @ Y; fph = (FF / p0) % 1; wave = lambda y: 2 * abs((np.exp(-2j * np.pi * FF / p0) * (y - y.mean())).mean())
q = run[FF]; start = np.where(on[:400] & np.roll(run, 1)[:400])[0]; half = np.array([np.median(dY[q & (np.abs(fph - c) < .0125)]) for c in np.arange(.0125, 1, .025) if (q & (np.abs(fph - c) < .0125)).sum() > 50]); print(f"B. (1) quiet frames, brightness against the other quiet frames of their corner, by place in the wave: {half.round(1).tolist()}")
lo = rat < .93; hi = on[FF]; none = hi & ~lo.any(1); print(f"   (2) frames of the other part: {none.sum() / hi.sum():.0%} have no lowered colour, {(lo.sum(1)[hi] == 1).mean():.0%} one, {(lo.sum(1)[hi] == 2).mean():.0%} two, {(lo.sum(1)[hi] == 3).mean():.1%} three; brightness of those with none {np.median(dY[none]):+.2f} levels, of all {dY[hi].mean():+.2f}")
raised = np.where(lo & hi[:, None], V[FF] / f0, V[FF]); a0, a1 = wave(dY), wave((raised - KK) @ Y); print(f"   (3) wave of brightness {a0:.2f} levels; with the lowered colours raised again {a1:.2f} ({1 - a1 / a0:.0%} gone). A tint alone, with these shares and nothing else, would give {wave(np.where(hi, dY[hi].mean(), 0)):.2f}")
fine = [(round(c, 2), round(float(lo[np.abs(fph - c) < .01].any(1).mean()), 2)) for c in np.arange(.01, 1, .02)]; s = np.array([x[1] for x in fine]); print("   share of frames with a lowered colour, in 50 parts of the wave:", s.tolist(), f"| over a tenth in {(s > .1).mean():.0%}, over a quarter in {(s > .25).mean():.0%}, over half in {(s > .5).mean():.0%} of the wave")
pat = lo @ [1, 2, 4]; oo = np.argsort(FF); a_, b_ = oo[:-1], oo[1:]; adj = (np.diff(FF[oo]) == 1) & (pat[a_] > 0) & (pat[b_] > 0) & hi[a_] & hi[b_]; sh = np.bincount(pat[hi & (pat > 0)], minlength=8) / (hi & (pat > 0)).sum(); print(f"   colours lowered (red 1, green 2, blue 4, added): {dict(enumerate(sh.round(2).tolist()))}; other colours in the next frame in {(pat[a_] != pat[b_])[adj].mean():.0%} of {adj.sum()} pairs, by chance {1 - (sh ** 2).sum():.0%}")
t2 = np.array(list(corner_med(X, 2, (0, 1, 3, 5)).values())); m2 = np.concatenate([list(corner_med(X, 2 + s, (0, 1, 3, 5)).values()) for s in (367, 1009, 2503)]); print(f"C. MP4 of SLIM 0, 2 and 3 alone: corners {np.nanmedian(t2):.1f} levels, list moved {np.nanmedian(m2):.1f}; at or over the lowest 1% of these ({np.nanpercentile(m2, 1):.1f}): {(t2 >= np.nanpercentile(m2, 1)).sum()} of {(~np.isnan(t2)).sum()}")
cen = lambda x: x - np.nanmean(x, 0)
for nm, Z in (("WebM", V), ("MP4", X)): print("   round 7 turned back, on rounds 1 to 5,", nm, [(lambda x, y, ok: round(float(np.corrcoef(cen(x[ok]).ravel(), cen(y[ok] @ M).ravel())[0, 1]), 3) if ok.sum() > 500 else None)(Z[2 + r * R:][:1618], Z[seven], ~np.isnan(Z[2 + r * R:][:1618, 0]) & ~np.isnan(Z[seven][:, 0])) for r in range(5)])
bs = []
A5, B5 = clean[0, key], clean[5, key]
for _ in range(500): i = rng.integers(0, len(A5), len(A5)); bs.append(np.degrees(np.arccos((np.trace(turn(A5[i], B5[i])) - 1) / 2)))
print(f"   turn from all {len(A5)} corners without tint: {np.degrees(np.arccos((np.trace(M) - 1) / 2)):.1f} degrees, middle 95% of 500 redrawings {np.percentile(bs, [2.5, 97.5]).round(1)}")
