"""GOLDEN's tiny text, 2022 picture. Ink = green in the 2022 picture minus green in the video, three rows, folded every 51 pixels.
Each phrase is drawn in many fonts and sizes, shrunk to 51 pixels, and slid round; best correlation counts. Run with python3 -I."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0] or ".")
from common import *
import re
from PIL import ImageDraw, ImageFont
rng = np.random.default_rng(7)
A = np.asarray(Image.open(DOCS + "/june_22_GOLDEN_version.png").convert("RGB")).astype(float); V = load([ONE + "/golden.rgb"]).reshape(769, 769, 3)
D = (A - V)[364:367, 384:384 + 336, 1].clip(0); RAW = D[:, 2:]
def fold(d, p): n = d.shape[1] // p; return d[:, :n * p].reshape(3, n, p)
M = fold(D, 51).mean(1)
F = fonts(("DejaVuSans.ttf", "DejaVuSans-Bold.ttf", "DejaVuSansMono.ttf", "LiberationSans-Regular.ttf", "LiberationSans-Bold.ttf",
     "LiberationSerif-Regular.ttf", "LiberationMono-Regular.ttf", "DejaVuSansCondensed.ttf", "DejaVuSerif.ttf"))
FT = {p: ImageFont.truetype(p, 48) for p in F}


def tmpl(text, p):
    """Templates (k, 3, 51): cap heights 3 to 4.5 rows and several drops; three part-pixel slides."""
    f = FT[p]; w = max(8, round(f.getlength(text + " "))); im = Image.new("L", (w, 80), 0); ImageDraw.Draw(im).text((0, 8), text + " ", 255, f); t, b = f.getbbox("H")[1] + 8, f.getbbox("H")[3] + 8; out = []
    a = np.asarray(im)
    for sl in (0, 1 / 3, 2 / 3):
        i2 = Image.fromarray(np.roll(a, round(sl * w / 51), 1))
        for cap in (3, 3.5, 4, 5):
            px = (b - t) / cap
            for d in (0, .5, 1) if cap > 3 else (0,):
                if d > cap - 3: continue
                out.append(np.asarray(i2.resize((51, 3), Image.BOX, box=(0, t + d * px, w, min(80, t + (d + 3) * px)))))
    return np.array(out, float)


N = lambda z: (z - z.mean((-1, -2), keepdims=True))
m = N(M); mf = np.fft.fft(m, axis=-1).conj(); mn = np.sqrt((m ** 2).sum())


def fit(text, full=False):
    best = (-1,)
    for p in F:
        T = N(tmpl(text, p)); c = np.fft.ifft((np.fft.fft(T, axis=-1) * mf), axis=-1).real.sum(1) / (np.sqrt((T ** 2).sum((1, 2)))[:, None] * mn + 1e-9)
        i = np.unravel_index(c.argmax(), c.shape); best = max(best, (float(c[i]), os.path.basename(p), int(i[0]), int(i[1])))
    return best


if __name__ == "__main__":
    print("folded repeats", D.shape[1] / 51, "how alike two repeats are, by shift:", {q: round(float(np.corrcoef(D[:, q:].ravel(), D[:, :-q].ravel())[0, 1]), 2) for q in (49, 50, 51, 52, 53, 102, 153, 204, 255)})
    for r in M.round().astype(int): print(" ".join("%2d" % v for v in r))
    W = re.findall(r"[a-z]{2,9}", " ".join(open(p, errors="ignore").read().lower() for p in sorted(glob.glob(DOCS + "/*.md"))))
    raw = open(OUT + "/results/golden-phrases.tsv", "w"); raw.write("group\tphrase\tscore\n")
    by = {}
    for w in sorted({w.lower() for w in W if w.isalpha() and w.isascii()}): by.setdefault(len(w), []).append(w)
    G = "THERE IS ALWAYS MORE"; pat = [5, 2, 6, 4]
    for v in (G, G.lower(), G.capitalize()): print(v, fit(v))
    def rnd(p): return " ".join(rng.choice(by[k]) for k in p).upper()
    def rnd20():
        while True:
            p = [int(k) for k in rng.integers(1, 9, 5)]
            for n in range(2, 6):
                if sum(p[:n]) + n - 1 == 20: return rnd([max(2, k) for k in p[:n]]) if min(p[:n]) > 1 else rnd(pat)
    g = fit(G)[0]; raw.write(f"guess\t{G}\t{g:.4f}\n")
    for nm, S in (("same word lengths", [rnd(pat) for _ in range(500)]), ("20 letters, any word lengths", [rnd20() for _ in range(500)]), ("same words, other orders", [" ".join(np.array(G.split())[list(o)]) for o in ([0, 1, 3, 2], [0, 2, 1, 3], [0, 3, 2, 1], [1, 0, 2, 3], [3, 1, 2, 0], [2, 1, 0, 3], [0, 2, 3, 1])]), ("one word changed", ["THERE IS ALWAYS " + w.upper() for w in rng.choice(by[4], 60)] + ["THERE IS " + w.upper() + " MORE" for w in rng.choice(by[6], 60)] + [w.upper() + " IS ALWAYS MORE" for w in rng.choice(by[5], 60)])):
        c = sorted(((fit(s)[0], s) for s in S), reverse=True); v = np.array([a for a, _ in c]); raw.writelines(f"{nm}\t{s}\t{a:.4f}\n" for a, s in c); print(f"{nm}: {len(S)} phrases, mean {v.mean():.3f} sd {v.std():.3f}, better than the guess ({g:.3f}): {(v >= g).sum()}; best", [(round(a, 3), s) for a, s in c[:4]], flush=True)
