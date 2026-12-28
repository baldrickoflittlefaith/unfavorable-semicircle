"""Finds the blocks of an old MP3 in a soundtrack, with the filters of MP3 itself. Written to be read.

    python3 mp3_blocks.py VIDEO [VIDEO ...]
    python3 mp3_blocks.py --make-mp3 VIDEO      the control: the same sound, first made an MP3

HOW. An MP3 cuts a sound into blocks of 576 heights and turns each block into 576 strengths, one
for each pitch. To save room it rounds them coarsely, so that many weak ones become zero. If the
finished sound is cut and turned in the same way again, and the cuts lie where they lay in the
MP3, the zeros come back as very small strengths. If the cuts lie anywhere else, they do not. The
program therefore tries all 576 places where the cuts can lie, and measures how small the
strengths are: the mean of -log(strength), over 1,000 blocks (13 seconds) and the pitches from
3,700 to 18,400 hertz. No sound is encoded again. The filters are those of the MP3 standard
(ISO/IEC 11172-3), written out below.

THE SCORE is by how many spreads the best place exceeds the mean of all others. The usual pattern
of the filters themselves, which returns every 64 places, is taken off first.

TWO STRETCHES. The program takes the 13 seconds with the least silence from the first and from
the second half of what is heard. A sound counts as a former MP3 if both reach the mark and give
the same place, or one beside it. By chance the second would do so in 3 of 576 cases.

THE MARK was set beforehand on other sounds (analysis/mp3-survey/CHECKS.txt): 550 pieces of music
and speech that had never been MP3s reached 5.7 at most after YouTube's sound format for WebM, and
the mark is 6. In MP4 files the format itself leaves traces: there 1,060 pieces reached 9.3, and
the mark is 10.3.

GIVEN. That the MP3 had 44,100 heights a second and was not changed in speed afterward. An MP3 of
192,000 bits a second or more leaves almost no trace. A low score therefore decides nothing.

EXPECTED: see the table in checks.tsv. CONTROLS: the second best place, at least 4 places away from
the best and from the places 192 and 384 later, which can show as well because MP3 cuts some
blocks into three parts; the music of ⊕RATE, which gives no trace; and the same music made an MP3
of 128,000 bits a second by this program and stored once more as in WebM, which gives a clear one.

Needs Python 3, numpy, ffmpeg and video_steps.py in the same folder. About a minute a stretch.
"""
import os
import subprocess
import sys
import tempfile

import numpy as np

from video_steps import check_files

RATE, BLOCK, BLOCKS = 44100, 576, 1000
LENGTH = (BLOCKS + 6) * BLOCK                      # heights that one stretch needs
LOW, HIGH = 96, 480                                # pitches: number x 38.3 hertz

# The first half of the 512 weights of MP3's filter, times 65,536 (table D.1 of the standard)
WEIGHTS = """
0 -1 -1 -1 -1 -1 -1 -2 -2 -2 -2 -3 -3 -4 -4 -5 -5 -6 -7 -7 -8 -9 -10 -11 -13 -14 -16 -17 -19 -21
-24 -26 -29 -31 -35 -38 -41 -45 -49 -53 -58 -63 -68 -73 -79 -85 -91 -97 -104 -111 -117 -125 -132
-139 -147 -154 -161 -169 -176 -183 -190 -196 -202 -208 213 218 222 225 227 228 228 227 224 221 215
208 200 189 177 163 146 127 106 83 57 29 -2 -36 -72 -111 -153 -197 -244 -294 -347 -401 -459 -519
-581 -645 -711 -779 -848 -919 -991 -1064 -1137 -1210 -1283 -1356 -1428 -1498 -1567 -1634 -1698
-1759 -1817 -1870 -1919 -1962 -2001 -2032 -2057 -2075 -2085 -2087 -2080 -2063 2037 2000 1952 1893
1822 1739 1644 1535 1414 1280 1131 970 794 605 402 185 -45 -288 -545 -814 -1095 -1388 -1692 -2006
-2330 -2663 -3004 -3351 -3705 -4063 -4425 -4788 -5153 -5517 -5879 -6237 -6589 -6935 -7271 -7597
-7910 -8209 -8491 -8755 -8998 -9219 -9416 -9585 -9727 -9838 -9916 -9959 -9966 -9935 -9863 -9750
-9592 -9389 -9139 -8840 -8492 -8092 -7640 -7134 6574 5959 5288 4561 3776 2935 2037 1082 70 -998
-2122 -3300 -4533 -5818 -7154 -8540 -9975 -11455 -12980 -14548 -16155 -17799 -19478 -21189 -22929
-24694 -26482 -28289 -30112 -31947 -33791 -35640 -37489 -39336 -41176 -43006 -44821 -46617 -48390
-50137 -51853 -53534 -55178 -56778 -58333 -59838 -61289 -62684 -64019 -65290 -66494 -67629 -68692
-69679 -70590 -71420 -72169 -72835 -73415 -73908 -74313 -74630 -74856 -74992 75038
"""


