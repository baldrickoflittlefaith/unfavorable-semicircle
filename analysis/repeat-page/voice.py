"""Says which letter or digit is spoken in short clips of Unfavorable Semicircle, by comparing the sound itself.
Written to be read.

    python3 voice.py             downloads the full reading and the nine clips of season 25 (2 MB), names them
    python3 voice.py FOLDER      names every clip in a folder, such as season 8 fetched with get_files.py

Needs Python 3, numpy and ffmpeg. If the reading is not in the current folder it is downloaded.

The reading is the video 100453, in which a man says 36 things in 67 seconds. ASSUMED: they are A to Z and
then 0 to 9, in that order. No other label is used. The places of the words are found by the program, from
the pauses between them. A 37th sound, a short noise two seconds after the last word, is found too. It gets
the sign # and no clip should match it.
In the result * is a clip that plays the whole reading, ? one that matches nothing, and . one without sound.
"""
import os
import shutil
import socket
import subprocess
import sys
import urllib.parse
import urllib.request
import zlib

import numpy as np

if "-h" in sys.argv or "--help" in sys.argv:
    sys.exit(print(__doc__))

socket.setdefaulttimeout(120)      # a download that is silent for this many seconds is given up
if not shutil.which("ffmpeg"):
    sys.exit("This program needs ffmpeg, a free program that decodes videos: https://ffmpeg.org")

PACKED = "https://archive.org/download/unfavorable-semicircle-archive/Unfavorable%20Semicircle%20Archive.rar/"
FOLDER = "Unfavorable Semicircle Archive/First Youtube/original unnamed series/"
READING = ("100000/\u2650100453-9zdcg1wzGYU.mp4", "ff809bf3")      # path inside, checksum CRC-32
SEASON_25 = [
    ("100000/\u2650144804-svlAqjiUzrc.mp4", "e16eeb5a"),
    ("100000/\u2650179311-UDHBtftiuEA.mp4", "03689113"),
    ("200000/\u2650263552-uFH-sf2gRF4.mp4", "893949c6"),
    ("500000/\u2650545936-UiCdTZYaoTo.mp4", "cf6ca76b"),
    ("500000/\u2650565612-GDfuArnoDqg.mp4", "940dca20"),
    ("500000/\u2650570992-ySoCtBw0WEI.mp4", "14eab5a6"),
    ("500000/\u2650581423-umLDW77h3i4.mp4", "afdcdefc"),
    ("700000/\u2650747731-P-qkAf383ts.mp4", "e2a36fa3"),
    ("800000/\u2650844722-Ia1f-iTSaEo.mp4", "ddc88e62"),
]
NAMES = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789#"
RATE = 4000                        # samples a second. The voice has almost nothing above 1,700 Hz
SIZE = 2 ** 19                     # longer than the reading and a clip together, for the Fourier transform


def fetch(address, name):
    """Downloads one file. If that fails, the address is printed, so that the file can be saved by hand."""
    try:
        urllib.request.urlretrieve(address, name + ".part")
    except OSError as error:
        sys.exit(f"The download of {name} failed: {error}\nIts address is {address}\n"
                 f"Start the program again later, or save the file in this folder under the name {name}.")
    os.rename(name + ".part", name)


def download(path, checksum):
    name = os.path.basename(path)
    if not os.path.exists(name):
        fetch(PACKED + urllib.parse.quote(FOLDER + path, safe=""), name)
    with open(name, "rb") as file:
        if f"{zlib.crc32(file.read()):08x}" != checksum:
            sys.exit(f"{name} is not the file expected. Delete it and try again.")
    return name


