"""python -B picture.py PACKEDFOLDER OUT.tsv [NAME ...]: marks P1 (size) and P2, P3 for every video of groups.tsv. 40 times; of the copy compared the best of three neighbouring frames is taken."""
import csv, subprocess, sys
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent; P = H.parents[1]; pack = Path(sys.argv[1]); real = lambda f: str(pack / f[7:]) if f.startswith("packed/") else str(P / f)
meta = {}
for t in ("held.tsv", "packed.tsv"):
    for r in csv.DictReader(open(H / t, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE): meta[r["file"]] = r
G = {}
for r in csv.DictReader(open(H / "groups.tsv", encoding="utf-8"), delimiter="\t"): G.setdefault(r["video"], []).append(r)
def frames(f, t, k):
    w, h = int(meta[f]["width"]), int(meta[f]["height"]); c = ((w + 1) // 2) * ((h + 1) // 2); n = w * h + 2 * c
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", f"{max(t, 0):.4f}", "-i", "file:" + real(f), "-map", "0:v:0", "-an", "-frames:v", str(k), "-pix_fmt", "yuv420p", "-f", "rawvideo", "-"], capture_output=True).stdout
    return [np.frombuffer(raw, np.uint8, n, i * n).astype(float) for i in range(len(raw) // n)], w, h, c
def look(x, w, h, c):
    y = x[:w * h].reshape(h, w); return np.array([y.mean(), x[w * h:w * h + c].mean(), x[w * h + c:].mean()]), y.std(), (np.diff(y, axis=0) ** 2).mean() / 2 + (np.diff(y, axis=1) ** 2).mean() / 2
o = open(sys.argv[2], "w"); print("video\tfile\tused\tsize\tcompared\tcolour_likeness\tcolour_difference\tflat\tspread_used\tspread\tdetail_used\tdetail\tnext_video_difference", file=o); last = None
for name in [n for n in G if n in sys.argv[3:] or len(sys.argv) < 4]:
    C = [r for r in G[name] if r["v_codec"]]
    if not C: continue
    end = min(int(r["frames"]) / 30 if r["video"].startswith("LIMIT") else float(r["v_seconds"]) for r in C); ts = [end * (i + .5) / 40 for i in range(40)]; ref = []
    for t in ts:
        f, w, h, c = frames(C[0]["file"], t, 1); ref.append(look(f[0], w, h, c) if f else None)
    print(name, C[0]["file"], "used", f"{w}x{h}", sum(x is not None for x in ref), *[""] * 8, sep="\t", file=o)
    for r in C[1:]:
        A = []; B = []; fps = eval(meta[r["file"]]["fps"]) if meta[r["file"]]["fps"] not in ("", "0/0") else 30
        for t, a in zip(ts, ref):
            f, w, h, c = frames(r["file"], t - 1 / fps, 3)
            if a is None or not f: continue
            b = min((look(x, w, h, c) for x in f), key=lambda q: abs(q[0] - a[0]).sum()); A.append(a); B.append(b)
        if not A: print(name, r["file"], "", f"{w}x{h}", 0, *[""] * 8, sep="\t", file=o, flush=True); continue
        ca, cb = np.array([a[0] for a in A]), np.array([b[0] for b in B]); d = abs(ca - cb).mean(); like = np.corrcoef(ca.ravel(), cb.ravel())[0, 1] if len(A) > 1 else np.nan
        sa, sb = np.array([a[1] for a in A]), np.array([b[1] for b in B]); flat = np.minimum(sa, sb) < 3; m = flat if flat.any() else np.ones(len(sa), bool)
        nx = abs(last[:len(ca)] - ca[:len(last)]).mean() if last is not None else np.nan
        print(name, r["file"], "", f"{w}x{h}", len(A), f"{like:.4f}", f"{d:.2f}", int(flat.sum()), f"{sa[m].mean():.3f}", f"{sb[m].mean():.3f}", f"{np.mean([a[2] for a in A]):.2f}", f"{np.mean([b[2] for b in B]):.2f}", f"{nx:.1f}", sep="\t", file=o, flush=True)
    last = np.array([a[0] for a in ref if a is not None])
