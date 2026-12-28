"""hull_strings.py VIDEO START_SAMPLE BYTES GAIN VOCAB.pkl EN.tsv : lists every text in the Blueprint played in HULL without a word list, then compares each with known names. Marks: CHECKS.txt, test 2.
The method (bytes found by accelerated least squares within 0..255, one-sided error where the sound is cut off, texts as [length,0,0,0][letters][0]) and the constants RATE, FIRST are from
mnat, github.com/MaheshNat/unfavorable-semicircle, src/verify/hull_ue4.rs, MIT licence, Copyright (c) 2026 MaheshNat (licence text: sources/mnat-github/repo/LICENSE). New implementation in Python."""
import sys, subprocess, pickle, collections, numpy as np
RATE, FS, OS = 1829.7245, 44100, 4
v, first, nb, gain = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", v, "-vn", "-af", "pan=mono|c0=c0", "-ar", str(FS), "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout, "<f4").astype(float)
def observe(first):
    t = first + np.arange(nb * OS) * FS / (RATE * OS); t = t[t < len(x) - 3]; k = t.astype(int); u = t - k; a, b, c, d = (x[k + i] for i in (-1, 0, 1, 2)); return ((b + .5 * u * (c - a + u * (2 * a - 5 * b + 4 * c - d + u * (3 * (b - c) + d - a)))) + 1) * 127.5
def invert(z, g=1., it=300):
    m = len(z) // OS; z = z[:m * OS]; n = 1 << int(np.ceil(np.log2(len(z) + 200 * OS))); f = 2 * OS * np.arange(n // 2 + 1) / n; H = OS * .5 * (1 - np.cos(np.pi * np.clip((.98 - f) / .04, 0, 1)))
    F = lambda s: np.fft.irfft(np.fft.rfft(s, n) * H, n)
    def res(b): s = np.zeros(n); s[:m * OS:OS] = g * (b - 128) ; e = F(s)[:len(z)] + 128 - z; return np.where(z < 2.5, np.maximum(e, 0), np.where(z > 251, np.minimum(e, 0), e))
    b = np.clip((z[::OS] - 128) / g + 128, 0, 255); y = b.copy(); t = 1.
    for _ in range(it): gr = g * F(np.r_[res(y), np.zeros(n - len(z))])[:m * OS:OS]; nw = np.clip(y - (gr + .05) / (1.1 * OS * g * g), 0, 255); t2 = .5 * (1 + np.sqrt(1 + 4 * t * t)); y = nw + (t - 1) / t2 * (nw - b); b = nw; t = t2
    return b, np.sqrt((res(b) ** 2).mean())
def texts(b, tol=1.5):
    o = []
    for i in range(len(b) - 6):
        n = int(round(b[i]))
        if 3 <= n <= 90 and (b[i + 1:i + 4] <= tol).all() and i + 4 + n <= len(b) and b[i + 3 + n] <= tol:
            q = b[i + 4:i + 3 + n]
            if (q > 30).all() and (q < 127).all(): o.append((i, n - 1))
    return o
if __name__ == "__main__":
    best = min((invert(observe(first + d)[:4000 * OS], gain, 60)[1], d) for d in np.arange(-12, 12.1, 2)); print("shift of the start in samples", best[1], "misfit", round(best[0], 2)); b, rms = invert(observe(first + best[1]), gain); print("misfit in bytes %.2f over %d bytes" % (rms, len(b)))
    tx = texts(b); rng = np.random.default_rng(1); W = b[:len(b) // 4 * 4].reshape(-1, 4); print("texts", len(tx), " backwards", len(texts(b[::-1])), " words in random order, most of ten", max(len(texts(rng.permutation(W).ravel())) for _ in range(10)))
    T, voc = pickle.load(open(sys.argv[5], "rb")); L = collections.defaultdict(set)
    for w in voc: L[len(w)].add(w)
    for l in open(sys.argv[6]): w = l.split("\t")[0]; L[len(w)] |= {w, w.capitalize()}
    L[5] |= {"float", "exec "}; [L[len(w)].add(w) for w in ("Target", "K2Node", "ReturnValue", "Return Value", "execute", "then", "self", "object", "struct", "bool", "exec", "New Location", "Sweep Hit Result", "0, 0, 0", "Vector", "Kismet Math Library Reference", "Actor Reference", "In Vec", "InVec", "X", "Y", "Z", "A", "B", "Float", "float", "Boolean")]
    for i, n in tx:
        q = b[i + 4:i + 4 + n]; c = [w for w in L[n] if all(31 < ord(k) < 127 for k in w)]; raw = "".join(chr(int(round(k))) for k in q)
        if not c: print("%6d %7.2f s %3d  no known name of this length" % (i, (first + i * FS / RATE) / FS, n)); continue
        A = np.array([list(w.encode()) for w in c], float); e = np.sqrt(((A - q) ** 2).mean(1)); o = np.argsort(e)[:3]; hide = any(k in raw for k in "/\\:@")
        print("%6d %7.2f s %3d  %-32s %s" % (i, (first + i * FS / RATE) / FS, n, "(left out)" if hide and e[o[0]] > 8 else raw, "  ".join("%s %.1f" % (c[j], e[j]) for j in o)))
    np.save(sys.argv[7], b)
