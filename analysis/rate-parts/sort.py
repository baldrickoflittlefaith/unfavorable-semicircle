"""Test 2 of CHECKS.txt, second reading: the samples of RATE learned one at a time, and the notes of every beat taken off one after the other.
python -B sort.py FOLDER          -> samples.tsv, notes.tsv (part, beat, side, sample, semitone, likeness, share, threshold); FOLDER/dict.npz
python -B sort.py FOLDER control  -> notes-control.txt (needs dict.npz)"""
import sys, time; import lib as L; L.SR = 8000; from lib import *; SR = 8000; NF = 16384; WIDE = np.array([s + d for s in range(-24, 25) for d in (-.012, 0., .012)]); ST = WIDE[36:-30]; MOST = 6
W = Path(sys.argv[1]); PH = {1: 30.49, 2: 220.49, 3: 475.04}; BT = {1: .503, 2: B2, 3: B3}; LIM = {1: (1.5, 188), 2: (206, 396), 3: (420, 545)}
def segments(R, raw, parts=(2, 3)):
    o = []
    for p in parts:
        b, h = BT[p], PH[p]
        for k in range(int(np.ceil((LIM[p][0] - h) / b)), int((LIM[p][1] - h) / b)):
            for c in (0, 1):
                t = h + k * b; l = raw[c][int((t + b / 2) * SR)]
                if l > .02 * raw[c].max(): a = int((t - .06 * b) * SR); n = int(1.06 * b * SR); o.append((p, k, c, float(l), R[c][a:a + n]))
    return o
def atoms(ref, back=False, st=None):               # each unit length, at most one beat of part 2 long
    st = ST if st is None else st; r = torch.tensor(np.ascontiguousarray(ref[::-1] if back else ref), device=G); Z = torch.zeros((len(st), NF), device=G); n = []
    for i, s in enumerate(st): t = resample(r, 2 ** (s / 12))[:int(1.0 * B2 * SR)]; Z[i, :len(t)] = t; n.append(len(t))
    return Z / Z.norm(dim=1, keepdim=True), n
class Beats:
    def __init__(s, seg): s.seg = seg; s.X = torch.zeros((len(seg), NF), device=G); s.lag = torch.tensor([int(.12 * BT[x[0]] * SR) for x in seg], device=G); s.n = torch.tensor([len(x[4]) for x in seg], device=G); [s.X.__setitem__((i, slice(0, len(x[4]))), torch.tensor(x[4], device=G)) for i, x in enumerate(seg)]
    def match(s, Rz, A):                         # residuals x atoms -> best likeness and lag. likeness against the residual under the atom (cut where the beat ends)
        Z, ln = A; F = torch.fft.rfft(Rz, NF); E = torch.nn.functional.pad((Rz.double() ** 2).cumsum(1), (1, 0)); mx = int(s.lag.max()) + 1; V = torch.zeros((len(Rz), len(ln)), device=G); K = torch.zeros((len(Rz), len(ln)), dtype=torch.long, device=G); i = torch.arange(mx, device=G)
        for j in range(len(ln)):
            c = torch.fft.irfft(F * torch.fft.rfft(Z[j]).conj(), NF)[:, :mx].abs(); e = (E[:, (i + ln[j]).clamp(max=NF)] - E[:, :mx]).clamp(min=1e-3 * ln[j]).sqrt().float(); part = ((s.n[:, None] - i) / ln[j]).clamp(max=1).clamp(min=.05).sqrt(); c = c / e / part * (i[None] <= s.lag[:, None]); V[:, j], K[:, j] = c.max(1)
        return V, K
    def fit(s, chosen):                          # chosen: per beat list of (atom wave, lag) -> residual, shares
        Rz = s.X.clone(); sh = []
        for b, ch in enumerate(chosen):
            if not ch: sh.append([]); continue
            n = int(s.n[b]); M = torch.zeros((n, len(ch)), device=G)
            for j, (a, l) in enumerate(ch): M[l:, j] = a[:n - l]
            q = torch.linalg.lstsq(M, s.X[b, :n, None]).solution; Rz[b, :n] = s.X[b, :n] - (M @ q)[:, 0]; sh.append((q[:, 0].abs() * M.norm(dim=0) / s.X[b, :n].norm()).tolist())
        return Rz, sh
def read(B, D_, thr):                            # D_: list of atoms sets; thr per sample -> notes per beat, residual
    ch = [[] for _ in B.seg]; nt = [[] for _ in B.seg]; Rz = B.X; live = torch.ones(len(B.seg), dtype=torch.bool, device=G); sh = [[] for _ in B.seg]
    for it in range(MOST):
        VS, KS = zip(*[B.match(Rz, A) for A in D_]); V = torch.stack([v / t for v, t in zip(VS, thr)], 1); K = torch.stack(KS, 1); v, w = V.flatten(1).max(1); add = (v >= 1.5) & live
        if not add.any(): break
        for b in torch.nonzero(add)[:, 0].tolist():
            i, j = divmod(int(w[b]), len(ST))
            if any(x[0] == i and x[1] == round(float(ST[j])) for x in nt[b]): live[b] = False; continue
            ch[b].append((D_[i][0][j], int(K[b, i, j]))); nt[b].append((i, round(float(ST[j])), float(V[b, i, j] * thr[i]), float(v[b])))
        live &= add; Rz, sh = B.fit(ch)
    return nt, Rz, sh