def filter_weights():
    """All 512 weights: the second half mirrors the first, with other signs."""
    first = np.array(WEIGHTS.split(), float)
    whole = np.zeros(512)
    whole[:257] = first
    for i in range(1, 256):
        whole[512 - i] = first[i] if i % 64 == 0 else -first[i]
    return whole / 75038 / 32


FILTER = filter_weights()
BANDS = np.cos((2 * np.arange(32)[:, None] + 1) * (np.arange(64) - 16) * np.pi / 64)
FINE = (np.cos(np.pi / 72 * (2 * np.arange(36)[:, None] + 19) * (2 * np.arange(18) + 1))
        * np.sin(np.pi / 36 * (np.arange(36)[:, None] + 0.5)))
MIRROR = np.array([-.6, -.535, -.33, -.185, -.095, -.041, -.0142, -.0037])
KEEP, CROSS = 1 / np.sqrt(1 + MIRROR ** 2), MIRROR / np.sqrt(1 + MIRROR ** 2)


def coarse_bands(heights, start, steps):
    """MP3's first filter: 32 bands of pitch, one value of each for every 32 heights."""
    ends = start + 511 + 32 * np.arange(steps)[:, None]
    pieces = heights[ends - np.arange(512)] * FILTER
    return pieces.reshape(steps, 8, 64).sum(axis=1) @ BANDS.T


def strengths(bands):
    """MP3's second filter: 18 pitches inside each band, from 36 values that overlap by half."""
    bands = bands[:18 * (BLOCKS + 1)].copy()
    bands[1::2, 1::2] *= -1
    pieces = bands[18 * np.arange(BLOCKS)[:, None] + np.arange(36)]
    found = np.tensordot(pieces, FINE, (1, 0))
    for j in range(8):                             # the step against mirrored tones
        below, above = found[:, :-1, 17 - j].copy(), found[:, 1:, j].copy()
        found[:, :-1, 17 - j] = below * KEEP[j] + above * CROSS[j]
        found[:, 1:, j] = above * KEEP[j] - below * CROSS[j]
    return found.reshape(BLOCKS, BLOCK)


def try_all_places(heights):
    """The score of the best place, that place, and the score of the best one far from it."""
    small = np.zeros(BLOCK)
    for first in range(32):
        bands = coarse_bands(heights, first, 18 * (BLOCKS + 3))
        for later in range(18):
            values = strengths(bands[later:])[:, LOW:HIGH]
            small[first + 32 * later] = -np.log(np.abs(values) + 1e-7).mean()
    around = [np.median(np.take(small, range(i - 12, i + 13), mode="wrap")) for i in range(BLOCK)]
    clear = (small - around).reshape(9, 64)
    clear = (clear - np.median(clear, axis=0)).ravel()
    best = int(clear.argmax())
    far = np.abs((np.arange(BLOCK) - best + 288) % BLOCK - 288) > 3
    middle, spread = clear[far].mean(), clear[far].std()
    thirds = np.abs((np.arange(BLOCK) - best + 96) % 192 - 96) > 3
    return (clear[best] - middle) / spread, best, (clear[thirds].max() - middle) / spread


