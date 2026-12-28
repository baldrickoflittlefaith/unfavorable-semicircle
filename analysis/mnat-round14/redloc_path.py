"""Test 4: REDLOC's path along DELOCK, to the end, and its pitch. Run: python3 -B redloc_path.py"""
import resource; resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
import subprocess, glob, numpy as np
SR = 22050; Q = 24; HOP = 0.01
D = glob.glob("one-offs/first-channel/*DELOCK-*.mp4")[0]; R = glob.glob("one-offs/second-channel/REDLOC-*.webm")[0]
def load(f): x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-vn", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout, "<f4"); return x
def chan(f): return int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=channels", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip().strip(","))
d = load(D).reshape(-1, chan(D)).mean(1); r = load(R).reshape(-1, chan(R)).mean(1); print(f"DELOCK {len(d)/SR:.2f} s, REDLOC {len(r)/SR:.2f} s")
def notes(x, hop, lo, n, W=8192):                                          # note bands of 1/24 octave from lo Hz, slow changes taken off
    f = np.fft.rfftfreq(W, 1 / SR); e = lo * 2 ** (np.arange(n + 1) / Q); b = np.searchsorted(f, e); w = np.hanning(W); at = np.arange(0, len(x) / SR - W / SR, hop); o = np.empty((len(at), n), np.float32)
    for i, a in enumerate(at):
        s = np.abs(np.fft.rfft(x[int(a * SR):int(a * SR) + W] * w)) ** 2; c = np.append(0, np.cumsum(s)); o[i] = np.log((c[np.maximum(b[1:], b[:-1] + 1)] - c[b[:-1]]) + 1e-7)
    k = np.ones(int(4 / hop)) / int(4 / hop); m = np.apply_along_axis(lambda v: np.convolve(np.pad(v, len(k) // 2, "edge"), k, "same")[len(k) // 2:-(len(k) // 2)], 0, o); return at + W / 2 / SR, o - m
def match(A, B):                                                           # likeness of A at every place of B
    L = len(A); a = A - A.mean(); a /= np.linalg.norm(a); n = 1 << int(np.ceil(np.log2(len(B) + L))); c = np.fft.irfft((np.fft.rfft(B, n, axis=0) * np.conj(np.fft.rfft(a, n, axis=0))).sum(1), n)[:len(B) - L + 1]
    s = np.append(0, np.cumsum((B ** 2).sum(1))); m = np.append(0, np.cumsum(B.sum(1))); e = s[L:] - s[:-L] - (m[L:] - m[:-L]) ** 2 / (L * B.shape[1]); return c / np.sqrt(np.maximum(e, 1e-9))
F = 1.524; best = []
td, Nd = notes(d, HOP / F * 5, 330., 72)
for st in np.arange(-9.2, -7.79, .1):
    tr, Nr = notes(r, HOP * 5, 330. * 2 ** (st / 12), 72); q = [match(Nd[(td >= a) & (td < a + 10)], Nr).max() for a in range(40, 160, 15)]; best.append((np.mean(q), st))
best.sort(reverse=True); print("pitch of REDLOC against DELOCK, mean likeness of 8 pieces:", [(round(float(a), 3), round(float(b), 1)) for a, b in best[:5]]); st = best[0][1]
td, Nd = notes(d, HOP / F, 330., 72); tr, Nr = notes(r, HOP, 330. * 2 ** (st / 12), 72); P = []
for a in np.arange(0, len(d) / SR - 10.2, 5):
    s = (td >= a) & (td < a + 10)
    if s.sum() < 500: continue
    m = match(Nd[s], Nr); j = int(m.argmax()); far = np.abs(np.arange(len(m)) - j) * HOP > 5; P.append((td[s][0], tr[j], m[j], m[far].max() if far.any() else 0))
P = np.array(P); ok = P[:, 2] > 1.2 * P[:, 3]; use = ok & (P[:, 1] < 200); c = np.polyfit(P[use, 0], P[use, 1], 1); print(f"line from {use.sum()} pieces before 200 s of REDLOC: REDLOC = {c[0]:.5f} x DELOCK {c[1]:+.3f} s")
for p, o in zip(P, ok): print(f"  DELOCK {p[0]:7.2f} s -> REDLOC {p[1]:7.2f} s  likeness {p[2]:.3f} (elsewhere {p[3]:.3f}) {'trusted' if o else '-'}  off the line {p[1] - np.polyval(c, p[0]):+.3f} s")
print(f"speed alone would lower by {12 * np.log2(c[0]):.2f} half tones; measured {-st:.1f}")
