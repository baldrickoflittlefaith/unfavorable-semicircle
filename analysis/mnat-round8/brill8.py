"""brill8.py : three claims of mnat's on BRILL 49999 (long), right channel (CHECKS.txt, part 3)"""
import subprocess, glob, os, numpy as np
from collections import defaultdict
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..") + "/"; f = glob.glob(R + "one-offs/second-channel/*BRILL 49999-D9X*.webm")[0]; SR = 20000
x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-af", "pan=mono|c0=c1,aresample=%d" % SR, "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, np.float32).astype(float); print("seconds %.1f" % (len(x) / SR))
k = np.arange(-40, 41); LP = np.sinc(k / 4) * np.hamming(81); LP2 = LP / LP.sum()
def wave(s):
    v = np.frombuffer(s.encode(), "u1").astype(float) - 128; z = np.zeros(4 * len(v)); z[::4] = v; return np.convolve(z, LP)[40:-40]
def ncc(sig, t):
    n = len(t); t = t - t.mean(); N = 1 << int(np.ceil(np.log2(len(sig) + n))); c = np.fft.irfft(np.fft.rfft(sig, N) * np.conj(np.fft.rfft(t, N)), N)[:len(sig) - n + 1]; a = np.r_[0, np.cumsum(sig)]; b = np.r_[0, np.cumsum(sig ** 2)]; v = b[n:] - b[:-n] - (a[n:] - a[:-n]) ** 2 / n; return c / np.sqrt(np.maximum(v, 1e-4 * n) * (t @ t))
rng = np.random.default_rng(8); cut = lambda a, b: x[int(a * SR):int(b * SR)]
def best(sig, s, tries=200): r = ncc(sig, wave(s)); i = int(r.argmax()); return r[i], i / SR, max(ncc(sig, wave("".join(rng.permutation(list(s))))).max() for _ in range(tries))
print("3a style sheet, 300 to 340 s")
P = [("-webkit-margin-before", "1__qem"), ("-webkit-margin-after", "1em"), ("-webkit-margin-start", "0px"), ("-webkit-margin-end", "0px")]
for e in ("1em", "1__qem", "0.67em"):
    p = [(a, e if v in ("1em", "1__qem") else v) for a, v in P]
    for nm, s in (("as in the source", ";\n    ".join("%s: %s" % q for q in p)), ("blanks closed up", "; ".join("%s: %s" % q for q in p)), ("no blanks", ";".join("%s:%s" % q for q in p))):
        r, t, c = best(cut(300, 340), s); print("  %-6s %-17s %3d letters: likeness %.3f at %.3f s; best of 200 orders %.3f %s" % (e, nm, len(s), r, 300 + t, c, "HIT" if r >= .6 and r > c and 318 <= 300 + t <= 320.5 else ""), flush=True)
print("3b canvas script"); W = ["CanvasRenderingContext2DResource", "WebGLRenderingContextResource", "CanvasRenderingContext2D", "WebGLRenderingContext", "ResourceTrackingManager", "InjectedCanvasModule", "ReplayableResource", "ReplayableCall", "WebGLTextureResource", "WebGLProgramResource", "WebGLFramebufferResource", "TypeUtils.typedArrayClasses"]
H = {}
for nm, a, d in (("forwards 421", 421, 1), ("backwards 728", 728, -1), ("other 200", 200, 1), ("other 560", 560, 1), ("other 200 turned", 200, -1), ("other 900 turned", 900, -1)):
    n = 0
    for w in W:
        s = cut(a, a + 18)[::d]; r, t, c = best(s, w); ok = r >= .75 and r > c; n += ok; t = a + t if d > 0 else a + 18 - t; H[nm, w] = (r, t, c, ok)
        if ok: print("    %s: %s %.3f at %.4f s, best order %.3f" % (nm, w, r, t, c))
    print("  %s: %d of %d names hit; best %.3f" % (nm, n, len(W), max(H[nm, w][0] for w in W)), flush=True)
for w in W:
    if H["forwards 421", w][3]:
        r = ncc(cut(421, 439), wave(w)); q = ncc(cut(728, 746)[::-1], wave(w)); F = [421 + i / SR for i in np.flatnonzero((r > .75) & (r >= np.roll(r, 1)) & (r >= np.roll(r, -1)))]; G = [746 - i / SR for i in np.flatnonzero((q > .75) & (q >= np.roll(q, 1)) & (q >= np.roll(q, -1)))]; print("   ", w, "places forwards", len(F), "backwards", len(G), "; sums:", sorted(round(a + b, 4) for a in F for b in G if abs(a + b - 1167) < 1)[:6])
print("3c mirror points"); y = x[::4]; z = np.convolve(x, LP2, "same")[::4]; sr = 5000; N = 1 << int(np.ceil(np.log2(len(z) + 10000))); Z = np.fft.rfft(z, N); a = np.r_[0, np.cumsum(z)]; b = np.r_[0, np.cumsum(z * z)]; n = 2 * sr; vv = np.sqrt(np.maximum(b[n:] - b[:-n] - (a[n:] - a[:-n]) ** 2 / n, 1e-4 * n))
def seek(t, own=None):
    t = t - t.mean(); r = np.fft.irfft(Z * np.conj(np.fft.rfft(t, N)), N)[:len(z) - n + 1] / vv / np.sqrt(t @ t + 1e-9)
    if own is not None: r[max(0, own - n):own + n] = 0
    i = int(r.argmax()); p = r[i]; r[max(0, i - n):i + n] = 0; return p, i, r.max()
C = {"turned": [], "not turned": [], "phases random": []}
for i in range(0, len(z) - n, 5 * sr):
    p = z[i:i + n]
    if p.std() < 1e-3: continue
    F = np.fft.rfft(p); q = np.fft.irfft(abs(F) * np.exp(2j * np.pi * rng.random(len(F))), n)
    for nm, s, own in (("turned", p[::-1], None), ("not turned", p, i), ("phases random", q, None)):
        r, j, sec = seek(s, own)
        if r >= .5 and sec < r * 2 / 3: C[nm].append((i / sr, j / sr, r))
for nm, L in C.items():
    print("  %s: %d pieces count" % (nm, len(L)))
    if nm != "turned": continue
    s = sorted((t + u + 2, t, u, r) for t, u, r in L); g = []; 
    for q in s:
        if g and q[0] - g[-1][-1][0] < .02: g[-1].append(q)
        else: g.append([q])
    for q in g:
        if len(q) >= 3: print("    mirror at %.3f s: %d pieces, from %.0f to %.0f s, likeness %.2f to %.2f" % (q[0][0] / 2, len(q), min(min(v[1], v[2]) for v in q), max(max(v[1], v[2]) for v in q) + 2, min(v[3] for v in q), max(v[3] for v in q)))
