"""Shows that season 20 of the original series is the sound of DELOCK, cut into slices.
Written to be read.

    python3 season_20.py                downloads DELOCK and the 27 different clips (5 MB)
    python3 season_20.py videos.csv     counts as well how often each slice was posted, and in
                                        which order

WHAT IT SHOWS. On December 26, 2015, the channel posted 173 short videos with odd music. Two days
later it posted the video DELOCK. The clips are slices of four seconds from the sound of DELOCK,
taken every five seconds, and posted in an order that looks random. McSweepyPants noticed this in
February 2016.

HOW. Among the 173 videos only 27 different sounds occur; one video of each is used. Each is slid
along the sound of DELOCK. The likeness (correlation) of the two waves is 1 where they are
identical.

CONTROLS. The best place more than half a second away from the one found, and the clip played
backward. Music repeats itself, so these are not zero.

INPUT. The videos. videos.csv, from this wiki, is needed only for the count. Python 3, numpy and
ffmpeg.

EXPECTED. 26 clips fit inside DELOCK, at 0.9 or more (controls under 0.6), 3.8 seconds from its
beginning, then 8.8, 13.9 and so on. One clip begins about a second before DELOCK does, and is
compared from there on.
"""
import csv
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
DELOCK = ("", "\u2650DELOCK.mp4", "6b5d8634")
# The folder in the archive, the name without the sign, and the checksum (CRC-32)
CLIPS = [
    ("900000", "977844-WezeBY0Lvao.mp4", "2677e8ac"),
    ("600000", "692874-RffSgLiPTZs.mp4", "259b5f9b"),
    ("900000", "911058--VvT7M5KPIY.mp4", "f353f916"),
    ("800000", "888152-bRGggrmgIiI.mp4", "209f12e2"),
    ("500000", "568142-W43LBpy8OJM.mp4", "cac7feb2"),
    ("700000", "798014--vldi_PsUJM.mp4", "120689c6"),
    ("000000", "91796-T_F7mCqNyEM.mp4", "03b051d2"),
    ("500000", "569495-h3-pGMzpn6s.mp4", "bf722bbb"),
    ("600000", "675743-pkdr79zTGl0.mp4", "97015583"),
    ("300000", "347141-NIHtKkSIKyw.mp4", "05e64761"),
    ("000000", "81786-wknHe03Vepw.mp4", "c6399ffd"),
    ("900000", "995311-OdYx2Iy3Yac.mp4", "60ff1708"),
    ("800000", "804513-B_z1yozGt3E.mp4", "9feb19ce"),
    ("300000", "309230-f8x3RJZFTRw.mp4", "56fbfced"),
    ("300000", "347370-oFYPIpB4xE0.mp4", "1a78440a"),
    ("700000", "747766-5kBgh4UmTjc.mp4", "471de3d4"),
    ("900000", "947172-B8iZktxXalI.mp4", "9d186fd1"),
    ("800000", "857333-iliWRk6axyo.mp4", "6eaabca2"),
    ("100000", "165226-HQjvXILc4bA.mp4", "380d56d8"),
    ("900000", "991079-nMCJovtdvwY.mp4", "bb181ebb"),
    ("700000", "735206-rMhIwCFUDJ4.mp4", "05f866e2"),
    ("000000", "12316-rqffYK9G8DA.mp4", "0a8bf87f"),
    ("100000", "125516-ZQYf1mfvr_c.mp4", "2c5cb1cf"),
    ("700000", "776227-n3ACah-rH4Q.mp4", "c9ac909b"),
    ("000000", "91520-3y1HjrIVwtQ.mp4", "3b75f230"),
    ("200000", "228624-hKiQWa-uZFw.mp4", "0081afe7"),
    ("600000", "692045-OxVqxhw337g.mp4", "5431403e"),
]
RATE = 8000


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


def load_sound(video):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:a:0", "-ac",
                          "1",
                          "-ar", str(RATE), "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout
    return np.frombuffer(raw, "<f4").astype(float)


