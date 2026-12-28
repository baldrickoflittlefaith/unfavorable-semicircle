"""Facts about FOLD's frames. From the project folder: nice python3 -B analysis/fold-page/measure.py > analysis/fold-page/measure.txt   (numpy, ffmpeg)
Every pixel of every saved frame is read. The shade of a frame is the middle value (median) of its 2,500 pixels in each of red, green and blue.
Grey: the largest of the three less the smallest. A pixel is 'off' if it differs from the shade by more than 25 in some channel."""
import subprocess, glob, collections, numpy as np
F = glob.glob("one-offs/second-channel/*FOLD-*.webm")[0]
def dec(pix, ch):
    b = subprocess.run(["ffmpeg", "-v", "error", "-threads", "1", "-i", F, "-an", "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", pix, "-"], capture_output=True).stdout
    return np.frombuffer(b, np.uint8).reshape(-1, 2500, ch).astype(np.int16)
if __name__ == "__main__":
    a = dec("rgb24", 3); g = dec("gray", 1)[:, :, 0]; n = len(a); s = np.median(a, 1); y = s @ [.299, .587, .114]
    print("frames", n, "; prime without one:", all((n - 1) % k for k in range(2, 40)))
    off = (np.abs(a - s[:, None]).max(2) > 25); print("off pixels a frame: median %d, most %d; frames with none %d; frames over 250 (a tenth) %d" % (np.median(off.sum(1)), off.sum(1).max(), (off.sum(1) == 0).sum(), (off.sum(1) > 250).sum()))
    pm = off[1:].mean(0); print("share of frames off at the busiest pixel %.3f" % pm.max())
    d = np.abs(np.diff(g, axis=0)).max(1); dm = np.abs(np.diff(g, axis=0)).mean(1)
    print("neighbouring frames, all pixels, largest difference: pair 0-1 %d; next smallest %s; pairs of at most 3: %d; median %d" % (d[0], np.sort(d[1:])[:5], (d <= 3).sum(), np.median(d)))
    print("mean difference: pair 0-1 %.3f; next smallest %s" % (dm[0], np.sort(dm[1:])[:5].round(3)))
    z = s.max(1) - s.min(1); print("colour (largest less smallest channel): median %.1f, 90%% %.1f, most %.1f; at most 3: %d; at most 10: %d; over 25: %d; over 50: %d" % (np.median(z), np.percentile(z, 90), z.max(), (z <= 3).sum(), (z <= 10).sum(), (z > 25).sum(), (z > 50).sum()))
    i = np.argsort(-z)[:12]; print("most coloured:", " ".join("%d:%s" % (k, tuple(s[k].astype(int))) for k in i))
    print("brightness: median %.0f, 5%% %.0f, 95%% %.0f; at most 10: %d; at least 245: %d; from 11 to 244: %d" % (np.median(y), *np.percentile(y, (5, 95)), (y <= 10).sum(), (y >= 245).sum(), ((y > 10) & (y < 245)).sum()))
    print("histogram by 16s:", np.histogram(y, np.arange(0, 257, 16))[0]); print("commonest shades:", collections.Counter(np.round(y).astype(int).tolist()).most_common(12))
    for nm, q in (("medians", s), ("saved averages, viewer/composites/one-offs/fold.rgb", np.fromfile("viewer/composites/one-offs/fold.rgb", np.uint8).reshape(-1, 3).astype(int))):
        e = np.abs(np.diff(q, axis=0)).max(1); print("%s: steps %d; over 6: %d (without the first pair: %d of %d); equal: %d" % (nm, len(e), (e > 6).sum(), (e[1:] > 6).sum(), len(e) - 1, (e == 0).sum()))
    e = np.abs(np.diff(s, axis=0)).max(1) > 6; r = np.diff(np.r_[-1, np.flatnonzero(e), len(e)]); print("frames held:", sorted(collections.Counter(r.tolist()).items())); st = np.r_[0, np.flatnonzero(e) + 1]
    j = np.argsort(-r)[:8]; print("longest held:", " ".join("frame %d (%.2f s), %d frames, shade %.0f" % (st[k], st[k] / 30, r[k], y[st[k]]) + ";" for k in j))
    print("by second: mean brightness, spread, changes, black, white")
    for t in range(37):
        q = slice(30 * t, 30 * t + 30); print("%3d %6.1f %6.1f %3d %3d %3d" % (t, y[q].mean(), y[q].std(), e[q].sum(), (y[q] <= 10).sum(), (y[q] >= 245).sum()))
