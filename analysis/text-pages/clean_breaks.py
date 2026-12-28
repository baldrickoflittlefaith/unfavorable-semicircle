"""clean_breaks.py: read the characters at the breaks in CLEAN's loop of "...stabilitory...gold".
   nice python3 -B analysis/text-pages/clean_breaks.py [VIDEO ...] > analysis/text-pages/clean_breaks.txt     (from the project folder; numpy and ffmpeg)
Seen before this was written: clean_seams.py (a break every 2,029 characters or so) and the raw values at two breaks, which looked like "testing".
Rules fixed before the first run:
 1. Values: right channel, nothing above 150 Hz, one height for every 147 samples, 128 + 128 x height. The instant is the one of 147 that fits the loop best.
 2. The smear of one character into its neighbours is a cut-off sinc, fc x sinc(fc k), tapered (Kaiser 4, 100 places each way). fc and one straight line from size to byte
    are fitted on stretches of the plain loop only. The breaks are not used.
 3. The breaks are sorted by the number of characters they add. Breaks of one kind are averaged. The added characters are solved by least squares, with the loop on both sides known.
    No word is given. Each solved value is rounded to a whole number.
 4. CONTROL: the same number of characters of the plain loop, treated as unknown, must come back.
 5. A word found at a break is compared with every English word of the same length (analysis/ramps/data/english-words.txt) by its average miss. It counts as read if it is first and
    the second is at least 1.5 times worse.
Changed after the first run: the rarer kind of break did not fit with 23 added characters (left over 9.47), so 44 and 65 are tried too. With 44 the last 18 came out as
"stabilitory...gold", which is the loop again, so 26 are solved as well, and then the last ten of these with the others taken as read. The word list turned out to lack "testing" and "results"; both are added by hand, and the output says so."""
import glob, subprocess, sys, collections, numpy as np
WORD = "...stabilitory...gold"; B = np.array([ord(c) for c in WORD], float); K = 100; k = np.arange(-K, K + 1); show = lambda x: "".join(chr(int(round(c))) if 32 <= round(c) < 127 else "?" for c in x)
def heights(n):
    f = glob.glob("archive-org/unfavorablesemicircle_201912/youtube2/*CLEAN %s-*.webm" % n)[0]
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-map", "0:a:0", "-af", "pan=mono|c0=c1", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(float)
    F = np.fft.rfft(x); F[np.fft.rfftfreq(len(x), 1 / 44100) > 150] = 0; return 128 + 128 * np.fft.irfft(F, len(x))
