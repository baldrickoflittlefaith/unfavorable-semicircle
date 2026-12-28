"""Draws four letters of the poem as the sound wave of FEND 12 (text-wave.png). Run from the project folder:
nice python3 -B analysis/diagrams-words/text_wave.py
Needs the archived video. 100 characters a second; the letter places are byte_in_fend12 in analysis/poem/letters.tsv."""
import sys; sys.path[:0] = ["analysis/diagrams-words", "analysis/sound-files"]
from style import *
from textread import values
R = [l.split("\t") for l in open("analysis/poem/letters.tsv", encoding="utf-8").read().split("\n")[1:] if l.strip()]
s = "".join(r[5] if len(r[5]) == 1 else "|" for r in R); k = s.index("moon"); at = [int(r[6]) for r in R[k:k + 4]]; assert at == list(range(at[0], at[0] + 4)), at
PH, B0 = .983, at[0] - 3; T0 = 280; W = "archive-org/unfavorablesemicircle_201912/youtube2/FEND 12-aHdHjDQxbOo.webm"
r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", W, "-t", str(T0 + 6), "-af", "pan=mono|c0=c0", "-ar", "48000", "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout; w = np.frombuffer(r, np.float32).astype(float)[T0 * 48000:] * 128 + 128
t = np.arange(len(w)) / 48000 + T0; pos = t * 100 - PH - B0      # 0 is the first of ten characters
v, _ = values(W, 0, 100, ph=PH); got = v[B0:B0 + 10]; print("starts at %.2f s" % (B0 / 100), "heard", np.round(got, 1).tolist(), "blank level", round(float(np.median(v)), 1))
C = [" "] * 3 + list("moon") + [" "] * 3; f, a = canvas(10.6); u = 85; L = 126
a.text(20, 34, "Ten characters from the poem's page", va="center", fontsize=27)
for i, c in enumerate(C):
    x = L + i * u; ink = c != " "; box(a, x + 3, 66, u - 6, 74, "#1d1d21"); a.text(x + u / 2, 103, c if ink else "blank", ha="center", va="center", fontsize=38 if ink else 18, color=ORANGE if ink else DIM)
    a.text(x + u / 2, 172, str(ord(c)), ha="center", va="center", fontsize=27, color=INK if ink else DIM)
a.text(12, 172, "Number", va="center", fontsize=20, color=DIM)
a.text(20, 238, "The same tenth of a second of FEND 12's sound", va="center", fontsize=27)
Y = lambda n: 900 - n / 255 * 620; box(a, L, Y(255), u * 10, 620, "#131316"); box(a, L, Y(122), u * 10, Y(32) - Y(122), "#24303f")
a.plot([L, L + 10 * u], [Y(128)] * 2, color=INK, lw=3); a.text(L + 10, Y(128) - 24, "The middle, 128. Ordinary sounds swing around it", fontsize=22, va="center")
for n in (0, 255): a.text(L - 12, Y(n), str(n), ha="right", va="center", fontsize=23, color=DIM)
a.text(L - 12, Y(128), "128", ha="right", va="center", fontsize=23); a.text(L - 12, Y(32), "32", ha="right", va="center", fontsize=23, color=DIM); a.text(L - 12, Y(100), "100", ha="right", va="center", fontsize=23, color=DIM)
q = (pos > -.5) & (pos < 9.5); a.plot(L + (pos[q] + .5) * u, Y(w[q]), color=BLUE, lw=5)
for i in range(10): a.scatter(L + (i + .5) * u, Y(got[i]), s=150, color=ORANGE if C[i] != " " else DIM, edgecolor=BG, lw=2, zorder=4)
for i in range(3, 7): a.text(L + (i + .5) * u, Y(got[i]) + 42, f"{got[i]:.0f}", ha="center", va="center", fontsize=25, color=INK)
a.text(L + 10, Y(200), "Nothing up here", fontsize=22, va="center", color=DIM); a.text(L + 10, Y(12), "Shaded: from a blank, 32, to a small z, 122", fontsize=22, va="center", color=DIM)
for i, l in enumerate(("The text was stored with 3 added to every number, so m is", "112 and a blank 35. Saving the video then changed the", "heights by about 1 at most")): a.text(20, 948 + 33 * i, l, va="center", fontsize=22, color=DIM)
save(f, "text-wave.png")
