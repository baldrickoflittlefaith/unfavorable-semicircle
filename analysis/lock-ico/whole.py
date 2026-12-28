"""Is a file, played backwards at 32 samples a byte, in LOCK's left channel? Marks in CHECKS.txt. The file is only read as data.
  python3 -I -B analysis/lock-ico/whole.py LOCK.f32 FILE ..."""
import sys, hashlib, collections, numpy as np
N = 16384; x = np.memmap(sys.argv[1], "<f4", "r").reshape(-1, 2); q = (len(x) - 16) // 32
fast = lambda v: v - np.convolve(v, np.ones(9) / 9, "same")
s = fast(np.asarray(x[16:16 + q * 32, 0], float).reshape(-1, 32).mean(1)); s = s.clip(-.6, .6); M = 1 << 22; F = np.fft.rfft(s, M); c2 = np.r_[0, np.cumsum(s * s)]; e = np.sqrt(c2[N:] - c2[:-N]) + 1e-3
def find(b):
    v = fast(np.frombuffer(b, "u1")[::-1].astype(float)); v -= v.mean(); r = np.fft.irfft(F * np.fft.rfft(v, M).conj(), M)[:len(e)] / e / (np.sqrt((v * v).sum()) + 1e-9); i = int(abs(r).argmax()); return i, float(r[i])
for f in sys.argv[2:]:
    d = open(f, "rb").read(); rng = np.random.default_rng(0); H = []; best = 0
    step = max(1, len(d) // N // 80)
    for a in range(0, len(d) - N + 1, N * step):
        u = np.frombuffer(d[a:a + N], "u1")
        if u.std() < 5: continue
        i, r = find(d[a:a + N]); H.append((a, i + a, round(r, 3), i)); best = max(best, abs(find(u.reshape(-1, 16)[rng.permutation(N // 16)].tobytes())[1]))
    if not H: print("FILE", "/".join(f.split("/")[-2:]), "too short or empty"); continue
    L = collections.Counter(h[1] // 2 for h in H); k, _ = L.most_common(1)[0]; on = [h for h in H if abs(h[1] // 2 - k) <= 1]; line = on[0][1]
    ins = [h for h in H if 0 <= line - h[0] <= len(e)]; top = max(H, key=lambda h: abs(h[2]))
    print("FILE", "/".join(f.split("/")[-2:]), len(d), hashlib.sha1(d).hexdigest(), "|", len(H), "slices;", len(on), "on the best line of", len(ins), f"that would be in LOCK; best slice {top[2]} (byte {top[0]}, {(top[3] * 32 + 16) / 48000:.2f} s); shuffled {best:.3f}", flush=True)
    if len(on) > 2: print("   line:", line, "| on it:", [(h[0], h[2]) for h in on][:60])
