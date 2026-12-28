"""Is one list of colours any straight-line map (a turn included) of another, at any lag?   nice PYTHON -B analysis/turned-shapes/linked.py [WORDS] > analysis/turned-shapes/linked.txt"""
import sys, re; sys.path.insert(0, "analysis/turned-shapes"); from common import *
def white(P):
    X = P - P.mean(0); w, v = np.linalg.eigh(X.T @ X / len(X)); k = w > 1e-3; return X @ v[:, k] / np.sqrt(w[k])
def link(A, B, same=False):
    """score at every lag L (B's place = A's place + L), for overlaps of at least a quarter of the shorter"""
    n, m = len(A), len(B); N = 1 << int(n + m).bit_length(); F, G = np.fft.rfft(white(A), N, axis=0), np.fft.rfft(white(B), N, axis=0); s = np.zeros(N)
    for i in range(F.shape[1]):
        for j in range(G.shape[1]): s += np.fft.irfft(np.conj(F[:, i]) * G[:, j], N) ** 2
    L = np.r_[np.arange(0, m), np.arange(-n + 1, 0)]; s = np.r_[s[:m], s[N - n + 1:]]; o = np.minimum(n, m - L) - np.maximum(0, -L); k = o >= min(n, m) // 4; k &= (L > max(200, n // 100)) if same else True; return L[k], s[k] / o[k] ** 2 / min(F.shape[1], G.shape[1])
if __name__ == "__main__":
    names_ = [n for n in names() if "one-round" not in n and n not in ("belt", "brine", "brother")]; want = sys.argv[1:]; S = {}
    for n in names_:
        if want and not any(w in n for w in want): continue
        S.setdefault("BROTHER" if "brother" in n else "BRINE" if "brine" in n or "numbered" in n else "BELT" if "belt" in n else re.sub(r"-\d+$", "", n), []).append(n)
    for s, Ls in S.items():
        P = {}; rows = []
        for n in Ls:
            p = raw(n).astype(float)
            if len(p) >= 300 and p.std() > .3: P[n] = p
        K = list(P)
        for a in range(len(K)):
            for b in range(a, len(K)):
                if "moth" in s and a != b: continue             # one known chart
                L, v = link(P[K[a]], P[K[b]], a == b); k = int(v.argmax()); far = v[np.abs(L - L[k]) > 3]; rows.append((float(v[k]), float(far.max()), int(L[k]), K[a], K[b], float(np.median(v))))
        rows.sort(key=lambda r: -(r[0] - r[1])); print(f"{s}: {len(K)} videos, {len(rows)} pairs (each with itself too)", flush=True)
        for r in rows[:6]:
            if r[0] - r[1] < .02: continue
            A, B = P[r[3]], P[r[4]]; l = r[2]; w = min(len(A), len(B) - l) - max(0, -l); f = fit(A[max(0, -l):][:w], B[max(0, l):][:w]); print(f"    {r[3]} and {r[4]}: lag {l}, score {r[0]:.3f}, next best more than 3 away {r[1]:.3f}, middle {r[5]:.5f}; {w} frames; turn {f['angle']:.1f}{' mirrored' if f['mirror'] else ''}, scale {f['scale']:.2f}, held-out {f['held']:.3f}, free {f['free']:.3f}, unturned {f['same']:.3f}, stretches {f['sv']}, miss {f['miss']:.1f}, spread {f['spread']}", flush=True)
