"""Test 2 of CHECKS.txt: the samples of RATE and every place where each is played.   python -B notes.py FOLDER   writes hits.tsv (reference, side, start s, semitones, likeness) and refs.tsv; FOLDER keeps the waves of the references"""
import sys, time; from lib import *
W = Path(sys.argv[1]); A = dec(RATEF); R = [ready(A[c]) for c in (0, 1)]; raw = [level(even(A[c]), .4) for c in (0, 1)]; Y = [spec(y, 5 * SR) for y in R]; t0 = time.time()
PH2, PH3 = 220.49, 475.04; grid = {2: PH2 + B2 * np.arange(np.ceil((206 - PH2) / B2), np.floor((396 - PH2) / B2)), 3: PH3 + B3 * np.arange(np.ceil((420 - PH3) / B3), np.floor((545 - PH3) / B3))}
fh = open(D / "hits.tsv", "w"); fr = open(D / "refs.tsv", "w"); print("reference", "side", "start", "semitones", "likeness", sep="\t", file=fh); print("reference", "part", "side", "start", "length", "highest_backwards", "places_very_likely", sep="\t", file=fr); n = 0; refs = {}
for part, beat in ((2, B2), (3, B3)):
    g = grid[part]; cand = [(float(raw[c][int((t + beat / 2) * SR)]), c, float(t)) for c in (0, 1) for t in g if raw[c][int((t + beat / 2) * SR)] > .02 * raw[c].max()]; done = {(c, t): 0. for _, c, t in cand}; print("part", part, "beats with sound", len(cand), flush=True)
    if part == 3:                                # what the references of part 2 explain here
        for c, t in done:
            for h in ALL: done[c, t] = max(done[c, t], h[4] / h[5] if h[1] == c and abs(h[2] - t) < .06 * beat + .03 else 0)
    else: ALL = []
    for it in range(24):
        left = sorted([x for x in cand if done[x[1], x[2]] < 1.5], reverse=True)
        if not left: break
        _, c, t = left[0]; ref = R[c][int((t + .02) * SR):int((t + .02 + .9 * beat) * SR)]; name = "S%02d" % n; n += 1; bk = max(matrix(y, ref, QS, 9, True)[1] for y in Y); cnt = 0; np.save(W / (name + ".npy"), ref)
        for ch in (0, 1):
            rows, _ = matrix(Y[ch], ref, QS, 1.1 * bk)
            for a, st, v in peaks(rows, QS):
                on = a - .02 / 2 ** (st / 12); h = (name, ch, on, st, v, bk); ALL.append(h); cnt += v >= 1.5 * bk; print(name, "LR"[ch], "%.3f" % on, "%.2f" % st, "%.3f" % v, sep="\t", file=fh)
        for q in done:
            for h in ALL:
                if h[0] == name and h[1] == q[0] and abs(h[2] - q[1]) < .06 * beat + .03: done[q] = max(done[q], h[4] / h[5])
        done[c, t] = max(done[c, t], 9.); print(name, part, "LR"[c], "%.3f" % t, "%.3f" % (.9 * beat), "%.3f" % bk, cnt, sep="\t", file=fr); fh.flush(); fr.flush(); print("%.0f s" % (time.time() - t0), name, "LR"[c], "%.2f" % t, "backwards %.2f, places %d; beats left %d of %d" % (bk, cnt, sum(v < 1.5 for v in done.values()), len(cand)), flush=True)
