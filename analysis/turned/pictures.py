"""All flat pictures at their true size as float arrays, NaN = never shown.   Used by the other scripts; run from the project folder."""
import sys, subprocess, numpy as np
sys.path[:0] = ["analysis/leaning"]
from fix import load
from PIL import Image
O = "viewer/composites/one-offs/"
im = lambda f: np.asarray(Image.open(f).convert("RGB")).astype(np.float32)
def frames(f):
    s = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0:s=x", f], capture_output=True, text=True).stdout.split()[0].strip("x"); w, h = map(int, s.split("x")[:2])
    return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout, np.uint8).reshape(-1, h, w, 3).astype(np.float32)
def season(f, k=6):
    a = im(f)[2 * k:-2 * k, 2 * k:-2 * k][k // 2::k, k // 2::k]; return a
def pictures():
    Z = load(); P = {}
    for k in Z.files:
        if k in ("JALVINSACH even rows", "JALVINSACH odd rows", "BRILL 49999", "BRINE", "NIL", "DEPTH", "SECOND", "STRAND", "GOLDEN", "HARVEST", "RAPID", "LOYAL", "Season 4", "Season 5", "Season 7b", "Season 9", "Season 15", "Season 16", "Season 17"): continue
        a = Z[k].astype(np.float32); P[k] = np.where(a.min(2, keepdims=True) < 0, np.nan, a)
    for n, w in (("RAPID", 500), ("LOYAL", 256)): P[n] = np.fromfile(O + n.lower() + ".rgb", np.uint8).reshape(-1, 3)[1:][:w * w].reshape(w, w, 3).astype(np.float32)
    J = np.fromfile(O + "jalvinsach.rgb", np.uint8).reshape(250, 1000, 3).astype(np.float32); d = np.load("analysis/jalvinsach-whole/put_back.npy"); P["JALVINSACH, rows moved back"] = np.stack([np.roll(J[r + 1], -d[r], 0) for r in range(249)])
    G = im("sources/community-wiki/docs/june_22_GOLDEN_version.png"); P["GOLDEN whole (2022)"] = G
    S = im("analysis/mnat-repo/first/second-2999.webp"); g = S[-1, -1]; S[(abs(S - g).max(2) <= 2)] = np.nan; P["SECOND"] = S
    P["STRAND 0-99"] = im("analysis/mnat-repo/first/strand-upper-filled.png")[::2, ::2]
    for s in ("4", "5", "7b", "16", "17"):
        for v in ("averaged", "new"):
            a = season(f"analysis/straighten2/season-{s}-{v}.png"); q = a.reshape(-1, 3).astype(int); bad = (abs(a - (18, 18, 20)).max(2) == 0); u, c = np.unique(q[~bad.ravel()], axis=0, return_counts=True); e = u[c.argmax()]; bad |= abs(a - e).max(2) == 0
            a[bad] = np.nan; P[f"Season {s}, {'averaged' if v == 'averaged' else 'one layout'}"] = a
    V = "one-offs/second-channel/"
    import glob
    for n, pat in (("CRIMP", "*CRIMP-Oh5*"), ("UPRIGHT", "*UPRIGHT-9U*"), ("LANYARD", "*LANYARD-s-H9*"), ("SQEN", "SQEN.mp4"), ("RESQEN", "RESQEN-*.webm")):
        f = "viewer/mp4/one-offs/lanyard.mp4" if n == "LANYARD" else sorted(glob.glob(V + pat))[0]; x = frames(f)
        if "SQEN" in n: h = x[len(x) // 2]; P[n + ", halves swapped"] = np.r_[h[16:], h[:16]]; continue
        lit = x[x.max((1, 2, 3)) > 60]; P[n + ", average"] = lit.mean(0)
        if n == "CRIMP": P["CRIMP, brightest"] = lit.max(0)
        if n == "UPRIGHT":
            for i in np.linspace(0, len(lit) - 1, 6).astype(int)[1:-1]: P[f"UPRIGHT, lit frame {i}"] = lit[i]
    return P
if __name__ == "__main__":
    for k, a in pictures().items(): print(k, a.shape, "shown %.3f" % np.isfinite(a[..., 0]).mean(), "mean", np.nanmean(a).round(1))
