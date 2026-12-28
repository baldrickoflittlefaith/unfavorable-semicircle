"""Which BRILL videos N* BRILL holds, from its first place to its last. No video is opened.
  nice python3 -B analysis/family-pages/n_brill_5000.py > analysis/family-pages/n_brill_5000.txt      (from the project's top folder)
Color: the middle frame of each five-second place, by the rule of family_checks.py, against checks/brill/brill_colours.csv.
Character: analysis/speech/n_brill.txt, the characters heard in N* BRILL, against transcripts/retranscribed.csv."""
import csv, re
import numpy as np
N = np.fromfile("viewer/composites/one-offs/n-brill.rgb", np.uint8).reshape(-1, 3).astype(int)
colour = {int(r[0]): np.array(r[2:5], int) for r in csv.reader(open("checks/brill/brill_colours.csv")) if r[0].isdigit()}
said = {int(m[1]): {"ABC": "*"}.get(r["transcript"], r["transcript"]) for r in csv.DictReader(open("transcripts/retranscribed.csv")) if (m := re.fullmatch(r"♐\s*BRILL (\d+)", r["title"]))}
heard = open("analysis/speech/n_brill.txt").read().strip()
place = lambda k: min(int((k + .5) * 5 * len(N) / 25007), len(N) - 1)
held = [k for k in range(len(heard)) if k in colour]
print(len(N), "frames at 25 a second;", len(heard), "characters heard, for BRILL 0 to", len(heard) - 1)
off = np.array([abs(N[place(k)] - colour[k]).max() for k in held])
print("numbers held:", len(held), "; colors within 3 of 255 levels:", int((off <= 3).sum()), "; largest difference:", int(off.max()))
print("CONTROL, one place further on, within 3 levels:", sum(abs(N[place(k + 1)] - colour[k]).max() <= 3 for k in held[:-1]), "of", len(held) - 1)
print("characters that agree:", sum(heard[k] == said.get(k) for k in held), "of", len(held), "; CONTROL, one place further on:", sum(heard[k + 1] == said.get(k) for k in held[:-1]))
print("the last place, BRILL 5000: color", N[place(5000)].tolist(), "against", colour[5000].tolist(), "; the place before it", N[place(4999)].tolist(), "; heard", heard[5000], ", in the video", said[5000])