def pieces_of(file):
    """The sound, both sides added, in pieces of 1,000 blocks. A video of ten hours would
    otherwise fill the memory."""
    command = ["ffmpeg", "-nostdin", "-v", "error", "-i", file, "-map", "0:a:0", "-ac",
               "1", "-ar", str(RATE), "-f", "f32le", "-"]
    with subprocess.Popen(command, stdout=subprocess.PIPE) as process:
        while data := process.stdout.read(4 * BLOCK * 1000):
            yield np.frombuffer(data[:len(data) // 4 * 4], "<f4")


def stretches(file):
    """Where the two stretches with the least silence begin, one in each half of what is heard,
    and their heights. The sound is read twice from its beginning, so that every place is exact."""
    loud = np.concatenate([np.ptp(p[:len(p) // BLOCK * BLOCK].reshape(-1, BLOCK), axis=1) >= 0.002
                           for p in pieces_of(file)])
    need, filled_to = LENGTH // BLOCK, np.r_[0, np.cumsum(loud)]
    if filled_to[-1] < 2 * need:
        sys.exit("The sound is too short for two stretches of 13 seconds.")
    half = int(np.searchsorted(filled_to, filled_to[-1] / 2))
    begins = []
    for begin, end in ((0, half), (half, len(loud))):
        starts = np.arange(begin, end - need + 1)
        filled = filled_to[starts + need] - filled_to[starts]
        best = starts[filled == filled.max()]
        begins.append(int(best[len(best) // 2]) * BLOCK)
    cut, at = [[], []], 0
    for piece in pieces_of(file):
        for k, begin in enumerate(begins):
            part = piece[max(0, begin - at):max(0, begin + LENGTH - at)]
            if len(part):
                cut[k].append(part)
        at += len(piece)
    return [(begin / RATE, np.concatenate(c).astype(float)) for begin, c in zip(begins, cut)]


def as_former_mp3(video, folder):
    """The control: 10 minutes of the sound made an MP3 and then stored as in WebM."""
    mp3, webm = os.path.join(folder, "a.mp3"), os.path.join(folder, "a.webm")
    run = ["ffmpeg", "-nostdin", "-v", "error", "-i"]
    subprocess.run([*run, video, "-vn", "-t", "600", "-ar", str(RATE), "-ac", "1", "-c:a",
                    "libmp3lame", "-b:a", "128k", mp3], check=True)
    subprocess.run([*run, mp3, "-c:a", "libvorbis", "-b:a", "128k", webm], check=True)
    return webm


def examine(file):
    """Prints the scores of both stretches and what follows from them."""
    mark = 6.0 if file.endswith(".webm") else 10.3
    results = []
    for begin, piece in stretches(file):
        score, place, second = try_all_places(piece)
        results.append((score, place))
        print(f"   from {begin:8,.1f} s: score {score:5.1f} at place {place:3}; "
              f"CONTROL, best place elsewhere {second:4.1f}", flush=True)
    apart = abs((results[0][1] - results[1][1] + 288) % BLOCK - 288)
    if min(score for score, _ in results) >= mark and apart < 2:
        print(f"   Both reach the mark of {mark} at the same place: a former MP3")
    else:
        print(f"   They do not both reach the mark of {mark} at one place: no trace")


def main(videos, make_mp3):
    for video in videos:
        print(video + (", first made an MP3 by this program" if make_mp3 else ""), flush=True)
        with tempfile.TemporaryDirectory() as folder:
            examine(as_former_mp3(video, folder) if make_mp3 else video)


if __name__ == "__main__":
    names = [name for name in sys.argv[1:] if not name.startswith("--")]
    check_files(names, __doc__)
    main(names, "--make-mp3" in sys.argv)
