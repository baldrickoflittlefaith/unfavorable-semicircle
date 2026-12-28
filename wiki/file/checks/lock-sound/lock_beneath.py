"""Shows that LOCK's sound breaks off on both sides while the voice speaks, and that another sound
lies beneath the voice. Written to be read.

    python3 lock_beneath.py ♐LOCK.mkv ♐100453-9zdcg1wzGYU.mp4

♐100453 is a clip of the first channel in which the same voice reads the alphabet.

GIVEN. Where the pauses between the letters L, O, C and K lie: four stretches of about a second
each, in PAUSES. They can be heard. No letter sounds in them.

STEP 1, the break. The right side of LOCK repeats itself every 11,815 heights (0.246 seconds). The
program measures this likeness every 0.05 seconds, and the loudness of the left side.
Expected: the likeness is 0.9 or more up to 26.2 seconds and again from 33.9 on, but not in between,
and the left side is 7 to 10 decibels quieter in the pauses than outside. If the voice had only been
laid over a sound that went on, the likeness would return in the pauses.

STEP 2, something sounds in the pauses. The loudness of the pauses from 20 to 100 hertz on the
right and from 300 to 700 hertz on the left. CONTROL: the pauses in the clip of the same voice,
set to the loudness that its letters have in LOCK. Expected: LOCK is louder by 40 decibels or more.

STEP 3, one tone runs through all four pauses. The program lays one steady tone on the four pauses
at once, tries every length of its wave from 700 to 960 heights, and notes how much of the power from
40 to 75 hertz it explains. Then it fits the tone in each pause alone: if it runs on beneath the
letters, it is at the same point of its wave each time. Expected: 825.95 heights (58.1 hertz) explain
half of the power, and the four pauses differ by 0.01 of a wave. CONTROL: the same fit at 40 other
places of LOCK's right side, where the best tone of any length explains 0.37 at most.

STEP 4, the tone is switched on and off. The loudness from 20 to 330 hertz is laid on one steady
beat in the same way. Expected: a beat of about 11,820 heights, or 4.1 a second, explains nine tenths
of the rise and fall of the loudness.

NOT SHOWN. What the sound beneath the voice is. That the voice was cut in, and not a gap left
for it, is a conclusion from step 1.

Needs Python 3, numpy, ffmpeg and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, sound

RATE = 48000
PAUSES = [(1259403, 1310283), (1350564, 1406244), (1449121, 1497121), (1544221, 1595101)]
REPEAT = 11815                                     # heights, the repeat of LOCK's right side
PIECE = 6000                                       # heights that are compared with their repeat
HALF = RATE // 2
WAVES = np.arange(700, 960, 0.05)                   # lengths of a wave that are tried, in heights


def only(heights, low, high):
    """The sound with nothing but the pitches from low to high hertz."""
    parts = np.fft.rfft(heights)
    hertz = np.fft.rfftfreq(len(heights), 1 / RATE)
    parts[(hertz < low) | (hertz > high)] = 0
    return np.fft.irfft(parts, len(heights))


def decibels(heights):
    return 20 * np.log10(heights.std() + 1e-12)


def one_tone(heights, places, wave):
    """The best tone with this length of wave: the share of the power that it explains, and the
    point of the wave at which it stands."""
    turn = 2 * np.pi * places / wave
    both = np.column_stack([np.cos(turn), np.sin(turn)])
    size = np.linalg.solve(both.T @ both, both.T @ heights)
    rest = heights - both @ size
    return 1 - (rest @ rest) / (heights @ heights), np.arctan2(size[1], size[0]) / (2 * np.pi)


def best_tone(heights, shift):
    """The tone that explains most in four stretches at once, `shift` heights after the pauses."""
    places = np.concatenate([np.arange(a, b, 16) for a, b in PAUSES]) + shift
    there = heights[places]
    shares = [one_tone(there, places.astype(float), wave)[0] for wave in WAVES]
    return max(shares), WAVES[int(np.argmax(shares))]


def the_break(left, right):
    deep, icon = only(right, 20, 330), only(left, 300, 2000)
    times = np.arange(25.0, 36.0, 0.05)
    alike = []
    for time in times:
        a = int(time * RATE)
        alike.append(max(np.corrcoef(deep[a:a + PIECE], deep[a + d:a + d + PIECE])[0, 1]
                         for d in range(REPEAT - 8, REPEAT + 9)))
    alike = np.array(alike)
    apart = times[alike < 0.9]
    inside = alike[(times > 26.3) & (times < 33.3)]
    # a piece compared with its repeat needs all the sound up to the end of the repeat
    reach = (REPEAT + PIECE) / RATE
    print("1. The right side, likeness to itself 0.246 s later:")
    print(f"   0.9 or more up to {apart[0] - 0.05 + reach:.2f} s and again from "
          f"{apart[-1] + 0.05:.2f} s on; in between {np.median(inside):.2f} usually, "
          f"{inside.max():.2f} at most")
    around = np.r_[icon[int(20 * RATE):int(26 * RATE)], icon[int(34.2 * RATE):int(40 * RATE)]]
    between = np.concatenate([icon[a:b] for a, b in PAUSES])
    print(f"   The left side in the pauses is {decibels(around) - decibels(between):.1f} decibels "
          "quieter than before and after")


def level(pieces, low, high):
    """The loudness between two pitches, in decibels, over pieces of half a second."""
    fade = np.hanning(HALF)
    power = np.abs(np.fft.rfft(np.array(pieces) * fade)) ** 2 * 2 / HALF / (fade ** 2).sum()
    hertz = np.fft.rfftfreq(HALF, 1 / RATE)
    return 10 * np.log10(power[:, (hertz >= low) & (hertz <= high)].sum(axis=1).mean() + 1e-20)


def loudness(left, right, clip):
    letters = np.concatenate([left[PAUSES[k][1]:PAUSES[k + 1][0]] for k in range(3)])
    steps = clip[:len(clip) // HALF * HALF].reshape(-1, HALF)
    loud = steps.std(axis=1)
    speaking = steps[loud > loud.max() / 2].ravel()
    clip = clip * (only(letters, 700, 3000).std() / only(speaking, 700, 3000).std())
    pieces = [clip[a:a + HALF] for a in range(0, len(clip) - HALF, HALF // 5)]
    calm = np.quantile([piece.std() for piece in pieces], 0.2)
    calm = [piece for piece in pieces if piece.std() <= calm]
    print("2. Loudness of the pauses, in decibels:")
    for name, side, low, high in (("right, 20 to 100 Hz", right, 20, 100),
                                  ("left, 300 to 700 Hz", left, 300, 700)):
        here = [side[a + k * HALF:a + (k + 1) * HALF] for a, _ in PAUSES for k in range(2)]
        print(f"   {name}: LOCK {level(here, low, high):.0f}; "
              f"CONTROL, the clip's own pauses {level(calm, low, high):.0f}")


def the_tone(right):
    deep = only(right, 40, 75)
    share, wave = best_tone(deep, 0)
    print(f"3. Best single tone in all four pauses: a wave of {wave:.2f} heights "
          f"({RATE / wave:.1f} Hz) explains {share:.2f} of the power")
    points = [one_tone(deep[a:b], np.arange(a, b, dtype=float), wave)[1] for a, b in PAUSES]
    print("   Its point in each pause alone, in waves: " + ", ".join(f"{p:+.3f}" for p in points))
    others = [best_tone(deep, int((8.5 + 2 * k) * RATE)) for k in range(40)]
    print(f"   CONTROL, 40 other places: the best tone explains {max(s for s, _ in others):.2f} at "
          f"most, {np.median([s for s, _ in others]):.2f} usually")


def the_beat(right):
    places = np.concatenate([np.arange(a, b, 16) for a, b in PAUSES])
    loud = only(only(right, 20, 330) ** 2, 0, 12)[places]
    loud = loud - loud.mean()
    beats = np.arange(8000, 16000, 5)
    shares = [one_tone(loud, places.astype(float), beat)[0] for beat in beats]
    beat = beats[int(np.argmax(shares))]
    print(f"4. The loudness rises and falls every {beat:,} heights, {RATE / beat:.2f} times a "
          f"second: this beat explains {max(shares):.2f} of it")


def main(lock, clip):
    left, right = (sound(lock, RATE, side, 0, 125) for side in (0, 1))
    the_break(left, right)
    loudness(left, right, sound(clip, RATE))
    the_tone(right)
    the_beat(right)


if __name__ == "__main__":
    check_files(sys.argv[1:3], __doc__, 2)
    main(*sys.argv[1:3])
