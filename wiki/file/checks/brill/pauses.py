"""Shows that the machine behind BRILL waited longer before a video with a longer sound.
Written to be read.

    python3 pauses.py videos.csv          downloads 36 clips of BRILL (2.4 MB) and measures them

WHAT IT SHOWS. BRILL was posted day and night, usually about 22 seconds apart. The pause BEFORE a
video grows with the length of the spoken character in it, by about 7 seconds for each second of
sound. The file was therefore probably made, or sent, during the pause. The same holds in season
17, half a year earlier. Where a number is missing, the pause is about 11 seconds longer.

HOW. 1. For each of the 36 characters one clip is measured: how long is its recording, before the
silence that fills the clip up? 2. The table gives the time and the character of every video. For
each character the pauses before its videos are averaged. Pauses of a minute or more are left out,
and of the rest the longest tenth. 3. The likeness (correlation) of the two lists is 1 if they rise
together exactly, and about 0 if they are unrelated.

CONTROLS. The pause AFTER a video cannot be the time in which it was made, so it should show
nothing. As a second control, the lengths are given to the characters in random order.

INPUT. videos.csv, the table on this wiki. Its times are those stored with the saved files, to the
second. For BRILL the numbers give the true order. Needs Python 3, numpy and ffmpeg.

EXPECTED. BRILL: likeness 0.93 before a video and 0.00 after it. Season 17: about 0.9 and 0.3,
among only ten digits. Random lengths seldom exceed 0.33 with 36 characters, and 0.63 with ten.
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
FOLDER = "Unfavorable Semicircle Archive/First Youtube/BRILL series/"
# One clip for each character: its name without the sign, its checksum (CRC-32), and what the voice
# says
CLIPS = [
    ("BRILL 21002-oJKWDdUh55E.mp4", "c50597c0", "L"),
    ("BRILL 21003-EFIxdna_gSY.mp4", "08c541dd", "7"),
    ("BRILL 21004-E5_84LxLi-c.mp4", "48076d8d", "G"),
    ("BRILL 21005-0O2EYeeWUeE.mp4", "0f17358c", "D"),
    ("BRILL 21006-6BEuptzkBnc.mp4", "122181ba", "J"),
    ("BRILL 21007-v3UYFxK6DhY.mp4", "3350889a", "9"),
    ("BRILL 21008-QKeMBza7tTU.mp4", "5a6ba630", "Z"),
    ("BRILL 21009-IprN2iQNbZg.mp4", "daaec959", "Y"),
    ("BRILL 21010-V6GuUvjs4q0.mp4", "5aec84fe", "U"),
    ("BRILL 21011-S3O_k8cA-YQ.mp4", "95d79e39", "I"),
    ("BRILL 21012-JdQcFX1BPZc.mp4", "684d2e2c", "B"),
    ("BRILL 21013-kcdYb3tjBrM.mp4", "335e03f2", "F"),
    ("BRILL 21016-fzQkbpANFzA.mp4", "f97347f2", "O"),
    ("BRILL 21017-p8P8mScs414.mp4", "e15ad877", "K"),
    ("BRILL 21021-u-o6CCEkznA.mp4", "ea0afdb5", "3"),
    ("BRILL 21024-tKMVQnm9-ag.mp4", "ec410196", "S"),
    ("BRILL 21027-3sF2g7wkAAc.mp4", "4658bef1", "R"),
    ("BRILL 21029-QuK1mfaHk0Y.mp4", "b520152c", "6"),
    ("BRILL 21031-erM80tJNskU.mp4", "ffbd6176", "X"),
    ("BRILL 21032-Zq7JKVgeqDY.mp4", "21706ce0", "A"),
    ("BRILL 21034-4Mf7Qpc0CI4.mp4", "61474d83", "N"),
    ("BRILL 21035-2nEbnHZFi5U.mp4", "944baf2a", "E"),
    ("BRILL 21036-VcxHAxQRbp8.mp4", "f561b4f7", "P"),
    ("BRILL 21038-N-MUur3vx8A.mp4", "bafef197", "M"),
    ("BRILL 21040-wK6oqom_Dv8.mp4", "099e1235", "1"),
    ("BRILL 21042-GnIfxJKiug0.mp4", "30963bdb", "H"),
    ("BRILL 21048-ncjNu_arvx0.mp4", "5c436ca8", "8"),
    ("BRILL 21051-Uun6D4bB2mM.mp4", "b48cba05", "2"),
    ("BRILL 21062-O8hPaDuVYhk.mp4", "c68704d4", "5"),
    ("BRILL 21072-hgQA8ruZPGE.mp4", "16056ef4", "T"),
    ("BRILL 21085--LstgDa3Ros.mp4", "7654e5b0", "W"),
    ("BRILL 21119-ElUV9zrJIlQ.mp4", "180973c4", "V"),
    ("BRILL 21120-nlNnRVMbKKs.mp4", "b1d2c8b3", "C"),
    ("BRILL 21126-L2aFo-MGNVw.mp4", "682620f2", "4"),
    ("BRILL 21136-g_Vap3MCGeM.mp4", "c7d3b1ca", "Q"),
    ("BRILL 21155-uXfKpnEHW7I.mp4", "7a759548", "0"),
]
RATE = 22050


# ------------------------------------------------------------ Files

def fetch(name, checksum):
    """
    Download one video, unless it is here already, and compare its checksum with the archive's.
    """
    name = "\u2650" + name
    if not os.path.exists(name):
        address = ARCHIVE + urllib.parse.quote(FOLDER + name, safe="")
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


def length_of_recording(video):
    """The time of the last sound above a thousandth of full height, in seconds."""
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:a:0", "-ac",
                          "1",
                          "-ar", str(RATE), "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout
    return np.flatnonzero(np.abs(np.frombuffer(raw, "<f4")) > 0.001)[-1] / RATE


def read_table(name):
    with open(name, encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    brill = sorted((int(row["number"]), int(row["time_utc_epoch"]), row["char"])
                   for row in rows if row["series"] == "brill")
    season = sorted((int(row["order"]), int(row["time_utc_epoch"]), row["char"])
                    for row in rows if row["series"] == "unnamed" and row["season"] == "17")
    return brill, season


# ------------------------------------------------------------ The pauses

def average_pauses(pauses, characters, names):
    averages = []
    for name in names:
        own = np.sort(pauses[characters == name])
        averages.append(own[:int(len(own) * 0.9)].mean())           # without the longest tenth
    return np.array(averages)


def compare(title, videos, lengths):
    """`videos` are (number, time, character), in the order of posting."""
    numbers = np.array([video[0] for video in videos])
    times = np.array([video[1] for video in videos])
    characters = np.array([video[2] for video in videos])
    pauses = np.diff(times)
    usable = (np.diff(numbers) == 1) & (pauses > 0) & (pauses < 60)
    names = sorted(name for name in lengths if np.sum(characters == name) > 20)
    length = np.array([lengths[name] for name in names])
    before = average_pauses(pauses[usable], characters[1:][usable], names)
    after = average_pauses(pauses[usable], characters[:-1][usable], names)

    def likeness(values, other=length):
        return np.corrcoef(other, values)[0, 1]

    chance = np.random.default_rng(1)
    random = [abs(likeness(before, chance.permutation(length))) for _ in range(10000)]
    print(f"\n{title}: {usable.sum():,} pauses, {len(names)} characters, middle pause "
          f"{np.median(pauses[usable]):.0f} s")
    if len(names) == 36:
        for i in np.argsort(length)[[0, 1, 2, -3, -2, -1]]:
            print(f"   {names[i]}: recording {length[i]:.2f} s, average pause before it "
                  f"{before[i]:.2f} s")
    print(f"   likeness of length and pause BEFORE the video: {likeness(before):.2f}. One second "
          "more of "
          f"sound\n      goes with {np.polyfit(length, before, 1)[0]:.1f} seconds more of pause")
    print(f"   CONTROL, pause AFTER the video: {likeness(after):.2f}")
    print(f"   CONTROL, lengths in random order: under {np.percentile(random, 95):.2f} in 95 of "
          "100, "
          f"{max(random):.2f} at most in 10,000")


def missing_numbers(brill):
    pauses = {1: [], 2: []}
    for (number, time, _), (following, later, _) in zip(brill, brill[1:]):
        if following - number in pauses and 0 < later - time < 120:
            pauses[following - number].append(later - time)
    print(f"\nPAUSE ACROSS A MISSING NUMBER of BRILL: {np.median(pauses[2]):.0f} s in the middle, "
          f"{len(pauses[2])} cases. Without one: {np.median(pauses[1]):.0f} s"
          "\n   Time was spent on videos that never appeared. A video posted and soon removed "
          "would leave"
          "\n   the same pause.")


def main(arguments):
    if len(arguments) != 1 or arguments[0] in ("-h", "--help"):
        sys.exit(print(__doc__))
    if not os.path.isfile(arguments[0]):
        sys.exit(f"There is no file {arguments[0]!r} here. Run the program with -h for help.")
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: "
                 "https://ffmpeg.org")
    brill, season = read_table(arguments[0])
    lengths = {character: length_of_recording(fetch(name, checksum)) for name, checksum,
               character in CLIPS}
    compare("BRILL", brill, lengths)
    compare("SEASON 17", season, lengths)
    missing_numbers(brill)


if __name__ == "__main__":
    main(sys.argv[1:])
