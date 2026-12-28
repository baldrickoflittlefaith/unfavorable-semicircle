"""Reads the text that is stored in the colors of videos of the third channel. Written to be read.

    python3 read_text.py marks ♐PORT.mp4 ♐RUN.mp4 ♐NODE.mp4 ♐CFO.mp4
    python3 read_text.py letters ♐NEO.mp4 ♐DIFF.webm

TWO METHODS. marks: a letter is eight black or white frames, its number in ones (white) and zeros
(black), and a gray frame stands before the next. letters: each frame is one letter. Its number
from 0 to 255 is 16 x first half + second half; red is 16 x the first half, and green (NEO) or blue
(AZO, DIFF) 16 x the second.

HOW. 1. Each frame becomes one color, the mean of its points. 2. Videos made at 25 pictures a
second and saved at 30 repeat one frame in six. The program looks for the place in each six at
which the color hardly changes, and leaves these frames out. 3. marks: the first 3,000 frames are
read from every place, and a text of four or more printable characters is printed. letters: both
halves are rounded, and the whole text is saved as NAME.txt.

GIVEN. The two methods, and for the letters that red comes first. Which other color is used is
found by the program: the one that varies, or blue if both do.

CONTROLS. marks: black and white exchanged, and CFO, a picture of the same channel without words.
letters: the halves exchanged; and the distance of the colors from the nearest multiple of 16,
which for unrelated colors is 5.66 in the middle case (the larger of two).

EXPECTED. marks: "help me", "Did you hear my song", "help" and "song", and nothing when exchanged
or in CFO. letters: 717,614 characters from NEO; 1,025 from DIFF, whose first letter is sent twice;
150,513, 149,092, 144,788 and 73,853 from AZO 1 to 4. The beginning of each text is printed. More
than 98% of the characters are of the plain kind; the others are quotation marks and accents. With
the halves exchanged about 40% are. The distance from a multiple of 16 is 1 level, and 3 in DIFF,
where 47 letters are wrong.

WHAT IT DOES NOT SHOW. That the books agree with an edition word for word, which needs that
edition, or who made the videos.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import os
import sys

import numpy as np

from video_steps import check_files, decode


def true_colours(video, count=None):
    """One color for each frame, without the repeated frames. BT.601 is the rule by which these
    videos store color. Some of the files are labeled with another."""
    limit = ["-frames:v", str(count)] if count else []
    data = decode(video, "-map", "0:v:0", "-fps_mode", "passthrough", *limit, "-vf",
                  "scale=1:1:flags=area:in_color_matrix=bt601", "-pix_fmt", "rgb24", "-f", "rawvideo")
    colours = np.frombuffer(data, np.uint8).reshape(-1, 3).astype(int)
    change = np.abs(np.diff(colours, axis=0)).max(axis=1)
    place = np.arange(1, len(colours)) % 6
    mean = np.array([change[place == p].mean() for p in range(6)])
    still = int(mean.argmin())
    if mean[still] < 0.1 * np.median(mean):
        colours = colours[np.arange(len(colours)) % 6 != still]
        print(f"{os.path.basename(video)}: number {still} of every six frames is a repeat; "
              f"{len(colours):,} frames without them")
    else:
        print(f"{os.path.basename(video)}: no repeats; {len(colours):,} frames")
    return colours


def words(signs):
    """The texts in a row of 1 (white), 0 (black) and g (between), with the frame where each begins."""
    found, begin = [], 0
    while begin < len(signs) - 9:
        text, at = "", begin
        if begin == 0 and "g" not in signs[:8]:          # RUN and NODE begin without a grey frame
            text, at = chr(int(signs[:8], 2)), 8
        while signs[at:at + 1] == "g" and len(signs) > at + 8 and "g" not in signs[at + 1:at + 9]:
            text += chr(int(signs[at + 1:at + 9], 2))
            at += 9
        text = text.rstrip("\0")
        if len(text) >= 4 and text.isascii() and text.isprintable():
            found.append((begin, text))
            begin = at
        else:
            begin += 1
    return found


def marks(video):
    colours = true_colours(video, 3000)
    signs = "".join("1" if c.min() > 200 else "0" if c.max() < 55 else "g" for c in colours)
    for begin, text in words(signs):
        print(f'   from frame {begin + 1:,}: "{text}"')
    exchanged = words(signs.translate(str.maketrans("01", "10")))
    print(f"   CONTROL, black and white exchanged: {len(exchanged)} texts")


def printable(text):
    """The share of the characters that are letters, digits, usual marks, spaces or line ends."""
    return np.mean([32 <= byte < 127 or byte in (9, 10, 13) for byte in text])


def letters(video):
    colours = true_colours(video)
    second = 1 if colours[:, 2].mean() < 5 else 2
    pair = colours[:, [0, second]]
    half = np.clip(np.rint(pair / 16), 0, 15).astype(int)
    text = (half[:, 0] * 16 + half[:, 1]).astype(np.uint8).tobytes()
    exchanged = (half[:, 1] * 16 + half[:, 0]).astype(np.uint8).tobytes()
    distance = np.median(np.abs(pair - 16 * half).max(axis=1))
    name = os.path.splitext(os.path.basename(video))[0].lstrip("\u2650") + ".txt"
    with open(name, "wb") as file:
        file.write(text)
    print(f"   red and {('', 'green', 'blue')[second]}: {len(text):,} characters, "
          f"{printable(text):.1%} printable. Saved as {name}")
    print(f"   it begins: {' '.join(text[:200].decode('utf-8', 'replace').split())[:66]}")
    print(f"   distance from the nearest step of 16, middle case: {distance:.2f}")
    print(f"   CONTROL, the halves exchanged: {printable(exchanged):.1%} printable")


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("marks", "letters"):
        sys.exit(__doc__)
    check_files(sys.argv[2:], __doc__)
    for file_name in sys.argv[2:]:
        (marks if sys.argv[1] == "marks" else letters)(file_name)
