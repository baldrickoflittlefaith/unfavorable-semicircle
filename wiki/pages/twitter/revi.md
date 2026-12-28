---
title: REVI
family: Second account (disputed)
also: {disputed: The second Twitter account}
tags: [one pixel per frame, sound not explained, found by this project, first published by mnat, disputed author]
summary: "The last video of the second, disputed Twitter account: 41 seconds that hold a picture of 32 × 32 with bright bands. Its sound is a stereo recording added into one channel."
date: 2017-12-28
group: disputed
state: partly solved
shows: "A picture of colored bands, 32 × 32"
channel: "[[twitter|Twitter]], second account"
length: "0:40"
sources: [REVI]
evidence:
  - analysis/revi-layers/CHECKS.txt | the test of the sound, with each change
  - analysis/twitter-pages/later.txt | frames, repeats and row lengths
  - analysis/twitter-pages/draw.py | draws the comparison
---
REVI was [posted](https://twitter.com/unfavorablesemi/status/946188691042684929) on December 28, 2017, at 01:18:57 UTC, four days after [[strand]], by the [[twitter|second Twitter account]]. In the United States it was still December 27. The account's only later post was a [[tweets-2017|coded text]] on New Year's Eve. Unstable Olding, a member of the community, kept a [copy on YouTube](https://youtu.be/UY7M225eQ8A).

::video one-offs/revi

## The picture

Each frame is one color, a pixel of the [[composites|composite]]:

::image analysis/twitter-pages/revi-32.png | Picture reconstructed from REVI by this project, without the repeated frames, 32 pixels to a row

From the top it shows white dots on black, dark red and red lines, a band of gray and blue marks, and a broad band of cyan above thin lines of yellow and green. A few brown and magenta dots lie in the cyan. No subject has been recognized.

The size is 32 × 32. The video has 1,229 frames, and every sixth equals the one before, except once, where the dots are the same and only compression changed the color. The picture was therefore made at 25 frames a second and saved at 30, like [[fmi]] and others in [[true-sizes]]. Without the repeats exactly 1,024 frames remain, which is 32 × 32 [@1]. The row length agrees: of all lengths up to 199, 32 stands out most above the average of its two neighbors. Measured against the higher neighbor, 46 comes first. At 31 to a row the [[words#term-match-correlation-or-likeness|likeness]] is practically the same (0.662 against 0.663), but the olive line leans and one pixel is left over. The margin is small, because long level bands resemble each other at any width, so the count is the stronger evidence. [mnat](https://github.com/MaheshNat/unfavorable-semicircle) published this size first, on December 25, 2026.

The picture on the community's wiki is 38 pixels wide and keeps the repeats, with which a row would be 38.4 frames long. extra, a member of the community, had also found a width of 37 in this way. At these widths the yellow line at the right slants, and at 32, without the repeats, it is upright.

::image analysis/twitter-pages/revi-sizes.png | The community's picture, with the repeats (left), and the picture without them (right)

::cloud one-offs/revi | The colors of REVI as points in space, which lie in straight lines

unfavorablist thought the red lines in the top half recall [[crem]].

## The sound

The Twitter file held here has a poorer sound than the copy on YouTube. It has one channel, and Unstable Olding's copy has two. The one channel is proven to be the left and right channel added together. Both are very likely overloaded: recorded so loud that the wave stands mostly at its highest or lowest value. Where both channels are up, the sum is at the top, and where they differ, it is at zero:

::image analysis/revi-layers/layers.png | The one-channel file and the stereo copy of REVI. The top graph shows 0.04 seconds of the one-channel file, whose wave rests at three heights. The two graphs in the middle show the left and right channels of the stereo copy at the same moment. The two spectrograms at the bottom show that both channels carry the same tones at the same moments
::sound analysis/revi-layers/one-channel-file-0m18.mp3 | REVI from 0:18 to 0:30, as in the Twitter file, made quieter
::sound analysis/revi-layers/stereo-copy-0m18.mp3 | The same seconds in stereo, from the copy on YouTube

Of 1,064,832 samples, 0.80% contradict the sum. With the two copies laid 1,000 samples apart 69% do [@2]. The two channels have the same tones at the same moments, so they are the two sides of one stereo recording. After 30.2 seconds its tones begin again. The recording is unknown, and it was not found in the other soundtracks held. It is not known who added the channels together. The test log describes [[test-log-soundtracks#is-revis-soundtrack-two-overloaded-sounds-laid-over-each-other|how this was tested]].

<details class="data" markdown="1"><summary>Three criteria of the test that were not met</summary>

A second program confirmed 93.3% of the places, where 95% was required. The mean of the two channels resembled the Twitter copy at 0.930, where 0.95 was required. Neither channel alone keeps strictly to two heights.

</details>

## The name

scottywiththebody pointed out that *Yom Revi'i* is Hebrew for Wednesday, literally "fourth day", and December 27, 2017, was a Wednesday. REVI was posted at 01:18 UTC on December 28, which was still Wednesday evening in the United States. [[zufcho]] has a similar reading.
