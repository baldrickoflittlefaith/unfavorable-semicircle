"""Remainders of many soundtracks on one sheet, low pitch at the bottom.  python -I -B sheet.py OUT.png TOPHZ HEIGHT FILE[@START@SECONDS] ...
Mixes fitted per 30 s, as in scan.py. For each: the louder side above, the remainder below. Each row of pitch is shown against its own median over time (white = 12 dB over), so steady sounds don't show; mean spectrum is drawn at the right."""
import sys, pathlib, numpy as np; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from scan import stream, spec, mixes, N, HOP, R
from picture import load
from PIL import Image, ImageDraw
def strip(Pw, W, H, top):
    k = int(top*N/R); q = Pw[:, 1:k+1]; e = np.linspace(0, len(q), W+1).astype(int); e2 = np.unique(np.linspace(0, k, min(H, k)+1).astype(int))
    q = np.stack([q[a:max(b, a+1)].mean(0) for a, b in zip(e, e[1:]) if a < len(q)]); q = np.add.reduceat(q, e2[:-1], axis=1)/np.diff(e2); d = 10*np.log10(q + 1e-9); m = np.median(d, 0); z = np.clip((d - m + 2)/14, 0, 1)
    mm = np.clip((m - m.max() + 60)/60, 0, 1); side = (np.arange(100)[:, None] < mm*100).astype(float); return Image.fromarray((np.concatenate([z, side])*255).T[::-1].astype(np.uint8)).resize((W+100, H))
if __name__ == "__main__":
    out, top, H = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); fs = sys.argv[4:]; W = 1400; im = Image.new("L", (W+100, len(fs)*(2*H+16)), 90); dr = ImageDraw.Draw(im)
    for n, a in enumerate(fs):
        f, *r = a.split("@"); st = [(0, load(f, float(r[0]), float(r[1])))] if r else stream(f); A = []; B = []; e = 0
        for t, x in st:
            if x.shape[1] < N: continue
            for y in np.array_split(x, max(1, round(x.shape[1]/R/30)), 1):
                X = spec(y); s = mixes(X)[0]; A.append(np.maximum(np.abs(X[0])**2, np.abs(X[1])**2)); B.append(np.abs(s)**2); e += y.shape[1]/R
        A, B = (np.concatenate([p[:, :int(top*N/R)+2] for p in q]) for q in (A, B)); y = n*(2*H+16); dr.text((3, y+2), f"{pathlib.Path(f).name[:60]}  {float(r[0]) if r else 0:.0f} to {(float(r[0]) if r else 0)+e:.0f} s   above: louder side, below: remainder ({10*np.log10(B.sum()/A.sum()+1e-12):.0f} dB)", fill=255)
        im.paste(strip(A, W, H, top), (0, y+16)); im.paste(strip(B, W, H, top), (0, y+16+H-1))
    im.save(out)
