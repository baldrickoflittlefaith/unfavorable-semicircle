---
title: STRAND
family: Second account (disputed)
also: {disputed: The second Twitter account}
tags: [one pixel per frame, sound not explained, lost videos, disputed author]
summary: "198 clips of one minute, posted in one night just before Christmas 2017. They are proven to be cut from longer clips of two pictures: one 599 pixels wide, and the picture of SECOND, 2,999 wide. Only two clips are held; the rest is known from a picture by extra, a member of the community."
date: 2017-12-23
until: 2017-12-24
count: "198"
held: "2"
group: disputed
state: partly solved
shows: "Pieces of two pictures: one 599 wide, and SECOND's"
channel: "[[twitter|Twitter]], second account"
length: "1:00 each"
sources: [STRAND, "https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl | mnat's list of findings: the record strand_repeats_frames_of_second"]
evidence:
  - analysis/mnat-repo/first/strand_spacing.txt | how far apart the clips stand in their picture
  - analysis/mnat-repo/first/strand_in_second.txt | the clips 100 to 198 found in SECOND
  - analysis/twitter-pages/draw.py | takes the repeats out of extra's picture and compares the saved clips with it
  - analysis/twitter-pages/draw.txt | its results
  - analysis/twitter-pages/later.txt | frames, repeats and row lengths of the two saved clips
  - analysis/twitter-pages/counter.txt | the number of clips
---
STRAND was posted by the [[twitter|second Twitter account]] on the night of December 23 to 24, 2017, from 23:52 to 04:41 UTC, ten days after [[second]] ended. The titles run from 0 to 198, and 63 was skipped. Each clip lasts one minute, and each frame is one pixel of a [[composites|composite]]:

::image analysis/mnat-repo/first/strand-upper-filled.png | Clips 0 to 99 of STRAND in their right places, 599 × 300, made by this project from the picture by extra, a member of the community. A sixth of the pixels was never posted and is copied from the rows above and below

The series has two halves, and neither is complete. Every clip is proven to be the first 60 seconds of one that was 72 seconds long:

- Clips 0 to 99 hold a picture 599 wide, dark red and green under a few long cyan lines. No subject has been recognized.
- Clips 100 to 198 hold part of the picture of [[second|SECOND]], which is nearly black there.

## The clips were cut short <span id="cut-short"></span>

Clips 100 to 198 are taken from SECOND. [mnat](https://github.com/MaheshNat/unfavorable-semicircle) published on December 25, 2026, that they show the same frames as the SECOND clips with the same numbers, cut to 60 seconds. This project repeated it: 98 of 99 stand at their own number, with a middle [[words#term-match-correlation-or-likeness|likeness]] of 0.97; read backward they reach 0.42 at most [@second-1]. The other, number 117, is one that SECOND skipped, and [[second#strand|STRAND's clip fills the hole]].

Clips 0 to 99 were cut in the same way. This project found it on December 25, 2026. The posted clips have 1,500 pixels each. If they were whole, the picture would line up with the clips 1,500 pixels apart. Every distance from 1,500 to 2,399 was tried, on pairs of pixels that lie in different clips:

| Distance between clips | Clips 0 to 49 | Clips 50 to 99 |
| --- | --- | --- |
| 1,500, as posted | 0.00 | −0.04 |
| 1,799 | 0.25 | 0.24 |
| **1,800** | **0.33** | **0.33** |
| 1,801 | 0.26 | 0.25 |

A clip of 1,800 pixels lasts 72 seconds, the length of the clips of SECOND. The last 12 seconds of each are missing.

::image analysis/mnat-repo/first/strand-upper-spaced.png | Clips 0 to 99 joined as posted (left), and set 1,800 pixels apart, with the missing part in gray (right). Only on the right do the shapes hold together

Where the longer clips of this half come from is unknown. SECOND had an earlier run, with the numbers 0 to 926 and other content, of which nothing is held. It may be the source, but this cannot be tested.

## The size

The row length is 599. Two clips survive as copies on YouTube, [STRAND 0](https://youtu.be/Zi-uLgHqHm0) and [STRAND 1](https://youtu.be/_rWvYAIGyHo). In both, every sixth frame equals the one before, which is the trace of a picture made at 25 frames a second and saved at 30 ([[true-sizes]]). Without the repeats each has 1,500 pixels. Pixels 599 apart then have a likeness of 0.29, and at 598 and 600 it is 0.24 and 0.21 [@1].

extra had found the same number, but the repeats were left in the picture. In it 99% of the pixels at every sixth place equal the one before, against 27% at the other places. Its rows therefore do not lie under each other, and its own best row length is 719, which is 599 with a repeat after every five pixels.

::image Strand_599.png | STRAND as published by extra, 599 wide with the repeats

::image Strand_shift.png | The same picture, shifted by −0.00127 pixels a row

With the repeats taken out, extra's picture is best at 599. The upper half gives 0.19 there, against 0.15 one pixel to either side.

::image analysis/twitter-pages/strand-599-repeats-out.png | The whole series with the repeats taken out, joined as posted, 599 wide

The lower half belongs to a picture 2,999 wide. Joined as posted it has no row length: [[test-log-colours#six-tests-of-shapes-and-pixel-orders-with-present-inputs|none from 9 to 1,599]] fits. With clips 118 to 198 set 1,800 pixels apart the likeness is 0.46 at 2,999, against 0.29 and 0.23 one pixel to either side.

The two saved clips were compared with their expected places in the picture, the first and the second 1,500 pixels. They differ from it by 6 levels of 255 on average, and by 57 or more at every other place tried. The 1,500 pixels where number 63 belongs are black. extra had therefore left an empty place for it.

::cloud picture/strand-599 | The colors of extra's picture as points in space. Taking out the repeats does not change which colors occur

## The sound

STRAND 0 and STRAND 1 very likely play pieces of one longer sound. The sound of STRAND 1 begins 36.996 seconds into that of STRAND 0, where seven pieces of the wave agree, so the last 2.2 seconds of sound in STRAND 0 are repeated. STRAND 0 is silent from 39.2 seconds to its end. [[test-log-sound#do-the-soundtracks-of-second-and-strand-hold-text-the-handshake-or-a-file|No text, no handshake and no file]] was found in either. The sound of the other clips is not held.

## Number of clips

The account's own count of its tweets was 5,830 after SECOND and 6,030 at the end. Two of those 200 are [[revi]] and the [[tweets-2017|last text]], which leaves exactly 198 for STRAND: the numbers 0 to 198 without 63 [@2]. That number was therefore not online when the count was saved, in September 2018. Its post likely failed, but a deletion would leave the same count.

There was one pause, of 2 hours 40 minutes, before STRAND 193.

## The name

"Strand" has [many meanings](https://en.wikipedia.org/wiki/Strand). One is a [programming language](https://en.wikipedia.org/wiki/Strand_%28programming_language%29) for parallel computing.

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **One picture, December 25, 2026.** This page described the series as one picture of 599 × 499 with a lower half of unknown width. It consists of pieces of two pictures, with gaps between the pieces.
- **One longer sound.** This page called it proven that STRAND 0 and 1 play pieces of one sound. It is very likely, because one control exceeded its limit: played backward, the sound reached a likeness of 0.69, where 0.5 was allowed. The seven pieces that agree reach 0.80 to 0.91.

</details>
