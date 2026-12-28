"""Shows that two videos play the same recording. Written to be read.

    python3 same_sound.py holdout "HOLDOUT.webm" "RESET_STRANGE_YD-234123114.mp4"
    python3 same_sound.py                 lists the pairs that it knows, with the names of their videos

WHAT IT SHOWS. Pieces of the first sound are found again in the second, in the same order and at
the same distances. A person who plays or says something twice makes two waves that differ in
detail, so a wave that agrees closely was copied and not made again.

HOW. 1. From the first sound several pieces are taken, spread evenly over the part named in PAIRS.
2. If one sound is slower than the other, the pieces are slowed by the number named there; 1.0
means the same speed. 3. Each is laid on every place of the second sound. The measure is the
likeness (correlation): 1 is the same wave, 0 unrelated. 4. If the recording is the same, the
places lie on one line: the time in the second sound is the time in the first, times the slowing,
plus one constant. The program finds the constant that suits all pieces best, and shows how well
each piece fits there.

GIVEN. Which parts are compared, which side of the sound, the pitches compared, and the slowing.
The places are not given.

CONTROL. The same pieces played backward. They have the same pitches and loudness, so what they
score is luck.

EXPECTED. Every piece has a likeness far above that of the control.

Needs Python 3, numpy and ffmpeg. The videos are fetched with get_files.py and files.tsv.
"""
import os
import shutil
import subprocess
import sys

import numpy as np

# name: (what is compared, names of the two videos in the archives,
#        side and part of the first in seconds, side and part of the second,
#        slowing, seconds in a piece, number of pieces, lowest and highest pitch in hertz)
LEFT, RIGHT, BOTH = "c0=c0", "c0=c1", "c0=.5*c0+.5*c1"
PAIRS = {
    "holdout": ("HOLDOUT and RESET STRANGE YD",
                "HOLDOUT.webm", "RESET_STRANGE_YD-234123114.mp4",
                LEFT, (500, 2850), LEFT, (400, 2950), 1.0, 20, 7, (100, 1900)),
    "slim": ("SLIM 3 and HARVEST, left sides",
             "\u2650SLIM 3-DezMGw0g5W0.webm", "\u2650HARVEST-Zi0Xvn2AeFc.webm",
             LEFT, (378, 592), LEFT, (24000, 24800), 1.0, 8, 8, (50, 1900)),
    "slim-1": ("SLIM 1 and HARVEST, left sides",
               "\u2650SLIM 1-7aTUD2s0lDA.webm", "\u2650HARVEST-Zi0Xvn2AeFc.webm",
               LEFT, (378, 592), LEFT, (24000, 24800), 1.0, 8, 8, (50, 1900)),
    "strand": ("The end of STRAND 0 and the beginning of STRAND 1",
               "STRAND 0.mp4", "STRAND 1.mp4",
               LEFT, (37.1, 39.0), LEFT, (0, 12), 1.0, 0.25, 6, (50, 1900)),
    "belt-15-2": ("The end of BELT 15 and the beginning of BELT 2",
                  "\u2295BELT 15.mp4", "\u2295BELT 2.mp4",
                  LEFT, (333, 370), LEFT, (0, 200), 1.0, 3, 8, (50, 1900)),
    "belt-2-9": ("The end of BELT 2 and the beginning of BELT 9",
                 "\u2295BELT 2.mp4", "\u2295BELT 9.mp4",
                 LEFT, (38, 200), LEFT, (0, 370), 1.0, 3, 8, (50, 1900)),
    "handshake-dual": ("The handshake of ZUFCHO in DUAL 0",
                       "ZUFCHO-VVUJIxHRHUU.webm", "\u2650DUAL 0-cmcweRQdj1w.webm",
                       RIGHT, (3.43, 3.85), LEFT, (0, 600), 1.0, 0.25, 3, (50, 1900)),
}
RATE = 4000                          # heights a second


