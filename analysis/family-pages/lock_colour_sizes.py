"""All five sizes of the icon in colour, by the method of lock_colour_icon.py: nothing is learned from the real icon. Places are those of a Windows icon file read backwards,
calculated from the start of the 256-pixel copy alone. The scores compare red less blue with the real icon, shrunk, at the calculated place and at every place up to 40 pixels to
either side (a move of whole pixels) but more than 2 away. Luck: the same for the icon turned upside down.
  nice PYTHON -B analysis/family-pages/lock_colour_sizes.py LOCK.f32 > analysis/family-pages/lock_colour_sizes.txt"""
import sys; sys.path.insert(0, "analysis/diagrams-sound")
from look import *; from PIL import Image
S = np.memmap(sys.argv[1], "<f4", "r").reshape(-1, 2); I = Image.open("sources/community-wiki/docs/hearthstone-heroes-warcraft-2015-04-27.png").convert("RGB")
def colours(s, q): Q = np.asarray(S[s:s + q * q * 128, 0], float).reshape(q, q, 4, 32).mean(3); return (Q[..., 1:] - Q[..., :1])[:, ::-1]
rb = lambda d: d[..., 0] - d[..., 2]
def cor(a, b): m = np.percentile(abs(a), 95); return float(np.corrcoef(a.clip(-m, m).ravel(), b.ravel())[0, 1])
t = int(round(1.22 * 48000)) - 80; f = plt.figure(figsize=(20, 10.6)); g = f.add_gridspec(2, 5, width_ratios=(256, 192, 128, 96, 64), height_ratios=(1, 6.5), hspace=.26, wspace=.05, left=.02, right=.98, top=.92, bottom=.01)
b = f.add_subplot(g[0, :]); b.set_xlim(0, 362); b.set_ylim(0, 1); b.set_yticks([]); [b.spines[q].set_visible(False) for q in ("top", "left", "right")]; b.set_xticks(range(0, 361, 60), [f"{m}:00" for m in range(7)]); b.set_title("Calculated places in the left channel, minutes and seconds", loc="left", fontsize=27)
for i, (q, nx) in enumerate(zip((256, 192, 128, 96, 64), (192, 128, 96, 64, 0))):
    im = np.asarray(I.resize((q, q), Image.LANCZOS)).astype(float); c = colours(t, q); sc = {j: cor(rb(colours(t + j * 128, q)), rb(im)) for j in range(-40, 41)}; up = max(abs(cor(rb(colours(t + j * 128, q)), rb(im[::-1]))) for j in range(-40, 41)); far = max(abs(v) for j, v in sc.items() if abs(j) > 2)
    half = [round(cor(rb(c[k * q // 4:(k + 1) * q // 4]), rb(im[k * q // 4:(k + 1) * q // 4])), 2) for k in range(4)]; print(f"{q} pixels, from {t / 48000:.2f} s: {sc[0]:.3f} at the calculated place (best {max(sc, key=sc.get):+d} pixels, {max(sc.values()):.3f}); best over 2 pixels away {far:.3f}; icon upside down {up:.3f}; by quarters from the top {half}")
    b.axvspan(t / 48000, (t + q * q * 128) / 48000, .08, .92, color=BLUE); b.text((t + q * q * 64) / 48000, .5, q, ha="center", va="center", color=BG, fontsize=24, weight="bold")
    lo, hi = np.percentile(c, (4, 96)); a = f.add_subplot(g[1, i]); a.imshow(((c - lo) / (hi - lo)).clip(0, 1), interpolation="nearest"); bare(a); a.set_anchor("N"); a.set_title(str(q), fontsize=27)
    t += q * q * 128 + (40 + nx * (-(-nx // 32) * 4)) * 32
f.savefig("analysis/family-pages/lock-five-sizes.png", dpi=70)
# the four corners of the 192-pixel copy, where its frame is round: are the colours level with the see-through byte, as four bytes of 0 would be?
t = int(round(1.22 * 48000)) - 80 + (256 * 256 * 4 + 40 + 192 * 24) * 32; q = 192; c = colours(t, q); print("192 pixels, median of colour less see-through byte: top corners (8 x 8)", [np.median(c[:8, s], (0, 1)).round(3).tolist() for s in (slice(0, 8), slice(-8, None))], "; rows 60 to 130 of the picture", np.median(c[60:130], (0, 1)).round(3).tolist(), "; real icon's top corners", [np.asarray(I.resize((q, q)))[:8, s].mean((0, 1)).round().tolist() for s in (slice(0, 8), slice(-8, None))])
