"""Draws one CAB clip as eight bits and a letter (clip-bits.png). Run from the project folder:
nice python3 -B analysis/diagrams-words/clip_bits.py
Needs the archived clip CAB 0. The loudness is that of the 6.5 to 10 kHz band, as in analysis/cab-mul/2_sounds.py, and so is the fit of eight equal slots."""
import csv, glob, sys; sys.path.insert(0, "analysis/diagrams-words")
from style import *
NUM = 0; row = next(r for r in csv.DictReader(open("transcripts/twitter/cab-values.csv")) if r["number"] == str(NUM)); p = glob.glob(f"archive-org/unfavorable-semicircle-archive/extracted/*/Twitter/CAB series/♐CAB {NUM} - *.mp4")[0]
r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-ar", "44100", "-ac", "2", "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout; x = np.frombuffer(r, np.float32).reshape(-1, 2)[:, 0].astype(float)
q = 441; m = len(x) // q; x = x[:m * q]; F = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / 44100); b = np.fft.irfft(F * ((fr > 6500) & (fr < 10000)), len(x)).reshape(m, q); lev = 20 * np.log10(np.sqrt((b ** 2).mean(1)) + 1e-4)
bits = [int(c) for c in row["bits"]]; e = np.maximum(np.pad(lev, 60, constant_values=lev.min()), np.percentile(lev, 98) - 30); best = min((sum(((e[t + w * i:t + w * (i + 1)] - lv[b]) ** 2).sum() for i, b in enumerate(bits)) + ((e[:t] - lv[0]) ** 2).sum() + ((e[t + 8 * w:] - lv[0]) ** 2).sum(), t - 60, w) for w in range(46, 57) for t in range(0, len(e) - 8 * w) for lv in [(e[e < e.mean()].mean(), e[e >= e.mean()].mean())])
_, t0, w = best; slot = [np.median(lev[max(t0 + w * i, 0) + 6:t0 + w * (i + 1) - 6]) for i in range(8)]; print(row, "clip %.2f s" % (m / 100), "slots start %.2f s, %.2f s each" % (t0 / 100, w / 100), "middle level in each, dB", np.round(slot, 1).tolist())
n = int(row["bits"], 2); assert chr(n) == row["letter"] and min(s for s, b in zip(slot, bits) if b) > max(s for s, b in zip(slot, bits) if not b)
f, a = canvas(9.6); X = lambda t: 20 + (t - t0) / (8 * w) * 960; a.text(20, 34, f"The sound of CAB {NUM}, cut into eight equal parts", va="center", fontsize=27)
for i, b in enumerate(bits): box(a, X(t0 + w * i) + 2, 70, 116, 250, "#33201a" if b else "#17171b")
amp = np.abs(x.reshape(m, q)).max(1); k = np.arange(m); s = (k >= t0) & (k < t0 + 8 * w); g = np.sqrt((b_ := np.fft.irfft(F * (fr > 3000), len(x)).reshape(m, q)) ** 2).max(1); h = g / g.max() * 118
a.vlines(X(k[s]) + 1, 195 - h[s], 195 + h[s], color=INK, lw=1.6)
for i, b in enumerate(bits):
    c = 20 + 120 * (i + .5); a.text(c, 350, "static" if b else "quiet", ha="center", va="center", fontsize=23, color=ORANGE if b else DIM); a.text(c, 412, str(b), ha="center", va="center", fontsize=44, color=ORANGE if b else INK); a.text(c, 530, str(2 ** (7 - i)), ha="center", va="center", fontsize=28, color=ORANGE if b else "#77777c")
a.text(20, 480, "What each place is worth", va="center", fontsize=23, color=DIM); a.text(20, 624, "Add up the places that have static", va="center", fontsize=27)
a.text(20, 700, " + ".join(str(2 ** (7 - i)) for i, b in enumerate(bits) if b) + f"  =  {n}", va="center", fontsize=40); a.text(20, 768, f"In computer text, {n} is the letter {chr(n)}", va="center", fontsize=27)
N = [r for r in csv.DictReader(open("transcripts/twitter/cab-values.csv")) if int(r["number"]) < 12]; print([(r["number"], r["letter"]) for r in N])
a.text(20, 844, "The first ten clips held", va="center", fontsize=23, color=DIM)
for i, r_ in enumerate(N[:10]): a.text(20 + 96 * (i + .5), 902, r_["letter"], ha="center", va="center", fontsize=38, color=INK)
save(f, "clip-bits.png")
