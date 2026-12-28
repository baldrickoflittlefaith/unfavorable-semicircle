"""Finds out whether a soundtrack had been an MP3 before it was uploaded. Written to be read.

    python3 mp3_before.py VIDEO [SECOND]        SECOND is where the 10 seconds begin; usually 20

HOW. MP3 cuts a sound into blocks of 576 places and stores each block coarsely. If such a sound is
made an MP3 once more and the new blocks begin at the same places as the old ones, little is left
to lose, because the values are coarse already. If they begin anywhere else, the loss is as large
as for any sound. The program therefore encodes 10 seconds of the sound 576 times, each time
beginning one place later, and measures the loss between 3,700 and 14,000 hertz. If one single
beginning stands out, the sound has been an MP3, and this is where its blocks began. The measure
is by how many "spreads" the best beginning is better than the usual one. A spread is the usual
distance of the 576 losses from their middle.

GIVEN. That an old MP3 had 44,100 places a second. MP3s at another rate are not found, and neither
are those that were changed in speed afterward. So a negative result decides nothing.

CONTROL. The second best beginning, and a sound without the trace: ⊕RATE.

EXPECTED, in spreads, the best beginning and the second best:
    REDLOC   from 60      22.9 and 3.9        RESET STRANGE YD from 600    8.4 and 3.6
    HARVEST  from 3000    18.8 and 3.4        RELOCK           from 600    8.1 and 2.9
    HOLDOUT  from 600     29.0 and 6.3        WINGSET          from 60     5.1 and 2.3
    LONE     from 20      20.9 and 3.2        LOVE             from 40     5.0 and 1.9
    CONTROL: ⊕RATE from 60   2.9 and 2.8
The first four are clear, the others weaker. At the one place tried, this program does not show the
trace in RETIO (3.3 and 3.0), JALVINSACH (7.5 and 6.3) and the long BRILL 49999 (2.1 and 2.1),
where mp3_blocks.py, which looks for the blocks themselves, finds it clearly at two places each.

Needs Python 3, numpy, ffmpeg with the MP3 encoder LAME (libmp3lame, usually included) and
video_steps.py in the same folder. It takes two to four minutes.
"""
import subprocess
import sys

import numpy as np

from video_steps import check_files, sound

RATE = 44100
BLOCK = 576
SECONDS = 10
EDGE = 5000                                        # places left out at both ends
LOW, HIGH = 3700, 14000                            # hertz


def through_mp3(heights):
    """The sound after it was made an MP3 of 64,000 bits a second and decoded again."""
    form = ["-f", "f32le", "-ar", str(RATE), "-ac", "1"]
    mp3 = subprocess.run(["ffmpeg", "-v", "error", *form, "-i", "-", "-c:a", "libmp3lame", "-b:a",
                          "64k", "-threads", "1", "-write_xing", "1", "-f", "mp3", "-"],
                         input=heights.astype("<f4").tobytes(), stdout=subprocess.PIPE).stdout
    if not mp3:
        sys.exit("This ffmpeg has no MP3 encoder (libmp3lame).")
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "mp3", "-i", "-", *form,
                                         "-"], input=mp3, stdout=subprocess.PIPE).stdout, "<f4")


def later_by(heights, again):
    """By how many places the decoder returns the sound later."""
    size = 2 ** 20
    products = np.fft.irfft(np.fft.rfft(again, size) * np.conj(np.fft.rfft(heights, size)), size)
    return int(products[:3000].argmax())


def main(video, second):
    heights = sound(video, RATE, start=second, seconds=SECONDS + 0.1)
    if len(heights) < SECONDS * RATE + BLOCK or heights.std() < 1e-4:
        sys.exit("The sound is silent or too short there. Name another second.")
    count = SECONDS * RATE
    hertz = np.fft.rfftfreq(count - 2 * EDGE, 1 / RATE)
    band = (hertz > LOW) & (hertz < HIGH)
    later, losses = None, []
    for start in range(BLOCK):
        piece = heights[start:start + count]
        again = through_mp3(piece)
        if later is None:
            later = later_by(piece, again)
        again = again[later:later + count]
        inside = slice(EDGE, count - EDGE)
        if len(again) < count:
            again = np.pad(again, (0, count - len(again)))
        lost = np.abs(np.fft.rfft((piece - again)[inside])[band]) ** 2
        whole = np.abs(np.fft.rfft(piece[inside])[band]) ** 2
        losses.append(10 * np.log10(lost.sum() / whole.sum()))
    losses = np.array(losses)
    usual = np.median(losses)
    spread = 1.4826 * np.median(np.abs(losses - usual))
    order = losses.argsort()
    print(f"{video}, from {second:,.0f} s: usual loss {usual:.2f} dB")
    print(f"   best beginning   {order[0]:3}: {(usual - losses[order[0]]) / spread:5.1f} spreads better")
    print(f"   CONTROL, second  {order[1]:3}: {(usual - losses[order[1]]) / spread:5.1f}")


if __name__ == "__main__":
    check_files(sys.argv[1:2], __doc__)
    main(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 20.0)
