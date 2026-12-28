---
title: LOYAL
family: The OT channel
tags: [one pixel per frame, known song, found by the community, in the 2022 answers]
summary: "A video whose thirty-six minutes of harsh crackle were identified nine years later as the Fairy Tail theme slowed down. Its picture is 256 × 256."
date: 2016-12-24
group: ot
state: solved
shows: "A picture 256 × 256, and a slowed anime theme"
channel: "[[ot-channel|OT channel]]"
length: "36:24"
sources: [LOYAL]
evidence:
  - analysis/sharpened/CHECKS.txt | the test for sharpening, with every change of a rule
  - analysis/mnat-repo/pictures/loyal.txt | the rows that return, the end of the sound, the rate
  - analysis/disputed-pages/facts.txt | the size, and the share of colored pixels in each quarter
---

LOYAL is a video of 36 minutes 24 seconds, posted around December 24, 2016. It is one of two original videos on the [[ot-channel|OT channel]]; the other is [[cullet]]. Little work was done on it at the time, because the channel was thought to be a copycat.

::video one-offs/loyal

## The picture

::composite one-offs/loyal@256 | Picture reconstructed from LOYAL, with 256 pixels to a row. The four quarters have different pictures

Mark The Third made the [[composites|composite]] on the community wiki. The video has 65,537 frames, of which [[test-log-sizes#which-videos-show-their-first-frame-twice|the first is shown twice]]. The other 65,536 are exactly 256 × 256. The [[words#term-match-correlation-or-likeness|likeness]] of pixels one row apart is 0.18, against 0.08 one place off and 0.01 as the median of 686 other distances [@1].

The picture is divided into quarters of 128 × 128. In the top left one 40% of the pixels are colored, mostly in pure red, green, blue, yellow, magenta and cyan. In the other three 3% to 4% are, and the rest is almost all black and white. What it represents is unknown. In the top left quarter [[test-log-dots#is-a-second-picture-woven-into-loyal|the even and the odd rows differ]]: the even rows are bluer and the odd ones redder from top to bottom, and rows two apart are alike (0.16) while neighbors are not (-0.12). The other quarters do not show this. Whether these are two pictures, or one picture with two tints, [[test-log-dots#are-the-two-kinds-of-row-in-loyal-two-pictures|is open]]: a program that tells such cases apart leans toward one picture, below the certainty asked beforehand. Neither set of rows was found in 464 pictures held here.

::image analysis/small-picture-leads/loyal-rows-apart.png | The top left quarter of LOYAL as it stands (left), and its even and odd rows apart (right)

A pattern of 64 rows is [[test-log-pictures#which-other-flat-pictures-hold-a-copied-part-of-themselves|proven]] to repeat downward. All four strips resemble each other at the same place, in the left and in the right half (0.06 to 0.13, and at most 0.05 at 200 other moves). [mnat](https://github.com/MaheshNat/unfavorable-semicircle) published this on December 25, 2026 ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl), `loyal_has_a_64_row_tile`), with a different pattern in the left and in the right half. This project compared the picture with itself moved down. In the lower half of the picture, on the left, the move by 64 rows gives the highest likeness of all (0.10, median 0.03). On the right it gives 0.12, the highest apart from a move by two rows (0.14). The left and right halves do not resemble each other at any move (0.04 at most).

The top right quarter was likely sharpened several times. It consists of mazes of black and white stripes, one pixel wide, which repeated sharpening leaves. A program trained on 3,067 test pictures called this quarter sharpened in all three color channels (0.91 to 0.93, limit 0.9). The bottom right quarter stays just under the limit in one of them (0.88), and the two left ones clearly under it. With its rows in random order the top right quarter gives about 0.2. The filter is not the one likely used in [[breadth#a-second-picture-in-the-hues|BREADTH's hidden picture]]: a repeated unsharp mask agrees better. The number of passes is not known, and nothing recognizable came back when the filter was undone. The test log gives [[test-log-pictures#which-other-pictures-were-sharpened-several-times|the details]].

::image analysis/sharpened/loyal-sharpened.png | Comparison of LOYAL with sharpened pictures. The upper row shows the top right and bottom right quarters of LOYAL, and the top right one with its rows in random order. The lower row shows a photograph used as a test by this project, the same after ten passes of an unsharp mask, and after ten passes of the 3 × 3 filter found for BREADTH. The resemblance to LOYAL is in the fine pattern only

The 2022 [[answers|answers]], likely from the creator, call it "layered noise/patterns, likely from scratch," so there may be no source picture to look for. This cannot be checked.

::cloud one-offs/loyal | The colors of LOYAL as points in space, also made into a 3D composite by Lukidot. They trace the edges and corners of a cube. Pure colors have every channel at 0 or 255, which are the corners

[[test-log-pictures#does-any-other-flat-picture-hold-drawn-letters|A search for drawn letters]] found none 11 pixels high or more at full contrast. Smaller or fainter ones could have been missed.

## The song

In November 2025 N25_CT13 sped up the crackling soundtrack and heard "awesome violin music." A day later Lukidot named it: the [theme](https://youtu.be/kIwmrk7LoDk?t=36s) of the anime *[Fairy Tail](https://en.wikipedia.org/wiki/Fairy_Tail)* (2009 to 2019), by Yasuharu Takanashi. Lukidot says that the exact recording is a [popular cover](https://www.youtube.com/watch?v=o87hNhgfZvI) with 30 million views. The identification was made by ear.

The recording is the duet by Taylor Davis and Lara de Wit. This is proven for the sixth of LOYAL that could be compared. [mnat](https://github.com/MaheshNat/unfavorable-semicircle) compared LOYAL with the public preview of 30 seconds and published the result on December 24, 2026, with details a day later (`loyal_is_the_fairy_tail_duet`). This project [[test-log-soundtracks#is-loyal-the-duet-of-taylor-davis-and-lara-de-wit|repeated the comparison]] with mnat's program and with one of its own: each of the preview's 29 whole seconds was sought in all of LOYAL, and all 29 lie at one constant distance. Three other recordings, and the preview played backward, give one piece each. The preview covers LOYAL from 8:44.5 to 14:47.7, and there is no cut in this part. The other five sixths were not covered by either comparison.

::image analysis/mnat-round20/loyal-duet.png | Six seconds of the preview (top) and of LOYAL at its original speed (middle). Below, 27 milliseconds of both waves, with LOYAL turned over

The song was very likely slowed 12.106 times. mnat measured 12.10594 from the music. This project had measured from the noise alone that the sound [[test-log-files#which-soundtracks-play-values-at-a-steady-rate|has 7,285.675 steps a second]] [@2]. That is twice 3,642.84, and 44,100 divided by 3,642.84 is 12.10595. The two figures were found in different ways and agree to one part in a million. Why there are two steps for each value of the original is unknown. They are not the left and the right side read in turn, because both kinds of step follow both sides equally.

::sound analysis/mnat-repo/pictures/loyal-12-times-as-fast.mp3 | LOYAL from 10:00, played 12.106 times as fast and made quieter, 21 seconds long

The sound stops at 36:00.0, and the last 24 seconds are silent. According to mnat, the music breaks off in the middle of a note, about 9.6 seconds before the end of the album's track. The wave stands at its highest or lowest value nearly all the time, [[test-log-files#are-the-sounds-that-rest-at-the-lowest-value-computer-files|as an overloaded sound does]], which agrees with music made much too loud. It is at the lowest value 83% of the time in the part that the preview covers, so the wave was shifted off its zero line when it was overloaded. This does not explain everything: LOYAL follows the song in 80% of the cases, and the song overloaded by this project in 96% or more. The difference grows with the loudness of the song, as an added voice or noise would not do. An effect, or another version of the recording, is likelier than a second sound. What was done is unknown.

The [sped-up version](https://github.com/ufscwiki/Unfavorable-Semicircle-Wiki/blob/master/docs/loyal_spedup.ogx) is very loud.

It is the fourth distorted song found, after [[retio]], [[delock]] and [[redloc]].

## The name

The community wiki suggests that the channel was "loyal" to the original creator. No evidence supports this.

## Reddit at the time

[♐♐LOYAL](https://www.reddit.com/r/UnfavorableSemicircle/comments/5k3pwg/loyal/) · [About "Loyal"](https://www.reddit.com/r/UnfavorableSemicircle/comments/5poe58/about_loyal/)
