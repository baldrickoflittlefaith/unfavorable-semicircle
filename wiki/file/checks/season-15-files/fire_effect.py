"""Shows that the noise of the video 917263 is a file of the game engine Unreal, played as sound.
Written to be read.

    python3 fire_effect.py       downloads the video (70 KB) and Blueprint_Effect_Fire.uasset, 8 KB

HOW. A computer file is a list of numbers from 0 to 255. A sound program that opens it as sound
turns every number into the height of the wave at one moment. So the heights of the noise are read
back and compared with the numbers of the file. The likeness (correlation) is 1 if both are
identical, 0 if unrelated.

ASSUMED. 5,000 numbers a second for each ear, left and right in turn. That is the limit seen in the
noise, which has almost nothing above 2,500 hertz. NOT assumed: where in the file the noise begins,
where in the sound the file begins, and how loud it was played.

CONTROLS. The same search with the file backwards, and with its blocks of 64 bytes in random order.

THE FILES. The video comes from the Internet Archive. The Unreal file belongs to Epic Games and is
not supplied here. The program fetches it from the Software Heritage archive, which keeps public
source code and gives out a file by its fingerprint (SHA-256), so that it cannot be another
version:
    c99bd79d86e4469eb1f3a335fcb784b9b06267365a63e2343e86a242a4cef813
The file is only read as numbers. Needs Python 3, numpy and ffmpeg.

EXPECTED. Likeness 0.99 with the first 48 bytes left out. Backwards 0.23, shuffled about 0.1.
"""
import hashlib
import os
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request
import zlib

import numpy as np

ARCHIVE = ("https://archive.org/download/unfavorable-semicircle-archive/"
           "Unfavorable%20Semicircle%20Archive.rar/")
FIRST_CHANNEL = "Unfavorable Semicircle Archive/First Youtube/"
VIDEO = ("original unnamed series/900000/", "\u2650917263-4kixnzQ9wFQ.mp4", "4fa2f914")
UNREAL_PRINT = "c99bd79d86e4469eb1f3a335fcb784b9b06267365a63e2343e86a242a4cef813"
UNREAL = f"https://archive.softwareheritage.org/api/1/content/sha256:{UNREAL_PRINT}/raw/"
UNREAL_NAME = "Blueprint_Effect_Fire.uasset"
NUMBERS_A_SECOND = 5000
SAMPLES_A_SECOND = 44100


def fetch(folder, name, checksum):
    """
    Download one video, unless it is here already, and compare its checksum with the archive's.
    """
    if not os.path.exists(name):
        address = ARCHIVE + urllib.parse.quote(FIRST_CHANNEL + folder + name, safe="")
        print("downloading", name, flush=True)
        try:
            urllib.request.urlretrieve(address, name + ".part")
        except OSError as error:
            sys.exit(f"The download failed: {error}\nThe video is at {address}\n"
                     f"It can also be saved in this folder under the name {name}")
        os.rename(name + ".part", name)
    with open(name, "rb") as file:
        if f"{zlib.crc32(file.read()):08x}" != checksum:
            sys.exit(f"{name} is not the file expected. Delete it and try again.")
    return name


def fetch_unreal():
    if not os.path.exists(UNREAL_NAME):
        print("downloading", UNREAL_NAME, flush=True)
        try:
            urllib.request.urlretrieve(UNREAL, UNREAL_NAME + ".part")
        except OSError as error:
            sys.exit(f"The download failed: {error}\nThe file is at {UNREAL}\n"
                     f"It can also be saved in this folder under the name {UNREAL_NAME}")
        os.rename(UNREAL_NAME + ".part", UNREAL_NAME)
    with open(UNREAL_NAME, "rb") as file:
        data = file.read()
    if hashlib.sha256(data).hexdigest() != UNREAL_PRINT:
        sys.exit(f"{UNREAL_NAME} is not the version expected. Delete it and try again.")
    return np.frombuffer(data, np.uint8).astype(float)


