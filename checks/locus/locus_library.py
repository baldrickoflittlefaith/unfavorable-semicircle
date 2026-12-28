"""Shows that LOCUS 3 and eight other videos of LOCUS play the program library libcef.dll as sound,
and that LOCUS 2 plays the launcher of a game. Written to be read.

    python3 locus_library.py libcef.dll         fetches LOCUS 3 (133 MB) and compares the two
    python3 locus_library.py libcef.dll VIDEO   the same with a copy of the video already there
    python3 locus_library.py CNC3.exe [VIDEO]   the launcher, in LOCUS 2 (fetched if not there)

LOCUS 3 comes from the Internet Archive. The program does NOT fetch libcef.dll, only reads the
reader's own copy as a list of numbers, never runs it, and prints nothing from it.

WHERE THE FILE IS LAWFULLY FOUND. Epic Games gives out the server of the game Unreal Tournament
free of charge. The ZIP file (1.4 GB) holds it as
     WindowsServer/Engine/Binaries/ThirdParty/CEF3/Win64/libcef.dll  (73,048,064 bytes)
     https://s3.amazonaws.com/unrealtournament/ShippedBuilds/%2B%2BUT%2BRelease-Next-CL-3361702/
     UnrealTournament-Server-XAN-3361702-Win64.zip      (one address, written here in two lines)

Nine soundtracks play it: those of LOCUS 0, 1, 3, 4, 8, 9, 12, 13 and 15, which can be named as
VIDEO. CNC3.exe (1,111,304 bytes) belongs to the game Command & Conquer 3. The publisher's update
1.09, CNC3_patch109_english.exe, holds it. It opens with the free program 7-Zip.

HOW. At several moments two short pieces of the sound are read, one a little after the other. Each
is laid on every place of the file, and the place where it fits best is noted. If the sound is
this file, the second piece must fit exactly as many bytes further on as were played in between.

CONTROL WITH A WRONG FILE. Any other file may be named in place of libcef.dll, best one of about the
same size. The program then says that it is not the file, and compares it all the same. For the
places at which CNC3.exe is heard, a copy of LOCUS 2 is named behind it.

GIVEN. 180 bytes a second, and the scale of heights. The maker opened the file as sound, saved it
as a WAV file, and opened that again as A-law, a telephone format in which each byte stands for
one height by a published table. A byte of the library therefore became two heights: its own,
which is read here, and one that holds only the faint noise added by the sound editor.

EXPECTED. The two pieces agree at 8 of 8 times, at a likeness of about 0.9. Backward they agree
at none. The launcher in LOCUS 2 gives 8 of 8 as well, at 0.95 to 0.99.
Which program the maker took the file from cannot be seen: the same file sounds the same.
Needs Python 3, numpy and ffmpeg.
"""
import hashlib
import os
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request

import numpy as np

ADDRESS = "https://archive.org/download/unfavorablesemicircle_201912/youtube2/"
# name in the archive, and the checksum (SHA-1) that the archive states
VIDEOS = {
    "LOCUS 3": ("\u2650LOCUS 3-sQApUD4U2Hc.webm", "db9d180a799316c3f827fc0298d3079981e15f63"),
    "LOCUS 2": ("\u2650LOCUS 2-P7AJOCrJJMc.webm", "514d45dca1ff25c730abc04b75d378e9b4b0097d"),
}
SECONDS = list(range(1000, 26000, 3400))
# SHA-256: name, the video in which it is heard, and at which seconds to look
FILES = {
    "78ce71042e1582dc9a0822138a1553495b9febe635674b40cf45ebc261593dfb":
        ("libcef.dll 3.2623.1395 as shipped by Epic Games",
         ["LOCUS 3"], SECONDS),
    "ea6c9209c1888dd69982ac1d7723ed24a8527b24f5c7ace2515cfd9b000dadcc":
        ("CNC3.exe, the launcher of the game Command & Conquer 3, from its update 1.09",
         ["LOCUS 2"], list(range(14000, 19900, 800))),
}
VALUES_A_SECOND = 180            # bytes of the file that are played in one second
SAMPLES_A_SECOND = 2880          # samples of the sound read for this
CHANNEL = "pan=mono|c0=c0"
# The share of a byte's time over which its height is averaged. It is short, because the second
# half of that time belongs to the other height, which holds only noise
HELD = 0.1
DIRECTION = 1                    # the file is played forwards
PIECE = 4096                     # values in one piece of the sound
# values from the beginning of one piece to the beginning of its partner
APART = 6000
NEIGHBOURS = 9                   # for removing slow changes, see remove_slow_changes()


