"""Part A of CHECKS.txt: compares the blocks at which LOCK's right channel changes with the places where a file, opened as GSM, would give a new sound.
  python -I -B screen2.py LOCK.f32 FOLDER_OR_FILE ... >> screen2.txt     (--luck: also shuffled frames)     needs analysis/lock-right/ beside it
Two forms: 1 = frame starts with 1101 (first search); 2 = it also differs from the last such frame. Files are read as data, never run."""
import sys, os, hashlib, numpy as np, scipy.fft as F
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../lock-right"))
from screen import pattern, FIRST
def forms(a, o):
    n = (len(a) - o) // 33; f = a[o:o + n * 33].reshape(-1, 33); g = f[:, 0] >> 4 == 13; i = np.flatnonzero(g); h = g.copy()
    if len(i) > 1: h[i[1:]] = (f[i[1:]] != f[i[:-1]]).any(1)
    return g, h
def screen2(r, a, offs=range(33)):
    """best (phi, offset, direction, first frame under LOCK's list, frames of overlap, form)"""
    n = len(r); best = (0.,)
    for o in offs:
        fs = forms(a, o); m = len(fs[0])
        if m < n // 3: continue
        L = F.next_fast_len(m + 2 * n, real=True); on = np.zeros(m + 2 * n, "f4"); on[n:n + m] = 1; O = F.rfft(on, L); C = np.r_[0, np.cumsum(on, dtype=float)]; N = C[n:2 * n + m] - C[:m + n]
        ws = [(b, np.conj(F.rfft((np.r_[0, r[::-1][:-1]] if b else r).astype("f4"), L))) for b in (0, 1)]; sr = [F.irfft(O * w, L)[:m + n] for _, w in ws]
        for k, g in enumerate(fs):
            if k and (fs[1] == fs[0]).all(): continue
            G = np.zeros(m + 2 * n, "f4"); G[n:n + m] = g; c = np.r_[0, np.cumsum(G, dtype=float)]; sg = c[n:2 * n + m] - c[:m + n]; S = F.rfft(G, L)
            for (b, w), s in zip(ws, sr):
                q = F.irfft(S * w, L)[:m + n]; ok = (N > n / 3) & (sg > 8); p = np.where(ok, (N * q - s * sg) / np.sqrt(np.maximum((N * s - s * s) * (N * sg - sg * sg), 1)), 0); i = int(p.argmax())
                if p[i] > best[0]: best = (float(p[i]), o, "backwards" if b else "forwards", i - n, int(N[i]), k + 1)
    return best
if __name__ == "__main__":
    av = sys.argv[1:]; luck = "--luck" in av; av = [x for x in av if x != "--luck"]; r = pattern(av[0])[FIRST:]; print(f"# {len(r)} blocks, {int(r.sum())} marks. phi, offset, direction, first frame, overlap, form | file | bytes | sha1", flush=True); seen = set(); g = np.random.default_rng(0)
    for t in av[1:]:
        for p in sorted((os.path.join(d, f) for d, _, fs in os.walk(t) for f in fs), key=os.path.getsize) if os.path.isdir(t) else [t]:
            nm = os.path.relpath(p, t) if os.path.isdir(t) else os.path.basename(p); s = os.path.getsize(p)
            if s < 72000: continue
            a = np.fromfile(p, "u1"); h = hashlib.sha1(a).hexdigest()
            if h in seen: print("same as an earlier file |", nm, "|", s, "|", h); continue
            seen.add(h); z = screen2(r, a); print("%.3f" % z[0], *z[1:], "|", nm, "|", s, "|", h, flush=True)
            if luck: q = a[:s // 33 * 33].reshape(-1, 33); print("   shuffled frames, best phi %.3f" % screen2(r, q[g.permutation(len(q))].ravel())[0], flush=True)
