---
title: The LOCK family
order: 2
shows: "LOCK and RELOCK show one picture, DELOCK and REDLOC use one recording, and UPRIGHT repeats the grid of DELOCK"
summary: "LOCK and RELOCK share a picture, DELOCK and REDLOC share a recording, and UPRIGHT repeats DELOCK's grid as tiles."
tags: [LOCK picture, one pixel per frame, known song, sound used again, found by the community, in the 2022 answers]
sources: [LOCK, DELOCK, RELOCK, REDLOC, CRIMP, UPRIGHT]
evidence:
  - analysis/june-2022/lock_missing.txt | the pixels missing from both LOCK and RELOCK
  - analysis/lock-frames/dots.txt | the dots in LOCK and RELOCK compared
  - analysis/families/lock-links/sound_fine.txt | eight pieces of DELOCK placed in REDLOC
  - analysis/families/lock-links/upright3.txt | DELOCK's grid in UPRIGHT
  - analysis/families/lock-links/crimp.txt | CRIMP on DELOCK
  - analysis/harvest-elsewhere/second_check.txt | REDLOC in HARVEST, by a separate script
---
Four names, LOCK, DELOCK, RELOCK and REDLOC, belong together by their wording. This page compares what the videos themselves share, and adds [[upright|UPRIGHT]], which has a different name. The result is two separate groups: LOCK and RELOCK have one picture, and DELOCK, REDLOC and UPRIGHT have one recording or one grid. No content was found that joins the two groups.

<div class="tiles big" markdown="1">

::composite one-offs/lock@197.368 | LOCK
::composite one-offs/relock@197.368 | RELOCK, the same picture
::image REDLOC_composite.png | All frames of REDLOC laid over each other: broken green, blue and white lines at right angles on black

</div>

::family

## What is shared

The members in the order in which they were posted:

