"""Tests whether the strips that appear when the eight videos of FOND are combined bit by bit are a
message or only frames that were held. Written to be read.

    python3 fond_xor.py "FOND 0-3a9LSIXuKNc.webm" "FOND 1-Jbz7Ayc_zVs.webm" ... "FOND 7-..."

THE QUESTION. XOR compares two numbers bit by bit and gives 1 where the bits differ. A message
split over eight videos could appear when all are combined in this way. The combination does show
regular strips 7 and 8 frames long.

THE IDEA. FOND shows four colors a second in videos of 30 frames a second, so each color is held
for 7 or 8 frames. If all videos change color at the same frames, their combination does so too,
whatever they show. If one frame is kept for each color, strips of this origin must vanish.

THE TESTS
  1. How long are the strips in the first video alone, and in the combination?
  2. One frame is kept for each color. Is a color then like the one 1, 2, 3 ... 400 places later?
     A picture gives a strong likeness at the length of its rows; FOND 0 alone is shown for
     comparison. CONTROL: the same combination after the videos were moved against each other, 100
     times. Whatever the videos say together is lost in this way.

EXPECTED. FOND 0 alone and all combined have strips of 7 and 8 frames. With one frame for each
color nothing repeats: the strongest likeness is 0.024, against 0.522 at 200 places in FOND 0
alone. The videos moved against each other give 0.024 in the middle case and up to 0.036.

LIMIT. The colors were changed by the video's compression by a step or two, so the lowest bits
of the combination are noise. A message in the lowest bits would not have survived in the videos.

Needs Python 3, numpy, ffmpeg, and video_steps.py in the same folder.
"""
import sys

import numpy as np

from video_steps import check_files, colours

HELD = 7.5                                             # frames for one colour
DISTANCES = range(1, 401)
COPIES = 100


def strips(frames):
    """How many strips of equal color there are of each length, in frames."""
    changes = np.flatnonzero(np.abs(np.diff(frames.astype(int), axis=0)).max(axis=1) > 4)
    lengths, counts = np.unique(np.diff(changes), return_counts=True)
    order = np.argsort(-counts)[:4]
    return ", ".join(f"{lengths[k]} frames {counts[k]:,} times" for k in order)


def combined(videos):
    return np.bitwise_xor.reduce(np.stack(videos))


def likeness_at_distances(pixels):
    """For each distance the likeness of a color with the one so much later, the mean of red,
    green and blue."""
    flat = pixels.astype(float)
    flat = (flat - flat.mean(axis=0)) / flat.std(axis=0)
    return np.array([np.mean([np.corrcoef(flat[:-far, c], flat[far:, c])[0, 1]
                              for c in range(3)]) for far in DISTANCES])


def report(name, pixels):
    found = likeness_at_distances(pixels)
    best = np.abs(found).argmax()
    print(f"   {name:24s} strongest likeness {found[best]:6.3f}, at {DISTANCES[best]} places")
    return abs(found[best])


def main(names):
    videos = [np.uint8(colours(name)) for name in names]
    if len({len(video) for video in videos}) != 1:
        sys.exit("The videos must have the same number of frames.")
    print(f"1. STRIPS, in {len(videos[0]):,} frames")
    print(f"   {names[0][:6]} alone:    {strips(videos[0])}")
    print(f"   all combined:    {strips(combined(videos))}")

    middle = (np.ceil(np.arange(int(len(videos[0]) / HELD)) * HELD) + 3).astype(int)
    kept = [video[middle] for video in videos]
    print(f"\n2. ONE FRAME FOR EACH COLOR, {len(middle):,} colors")
    print(f"   strips in the combination: {strips(combined(kept))}")
    report("FOND 0 alone", kept[0])
    real = report("all combined", combined(kept))
    chance = np.random.default_rng(1)
    moved = []
    for _ in range(COPIES):
        steps = chance.integers(400, len(middle) - 400, len(kept))
        copy = combined([np.roll(video, step, axis=0) for video, step in zip(kept, steps)])
        moved.append(np.abs(likeness_at_distances(copy)).max())
    print(f"   CONTROL, {COPIES} times with the videos moved: middle {np.median(moved):.3f}, "
          f"highest {max(moved):.3f}; {np.sum(np.array(moved) >= real)} are as high as the real one")


if __name__ == "__main__":
    if len(sys.argv) != 9:
        sys.exit(__doc__)
    check_files(sys.argv[1:])
    main(sys.argv[1:])