def load_wave(video):
    """
    Step 1. The sound, left and right, without the pitches that 5,000 numbers a second cannot make.
    """
    raw = subprocess.run(
        ["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-t", "1.2", "-ac", "2",
         "-ar", str(SAMPLES_A_SECOND), "-f", "f32le", "-"],
        stdout=subprocess.PIPE, check=True).stdout
    wave = np.frombuffer(raw, "<f4").reshape(-1, 2).astype(float)
    pitches = np.fft.rfft(wave, axis=0)
    too_high = np.fft.rfftfreq(len(wave), 1 / SAMPLES_A_SECOND) >= NUMBERS_A_SECOND / 2
    share = (abs(pitches[too_high]) ** 2).sum() / (abs(pitches) ** 2).sum()
    print(f"share of the energy above {NUMBERS_A_SECOND // 2} Hz: {share:.2%}")
    pitches[too_high] = 0
    return np.fft.irfft(pitches, len(wave), axis=0)


def read_numbers(wave, first):
    """Step 2. Read the height of the wave 5,000 times a second, from sample `first` on, on both
    sides. The moment wanted mostly lies between two samples, so its height is worked out from the
    49 samples around it (the usual formula, a windowed sinc)."""
    moments = np.arange(first + 30, len(wave) - 30, SAMPLES_A_SECOND / NUMBERS_A_SECOND)
    nearest = np.floor(moments).astype(int)
    heights = 0
    for j in range(-24, 25):
        away = moments - (nearest + j)
        weight = np.sinc(away) * np.cos(np.pi * away / 50) ** 2
        heights = heights + weight[:, None] * wave[nearest + j]
    return heights.reshape(-1)                             # left 1, right 1, left 2, right 2 ...


def slide(noise, file):
    """Step 3. The likeness of the file with the noise at every place: 1 is identical, 0 unrelated.
    The noise may lack the start of the file, so 0, 2, 4 ... bytes are left out, and a longer gap
    is only accepted if it raises the likeness by more than 0.0005. Returns the likeness, the bytes
    left out and the place."""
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
    """The best likeness of any contents with the noise, at any start."""
    return max(slide(read_numbers(wave, first), file)[0] for first in range(0, 9, 2))


def main(arguments):
    if arguments:
        sys.exit(print(__doc__))
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: "
                 "https://ffmpeg.org")
    file = fetch_unreal()
    wave = load_wave(fetch(*VIDEO))
    # One number lasts 8.82 samples, so nine first samples cover every possible start
    likeness, skip, place, first = max((*slide(read_numbers(wave, k), file), k) for k in range(9))
    print(f"the file has {len(file):,} bytes. Likeness {likeness:.3f}, with its first {skip} "
          "bytes left out")

    # Step 4. The volume is set once for the whole noise. Then number is compared with number
    noise = read_numbers(wave, first)[place:place + len(file) - skip]
    read = np.polyval(np.polyfit(noise, file[skip:], 1), noise)
    print(f"a number read from the noise is {np.abs(read - file[skip:]).mean():.1f} off on "
          "average, of 255")
    print("bytes 81 to 96 of the file, its serial number, which was random when it was saved:")
    print("   file ", *[f"{value:4.0f}" for value in file[81:97]])
    print("   noise", *[f"{value:4.0f}" for value in read[81 - skip:97 - skip]])

    chance = np.random.default_rng(1)
    blocks = file[:len(file) // 64 * 64].reshape(-1, 64)
    shuffled = max(best_likeness(wave, chance.permutation(blocks).ravel()) for _ in range(5))
    print(f"CONTROL, the file backwards: {best_likeness(wave, file[::-1]):.3f}")
    print(f"CONTROL, its blocks of 64 bytes in random order, best of 5: {shuffled:.3f}")
    print("\nA likeness near 1 that both controls lack shows that the noise is this file. It "
          "does not show how"
          "\nthe maker of the video came by it.")

if __name__ == "__main__":
    main(sys.argv[1:])
