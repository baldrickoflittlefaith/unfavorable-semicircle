"""Tests whether the pictures of LOCK and BRILL posted in June 2022 continue faint patterns of the public videos.

    python3 fresh.py        in a folder that holds the five files below, or in the main folder of the project

Needs Python 3, numpy, Pillow (pip install pillow) and ffmpeg. Nothing is downloaded. A missing file is named with its address.
The page "Did the 2022 account have the originals?" explains the tests. This program was written from the words of that page and
the public files alone; no part of analysis/turned-cause or analysis/brill-genuine is used."""
import subprocess, glob, os, shutil, sys
if "-h" in sys.argv or "--help" in sys.argv: sys.exit(print(__doc__))
try:
    import numpy as np
    from PIL import Image
except ImportError as error: sys.exit(f"This program needs numpy and Pillow ({error}). Install them with: python3 -m pip install numpy pillow")
if not shutil.which("ffmpeg"): sys.exit("This program needs ffmpeg, a free program that decodes videos: https://ffmpeg.org")
COMMUNITY = "https://raw.githubusercontent.com/ufscwiki/Unfavorable-Semicircle-Wiki/11faeac78f2c42f5e60aa6acdebf613c1cdb5f5e/docs/"
OURS = "the page 'Repeating the work', or the project's repository, folder analysis/forgery-test"
def held(name, place, source):     # the file in the current folder, or at its place in the project
    found = glob.glob("*" + name) + glob.glob(place); return found[0] if found else missing.append(f"   {name}   from {source}")
missing = []
LOCK = held("LOCK.mkv", "one-offs/first-channel/*LOCK-P5V*.mkv", "the Internet Archive: python3 get_files.py files.tsv LOCK")
LOCK_2022, BRILL_2022 = [held(n, "sources/community-wiki/docs/" + n, COMMUNITY + n) for n in ("june_22_LOCK_version.png", "june_22_brill_composite.jpg")]
LOCK_OURS, BRILL_OURS = [held(n, "analysis/forgery-test/" + n, OURS) for n in ("OUR-FAKE-lock-better-not-original.png", "OUR-RECONSTRUCTION-brill-not-original.png")]
if missing: sys.exit("These files are not in this folder:\n" + "\n".join(missing))
def pic(p): return np.asarray(Image.open(p).convert("RGB")).astype(float)
def cor(a, b): return np.corrcoef(a, b)[0, 1]

print("LOCK")
V = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", LOCK, "-an", "-fps_mode", "passthrough", "-vf", "scale=1:1:flags=area", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE).stdout, np.uint8).reshape(-1, 3).astype(float)
C = pic(LOCK_2022); flat = C.reshape(-1, 3); n = len(V); print(" frames", n, "pixels", len(flat))
fits = [(cor(V.ravel(), flat[(38 * np.arange(n) + s) // 30].ravel()), s) for s in range(24)]; fits.sort(reverse=True)
print(" best starts (thirtieths of a pixel):", [(s, round(c, 5)) for c, s in fits[:4]]); s = fits[0][1]
shown = np.zeros(len(flat), bool); shown[(38 * np.arange(n) + s) // 30] = True; lost = ~shown.reshape(250, 250); print(" pixels no frame shows", lost.sum())
def bare(z, r=2):      # less the mean of the (2r+1)^2 - 1 pixels around it
    p = np.pad(z, r, mode="reflect"); t = sum(p[r + i:r + i + 250, r + j:r + j + 250] for i in range(-r, r + 1) for j in range(-r, r + 1) if i or j); return z - t / ((2 * r + 1) ** 2 - 1)
F = pic(LOCK_OURS); print(" imitation file", F.shape)
k = 3; F = F[F.shape[0] - 750:, (F.shape[1] - 750) // 2:][:750, :750][1::k, 1::k]; print(" imitation against the video", round(cor(F.reshape(-1, 3)[shown.ravel()].ravel(), flat[shown.ravel()].ravel()), 3))
turn = lambda a, q=1: np.rot90(a, q)
for name, P in (("copy of 2022", C), ("imitation", F)):
    for cn, d in (("red-green", P[..., 0] - P[..., 1]), ("green-blue", P[..., 1] - P[..., 2])):
        for how, z in (("as it is", d), ("less its surroundings", bare(d))):
            A = lost & turn(lost); B = ~lost & ~turn(lost); E = lost | turn(lost); q = turn(z)
            mv = [cor(z[m], np.roll(q, (i, j), (0, 1))[m]) for i in range(-10, 11) for j in range(-10, 11) if i or j for m in [lost | np.roll(turn(lost), (i, j), (0, 1))]]
            print("  %-13s %-10s %-22s both shown %.3f | both lost %.3f (%d) | at least one lost %.3f (%d) | highest of 440 other moves %.3f, spread %.3f | half turn %.3f" % (name, cn, how, cor(z[B], q[B]), cor(z[A], q[A]), A.sum(), cor(z[E], q[E]), E.sum(), max(mv), np.std(mv), cor(z[lost | turn(lost, 2)], turn(z, 2)[lost | turn(lost, 2)])))

print("BRILL")
Y = pic(BRILL_2022) @ np.array([.299, .587, .114])
K = pic(BRILL_OURS)[-1000:] @ np.array([.299, .587, .114])
def list_(Y, ax, a, b): d = np.abs(np.diff(Y, axis=ax)) > 12; return d[a:b].mean(0) if ax else d.mean(1)[a:b if b < 1000 else 999]
def wave(v, per, first=0):   # strength (about 1 by chance) and place, as a share of the period
    v = v - np.convolve(np.pad(v, 15, "reflect"), np.ones(31) / 31, "valid"); z = (v / v.std() * np.exp(-2j * np.pi * (np.arange(len(v)) + first) / per)).sum() / len(v) ** .5; return abs(z), np.degrees(np.angle(z)) % 360
ps = np.arange(3, 8, .001)
for ax, per, w in ((1, 4.411, "columns"), (0, 4.419, "rows")):
    low = list_(Y, ax, 160, 1000); st = np.array([wave(low, p, 0 if ax else 160)[0] for p in ps]); ok = np.abs(ps - 8) > 1e9; near = np.abs(ps - per) < .05
    print("  %s: strongest period between 3 and 8 in the lower part %.3f (%.1f); highest farther than 0.05 away %.1f" % (w, ps[st.argmax()], st.max(), st[~near].max()))
    for name, Q in (("copy of 2022", Y), ("imitation", K)):
        a, b = wave(list_(Q, ax, 0, 160), per), wave(list_(Q, ax, 160, 1000), per, 0 if ax else 160); print("    %-13s rows 0-159: strength %.1f, place %.0f | rows 160-999: %.1f, %.0f | apart %.0f degrees" % (name, *a, *b, abs((a[1] - b[1] + 180) % 360 - 180)))
    ref = wave(list_(Y, ax, 0, 160), per)[1]
    if ax: g = [wave(list_(Y[:, x:x + 250], 1, y, y + 140), per, x)[1] for y in range(160, 1000, 140) for x in range(0, 1000, 250)]
    else: g = [wave(list_(Y[:, x:x + 250], 0, y, y + 140), per, y)[1] for y in range(160, 1000, 140) for x in range(0, 1000, 250)]
    off = [abs((p - ref + 180) % 360 - 180) for p in g]; print("    24 tiles of 140 x 250: largest distance from the place in rows 0-159 %.0f degrees, within 60: %d" % (max(off), sum(o <= 60 for o in off)))
