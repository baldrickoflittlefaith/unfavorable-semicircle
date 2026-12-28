---
title: MOTH
family: Pictures
tags: [one pixel per frame, handshake, sound not explained, Blender, found by the community, found by this project, first published by mnat, in the 2022 answers]
summary: "Fifty-five videos, nearly all of nine and a quarter hours, 508 hours in all. They repeat one square chart of 99 × 99 colors, which is a flat sheet in 3D. The order of reading is that of a grid cut up in the 3D program Blender."
date: 2017-01-28
until: 2017-03-04
count: "55"
held: "all"
group: second
state: solved
shows: "One chart of 99 × 99 colors, repeated throughout"
channel: "[[second-channel|Second channel]]"
length: "9:15:33 each"
sources: [MOTH, Timeline]
evidence:
  - analysis/mnat-round14/moth_top.txt | the highest lines of the sound, calculated and heard
  - analysis/mnat-repo/solids/moth_phaser.txt | the second stretch of sound, compared with a phaser
  - analysis/mnat-repo/solids/CHECKS.txt | the marks set before these tests
  - analysis/moth-unphased/CHECKS.txt | the phaser reversed, and known sounds sent through the same chain
  - analysis/moth-page/walk/sound_checks.txt | tones and channels
  - analysis/moth-page/walk/same_sound.txt | the four sound files compared
  - analysis/moth-page/walk/silence.txt | when there is sound
  - analysis/ramps/results/moth-gap.txt | the missing video
  - analysis/frame-rate/results/moth_square.txt | the groups of six frames
  - analysis/shapes-pages/measure.txt | the thickness of the sheet
  - analysis/handshake-page/spans.txt | the handshake