# -------------------------------------------------------------- The reader's own copy of the file

def recognise(name, allow_others=False):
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
        if not allow_others:
            sys.exit("It may be another version. Nothing was compared.")
        print("It is compared all the same, as a CONTROL. It should agree at none of the times. If "
              "it agrees\nat many, it is another version of the file, or holds the same data.\n")
        return data, None
    return data, FILES[found]


# ------------------------------------------------------------------ From the video to numbers

def a_law(byte):
    """The height that the telephone format A-law (ITU standard G.711) gives to a byte."""
    byte ^= 0x55                             # every second bit is stored inverted
    # which of eight ranges the height lies in, each twice as wide
    segment = byte >> 4 & 7
    step = byte & 15                         # which of 16 steps within the range
    height = 2 * step + 1 if segment == 0 else (2 * step + 33) << (segment - 1)
    return height if byte & 128 else -height


def file_to_numbers(data):
    """The height that is heard for each byte. A WAV file of 16 bits stores heights around 0, but
    a byte is counted from 0 to 255 with silence at 128. That turns its highest bit, which is what
    "^ 128" does.
    """
    table = np.array([a_law(byte ^ 128) for byte in range(256)], np.float32)
    return table[data]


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

    print("     time      best place of piece 1        and of piece 2, further by   "
          "backwards")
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
    print(f"   CONTROL, the pieces read backward: at {agree_wrong} of {len(seconds)} times")


def main(file_name, video=None):
    data, entry = recognise(file_name, allow_others=True)
    if len(data) < 100000:
        sys.exit(f"{file_name} has only {len(data):,} bytes. At least 100,000 are needed.")
    wrong_file = entry is None
    if wrong_file:                       # it is laid on the video at the times of the true file
        key = "LOCUS 2" if video and "LOCUS 2-" in video else "LOCUS 3"
        entry = next((os.path.basename(file_name), videos, seconds)
                     for _, videos, seconds in FILES.values() if key in videos)
    public_name, videos, seconds = entry
    print(f"{file_name} is {public_name}, {len(data):,} bytes\n")
    file_numbers = remove_slow_changes(file_to_numbers(np.frombuffer(data, np.uint8)))
    for key in videos:
        name = video or download(key)
        print(f"{key}, {VALUES_A_SECOND:.4g} bytes a second")
        compare(name, file_numbers, seconds)
        print()
        if video:
            break
    if wrong_file:
        print("CONTROL RUN. This was not a file named on the page.")
        return
    print(f"By luck two places would lie {APART:,} bytes apart about once in "
          f"{len(data) // 5:,} times,\nso every \"yes\" shows that this file is played there.")


def download(key):
    """Fetches the video, unless it is in the folder already, and compares its checksum."""
    name, sha1 = VIDEOS[key]
    if not os.path.exists(name):
        address = ADDRESS + urllib.parse.quote(name)
        print(f"downloading {address}", flush=True)
        try:
            urllib.request.urlretrieve(address, name + ".part")
        except OSError as error:
            sys.exit(f"The download failed: {error}\n"
                     "The video can be saved by hand from that address.")
        os.rename(name + ".part", name)
    with open(name, "rb") as file:
        if hashlib.sha1(file.read()).hexdigest() != sha1:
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
            checksum = hashlib.sha1(file.read()).hexdigest()
        if checksum not in [entry[-1] for entry in VIDEOS.values()]:
            print("NOTE: this is not the copy of the video that the published figures come "
                  "from. They may differ.")
    main(*sys.argv[1:])
