"""Shows that one short noise of Unfavorable Semicircle is a file of the game engine Unreal, played as sound.
Written to be read.

    python3 fire.py       downloads the video 917263 (70 KB) and Blueprint_Effect_Fire.uasset (8 KB)

Needs Python 3, numpy and ffmpeg. The video comes from the Internet Archive. The Unreal file comes from the
Software Heritage archive, which keeps public source code and gives out a file by its fingerprint (SHA-256),
so that it cannot be a different version. The file is only read as numbers.

ASSUMED: 5,000 numbers a second, left and right in turn. That is the limit seen in the noise, which has
almost nothing above 2,500 Hz. NOT assumed: where in the file the noise begins, where in the sound the file
begins, and how loud it was played.
"""
import hashlib
import os
import shutil
import socket
import subprocess
import sys
import urllib.parse
import urllib.request

import numpy as np

if "-h" in sys.argv or "--help" in sys.argv:
    sys.exit(print(__doc__))

socket.setdefaulttimeout(120)      # a download that is silent for this many seconds is given up
if not shutil.which("ffmpeg"):
    sys.exit("This program needs ffmpeg, a free program that decodes videos: https://ffmpeg.org")

PACKED = "https://archive.org/download/unfavorable-semicircle-archive/Unfavorable%20Semicircle%20Archive.rar/"
PATH = "Unfavorable Semicircle Archive/First Youtube/original unnamed series/900000/\u2650917263-4kixnzQ9wFQ.mp4"
VIDEO_PRINT = "483c8222d619159ae44a625383dc2252b4df097ced24229f51d9c4c3f1b831ca"
UNREAL_PRINT = "c99bd79d86e4469eb1f3a335fcb784b9b06267365a63e2343e86a242a4cef813"
UNREAL = f"https://archive.softwareheritage.org/api/1/content/sha256:{UNREAL_PRINT}/raw/"
NUMBERS_A_SECOND = 5000
SAMPLES_A_SECOND = 44100


def fetch(address, name):
    """Downloads one file. If that fails, the address is printed, so that the file can be saved by hand."""
    try:
        urllib.request.urlretrieve(address, name + ".part")
    except OSError as error:
        sys.exit(f"The download of {name} failed: {error}\nIts address is {address}\n"
                 f"Start the program again later, or save the file in this folder under the name {name}.")
    os.rename(name + ".part", name)


def download(address, name, sha256):
    if not os.path.exists(name):
        fetch(address, name)
    with open(name, "rb") as file:
        data = file.read()
    if hashlib.sha256(data).hexdigest() != sha256:
        sys.exit(f"{name} is not the file expected. Delete it and try again.")
    return data


def load_wave(video):
    """Step 1. The sound, left and right, without the pitches that 5,000 numbers a second cannot make."""
    raw = subprocess.run(
        ["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-t", "1.2", "-ac", "2",
         "-ar", str(SAMPLES_A_SECOND), "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout
    wave = np.frombuffer(raw, "<f4").reshape(-1, 2).astype(float)
    pitches = np.fft.rfft(wave, axis=0)
    too_high = np.fft.rfftfreq(len(wave), 1 / SAMPLES_A_SECOND) >= NUMBERS_A_SECOND / 2
    share = (abs(pitches[too_high]) ** 2).sum() / (abs(pitches) ** 2).sum()
    print(f"share of the energy above {NUMBERS_A_SECOND // 2} Hz: {share:.2%}")
    pitches[too_high] = 0
    return np.fft.irfft(pitches, len(wave), axis=0)


def read_numbers(wave, first):
    """Step 2. Read the height of the wave 5,000 times a second, from sample `first` on, on both sides. The
    moment wanted mostly lies between two samples, so its height is worked out from the 49 samples around it
    (the usual formula, a windowed sinc)."""
    moments = np.arange(first + 30, len(wave) - 30, SAMPLES_A_SECOND / NUMBERS_A_SECOND)
    nearest = np.floor(moments).astype(int)
    heights = 0
    for j in range(-24, 25):
        away = moments - (nearest + j)
        weight = np.sinc(away) * np.cos(np.pi * away / 50) ** 2
        heights = heights + weight[:, None] * wave[nearest + j]
    return heights.reshape(-1)                             # left 1, right 1, left 2, right 2 ...


def slide(noise, file):
    """Step 3. The likeness of the file with the noise at every place: 1 is identical, 0 unrelated. The noise
    may lack the start of the file, so 0, 2, 4 ... bytes are left out, and a longer gap is only accepted if
    it raises the likeness by more than 0.0005. Returns the likeness, the bytes left out and the place."""
    best = (-1, 0, 0)
    for skip in range(0, 200, 2):
        part = file[skip:] - file[skip:].mean()
        n = len(part)
        if n > len(noise):
            continue
        # The sums of products at every place at once, by the Fourier transform
        size = 2 ** 15
        products = np.fft.irfft(np.fft.rfft(noise, size) * np.conj(np.fft.rfft(part, size)), size)
        products = products[:len(noise) - n + 1]
        # Divided by the strength of both, so that loudness does not matter
        sums, squares = np.r_[0, np.cumsum(noise)], np.r_[0, np.cumsum(noise * noise)]
        spread = squares[n:] - squares[:-n] - (sums[n:] - sums[:-n]) ** 2 / n
        likeness = products / np.sqrt(np.maximum(spread, spread.max() * 1e-3) * (part @ part))
        place = int(likeness.argmax())
        if likeness[place] > best[0] + 0.0005:
            best = (float(likeness[place]), skip, place)
    return best


def best_likeness(wave, file):
    """The best likeness of any contents with the noise, for the rivals in step 5."""
    return max(slide(read_numbers(wave, first), file)[0] for first in range(0, 9, 2))


packed_address = PACKED + urllib.parse.quote(PATH, safe="")
download(packed_address, "917263.mp4", VIDEO_PRINT)
file = np.frombuffer(download(UNREAL, "Blueprint_Effect_Fire.uasset", UNREAL_PRINT), np.uint8).astype(float)
wave = load_wave("917263.mp4")
# One number lasts 8.82 samples, so nine first samples cover every possible start
likeness, skip, place, first = max((*slide(read_numbers(wave, k), file), k) for k in range(9))
start = ((first + 30) + place / 2 * SAMPLES_A_SECOND / NUMBERS_A_SECOND) / SAMPLES_A_SECOND
print(f"the file has {len(file)} bytes. Best likeness {likeness:.3f},")
print(f"   with its first {skip} bytes left out, {start:.3f} s into the sound")

# Step 4. Set the volume, one for the whole noise, and compare number with number
noise = read_numbers(wave, first)[place:place + len(file) - skip]
read = np.polyval(np.polyfit(noise, file[skip:], 1), noise)
off = np.abs(read - file[skip:]).mean()
print(f"with the volume set, a number read from the noise is {off:.1f} off on average, of 255")
print("bytes 81 to 96 of the file, its serial number, random when it was saved:")
print("  file ", *[f"{v:4.0f}" for v in file[81:97]])
print("  noise", *[f"{v:4.0f}" for v in read[81 - skip:97 - skip]])

# Step 5. Rivals: the same search with contents that are not this file
chance = np.random.default_rng(1)
blocks = file[:len(file) // 64 * 64].reshape(-1, 64)
shuffled = max(slide(read_numbers(wave, k), chance.permutation(blocks).ravel())[0] for k in range(0, 9, 2))
print("the same search with other contents:")
print(f"   the file backwards {best_likeness(wave, file[::-1]):.3f}")
print(f"   its blocks of 64 bytes shuffled, best of 5, {shuffled:.3f}")