| Video | Shared with | What is shared | Measured result | Best unrelated result |
| --- | --- | --- | --- | --- |
| [[delock|DELOCK]], December 28, 2015 | LOCK | The name only | No common picture or sound found | |
| [[relock|RELOCK]], February 26, 2016 (UTC) | LOCK | Picture, very likely 250 × 250 | 49,342 frames in both, [[words#term-match-correlation-or-likeness|likeness]] 0.998 frame by frame; the same 13,158 pixels missing | |
| [[redloc|REDLOC]], March 19, 2016 (UTC) | DELOCK | Recording, 1.52 times slower | 8 of 8 pieces in order, within 0.04 s of a line; all eight as one stretch agree at 0.267, where 1 is identical | 0.185, in 28 other pairs |
| [[upright|UPRIGHT]], January 6, 2017 | DELOCK | Grid, reduced to 0.39 and repeated | 0.73 | 0.30, in 70 other pictures |

The scores of different rows cannot be compared with each other, because each test measures something else. Three uses outside the family belong to the same chain: the numbered videos of [[original-series#season-20-is-delock-in-pieces|season 20]], from December 26, 2015, are DELOCK's sound cut into pieces; the three tones of [[original-series#season-21|season 21]], from December 28, 2015, are [[test-log-soundtracks#are-season-21s-three-tones-a-stretched-piece-of-delock|a fifth of a second of DELOCK]], stretched; and [[harvest|HARVEST]], from October 2016, has REDLOC's sound.

## Evidence for each member <span id="how-we-know"></span>

- **Starting point.** [[lock|LOCK]] is the first video that was found to hold a picture.
- **Proven.** [[relock|RELOCK]] is LOCK's picture again. Both lack exactly the same pixels, which were skipped when the pictures were saved at 30 frames a second, [[true-sizes#why-the-number-of-frames-misleads|likely by YouTube]]. Only the small dots are in [[lock#do-the-frames-hide-anything-else|different places]]. The two soundtracks are different; a search at 1 to 20 times the speed found no shared recording, also after [[relock#inserted-silences|the silences in RELOCK's sound]] had been taken out.
- **Likely.** [[delock|DELOCK]] goes with LOCK by its name. The 2022 [[answers|answers]], likely from the creator, call it "a counterpoint." Nothing found in the two videos themselves ties them together.
- **Proven.** [[redloc|REDLOC]] has the same recording as DELOCK, 1.52 times as long and 8.5 semitones lower. ([Measurement](#one-recording-three-speeds))
- **Proven.** [[upright|UPRIGHT]] shows DELOCK, shrunk and repeated like a tile. One check of the [measurement](#one-grid-twice) failed.

## One recording, three speeds

The song is "Homesick" by Bailey's Lucky Seven, a record of 1922. Freezepond recognized it in DELOCK by ear, and FFW cleared REDLOC's sound in 2024 so that the song could be named there too. That the two videos sound alike was noticed at once: by piecat on March 19, 2016, and by Lamdba on the 24th. mnat [compared DELOCK with the record](https://github.com/MaheshNat/unfavorable-semicircle) and confirmed it on December 24, 2026 ([[delock#the-music-is-homesick|the figures]]), and [[test-log-soundtracks#do-delock-and-redloc-play-this-recording-of-homesick-or-only-the-same-song|a test by this project]] agrees for DELOCK and REDLOC. The videos were also compared with each other:

::sound analysis/harvest-elsewhere/harvest-then-redloc-then-delock-same-passage.mp3 | One passage from HARVEST, then REDLOC, then DELOCK

The place of DELOCK in REDLOC was found in three steps:

1. DELOCK was cut from 40 to 160 seconds into eight pieces of 15 seconds, after the voice.
2. Each was compared with REDLOC by the loudness of each pitch, at speeds from a quarter to four times, up to 24 semitones up or down, forward and backward. (A semitone is the step from one piano key to the next.)
3. All eight fit best at 1.524 times the length and 8.5 semitones lower. Their places lie in the right order on one straight line, and none is more than 0.04 seconds from it[@1]. [[test-log-soundtracks#was-redloc-made-from-a-longer-recording-than-delock|A later test]] with 31 pieces found the same from DELOCK's first second to its last ten.

::image analysis/family-pages/redloc-delock-dark.png | The eight pieces of DELOCK against every place in REDLOC

Slowing a recording by 1.524 lowers it by 7.3 semitones. The measured 8.5 shows that the pitch was also changed by itself; it was measured in steps of half a semitone. mnat's comparisons with the record agree: DELOCK is lowered by 4.33 to 4.40 semitones and [[redloc#sound|REDLOC by 12.7]], a difference of 8.3 to 8.4. None of the 28 other pairs of soundtracks placed more than one piece on a line. A repeated tune in the same song could make one piece fit in two places, but could not put all eight in order.

HARVEST's longest recording holds REDLOC's sound, slowed a further 2.0503 times and heavily overloaded. Of 27 pieces, all 27 agree on one place at this speed (26 of 27 in a check by a separate script), and 1 to 3 at 2.00, 2.04 and 2.06 times[@2]. [[redloc#reuse-in-harvest|The details]] are on REDLOC's page, and [[harvest|HARVEST's page]] shows where the recording is played. HARVEST's picture is a different one.

The order in which the versions were made is not certain. REDLOC was [[test-log-soundtracks#was-redloc-made-from-a-longer-recording-than-delock|likely made from a longer recording than DELOCK as posted]]: it starts about three seconds earlier, and the music that season 20 holds from before DELOCK's start fits there.

## One grid, twice

Kai45 saw that UPRIGHT's lower left holds DELOCK's middle square, and tukkek [rebuilt DELOCK from it](https://www.unfavorablesemicircle.com/UPRIGHT.puzzle.mp4) on August 5, 2021. For a measurement, UPRIGHT's moving frames were lined up and averaged, and DELOCK was reduced, repeated and slid under them.

::image analysis/families/lock-links/upright-delock.png | DELOCK, DELOCK repeated as a tile, and UPRIGHT. The orange box is the same square in each

- The best fit is 0.73, with one pixel of UPRIGHT equal to 2.58 of DELOCK.
- DELOCK turned or mirrored gives at most 0.47, and the best of 70 other pictures 0.30[@3].
- One check failed: 12 of DELOCK's 14 loose line ends are where they should be, but 69 of 9,879 wrong places do as well.
- The criteria set beforehand were therefore not all met. The link is proven by [[test-log-pictures#which-part-of-delock-is-in-upright-and-what-is-left-without-it|a later test]]: between the bars, the opening of DELOCK agrees best of 170 passages, in both halves of UPRIGHT and in both copies. The uneven stripes can also be matched by eye, in all four quarters of the picture.

## Related videos <span id="close-to-the-family"></span>

- **[[crimp|CRIMP]].** Its added-up frames make a square, which Lukidot laid over the middle of DELOCK. By measurement, [[crimp#comparison-with-delock|the fit was no better than chance]]. The similarity of the names is the remaining link.
- **[[recover|RECOVER]]** contains [[test-log-files#does-crimps-word-go-on-after-a-pause-and-is-its-flicker-in-recover|the same 19 frames of flicker]] as the start of CRIMP.
- **[[dual|DUAL]].** The answers say it is LOCK's picture turned into 3D depth. A search from every side [[dual|found no sign of it]], though a heavily changed copy could be missed.
- **[[brother|BROTHER]].** A likeness to LOCK that one member of the community saw was [[brother#is-lock-in-it|no better than chance]] when measured.

[[names-and-numbers|Names and numbers]] has what the answers say about each name.
