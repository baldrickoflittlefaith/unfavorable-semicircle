"""The main figures of NODE's page, measured again from the saved MP4. Uses no earlier list of colours.
   nice python3 -B analysis/node-page/measure.py > analysis/node-page/measure.txt      (project folder; numpy, ffmpeg, ffprobe; about 0.1 GB)"""
import subprocess, numpy as np
F = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/♐NODE.mp4"
print("A. FILE"); print(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,width,height,avg_frame_rate,nb_frames,duration,sample_rate,channels:format=size", "-of", "compact=p=0", F], capture_output=True, text=True).stdout)
p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", F, "-map", "0:v:0", "-fps_mode", "passthrough", "-vf", "scale=in_color_matrix=bt601", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
C, S, D = [], [], []; last = None
while b := p.stdout.read(7500 * 2000):
    x = np.frombuffer(b, np.uint8).reshape(-1, 2500, 3).astype(np.int16); C.append(x.mean(1)); m = np.median(x, 1)[:, None]; S.append((np.abs(x - m).max(2) > 8).mean(1))
    y = x if last is None else np.concatenate([last, x]); D.append(np.abs(np.diff(y, axis=0)).max((1, 2))); last = x[-1:]
c, s, d = np.concatenate(C), np.concatenate(S), np.concatenate(D); n = len(c)
print("frames read", n, "| length at 30 a second %.3f s" % (n / 30), "| points over 8 levels from the frame's main colour: median frame %.2f%%, frames with none %.1f%%" % (100 * np.median(s), 100 * (s == 0).mean()))
e = np.r_[999, np.abs(np.diff(c, axis=0)).max(1)]; full = np.r_[999, d]; k = np.arange(n) % 6
print("\nREPEATS, by the place of the frame in each six (0 to 5): mean change of the colour | colour within 1 level | within 6 levels | every point of the frame identical")
for q in range(6): print(f"   place {q}: {e[k == q][1:].mean():6.1f} | {(e[k == q] <= 1).mean():.4f} | {(e[k == q] <= 6).mean():.4f} | {(full[k == q] == 0).mean():.4f}")
a = c[k != 4]; N = len(a); print("without place 4:", N, "pixels =", N / 699, "rows of 699; with the repeats", n / 839, "rows of 839; divisors of", N, "from 100 to 2,000:", [w for w in range(100, 2001) if N % w == 0])
def like(v, lo, hi):
    z = v - v.mean(0); M = 2 ** 20; f = np.fft.rfft(z, M, axis=0); r = np.fft.irfft((f * f.conj()).sum(1), M); t = np.arange(lo, hi); h = (z ** 2).sum(1); H = np.r_[0, np.cumsum(h)]; L = len(z); return t, r[t] / np.sqrt(H[L - t] * (H[L] - H[t]))
for nm, v in (("true pixels", a), ("with repeats", c)):
    t, r = like(v, 12, 2101); o = np.argsort(-r)[:6]; print(f"row length, {nm}, shifts 12 to 2,100: best", [(int(t[i]), round(float(r[i]), 3)) for i in o], "| middle one %.3f" % np.median(r))
P = np.rint(a).astype(int).reshape(299, 699, 3)
print("\nB. MARKS (rows and columns from 1)")
g = (np.ptp(P, axis=2) <= 12) & (P.mean(2) >= 90) & (P.mean(2) <= 165); bk, wh = P.max(2) < 55, P.min(2) > 200
print("grey pixels in rows 1 to 8, columns 1 to 60:", [(int(y) + 1, int(x) + 1) for y, x in np.argwhere(g[:8, :60])], "| share of grey pixels in the whole picture %.2f%%" % (100 * g.mean()))
for y in range(5):
    q = P[y, [i for i in range(36) if i % 9 != 8]].reshape(4, 8, 3); u = P[y, 36:200]
    print(f"   row {y + 1}: black or white in columns 1 to 36: {(bk | wh)[y, [i for i in range(36) if i % 9 != 8]].sum()} of 32", "| text", "".join(chr(int("".join("1" if v.min() > 200 else "0" for v in w), 2)) for w in q) if y in (0, 3) else "-", "| pixels before column 1 and after 36:", (P[y - 1, -1].tolist() if y else None), P[y, 36].tolist(), "| mean colour of the 32", q.mean((0, 1)).round().tolist(), "of columns 37 to 200", u.mean(0).round().tolist())
B = np.concatenate([P[y, [i for i in range(36) if i % 9 != 8]].reshape(4, 8, 3) for y in (1, 2)]) > 127
for ch in range(3):
    for inv in (0, 1):
        for rev in (0, 1):
            w = [int("".join("1" if v ^ bool(inv) else "0" for v in (h[::-1] if rev else h)), 2) for h in B[..., ch]]; print(f"   rows 2 and 3, channel {ch}, inverted {inv}, backwards {rev}: printable {sum(32 <= v < 127 for v in w)} of 8", repr("".join(chr(v) if 32 <= v < 127 else "." for v in w)))
print("\nC. STRIPED RECTANGLE, rows 10 to 64, mean of columns 10 to 52, spread inside the row, and the mean of columns 56 to 100 beside it")
for y in range(9, 64): print("   row", y + 1, P[y, 9:52].mean(0).round().astype(int).tolist(), P[y, 9:52].std(0).round().astype(int).tolist(), P[y, 56:100].mean(0).round().astype(int).tolist())
print("   columns, mean of rows 16 to 30:"); print("   ", [(x + 1, P[15:30, x].mean(0).round().astype(int).tolist()) for x in range(3, 60)])
print("\nD. PARTS of the picture: difference between a pixel and its right-hand neighbour, mean of the three channels, middle value over the part")
for n, (a0, a1, b0, b1) in {"whole picture": (0, 299, 0, 699), "2 striped rectangle": (15, 58, 9, 52), "3": (0, 104, 172, 270), "4": (105, 193, 514, 583), "5": (193, 261, 498, 584), "6 bottom band": (261, 299, 0, 699)}.items(): print(f"   {n}: rows {a0 + 1} to {a1}, columns {b0 + 1} to {b1}, {b1 - b0} x {a1 - a0}: {np.median(np.abs(np.diff(P[a0:a1, b0:b1], axis=1)).mean(2)):.0f} levels")
