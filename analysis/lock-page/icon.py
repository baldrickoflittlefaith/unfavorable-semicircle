"""Is the picture in LOCK's left channel the Hearthstone icon?  Turns the peak of every 128 samples into a pixel, 256 to a row, and lays
three pieces of the result over the 2015 icon in every position, in each colour, as it is and turned over three ways. Then over other pictures.
Sound loses slow changes, so both sides are compared by the step from one pixel to the next. 1 is identical, 0 no likeness, minus is a negative.
Run from the project's top folder, with LOCK's sound as raw floats:
  ffmpeg -i one-offs/first-channel/*LOCK-P5* -map 0:a -f f32le LOCK.f32
  python3 -I analysis/lock-page/icon.py LOCK.f32 > analysis/lock-page/icon.txt"""
import numpy as np, sys, glob
from PIL import Image
D = "sources/community-wiki/docs/"
x = np.fromfile(sys.argv[1], "<f4").reshape(-1, 2)[64:64 + 264 * 256 * 128, 0].reshape(-1, 128)      # starting 64 in, each block holds one peak
rows = x.max(1).reshape(264, 256)
step = lambda a: np.diff(a, axis=1, append=a[:, :1])
def z(a): a = a - a.mean(); return a / max(1e-9, np.sqrt((a ** 2).sum()))
def places(piece, pic):
    """(likeness, picture row, sideways shift): the best shift for every row the piece can start on"""
    t = np.fft.rfft(z(piece), axis=1).conj(); s = step(pic); H = len(piece); out = []
    for y in range(256 - H + 1):
        f = np.fft.irfft((np.fft.rfft(z(s[y:y + H]), axis=1) * t).sum(0), 256); q = int(np.argmax(abs(f))); out.append((float(f[q]), y, q))
    return out
top = lambda o: max(o, key=lambda r: abs(r[0]))
load = lambda f: np.asarray(Image.open(f).convert("RGB").resize((256, 256), Image.LANCZOS)).astype(float)
ways = {"as it is": lambda p: p, "mirrored": lambda p: p[:, ::-1], "upside down": lambda p: p[::-1], "half turn": lambda p: p[::-1, ::-1]}
icon = load(D + "hearthstone-heroes-warcraft-2015-04-27.png")
others = [f for f in sorted(glob.glob(D + "*.png") + glob.glob(D + "*.jpg")) if not any(w in f.lower() for w in ("hearth", "audio_comp", "lock"))][::4]
for name, a, b in (("before the voice", 8, 38), ("after the voice", 52, 140), ("after the sound gets louder", 145, 250)):
    p = step(rows[a:b]); lim = np.percentile(abs(p), 98); p = p.clip(-lim, lim)
    print(f"{name}: rows {a} to {b}, {a * 256 * 128 / 48000:.0f} to {b * 256 * 128 / 48000:.0f} s")
    o = {(w, c): places(p, f(icon)[..., c]) for w, f in ways.items() for c in range(3)}
    k = max(o, key=lambda k: abs(top(o[k])[0])); r, y, q = top(o[k])
    print(f"  best: {k[0]}, {r:+.3f} at icon row {y}, shifted {q}; in red, green, blue:", *(f"{top(o[k[0], c])[0]:+.3f}" for c in range(3)))
    print(f"  best anywhere else on the icon {max(abs(v[0]) for j, l in o.items() for v in l if j[0] != k[0] or abs(v[1] - y) > 5):.3f}")
    s = sorted(((max(abs(top(places(p, g(im)[..., c]))[0]) for g in ways.values() for c in range(3)), f.split("/")[-1]) for f in others for im in [load(f)]), reverse=True)
    print(f"  {len(others)} other pictures from the community's wiki: best {s[0][0]:.3f} ({s[0][1]}), middle {s[len(s) // 2][0]:.3f}")
