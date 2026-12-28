"""Shows how the beginning and the end of LONE were made: the sound called the handshake, as ZUFCHO
plays it, was mixed with a steady tone of 1,294 hertz, and the sum was made too loud. Written to be
read.

    python3 lone_handshake.py LONE-k_HC_6gdnxk.webm ZUFCHO-VVUJIxHRHUU.webm

HOW. 1. The handshake of ZUFCHO is looked for in the first 3 and the last 20 seconds of LONE. 2.
The program makes the sound itself: handshake + tone, then everything above a limit cut off. It
tries many strengths and phases of the tone and many limits, and keeps the setting that fits the
FIRST HALF of LONE's beginning best. 3. This setting is then tested on the second half, which was
not used, and on the end of LONE, where only the phase of the tone is free. The likeness is the
correlation: 1 is the same wave. Pitches from 60 to 3,500 hertz are compared.

GIVEN. The place of the handshake in ZUFCHO and the pitch of the tone, which is measured with
value_clock.py.

CONTROLS. The handshake as it is; cut off without a tone; the tone without cutting off; and the
whole with a tone of 1,194 or 1,394 hertz.

EXPECTED. With tone and limit 0.99 on the first half, the second half and the end. Everything else
stays at 0.95 or less.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, likeness, sound

RATE = 44100
HANDSHAKE = (2.815, 0.97)                               # begin and length in ZUFCHO, seconds
STRENGTHS = np.arange(0, 2.01, 0.1)                     # of the tone; the handshake has 1
LIMITS = [0.1, 0.2, 0.3, 0.45, 0.6, 0.8, 1.0, 1.3, 1.7, 2.2]
PHASES = np.arange(0, 2 * np.pi, 2 * np.pi / 24)


def middle_pitches(heights):
    """Only the pitches from 60 to 3,500 hertz."""
    spectrum = np.fft.rfft(heights)
    hertz = np.fft.rfftfreq(len(heights), 1 / RATE)
    spectrum[(hertz < 60) | (hertz > 3500)] = 0
    return np.fft.irfft(spectrum, len(heights))


def find(piece, heights):
    """The place at which a piece fits a longer sound best."""
    size = 2 ** int(np.ceil(np.log2(len(heights) + len(piece))))
    products = np.fft.irfft(np.fft.rfft(heights, size) * np.conj(np.fft.rfft(piece, size)), size)
    products = products[:len(heights) - len(piece) + 1]
    power = np.r_[0, np.cumsum(heights ** 2)]
    return int((products / np.sqrt(power[len(piece):] - power[:-len(piece)] + 1e-9)).argmax())


def make(handshake, pitch, strength, phase, limit):
    """Handshake and tone, cut off at the limit."""
    times = np.arange(len(handshake)) / RATE
    mixed = handshake + strength * np.sin(2 * np.pi * pitch * times + phase)
    return middle_pitches(np.clip(mixed, -limit, limit))


def main(lone, zufcho):
    begin, length = HANDSHAKE
    handshake = sound(zufcho, RATE, 1, start=begin, seconds=length)
    handshake /= handshake.std()
    count = len(handshake)
    whole = middle_pitches(sound(lone, RATE))
    parts = {}
    for name, start, end in (("beginning", 0, 3 * RATE), ("end", len(whole) - 20 * RATE,
                                                          len(whole))):
        place = start + find(middle_pitches(handshake), whole[start:end])
        parts[name] = whole[place:place + count]
        print(f"the handshake is at {place / RATE:.3f} s of LONE")
    first, second = slice(2000, count // 2), slice(count // 2, count - 2000)

    print("\n                               first half (fitted)   second half   end")
    for name, pitch, strengths, limits in (
            ("as it is", 1294, [0], [99]),
            ("cut off, no tone", 1294, [0], LIMITS),
            ("tone, not cut off", 1294, STRENGTHS, [99]),
            ("tone of 1,294 Hz and cut off", 1294, STRENGTHS, LIMITS),
            ("tone of 1,194 Hz and cut off", 1194, STRENGTHS, LIMITS),
            ("tone of 1,394 Hz and cut off", 1394, STRENGTHS, LIMITS)):
        best = max((likeness(make(handshake, pitch, strength, phase, limit)[first],
                             parts["beginning"][first]), strength, phase, limit)
                   for strength in strengths for limit in limits
                   for phase in (PHASES if strength else [0]))
        fitted, strength, phase, limit = best
        made = make(handshake, pitch, strength, phase, limit)
        at_end = max(likeness(make(handshake, pitch, strength, other, limit), parts["end"])
                     for other in (PHASES if strength else [0]))
        print(f"{name:30} {fitted:10.3f} {likeness(made[second], parts['beginning'][second]):17.3f}"
              f" {at_end:10.3f}     tone {strength:.1f}, limit {limit}")


if __name__ == "__main__":
    check_files(sys.argv[1:3], __doc__, least=2)
    main(sys.argv[1], sys.argv[2])
