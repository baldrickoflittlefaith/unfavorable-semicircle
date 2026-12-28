"""Check m. Were the posted pictures' colours read off a video?  python3 -I precision.py YUVDIR
A video stores whole-number Y, U, V. Only some RGB colours can come out of it. Build that set for the usual decoders, then see what share of
the posted colours is in it. Also: do the posted colours turn back into the video's numbers?"""
from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[2])
import subprocess, sys, numpy as np
from PIL import Image
R = PROJECT + "/"; S = sys.argv[1]; D = R + "sources/community-wiki/docs/"
key = lambda x: (x[..., 0].astype(np.uint32) << 16) | (x[..., 1].astype(np.uint32) << 8) | x[..., 2]
def inv(y, u, v, kr, kb, full):
    y = y.astype(np.float32); u = u.astype(np.float32) - 128; v = v.astype(np.float32) - 128
    if not full: y = (y - 16) * (255 / 219); u = u * (255 / 224); v = v * (255 / 224)
    kg = 1 - kr - kb; r = y + 2 * (1 - kr) * v; b = y + 2 * (1 - kb) * u; g = (y - kr * r - kb * b) / kg
    return np.clip(np.rint(np.stack([r, g, b], -1)), 0, 255).astype(np.uint8)
sets = {}
v_, u_ = np.meshgrid(np.arange(256), np.arange(256))
for name, a in {"BT.601": (.299, .114, 0), "BT.709": (.2126, .0722, 0), "BT.601 full range": (.299, .114, 1)}.items():
    s = np.zeros(1 << 24, bool)
    for y in range(256): s[key(inv(np.full_like(u_, y), u_, v_, *a))] = 1
    sets[name] = s
s = np.zeros(1 << 24, bool); u4 = np.arange(256, dtype=np.uint8)          # ffmpeg's own fast converter, 256 x 256 blocks of 2 x 2 pixels, one frame per Y
raw = b"".join(bytes([y]) * (512 * 512) + np.repeat(u4, 256).tobytes() + np.tile(u4, 256).tobytes() for y in range(256))
o = subprocess.run(["ffmpeg", "-v", "error", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", "512x512", "-i", "pipe:0", "-pix_fmt", "rgb24", "-f", "rawvideo", "pipe:1"], input=raw, stdout=subprocess.PIPE, check=True).stdout
s[key(np.frombuffer(o, np.uint8).reshape(-1, 3))] = 1; sets["ffmpeg default"] = s; del raw, o
anyset = np.logical_or.reduce(list(sets.values()))
for n, s in {**sets, "any of the four": anyset}.items(): print(f"share of all 16.7 million colours a video can give, {n}: {s.mean():.3f}")
def fwd(x): r, g, b = x[..., 0].astype(float), x[..., 1].astype(float), x[..., 2].astype(float); l = .299 * r + .587 * g + .114 * b; return np.stack([16 + l * 219 / 255, 128 + (b - l) / 1.772 * 224 / 255, 128 + (r - l) / 1.402 * 224 / 255], -1)
rng = np.random.default_rng(0)
def report(name, X, V=None, extra={}):
    lit = X.mean(1) > 40; q = X[lit]; print(f"\n{name}: {len(X)} pixels, {lit.sum()} lit")
    shift = np.clip(q.astype(int) + rng.integers(-3, 4, q.shape), 0, 255).astype(np.uint8)
    for n, s in {**sets, "any of the four": anyset}.items(): print(f"  {n:18s} lit pixels a video could give {s[key(q)].mean():.4f}   same colours nudged at random by up to 3: {s[key(shift)].mean():.4f}")
    if V is not None:
        d = fwd(X) - V; print("  turned back into Y, U, V: largest error", np.abs(d).max(0).round(2), " within 0.51:", (np.abs(d) <= .51).mean(0).round(4), " spread of the error", d.std(0).round(3))
    return lit
if __name__ == "__main__":
    P = np.asarray(Image.open(D + "june_22_LOCK_version.png").convert("RGB")).reshape(-1, 3); i = np.floor(np.arange(49342) * 19 / 15 + .35).astype(int); L = np.load(S + "/lock.npy").astype(float)
    un = np.setdiff1d(np.arange(62500), i)
    report("LOCK as posted, pixels the video shows", P[i], L); report("LOCK as posted, pixels in no video", P[un])
    mine = inv(L[:, 0], L[:, 1], L[:, 2], .299, .114, 0); report("CONTROL: LOCK read off the video by us", mine, L)
    G = np.asarray(Image.open(D + "june_22_GOLDEN_version.png").convert("RGB")).reshape(-1, 3); V = np.load(S + "/golden.npy").astype(float); d = np.abs(fwd(G) - V).max(1); bad = d > 2
    print("\nGOLDEN: pixels that differ from the video by more than 2 levels", bad.sum(), " by more than 1", (d > 1).sum(), " more than 4", (d > 4).sum())
    report("GOLDEN as posted, pixels that agree with the video", G[~bad], V[~bad]); report("GOLDEN as posted, the ones that differ", G[bad])
    report("CONTROL: GOLDEN read off the video by us", inv(V[:, 0], V[:, 1], V[:, 2], .299, .114, 0)[~bad], V[~bad])
