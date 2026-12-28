"""Finds the letters that the usual voice spells in three longer videos. Written to be read.

    python3 spelled_words.py            downloads one reading and the videos ♐ (no name), LOCK and
                                        DELOCK (46 MB)
    python3 spelled_words.py FILE       the same for another video

WHAT IT SHOWS. The voice that says single letters in the short videos also spells words. It says
"1 0 X 1 0" in the video without a name, "L O C K" in LOCK and "I A M N O T H" in DELOCK.

HOW. In the video 100453 the voice reads A to Z and 0 to 9. Each of these 36 characters is slid
along the first 45 seconds of the longer video. The likeness (correlation) of the two waves is 1
where they are identical and 0 where they are unrelated. Wherever a character fits well it is
printed, with the best of the 35 others at the same place. The program is not told which letters to
expect.

CONTROL. The same 36 characters are played backward. They hold the same pitches, but nobody says
them. The highest likeness that they reach anywhere in the video is the limit: only what is above
it is printed.

GIVEN. That the reading runs from A to Z and then from 0 to 9. Only pitches from 90 to 1,700 hertz
are compared, as the voice has little else. Each side of the sound is taken separately, and the one
in which the letters stand out more is printed.

Needs Python 3, numpy and ffmpeg.

EXPECTED. The three words. The I of DELOCK is weaker, because music covers it.
"""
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
READING = ("original unnamed series/100000/", "\u2650100453-9zdcg1wzGYU.mp4", "ff809bf3")
VIDEOS = [("", "\u2650.mp4", "bad8fb3e"), ("", "\u2650LOCK.mkv", "8272544b"),
          ("", "\u2650DELOCK.mp4", "6b5d8634")]
CHARACTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
RATE = 8000
SECONDS = 45


# ------------------------------------------------------------ Files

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


def load_sides(video, seconds):
    """The left and the right side of the sound, with only the pitches of the voice."""
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-t", str(seconds), "-i", video,
                          "-map",
                          "0:a:0", "-ac", "2", "-ar", str(RATE), "-f", "f32le", "-"],
                         stdout=subprocess.PIPE).stdout
    sides = np.frombuffer(raw, "<f4").reshape(-1, 2).T.astype(float)
    if sides.shape[1] < RATE:
        sys.exit(f"{video} has no sound that can be read.")
    pitches = np.fft.rfft(sides)
    hertz = np.fft.rfftfreq(sides.shape[1], 1 / RATE)
    pitches[:, (hertz < 90) | (hertz > 1700)] = 0
    return np.fft.irfft(pitches, sides.shape[1])


# ------------------------------------------------------------ The 36 characters

def cut_characters(reading):
    """Cuts the reading at its pauses. The last sound, a noise after the 9, is left out."""
    step = RATE // 50                                              # 0.02 seconds
    level = np.sqrt((reading[:len(reading) // step * step].reshape(-1, step) ** 2).mean(axis=1))
    loud = np.flatnonzero(level > 0.1 * level.max())
    # pauses of more than 0.3 seconds
    ends = np.flatnonzero(np.diff(loud) > 15)
    first, last = loud[np.r_[0, ends + 1]], loud[np.r_[ends, len(loud) - 1]]
    if len(first) != 37:
        sys.exit("The reading should have 37 separate sounds.")
    return {character: reading[a * step:(b + 1) * step] for character, a,
            b in zip(CHARACTERS, first, last)}


# ------------------------------------------------------------ Finding them

def slide(piece, sound):
    """
    The likeness of a piece with the sound, for every moment at which the piece could be centered.
    """
    length = len(piece)
    size = 2 ** int(np.ceil(np.log2(len(sound) + length)))
    products = np.fft.irfft(np.fft.rfft(sound, size) * np.conj(np.fft.rfft(piece, size)), size)
    products = products[:len(sound) - length + 1]
    squares = np.r_[0, np.cumsum(sound ** 2)]
    strength = squares[length:] - squares[:-length]
    likeness = products / np.sqrt(np.maximum(strength, squares[-1] * 1e-7) * (piece @ piece))
    centred = np.zeros(len(sound))
    centred[length // 2:length // 2 + len(likeness)] = likeness
    return centred


def find_letters(characters, sound):
    """
    Takes the best fit, then the next best at least a second away, and so on, down to the limit.
    """
    fits = np.array([slide(piece, sound) for piece in characters.values()])
    limit = max(slide(piece[::-1], sound).max() for piece in characters.values())
    best, found = fits.max(axis=0), []
    while best.max() > limit:
        moment = int(np.argmax(best))
        character = int(np.argmax(fits[:, moment]))
        near = fits[:, max(0, moment - RATE // 2):moment + RATE // 2].max(axis=1)
        near[character] = 0
        rival = int(np.argmax(near))
        found.append((moment / RATE, CHARACTERS[character], best[moment], CHARACTERS[rival],
                      near[rival]))
        best[max(0, moment - RATE):moment + RATE] = 0
    return sorted(found), limit


def report(video, characters):
    sides = load_sides(video, SECONDS)
    results = [(*find_letters(characters, side), title) for side,
               title in zip(sides, ("left", "right"))]
    found, limit, title = max(results, key=lambda result: sum(fit - result[1] for _, _, fit, _,
                                                              _ in result[0]))
    print(f"\n{video}, {title} side. CONTROL, the characters backward: {limit:.2f} at most")
    for moment, character, fit, rival, rival_fit in found:
        print(f"   {moment:5.1f} s  {character}  likeness {fit:.2f}   next best there {rival} "
              f"{rival_fit:.2f}")
    print("   together:", " ".join(character for _, character, *_ in found) or "nothing above "
                                                                               "the control")


def main(arguments):
    if len(arguments) > 1 or "-h" in arguments or "--help" in arguments:
        sys.exit(print(__doc__))
    if arguments and not os.path.isfile(arguments[0]):
        sys.exit(f"There is no file {arguments[0]!r} here. Run the program with -h for help.")
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: "
                 "https://ffmpeg.org")
    characters = cut_characters(load_sides(fetch(*READING), 70)[0])
    for video in arguments or [fetch(*video) for video in VIDEOS]:
        report(video, characters)


if __name__ == "__main__":
    main(sys.argv[1:])
