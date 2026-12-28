"""Does the icon go on below 64 pixels? Windows icons usually hold 48, 32, 24 and 16 too. Marks, before running: each next size is tried at the place the icon layout gives after the last
size found (header 40 bytes, mask with rows padded to 4 bytes); found if red less blue scores highest at that very place among all places within 40 pixels, and beats every
other size tried there (56, 48, 40, 32, 24, 20, 16) and the icon upside down.
  nice PYTHON -B analysis/family-pages/lock_small_sizes.py LOCK.f32 > analysis/family-pages/lock_small_sizes.txt"""
import sys; sys.path.insert(0, "analysis/diagrams-sound")
from look import *; from PIL import Image
S = np.memmap(sys.argv[1], "<f4", "r").reshape(-1, 2); I = Image.open("sources/community-wiki/docs/hearthstone-heroes-warcraft-2015-04-27.png").convert("RGB")
def colours(s, q): Q = np.asarray(S[s:s + q * q * 128, 0], float).reshape(q, q, 4, 32).mean(3); return (Q[..., 1:] - Q[..., :1])[:, ::-1]
rb = lambda d: d[..., 0] - d[..., 2]
def cor(a, b): m = np.percentile(abs(a), 95); return float(np.corrcoef(a.clip(-m, m).ravel(), b.ravel())[0, 1])
t = int(round(1.22 * 48000)) - 80; got = []
for q, nx in zip((256, 192, 128, 96, 64), (192, 128, 96, 64, 0)): t += q * q * 128 + ((40 + nx * (-(-nx // 32) * 4)) * 32 if nx else 0)
while True:
    best = []
    for q in (56, 48, 40, 32, 24, 20, 16):
        s = t + (40 + q * (-(-q // 32) * 4)) * 32; im = np.asarray(I.resize((q, q), Image.LANCZOS)).astype(float); sc = {j: cor(rb(colours(s + j * 128, q)), rb(im)) for j in range(-40, 41)}; up = max(abs(cor(rb(colours(s + j * 128, q)), rb(im[::-1]))) for j in range(-40, 41)); k = max(sc, key=sc.get); best.append((sc[0], q, s, k, sc[k], up)); print(f"after {t / 48000:.2f} s, {q} pixels at {s / 48000:.2f} s: {sc[0]:.3f} there; best {sc[k]:.3f} at {k:+d} pixels; best over 2 pixels away {max(v for j, v in sc.items() if abs(j) > 2):.3f}; upside down {up:.3f}")
    v, q, s, k, top, up = max(best)
    if k or v < up or v < .3: print("no further size found"); break
    print("  FOUND", q); got.append((q, s)); t = s + q * q * 128
if got:
    f, ax = plt.subplots(1, len(got), figsize=(5 * len(got), 5.6), squeeze=False)
    for a, (q, s) in zip(ax[0], got): c = colours(s, q); lo, hi = np.percentile(c, (4, 96)); a.imshow(((c - lo) / (hi - lo)).clip(0, 1), interpolation="nearest"); bare(a); a.set_title(f"{q} pixels", fontsize=27)
    f.savefig("analysis/family-pages/lock-small-sizes.png", dpi=70)
