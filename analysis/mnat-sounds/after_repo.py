"""Two tests after reading mnat's findings file. Usage: python -B after_repo.py WORK [h1 h2] >> after_repo.txt   (the records named are done first; run once for h1 h2, once for none)"""
import sys, numpy as np
import search as s, echo_lib as e
W = sys.argv[1]
print("R1. Records of 'Homesick' 433 cents lower: best place in the record's own seconds, window, score; best elsewhere")
r = 2 ** (-433 / 1200)
for h in sys.argv[2:]:
    T, at = s.table(s.speed(s.rd(f"{W}/other/{h}.wav"), -433)); mid = np.array([a[0] for a in at]) * r; print("  ", h, " | ".join(f"{n}: {mid[o]:.2f} s, {at[o][1] * r:.2f}, {v[o]:.3f}; elsewhere {v[np.abs(mid - mid[o]) > 1].max():.3f}" for n, v in ((n, s.score(T, c)) for n, c in zip(s.nm, s.C)) for o in (int(v.argmax()),)), flush=True)

print("R2. PORT, whitened, 300 to 6,000 Hz"); R = 16000; L, Q = e.snd("PORT", 0, 715.35, "c0"), e.snd("PORT", 0, 715.35, "c1")
def phat(a, b):
    N = 1 << 17; acc = 0; q = np.fft.rfftfreq(N, 1 / R); m = (q > 300) & (q < 6000)
    for i in range(0, len(a) - N // 2, N // 4): A, B = (np.fft.rfft(v[i:i + N // 2] * np.hanning(len(v[i:i + N // 2])), N) for v in (a, b)); C = A * np.conj(B); acc = acc + np.where(m, C / (np.abs(C) + 1e-12), 0)
    c = np.fft.irfft(acc); return c
for n, a, b in (("left x right", L, Q), ("left + right with itself", L + Q, L + Q), ("left with itself", L, L), ("right with itself", Q, Q)):
    for t, u, v in (("whole", 0, len(L)), ("first half", 0, len(L) // 2), ("second half", len(L) // 2, len(L))):
        c = phat(a[u:v], b[u:v]); k = np.r_[80:4000]; o = []
        for sg in (1, -1): z = c[sg * k]; z = z / z.std(); i = int(z.argmin()); j = np.abs(k / 16 - 68.75) <= .15; o.append(f"{'+' if sg > 0 else '-'}: lowest {z[i]:.1f} at {k[i] / 16:.2f} ms, near 68.75 {z[j].min():.1f} (rank {100 * (z < z[j].min()).mean():.2f}%)")
        print(f"   {n}, {t}:", " | ".join(o), flush=True)
