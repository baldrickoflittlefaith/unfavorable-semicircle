"""Part 2: the bounds from the background, the candidates, their confirmation, and the particular places.   python -B judge.py OUTFOLDER > judge.txt      writes OUTFOLDER/bounds.json"""
import sys, json, glob, re, numpy as np
from search import *
BACK = re.compile(r"DEPTH|DELOCK|VnKjjBgF3Vc|RETIO|CREM|LOVE|first-channel-clips"); NAMED = ("HARVEST", "BRING", "STEM", "LONE", "CRIMP", "WINGSET", "RECOVER"); DIR = ("forwards", "backwards")
def short(f): return re.sub(r"-[\w-]{11}(?=\.\w+$)", "", f.split("/")[-1])
def wave(f, side, t, N, rate, l=None):            # overtones 1..18 of one window
    ch = channels(P / f); q = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", "%.6f" % max(0, t - 5), "-i", str(P / f), "-map", "0:a:0", "-ar", str(SR), "-t", "%.6f" % (N / SR + 6), "-f", "f32le", "-"], stdin=subprocess.DEVNULL, capture_output=True).stdout
    a = np.frombuffer(q, "<f4").reshape(-1, ch).T; s = int(round(min(t, 5) * SR)); a = a[:, s:s + N]
    x = a[0] if len(sides(a)) == 1 else (a[0], a[1], a[0] - a[1])[side]; n = np.arange(len(x)) - N // 2; w = (x - x.mean()) * HANN[N][:len(x)]
    g = np.linspace(.997, 1.003, 61) * rate; p = [sum(abs(np.dot(w, np.exp(-2j * np.pi * k * r / SR * n))) for k in (1, 2, 3, 5, 7)) for r in g]; r = g[int(np.argmax(p))]
    return r, np.array([np.dot(w, np.exp(-2j * np.pi * k * r / SR * n)) for k in range(1, 19)])
GR = np.exp(-2j * np.pi * np.outer(np.arange(720) / 720, np.arange(1, 19)))
def like(a, b, back=False):                       # plain likeness, best shift, either sign; the shift
    b = np.conj(b) if back else b; r = np.real(GR @ (np.conj(a) * b)); j = np.abs(r).argmax(); return abs(r[j]) / np.sqrt((abs(a) ** 2).sum() * (abs(b) ** 2).sum()), j, np.sign(r[j])
