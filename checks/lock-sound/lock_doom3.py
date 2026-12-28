"""Shows that the left side of LOCK's sound plays the program of the game Doom 3, backward.
Written to be read.

    python3 lock_doom3.py DOOM3.exe             fetches LOCK (43 MB) and compares the two
    python3 lock_doom3.py DOOM3.exe LOCK.mkv    the same with a copy of LOCK already there

LOCK comes from the Internet Archive. The program does NOT fetch DOOM3.exe, only reads the
reader's own copy as a list of numbers, never runs it, and prints nothing from it.

WHERE THE FILE IS LAWFULLY FOUND. The publisher gave out the patch 1.3.1 for Doom 3 free of
charge. It is at
     https://archive.org/details/Doom_3_1.3.1
and holds DOOM3.exe (5,836,800 bytes). 7-Zip, a free program, unpacks the installer without running
it: 7z e DOOM3-1.3.1.exe DOOM3.exe. A copy of the game with this patch has the same file.

HOW. At several moments two short pieces of the sound are read, one a little after the other. Each
is laid on every place of the file, and the place where it fits best is noted. If the sound is
this file, the second piece must fit exactly as many bytes further on as were played in between.

GIVEN. One byte lasts 32.697826 of LOCK's 48,000 samples a second. The program of another game,
Hearthstone, is played at the same time and is louder in the first minutes. It is not taken out
here, so early pieces may fail.

EXPECTED. The two pieces agree at 14 of 20 times, and at none if the pieces are not reversed.
Where the file holds long runs of zeros or equal rows, no single place is best, and the answer is
"no". Needs Python 3, numpy and ffmpeg.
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

PACKED = ("https://archive.org/download/unfavorable-semicircle-archive/"
          "Unfavorable%20Semicircle%20Archive.rar/")
# path in the packed archive, name here, and the checksum (CRC-32) it states
VIDEOS = {
    "LOCK": ("Unfavorable Semicircle Archive/First Youtube/\u2650LOCK.mkv",
             "LOCK.mkv", "8272544b"),
}
SECONDS = list(range(300, 1620, 66))
# SHA-256: name, the video in which it is heard, and at which seconds to look
FILES = {
    "0582aa5652a3eda51d82d6afea0f7df11a35e4dcd5b764223efb545c6c2307a8":
        ("DOOM3.exe 1.3.1", ["LOCK"], SECONDS),
}
VALUES_A_SECOND = 48000 / 32.697826      # bytes of the file that are played in one second: 1,468
SAMPLES_A_SECOND = 48000         # samples of the sound read for this
CHANNEL = "pan=mono|c0=c0"       # the left side
HELD = 0.5                       # the share of a byte's time over which its height is averaged
DIRECTION = -1                   # the file is played from its last byte to its first
PIECE = 4096                     # values in one piece of the sound
# values from the beginning of one piece to the beginning of its partner
APART = 6000
NEIGHBOURS = 9                   # for removing slow changes, see remove_slow_changes()


# -------------------------------------------------------------- The reader's own copy of the file

def recognise(name):
    """A SHA-256 is a number calculated from a whole file. Two different files do not have the
    same one."""
    with open(name, "rb") as file:
        data = file.read()
    found = hashlib.sha256(data).hexdigest()
    if found not in FILES:
        print(f"{name} is not one of the files that were identified in the sound.")
        print(f"   its SHA-256: {found}")
        for expected, (public_name, _, _) in FILES.items():
            print(f"   expected:    {expected}, {public_name}")
        sys.exit("It may be another version. Nothing was compared.")
    return data, FILES[found]


# ------------------------------------------------------------------ From the video to numbers

def file_to_numbers(data):
    """A sound program takes each byte, a number from 0 to 255, for one height of the wave."""
    return data.astype(np.float32)


def remove_slow_changes(numbers):
    """A video does not keep very low tones, so the level of the sound wanders. Each number is
    therefore replaced by its difference from the average of the nine around it, in the sound and
    in the file.
    """
    places = len(numbers) - NEIGHBOURS + 1
    average = np.zeros(places, np.float32)
    for step in range(NEIGHBOURS):
        average += numbers[step:step + places] / np.float32(NEIGHBOURS)
    result = np.zeros(len(numbers), np.float32)
    edge = NEIGHBOURS // 2
    result[edge:-edge] = numbers[edge:-edge] - average
    return result


def read_piece(video, second):
    """The heights of the wave, one for each byte, from this second on."""
    needed = int((PIECE + 4) * SAMPLES_A_SECOND / VALUES_A_SECOND)
    # ffmpeg jumps to five seconds before the piece and plays from there, which makes the start
    # exact. One second more than needed is read, because some videos have short gaps in their
    # sound
    early = min(second, 5)
    command = ["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{second - early:.6f}", "-i", video,
               "-ss", f"{early:.6f}", "-t", f"{needed / SAMPLES_A_SECOND + 1:.6f}",
               "-map", "0:a:0",
               "-af", CHANNEL, "-ar", str(SAMPLES_A_SECOND), "-f", "f32le", "-"]
    result = subprocess.run(command, stdout=subprocess.PIPE)
    samples = np.frombuffer(result.stdout, "<f4").astype(float)[:needed]
    if result.returncode or len(samples) < needed:
        sys.exit(f"ffmpeg could not read the sound of {video!r} at {second:.0f} seconds.")
    sums = np.concatenate([[0], np.cumsum(samples)])

    def average_between(begin, end):
        """The average height from `begin` to `end`, both counted in bytes."""
        per_byte = SAMPLES_A_SECOND / VALUES_A_SECOND
        places = np.arange(len(sums))
        total = np.interp(end * per_byte, places, sums) - np.interp(begin * per_byte, places, sums)
        return total / ((end - begin) * per_byte)

    # It is not known where in the piece a byte begins. At the right moment the heights are fully
    # formed and differ most from each other. Between two bytes they are blurred, and differ less
    number = np.arange(PIECE)
    readings = [average_between(number + moment, number + moment + HELD)
                for moment in np.arange(0, 1, 1 / 16)]
    return remove_slow_changes(max(readings, key=np.std))


# ------------------------------------------------------------------ The search

def search(pieces, file_numbers):
    """Lays every piece on every place of the file. Returns for each piece the best place and its
    likeness, where 1 is identical and 0 unrelated. To save time all places are calculated at once
    by Fourier transforms, for a million bytes of the file after another.
    """
    size = 2 ** 20
    pieces = np.stack([piece / np.linalg.norm(piece) for piece in pieces])
    spectra = np.conj(np.fft.rfft(pieces, size))
    best = [(-1.0, 0)] * len(pieces)
    for start in range(0, len(file_numbers) - PIECE + 1, size - PIECE):
        part = file_numbers[start:start + size].astype(float)
        energy = np.concatenate([[0], np.cumsum(part ** 2)])
        # empty places count as 1
        length = np.sqrt(np.maximum(energy[PIECE:] - energy[:-PIECE], PIECE))
        spectrum = np.fft.rfft(part, size)
        for number in range(len(pieces)):
            products = np.fft.irfft(spectrum * spectra[number], size)[:len(length)]
            likeness = products / length
            place = int(np.argmax(likeness))
            best[number] = max(best[number], (float(likeness[place]), start + place))
    return best


# ------------------------------------------------------------------ The test

def compare(video, file_numbers, seconds):
    """At each of the given seconds two pieces are read, the second a little later. Each is
    sought in the whole file by itself. If the file is really played, the second must lie exactly
    as many bytes further on as were played in between. Pieces that fit by luck would lie
    anywhere.
    """
    gap = APART / VALUES_A_SECOND
    starts = [second + part * gap for second in seconds for part in (0, 1)]
    pieces = [read_piece(video, start) for start in starts]
    played = search([piece[::DIRECTION] for piece in pieces], file_numbers)
    wrong_way = search([piece[::-DIRECTION] for piece in pieces], file_numbers)

    print("     time      best place of piece 1        and of piece 2, back by      "
          "not reversed")
    agree = agree_wrong = 0
    for i, second in enumerate(seconds):
        (score, place), (next_score, next_place) = played[2 * i:2 * i + 2]
        moved = (next_place - place) * DIRECTION
        fits = abs(moved - APART) <= 2
        agree += fits
        (wrong_score, wrong_place), (wrong_next, wrong_next_place) = wrong_way[2 * i:2 * i + 2]
        agree_wrong += abs((wrong_next_place - wrong_place) * -DIRECTION - APART) <= 2
        print(f"   {int(second // 60):3d}:{second % 60:02.0f}   "
              f"byte {place:11,} at {score:.2f}     "
              f"{moved:+12,} at {next_score:.2f}   {'yes' if fits else 'no '}      "
              f"{wrong_score:.2f} and {wrong_next:.2f}")
    print(f"   the two pieces lie {APART:,} bytes apart, as they must, at {agree} of "
          f"{len(seconds)} times")
    print(f"   CONTROL, the pieces not reversed: at {agree_wrong} of {len(seconds)} times")


def main(file_name, video=None):
    data, (public_name, videos, seconds) = recognise(file_name)
    print(f"{file_name} is {public_name}, {len(data):,} bytes\n")
    file_numbers = remove_slow_changes(file_to_numbers(np.frombuffer(data, np.uint8)))
    for key in videos:
        name = video or download(key)
        print(f"{key}, {VALUES_A_SECOND:.4g} bytes a second")
        compare(name, file_numbers, seconds)
        print()
        if video:
            break
    print(f"By luck two places would lie {APART:,} bytes apart about once in "
          f"{len(data) // 5:,} times,\nso every \"yes\" shows that this file is played there.")


def download(key):
    """Fetches the video, unless it is in the folder already, and compares its checksum."""
    path, name, checksum = VIDEOS[key]
    if not os.path.exists(name):
        address = PACKED + urllib.parse.quote(path, safe="")
        print(f"downloading {address}", flush=True)
        try:
            urllib.request.urlretrieve(address, name + ".part")
        except OSError as error:
            sys.exit(f"The download failed: {error}\n"
                     "The video can be saved by hand from that address.")
        os.rename(name + ".part", name)
    with open(name, "rb") as file:
        if f"{zlib.crc32(file.read()):08x}" != checksum:
            sys.exit(f"{name} is not the video expected. Delete it and try again.")
    return name


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3) or sys.argv[1] in ("-h", "--help"):
        sys.exit(__doc__)
    for name in sys.argv[1:]:
        if not os.path.isfile(name):
            sys.exit(f"There is no file {name!r}. Run the program without a file name for help. "
                     "It says"
                     "\nwhere the file can be found. Without it nothing can be compared.")
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: "
                 "https://ffmpeg.org")
    if len(sys.argv) == 3:
        with open(sys.argv[2], "rb") as file:
            checksum = f"{zlib.crc32(file.read()):08x}"
        if checksum not in [entry[-1] for entry in VIDEOS.values()]:
            print("NOTE: this is not the copy of the video that the published figures come "
                  "from. They may differ.")
    main(*sys.argv[1:])
