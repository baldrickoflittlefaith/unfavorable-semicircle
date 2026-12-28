---
title: BROTHER
names: [brother video, brother videos]
family: Pictures
tags: [one pixel per frame, edges that join, sound not explained, in the 2022 answers]
summary: Thirty-two videos that form one picture of 512 × 512 pixels, drawn in outlines. Its subject is unknown.
date: 2016-09-23
until: 2016-11-19
count: "32"
held: "all"
group: second
state: solved
shows: "A picture in outlines, 512 × 512, which joins with copies of itself at the edges"
channel: "[[second-channel|Second channel]]"
length: "6:04 each"
sources: [BROTHER, recursive_composites]
evidence:
  - viewer/build.py | compares the soundtracks, bit for bit
  - analysis/brother-layers/width.txt | the slanted lines at the edges, with planted layers as controls
  - analysis/brother-layers/coordinator_check.txt | the same found by separate code
  - analysis/mnat-repo/pictures/square.txt | the repeated square: all moves of the picture against itself
  - analysis/mnat-repo/pictures/square2.txt | its size, its edge, and where the opposite edges join
  - analysis/brother-page/draw.py | draws the two squares, their differences and the exact brightnesses
  - analysis/brother-tile/exact.txt | the edges, without the 16 surplus colors
  - analysis/brother-tile/borders.py | an earlier test, with the frames spread evenly
  - analysis/brother-tile/borders.txt | the numbers
---
BROTHER is a series of 32 videos on the second channel, posted from September 23 to November 19, 2016. Together their frames make one of the clearest pictures known, [[true-sizes|512 × 512]] pixels in size:

::image analysis/brother-texture/brother-exact.png | Picture reconstructed from BROTHER 0 to 31, shown at twice the true size, with the repeated frames and 16 surplus colors removed

The subject is unknown. To this project it looks, by eye, most like a key, with a round head that has a ring inside it, a narrow neck with a collar, and a long straight shaft. Members of the community also saw a key, with something solid beside it. No teeth can be identified, and the fainter straight lines around it are unexplained. The likeness has not been tested.

The 2022 [[answers|answers]], likely from the creator, say BROTHER is "layered noise/patterns, started from image of desert." They do not mention a key, and no desert is visible. If they are right, the key may be a chance resemblance, or a shape laid on top.

::video series/brother-0 | The playlist has 33 videos with 352,619 frames, because BROTHER 2 was posted twice. The picture uses one of the two copies, and so 32 videos with 341,929 frames