def main():
    W = sys.argv[1]; Z = {q: np.load(q) for q in sorted(glob.glob(W + "/*.npz"))}; NM = {q: str(z["f"]) for q, z in Z.items()}; bg = [q for q in Z if BACK.search(NM[q])]; T = template(); rng = np.random.default_rng(8)
    print(len(Z), "soundtracks;", len(bg), "in the background"); B = {}; tot = {N: 0 for N in SIZES}
    for N in SIZES:
        for d in (0, 1):
            h, s = (sum(Z[q]["h%d_%d_%s" % (N, d, m)] for q in bg) for m in "WS"); n = h.sum(); cut = lambda h, p: float((np.flatnonzero(np.cumsum(h[::-1])[::-1] > p * h.sum()).max() + 1) / 1000)
            H = sum(z["h%d_%d_W" % (N, d)] for z in Z.values()); B["%d_%d" % (N, d)] = [cut(h, 1e-4), cut(s, .01), cut(s, 1e-4)]; tot[N] = int(H.sum())
            print("%6d samples, %s: background %d tonal windows, middle W %.2f, w* %.3f, s99 %.3f, s* %.3f | all soundtracks %d tonal windows, at or over w* %d (%.2f in 10,000)" % (N, DIR[d], n, np.searchsorted(np.cumsum(h), n / 2) / 1000, *B["%d_%d" % (N, d)], H.sum(), H[int(round(B["%d_%d" % (N, d)][0] * 1000)):].sum(), 1e4 * H[int(round(B["%d_%d" % (N, d)][0] * 1000)):].sum() / H.sum()))
    A = {(N, d, m): sum(z["h%d_%d_%s" % (N, d, m)] for z in Z.values()) for N in SIZES for d in (0, 1) for m in "WS"}; TOPS = {}
    for q, z in Z.items():                         # the higher of the bound above and that of all other soundtracks
        for N in SIZES:
            for d in (0, 1): b = B["%d_%d" % (N, d)]; TOPS[q, N, d] = max(b[0], cut(A[N, d, "W"] - z["h%d_%d_W" % (N, d)], 1e-4)), max(b[1], cut(A[N, d, "S"] - z["h%d_%d_S" % (N, d)], .01))
    for N in SIZES:
        for d in (0, 1): v = np.array([TOPS[q, N, d] for q in Z]); B["%d_%d" % (N, d)][:2] = v.max(0).tolist(); print("%6d samples, %s: bounds used, W %.3f to %.3f, S %.3f to %.3f" % (N, DIR[d], v[:, 0].min(), v[:, 0].max(), v[:, 1].min(), v[:, 1].max()))
    json.dump(B, open(W + "/bounds.json", "w")); full = sum(len(z["t%d_0" % N]) >= TOP and z["t%d_0" % N][:, 2].min() > B["%d_0" % N][0] for z in Z.values() for N in SIZES); print("soundtracks and lengths with more windows over w* than were kept:", full)
    print("\nCANDIDATES: three windows or more at one rate"); C = []
    for q, z in Z.items():
        for N in SIZES:
            for d in (0, 1):
                t = z["t%d_%d" % (N, d)]; w, s = TOPS[q, N, d]; t = t[t[:, 2] >= w]
                while len(t):
                    r = t[np.argmax(t[:, 2]), 4]; m = abs(t[:, 4] / r - 1) < .005; g = t[m]; t = t[~m]; k = len(set(g[:, 0]))
                    if k >= 3: C.append((q, N, d, r, k, g[np.argsort(-g[:, 2])], "A" if len(set(g[g[:, 5] >= s, 0])) >= 3 else "B"))
    C.sort(key=lambda c: -c[5][0, 2]); print("by rule A (W and S)", sum(c[6] == "A" for c in C), "in", len({c[0] for c in C if c[6] == "A"}), "soundtracks; by rule B (W alone)", len(C), "in", len({c[0] for c in C}))
    for q, N, d, r, k, g, rule in C:
        seen = set(); V = []
        for row in g:
            if row[0] in seen: continue
            seen.add(row[0]); rr, v = wave(NM[q], int(row[1]), row[0], N, row[4]); v = v / np.linalg.norm(v)
            if V: _, j, s = like(V[0], v); v = v * GR[j] * s
            V.append(v)
            if len(V) == 12: break
        m = np.mean(V, 0); L, _, sg = like(T, m, bool(d)); A = abs(m); R = [like(T, A * np.exp(2j * np.pi * rng.random(18)))[0] for _ in range(20000 if L > .9 else 1000)]
        print(rule, "%-34s %6d %-9s rate %8.2f Hz, %4d windows from %.1f s, best W %.3f S %.3f | average of %d: likeness %.3f, random phases as high %.3f%%, highest %.3f, share of overtones 1-3 %.2f %s" % (short(NM[q])[:34], N, DIR[d], r, k, g[:, 0].min(), g[0, 2], g[0, 5], len(V), L, 100 * np.mean(np.array(R) >= L), max(R), (A[:3] ** 2).sum() / (A ** 2).sum(), "CONFIRMED" if L >= .95 and max(R) < L else ""))
    print("\nTHE PARTICULAR PLACES, best window")
    for q, z in Z.items():
        if any(s in short(NM[q]) for s in NAMED) and "BRINE" not in NM[q]:
            for N in SIZES:
                for d in (0, 1):
                    t = z["t%d_%d" % (N, d)]
                    if len(t): r = t[np.argmax(t[:, 2])]; print("%-26s %6d %-9s tonal %6d, best W %.3f (w* %.3f), S %.3f, rate %.2f at %.1f s, side %d, standing %d of %d" % (short(NM[q])[:26], N, DIR[d], z["h%d_%d_W" % (N, d)].sum(), r[2], B["%d_%d" % (N, d)][0], r[5], r[4], r[0], r[1], r[6], r[7]))
    print("\nSTRENGTHS ALONE: soundtracks with most windows at or over s*")
    for N in SIZES:
        c = int(round(B["%d_0" % N][2] * 1000)); v = sorted(((int(z["h%d_0_S" % N][c:].sum()), int(z["h%d_0_S" % N].sum()), short(NM[q])) for q, z in Z.items()), reverse=True)[:8]; print(N, v)
if __name__ == "__main__": main()