def read_sound(video, side, part, pitches, slowing=1.0):
    """A part of the sound, with RATE heights a second. Slowed sounds get more heights, which
    is the same as playing them longer. Only the pitches named are kept."""
    start, end = part
    result = subprocess.run(
        ["ffmpeg", "-nostdin", "-v", "error", "-ss", str(start), "-t", str(end - start),
         "-i", video, "-map", "0:a:0", "-af", f"pan=mono|{side}",
         "-ar", str(round(RATE * slowing)), "-f", "f32le", "-"], stdout=subprocess.PIPE)
    if result.returncode or not result.stdout:
        sys.exit(f"ffmpeg could not read the sound of {video!r}.")
    sound = np.frombuffer(result.stdout, "<f4").astype(float)
    spectrum = np.fft.rfft(sound)
    hertz = np.fft.rfftfreq(len(sound), 1 / RATE)
    spectrum[(hertz < pitches[0]) | (hertz > pitches[1])] = 0
    return np.fft.irfft(spectrum, len(sound))


def slide(piece, sound):
    """The likeness of a piece with every place of a sound."""
    count = len(piece)
    size = 2 ** int(np.ceil(np.log2(len(sound) + count)))
    piece = piece - piece.mean()
    products = np.fft.irfft(np.fft.rfft(sound, size) * np.conj(np.fft.rfft(piece, size)), size)
    products = products[:len(sound) - count + 1]
    sums, squares = np.r_[0, np.cumsum(sound)], np.r_[0, np.cumsum(sound ** 2)]
    power = squares[count:] - squares[:-count] - (sums[count:] - sums[:-count]) ** 2 / count
    quiet = power < power.max() * 1e-7                   # silence resembles nothing
    return np.where(quiet, 0, products / np.sqrt(np.maximum(power, 1e-12) * (piece @ piece)))


def main(pair, first_video, second_video):
    (title, _, _, first_side, first_part, second_side, second_part, slowing, seconds, pieces,
     pitches) = PAIRS[pair]
    first = read_sound(first_video, first_side, first_part, pitches, slowing)
    second = read_sound(second_video, second_side, second_part, pitches)
    count = int(seconds * slowing * RATE)
    print(f"{title}. {pieces} pieces of {seconds} s, slowed {slowing} times, laid on every place "
          f"from {second_part[0]:,} to {second_part[1]:,} s")
    print("   first video      second video    likeness   backward")
    times = np.linspace(0, len(first) - count, pieces).astype(int)     # where each piece begins
    longest = len(second) - times[-1] - count
    if longest < 1:
        sys.exit("The second sound is too short for this comparison.")
    # On a line, all pieces are displaced by the same constant. For every constant the likenesses
    # of all pieces are therefore put in one column, and the column with the highest average is
    # taken. A sound that repeats itself has several good columns; any one of them is an answer.
    lines = [-times[0], len(second) - times[-1] - count]
    forward, backward = [np.array([
        slide(first[start:start + count][::way], second)[start + lines[0]:start + lines[1]]
        for start in times]) for way in (1, -1)]
    best, chance = int(forward.mean(axis=0).argmax()), int(backward.mean(axis=0).argmax())
    constant = second_part[0] + (best + lines[0]) / RATE - first_part[0] * slowing
    for start, right, wrong in zip(times, forward[:, best], backward[:, chance]):
        time = first_part[0] + start / RATE / slowing
        print(f"   {time:10.3f} s   {time * slowing + constant:10.3f} s     {right:.3f}       "
              f"{wrong:.3f}")
    print(f"all pieces lie on one line: second = first x {slowing} {constant:+.4f} s")
    print(f"lowest likeness {forward[:, best].min():.3f}. CONTROL, the best line of the pieces "
          f"played backward: highest {backward[:, chance].max():.3f}")


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] not in PAIRS:
        sys.exit(__doc__ + "\nPairs:\n" + "\n".join(
            f"  {name}: {pair[0]}\n      {pair[1]}   {pair[2]}" for name, pair in PAIRS.items()))
    if not shutil.which("ffmpeg"):
        sys.exit("This program needs ffmpeg, a free program that decodes videos: "
                 "https://ffmpeg.org")
    for file_name in sys.argv[2:]:
        if not os.path.isfile(file_name):
            sys.exit(f"There is no file {file_name!r} in this folder.")
    main(*sys.argv[1:])
