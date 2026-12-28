"""Test 4b: does REDLOC hold the 1.13 seconds of music that season 20 has from before DELOCK's beginning? Run: python3 -B redloc_before.py"""
import resource; resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
import subprocess, glob, csv, os, sys, numpy as np
SR = 22050; Q = 24; H = .01; F = 1.52417; C0 = 3.115; ST = -8.4
def load(f, ch): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-vn", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout, "<f4").reshape(-1, ch).mean(1).astype(np.float64)
d = load(glob.glob("one-offs/first-channel/*DELOCK-N*.mp4")[0], 2); r = load(sys.argv[1] if len(sys.argv) > 1 else glob.glob("one-offs/second-channel/REDLOC-*.webm")[0], 1)
have = {os.path.basename(p): p for p in glob.glob("archive-org/first-channel-clips/original/*.mp4")}; clips = {}
for v in csv.reader(open("analysis/videos.csv")):
    if v[2] == "20" and v[11][:8] not in clips and os.path.basename(v[12]) in have: clips[v[11][:8]] = load(have[os.path.basename(v[12])], 2)
def notes(x, hop, lo, W, n=72, pad=0):
    x = np.pad(x, (0, W)); f = np.fft.rfftfreq(W, 1 / SR); b = np.searchsorted(f, lo * 2 ** (np.arange(n + 1) / Q)); w = np.hanning(W); at = np.arange(0, (len(x) - W) / SR, hop); o = np.empty((len(at), n))
    for i, a in enumerate(at): s = np.abs(np.fft.rfft(x[int(a * SR):int(a * SR) + W] * w)) ** 2; c = np.append(0, np.cumsum(s)); o[i] = np.log(c[np.maximum(b[1:], b[:-1] + 1)] - c[b[:-1]] + 1e-7)
    return at, o
W = int(sys.argv[2]) if len(sys.argv) > 2 else 6144; WR = int(W * F); tr, Nr = notes(r, H, 330 * 2 ** (ST / 12), WR); td, Nd = notes(d, H / F, 330., W)
mr, md = Nr.mean(0), Nd.mean(0); sr, sd = Nr.std(0), Nd.std(0); Nr = (Nr - mr) / sr
def like(A, B):
    L = len(A); a = A - A.mean(); a /= np.linalg.norm(a); n = 1 << int(np.ceil(np.log2(len(B) + L))); c = np.fft.irfft((np.fft.rfft(B, n, axis=0) * np.conj(np.fft.rfft(a, n, axis=0))).sum(1), n)[:len(B) - L + 1]
    s = np.append(0, np.cumsum((B ** 2).sum(1))); m = np.append(0, np.cumsum(B.sum(1))); return c / np.sqrt(np.maximum(s[L:] - s[:-L] - (m[L:] - m[:-L]) ** 2 / (L * B.shape[1]), 1e-9))
def where(c):                                                              # place of a clip in DELOCK by the wave, may hang over the start
    n = 1 << 23; q = np.fft.irfft(np.fft.rfft(d, n) * np.conj(np.fft.rfft(c, n)), n); j = int(np.abs(q).argmax()); j = j - n if j > n // 2 else j; a, b = max(j, 0), min(j + len(c), len(d)); return j / SR, np.corrcoef(d[a:b], c[a - j:b - j])[0, 1]
print(f"clips of season 20: {len(clips)}; REDLOC = {F} x DELOCK + {C0}"); good = []; tot = 0
for h, c in sorted(clips.items(), key=lambda t: where(t[1])[0]):
    p, w = where(c); t, N = notes(c, H / F, 330., W); N = (N - md) / sd
    for name, lo, hi in (("first 1.13 s", 0, 1.13),) + ((("the 1.13 s after", 1.13, 2.26), ("whole clip", 0, 3.6)) if h == "cd022736" else ()):
        s = (t >= lo) & (t + W / SR <= hi); m = like(N[s], Nr); e = (p + t[s][0]) * F + C0; j = np.abs(tr[:len(m)] - e) <= .1
        if not j.any(): continue
        v = m[j].max(); away = m[np.abs(tr[:len(m)] - e) > 1]; share = (away >= v).mean(); 
        if h != "cd022736": tot += 1; good.append(share <= .01)
        print(f"  {h} at {p:7.2f} s of DELOCK (wave {w:.2f}), {name}: expected in REDLOC at {e:6.2f} s: likeness {v:.3f}; {share:.2%} of all other places as high; best elsewhere {away.max():.3f}; own best at {tr[m.argmax()]:.2f} s")
print(f"known pieces among the best 1%: {sum(good)} of {tot}")
