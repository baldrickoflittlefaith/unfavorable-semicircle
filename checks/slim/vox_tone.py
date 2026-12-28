"""Shows the steady tone that a computer file leaves if it is opened as VOX, in SLIM and HARVEST.
Written to be read.

    python3 vox_tone.py "♐SLIM 0-TZzDa-e1nJs.webm" "♐SLIM 1-7aTUD2s0lDA.webm" HARVEST GOLDEN ...

in which HARVEST and GOLDEN stand for the names of these videos. Any video can be named; one that
is not in CLOCKS is tested at 5,000 half bytes a second.

WHY. VOX is a code for telephone speech, in which each half byte says how far the wave moves up or
down. A sound file that was recorded much too loud holds long runs of its highest number, 32,767.
Opened as VOX, this number makes the wave go round in four half bytes, with one peak in each round.
That is a tone at exactly a quarter of the rate at which the half bytes are played.

HOW. In blocks of 20 seconds the program compares the power at a quarter of the rate with the power
at eight places up to 3% beside it. A line is counted if it is ten times as strong as the strongest
of them.

GIVEN. The rates: 285 half bytes a second in SLIM, 5,000 in HARVEST.

CONTROLS. The left side of SLIM 0 and 1, which is another sound, and videos without a file of this
kind.

EXPECTED. The line at 71.25 hertz on the right side of SLIM 0 in 22 of 36 blocks and of SLIM 1 in
30 of 36, on their left sides in none. At 1,250 hertz in HARVEST in 359 of 359, in GOLDEN and
JALVINSACH in none. The line alone shows a tone at the right pitch. HOLDOUT has one at 1,250 hertz
too, but not with the height that VOX gives (analysis/vox-search).

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, sound

RATE = 12000                                       # samples a second
BLOCK = 20 * RATE                                  # 20 seconds
CLOCKS = {"SLIM 0": 285, "SLIM 1": 285}            # half bytes a second
OTHERS = (0.97, 0.98, 0.985, 0.99, 1.01, 1.015, 1.02, 1.03)      # wrong rates, for comparison
TIMES = 10                                         # how far a line must stand above them


def strongest_near(power, hertz, clock):
    """The strongest power at a quarter of the clock, to within 0.1 hertz or 0.02%."""
    return power[np.abs(hertz - clock / 4) <= max(0.1, clock * 5e-5)].max()


def count_lines(video, side, clock):
    wave = sound(video, RATE, side, seconds=7200)
    hertz = np.fft.rfftfreq(BLOCK, 1 / RATE)
    ratios = []
    for begin in range(0, len(wave) - BLOCK, BLOCK):
        power = np.abs(np.fft.rfft(wave[begin:begin + BLOCK] * np.hanning(BLOCK))) ** 2
        if power.sum() < 1e-3:                     # silence
            continue
        beside = max(strongest_near(power, hertz, clock * wrong) for wrong in OTHERS)
        ratios.append(strongest_near(power, hertz, clock) / beside)
    return np.array(ratios)


def main(videos):
    for video in videos:
        clock = next((rate for name, rate in CLOCKS.items() if name in video), 5000)
        for side, side_name in enumerate(("left", "right")):
            ratios = count_lines(video, side, clock)
            if not len(ratios):
                print(f"{video}, {side_name}: silent")
                continue
            print(f"{video}, {side_name}: a line at {clock / 4:g} hertz in "
                  f"{(ratios >= TIMES).sum()} of {len(ratios)} blocks; at most "
                  f"{ratios.max():,.0f} times as strong as beside it", flush=True)


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__)
    main(sys.argv[1:])
