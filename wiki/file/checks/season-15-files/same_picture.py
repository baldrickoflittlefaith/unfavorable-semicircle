"""Shows that the noises 456844 and 657683 of season 15 hold one file, played in two ways. Written to
be read.

    python3 same_picture.py ♐657683-f4tlvF7YOxQ.mp4
                            ♐456844-eDTtdNc0Fks.mp4 ♐183263-ZL8VYTFRaFE.mp4

THE TWO WAYS. In 657683 every byte of the file gives one height of the wave, by the telephone table
mu-law. There the highest bit of the byte says whether the height is above or below the middle. In
456844 every byte gives two heights, by a rule called VOX: each half of the byte is one STEP up or
down, and the highest bit of the byte says which way the first of the two goes.
HOW. So the sign of each height in 657683 must agree or disagree throughout with the direction of
every second step in 456844, if the file is the same. Ten pieces of 19,000 bytes are taken from
657683, and each is laid on every place of 456844 by itself.
CONTROL. The same with another long noise of season 15 in the place of 657683, the third video.

EXPECTED. All ten pieces lie at one displacement, 224 bytes, with a likeness of -0.06 to -0.11, 8.7
to 15.9 times the usual size at other places. It is low because the noise is distorted, and
negative because the two rules give the bit the opposite sense. The control lies at ten different
places, at 4.5 to 5.1 times.
Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, sound

RATE, PIECES = 44100, 10


def noise_of(video):
    wave = sound(video, RATE)
    # The first 1,600 heights hold the pause that the coding of the video puts in front
    return wave[1600:np.flatnonzero(np.abs(wave) > 0.02)[-1] + 1]


def best_place(piece, steps):
    """Where the piece agrees or disagrees most with the steps, how strongly, and how far this
    stands above the usual size at all places."""
    size = 2 ** int(np.ceil(np.log2(len(piece) + len(steps))))
    fits = np.fft.irfft(np.fft.rfft(steps, size) * np.conj(np.fft.rfft(piece - piece.mean(), size)),
                        size)[:len(steps) - len(piece) + 1]
    fits /= len(piece) * steps.std() * piece.std()
    place = int(np.abs(fits).argmax())
    return place, fits[place], abs(fits[place]) / fits.std()


def main(first, second, control=None):
    steps = np.diff(noise_of(second), prepend=0)
    steps = steps - steps.mean()
    for name, video in (("the same file?", first), ("CONTROL, another noise", control)):
        if not video:
            continue
        signs = np.sign(noise_of(video))
        long = min(19000, len(signs) // PIECES)
        print(f"{name} {video.split('-')[0]}: place of each piece less its own place, likeness, times "
              "the usual size")
        for k in range(PIECES):
            place, fit, times = best_place(signs[k * long:(k + 1) * long], steps[::2])
            print(f"   piece {k + 1:2}: {place - k * long:+8,} bytes, {fit:+.3f}, {times:.1f}")


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__, 2)
    main(*sys.argv[1:4])
