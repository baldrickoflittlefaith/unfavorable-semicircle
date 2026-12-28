"""Is ROOT's green a change of the picture, or only a different colour label on the file?
A video stores brightness and two colour differences (Y, U, V), not red, green and blue. A label in the file names the rule that turns them back: BT.601 or BT.709.
nice python3 -B analysis/shapes-pages/root_label.py > analysis/shapes-pages/root_label.txt     (from the project folder)
1 the stored numbers of both files, frame for frame, over 40,000 frames at three places   2 what the two rules make of the stored numbers of each, against LOCUS 12's saved colours
Changed on December 25, 2026: until December 24 viewer/composites/one-offs/root.rgb was read by the file's label, BT.709, and served as ROOT's colours. It is now read by BT.601 like all others, so ROOT is converted here from its own stored numbers by both rules."""
import subprocess, numpy as np
F = {"LOCUS 12": "archive-org/unfavorablesemicircle_201912/youtube2/♐LOCUS 12-PZOFovTHi3c.webm", "ROOT": "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/♐ROOT.webm"}
for n, f in F.items(): print(n, "|", subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=codec_name,width,height,color_space,color_range", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip())
def yuv(f, start, n):                                   # mean of each plane, untouched
    p = subprocess.run(["ffmpeg", "-v", "error", "-threads", "1", "-ss", str(start), "-i", f, "-frames:v", str(n), "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(p, np.uint8).reshape(-1, 3750).astype(np.float32); return np.stack([a[:, :2500].mean(1), a[:, 2500:3125].mean(1), a[:, 3125:].mean(1)], 1)
def rgb(q, kr, kb):
    y = (q[:, 0] - 16) * 255 / 219; u, v = (q[:, 1:] - 128).T * 255 / 224; r = y + 2 * (1 - kr) * v; b = y + 2 * (1 - kb) * u; return np.stack([r, (y - kr * r - kb * b) / (1 - kr - kb), b], 1)
raw = {n: np.fromfile(f"viewer/composites/{p}.rgb", np.uint8).reshape(-1, 3).astype(float) for n, p in (("LOCUS 12", "series/locus-12"), ("ROOT", "one-offs/root"))}
for start in (0, 9000, 20000):
    L, R = (yuv(F[n], start, 40000) for n in ("LOCUS 12", "ROOT")); m = min(len(L), len(R)); L, R = L[:m], R[:m]; lag = min(range(-3, 4), key=lambda s: np.abs(np.roll(L, s, 0)[9:-9] - R[9:-9]).mean()); ok = (L[:, 0] > 40) & (R[:, 0] > 40); d = (R - L)[ok]
    print(f"\nfrom {start} s, {m} frames, {ok.sum()} not black, best offset {lag}\n  stored numbers, ROOT less LOCUS 12: mean {d.mean(0).round(2).tolist()}, middle size of the difference {np.median(np.abs(d), 0).round(2).tolist()}, spread of LOCUS 12's own {L[ok].std(0).round(1).tolist()}")
    a, b = np.linalg.lstsq(np.c_[L[ok], np.ones(ok.sum())], R[ok], rcond=None)[0].T.round(2).tolist(), 0; print("  Y, U, V of ROOT from (Y, U, V, shift) of LOCUS 12:", a)
    s = start * 30; A, B = raw["LOCUS 12"][s:s + m][ok], raw["ROOT"][s:s + m][ok]; D = lambda x, y: round(float(np.median(np.linalg.norm(x - y, axis=1))), 2)
    far = lambda x: round(float(((x < -10) | (x > 265)).any(1).mean() * 100), 2)            # share of frames with an impossible colour
    for name, k in (("BT.601", (.299, .114)), ("BT.709", (.2126, .0722))):
        l, r = rgb(L[ok], *k), rgb(R[ok], *k); print(f"  read by {name}: middle distance to LOCUS 12's saved colours: LOCUS 12's numbers {D(l, A)}, ROOT's numbers {D(r, A)}; ROOT's mean colour {r.mean(0).round(1).tolist()}; impossible colours in {far(l)}% and {far(r)}%")
    print(f"  mean of the colours saved here: LOCUS 12 {A.mean(0).round(1).tolist()}, ROOT {B.mean(0).round(1).tolist()}, middle distance {D(A, B)}")
