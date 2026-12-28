"""Draws sound-to-text.png: a tenth of a second of FEND 12's sound, its ten heights, and the characters they stand for. After analysis/diagrams-words/text_wave.py, with larger letters.
nice python3 -B analysis/what-is-this-page/walk/sound_to_text.py > analysis/what-is-this-page/walk/sound_to_text.txt      (from the project's top folder)
The dots are the heights as they stand on the wave. The numbers are those of the poem's page (column FEND 12 of analysis/poem-page/characters.tsv), where the smear that saving left between neighbours is undone."""
import subprocess, sys; sys.path[:0] = ["analysis/shorter-pages", "analysis/sound-files"]
from kit import *; from textread import values
W = "archive-org/unfavorablesemicircle_201912/youtube2/FEND 12-aHdHjDQxbOo.webm"; PH, B0, T0 = .983, 28318, 280      # B0: the first of ten characters, three before the m (analysis/poem/letters.tsv)
v, _ = values(W, 0, 100, ph=PH); off = float(np.median(v)) - 32; raw = v[B0:B0 + 10] - off
R = {int(r[4]): float(r[5]) for r in (l.split("\t") for l in open("analysis/poem-page/characters.tsv", encoding="utf-8").read().split("\n")[1:] if l.strip())}
read = [round(R[B0 + i]) if B0 + i in R else 32 for i in range(10)]
print("from %.2f s" % (B0 / 100), "| heights on the wave, less %.1f so that a blank is 32:" % off, np.round(raw, 1).tolist(), "| after the correction of the poem's page:", [R.get(B0 + i, 32) for i in range(10)], "|", "".join(map(chr, read)))
w = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", W, "-t", str(T0 + 6), "-af", "pan=mono|c0=c0", "-ar", "48000", "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, np.float32).astype(float)[T0 * 48000:] * 128 + 128 - off
pos = (np.arange(len(w)) / 48000 + T0) * 100 - PH - B0; q = (pos > -.5) & (pos < 9.5)
im, d = sheet(860); u = 98; X = lambda i: 10 + (i + .5) * u; Y = lambda n: 480 - (n - 10) / 125 * 370
words(d, 10, 48, "1  A tenth of a second of the sound", ORANGE, 40); d.rectangle([10, 80, 990, 500], fill="#17171a")
d.line([(X(a), Y(b)) for a, b in zip(pos[q], w[q])], fill=BLUE, width=6, joint="curve")
for i in range(10): d.ellipse([X(i) - 12, Y(raw[i]) - 12, X(i) + 12, Y(raw[i]) + 12], fill=ORANGE if read[i] != 32 else DIM)
words(d, 10, 560, "2  The height at each dot, corrected", ORANGE, 40); words(d, 10, 710, "3  The character with that number", ORANGE, 40)
for i in range(10):
    ink = read[i] != 32; d.text((X(i), 610), str(read[i]), font=font(40), fill=INK if ink else DIM, anchor="mm"); d.text((X(i), 780), chr(read[i]) if ink else "blank", font=font(76 if ink else 32), fill=INK if ink else DIM, anchor="mm")
im.save("analysis/what-is-this-page/walk/sound-to-text.png", optimize=True)