---
MOTH is a series of 55 videos on the second channel, posted from January 28 to about March 4, 2017. They are numbered 0 to 55, and 46 is missing. A full video lasts 33,333⅓ seconds at 30 frames a second, which is a million frames, the same number as in [[stem]]. Tomas F (tomasfra) [worked this out](https://www.reddit.com/r/UnfavorableSemicircle/comments/5rbozs/) when the series was new. Each frame is one plain color with a few stray dots, and in their order the frames read one square chart of 99 × 99 colors, over and over.

::video series/moth-0

<span id="certainty"></span>The words of certainty have [[how-this-project-works#degrees-of-certainty|fixed meanings]].

| Statement | Certainty | Remaining doubt |
| --- | --- | --- |
| The frames read one chart of 99 × 99 colors, over and over | Proven[@2] | Cause of the stripes; stray dots tested only for drawings, in three of the videos |
| No second picture stronger than 12 of the 255 steps of a color was found in their order | Proven[@2] | A fainter one could be present |
| The order is that of a grid cut up in Blender | Proven for the order, very likely for Blender[@1] | Closed programs not tested |
| Four parallel sheets in 3D, one level apart | Proven | How they were made |
| Six frames go once around a small square | Very likely[@5] | One of four tests failed |
| One recording in all videos with sound | Proven[@11] | None |
| The handshake's first part at the start | Proven[@6] | None |
| The sloping lines come from a phaser of 24 stages | Very likely[@7] | The program; why the lines turn at 361.8 seconds |
| MOTH 46 was made | Likely | Perhaps only planned |
| The sound before the phaser was plain noise | Very likely[@8] | A natural noise of the same color; a faint sound under it |
| Purpose of the chart | Unknown | |

::image analysis/moth-page/walk/chart-and-rest.png | The chart, averaged from all 55 videos (left), and what a plain rule for its colors leaves over (right)

## The chart <span id="one-small-chart-for-500-hours"></span>

The colors of the chart change evenly from corner to corner. Its upper corners are yellow and cyan, its lower ones red and blue. To the right, red falls by 1.902 levels a column and blue rises by 1.746, where a level is one step of a color from 0 to 255[@1]. Downward, green falls by 1.983 a row [@1]. This plain rule gives the average color of every square to within 0.9 levels. The remainder is a pattern of faint slanting stripes, of unknown cause.

The width can be read from the colors. At the start of MOTH 0 each color lasts 54 frames, and red falls from 191 to 3 in 99 colors, then jumps back to 190, while green falls by about two levels. Each such run is a row.

The videos read the chart row by row, at five speeds. Backward means from right to left and from the lowest row up. The basic sequence has five parts:

| Part | Rows of the chart | Direction | Frames for each color | Duration |
| --- | --- | --- | --- | --- |
| 1 | 56 to 99 | Forward | 54 | 2.18 hours |
| 2 | All 99 | Backward | 6 | 0.54 hours |
| 3 | All 99 | Forward | 18 | 1.63 hours |
| 4 | 55 to 1 | Backward | 54 | 2.72 hours |
| 5 | All 99 | Forward | 18 | 1.63 hours |

A full round is this sequence, then all of it backward and three times slower, forward and nine times slower, and again backward and three times slower. The colors last 6, 18, 54, 162 or 486 frames. One round takes 139.4 hours, and the series holds about 3.7.

::image analysis/moth-page/walk/one-round.png | The course of one round, in which a steep line is a fast reading

### Origin of the sequence <span id="origin-of-the-sequence"></span>

The sequence is the order in which the 3D program [Blender](https://www.blender.org/) lists the pieces of a grid that is cut up four times. This was [published](https://github.com/MaheshNat/unfavorable-semicircle) on December 25, 2026, by [[words#term-mnat|mnat]], a member of the community who works independently of this project, who made the grid in Blender 2.78c and compared the list with 14 videos. This project calculated the list from Blender's rules, without running the program, and obtained MOTH's whole round.

The starting point is a flat grid of 99 × 99 squares. It is treated with the tool [Subdivide](https://docs.blender.org/manual/en/latest/modeling/meshes/editing/edge/subdivide.html), which cuts every square into four, then with the tool [Split](https://docs.blender.org/manual/en/latest/modeling/meshes/editing/mesh/split.html), which here replaces all squares by copies, and then with Subdivide three times more. Each square of the grid then consists of 256 small ones. Every small square is sent as six frames, which gives 99 × 99 × 256 × 6 = 15,054,336 frames, the length of one round[@1].

Three rules set the order:

1. **Cutting.** The first quarter of a square keeps the place of the square in the list, and the three others are added at the end. The squares are cut from the last to the first.
2. **Copying.** Split adds the copies in order at the end of the list and then deletes the originals, which leaves 4 × 99 × 99 = 39,204 free places at the start.
3. **Free places** are used before the list grows, the last one freed first.

| Part of the basic sequence | Explanation |
| --- | --- |
| 1: rows 56 to 99, 54 frames | The second cut fills the 39,204 free places. With nine new pieces for each square they suffice for exactly 44 rows, 56 to 99 |
| 2 and 3: all rows, 6 and 18 frames | The copies made by Split: one first quarter, then the three others |
| 4: rows 55 to 1, 54 frames | The rest of the nine pieces, for the 55 rows that found no free place |
| 5: all rows, 18 frames | The last three new pieces of the second cut |

The two further cuts repeat this list as a whole: once as it is, three times as slowly and backward, nine times as slowly and forward, and three times as slowly and backward.

The calculated list was compared with the order found from the videos, at all 2,509,056 places of a round, and agrees at every place [@1]. Nothing was fitted except the direction in which the grid is counted. Without Split 50.0% agree, and with Split at another point of the chain 12.5 to 37.5%[@1].

Independent evidence comes from inside the squares. If the list is right, the frames of a large square go to its four quarters in turn. The colors of 45 videos were sorted by the calculated quarter, and compared with the average color of their square. The four quarters lie to the upper left, upper right, lower right and lower left of the middle, at 0.13 to 0.25 of a square, where 0.25 is exact. The 256 places found from the even and the odd videos agree at 0.99[@1].

The order is proven, and that Blender made the list is very likely. A reading order planned by hand would have no reason to change at row 55. Closed programs were not tested. The rules were taken from the source code of 2.78 for cutting, and from the general way in which Blender stores its lists for the free places; mnat's run of the program confirms them.

### Four sheets <span id="four-sheets"></span>

Each round is drawn on its own sheet, one level further out, as mnat also noticed. This project measured the distance of every video from the average sheet, at right angles to it: −1.0 levels in the first round (MOTH 0 to 14), 0.0 in the second (16 to 30), +1.0 in the third (31 to 45) and +2.0 in the fourth (47 to 55) [@1]. No video differs by more than 0.05 from its round. MOTH is thus a stack of at least four equal, parallel sheets, one step of color apart, of which the last is not complete. How the copies were made is unknown.

### Worked example: from a frame to a square

::image analysis/moth-page/walk/frame-to-square.png | Frame 10,000 of MOTH 0, counted from 0, and its square

1. Frame 10,000 lies in part 1, where each color lasts 54 frames. 10,000 divided by 54 is 185 and a remainder, so 185 colors came before.
2. 185 colors are one full row of 99 and 86 more. Part 1 begins at row 56, so the square is in row 57, column 87.
3. The plain rule starts at red 190.9, green 204.3, blue 7.1. After 86 steps to the right and 56 down it gives red 27, green 93, blue 157.
4. The average color of the frame is red 26, green 93, blue 157[@3].

A [short program](/wiki/file/analysis/moth-page/walk/chart.py) does this for a whole video, in under two minutes. It needs numpy and ffmpeg:

    python3 chart.py "♐MOTH 0-ajEWrLnaQfQ.webm" "♐MOTH 55-4J8WBi3Npwo.webm"

It draws the chart from MOTH 0 alone, then predicts each frame of MOTH 55, the last video. The miss, here and below, is the largest of the three color errors. Against this chart from one video it was 2.8 levels on average, and 149 of 891,668 frames missed by more than 8, compared with 885,551 when the chart was read from a place 200,000 frames too late [@3].

### Tests of the rule

- **All frames.** The 54,890,000 frames, less 1,667 black ones in MOTH 48[@2], [[test-log-colours#does-every-frame-of-moth-follow-the-formula|were compared with the chart from all videos]]. The average miss is 1.2 to 2.0 levels in each video. 2,702 frames miss by more than 8 levels and none by more than 12 [@2].
- **Videos not used to find the rule.** MOTH 52, 53 and 54 were [[test-log-colours#do-the-last-three-moth-videos-follow-the-formula|predicted from the chart of MOTH 0 to 10]]. The average miss was 2.7 levels, whereas from a wrong moment it was 50 to 93 [@4].

No second picture stronger than 12 levels was found in the order of the colors, since no single frame is off by more than 12 levels[@2]. A fainter picture, within the usual miss of up to about 3, could be present. The test used one average color for each frame, without the stray dots. The places of these dots, [[test-log-dots#do-the-stray-dots-of-the-long-videos-added-up-draw-a-picture-or-a-word|added up over MOTH 0, 30 and 33]], show no picture or word either. Only the WebM copies could have shown one, if it held 5% or more of the dots.

Each group of six frames very likely goes once around a small square. In every six frames, the fourth repeats the color of the third. A change of speed from 25 to 30 frames a second would also repeat one frame in six, but with the same stray dots, whereas here [[test-log-files#which-repeats-are-a-change-of-speed|the repeated frame has other dots]] [@5]. The slow parts show a wave of six frames, under 0.1 levels high, where the side of a [small square](#origin-of-the-sequence) is 0.12. It fits a walk around the corners of the square, 1, 2, 3, 3, 4 and back to 1, as in [[locus|LOCUS]]. One of four tests failed, because where the chart is read backward, the sixth frame does not match the first closely enough. The rhythm runs on from file to file, so the videos are cuts of one list. jade had proposed this on March 6, 2017: "[It's like it's sending a long list of data](https://discord.com/channels/193619269794267137/193619269794267137/288178164344160256) and split it at every 9h15m34s but just stopped when it ran out of data to send."

[[fend|FEND]], of May 2016, begins with three charts of the same size, of which the third holds a dark shape that MOTH's lacks. The first two are flat sheets tilted almost like MOTH's, as mnat noted (December 25, 2026). [[test-log-colours#are-moths-chart-and-fends-first-charts-one-sheet|They are not the same sheet]]: from one point to the next downward FEND moves by 2.57 levels, MOTH by 1.98.

## In 3D and as a flat picture

::cloud all/moth | The colors of the whole series as points in space. Seen edge-on, the sheet is a line | Edge-on @0.83,0

With red, green and blue as a [[3d-composites|position in space]], all the colors lie close to one flat sheet, or more exactly on [four sheets](#four-sheets) one level apart, as vantjac's [turnable view](http://vanjac.github.io/sketches/ufsc3d/) had shown. In MOTH 0 the points spread by 74 and 59 levels along the sheet and by 1.0 across it (standard deviations). Equal steps along rows and columns always give a flat sheet, so the flatness follows from the chart and is no separate finding.

The 2022 [[answers|answers]], likely from the creator, call MOTH a "flat diagonal shape," once meant to have more detail, and say it and [[diagonal]] "were reversed, purposefully." The sheet is flat and diagonal, but that had been public since 2017. MOTH is very likely not a flattened copy of DIAGONAL, as mnat published on December 25, 2026. Flattening keeps the share that a shape fills of the smallest parallelogram around it. MOTH fills 99%, and DIAGONAL at most 91% from any of 2,000 directions[@9].

::image analysis/moth-page/walk/whole-series.png | The whole series as a flat picture, 16,038 frames to a row, made smaller. Each band is one reading of the chart

The community's [flat picture](https://github.com/ufscwiki/Unfavorable-Semicircle-Wiki/blob/11faeac78f2c42f5e60aa6acdebf613c1cdb5f5e/docs/MOTH_composite.full.png) has the right colors, but ends with MOTH 43 and [lacks one frame in 230](/wiki/file/analysis/moth-page/walk/flat_picture.txt).

## Sound

All 54 videos with sound hold one recording. The community had tested 0 to 5 and 32 as identical, and noted that 47 differs slightly. The videos have four different sound files, two of them used once, in MOTH 47 and 55. One of each was compared wave for wave at 25 places, and all are the same ([[words#term-match-correlation-or-likeness|likeness]] 1.0000, where 1 is identical and 0 unrelated; 40 seconds away it is −0.45 to 0.25)[@11], but MOTH 5's sound starts [[soundtracks#one-recording-in-different-files|0.023 seconds later]].

Each video is silent for all but 11 minutes 32 seconds. The sound comes in two stretches, at the same times in all four files:

::image analysis/moth-page/walk/sound.png | Spectrograms of the two stretches of sound, with time to the right and pitch upward, in which brighter is louder. Black stripes are moments when the wave stays at its limit

- The opening, of 14.7 seconds, is a steady hum, broken about every two seconds. Both channels are nearly the same (likeness 0.9995). It begins with the first part of [[handshake|the handshake]], a sound shared by 14 videos and series, [at 92% of its usual speed](/wiki/sound-viewer#series/moth-0&t=0&s=1&f=0-4000)[@6]. The likeness is 0.86, and unrelated sounds reach 0.45 [@6].
- From 1:55:00 to 2:06:18 there is loud, distorted noise. Its lines fall until about 2:01, then rise. The channels differ (likeness 0.02).

::sound analysis/moth-page/walk/opening.mp3 | The opening of the sound, made quieter
::sound analysis/moth-page/walk/second-12-times.mp3 | The second stretch, played 12 times faster and quieter by this project

The hum is one low tone with its overtones. Its strongest lines lie at 126.8, 254, 381, 507 and 633.5 Hz, all multiples of 126.8 to within 1 Hz. alexbassguy had found them evenly spaced, about 120 Hz apart, and took this as a sign against overtones, but even spacing is a property of overtones.

The lines of the second stretch very likely come from a [phaser](https://en.wikipedia.org/wiki/Phaser_(effect)). This effect sends a sound through a row of stages that delay each pitch differently, and adds the result to the original. If a part of the result is sent through again (feedback), some pitches grow louder and form narrow lines. A slow wave moves the lines up and down. mnat [published](https://github.com/MaheshNat/unfavorable-semicircle/blob/main/findings/findings.jsonl) on December 25, 2026, that a phaser of 24 stages fits, as the sound editor Audacity has it, moving at about 0.001 rounds a second.

[[test-log-soundtracks#do-moths-sloping-lines-come-from-one-setting-of-a-phaser|This project confirms it]] with one setting for the whole stretch: 24 stages, feedback one sample late, 0.997 rounds in 1,000 seconds[@7]. The setting gives the two highest lines at eight moments within 1.5% [@7]. At 362 seconds, for example, it gives 4,115 and 390 Hz, and 4,067 and 388 were heard[@10]. Whether the program was Audacity is not shown.

::image analysis/mnat-round14/moth-course.png | The pitches that are louder than their surroundings (top), and the 14 highest lines calculated from one setting of the phaser, laid over them (bottom)

At 361.8 seconds the lines turn back in a sharp corner and retrace their course. The slow wave alone would have turned at 500 seconds. The noise itself does not run backward after the turn, and [[test-log-soundtracks#what-was-moths-noise-before-the-phaser|neither did the sound before the phaser]]. How the turn was made is unknown.

The sound before the phaser was very likely plain noise. After the phaser the wave was cut off, so that it stands at one of its two limits for about 96% of the time. The phaser can be reversed exactly, but the cut cannot: in a test with a known sound at most about 1.5% of its strength came back. Known sounds were therefore [[test-log-soundtracks#what-was-moths-noise-before-the-phaser|sent through the same phaser and the same limit]]. Noise that is level up to about 23 Hz and grows weaker by 6 decibels an octave above gives a wave like MOTH's, whereas speech, music, a computer file and text do not [@8]. Data played slowly, with a steady number of values a second, would leave a clock in the wave, and MOTH has none. A faint sound under the noise would not be noticed.

::image analysis/moth-unphased/reversed.png | Test of the reversal of the phaser. The top and middle rows show MOTH and plain noise sent through the same chain, before and after the reversal. The bottom row shows how much of a known source the reversal returns

ben's fractals, a member of the community, had suggested a sound whose speed slides, with aliasing (false tones that appear when a sound is sampled too slowly). A track they made that way shows similar lines. ben's fractals' [fast copy](https://github.com/ufscwiki/Unfavorable-Semicircle-Wiki/blob/master/docs/moth.slide.flac) is this stretch at ten times the speed (likeness 0.98 to 0.99).

<details class="data" markdown="1"><summary>The community's four pictures of the sound, and its highest pitch</summary>

::image Moth-spectrogram_small.png | Spectrogram by Salo, in which the opening is the narrow strip at the left and the second stretch the wide part
::image moth_pattern.full.png | The lines of the second stretch, picked out by tukkek
::image Moth_spectrograph_1-zoom.png | The opening in a closer view, by Risto
::image moth.slide.1.full.webp | Similar lines in a track by ben's fractals

Risto saw no sound above 16.5 kHz. In the copy held here it reaches about 19 kHz.

</details>

## Irregular videos <span id="the-odd-ones-out"></span>

All 55 videos posted are held, but one number and one soundtrack are missing.

- **MOTH 46** was never uploaded. ShadowMorphyn [noted that it is missing](https://discord.com/channels/193619269794267137/193619269794267137/288152104189689857) on March 6, 2017, and jshchstan [pointed out on March 15, 2017](https://www.reddit.com/r/UnfavorableSemicircle/comments/5ze7e4/). MOTH 47 continues the pattern exactly one full video after the end of MOTH 45. A slip in the numbering would leave no such gap, so a part of the list belonged to 46. It was likely made, as the other 55 parts were, but a part never made into a video would leave the same gap. Every square is known from other videos, so the chart loses nothing. Whether 46 followed the rule is unknown.
- **MOTH 47** (March 1, 2017) lasts 9:14:37. It ends 1,668 frames early, and MOTH 48 opens with 1,667 black frames, about 56 seconds[@2]. The pattern then continues as expected.
- **MOTH 55**, the last, stops at 8:15:22. With a full MOTH 46 the series has 55,890,000 frames, exactly 517.5 hours.
- **MOTH 20** has no sound in the copy held here. Its format is VP9, the others' VP8, so the sound was likely lost in saving. Its colors are complete.
- **MOTH 5 to 26 and 30 to 33** have 1,000,001 frames, because the first is shown twice. This is [[test-log-sizes#is-there-one-rule-for-how-the-videos-start|very likely an effect of YouTube's processing]]. All of them with sound have the file that starts 0.023 seconds later.

The series began on January 28, 2017: [a Reddit thread](https://www.reddit.com/r/UnfavorableSemicircle/comments/5qqjg2/moth_0/) names MOTH 0 that day at 23:07 UTC. The community's pages say January 29, when [[point]] began on Twitter. It likely ended on March 4, as the community's timeline says. Its MOTH page says March 9, but the two quiet weeks it reports before [[golden]] on March 18 only fit March 4.

## Suggested reuse in CULLET <span id="reused"></span>

ShadowMorphyn thought that [[cullet|CULLET]], on the [[ot-channel|OT channel]], was made from a MOTH video. [[test-log-colours#was-cullet-made-from-a-moth-video|A search of the whole series]] found no match, and CULLET is [[cullet#the-object|a 3D object of joined faces]], which MOTH is not.

## Mirrors

<details class="data" markdown="1"><summary>The 55 videos on YouTube</summary>

[0](https://youtu.be/ajEWrLnaQfQ), [1](https://youtu.be/2lBifS_KPFU), [2](https://youtu.be/9ri8b7PPihU), [3](https://youtu.be/Dd2QxK76zYs), [4](https://youtu.be/VKsBpuOwNEU), [5](https://youtu.be/Nd4uu6bueh4), [6](https://youtu.be/BWBs6rtpsA0), [7](https://youtu.be/NriHXreRGCE), [8](https://youtu.be/OKRnRImMG7I), [9](https://youtu.be/vzYoDKtzhXw), [10](https://youtu.be/jNVlz_Ybdo8), [11](https://youtu.be/izRTDvLAp6I), [12](https://youtu.be/mmD7D3UDS94), [13](https://youtu.be/0YUUfLh1Gx8), [14](https://youtu.be/HLMX5BpIQBE), [15](https://youtu.be/h6CF4oME7yQ), [16](https://youtu.be/J5fGb6zDTPg), [17](https://youtu.be/LCgWVCB66A0), [18](https://youtu.be/8lwua9VOkjE), [19](https://youtu.be/DwVSv-aOPio), [20](https://youtu.be/s0_9kNviX5o), [21](https://youtu.be/MavLdJs54OU), [22](https://youtu.be/cl5Knwa7BFE), [23](https://youtu.be/V5rzESdHT_Q), [24](https://youtu.be/SQ7kiL8m63U), [25](https://youtu.be/8o8TEd831Bc), [26](https://youtu.be/TQSg6f-5AyA), [27](https://youtu.be/fyoHe8iitLc), [28](https://youtu.be/q_IlKofjsUI), [29](https://youtu.be/C8DpcFejdXs), [30](https://youtu.be/L11z6mZZk0k), [31](https://youtu.be/zz7A0BvIoGo), [32](https://youtu.be/51kkZYBRyEI), [33](https://youtu.be/NZHEaLId1NQ), [34](https://youtu.be/219Ka4rEKNw), [35](https://youtu.be/iFJ_hPPvEsE), [36](https://youtu.be/uVoWQ6dcd4g), [37](https://youtu.be/bgyC7SjRXjQ), [38](https://youtu.be/Jsn0l8BZMGM), [39](https://youtu.be/tvEfXJVIAP0), [40](https://youtu.be/PO3n_Z_Y_zc), [41](https://youtu.be/gou_ycFd7oU), [42](https://youtu.be/o1r8rTFQLGM), [43](https://youtu.be/X1sH8ABiDZY), [44](https://youtu.be/jses5NG7kb8), [45](https://youtu.be/xeKv6Gl6FkU), [47](https://youtu.be/F2Z8wAX79hw), [48](https://youtu.be/bQux5Zaxb5g), [49](https://youtu.be/HhXXg9DtVLY), [50](https://youtu.be/3b-Y9TBhdXg), [51](https://youtu.be/D-nI3ddZByQ), [52](https://youtu.be/BzIdVU4NqiY), [53](https://youtu.be/mBxIli40TFY), [54](https://youtu.be/WjTrN7aqKtQ), [55](https://youtu.be/4J8WBi3Npwo)

</details>
