"""Shows that all 36 spoken letters and digits were cut from one recording. Written to be read.

    python3 one_recording.py                       downloads one reading and 36 clips (3 MB)
    python3 one_recording.py FOLDER                names the character in every clip of a folder
    python3 one_recording.py FOLDER videos.csv     the same, against the transcript
    python3 one_recording.py FOLDER nil.txt        the same for clips whose title is a number,
                                                   against a list of characters (lee.csv, el.csv)

WHAT IT SHOWS. In the video 100453 a man reads A to Z and then 0 to 9, in 67 seconds. The clips
that say one character hold pieces of this reading, and not the character spoken once more.

TEST 1, ONE RECORDING. The sound of each clip is slid along the reading. Two waves are compared by
their likeness (correlation): 1 is identical, 0 unrelated. A person who says "A" twice makes two
waves that differ in detail, so a clip spoken separately would fit no place at nearly 1.
   CONTROL: the best other place in the reading.
TEST 2, WHICH CAME FIRST. The long reading could also have been joined from 36 separate files. Some
clips run on into the pause in which the next clip begins. If both were cut from the reading, they
hold the same faint noise there. If the files had been separate, each would have a noise of its
own.
   CONTROL: the noise of the first clip against that of other pauses in the reading.
TEST 3, THE MISSING PITCHES. How loud the reading is between 1,800 and 4,700 hertz, and on either
side.

GIVEN. That he reads A to Z and then 0 to 9, in this order. The words are found by the program,
from the pauses between them. After the last word comes a short noise, which gets the sign #.
Needs Python 3, numpy and ffmpeg. Clips of any season are fetched with get_files.py and clips.tsv.

EXPECTED. All 36 clips fit their place at 0.99 or more, and any other place at 0.9 or less. 14
pairs of clips overlap, and all share their noise: 0.9 or more, against 0.3 or less elsewhere.
FOLDER prints * for a clip that plays the whole reading, + for one that plays its first five
seconds ("A, B, C"), ? for one that fits nowhere, and . for silence. With a list, the count of
agreeing clips stands beside a CONTROL, the same list moved by one place, which luck decides.
"""
import csv
import os
import re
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
READING = ("original unnamed series/100000/", "100453-9zdcg1wzGYU.mp4", "ff809bf3")
# The first clip of each character from BRILL 21002 on, where the better copies begin: its name
# without the sign, its checksum (CRC-32), and the character in this wiki's transcript, used for
# comparison only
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
CHARACTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789#"
RATE = 22050                      # samples a second
LIMIT = 0.95                      # a clip that fits less well than this is not named


# ------------------------------------------------------------ Files

def fetch(folder, name, checksum):
    """
    Download one video, unless it is here already, and compare its checksum with the archive's.
    """
    name = "\u2650" + name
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
                          "-ar", str(RATE), "-f", "f32le", "-"],
                         stdout=subprocess.PIPE, stderr=subprocess.DEVNULL).stdout
    return np.frombuffer(raw, "<f4").astype(float)


# ------------------------------------------------------------ The words of the reading

