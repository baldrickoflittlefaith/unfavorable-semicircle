"""cullet_read.py VIDEO COLOURS.rgb WORKDIR: CULLET's sound read as a text file.
  nice python3 cullet_read.py "one-offs/ot-channel/♐♐CULLET.mp4" viewer/composites/one-offs/cullet.rgb /tmp/work > cullet_read.txt
Needs numpy, scipy, ffmpeg and gcc; about 3 minutes and 1.5 GB. Two readings, neither of which looks at the video:
 B  any of digits, comma, CR, LF, in any order: the lost wiggle is set from those values (wiggle.c). No line layout is assumed.
 C  only lines "r,g,b" may come out (rgbline.c, run by cullet_text.py). Cannot show anything else; used to count characters left over.
The video's colours are compared at the end."""
import sys, re, subprocess, collections, pathlib, numpy as np
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H))
from textread import values, pcm; from equalise import wiggle, fit
from scipy.signal import fftconvolve
video, rgb, W = sys.argv[1], sys.argv[2], pathlib.Path(sys.argv[3]); W.mkdir(parents=True, exist_ok=True)
for c in ("wiggle", "rgbline"): subprocess.run(["gcc", "-O2", "-shared", "-fPIC", str(H / (c + ".c")), "-o", str(W / (c + ".so")), "-lm"], check=True)
# silence, straight from the decoded samples
first = last = None; n = 0
for a in pcm(video, 1 << 20):
    i = np.nonzero(np.abs(a[:, 0]) > 8 / 128)[0]
    if len(i): first = n + i[0] if first is None else first; last = n + i[-1]
    n += len(a)
sr = 44100
print("samples %d = %.3f s; loud from %.3f s to %.3f s; silence before %.3f s, after %.3f s" % (n, n / sr, first / sr, last / sr, first / sr, (n - 1 - last) / sr))
v, ph = values(video, 0, 300); np.save(W / "cullet_v.npy", v); nz = np.nonzero(np.abs(v - 128) > 8)[0]; a, z = nz[0], nz[-1] + 1
print("values at 300 a second: %d (grid phase %.3f); text from value %d to %d = %d characters; %d values of silence after" % (len(v), ph, a, z, z - a, len(v) - z))
u = v[a:z].astype("f8")
bB, amp, r = wiggle(str(W / "wiggle.so"), u, [10, 13, 44] + list(range(48, 58)))
print("B left over sd %.3f" % r.std())
subprocess.run([sys.executable, str(H / "cullet_text.py"), str(W / "cullet_v.npy"), str(W / "rgbline.so"), str(W / "cullet_C.txt"), rgb], check=True, capture_output=True)
bC = np.fromfile(W / "cullet_C.txt", "u1")
R = np.fromfile(rgb, "u1").reshape(-1, 3).astype(int)
def study(name, b):
    t = b.tobytes(); L = t.split(b"\r\n"); kinds = collections.Counter(); ex = {}; C = []
    for i, l in enumerate(L):
        m = re.fullmatch(rb"(\d{1,3}),(\d{1,3}),(\d{1,3})", l); q = [int(s) for s in m.groups()] if m else None
        if q and max(q) < 256 and all(s == b"0" or s[:1] != b"0" for s in m.groups()): k = "exact"; C.append(q)
        else:
            C.append([-999] * 3)
            if m: k = "three numbers, one with a leading 0 or over 255"
            elif re.fullmatch(rb"[0-9,]+", l): k = "only digits and commas, wrong layout (often two lines run together or a comma misread)"
            else: k = "holds another byte"
        kinds[k] += 1; ex.setdefault(k, []).append(l)
    print("\n%s: %d pieces between line ends" % (name, len(L)))
    for k, c in kinds.most_common(): print("   %-95s %7d = %.4f%%  e.g. %s" % (k, c, 100 * c / len(L), ex[k][1:6] if k != "exact" else ex[k][2:5]))
    odd = collections.Counter(x for x in b.tolist() if x not in (10, 13, 44) and not 48 <= x <= 57); print("   bytes that are not digit, comma or line end:", sum(odd.values()), odd.most_common(12))
    Q = np.array(C); m = min(len(Q), len(R)); e = np.abs(Q[:m] - R[:m]).max(1); print("   line n within 3 of frame n: %.4f, within 6: %.4f" % ((e <= 3).mean(), (e <= 6).mean()))
    return t, Q
for name, b in (("B", bB), ("C", bC)): tC, Q = study(name, b)
s0 = int(np.nonzero(v < 100)[0][0]) - a   # C starts at the first low value
m = min(len(bB) - s0, len(bC)); bb = bB[s0:s0 + m]; d = np.nonzero(bb != bC[:m])[0]
pairs = collections.Counter((chr(x), chr(y)) for x, y in zip(bb[d], bC[d]))
print("\nB and C differ at %d of %d characters (%.4f%%); commonest (B reads, C reads):" % (len(d), m, 100 * len(d) / m), pairs.most_common(6))
# characters left over after C: anything in the sound that C's lines do not explain
m = min(len(u), len(bC)); sel = np.sort(np.random.default_rng(1).choice(m, 300000, replace=False)); h, c = fit(u[:m], bC[:m], 100, sel)
r = u[:m] - 128 - c - fftconvolve(bC[:m].astype(float) - 128, h, "same"); w = np.sqrt(np.convolve(r * r, np.ones(24) / 24, "same"))
print("\nC has %d characters for %d heard; left over sd %.3f" % (len(bC), len(u), r[200:-200].std()))
for th in (.6, 1.0):
    hot = np.nonzero(w > th)[0]; st = []
    for i in hot:
        if not st or i - st[-1][1] > 24: st.append([int(i), int(i)])
        else: st[-1][1] = int(i)
    print("stretches with rms over %.1f: %d" % (th, len(st)), st[:10])
# does line n stay on frame n all the way?
res = []
for s in range(0, len(Q), 1000):
    q = Q[s:s + 1000]; res.append(max(((np.abs(q - R[s + d:s + d + len(q)]).max(1) <= 6).mean(), -abs(d), d) for d in range(-100, 101) if s + d >= 0 and s + d + len(q) <= len(R)))
print("blocks of 1000 lines: %d; best offset 0 in %d; share within 6 at offset 0 in the last block %.4f; lowest block %.4f" % (len(res), sum(d == 0 for *_, d in res), res[-1][0], min(x for x, *_ in res)))
print("first 6 lines", tC.split(b"\r\n")[:6], "\nlast 6 lines", tC.split(b"\r\n")[-6:])
print("frames", len(R), "| lines", len(Q), "| a file of all frames would be", sum(len("%d,%d,%d\r\n" % tuple(c)) for c in R), "characters")
