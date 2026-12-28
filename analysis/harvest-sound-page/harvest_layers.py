"""Finds two known sounds in HARVEST's soundtrack: REDLOC, slowed 2.0503 times, and a slowed copy of one of its own recordings.

    python3 harvest_layers.py HARVEST.webm REDLOC.webm

Needs Python 3, numpy (pip install numpy) and ffmpeg. The videos: python3 get_files.py files.tsv HARVEST --archive 2019, and the same with
REDLOC. Needs about 300 MB of memory. Likeness: 1 = identical waves, 0 = unrelated.
ASSUMED, found earlier by this project: the second at which each recording begins, the two speeds, and the times of the plays used."""
import subprocess, sys
import numpy as np

RATE = 2205                                       # samples a second after reading; enough for the pitches compared, 40 to 950 Hz


def read(video, speed=1.0, start=0.0, seconds=None):
    """The sound of a video, played `speed` times as fast. 44,100 values a second are read as speed x 44,100, as a fast tape would."""
    cut = ["-ss", str(start)] + (["-t", str(seconds)] if seconds else [])
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", *cut, "-i", video, "-vn", "-ac", "1", "-af", f"asetrate={round(44100 * speed)},aresample={RATE}",
                          "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(raw, "<f4").astype(float)


def even(x):
    """Gives every pitch from 40 to 950 Hz the same strength, so that a few loud tones do not decide the result."""
    n = 1 << int(np.ceil(np.log2(len(x)))); X = np.fft.rfft(x, n); f = np.arange(len(X)) * RATE / n; h = max(2, int(5 * n / RATE))
    total = np.cumsum(np.r_[0, np.abs(X) ** 2]); i = np.arange(len(X)); a, b = np.maximum(i - h, 0), np.minimum(i + h, len(X))
    X /= np.sqrt((total[b] - total[a]) / (b - a)) + 1e-9; X[(f < 40) | (f > 950)] = 0
    return np.fft.irfft(X, n)[:len(x)]


def best(whole, piece):
    """Slides the piece along the whole. Returns the second at which it fits best, and the likeness there (below 0: upside down)."""
    n = 1 << int(np.ceil(np.log2(len(whole) + len(piece)))); power = np.cumsum(np.r_[0, whole ** 2]); m = len(piece)
    size = np.sqrt(np.maximum(power[m:] - power[:-m], power[-1] / len(whole) * m * 1e-3)) * np.linalg.norm(piece)
    c = np.fft.irfft(np.fft.rfft(whole, n) * np.fft.rfft(piece, n).conj(), n)[:len(size)] / size; k = np.abs(c).argmax()
    return k / RATE, c[k]


def test(name, whole, play, length, near):
    """Cuts the play into pieces and counts those that point to one and the same beginning."""
    whole = even(whole); found, back = [], 0
    for a in range(0, int(len(play) / RATE) - length + 1, length):
        p = even(play[a * RATE:(a + length) * RATE]); at, like = best(whole, p); found.append((at - a, like)); back = max(back, abs(best(whole, p[::-1])[1]))
    begin, like = np.array(found).T; votes = [(np.abs(begin - b) < near).sum() for b in begin]; b = begin[int(np.argmax(votes))]; on = np.abs(begin - b) < near
    print(f"   {name}: {on.sum()} of {len(found)} pieces at one place, middle likeness {np.median(like[on]):+.2f}; pieces played backwards {back:.2f} at most")


if len(sys.argv) < 3: sys.exit(__doc__)
harvest, redloc = sys.argv[1:3]
print("1. HARVEST from 1:59:38, 540 seconds in pieces of 20, searched for in REDLOC")
play = read(harvest, start=7178.113, seconds=540)
for slower in (2.0503, 2.00, 2.04, 2.06): test(f"REDLOC slowed {slower:.4f} times", read(redloc, 1 / slower), play, 20, .1)
print("2. HARVEST from 2:52:49, 170 seconds in pieces of 10, searched for in the whole of HARVEST played faster")
play = read(harvest, start=10368.906, seconds=170)
for faster in (70.56, 70.2, 72.0): test(f"HARVEST {faster:.2f} times as fast", read(harvest, faster), play, 10, .01)
