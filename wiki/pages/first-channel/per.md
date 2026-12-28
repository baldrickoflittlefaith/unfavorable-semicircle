---
title: PER
tags: [moving picture, sound not explained]
family: Other videos
summary: A video of fifteen seconds in which a white picture fills with purple and gray from the top down, ten times, over gurgling electronic noise.
date: 2016-02-02
group: first
state: open
shows: "A white picture that fills with purple, in a loop"
channel: "[[first-channel|First channel]]"
length: "0:15"
sources: [PER]
evidence:
  - analysis/sound-pages/facts.txt | the figures on this page, measured from the saved file
  - analysis/sound-pages/facts.py | the script for them
  - analysis/mnat-repo/first/per_squares.txt | the moment at which each square changes
  - analysis/sound-pages/draw.py | the drawings on this page
---
PER is a video of 15 seconds with a single channel of gurgling noise. It was [[first-channel#parts|posted by itself]] on February 2, 2016, at 19:38 UTC, twelve days before [[brill|BRILL]] began.

::video one-offs/per | The picture is 16 × 16 pixels, enlarged by the player

## Picture

The picture starts white. Gray appears at the upper right, then purple, and the color spreads downward until nearly the whole frame is filled. It then jumps back to white and starts again.

The picture is proven to be filled one square at a time. It consists of 4 × 4 squares of 4 × 4 pixels. The squares change in reading order, from left to right and then in the row below, one about every three frames. [mnat](https://github.com/MaheshNat/unfavorable-semicircle) published this on December 25, 2026. In this project's repetition, on the average of eight loops, the moment of the largest change was taken for each of the 12 squares in which it is clear. The moments rise by 2.94 frames a square, with a spread of 1.1. None of 10,000 random orders of the squares does as well[@1]. Sixteen squares of three frames make 48, close to the 46 of the loop.

::image analysis/sound-pages/per.png | Twelve of the 47 frames of the first pass. The earlier parts stay in place while new parts are added below. Real frames, enlarged

The video is a loop of 46 frames. Each frame was compared with the frame a fixed number of places later. At 46 places the average difference is 1.1, on a scale where 255 is the difference between black and white. At the typical distance it is 27.9[@2]. The jump back to white comes at frames 48, 94, 140 and so on to 416, always 46 apart. The video has 461 frames at 30 a second, so the loop of 1.53 seconds plays ten times. The first pass has one frame more than the others. The community's old database had already described "a gradient of purple and white that moves in random patterns from top to bottom in a loop."

The pattern does not scroll. In a scrolling picture the same shape would be found again in the next frame, moved by a pixel or more. Moves of up to 4 pixels up or down and 8 sideways were tried. The next frame fits best with no move at all (0.95, where 1 is identical), and the best moved position scores 0.82.

ShadowMorphyn suggested in April 2016 that the pattern is [Perlin noise](https://en.wikipedia.org/wiki/Perlin_noise), a standard way to make natural-looking random textures ([thread](https://www.reddit.com/r/UnfavorableSemicircle/comments/4fxjaj/perlin_noise/)). The name would fit, but the picture is too small to decide it. [[test-log-single-videos#is-the-pattern-in-per-perlin-noise|This project fitted]] the formulas of this noise and of other smooth pictures to PER, after testing them on artificial pictures of known origin. In made pictures as smooth as PER only 53 to 68% of such noise was recognized, and 13.5% of the others were wrongly taken for it.

## Sound

::sound analysis/sound-pages/per.mp3 | The whole soundtrack, made quieter

The sound is loud from start to end. Of its energy, 74% lies between 100 and 300 Hz and 98% below 1,000 Hz. It does not repeat with the picture: shifted by the length of the loop it scores 0.04, where 1 is an exact repeat. The best shift, 1.82 seconds, scores 0.32. The sound, which can be examined [in the sound viewer](/wiki/sound-viewer#one-offs/per&f=0-4000), [[test-log-files#which-soundtracks-play-values-at-a-steady-rate|likely has a steady rate of 9,669.33 values a second]] (9,669.28 by a shorter program [@3]). Its source has [[soundtracks#unidentified-sounds|not been established]].
