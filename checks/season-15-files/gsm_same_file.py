"""Shows that two noises of season 15 hold the same computer file, played in two ways.
Written to be read.

    python3 gsm_same_file.py "♐621998-5frOlBM1_7I.mp4" "♐318834-gWahXWKTkoY.mp4"

WHAT IS COMPARED. 621998 plays its file as GSM, a telephone format that takes 33 bytes for each
block of 160 heights. A block is valid only if its first byte lies between 208 and 223. For any
other, the player repeats the last valid one. So the sound of 621998 shows which 33-byte pieces of
its file begin with such a byte. 318834 plays one byte as one height. If it is the same file, it
must stand at nearly one height at just those places, and at any height at the other places that
are multiples of 33.

HOW. 1. In 621998 the blocks are found that differ from the block before. 2. Their numbers times
33 are places in the file. These places are laid on 318834 at every displacement of up to 2,000
bytes. For each, the program tells how often the height there is greater than at another multiple
of 33: 0.5 is luck.

GIVEN. The sizes 160 and 33, from the standard, and one byte for each height.

CONTROLS. The other 4,000 displacements, and the two halves of the places, each on its own.

EXPECTED. 621998 has 4,492 blocks, which is a file of about 148,000 bytes, and 284 of them are new.
At one displacement the height is the greater one in 0.804 of the cases, and each half of the
places gives the same displacement. At the 4,000 others: 0.430 to 0.572.

Needs Python 3, numpy and ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, sound

BLOCK, BYTES = 160, 33
REACH = 2000


def new_blocks(wave):
    """The numbers of the blocks that differ from the one before, and how many blocks there are."""
    best = None
    for offset in range(BLOCK):                    # where the first block begins is not known
        blocks = wave[offset:][:(len(wave) - offset) // BLOCK * BLOCK].reshape(-1, BLOCK)
        spread = blocks.std(axis=1) + 1e-9
        plain = (blocks - blocks.mean(axis=1, keepdims=True)) / spread[:, None]
        alike = (plain[1:] * plain[:-1]).mean(axis=1)
        heard = (spread[1:] > 0.01) & (spread[:-1] > 0.01)
        repeated = np.mean(alike[heard] > 0.8)
        if best is None or repeated > best[0]:
            best = repeated, offset, np.flatnonzero(heard & (alike < 0.8)) + 1, len(blocks)
    return best


def louder(wave, new, others, move):
    """How often the height at a new block's place exceeds that at another multiple of 33."""
    ones, rest = (numbers * BYTES + move for numbers in (new, others))
    ones, rest = (places[(places >= 0) & (places < len(wave))] for places in (ones, rest))
    order = np.sort(wave[rest])
    return np.searchsorted(order, wave[ones]).mean() / len(rest)


def main(as_gsm, as_bytes):
    repeated, offset, new, count = new_blocks(sound(as_gsm, 44100, 0))
    print(f"{as_gsm}: {count:,} blocks from height {offset} on. {100 * repeated:.0f}% repeat the "
          f"block before, {len(new)} are new")
    wave = sound(as_bytes, 44100, 0)
    wave = wave[:np.flatnonzero(np.abs(wave) > 0.02)[-1]]
    others = np.setdiff1d(np.arange(count), new)
    moves = np.arange(-REACH, REACH + 1)
    for words, part in (("all places", new), ("first half", new[:len(new) // 2]),
                        ("second half", new[len(new) // 2:])):
        scores = np.array([louder(wave, part, others, move) for move in moves])
        best = int(np.abs(scores - 0.5).argmax())
        rest = scores[np.abs(moves - moves[best]) > 2]
        print(f"   {words}: farthest from luck at displacement {moves[best]:+}, {scores[best]:.3f}."
              f" CONTROL, the other displacements: {rest.min():.3f} to {rest.max():.3f}")


if __name__ == "__main__":
    check_files(sys.argv[1:3], __doc__, least=2)
    main(sys.argv[1], sys.argv[2])