def slide(piece, sound):
    """The likeness of a piece with the sound, at every place."""
    length = len(piece)
    size = 2 ** int(np.ceil(np.log2(len(sound) + length)))
    products = np.fft.irfft(np.fft.rfft(sound, size) * np.conj(np.fft.rfft(piece, size)), size)
    products = products[:len(sound) - length + 1]
    squares = np.r_[0, np.cumsum(sound ** 2)]
    strength = np.maximum(squares[length:] - squares[:-length], squares[-1] * 1e-6)
    return products / np.sqrt(strength * (piece @ piece))


def locate(clip, song):
    """
    Where the clip begins in the song, in seconds, the likeness there, and the best likeness
    elsewhere. The song gets three seconds of silence in front, so that a clip may begin before it.
    The parts of the clip before the beginning are then left out, and the likeness is calculated
    again from the rest.
    """
    loud = np.flatnonzero(np.abs(clip) > 0.001)
    clip = clip[:loud[-1] + 1]                       # clips are filled up with silence at the end
    room = 3 * RATE
    longer = np.r_[np.zeros(room), song]
    alike = slide(clip, longer)
    place = int(np.argmax(alike))
    elsewhere = alike.copy()
    elsewhere[max(0, place - RATE // 2):place + RATE // 2] = 0
    before = max(0, room - place)
    seen = clip[before:]
    there = longer[place + before:place + before + len(seen)]
    backwards = slide(clip[::-1], longer).max()
    return (place - room) / RATE, np.corrcoef(seen, there)[0, 1], elsewhere.max(), backwards


def count_slices(name, slices):
    """
    `slices` gives the number of the slice for the YouTube address of one video of each sound.
    """
    with open(name, encoding="utf-8", newline="") as file:
        rows = [row for row in csv.DictReader(file) if row["series"] == "unnamed"
                and row["season"] == "20"]
    rows.sort(key=lambda row: int(row["order"]))
    # The table holds a fingerprint of each sound, so that all videos with the same sound are known
    number = {row["audio_md5"]: slices[row["youtube_id"]] for row in rows
              if row["youtube_id"] in slices}
    order = [number[row["audio_md5"]] for row in rows]
    twice = sum(one == other for one, other in zip(order, order[1:]))
    chance = np.random.default_rng(1)
    random = [sum(np.diff(chance.permutation(order)) == 0) for _ in range(5000)]
    print(f"\n{len(order)} videos. The slices in the order of posting, 0 for the earliest:")
    for start in range(0, len(order), 30):
        print("   " + " ".join(f"{value:2}" for value in order[start:start + 30]))
    print(f"the same slice twice in a row: {twice} times. In random order {np.mean(random):.1f} "
          "on average, "
          f"mostly {np.percentile(random, 2.5):.0f} to {np.percentile(random, 97.5):.0f}")


def main(arguments):
    if len(arguments) > 1 or "-h" in arguments or "--help" in arguments:
        sys.exit(print(__doc__))
    if arguments and not os.path.isfile(arguments[0]):
        sys.exit(f"There is no file {arguments[0]!r} here. Run the program with -h for help.")
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: "
                 "https://ffmpeg.org")
    song = load_sound(fetch(*DELOCK))
    results = []
    for folder, name, checksum in CLIPS:
        clip = load_sound(fetch(f"original unnamed series/{folder}/", "\u2650" + name, checksum))
        results.append((*locate(clip, song), name))
    results.sort()
    print(f"DELOCK lasts {len(song) / RATE:.1f} s. Each clip at its best place:")
    for place, alike, elsewhere, backwards, name in results:
        print(f"   {name.split('-')[0]:>6}: from {place:6.2f} s, likeness {alike:.2f}. CONTROLS: "
              "elsewhere "
              f"{elsewhere:.2f}, backward {backwards:.2f}")
    places = np.array([result[0] for result in results])
    first = np.median(places - 5 * np.round((places - places[1]) / 5))
    off = places - first - 5 * np.round((places - first) / 5)
    print(f"steps of five seconds from {first:.2f} s: the clips are {np.abs(off).max():.2f} s "
          "off at most, "
          f"half of them under {np.median(np.abs(off)):.2f} s")
    if arguments:
        count_slices(arguments[0], {name[:-4][-11:]: number for number,
                                    (*_, name) in enumerate(results)})

if __name__ == "__main__":
    main(sys.argv[1:])
