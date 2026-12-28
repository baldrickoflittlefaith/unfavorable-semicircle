"""Reader without a grid. Imported by read.py and shared.py."""
from lib import *
TUN = (-.012, 0., .012)
def atoms(ref, sts, L, back=False, tun=TUN, off=0.):
    r = torch.tensor(np.ascontiguousarray(ref[::-1] if back else ref).astype("f4"), device=G); o = []
    for s in sts:
        for d in tun: t = resample(r, 2 ** ((s + d + off) / 12))[:L]; o.append(t / t.norm())
    return o
class Sound:
    def __init__(s, Y): s.n = Y.shape[1]; s.N = 1 << int(np.ceil(np.log2(s.n + 4 * SR))); s.R = torch.tensor(Y, device=G); s.X = s.R.clone(); s.fresh()
    def fresh(s): s.F = torch.fft.rfft(s.R, s.N); s.E = torch.nn.functional.pad((s.X.double() ** 2).cumsum(1), (1, 0)); s.ER = torch.nn.functional.pad((s.R.double() ** 2).cumsum(1), (1, 0))
    def corr(s, T, batch=16):                    # yields (first index, |c| / norm of the residual under the atom), sides x atoms x n. The residual's energy is never taken below a quarter of the sound's own, or emptied places would give high values
        for g in range(0, len(T), batch):
            t = T[g:g + batch]; Z = torch.zeros((len(t), s.N), device=G)
            for i, a in enumerate(t): Z[i, :len(a)] = a
            Z = torch.fft.rfft(Z).conj(); C = torch.stack([torch.fft.irfft(Z * s.F[c], s.N)[:, :s.n] for c in (0, 1)]); del Z
            for i, a in enumerate(t): l = len(a); e = torch.maximum(s.ER[:, l:] - s.ER[:, :-l], .25 * (s.E[:, l:] - s.E[:, :-l])).clamp(min=.2 * l).sqrt().float(); C[:, i, :e.shape[1]] /= e; C[:, i, e.shape[1]:] = 0
            yield g, C
BIN = .05
def table(S, T, nt=3):                           # best |likeness| per 0.05 s for each semitone (best of the tunings): sides x semitones x bins, place, tuning
    bl = int(BIN * SR); nb = S.n // bl; V = torch.zeros((2, len(T) // nt, nb), device=G); K = torch.zeros((2, len(T) // nt, nb), dtype=torch.long, device=G); U = torch.zeros((2, len(T) // nt, nb), dtype=torch.long, device=G); of = torch.arange(nb, device=G) * bl
    for g, C in S.corr(T, 5 * nt):
        q = C[:, :, :nb * bl].abs().view(2, C.shape[1] // nt, nt, nb, bl); v, p = q.max(4); v, u = v.max(2); p = p.gather(2, u[:, :, None])[:, :, 0]; a = g // nt; V[:, a:a + v.shape[1]] = v; K[:, a:a + v.shape[1]] = p + of; U[:, a:a + v.shape[1]] = u
    return V, K, U
def bound(S, ref, sts, L, off=0., floor=.12):    # highest value of the sample backwards, per semitone, 2 to either side
    V = table(S, atoms(ref, sts, L, True, off=off))[0].amax((0, 2)); return torch.stack([V[max(0, i - 2):i + 3].max() for i in range(len(sts))]).clamp(min=floor)
def pick(S, D_, thr, sts, need=1.5, old=None):         # one round: the best notes that do not stand in each other's way -> list of (side, sample index, semitone, start sample, likeness, times)
    B = None
    for i, (T, t) in enumerate(zip(D_, thr)):
        V, K, U = table(S, T); q = V / t[None, :, None]
        if old: 
            for c, k, j in old.get(i, ()): q[c, j, max(0, k - 2):k + 3] = 0
        v, j = q.max(1); cur = torch.stack([v, torch.full_like(v, i), j.float(), K.gather(1, j[:, None])[:, 0].float(), U.gather(1, j[:, None])[:, 0].float(), V.gather(1, j[:, None])[:, 0]]); B = cur if B is None else torch.where(cur[:1] > B[:1], cur, B)
    B = B.cpu().numpy(); o = []
    for c in (0, 1):
        used = np.zeros(S.n + SR, bool)
        for b in np.argsort(-B[0, c]):
            v, i, j, k, u, l = B[:, c, b]
            if v < need: break
            i, j, k, u = int(i), int(j), int(k), int(u); a = D_[i][3 * j + u]
            if used[k:k + len(a)].mean() > .1: continue
            used[k:k + len(a)] = True; o.append((c, i, sts[j], k, float(l), float(v), j, u))
    return o
def take(S, D_, notes):
    for c, i, s, k, l, v, j, u in notes: a = D_[i][3 * j + u]; m = min(len(a), S.n - k); x = S.R[c, k:k + m]; x -= a[:m] * (x @ a[:m]) / (a[:m] @ a[:m])
    S.fresh()
def read(S, D_, thr, sts, rounds=8):
    al = []; old = collections.defaultdict(list)
    for _ in range(rounds):
        o = pick(S, D_, thr, sts, 1.5, old)
        if not o: break
        take(S, D_, o); al += o; [old[x[1]].append((x[0], int(x[3] / SR / BIN), x[6])) for x in o]
        if len(o) < 3: break
    return al