def miss(q): return min(np.sqrt(np.mean((q - np.roll(B, -s)[np.arange(len(q)) % 21]) ** 2)) for s in range(21))
smear = lambda fc: fc * np.sinc(fc * k) * np.kaiser(2 * K + 1, 4.)
every = {}
words = {w.strip().lower() for w in open("analysis/ramps/data/english-words.txt") if len(w.strip()) == 7 and w.strip().isalpha() and w.strip().isascii()}; print("\"testing\" in the list of words:", "testing" in words, "| \"results\":", "results" in words); words = sorted(words | {"testing", "results"})
for n in sys.argv[1:] or ["0", "1", "2"]:
    v = heights(n); d = min(range(147), key=lambda d: miss(v[d + 147 * 1000::147][:200])); q = v[d::147]; end = np.flatnonzero(np.abs(q - 128) > 5)[-1]
    A = np.lib.stride_tricks.sliding_window_view(q[:end], 21); E = np.stack([((A - np.roll(B, -s)) ** 2).mean(1) for s in range(21)], 1) ** .5; ph = (E.argmin(1) - np.arange(len(A))) % 21; ok = E.min(1) < 5.5
    runs = []      # stretches of one phase: first and last place, phase
    for i in np.flatnonzero(ok):
        if runs and ph[i] == runs[-1][2]: runs[-1][1] = i
        else: runs.append([i, i, ph[i]])
    runs = [r for r in runs if r[1] - r[0] > 300]; add = [(int(a[2]) - int(b[2])) % 21 for a, b in zip(runs, runs[1:])]; print("\nCLEAN %s: %d characters, sampling instant %d of 147, last sound at character %d; %d stretches of the plain loop; characters added at the breaks, modulo 21:" % (n, len(q), d, end, len(runs)), collections.Counter(add))
    # smear and scale, from the middle of plain stretches
    mid = [(r[0] + 300, r[2]) for r in runs if r[1] - r[0] > 1400]; best = []
    loop = lambda a, m, p: B[(np.arange(a, a + m) + p) % 21]
    for fc in np.arange(.90, 1.0001, .002):
        h = smear(fc); X = np.concatenate([np.convolve(loop(a - K, 1000 + 2 * K, p) - 32, h, "valid") for a, p in mid[:40]]); Y = np.concatenate([q[a:a + 1000] for a, p in mid[:40]]); c = np.polyfit(X, Y, 1); best.append((np.std(Y - np.polyval(c, X)), fc, c))
    left, fc, c = min(best, key=lambda z: z[0]); h = smear(fc); print("smear: fc %.3f, value = %.4f x size + %.2f, left over %.2f" % (fc, *c, left))
    def solve(lefts, m, p1, p2, start=''):
        """m unknown characters after place `left`; loop of phase p1 before, p2 after. `start`: characters already read, which stand before the unknown ones"""
        W = K; out = []
        T = np.r_[[0.] * W]; rows = np.arange(-60, m + 60); y = np.mean([q[a + 1 + rows[0]:a + 1 + rows[-1] + 1] for a in lefts], 0); y = (y - c[1]) / c[0]; a = lefts[0]
        kn = np.zeros(len(rows)); M = np.zeros((len(rows), m))
        for i, r in enumerate(rows):
            for j in range(r - K, r + K + 1):
                w = h[r - j + K]
                if len(start) <= j < m: M[i, j] = w
                else: kn[i] += w * ((ord(start[j]) if 0 <= j < len(start) else B[(a + 1 + j + (p1 if j < 0 else p2)) % 21]) - 32)
        M = M[:, len(start):]; x, *_ = np.linalg.lstsq(M, y - kn, rcond=None); r = y - kn - M @ x; return 32 + x, r.std(), np.linalg.cond(M)
    m = 23; a, p = mid[5]; ls = [a + 21 * i for i in range(20)]; x, r, cd = solve(ls, m, p, p); print("control, %d characters of the plain loop: %r wanted %r, left over %.2f, largest error %.2f" % (m, show(x), "".join(WORD[(a + 1 + j + p) % 21] for j in range(m)), r, np.abs(x - np.array([B[(a + 1 + j + p) % 21] for j in range(m)])).max()))
    for g in sorted(set(add)):
        where = [i for i, z in enumerate(add) if z == g]
        if len(where) < 3: print("breaks that add %d (modulo 21): only %d, at %.1f s" % (g, len(where), runs[where[0]][1] / 300)); continue
        # line the breaks up on the end of "gold" (the last character of the loop before the break)
        L = []
        for i in where:
            r1 = runs[i]; e = r1[1] + 20; e -= (e + r1[2] + 1) % 21; L.append((e, r1[2], runs[i + 1][2], i))
        res = {}
        for e, p1, p2, i in L: res.setdefault(((p1 + e) % 21, (p2 + e) % 21), []).append(e)
        (key, es), = sorted(res.items(), key=lambda z: -len(z[1]))[:1]; e = es[0]; p1 = (key[0] - e) % 21; p2 = (key[1] - e) % 21
        for m in ((g, g + 21) if g == 13 else (g + 21, 26, g + 42)): x, r, cd = solve(es, m, p1, p2); print("breaks that add %2d: %3d of them, first at %.3f s, %s apart | solved as %d characters: %r, left over %.2f, conditioning %.1f\n     %s" % (g, len(es), es[0] / 300, sorted(collections.Counter(np.diff(es)).items(), key=lambda z: -z[1])[:3], m, show(x), r, cd, np.round(x, 1).tolist())); every[n, m] = x
        if g == 2:
            x, r, cd = solve(es, 26, p1, p2, "......testing..."); every[n, "last ten"] = x; print("     with the first 16 taken as read (\"......testing...\"), the other ten: %r, left over %.2f, conditioning %.1f\n     %s" % (show(x), r, cd, np.round(x, 1).tolist()))
        # rule 5, for the runs of letters among the added characters
        for name, x in ((("the seven letters", every[n, 13][6:]),) if g == 13 else (("the seven letters", every[n, 26][6:13]), ("the last seven", every[n, "last ten"][3:]))):
            t = sorted((np.abs(x - [ord(c) for c in w]).mean(), w) for w in words); print("     %s against %d words of seven letters, average miss: %s" % (name, len(words), ", ".join("%s %.2f" % (w, z) for z, w in t[:4])))
    # the ends of the soundtrack, which are not the loop
    i = np.flatnonzero(np.abs(q - 128) > 5)[0]; z = runs[0][0]; f = q[i + 2:i + 134]; print("before the loop: sound from character %d, the loop from %d | the first 132 characters by threes, middle values %s, largest distance from them %.1f | then, up to the loop: %s" % (i, z, [round(float(np.median(f[j::3])), 1) for j in range(3)], max(np.abs(f[j::3] - np.median(f[j::3])).max() for j in range(3)), np.round(q[i + 134:z]).astype(int).tolist()))
    z = runs[-1][1] + 21; print("after the loop: from character %d to %d: %s" % (z, end, np.round(q[z:end + 1]).astype(int).tolist()))