[All 32 videos joined](/viewer#composites/series/brother@667.83) can be opened in the composite maker.

<details class="data" markdown="1" open><summary>Working on this picture</summary>

- **File.** [BROTHER-picture.png](/wiki/file/analysis/brother-page/BROTHER-picture.png) (0.2 MB) is the picture at its true size of 512 × 512 pixels, without the repeated frames and the 16 surplus colors. It is the output of `picture_size.py` in the box ["Check this page"](#check-this-page).
- **Axes.** The first pixel of BROTHER 0 is at the top left. The pixels follow from left to right and then from top to bottom.
- **Row length.** In the composite maker a row takes 667.83 frames, because 30 frames show only 23 different pixels: 512 × 30 ÷ 23 = 667.83.
- **What was tried.** [The table of techniques](/wiki/coverage?row=BROTHER#the-table) lists every test of BROTHER, with links to the entries.
- **What would settle it.** The entry in [[ledger|the open problems]] names the evidence that would identify the picture or its source.

</details>

| Statement | Certainty |
| --- | --- |
| The picture is [512 × 512 pixels](#size-and-slanted-lines) | Proven. At 23 pixels a second the frames give 262,145.6 pixels, and 512 × 512 is 262,144 |
| [One square of it](#tiling) stands in it twice | Proven. Inside the square 31.6% of the lit places are equal, and outside it 3.4% |
| It was [made into a repeating tile](#joining-of-the-edges) on purpose | Very likely |
| Its slanted lines have [two directions](#band), and are level and upright after a turn of 45 degrees | Proven. Most lines run at 45 degrees, to within about one degree |
| A level picture of 512 × 512 [was turned](#band) to make it | Possible |
| It shows a key | An impression by eye, not tested and not graded |
| [The source](#searches-for-a-source) of the picture | Unknown |

## Size and slanted lines

The 32 videos have 341,929 frames, 30 a second. At 23 pixels a second that is [[true-sizes|262,145.6 pixels]], and 512 × 512 is 262,144. The surplus frames are repeats. Counted video by video, 16 colors are left over, which are [[test-log-sizes#where-do-brothers-16-surplus-colours-lie|very likely]] the first color of each of videos 16 to 31 [@1]. Without them the total is exactly 512 × 512, and no part of the picture is out of place.

The slanted lines are not a layer of another width. Many lines lean by one pixel a row, to within about 0.01, and so stand upright at a width of 511. At the left and right edges they go on one row lower, as lines at 45 degrees do when a square picture is tiled (a [[words#term-match-correlation-or-likeness|likeness]] of 0.28, where 1 is identical and 0 is unrelated). A layer 511 pixels wide would go on in the same row, [[test-log-sizes#are-brothers-slanted-lines-a-layer-511-pixels-wide|which fits much less well]] (0.10) [@2]. In the second picture below, the lines that move left going down are partly taken out.

::image analysis/brother-layers/removed.png | BROTHER as sent, without the slanted lines, the lines alone (made 3 times brighter), and the picture with each row slid by one more pixel, where the slanted lines stand upright

## The repeated square <span id="tiling"></span>

One square part of the picture is proven to occur twice. [mnat](https://github.com/MaheshNat/unfavorable-semicircle) published this on December 25, 2026 ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl), `brother_repeats_one_square`), and this project confirmed it with separate code [@3]. The square stands on a corner, its sides are about 212 pixels long, and its middle is the middle of the picture. The second copy lies 256 rows lower and 256 columns further right, half the picture each way, and is therefore cut into four quarters at the corners of the picture.

::image analysis/brother-page/square.png | The square in the middle of BROTHER (left) and the same square at the corners (right), where the four quarters were put together by this project. Both hold the same shapes with other dots. At the right the lines stop at the upper right side of the square. The orange outline was added

- **The place.** The picture was laid on itself at all 262,143 moves. After the two moves by a single pixel, the move by 256 and 256 has the most lit pixels of equal color, 15.0%, where the median of all moves is 2.5%. The program `copied_parts.py`, in the box "Check this page", finds the move and the edge of the square from the videos alone.
- **The edge.** Inside the square 31.6% of the lit places are equal, outside it 3.4%. The change comes within one step of 10 pixels, from 30.6% to 5.6%, so the edge is hard.
- **The original.** Neither square is the original as it stands. The square at the corners was laid over the picture: at its edge neighboring lines are less alike (0.23) than at the edge of the middle square (0.42), as mnat also found. [[test-log-pictures#which-of-brothers-two-equal-squares-is-the-original|Its colors are older]], however, since 83% of its lit values lie on eight exact brightnesses, against 28% in the middle square and 33% in the rest [@4]. The program `older_colours.py` in the box "Check this page" chooses the exact levels by itself and gives 85%, 30% and 33%. Both squares therefore very likely come from an older picture with few colors. The middle and the rest were changed later, and the corners were not. The change [[test-log-pictures#can-the-change-to-brother-outside-its-corners-be-learned-and-undone|could not be undone]]: a rule learned on half of the square gives 30% of the lit pixels in the other half their older brightness, against 28% without any rule. What the change was is unknown.
- **Lines in the corners only.** [[test-log-pictures#what-does-brothers-corner-square-hold-that-the-middle-lacks|Five long lines]], level in the picture as posted, cross most of the corner square and are nearly gone in the middle one. No other line and no area is lacking. What they are is unknown.

::image analysis/brother-page/square-as-posted.png | The square as posted, three times its size, with the four corners put together (left) and the middle (right)

::image analysis/brother-page/square-lacking.png | The same two squares, turned by 45 degrees. Pixels that are lit in one square and dark in the other are blue

::image analysis/brother-page/levels.png | Brightnesses in the two squares. The upper panels show the same place in both squares. The lower panel shows the share of exact brightnesses over the whole picture, in which the four corners stand out. In this drawing they are read from the average color of each frame

### Joining of the edges

Opposite edges of the picture join, for the most part. The community had shown this with a tiled picture. At the true size its left edge continues its right edge, and its top continues its bottom, so copies laid side by side [[composites#pictures-that-tile|join]]. Each edge was compared with the opposite one at all 512 shifts. The 16 surplus colors were left out [@6]:

| Edges | Without a shift | One pixel over | Neighboring lines inside: without a shift, one pixel over |
| --- | --- | --- | --- |
| Top and bottom | 0.295 | 0.315 | 0.36, 0.35 |
| Left and right | 0.304 | 0.299 | 0.40, 0.34 |

The edges are therefore somewhat less alike than neighboring lines inside, but far more than by chance: of the 512 shifts, at most one other does as well as the unshifted place. At top and bottom the best place is one pixel over by a small margin. Neighboring lines inside fit nearly as well there, because many lines of the picture run at 45 degrees. The large shape runs off one edge and in at the other. Left and right do not join everywhere: [[test-log-sizes#are-brothers-slanted-lines-a-layer-511-pixels-wide|32 of 72 slanted lines]] go on across the edge, against about 72% at places inside the picture, and in rows 256 to 319 there is no join. [The square described above](#tiling) accounts for this. Of [[test-log-pictures#do-other-flat-pictures-join-up-with-copies-of-themselves-at-the-edges|58 pictures and parts tested in the same way]], only [[sn-brother|⊕BROTHER]], and only from top to bottom, passed as well.

The square is the reason why the picture tiles. If the square was laid over the corners of a picture that did not tile, opposite edges should join near the corners and not between them. This prediction was written down before the measurement, which agrees with it [@5]:

| Edges | Within the square, 290 pixels | Between, 202 pixels |
| --- | --- | --- |
| Left and right | 0.40, second best of 512 shifts | 0.09, 71st |
| Top and bottom | 0.39, second best of 512 shifts | −0.04, 319th |

Copying the middle of a picture over its corners is a known way of making a tile. BROTHER was therefore very likely made into a repeating tile on purpose, by a person or a program. The program is unknown. According to mnat, the program Paint Shop Pro has such a method, called Corner. It [[test-log-pictures#could-paint-shop-pros-corner-method-have-made-brothers-tile|can give the shape of the tile]], as can a mask drawn by hand, but does not explain why the corners hold an older state of the picture.

## Searches for a source

The two usual edge filters, [Sobel](https://en.wikipedia.org/wiki/Sobel_operator) and Find Edges, were not applied after the square was copied. Such a filter would have drawn the border of the square on at least three of its four sides, whereas BROTHER has a line on one. mnat published this on December 25, 2026, and [[test-log-files#do-seven-more-of-mnats-entries-hold|this project confirmed it]].

According to other tests by mnat, published on the same day and not checked here, the straight lines around the main shape are no lettering, and they match none of 1,343 published circuits, diagrams, interfaces and icons. Maps and floor plans were not covered. Readers saw a standing figure in the picture once, and in a second test none of six did, so this reading was withdrawn.

No source was found. BROTHER was [[test-log-pictures#is-brother-an-edge-filtered-copy-of-a-published-texture|compared with 1,901 published textures and pictures]], 111 of them from the starter content of the Unreal game engine, through six edge filters and at every shift. None matched. Of 24 textures outlined by this project in the same way, 19 were recovered, and the other five had come out blank.

::image analysis/brother-texture/brother-exact-tiled.png | Four copies of the picture laid side by side at the true size, with the repeated frames and surplus colors removed

People on the Discord have seen a wrench, a map and Gemini in the picture. Ryallin [wrote in 2017](https://www.reddit.com/r/UnfavorableSemicircle/comments/6rwp2u/) that it "might be a statue."

::cloud all/brother | The colors of the frames as [[3d-composites|points in space]]. Because the frames are the pixels of a flat picture, the cloud shows which colors occur and does not form an object

## The picture turned level, and its band of bars <span id="band"></span>

Most straight lines of BROTHER run at 45 degrees, to within about one degree. Turned by that angle they stand upright or level. Without the [copied corners](#tiling), a level picture in the form of an octagon remains:

::image analysis/brother-level/level-proven-turned-90.png | BROTHER turned by 45 degrees, without the copied corners, at four times its size. Missing parts are gray. The picture can also be seen [the other way up](/wiki/file/analysis/brother-level/level-proven-turned-270.png)
::image analysis/brother-level/level-soft.png | The same, with each dot spread a little and brightened by this project

It covers 83% of BROTHER. The four corners of the octagon are missing, and no way was found to recover them. No other cut is proven, and no other repeated part was found. [[test-log-pictures#can-the-level-picture-behind-brother-be-put-together-again|The measurements]] are in the test log.

The octagon has the size of a turned square picture. Between its cut sides it measures 510.5 × 511.9 pixels [@7]. A level picture of 512 × 512, turned by 45 degrees on a canvas of its own size, loses its corners and leaves four empty ones with sides of 150 pixels. In BROTHER the copied corners have sides of about 150 pixels. This origin is possible but not proven: the trace that a turn leaves in the pixels was found in one of two directions only. A square cut out by hand would give the same shape. Of the other flat pictures, [[test-log-pictures#does-any-other-flat-picture-hold-a-turned-picture|none was proven]] to have two such directions; the top left panel of [[golden|GOLDEN]] comes nearest. The method recognized only 4 of 20 pictures turned for comparison, so others may have been missed.

The angles alone fit a level picture that was turned, but also a drawing made with slanted lines. Some exactly level lines stand beside the slanted ones in the posted picture. The outlines are sharp, so they were not turned afterward with smoothing. They are not closed, and two attempts to fill them with light and dark failed. [[test-log-pictures#is-brothers-band-of-bars-part-of-a-level-drawing-and-does-it-stand-there-twice|The measurements]] are in the test log.

The band of bars at the left edge is a cut-off copy. It consists of outlined upright bars at rows 370 to 440 and lies inside the [square that stands twice](#tiling). The same bars stand in the middle of the picture, 256 rows higher and 256 columns further right ([[words#term-match-correlation-or-likeness|likeness]] 0.748; the best of 1,000 random places reaches 0.246). The straight side of the band is the edge of the copied square. In the middle the bars go on beyond it, so their equal height is partly a result of the cut.

::image analysis/brother-band/where-it-repeats.png | BROTHER at three times its size, with orange lines around the square that stands twice and blue lines around the band of bars at both places
::image analysis/brother-band/bars-full-length.png | The complete bars in the middle of the picture, level and enlarged six times, shown upright, turned by 180 degrees, and mirrored in two ways

What the bars show remains open. [[test-log-pictures#does-any-other-flat-picture-hold-drawn-letters|A detector for drawn text]] had marked the cut-off copy. [[test-log-pictures#were-pictures-laid-out-wrongly-in-the-set-that-many-tests-used-and-which-answers-change|The complete bars in the middle]] were then read in the exact layout, in both slanted directions, and no word was found: the best real word scored 4.22 against 4.01 for shuffled ones, and 4.08 against 6.00, where a lead of 0.5 was asked. The test read only 2 of 6 words drawn for comparison, so it is weak evidence that the bars are not letters.

## Posting <span id="how-it-was-posted"></span>

BROTHER 0 came out on September 23, 2016, the same day as [[recover]]. Sixteen videos, 0 to 15, were posted by October 5, and the series was then assumed to be finished. [[harvest]] followed five days later. Then on November 14 BROTHER 16 appeared, and the rest followed by November 19. BROTHER 2 was uploaded twice, eight hours apart, as limeblossomtea [noticed at the time](https://www.reddit.com/r/UnfavorableSemicircle/comments/549hyu/). There is no difference between the copies: picture and sound are the same, bit for bit. The later part overlaps with [[locus]], and LOCUS 0 to 6 were posted between BROTHER 22 and 31.

The [[stabilitory-newing|Stabilitory Newing]] channel has its own, different ⊕BROTHER of 56 videos, which began on September 3. See [[sn-brother]].

## Sound

The sound is in stereo, different on each side. 59ekim noted that "the left channel is a square wave merged with the right channel's audio." BROTHER 1 sounds like a more distorted BROTHER 0.

The 32 videos have 18 different sound files but only ten different recordings. Eight of the recordings in BROTHER 0 to 15 return in 16 to 31, each about 0.046 seconds later (median likeness 0.999 or more). The page on soundtracks shows [[soundtracks#one-recording-in-different-files|which recording is in which video]]. The delay suggests a further round of compression, but the cause is not established. The largest groups that share one file, bit for bit, are 18, 24, 25, 27 and 29, and 0, 7, 11 and 12.

BROTHER 9 and 3 are very likely one recording cut in two. On the right side a strong pulse [[test-log-soundtracks#do-the-steps-at-equal-distances-in-brother-brill-49999-and-harvest-come-from-the-sound|returns every 5.5786 seconds]], at 14 of 24 places from 3:53 to the end of BROTHER 9 and 38 times from the start of BROTHER 3 to 3:29. When BROTHER 3 is laid behind BROTHER 9, the pulses run on with an error of 5 milliseconds, and the sound at the join is alike [@8]. In BROTHER 30 and 23, which hold the same two recordings, the error is 42 milliseconds. BROTHER 1 likely follows BROTHER 3. The other recordings do not have the pulse. What made it is unknown.

::image analysis/regular-steps/brother-9-then-3.png | The loudness of the right side of BROTHER 9 and then BROTHER 3, in lines of 5.5786 seconds, in which brighter means louder. The upright band is the pulse, and the orange line, added by this project, is the join

## The name

It might refer to the companion channel, or to [[astrology|Gemini, the twins]].

<details class="data" markdown="1"><summary>Copies of the 32 videos on YouTube</summary>

[0](https://youtu.be/CZhfDh5QtAM), [1](https://youtu.be/r0NhOvQXavo), [2](https://youtu.be/mRR3qssmF3A), [2 again](https://youtu.be/hgxBC1Y5h30), [3](https://youtu.be/4hHBEJe_AB8), [4](https://youtu.be/jM4zcHTybY8), [5](https://youtu.be/4k3CtSNqLpc), [6](https://youtu.be/5PzB1DL5KKY), [7](https://youtu.be/zz1m9m-Z_J4), [8](https://youtu.be/TSJS2Tux95U), [9](https://youtu.be/x7lt_iEtQG8), [10](https://youtu.be/LPsA5KCyuoI), [11](https://youtu.be/443Tj72UZvg), [12](https://youtu.be/ojxlJhr1wyk), [13](https://youtu.be/RTZT2m-RAh0), [14](https://youtu.be/jz1WXkZGYEY), [15](https://youtu.be/-jx_EEKHnVQ), [16](https://youtu.be/iWv53T1IVas), [17](https://youtu.be/5TryJ7ScD74), [18](https://youtu.be/KDxIJmJy-aM), [19](https://youtu.be/uqLijLJ36FQ), [20](https://youtu.be/-M6BWNAGWT4), [21](https://youtu.be/hT7RonpeX4k), [22](https://youtu.be/MWOHihtED7k), [23](https://youtu.be/csGSins5kFk), [24](https://youtu.be/ViokMyFr-f4), [25](https://youtu.be/xi9FUkLsKCk), [26](https://youtu.be/V84aPCDjqwo), [27](https://youtu.be/1IiWzMVIowU), [28](https://youtu.be/nxtei2UZlY8), [29](https://youtu.be/i4NuIORIwvI), [30](https://youtu.be/hDrvoif4X64), [31](https://youtu.be/mibS4C4fdSM)

</details>

## Comparison with LOCK <span id="is-lock-in-it"></span>

In December 2026 Beb-0 laid BROTHER over [[lock|LOCK]] and saw a resemblance near the bottom. Both have a round shape and a bright slanted band. This project compared them at many sizes, in every position, turned, mirrored and as a negative, whole and in parts. LOCK fits BROTHER no better than unrelated pictures do: 27 of 65 others fit better. As a check of the method, the same search placed [[relock|RELOCK]] first for LOCK, and a piece of [[brine|BRINE]] first for the BRILL picture. No sign was found that BROTHER and LOCK share a picture. Beb-0's exact overlay was not available, and a very faint or bent copy could have been missed.

::image analysis/families/brother-lock/brother-lock.png | Comparison of BROTHER with LOCK. The upper row shows BROTHER, LOCK, and one over the other. The lower row shows the best fit found, in the orange box, for which LOCK had to be turned, mirrored and reversed. Only one curved edge lines up
