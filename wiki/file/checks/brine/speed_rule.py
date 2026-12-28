"""Tests whether the video editor Shotcut changed the speed of a video. Written to be read.

    python3 speed_rule.py BROTHER "♐BROTHER 0-CZhfDh5QtAM.webm"
    python3 speed_rule.py FOND "FOND 0-3a9LSIXuKNc.webm"
    python3 speed_rule.py DUAL "♐DUAL 5-yRm1LNID5sc.webm"
    python3 speed_rule.py BELT "⊕BELT 0.mp4"
    python3 speed_rule.py LOCK ♐LOCK.mkv june_22_LOCK_version.png
    python3 speed_rule.py RELOCK RELOCK-9pV9mwnaeVA.webm june_22_LOCK_version.png
    python3 speed_rule.py BRILL "♐BRILL 49999-D9X9r2QYFlc.webm" june_22_brill_composite.jpg
    python3 speed_rule.py BRINE "BRINE 2-8IFXh_87c4o.webm" june_22_brill_composite.jpg

BACKGROUND. The video BRINE plays a file that comes with the editor Shotcut, so the videos could
have been made with it. In many of them one pixel was made for each frame at one speed, and the
video was saved at another. A program that changes the speed must decide which picture each frame
shows, and programs decide this differently.

THE RULE. If F pictures a second are saved as f, frame number k shows picture k x F / f + START,
without the fraction. In Shotcut (versions 15.09 to 16.05) START is 0.5; this stands in the source
code of MLT, the library with which it reads videos (producer_avformat.c).

HOW. Every START from 0 to 1 is tried. 1. If F is smaller than f, some frames repeat the picture
before, and the color cannot change there. The program counts which share of the changes of color
falls on such a frame. For the right START it is nearly 0. 2. If F is larger, some pictures are
missing. The brightness of the frames is then compared with the picture posted in 2022, which has
all pixels. For the right START the likeness is highest. In LOCK, RELOCK and BRILL 49999 the video
begins at the first pixel; BRINE 2 begins at pixel 20000.

GIVEN. The speeds F (SPEEDS), found earlier from the lengths of the videos.

CONTROL. A row of random colors, made here with Shotcut's rule at the same speeds, for which the
program must find a START of 0.5.

EXPECTED. In all eight works another START fits clearly better than 0.5. The control fits at 0.5.
The program tests this change of speed only. A video made in Shotcut whose speed was changed
elsewhere would not be noticed.

Needs Python 3, numpy, Pillow, ffmpeg and video_steps.py. The pictures are in the community's wiki.
"""
import sys

import numpy as np
from PIL import Image

from video_steps import check_files, colours, likeness

# pictures a second when made, frames a second as saved, first pixel, furthest start that is tried
SPEEDS = {"BROTHER": (23, 30, 0), "FOND": (4, 30, 0), "DUAL": (15, 30, 0), "BELT": (15, 30, 0),
          "LOCK": (38, 30, 0), "RELOCK": (38, 30, 0), "BRILL": (38, 30, 0),
          "BRINE": (55.5, 30, 20000)}
STARTS = np.arange(200) / 200 + 1e-7
SHOTCUT = 0.5


def shown(frames, made, saved, start):
    """Which picture each frame shows."""
    return np.floor(np.arange(frames) * made / saved + start + 1e-9).astype(int)


def changes_on_repeats(frames, made, saved, start):
    """The share of the changes of color that fall on a frame which should be a repeat."""
    changed = np.abs(np.diff(frames, axis=0)).max(axis=1) > 4
    repeat = np.diff(shown(len(frames), made, saved, start)) == 0
    return (changed & repeat).sum() / max(1, changed.sum())


def test_repeats(title, frames, made, saved):
    shares = np.array([changes_on_repeats(frames, made, saved, start) for start in STARTS])
    best = STARTS[shares <= shares.min() + 1e-9]
    own = changes_on_repeats(frames, made, saved, SHOTCUT)
    print(f"{title}: changes of color on frames that should be repeats")
    print(f"   Shotcut's rule, START 0.5: {own:.1%}")
    print(f"   best START {best[0]:.3f} to {best[-1]:.3f}: {shares.min():.2%}")


def test_missing(title, bright, whole, made, saved, first):
    def fit(start):
        pixel = first + shown(len(bright), made, saved, start)
        inside = pixel < len(whole)
        return likeness(bright[inside], whole[pixel[inside]])

    # BRINE does not begin exactly at its first pixel, so that earlier starts are tried too
    starts = np.concatenate([STARTS + whole_pixels for whole_pixels in range(-4, 1)])
    fits = np.array([fit(start) for start in starts])
    best = starts[fits >= fits.max() - 1e-6]
    print(f"{title}: likeness with the picture of 2022")
    print(f"   Shotcut's rule, START 0.5: {fit(SHOTCUT):.5f}")
    print(f"   best START {best[0]:.3f} to {best[-1]:.3f}: {fits.max():.5f}")


def main(name, video, picture=None):
    made, saved, first = SPEEDS[name]
    frames = colours(video)
    print(f"{len(frames):,} frames, {made} pictures a second saved as {saved}")
    random = np.random.default_rng(1)
    if made < saved:
        test_repeats(name, frames, made, saved)
        invented = random.integers(30, 226, (len(frames), 3)).astype(float)
        test_repeats("CONTROL, random colors by Shotcut's rule",
                     invented[shown(len(frames), made, saved, SHOTCUT)], made, saved)
        return
    if not picture:
        sys.exit("The picture of 2022 is needed as the last name.")
    whole = np.asarray(Image.open(picture).convert("RGB")).reshape(-1, 3).mean(axis=1)
    test_missing(name, frames.mean(axis=1), whole, made, saved, first)
    pixel = first + shown(len(frames), made, saved, SHOTCUT)
    copied = whole[pixel[pixel < len(whole)]] + random.normal(0, 1, (pixel < len(whole)).sum())
    test_missing("CONTROL, the picture itself by Shotcut's rule", copied, whole, made, saved, first)


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in SPEEDS:
        sys.exit(__doc__)
    check_files(sys.argv[2:], __doc__)
    main(*sys.argv[1:])
