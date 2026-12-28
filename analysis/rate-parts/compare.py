"""Test 2 of CHECKS.txt: are the rows of notes one melody?   python -B compare.py > compare.txt   (needs notes.tsv, notes-part1.tsv)"""
import collections, csv, numpy as np, torch; from pathlib import Path
D = Path(__file__).resolve().parent; G = "cuda"; rg = np.random.default_rng(1); N = collections.defaultdict(lambda: collections.defaultdict(set))
for f in ("notes.tsv", "notes-part1.tsv"):
    for r in csv.DictReader(open(D / f), delimiter="\t"): N[int(r["part"])][int(r["beat"])].add((int(r["sample"][1:]), int(r["semitone"])))
def row(p, a=-999, b=999): d = {k: v for k, v in N[p].items() if a <= k <= b}; lo = min(d); return [d.get(k, set()) for k in range(lo, max(d) + 1)], lo
NS = 32; T = 128; MIN = 16
def cube(r, n, pitch=True):
    X = torch.zeros((NS if pitch else 1, T, n), device=G)
    for k, s in enumerate(r):
        for i, q in s:
            if pitch: X[i, q + 24, k] = 1
            else: X[0, 0, k] = 1
    return X
CA = {}
def side(a, pitch, n): x = cube(a, n, pitch); return torch.fft.fft2(x.to(torch.complex64)), x.sum((0, 1))
def best(a, b, pitch=True, full=False, mb=None):         # share of agreeing notes of the row with fewer notes in the stretch they have in common; best over shifts
    n = 1024; A = CA.get((id(a), pitch)); A = A if A else CA.setdefault((id(a), pitch), (a, *side(a, pitch, n))); _, FA, ca = A; Pb, cb = (lambda x: (torch.fft.fft(x, dim=1), x.sum((0, 1))))(cube(b, n, pitch)) if mb is None else mb; C = torch.fft.ifft2((torch.fft.fft(Pb, dim=2).conj() * FA).sum(0)).real; la, lb = len(a), len(b)
    Sa = torch.nn.functional.pad(ca.cumsum(0), (1, 0)); Sb = torch.nn.functional.pad(cb.cumsum(0), (1, 0)); sh = torch.arange(-(lb - MIN), la - MIN + 1, device=G)          # b's beat k lies on a's beat k + sh
    lo = sh.clamp(min=0); hi = (sh + lb).clamp(max=la); m = torch.minimum(Sa[hi] - Sa[lo], Sb[hi - sh] - Sb[lo - sh]).clamp(min=1); p = torch.arange(-24, 25, device=G) if pitch else torch.zeros(1, dtype=torch.long, device=G); V = C[p % T][:, sh % n] / m; V = torch.where(m >= 8, V, 0 * V); v, i = V.flatten().max(0); i = int(i)
    return (float(v), int(p[i // len(sh)]), int(sh[i % len(sh)]), int(m[i % len(sh)]), int((hi - lo)[i % len(sh)])) if full else float(v)
def order(n, per=None):                          # which beat goes where
    if per is None: return rg.permutation(n)
    q = rg.permutation(per); o = np.array([k // per * per + q[k % per] for k in range(n)]); return np.where(o < n, o, n)          # n = an empty beat
def test(lab, a, b, k=10000):
    for pitch in (True, False):
        v = best(a, b, pitch, True); o = "%s, %s: best agreement %.2f (pitch %+d, start %+d, notes %d, beats in common %d)" % (lab, "notes" if pitch else "starts alone", *v)
        for nm, per in (("all beats mixed", None), ("mixed inside the 17 beats", 17)): base = cube(b, 1024, pitch); PB, cB = torch.fft.fft(base, dim=1), base.sum((0, 1)); r = np.array([(lambda ix: best(a, b, pitch, mb=(PB[:, :, ix], cB[ix])))(torch.tensor(np.r_[order(len(b), per), np.arange(len(b), 1024)], device=G)) for _ in range(k if pitch else 1000)]); o += "; %s: middle %.2f, 99%% %.2f, highest %.2f, share as good %.4f" % (nm, np.median(r), np.quantile(r, .99), r.max(), (r >= v[0] - 1e-6).mean())
        print(o, flush=True)
if __name__ == "__main__":
    r1, r2, r3 = row(1)[0], row(2)[0], row(3)[0]; print("first beats", row(1)[1], row(2)[1], row(3)[1], "notes", [sum(map(len, r)) for r in (r1, r2, r3)]); test("part 2 with part 3", r2, r3); test("part 2 before and after 301 s", row(2, -99, 80)[0], row(2, 81, 999)[0], 2000); test("part 1 with part 2", r2, r1, 2000); test("part 1 with part 3", r3, r1, 2000)
    for i in range(6):
        only = lambda r: [{q for q in s if q[0] == i} for s in r]; a, b = only(r2), only(r3); print("sample A%02d alone: notes %d and %d" % (i, sum(map(len, a)), sum(map(len, b))), best(a, b, True, True) if min(sum(map(len, a)), sum(map(len, b))) >= 8 else "too few")
    import sys
    if len(sys.argv) > 1:
        globals()["MIN"] = 34; M = {p: [{q for q in s if q[0] == 0} for s in row(p)[0]] for p in (1, 2, 3)}; f0 = {p: row(p)[1] for p in M}; print("MAIN SAMPLE ALONE, 34 beats or more in common")
        for a, b in ((2, 3), (2, 1), (3, 1)):
            test("part %d with part %d" % (a, b), M[a], M[b]); v = best(M[a], M[b], True, True); sh = v[2] + f0[a] - f0[b]; print("   beat k of part %d lies on beat k %+d of part %d, pitch %+d" % (b, sh, a, v[1])); run = []; top = (0, 0)
            A = {k + f0[a]: {q for _, q in s} for k, s in enumerate(M[a])}; B_ = {k + f0[b]: {q + v[1] for _, q in s} for k, s in enumerate(M[b])}; ks = [k for k in sorted(B_) if k + sh in A]; print("   beat: part %d | part %d (moved by the pitch): " % (a, b), " ".join("%d:%s|%s" % (k, "/".join(map(str, sorted(A[k + sh]))) or ".", "/".join(map(str, sorted(B_[k]))) or ".") for k in ks))
            s0 = None
            for k in ks + [10 ** 6]:
                same = k in B_ and A[k + sh] == B_[k]
                if same and s0 is None: s0 = k
                if not same and s0 is not None: top = max(top, (k - s0, s0)) if k < 10 ** 6 else max(top, (ks[-1] - s0 + 1, s0)); s0 = None
            print("   longest stretch in which every beat agrees, silences included: %d beats, from beat %d of part %d" % (*top, b), "; notes in it", sum(len(B_[k]) for k in range(top[1], top[1] + top[0])))
