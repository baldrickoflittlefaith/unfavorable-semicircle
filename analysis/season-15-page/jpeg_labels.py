"""Shows that the noise of the video 970558 of Unfavorable Semicircle is a JPEG picture played as sound. Written to be read.

    python3 jpeg_labels.py            downloads the video (70 KB)
    python3 jpeg_labels.py FILE.mp4   uses a copy already saved

Needs Python 3, numpy (pip install numpy) and ffmpeg. The video comes from the Internet Archive.

A JPEG that stores its picture in layers ("progressive") has a label before each layer. The JPEG standard fixes the bytes of the
label. Nothing about this picture is used, only the standard: the five last layers but one, in the order in which the usual
JPEG program (libjpeg) writes them, each with a table that has a single entry.
ASSUMED: one byte is one height, 44,100 a second, 0 lowest and 255 highest. The place in the noise is NOT assumed."""
import hashlib, os, shutil, socket, subprocess, sys, urllib.parse, urllib.request
import numpy as np

if "-h" in sys.argv or "--help" in sys.argv:
    sys.exit(print(__doc__))

socket.setdefaulttimeout(120)
if not shutil.which("ffmpeg"): sys.exit("This program needs ffmpeg, a free program that decodes videos: https://ffmpeg.org")
VIDEO = ("https://archive.org/download/unfavorable-semicircle-archive/Unfavorable%20Semicircle%20Archive.rar/" + urllib.parse.quote(
    "Unfavorable Semicircle Archive/First Youtube/original unnamed series/900000/\u2650970558-_Rv6XkYkos0.mp4", safe=""))
PRINT = "238e7e78c90c02ed8dbbccfd137b1c1c0c9301d2524f08d8222c7672c27ce166"


def video():
    name = sys.argv[1] if len(sys.argv) > 1 else "970558.mp4"
    if len(sys.argv) > 1 and not os.path.isfile(name): sys.exit(f"There is no file {name!r} in this folder. Without a file name the program downloads the video.")
    if not os.path.exists(name):
        try: urllib.request.urlretrieve(VIDEO, name + ".part")
        except OSError as error: sys.exit(f"The download failed: {error}\nThe video is at {VIDEO}\nIt can also be saved in this folder under the name {name}.")
        os.rename(name + ".part", name)
    if hashlib.sha256(open(name, "rb").read()).hexdigest() != PRINT: sys.exit(f"{name} is not the file expected.")
    return name


def label(kind, colour, first, last, bits):
    """FF C4: a table follows, 20 bytes long, with one entry. FF DA: a layer follows, 8 bytes of description."""
    return [0xFF, 0xC4, 0, 20, kind, 1] + [0] * 15 + [0] + [0xFF, 0xDA, 0, 8, 1, colour, kind & 15, first, last, bits] + [127, 127]


def as_sound(b):
    """The bytes as heights from -1 to 1, without the pitches above 15,600 Hz, most of which the coding of the video removes."""
    t = np.arange(-12, 13); low = np.sinc(.71 * t) * np.hamming(25); h = np.convolve((np.array(b, float) - 128) / 128, low / low.sum(), "same"); return h - h.mean()


def likeness(x, h):
    """1 identical, 0 unrelated, at every place of the noise."""
    X = np.lib.stride_tricks.sliding_window_view(x, len(h)); X = X - X.mean(1, keepdims=True)
    return X @ h / np.sqrt((X ** 2).sum(1) * (h @ h) + 1e-9)


raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", video(), "-t", "0.4", "-ac", "1", "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout
x = np.frombuffer(raw, "<f4").astype(float); loud = np.flatnonzero(abs(x) > .02); print(f"the noise lasts {(loud[-1] - loud[0]) / 44100:.2f} s, {loud[-1] - loud[0]} heights"); x = x[1600:loud[-1]]

five = label(0x10, 1, 1, 5, 2) + label(0x11, 3, 1, 63, 1) + label(0x11, 2, 1, 63, 1) + label(0x10, 1, 6, 63, 2) + label(0x10, 1, 1, 63, 0x21)
five += [0xFF, 0xDA, 0, 12, 3, 1, 0, 2, 0, 3, 0, 0, 0, 0x10]                      # the label of the one-bit layer: three colours, last bit only
r = likeness(x, as_sound(five)); k = int(r.argmax()); far = np.r_[r[:max(0, k - 200)], r[k + 200:]]
print(f"the labels, {len(five)} bytes, at {len(r)} places: best likeness {r[k]:.2f} at {k}; 34 bytes before and after {r[k - 34]:.2f} and {r[k + 34]:.2f}")
print(f"   more than 200 bytes away: at most {far.max():.2f}; half of all places are between -{np.median(abs(r)):.2f} and {np.median(abs(r)):.2f}")
rng = np.random.default_rng(1); print(f"   the same bytes in shuffled order, best of 20 orders, each at all places: {max(likeness(x, as_sound(rng.permutation(five))).max() for _ in range(20)):.2f}")

s = k + len(five); left = len(x) - s; print(f"after the labels {left} heights remain. One bit for each of 128 x 128 blocks in three colours takes {128 * 128 * 3 // 8} bytes")
bits = x[s:s + 6144] > 0                                                          # the highest bit of each byte: 1 is above the middle
print("likeness of a bit with the one N bytes later:", *[f"{n}: {(bits[n:] == bits[:-n]).mean():.0%}" for n in (45, 47, 48, 49, 51)])
print("the brightness of every eighth block, every fourth row (# is 1):")
for row in range(0, 128, 4): print("   " + "".join("##" if b else ". " for b in bits[row * 48:row * 48 + 48:3]))
