"""Shows at which pitch the computer file in BRINE's sound ends, and which method of slowing ends
there. Written to be read.

    python3 upper_edge.py "BRINE 4-KuEb_ktmZmg.webm" "BRINE 6-VoyCqn0jlRU.webm" ...

WHY. BRINE plays the bytes of a file as heights of a wave, 5,000 a second. Such a sound can hold
pitches up to half that rate, 2,500 hertz. The program that brought it to the usual rate had to cut
off what lies above, and each method does this at its own place and with its own steepness.

HOW. The loudness of the bytes changes slowly with the pitch. The program draws a straight line
through the loudness from 1,900 to 2,250 hertz, and looks where the sound falls 3 and 20 decibels
under this line.

GIVEN. That BRINE is a file played at 5,000 bytes a second (brine_libraries.py).

CONTROLS, made here. Random bytes at 5,000 a second are brought to 44,100 by ffmpeg in two ways:
with libsoxr, the method in Audacity, and with ffmpeg's own method. The same edge is measured. An
ffmpeg made without libsoxr leaves the first of them out; its line then says so.

EXPECTED. BRINE falls by 3 decibels at 2,378 to 2,386 hertz and by 20 at 2,423 to 2,426
in BRINE 1, 2, 4, 6 and 10. The control with libsoxr gives 2,375 and 2,421, ffmpeg's own method
2,427 and 2,693.

NOT SHOWN. Two other methods end near by: SoX uses the same method as Audacity, and the best
quality of libsamplerate gives 2,402 and 2,443 as calculated from its source code
(analysis/resampler). The edge names a method and not a program.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import subprocess
import sys

import numpy as np

from video_steps import check_files, sound

RATE = 44100
BYTES_A_SECOND = 5000
SIZE = 8192                                        # samples in one piece of the analysis
METHODS = {"libsoxr, as in Audacity": "aresample=44100:resampler=soxr:precision=28",
           "ffmpeg's own": "aresample=44100:resampler=swr"}


def loudness(wave):
    """The mean power at every pitch, in decibels."""
    window, total, count = np.hanning(SIZE), 0, 0
    for begin in range(0, len(wave) - SIZE, SIZE // 2):
        piece = wave[begin:begin + SIZE]
        total = total + np.abs(np.fft.rfft((piece - piece.mean()) * window)) ** 2
        count += 1
    return np.fft.rfftfreq(SIZE, 1 / RATE), 10 * np.log10(total / count + 1e-20)


def edges(wave):
    """The pitches at which the sound lies 3 and 20 decibels under the line."""
    hertz, level = loudness(wave)
    straight = (hertz > 1900) & (hertz < 2250)
    line = np.polyfit(hertz[straight], level[straight], 1)
    under = np.convolve(level - np.polyval(line, hertz), np.ones(3) / 3, "same")
    found = []
    for fall in (-3, -20):
        place = int(np.argmax((under < fall) & (hertz > 2250)))
        two = slice(place - 1, place + 1)
        found.append(np.interp(-fall, -under[two], hertz[two]))
    return found


def control(chain):
    """Random bytes at 5,000 a second, brought to 44,100 by ffmpeg."""
    data = np.random.default_rng(1).integers(0, 256, BYTES_A_SECOND * 300, dtype=np.uint8)
    result = subprocess.run(["ffmpeg", "-v", "error", "-f", "u8", "-ar", str(BYTES_A_SECOND),
                             "-ac", "1", "-i", "-", "-af", chain, "-f", "f32le", "-"],
                            input=data.tobytes(), capture_output=True)
    return None if result.returncode else np.frombuffer(result.stdout, "<f4").astype(float)


def main(videos):
    print("falls by          3 decibels   20 decibels")
    for video in videos:
        three, twenty = edges(sound(video, RATE, 0))
        print(f"   at          {three:8,.0f} Hz   {twenty:8,.0f} Hz   {video}")
    for name, chain in METHODS.items():
        wave = control(chain)
        if wave is None:
            print(f"   CONTROL: this ffmpeg cannot use the method {name}")
            continue
        three, twenty = edges(wave)
        print(f"   at          {three:8,.0f} Hz   {twenty:8,.0f} Hz   "
              f"CONTROL, random bytes, {name}")


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__)
    main(sys.argv[1:])
