"""Shows that the left side of LOCK's sound plays the program of the game Hearthstone, backward.
Written to be read.

    python3 lock_hearthstone.py Hearthstone.exe LOCK.mkv

LOCK (43 MB) is fetched with get_files.py and files.tsv. The program does NOT fetch
Hearthstone.exe. It only reads the reader's own copy as a list of numbers, never runs it, and
prints nothing from it.

WHERE THE FILE IS LAWFULLY FOUND. It is the file of the game's Windows version of June 12, 2015,
build 9166, with 11,631,664 bytes. The publisher's update server gives it out in four parts, in
     http://dist.blizzard.com.edgesuite.net/hs-pod/beta/NA/4944.direct/base-Win.MPQ
and in the updates to 8416, 8834 and 9166 beside it. mpq_member.py and mpq_patch.py, which the
page offers with their commands, take the parts out and put them together. A copy of the game from
that month has the same file. Other builds agree only in part.

HOW. A sound program takes each byte of the file, a number from 0 to 255, for one height of the
wave. Every 40 seconds, four seconds of the sound are read, one height for each byte, and laid on
every place of the file. The best place is noted.

GIVEN. That one byte lasts 32 samples of LOCK's 48,000 a second, so that 1,500 bytes are played in
a second. Nothing is given about the places. If the file is played backward from beginning to end,
all places lie on one line: byte = START - 1,500 x seconds. START is worked out from the places.

CONTROL. The same pieces not reversed. They have the same pitches and loudness.

EXPECTED. 38 of the 40 pieces lie on one line, within one byte, with START = 11,236,452. Not
reversed, no two do. Pieces fail where the file holds long runs of zeros, which make no sound, or
equal rows, which fit in many places. DOOM3.exe is played at the same time (lock_doom3.py) and is
not taken out here, which lowers the likeness.

Needs Python 3, numpy and ffmpeg.
"""
import hashlib
import os
import shutil
import subprocess
import sys

import numpy as np

SHA1 = "3bba35fad206ef5cdd44049a378bf63e4ad82562"         # Hearthstone.exe, build 9166
SAMPLES_A_SECOND = 48000
SAMPLES_A_BYTE = 32
BYTES_A_SECOND = SAMPLES_A_SECOND // SAMPLES_A_BYTE       # 1,500
SECONDS = range(50, 1650, 40)                             # when a piece begins
PIECE = 4 * BYTES_A_SECOND                                # bytes in a piece of four seconds
NEAR = 1                                                  # bytes by which a place may miss the line


def read_heights(video):
    """The left side of the sound, one height for each byte: the average of its 32 samples."""
    result = subprocess.run(
        ["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:a:0", "-af",
         "pan=mono|c0=c0", "-ar", str(SAMPLES_A_SECOND), "-f", "f32le", "-"],
        stdout=subprocess.PIPE)
    samples = np.frombuffer(result.stdout, "<f4")
    if result.returncode or not len(samples):
        sys.exit(f"ffmpeg could not read the sound of {video!r}.")
    whole = len(samples) // SAMPLES_A_BYTE * SAMPLES_A_BYTE
    return samples[:whole].reshape(-1, SAMPLES_A_BYTE).mean(axis=1)


def without_slow_changes(numbers):
    """A video does not keep very low tones, so the level of the sound wanders. Each number is
    replaced by its difference from the average of the nine around it, in sound and file."""
    numbers = numbers.astype(np.float32)
    return numbers - np.convolve(numbers, np.ones(9, np.float32) / 9, "same")


def best_place(piece, file_numbers, spectrum, size):
    """Lays a piece on every place of the file. The likeness is 1 if both are the same and 0 if
    unrelated. All places are calculated at once, by the Fourier transform."""
    piece = piece - piece.mean()
    piece = piece / np.linalg.norm(piece)
    products = np.fft.irfft(spectrum * np.conj(np.fft.rfft(piece, size)), size)
    products = products[:len(file_numbers) - PIECE + 1]
    squares = np.r_[0, np.cumsum(file_numbers.astype(float) ** 2)]
    power = squares[PIECE:] - squares[:-PIECE]
    likeness = products / np.sqrt(np.maximum(power, PIECE))      # empty places count as 1
    place = int(np.argmax(likeness))
    return place, likeness[place]


def on_one_line(starts):
    """How many of the numbers agree within one byte, and with which."""
    counts = [(np.abs(starts - start) <= NEAR).sum() for start in starts]
    return max(counts), starts[int(np.argmax(counts))]


def main(file_name, video):
    with open(file_name, "rb") as file:
        data = file.read()
    if hashlib.sha1(data).hexdigest() != SHA1:
        print("NOTE: this is not Hearthstone.exe of build 9166. Another build agrees in part or "
              "not at all.")
    print(f"{file_name}: {len(data):,} bytes")
    file_numbers = without_slow_changes(np.frombuffer(data, np.uint8))
    size = 2 ** int(np.ceil(np.log2(len(file_numbers) + PIECE)))
    spectrum = np.fft.rfft(file_numbers, size)
    heights = without_slow_changes(read_heights(video))

    print("    time     reversed: byte  likeness        START      not reversed: likeness")
    starts, wrong_starts = [], []
    for second in SECONDS:
        begin = second * BYTES_A_SECOND
        piece = heights[begin:begin + PIECE]
        # Played backwards, the last height of the piece is the byte that comes first in the file
        place, score = best_place(piece[::-1], file_numbers, spectrum, size)
        wrong_place, wrong_score = best_place(piece, file_numbers, spectrum, size)
        starts.append(place + PIECE + begin)
        wrong_starts.append(wrong_place - begin)          # played forwards, this would be constant
        print(f"   {second // 60:2d}:{second % 60:02d}   {place:14,}   {score:.2f}   "
              f"{starts[-1]:14,}                 {wrong_score:.2f}")
    count, start = on_one_line(np.array(starts))
    wrong_count, _ = on_one_line(np.array(wrong_starts))
    print(f"\n{count} of {len(starts)} pieces lie on one line, within {NEAR} byte: "
          f"byte = {start:,} - 1,500 x seconds")
    print(f"CONTROL, not reversed: {wrong_count} of {len(starts)} "
          "(1 is the least possible, a piece alone)")
    print(f"By luck a piece would fall within {NEAR} byte of the line once in "
          f"{len(data) // (2 * NEAR + 1):,} times.")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    for name in sys.argv[1:]:
        if not os.path.isfile(name):
            sys.exit(f"There is no file {name!r}. Run the program without a file name for help.")
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: "
                 "https://ffmpeg.org")
    main(*sys.argv[1:])