def find_words(reading):
    """
    The middle of each word, in samples. A word is a loud stretch; pauses under 0.3 seconds are
    ignored.
    """
    pitches = np.fft.rfft(reading)                                 # only the pitches of the voice
    hertz = np.fft.rfftfreq(len(reading), 1 / RATE)
    pitches[(hertz < 90) | (hertz > 1700)] = 0
    reading = np.fft.irfft(pitches, len(reading))
    step = RATE // 50                                              # 0.02 seconds
    level = np.sqrt((reading[:len(reading) // step * step].reshape(-1, step) ** 2).mean(axis=1))
    loud = np.flatnonzero(level > 0.1 * level.max())
    ends = np.flatnonzero(np.diff(loud) > 15)
    first, last = loud[np.r_[0, ends + 1]], loud[np.r_[ends, len(loud) - 1]]
    return (first + last + 1) / 2 * step


# ---------------------------------------- Test 1: sliding a clip along the reading

def without_silence(clip):
    """
    Clips are filled up to their length with silence. Only the part cut from the recording is kept.
    Its pauses hold faint noise, so the limit is very low, and is applied to steps of 0.01 seconds.
    """
    step = RATE // 100
    level = np.sqrt((clip[:len(clip) // step * step].reshape(-1, step) ** 2).mean(axis=1))
    loud = np.flatnonzero(level > 0.00005)
    return clip[loud[0] * step:(loud[-1] + 1) * step] if len(loud) else clip[:0]


def slide(piece, reading):
    """The likeness of a piece with the reading at every place."""
    length = len(piece)
    size = 2 ** int(np.ceil(np.log2(len(reading) + length)))
    piece = piece - piece.mean()
    # The sums of products at all places at once, by the Fourier transform
    products = np.fft.irfft(np.fft.rfft(reading, size) * np.conj(np.fft.rfft(piece, size)), size)
    products = products[:len(reading) - length + 1]
    # Divided by the strength of both, so that loudness does not matter
    sums, squares = np.r_[0, np.cumsum(reading)], np.r_[0, np.cumsum(reading ** 2)]
    strength = squares[length:] - squares[:-length] - (sums[length:]
                                                       - sums[:-length]) ** 2 / length
    return products / np.sqrt(np.maximum(strength, 1e-9) * (piece @ piece))


def locate(clip, reading, words):
    """
    Returns the character, the piece, its place, its likeness, and the best likeness at another
    word.
    """
    piece = without_silence(clip)
    if len(piece) < RATE // 10:
        return ".", piece, 0, 0.0, 0.0
    if len(piece) > len(reading) - 100:                            # the whole reading, or more
        n = min(len(piece), len(reading))
        whole = max(np.corrcoef(piece[:n - 4000], reading[shift:shift + n - 4000])[0, 1]
                    for shift in range(0, 4000)) if n > RATE * 30 else 0.0
        return ("*" if whole > LIMIT else "?"), piece, 0, whole, 0.0
    likeness = slide(piece, reading)
    place = int(np.argmax(likeness))
    elsewhere = likeness.copy()
    elsewhere[max(0, place - RATE // 5):place + RATE // 5] = 0
    if likeness[place] < LIMIT:
        character = "?"
    elif len(piece) > 30 * RATE:
        character = "*"
    elif len(piece) > 4 * RATE:
        character = "+"
    else:
        character = CHARACTERS[int(np.argmin(np.abs(words - place - len(piece) / 2)))]
    return character, piece, place, likeness[place], elsewhere.max()


# ---------------------------------------- Test 2: the noise that two clips share

def finer(wave, times=8):
    """
    The same wave with 8 times as many samples, so that two can be laid on each other exactly.
    """
    pitches = np.fft.rfft(wave)
    pitches = np.r_[pitches, np.zeros(len(wave) * times // 2 + 1 - len(pitches))]
    return np.fft.irfft(pitches, len(wave) * times)


def best_match(one, other):
    """
    The highest likeness of two stretches when one is moved by up to 3 samples, in steps of 1/8.
    """
    one, other, edge = finer(one), finer(other), 240
    middle = one[edge:-edge]
    return max(np.corrcoef(middle, other[edge + move:len(other) - edge + move])[0, 1]
               for move in range(-24, 25))


def shared_noise(found, reading):
    """Compares neighbouring clips directly with each other, in the time that both hold."""
    print("\n2. NEIGHBOURING CLIPS THAT HOLD THE SAME MOMENT, compared with each other")
    chance, passed, total, room = np.random.default_rng(1), 0, 0, 30
    for one, other in zip(CHARACTERS[:35], CHARACTERS[1:36]):
        (piece, start), (next_piece, next_start) = found[one], found[other]
        first, last = next_start + RATE // 100, start + len(piece) - RATE // 100
        if last - first < RATE * 0.035:
            continue
        a = piece[first - start - room:last - start + room]
        b = next_piece[first - next_start - room:last - next_start + room]
        length = min(len(a), len(b))
        likeness = best_match(a[:length], b[:length])
        # Other quiet places: not louder than twice this one
        quiet = []
        while len(quiet) < 200:
            place = int(chance.integers(0, 62 * RATE))
            stretch = reading[place:place + length]
            if abs(place - first) > RATE // 2 and stretch.std() < 2 * a.std():
                quiet.append(best_match(a[:length], stretch))
        limit = np.percentile(quiet, 99)
        passed, total = passed + (likeness > limit), total + 1
        print(f"   {one} and {other}: {(last - first) / RATE:.2f} s in both, likeness "
              f"{likeness:.2f}. "
              f"CONTROL, other pauses: under {limit:.2f} in 99 of 100")
    print(f"   {passed} of {total} pairs share their noise. If that is all of them, the clips of "
          "these pairs"
          "\n   were cut from one recording. For characters in no pair this test can say nothing.")


# ---------------------------------------- Test 3: the missing pitches

def missing_pitches(reading_file):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", reading_file, "-map", "0:a:0",
                          "-ac",
                          "1", "-ar", "44100", "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout
    sound = np.frombuffer(raw, "<f4").astype(float)
    windows = np.lib.stride_tricks.sliding_window_view(sound, 4096)[::2048] * np.hanning(4096)
    power = (np.abs(np.fft.rfft(windows)) ** 2).mean(axis=0)
    hertz = np.fft.rfftfreq(4096, 1 / 44100)
    print("\n3. LOUDNESS OF THE READING, in decibels below the first range")
    reference = None
    for low, high in ((1000, 1600), (1800, 4700), (4900, 8000)):
        level = 10 * np.log10(power[(hertz >= low) & (hertz < high)].mean())
        reference = level if reference is None else reference
        print(f"   {low:,} to {high:,} Hz: {level - reference:6.1f}")
    print("   The middle range is weaker than both others. A poor microphone loses pitches "
          "gradually and"
          "\n   does not leave a gap.")


# ------------------------------------------------------------ All together

def test_36_clips(reading_file, reading, words):
    print("\n1. EACH CLIP AT ITS BEST PLACE IN THE READING")
    found, best, others, wrong = {}, [], [], []
    for name, checksum, listed in CLIPS:
        clip = load_sound(fetch("BRILL series/", name, checksum))
        character, piece, place, likeness, elsewhere = locate(clip, reading, words)
        found[character] = piece, place
        best.append(likeness)
        others.append(elsewhere)
        wrong += [name] * (character != listed)
        print(f"   {name.split('-')[0]}: {character} at {place / RATE:5.2f} s, "
              f"{len(piece) / RATE:.2f} s "
              f"long, likeness {likeness:.3f}. CONTROL, best elsewhere {elsewhere:.3f}")
    print(f"   lowest likeness {min(best):.3f}; highest at any other place {max(others):.3f}")
    print(f"   different characters: {len(found)} of 36. Clips that differ from the transcript: "
          f"{len(wrong)}")
    if sorted(found) != sorted(CHARACTERS[:36]):
        sys.exit("   Not all 36 characters were found, so the next test cannot be made.")
    shared_noise(found, reading)
    missing_pitches(reading_file)


def read_numbered(table):
    """{number of the clip: character} from a text of characters or a table with the columns
    "number" and "transcript". The character at place 0 belongs to clip 0."""
    if table.endswith(".txt"):
        with open(table, encoding="utf-8") as file:
            return dict(enumerate(file.read().strip()))
    with open(table, encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    return {int(row["number"]): row["transcript"] for row in rows} if "transcript" in rows[0] else {}


def compare_numbers(named, numbered):
    """`named` holds the number in each title and the character that was heard."""
    for step, title in ((0, "the same as in the list"), (1, "CONTROL, the list moved by one place")):
        pairs = [(heard, numbered[number + step]) for number, heard in named
                 if len(numbered.get(number + step, "")) == 1 and heard != "."]
        print(f"{title}: {sum(a == b for a, b in pairs):,} of {len(pairs):,}")
        if not step:
            wrong = [(number, heard, numbered[number]) for number, heard in named
                     if number in numbered and heard not in (".", numbered[number])]
            for number, heard, listed in wrong[:10]:
                print(f"   clip {number}: heard {heard}, listed {listed}")


def name_clips(folder, table, reading, words):
    clips = [name for name in sorted(os.listdir(folder)) if name.endswith((".mp4", ".webm",
                                                                           ".mkv"))]
    listed, named = {}, []
    numbered = read_numbered(table) if table else {}
    if table and not numbered:
        with open(table, encoding="utf-8", newline="") as file:
            listed = {row["youtube_id"]: row["char"] for row in csv.DictReader(file)}
    text, best, others, agree, compared = "", [], [], 0, 0
    for name in clips:
        character, _, _, likeness, elsewhere = locate(load_sound(os.path.join(folder, name)),
                                                      reading, words)
        text += character
        number = re.search(r"(\d+)\.\w+$", name)              # the number at the end of the title
        if number:
            named.append((int(number.group(1)), character))
        if character not in ".?":
            best.append(likeness)
            others.append(elsewhere)
        address = os.path.splitext(name)[0][-11:]
        if address in listed:
            sign = {"silence": ".", "ABC": "+", CHARACTERS[:36]: "*"}.get(listed[address],
                                                                          listed[address])
            compared += 1
            agree += character == (sign if len(sign) == 1 else "?")
    print(f"{len(clips)} clips, in the order of their names:")
    print("\n".join(text[start:start + 80] for start in range(0, len(text), 80)))
    if best:
        print(f"lowest likeness of a clip that was named {min(best):.3f}. CONTROL, highest at "
              "any other "
              f"place {max(others):.3f}")
    if numbered:
        compare_numbers(named, numbered)
    elif table:
        print(f"the same as in the transcript: {agree} of {compared}")


def main(arguments):
    if len(arguments) > 2 or "-h" in arguments or "--help" in arguments:
        sys.exit(print(__doc__))
    if arguments and not os.path.isdir(arguments[0]) or (
            arguments[1:] and not os.path.isfile(arguments[1])):
        sys.exit("There is no such folder or table here. Run the program with -h for help.")
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: "
                 "https://ffmpeg.org")
    reading_file = fetch(*READING)
    reading = load_sound(reading_file)
    words = find_words(reading)
    print(f"the reading: {len(reading) / RATE:.1f} seconds, {len(words)} separate sounds")
    if len(words) != len(CHARACTERS):
        sys.exit("There should be 37: 36 characters and a noise at the end.")
    if arguments:
        name_clips(arguments[0], arguments[1] if arguments[1:] else None, reading, words)
    else:
        test_36_clips(reading_file, reading, words)


if __name__ == "__main__":
    main(sys.argv[1:])
