"""Shows that the GOLDEN picture posted in June 2022 was not made from GOLDEN's public video alone.
Written to be read.

    python3 golden_of_2022.py june_22_GOLDEN_version.png "♐GOLDEN-c2kTtzjAtf8.webm"
            "♐DUAL 0-cmcweRQdj1w.webm" "♐DUAL 1-WOjLgReg8AE.webm"          (all in one line)

BACKGROUND. The video GOLDEN shows one pixel of a picture in each frame, 769 to a row. On June 2,
2022 somebody posted the picture. It could have been made from the public video by anybody. In the
top right corner GOLDEN repeats 3,276 colors of another video, DUAL. These colors are therefore
public twice, in two videos that YouTube compressed separately, each with small errors of its own.

THE TEST. A picture made from GOLDEN's video repeats the errors of GOLDEN's video. A picture made
from an older file lacks them, and is closer to DUAL than GOLDEN's video is.

HOW. A video stores each color as three whole numbers, one for brightness and two for the color.
They are read from both videos. The colors of the posted picture are converted to the same three
numbers, with their fractions. The difference from DUAL is averaged over all pixels.

GIVEN. Where the piece lies: in every second row from 0 to 102 and every second column from 643 to
767 of GOLDEN (counted from 0). Row r, column c shows the color of row r + 19, column c - 154 of
DUAL at 769 to a row. DUAL shows each color in two frames; the second is taken.

CONTROLS. A picture that the program makes from GOLDEN's video itself, as a forger would. The piece
compared with DUAL one row lower, which shows that the place is right.

EXPECTED. The posted picture differs from DUAL by 0.43 levels, GOLDEN's video by 1.47 and the
picture made from it by 1.5. The posted picture is the closer one at 91.5% of the pixels. The
result excludes a picture read from the video. It does not show who had the older file, and a
forger who knew of DUAL and shifted the colors on purpose is not excluded.

Needs Python 3, numpy, Pillow, ffmpeg and video_steps.py. The picture is in the community's wiki
(june_22_GOLDEN_version.png). Only the first two of DUAL's ten videos are needed.
"""
import sys

import numpy as np
from PIL import Image

from video_steps import as_seen, as_stored, check_files, stored_colours

SIDE = 769
ROWS, COLUMNS = np.arange(0, 104, 2), np.arange(643, 769, 2)


def difference(one, other):
    """The mean difference of the three numbers, for each pixel."""
    return np.abs(one - other).mean(axis=-1)


def main(picture, golden_video, *dual_videos):
    posted = np.asarray(Image.open(picture).convert("RGB"))
    if posted.shape != (SIDE, SIDE, 3):
        sys.exit(f"{picture!r} does not have {SIDE} x {SIDE} pixels.")
    golden = stored_colours(golden_video, count=104 * SIDE).reshape(-1, SIDE, 3)
    needed = (ROWS[-1] + 21) * SIDE * 2
    dual = np.concatenate([stored_colours(video) for video in dual_videos])
    if len(dual) < needed:
        sys.exit(f"DUAL has only {len(dual):,} frames here. DUAL 0 and DUAL 1 are needed.")
    dual = dual[1:needed:2].reshape(-1, SIDE, 3)

    here = np.ix_(ROWS, COLUMNS)
    true = dual[np.ix_(ROWS + 19, COLUMNS - 154)]
    lower = dual[np.ix_(ROWS + 20, COLUMNS - 154)]
    of_posted, of_video = as_stored(posted)[here], golden[here]
    made_here = as_stored(as_seen(golden))[here]
    print(f"{len(ROWS)} x {len(COLUMNS)} = {len(ROWS) * len(COLUMNS):,} pixels, "
          "mean difference from DUAL in levels:")
    print(f"   the posted picture               {difference(of_posted, true).mean():.3f}")
    print(f"   GOLDEN's own video               {difference(of_video, true).mean():.3f}")
    print(f"   CONTROL, a picture made from it  {difference(made_here, true).mean():.3f}")
    print(f"   CONTROL, GOLDEN's video against DUAL one row lower "
          f"{difference(of_video, lower).mean():.3f}")
    closer = difference(of_posted, true) < difference(of_video, true)
    print(f"the posted picture is the closer one at {closer.mean():.1%} of the pixels")
    print("three of the pixels, brightness and two color numbers:")
    for row, column in ((0, 0), (26, 31), (51, 62)):
        print(f"   row {ROWS[row]:3d}, column {COLUMNS[column]}: "
              + "; ".join(f"{name} " + ", ".join(f"{number:.{digits}f}" for number in values)
                          for name, values, digits in (("DUAL", true[row, column], 0),
                                                       ("GOLDEN", of_video[row, column], 0),
                                                       ("posted", of_posted[row, column], 1))))


if __name__ == "__main__":
    check_files(sys.argv[1:], __doc__, 4)
    main(*sys.argv[1:])
