"""Second check, written apart from the other scripts: does BRINE hold the function table of a 64-bit Windows program?
Each row of such a table is 12 bytes: begin, end, unwind address, low byte first. For a program under 16 MB bytes 3, 7 and 11 (counting from 0) are always 0, bytes 2 and 6 rise slowly and are nearly the same,
and byte 4 fits byte 0 of the next row. Nothing here uses the other scripts' reading. The sound is read at 5,000 values a second at the best of 20 sub-steps, chosen by the spread of the values only.
   python lead_table.py SOUND START SECONDS [RATE]"""
import sys, subprocess, numpy as np
f, st, n = sys.argv[1], sys.argv[2], sys.argv[3]; R = float(sys.argv[4]) if len(sys.argv) > 4 else 5000.
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", st, "-t", n, "-i", f, "-ac", "1", "-ar", "80000", "-f", "f32le", "-"], capture_output=True).stdout, "<f4")
N = int(len(x) / 80000 * R) - 2; best = max(range(20), key=lambda p: x[((np.arange(N) + p / 20) * 80000 / R).round().astype(int)].std()); v = x[((np.arange(N) + best / 20) * 80000 / R).round().astype(int)]
def show(v, w=12, words=""):
    out = []
    for a in range(0, len(v) - 6000, 6000):
        r = v[a:a + 6000 // w * w].reshape(-1, w); k = (a % w); s = r.std(0); o = min(range(w), key=lambda o: s[[(o + 3) % w, (o + 7) % w, (o + 11) % w]].sum()) if w == 12 else 0
        q = v[a + o:a + o + (6000 - o) // w * w].reshape(-1, w); c = np.corrcoef(q[:-1, 4], q[1:, 0])[0, 1]; c2 = np.corrcoef(q[:-1, 4], q[:-1, 0])[0, 1]
        out.append((a / R, o, q.std(0) / v.std(), q.mean(0) / v.std(), c, c2))
    print(words)
    for t, o, s, m, c, c2 in out: print(f"{t:6.1f} s start {o:2d}  spread of columns " + " ".join(f"{i:.2f}" for i in s) + f"   end-to-next-begin {c:.2f}  same row {c2:.2f}")
    return out
print(f, "from", st, "s; rate", R, "sub-step", best); show(v, words="as heard"); rng = np.random.default_rng(0); show(rng.permutation(v)[:12500], words="OURS: values shuffled")
