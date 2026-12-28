"""Does a guessed sentence fit the tiny outlined text in HARVEST or GOLDEN better than other sentences of the same length?
Renders the guess small, stretches it to the measured length, outlines it, and correlates column by column.
Usage: textfit.py COMPOSITES_DIR FONT..."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pic import *
from PIL import ImageDraw, ImageFont
rng = np.random.default_rng(1)


def outline(text, font, width, height, thr, sub):
    f = ImageFont.truetype(font, 40); x0, x1 = 0, int(f.getlength(text))
    im = Image.new("L", (x1 - x0, 48), 0); ImageDraw.Draw(im).text((0, 0), text, 255, f)
    a0, d0 = f.getbbox("H")[1], f.getbbox("H")[3]
    im = im.crop((0, a0 - 4, im.width, d0 + 10)).resize((width, height), Image.BOX if sub else Image.NEAREST)
    a = np.asarray(im) / 255 > thr
    p = np.pad(a, 1); n = p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]
    return (n & ~a).astype(np.float32), a.astype(np.float32)


def best(obs, text, fonts, cyc):
    out = (-1,)
    W = obs.shape[1]
    for font in fonts:
        for h in (6, 7, 8):
            for thr in (.25, .4, .55):
                for im in outline(text, font, W, h, thr, True):
                    for dy in range(obs.shape[0] - h + 1) if h <= obs.shape[0] else [0]:
                        t = np.zeros_like(obs); hh = min(h, obs.shape[0]); t[dy:dy + hh] = im[:hh]
                        t = t - t.mean(1, keepdims=True); o = obs - obs.mean(1, keepdims=True)
                        s = np.sqrt((t ** 2).sum() * (o ** 2).sum()) + 1e-9
                        if cyc: c = max((np.roll(t, k, 1) * o).sum() / s for k in range(W))
                        else: c = max((np.roll(t, k, 1) * o).sum() / s for k in range(-4, 5))
                        out = max(out, (c, os.path.basename(font), h, thr))
    return out


if __name__ == "__main__":
    O, fonts = sys.argv[1], sys.argv[2:]
    words = open("/usr/share/dict/words").read().split() if os.path.exists("/usr/share/dict/words") else "about other which their there first would these click price state email world music after video where books links years order items group under games could great hotel store terms right local using phone forum based black check index being women today south pages found house photo power while three total place think north posts media water since guide board white small times sites level hours image title shall class still money every visit tools reply value press learn print stock point sales large table start model human movie march going study staff again never users topic below party login legal quote story young field paper girls night issue range court audio light write offer given files event needs might month major areas space cards child enter share added radio until color track least trade david green close drive short means daily beach costs style front parts early miles sound works rules final adult thing cheap third gifts cover often watch deals words heart error clear makes taken known cases quick whole later basic shows along among death speed brand stuff doing loans shoes entry notes force river album views plans build types lines apply asked cross weeks lower union names leave woman cable score shown flash ideas allow homes super asian cause focus rooms voice comes brown forms glass happy smith thank prior sport ready round built blood earth basis award extra rates quite horse stars lists owner takes bring input agent valid grand trial units wrote ships metal funds guest seems trust multi grade panel floor match plant cell of is to in it on as at be by we or an if so up no my he do go".split()
    by = {}
    for w in words:
        if w.isalpha(): by.setdefault(len(w), []).append(w.lower())
    def control(s): return " ".join("".join(rng.permutation(list("etaoinshrdlucmwy"))[:len(w)]) if len(w) not in by else str(rng.choice(by[len(w)])) for w in s.split())
    h = load([O + "/harvest.rgb"]).reshape(700, 750, 3)[288:298, 405:745].max(-1) > 40
    say = "Art is a diverse range of human activities in creating visual, auditory or performing artifacts – artworks, expressing the author's"
    g = load([O + "/golden.rgb"]).reshape(769, 769, 3)[362:370, 384:]; b = (g.max(-1) > 15) & ~((g[..., 0] > 100) & (g[..., 1] < 20))
    m = b[:, :357].reshape(8, 7, 51).mean(1).astype(np.float32)
    for name, obs, s, up, cyc, N in (("HARVEST", h.astype(np.float32), say, False, False, 60), ("GOLDEN", m, "THERE IS ALWAYS MORE ", True, True, 150)):
        t = best(obs, s, fonts, cyc); print(name, t); t = t[0]; c = []
        for _ in range(N):
            q = control(s); q = q.upper() + " " if up else q[:1].upper() + q[1:]; c.append(best(obs, q, fonts, cyc)[0])
        c = np.array(c); print(name, "guess %.3f" % t, "controls mean %.3f sd %.3f max %.3f" % (c.mean(), c.std(), c.max()), "beaten by", (c >= t).sum(), "of", N)
