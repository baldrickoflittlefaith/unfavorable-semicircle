"""Shows that the faint end of the sound of GEN is a single wandering tone. Written to be read.

    python3 gen_end.py GEN.mp4

BACKGROUND. The picture of GEN ends at 33:17. The sound goes on to 38:08, from 36:33 on so faintly that
nobody hears it (sound_length.py).

HOW. For every second of a stretch the strength of each pitch from 100 to 4,000 hertz is measured. The
program notes the strongest pitch and what share of all the power lies within 20 hertz of it. If a
second holds one tone, nearly all of it does. A noise spreads it over all pitches.

GIVEN. The stretch, 36:35 to 38:05.

CONTROLS. Noise made by this program, equally strong at all pitches. The loud part of GEN.

EXPECTED. The middle of the shares is 0.98 at the end, 0.6 to 0.8 in the loud part and under 0.1 for
noise. The strongest pitch wanders between about 100 and 190 hertz.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, sound

RATE = 44100
LOWEST, HIGHEST, NEAR = 100, 4000, 20                               # hertz


def strongest(second):
    """The strongest pitch of one second, and the share of the power that lies near it. A second
    of sound gives one number for each whole hertz."""
    power = np.abs(np.fft.rfft(second * np.hanning(len(second)))) ** 2
    pitch = LOWEST + int(power[LOWEST:HIGHEST].argmax())
    return pitch, power[max(LOWEST, pitch - NEAR):pitch + NEAR + 1].sum() / power[
        LOWEST:HIGHEST].sum()


def describe(title, wave):
    pitches, shares = zip(*(strongest(second) for second in
                            wave[:len(wave) // RATE * RATE].reshape(-1, RATE)))
    loud = 10 * np.log10((wave ** 2).mean() + 1e-20)
    print(f"{title}: loudness {loud:.0f} decibels. Share of the power near the strongest pitch "
          f"{np.median(shares):.2f}\n   that pitch, second by second: "
          + " ".join(map(str, pitches[:25])))


def main(video):
    for title, start, end in (("the end, 36:35 to 38:05", 2195, 2285),
                              ("loud part, 1:00 to 2:00", 60, 120),
                              ("loud part, 33:20 to 34:20", 2000, 2060)):
        describe(title, sound(video, RATE, 0, start=start, seconds=end - start).astype(float))
    describe("CONTROL, noise", np.random.default_rng(1).normal(0, 1e-4, 60 * RATE))


if __name__ == "__main__":
    check_files(sys.argv[1:2], __doc__)
    main(sys.argv[1])
