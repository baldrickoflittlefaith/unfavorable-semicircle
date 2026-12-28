"""Draws caught.png: how many sounds with a known answer each search found. The numbers are copied from the entries of the test logs named beside them, not measured here. Run from the project folder:
  nice python3 -B analysis/soundtracks-page/caught.py"""
import sys; sys.path.insert(0, "analysis/diagrams-sound")
from look import *
L = [("By tones, uncompressed files", 18, 50), ("By tones, compressed files", 0, 30),      # test-log-files: Which other soundtracks are computer files?
     ("By steady clock, stepped", 39, 40),                                                  # Which other soundtracks are files played slowly?
     ("By steady rate, stepped", 48, 48), ("By steady rate, smooth", 1, 16),                # Which soundtracks play values at a steady rate?
     ("By texts, as in LOCUS", 58, 60), ("Opened as VOX, overloaded", 48, 48),               # ... hide files, read as LOCUS is read? ... opened as VOX ...?
     ("Known repeats in HARVEST", 544, 630), ("Copies at other speeds", 21, 21)]             # test-log-soundtracks: Which soundtracks play a passage again? Which soundtracks share a recording at another speed?
plt.rcParams.update({"font.size": 25, "font.family": ["Noto Sans", "DejaVu Sans"]}); fig, a = plt.subplots(figsize=(10, 7.4), layout="constrained")
for i, (t, k, n) in enumerate(L): a.barh(i, 1, .62, color="#2b2b2f"); a.barh(i, k / n, .62, color=BLUE); a.text(1.03, i, f"{k} of {n}", va="center", color=INK)
a.set_yticks(range(len(L)), [t for t, _, _ in L], color=INK); a.set_xticks([]); a.invert_yaxis(); a.set_xlim(0, 1.52); a.tick_params(length=0); [s.set_visible(False) for s in a.spines.values()]
fig.savefig("analysis/soundtracks-page/caught.png", dpi=100)
