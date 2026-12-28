"""Draw a centred and an off-centre sound wave side by side, from two of the videos.

Run from the project folder: python3 -B analysis/dc-offset-page/draw.py     (needs numpy, matplotlib and ffmpeg)
Writes waves.png and waves.txt next to this script.
"""
import subprocess
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).parent
RATE = 8000
VOICE = "analysis/voice-page/full-reading.mp3"
FEND = "archive-org/unfavorablesemicircle_201912/youtube2/FEND 10-hHguVHMWpGo.webm"


def sound(path, start, seconds):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(start), "-t", str(seconds), "-i", path, "-ac", "1", "-ar", str(RATE), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)


def level(c):
    """Where a character lies when its number, 0 to 255, is played as sound."""
    return (ord(c) - 128) / 128


voice, fend, page = sound(VOICE, 0, 8), sound(FEND, 20, 8), sound(FEND, 0, 87)
lines = [f"voice, first 8 s: average {voice.mean():+.4f}, lowest {voice.min():+.3f}, highest {voice.max():+.3f}",
         f"FEND 10, 0 to 87 s: average {page.mean():+.4f}, middle value {np.median(page):+.4f}",
         f"FEND 10, 20 to 28 s: lowest {fend.min():+.3f}, highest {fend.max():+.3f}"]
lines += [f"level of {n!r}: {level(n):+.4f}" for n in " ,09AZaz"] + [f"level of a line break: {level(chr(10)):+.4f}"]
(HERE / "waves.txt").write_text("\n".join(lines) + "\n")
print("\n".join(lines))

plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})
fig, ax = plt.subplots(2, 1, figsize=(9, 6), sharey=True, constrained_layout=True)
for a, x, title in ((ax[0], voice, "Centered: the voice, A to D"), (ax[1], fend, "Off-center: FEND 10, 20 to 28 seconds")):
    a.plot(np.arange(len(x)) / RATE, x, lw=.5, color="#2a6f97")
    a.axhline(0, color="#b5542b", lw=1)
    a.set(title=title, ylim=(-1, 1), xlim=(0, 8), ylabel="Height of the wave")
    a.text(8.05, 0, "middle", color="#b5542b", va="center")
ax[1].axhline(level(" "), color="#777", lw=.8, ls="--")
ax[1].text(8.05, level(" "), "a space", color="#555", va="center")
ax[1].set_xlabel("Seconds")
fig.savefig(HERE / "waves.png", dpi=130, facecolor="white")