def learn(B, first, log):
    D_, thr, refs = [], [], []
    def add(ref): refs.append(ref); D_.append(atoms(ref)); thr.append(max(.12, float(B.match(B.X, atoms(ref, True))[0].max())))
    add(first)
    while len(D_) < 32:
        nt, Rz, sh = read(B, D_, thr); fr = (Rz.norm(dim=1) / B.X.norm(dim=1)).cpu().numpy(); raw = np.array([x[3] for x in B.seg]); print(time.strftime("%H:%M:%S"), len(D_), "samples; notes", sum(map(len, nt)), "beats with a note", sum(bool(x) for x in nt), "of", len(nt), "; left over, middle %.2f" % np.median(fr), file=log, flush=True)
        c = np.argsort(-(raw / raw.max() * fr * (fr > .5)))[:40]; best = (0,)
        for b in c:
            p = B.seg[b][0]; o = int(.06 * BT[p] * SR); ref = Rz[b, o:o + int(.95 * BT[p] * SR)].cpu().numpy(); A = atoms(ref); t = max(.12, float(B.match(Rz, atoms(ref, True))[0].max())); V = B.match(Rz, A)[0].max(1).values / t; V[b] = 0; g = V >= 1.5; k = float((V * g).sum())
            if int(g.sum()) >= 3 and k > best[0]: best = (k, ref, b, int(g.sum()))
        if best[0] == 0: break
        print("   next from part %d beat %d side %s, found again in %d beats" % (*B.seg[best[2]][:2], "LR"[B.seg[best[2]][2]], best[3]), file=log, flush=True); add(best[1])
    return D_, thr, refs
if __name__ == "__main__":
    A = dec(RATEF, SR); R = [ready(A[c]) for c in (0, 1)]; raw = [level(even(A[c]), .4) for c in (0, 1)]; seg = segments(R, raw); B = Beats(seg)
    if len(sys.argv) < 3:
        first = R[1][int(237.56 * SR):int((237.56 + .95 * B2) * SR)]; D_, thr, refs = learn(B, first, open(D / "sort.log.txt", "w")); np.savez(W / "dict.npz", thr=np.array(thr), **{"r%02d" % i: r for i, r in enumerate(refs)}); ST = WIDE; D_ = [atoms(r) for r in refs]; nt, Rz, sh = read(B, D_, thr)
        with open(D / "notes.tsv", "w") as f:
            print("part", "beat", "side", "sample", "semitone", "likeness", "times_backwards", "share", "seconds", sep="\t", file=f)
            for b, x in enumerate(nt):
                for (i, s, v, q), h in zip(x, sh[b]): print(seg[b][0], seg[b][1], "LR"[seg[b][2]], "A%02d" % i, s, "%.3f" % v, "%.2f" % q, "%.3f" % h, "%.2f" % (PH[seg[b][0]] + seg[b][1] * BT[seg[b][0]]), sep="\t", file=f)
        with open(D / "beats.tsv", "w") as f:
            print("part", "beat", "side", "notes", "left_over", sep="\t", file=f); fr = (Rz.norm(dim=1) / B.X.norm(dim=1)).tolist(); [print(x[0], x[1], "LR"[x[2]], len(n), "%.3f" % q, sep="\t", file=f) for x, n, q in zip(seg, nt, fr)]
    else:
        ST = WIDE; z = np.load(W / "dict.npz"); refs = [z["r%02d" % i] for i in range(len(z["thr"]))]; thr = list(z["thr"]); D_ = [atoms(r) for r in refs]
        if sys.argv[2] == "part1":
            seg = segments(R, raw, (1,)); B = Beats(seg); nt, Rz, sh = read(B, D_, thr); f = open(D / "notes-part1.tsv", "w"); print("part", "beat", "side", "sample", "semitone", "likeness", "times_backwards", "share", "seconds", sep="\t", file=f); [print(1, seg[b][1], "LR"[seg[b][2]], "A%02d" % i, s, "%.3f" % v, "%.2f" % q, "%.3f" % h, "%.2f" % (PH[1] + seg[b][1] * BT[1]), sep="\t", file=f) for b, x in enumerate(nt) for (i, s, v, q), h in zip(x, sh[b])]; print("beats", len(seg), "with a note", sum(bool(x) for x in nt))
        else:
            rg = np.random.default_rng(3)
            for lab, g in (("as loud as the sound there", 1.), ("6 dB under", .5)):
                S2 = []; pl = []; use = rg.choice(len(seg), 100, replace=False); base = read(B, D_, thr)[0]
                X = B.X.clone()
                for b in use:
                    i, j = int(rg.integers(10)), int(rg.integers(49)) * 3 + 1; a = D_[i][0][j]; l = int(rg.integers(0, int(.12 * BT[seg[b][0]] * SR))); n = int(B.n[b]); m = min(n - l, NF); w = torch.zeros(NF, device=G); w[l:l + m] = a[:m]; on = w.abs() > 0; X[b] += w * (g * (B.X[b][on].norm() / w.norm())); pl.append((int(b), i, round(float(ST[j]))))
                keep = B.X; B.X = X; nt = read(B, D_, thr)[0]; B.X = keep; ok = sum(any(q[:2] == (i, s) for q in nt[b]) for b, i, s in pl); anyp = sum(any(q[0] == i for q in nt[b]) for b, i, s in pl)
                old = [{q[:2] for q in base[b]} for b, _, _ in pl]; false = sum(len({q[:2] for q in nt[b]} - o - {(i, s)}) for (b, i, s), o in zip(pl, old)); lost = sum(len(o - {q[:2] for q in nt[b]}) for (b, i, s), o in zip(pl, old)); print(lab, ": right sample and semitone", ok, "of 100; right sample, any semitone", anyp, "; new notes that were not laid", false, "; earlier notes lost", lost, "of", sum(map(len, old)))
