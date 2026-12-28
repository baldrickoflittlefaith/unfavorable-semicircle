"""Whole lists, quarters and sixteenths transformed at once. Marks in CHECKS.txt, 3 and 4.
Run: nice python3 -B analysis/hidden-lists/coherent.py > analysis/hidden-lists/coherent.txt"""
import resource; resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
import numpy as np, warnings
from lists import lists
warnings.filterwarnings("ignore")
def base(x):
    x = x.astype(np.float32); ok = x.min(1) >= 12; u = np.where(ok[:, None], x / np.maximum(np.linalg.norm(x, axis=1), 1)[:, None], np.nan) * 100
    h = np.where(x.max(1) - x.min(1) >= 12, np.arctan2(np.sqrt(3) * (x[:, 1] - x[:, 2]), 2 * x[:, 0] - x[:, 1] - x[:, 2]), np.nan)
    return {"rgb": x, "direction": u, "hue": 50 * np.c_[np.cos(h), np.sin(h)], "light": (x @ np.float32([.299, .587, .114]))[:, None], "rg": u[:, :2] / 1, "rb": u[:, ::2] / 1, "gb": u[:, 1:] / 1}
def step(v, k):
    d = np.linalg.norm(v[k:] - v[:-k], axis=1); m = np.nanmedian(d[d > 0]) if np.nansum(d > 0) else 1.; s = np.log(d + .05 * m + 1e-6); ok = np.isfinite(s); lo, hi = np.nanpercentile(s, (2, 98)) if ok.any() else (0, 0)
    s = np.where(ok, np.clip(s, lo, hi), 0); s[ok] -= s[ok].mean(); return s, ok.mean()
def look(s, r):
    n = len(s); t = np.arange(n); out = []; S = np.fft.fft(s); P = np.abs(S) ** 2
    for m in (6, 4, 3):
        f = (r / m) % 1; p = np.abs(np.exp(-2j * np.pi * ((f * t) % 1)) @ s) ** 2; k = int(round(f * n)); w = min(200, n // 60); q = np.r_[k - w:k - 2, k + 3:k + w + 1] % n; out.append((m, p / max(P[q].mean(), 1e-9), P[q].max() / max(P[q].mean(), 1e-9)))
    return out
if __name__ == "__main__":
    print("list | signal, places apart | piece | period | ratio | highest neighbour   (only those over both marks; the best six of a list; count of all)"); tests = 0
    for name, x, W, r in lists():
        hit = []
        for s, v in base(x).items():
            for k in (1, 2, 3):
                if len(v) < 1000: continue
                e, share = step(v, k)
                if share < .05: continue
                for q in (1, 4, 16):
                    n = len(e) // q
                    if n < 900: continue
                    for a in range(q):
                        for m, p, c in look(e[a * n:(a + 1) * n], r):
                            tests += 1
                            if p > 16 and p > c: hit.append((p, f"{s}, {k}", f"{a + 1}/{q}", m, c))
        hit.sort(reverse=True); print(f"{name} ({len(x)}): {len(hit)}" + "".join(f"\n     {b} | {c} | 1/{m} | {p:.0f} | {z:.1f}" for p, b, c, m, z in hit[:6]), flush=True)
    print(tests, "numbers looked at")