def load_sound(video):
    """Step 1. The sound as a list of heights, with only the pitches of the voice kept (90 to 1,700 Hz)."""
    raw = subprocess.run(
        ["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:a:0", "-ac", "1", "-ar", str(RATE),
         "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout
    sound = np.frombuffer(raw, "<f4").astype(float)
    if len(sound) == 0:
        return sound
    pitches = np.fft.rfft(sound)
    hertz = np.fft.rfftfreq(len(sound), 1 / RATE)
    pitches[(hertz < 90) | (hertz > 1700)] = 0
    return np.fft.irfft(pitches, len(sound))


def loud_parts(sound, share):
    """The first and last sample of each stretch that is louder than a share of the loudest moment. Loudness
    is measured in steps of 0.02 s, and pauses of up to 15 steps (0.3 s) are ignored."""
    step = RATE // 50
    pieces = sound[:len(sound) // step * step].reshape(-1, step)
    level = np.sqrt(np.mean(pieces ** 2, axis=1))
    loud = np.flatnonzero(level > share * level.max())
    pauses = np.flatnonzero(np.diff(loud) > 15)
    starts, ends = loud[np.r_[0, pauses + 1]], loud[np.r_[pauses, len(loud) - 1]]
    return [(a * step, (b + 1) * step) for a, b in zip(starts, ends)]


def slide(clip, reading):
    """Step 3. Slide the clip along the reading. Returns the likeness at every place: 1 where the two waves
    are identical and 0 where they are unrelated."""
    # The sums of products at every place at once, by the Fourier transform
    products = np.fft.irfft(np.fft.rfft(reading, SIZE) * np.conj(np.fft.rfft(clip, SIZE)), SIZE)
    products = products[:len(reading) - len(clip)]
    # Divided by the strength of both, so that loudness does not matter
    sums = np.r_[0, np.cumsum(reading ** 2)]
    strength = sums[len(clip):len(clip) + len(products)] - sums[:len(products)]
    return products / np.sqrt(np.maximum(strength, strength.max() * 1e-4) * np.sum(clip ** 2))


if len(sys.argv) > 1 and not os.path.isdir(sys.argv[1]):
    sys.exit(f"There is no folder {sys.argv[1]!r} here. Run the program with -h for help.")

# Step 2. The words in the reading
reading = load_sound(download(*READING))
words = loud_parts(reading, 0.1)
print(f"the reading: {len(reading) / RATE:.1f} seconds, {len(words)} separate sounds, "
      f"the last from {words[-1][0] / RATE:.1f} to {words[-1][1] / RATE:.1f} s")
if len(words) != len(NAMES):
    sys.exit("There should be 37.")
middles = np.array([(a + b) / 2 for a, b in words])

if len(sys.argv) > 1:
    folder = sys.argv[1]
    clips = [os.path.join(folder, n) for n in sorted(os.listdir(folder)) if n.endswith((".mp4", ".webm", ".mkv"))]
else:
    clips = [download(*clip) for clip in SEASON_25]

text, best_scores, next_scores = "", [], []
for clip in clips:
    name = os.path.basename(clip)
    sound = load_sound(clip)
    if len(sound) == 0 or np.abs(sound).max() < 1e-4:
        print(f"{name:25} silent")
        text += "."
        continue
    parts = loud_parts(sound, 0.15)                        # cut the clip to its loud part
    start, end = parts[0][0], parts[-1][1]
    likeness = slide(sound[start:end], reading)
    place = int(likeness.argmax())
    best = likeness[place]
    # Step 4. The rival: the best place that is more than a second away
    elsewhere = likeness.copy()
    elsewhere[max(0, place - RATE):place + RATE] = 0
    # Step 5. The word whose middle is nearest to the middle of the clip at its best place
    word = int(np.abs(middles - (place + (end - start) / 2)).argmin())
    if best < 0.85:
        text += "?"
    elif end - start > 30 * RATE:                          # over 30 seconds long: the whole reading
        text += "*"
    else:
        text += NAMES[word]
    best_scores.append(best)
    next_scores.append(elsewhere.max())
    if len(clips) < 50:
        print(f"{name:25} {text[-1]}  at {place / RATE:5.2f} s, likeness {best:.3f}, "
              f"next best place {elsewhere.max():.3f}")

print("in the order of the file names:", text)
print(f"{len(best_scores)} clips with sound, {text.count('?')} not decided")
print(f"lowest likeness {min(best_scores):.3f}, middle {np.median(best_scores):.3f}; "
      f"highest at any other place {max(next_scores):.3f}")
