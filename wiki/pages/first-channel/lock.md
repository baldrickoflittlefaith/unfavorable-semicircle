---
title: LOCK
names: [lock picture, lock composite]
family: LOCK and its relatives
families: [lock-family]
tags: [LOCK picture, one pixel per frame, speech, voice says letters or numbers, computer file as sound, game file, found by the community, in the 2022 answers, spoken words]
summary: "A 27-minute YouTube video from July 2015 whose frames, taken as one pixel each, make a picture of a swirling disc. It was the first picture found in the frames of a single Unfavorable Semicircle video, and its subject is unknown. The left channel of its sound is very likely two program files played backward, `Hearthstone.exe` and `DOOM3.exe`, and the pictures found in it are stored in those programs. The file in the right channel is not identified."
date: 2015-07-18
group: first
state: solved
shows: "A swirling disc, 250 × 250"
channel: "[[first-channel|First channel]]"
length: "27:24"
sources: [LOCK, Hearthstone]
evidence:
  - analysis/lock-page/recheck.py | the row length, the first icon and the repeat in the right channel, measured again, with a control
  - analysis/lock-page/recheck.txt | its results
  - analysis/lock-page/relabel.py | sets larger letters on three older drawings
  - analysis/shorter-pages/pictures.py | draws the frames, the two row lengths and the lost pixels
  - analysis/family-pages/lock-frames-to-picture.png | an older drawing with all six steps from frames to picture
  - analysis/family-pages/lock_steps.py | measures every figure in the three procedures again, with the numbers at each step
  - analysis/family-pages/lock_steps.txt | its results
  - analysis/audit/lock_width.txt | how alike LOCK's frames are at each distance
  - analysis/june-2022/lock_missing.txt | the video lined up with the picture posted in 2022
  - analysis/lock-frames/runs.txt | how well each model predicts dark and bright frames
  - analysis/lock-frames/dots.txt | the tests on the dots
  - analysis/lock-page/places.py | 40 pieces of the sound looked for in both programs
  - analysis/lock-page/places.txt | its results
  - analysis/lock-page/places_figure.py | draws where they fit
  - analysis/fresh-reader/lock_by_hand.txt | the picture, one passage of each program, the icon and the cube, repeated from the words of the two pages (program beside it)
  - analysis/fresh-reader/lock_right_quiet.txt | the silent stretches of the right channel (program beside it)
  - analysis/lock-page/figures.py | draws the parts of the two programs and the icon in color
---
The video is mostly black, with flashes of color, over a low, throbbing noise, and a voice spells the title near the beginning. A picture put together from frames is called a [[composites|composite]].

::composite one-offs/lock@197.368 | Composite of LOCK from its 49,342 frames in the order of the video, 197.368 to a row. A bright ring lies right of the center, a wide arc goes around it, and a pale streak crosses the lower left. The picture is narrower than the original very likely was, because about one pixel in five is missing

::video one-offs/lock

<span id="how-sure-each-conclusion-is"></span>The table gives the main results, with the words of certainty used in [[how-this-project-works#degrees-of-certainty|their defined sense]].

| Result | Certainty |
| --- | --- |
| The frames are the pixels of [one picture](#from-frames-to-picture), a swirling disc | Proven. Colors 197 frames apart agree at 0.73, and in random orders at 0.024 at most[@1] |
| It has [250 rows](#lock-size) | Between 249.7 and 250.0 rows, from the measured row lengths: proven. Exactly 250: very likely[@15] |
| It has 250 columns | Very likely. If the picture is square, 38 pixels were sent in each second, of which the video kept 30. The places of the losses confirm this speed, but the lost pixels cannot be counted[@14] |
| [Subject of the picture](#what-does-it-show) | Unknown. One account, likely the creator's, says that it was made from the cover of the Voyager Golden Record |
| The [left side of the sound](#the-left-channel) is two program files, played backward and mixed: `Hearthstone.exe` and `DOOM3.exe`, the programs of two computer games | Very likely. One later test [[lock-sound#random-passages|missed its criteria]], and another [[lock-sound#joint-test|met its own]], but not on unused data. That the pictures of both programs are in the sound is proven[@lock-sound-4][@lock-sound-7] |
| The [right side](#the-right-channel) is a third file | Very likely. Which file is unknown[@lock-sound-13] |
| The [small dots](#do-the-frames-hide-anything-else) in the frames carry no message | Very likely, unless it is encrypted or compressed[@12][@17] |

## From frames to picture

<span id="how-we-know-it-is-a-picture"></span><span id="evidence-that-it-is-a-picture"></span>On April 20, 2016, the Reddit user Tomas F (tomasfra) made the first composite of a single video. "With the width set to 197 pixels, something appears," they [wrote](https://www.reddit.com/r/UnfavorableSemicircle/comments/4fo16c/lock_frames_combined_into_one_image/)[@3]. Nine days earlier Tomas F had [drawn the videos of NIL](https://www.reddit.com/r/UnfavorableSemicircle/comments/4e6onu/) in the same way, with one pixel for each video. The procedure has four steps:

1. **Take one color from each frame.** The video has 49,342 frames of 50 × 50 pixels, 30 a second. Each has one flat color and, where it is bright enough to see, one small dark dot. The color is kept.

::image analysis/shorter-pages/lock-frames.png | Four successive frames of LOCK, numbers 25001 to 25004 counted from 0, with rings added by this project

2. **Find the row length.** It is [[composites#finding-the-width|the distance at which the colors resemble each other most]]. The brightness of every frame was therefore compared with that of the frame a fixed distance earlier, for all distances from 60 to 399:

    | Distance in frames | Likeness |
    | --- | --- |
    | 150 | 0.10 |
    | 190 | 0.56 |
    | 196 | 0.69 |
    | 197 | **0.73** |
    | 198 | 0.72 |
    | 205 | 0.565 |
    | 250 | 0.07 |

    The [[words#term-match-correlation-or-likeness|likeness]] is a score, here the correlation: 1 is identical and 0 unrelated. It counts only beside the best score of wrong cases. At 197 it is 0.73[@2]. In random orders of the frames no distance exceeds 0.024. Flashes without a picture would give no such peak, and no other explanation is known.

::image analysis/shorter-pages/lock-rows.png | The same pixels in rows of 190 (left) and of 197 (right), made 1.5 times brighter. Only the rows of 197 join up into a ring and arcs

3. **Measure the row more finely.** At exactly 197 the picture leans, so a row is slightly longer. Comparing frames 5 to 30 rows apart, with rows of 195 to 199 frames allowed, gives 197.4 to 197.6 frames.
4. **Count the rows.** 49,342 frames ÷ 197.4 is 250.0 rows, and ÷ 197.6 is 249.7[@1].

### The size of the picture <span id="lock-size"></span>

A row of a picture cannot have 197.4 pixels, but the fraction has a simple explanation. If the picture has 250 rows and is square, it had 250 × 250 = 62,500 pixels. Sent in the 1,644.73 seconds of the video, that is 38.0 pixels a second. The video was saved at 30 frames a second, so eight pixels in every 38 were dropped, [[true-sizes#why-the-number-of-frames-misleads|likely by YouTube]]. Every row then has fewer frames than pixels, whereas the number of rows stays the same: a row of 250 pixels keeps 250 × 30 ÷ 38 = 197.4 frames, as measured.

- **Rows.** Between 249.7 and 250.0 are proven by the measured row lengths[@1]. Exactly 250 is very likely: an incomplete last row would still be the 250th.
- **Columns.** 250 is very likely. They cannot be counted, because the lost pixels are missing, but the speed that they require can be measured. After a lost pixel two neighboring frames differ more than usual, and [38 pixels a second](#speed-of-lock) fits the places of these larger differences better than any other speed.

At this size 13,158 pixels, about one in five, were never shown.

::image analysis/shorter-pages/lock-size.png | The pixels lost from LOCK. The left panel shows a part of the picture, 40 × 40 pixels, with the video's pixels in their places and the lost ones in orange. The right panel shows the whole picture at 250 × 250, from a copy posted in 2022, made 1.5 times brighter

<details class="data" markdown="1"><summary>Further evidence on the size of LOCK, and the place of each frame in the picture <span id="fold-a-worked-example-further-evidence-on-the-size-one-result-aga"></span></summary>

- **Worked example.** Everything is counted from 0. Frame 25001 is dull red: (122, 59, 80) in red, green and blue. In rows of 197 it is pixel 179 of row 126, because 126 × 197 + 179 = 25,001. In the full picture it is pixel 31,668, by the rule [below](#exact-pixel). That is column 168 of row 126, because 126 × 250 + 168 = 31,668. The next frames show pixels 31,669, 31,670 and 31,672. Pixel 31,671 was left out.

- **The search for the row length.** Of all distances from 60 to 399 frames 197 scores highest, and the median of all is 0.06[@1]. When the frames were put in 20 random orders, the best score at any distance was 0.015[@1]; three further sets of 20 gave 0.016 to 0.024. The two programs behind the first two citations read the frame colors from [[downloading#complete-copy|a complete copy of the project]] and do not run from the download alone. The program `lock_picture.py` in the box "Check this page" needs only the video. It reads the colors in a slightly different way and gives 0.72 at 197, 0.71 at 198 and 0.023 at most for random orders. The 250 in the table above is a distance in frames, and has no connection with the 250 columns of the picture.

- <span id="speed-of-lock"></span>**The speed, from the video alone.** A speed fixes at which frames the losses lie. Its score is the excess of the color change at these frames over that at all others, divided by the standard error, which is the size that such an excess usually has by chance. Of all speeds from 30.5 to 59.5 pixels a second in steps of 0.05, 38.00 scores highest, with 8.0[@14]. The next best, 34.00, reaches 5.7, and the frames in ten random orders 4.3 at most[@14]. At 38 pixels a second the video holds 62,499 pixels.

- **The speed in a second video.** [[brill-49999|BRILL 49999]], saved in the same way, shows a part of a picture whose width, 1,000, is known from other videos. Its rows [[true-sizes#when-pixels-were-lost|come out 1,000 wide only at 38.0 pixels a second]][@true-sizes-4]. Because this was measured without LOCK, the agreement supports the square. That both videos were made at one speed remains an assumption.

- **Other widths.** They need other speeds, 37.85 for 249 columns and 38.15 for 251, whereas a whole number is the more ordinary setting for a video.

- <span id="change-of-speed"></span>**Shotcut.** The video editor Shotcut, of which [[brine|BRINE]] plays a file, very likely did not leave out the lost pixels. It chooses the frames to keep by a known rule, and the frames chosen by that rule agree with the picture of 2022 at a likeness of 0.968, whereas those chosen from another starting point agree at 0.99997[@18] ([[test-log-files#were-any-of-the-videos-made-with-shotcut|test log]]).

- **The number of rows.** A row length only 0.04 frames below the measured range would give a 251st row, so exactly 250 rows are not proven.

- **The whole number.** 250 columns give a whole number of pixels a second: 62,500 pixels in 1,644.73 seconds is 38.000. The nearest other whole speeds, 37 and 39, would need 243.4 and 256.6 columns.

- **The quarter turn.** The colors of LOCK [[test-log-pictures#what-makes-locks-grain-return-after-a-quarter-turn-and-is-it-the-cause-in-bring|repeat faintly after a quarter turn]] about the middle of 250 × 250 pixels (proven), which supports the 250 columns. In the video the difference between red and green agrees with its own turn at 0.079, where 1 is identical[@4]. The highest of 3,720 other moves reaches 0.027, and the half turn 0.012[@4]. Only the grain in proportion to the brightness returns; no copy is visible. One possible cause, a pattern laid over the whole picture that looks the same after each quarter turn, is excluded, because such a pattern would also look the same after a half turn. [[bring#quarter-turn|BRING]] holds a turned copy too, but a common cause is not shown.

- **The mirror line.** The colors also resemble one another faintly when the picture is mirrored about the diagonal that rises from left to right, as [mnat](https://github.com/MaheshNat/unfavorable-semicircle) published on December 24, 2026. [[test-log-files#were-this-projects-tests-against-mnats-findings-fair|This project's figures]] are 0.34 to 0.37, narrowly above the highest of 1,000 controls in two of three pairs of colors. Most of the likeness lies in broad shapes of more than 12 pixels.

- **The slant.** A comparison of rows up to 125 apart gives [[test-log-sizes#can-the-row-length-be-calculated-from-the-colours-alone|197.369 frames]], where 250 columns require 197.368. An earlier measurement gave rows up to 0.2 frames longer. The slanting shapes of the picture can cause this. Frames 5, 10, 20 and 30 rows apart are most alike at 987, 1,976, 3,950 and 5,925 frames. At 30 rows this holds only within the limits of 195 to 199 frames a row: 5,727 frames, which would be 190.9 a row, score 0.27 against 0.26, because distant rows of the picture resemble each other only weakly.

- **The copy of 2022.** It is 250 × 250, and its brightness agrees with all 49,342 frames to within rounding[@5]. The pixels that the video lacks are [[test-log-pictures#are-the-pixels-of-lock-that-only-the-2022-copy-shows-genuine|very likely genuine]], which makes this strong evidence for the size.

- **A result against it.** When 186 combinations of speed and width were scored by the likeness of pixels one above the other, [[true-sizes#when-pixels-were-lost|this one came third]], slightly behind two others.

- <span id="exact-pixel"></span>**The pixel of each frame.** Frame *n*, counted from 0, shows pixel 19/15 × *n* + 0.35, rounded down. The factor 19/15 is 38 ÷ 30. The start of 0.35 is one of 15 that are possible, and the one at which [[our-fakes|neighboring rows agree best]]; BRILL 49999 gives the same one. The first frames are pixels 0, 1, 2, 4, 5, 6, 7, 9 and 10.

[The first script's results](/wiki/file/analysis/family-pages/lock_steps.txt) list the colors and dots of frames 25000 to 25007.

</details>

## Subject of the picture <span id="what-does-it-show"></span>

The subject is unknown. The main candidate, the cover of the Golden Record that the Voyager spacecraft carried into space in 1977, rests on the statement of one account. Sparkswont had raised the likeness on Reddit before, [in January 2017](https://www.reddit.com/r/UnfavorableSemicircle/comments/5pu5l5/)[@9].

In June 2022 the Twitter account @unfavorablesem [posted the 250 × 250 copy](https://twitter.com/unfavorablesem/status/1532221038372786177) in the last picture above, with a link to [Wikipedia's article on the record](https://en.wikipedia.org/wiki/Voyager_Golden_Record)[@7]. A week later its [[answers|answers to the community's questions]] said that LOCK "started as the Golden Record (99.99% sure)" and that images were often changed until "virtually nothing" was left[@8]. The account is likely the creator's: [[google-plus|Unfavorable Semicircle's own Google+ page listed it]] in 2019.

The copy was very likely made from the full picture. It contains the 13,158 pixels that the video leaves out[@5], and these share a faint property of the others. When LOCK's picture is turned by 90 degrees about its middle, the fine grain of its colors agrees slightly with that of the unturned picture. This agreement is 0.105 in the missing pixels, and 0.027 at most in [[test-log-pictures#are-the-pixels-of-lock-that-only-the-2022-copy-shows-genuine|pixels filled in from their neighbors]] and in [[our-fakes|this project's imitation]][@6]. No report of this quarter turn before December 2026 is known. Who posted the copy is not shown by this.

The shape does not decide the question. This project turned the record's cover and distorted it smoothly until its likeness to LOCK was 0.88[@10]. The same was done with 328 unrelated pictures, and [[test-log-pictures#the-golden-record-bent-into-lock|38 of them reached more]][@10]. In a second test, pictures of the record were put through [[test-log-pictures#lock-and-paint-program-filters|59 single filters of a paint program]]. Of 348 unrelated pictures treated alike, 40 did as well as the record or better[@11].

## Other content of the frames <span id="do-the-frames-hide-anything-else"></span>

Each bright frame has one dark dot, a single pixel. This project tested whether the places of the dots depend on the picture, on the next frame or on each other. No link was found, and the dots are spread evenly over the frame[@12]. They appear to be random, but an encrypted or compressed message [[test-log-single-videos#is-anything-left-in-locks-frames-besides-the-picture|would look the same]]. Nothing else was found in the frames.

<details class="data" markdown="1"><summary>How the dots and the order of dark and bright frames were tested <span id="fold-the-dots-the-tests-and-the-order-of-dark-and-bright-frames"></span></summary>

::image black_dot_example_frame.png | One frame, enlarged by Dom, a member of the community, with the contrast raised. In the video the dot is much fainter, and so is the bar along the bottom, which is likely an effect of compression

Compression has smudged the block of 8 × 8 pixels that holds the dot. All 7,453 frames with a brightness of 60 or more, on a scale to 255, have exactly one dot. With the frames of brightness 40 to 59 included, 11,390 dots were clear enough to measure. As electrojustin also found, they are spread evenly over the frame. In the darkest frames a dot would be too faint to detect. The program `lock_dots.py`, in the box "Check this page", finds one dot in each of 6,357 bright frames; in 11 of them another point differs by 4 to 14 levels, which compression explains[@17].

In total, 74 tests of frames and dots were made[@12]. Among so many, some look unusual by chance, so a result counted only if chance would give it in fewer than 0.00014 of cases. That keeps a false alarm in the whole set to about 1%. No test of the dots passed.

[[relock|RELOCK]], posted seven months later, is the same picture with new dots. In the 874 frames where both dots are clear, none is in the same place[@12], so the dots do not belong to the picture. tomasfra [suggested](https://www.reddit.com/r/UnfavorableSemicircle/comments/4hyvgu/steganalysis_on_largesized_lock_composite/) that the dots in the channel's shorter videos served only to stop YouTube from rejecting them as duplicates.

In November 2021 electrojustin showed that dark and bright frames do not come in random order. The picture is sufficient to explain this: neighboring pixels are alike, so bright frames come in groups. Whether a frame is dark or bright [[test-log-single-videos#do-locks-dark-and-bright-runs-come-from-the-picture|was forecast better]] from the picture's rows above it than from the frames just before it[@13].

</details>

## The sound

LOCK's sound is stereo, and its left and right channels play different things. Only the voice is on both. It is [[unknown-voice|the one heard in tens of thousands of these videos]], and [says L, O, C, K](/wiki/sound-viewer#one-offs/lock&t=26&s=10&ch=r&f=0-4000), one letter every two seconds, from 0:27. The voice was very likely [[lock-sound#the-shift-near-the-voice|cut into the finished sound]]: from 26.2 to about 33.9 seconds neither file is heard, and a quieter sound lies beneath the letters.

::sound analysis/lock-page/left-0m36.mp3 | Left channel, 10 seconds from 0:36, with a buzz of 375 peaks a second that holds the icon of the game Hearthstone
::sound analysis/lock-page/left-15m29.mp3 | Left channel, 10 seconds from 15:29, with two program files at once
::sound analysis/lock-sound-page/walk/right.mp3 | The throbbing noise of the right channel, made 18 decibels quieter by this project

Any computer file can be played as sound, because both are lists of numbers. A sound is a list of heights of a wave, called **samples**, of which the copy of LOCK held by this project has 48,000 a second. Heraclitus Akimbo [noticed](https://discord.com/channels/193619269794267137/193619269794267137/207981373951180800) on July 27, 2016, that LOCK was then the only known video with this rate. A file is a list of **bytes**, numbers from 0 to 255, which a sound program can [[audio-composites#how-a-file-becomes-sound|take for heights of a wave]].

::image analysis/lock-sound-page/second/layers.png | Plan of the soundtrack. The part of each program that stores its pictures is orange. The address table is a list that the program needs when it is loaded

<span id="what-was-done-to-the-sources"></span>Both programs are played from their last byte toward their first, and about 21% of `Hearthstone.exe` and 41% of `DOOM3.exe` are heard. The rest is not reached: Hearthstone's program ends with the sound, and Doom 3's 1.3 seconds before. The last 3% of `Hearthstone.exe`, which would be heard first, is missing from the video. [[lock-sound|LOCK's soundtrack]] has all measurements and failed tests, and [[lock-sound#speeds|the speed of each file]].

## The left channel

### The Hearthstone icon <span id="a-picture-in-the-left-channel"></span>

The channel begins with [a buzz of 375 peaks a second](/wiki/sound-viewer#one-offs/lock&t=0.001333&s=180.2&ch=l&view=rows&px=128&w=256&slide=55&mirror=1&dark=1). The peaks differ in height.

1. **Measure the peaks.** A peak comes every 128 samples and becomes one pixel, which is drawn darker the higher the peak.
2. **Find the row length** as for the frames. From 0:35 to 1:35, the peaks are most like those 256 places later, [at 0.83](/wiki/file/analysis/fresh-reader/lock_by_hand.txt). At widths more than ten away the best is 0.06.
3. **Mirror the picture.** Left and right are exchanged, because the file is played backward, as [shown below](#the-program-of-hearthstone). Windows stores an icon from the bottom row up, so backward it comes out upright but mirrored.

::image analysis/lock-page/icon-grey.png | The three steps, and the first three minutes laid out in this way beside the icon of Hearthstone. The stripe near the top is the voice, and the lower half is covered by the second program, `DOOM3.exe`

In February 2024 the community member Piecat identified the picture with a reverse image search, and [[references#hearthstone|ShinyQuagsire traced it]] to the iPhone icon of April 2015. The peaks from 0:35 to 1:36 match the brightness of that icon at 0.61. This is well above what chance gives: the best score in a wrong position is 0.22, and the best of 121 other pictures 0.20.

<span id="the-icon-in-colour"></span>The icon can also be read in color. In a [Windows icon](https://en.wikipedia.org/wiki/ICO_(file_format)) each pixel has four bytes, for blue, green, red and opacity (called alpha), the last of which is 255 where the picture is solid. The peaks are the opacity bytes, one byte in four, and the colors lie between them.

- All these bytes are 255, yet their peaks differ in height. The soundtrack has lost its very low tones, so that only the difference between a byte and the bytes around it is preserved. In a dark part of the icon the color bytes are low, and the byte of 255 stands far above them, which gives a high peak. In a bright part the color bytes are nearly as high as 255, and the peak is low. A high peak therefore means a dark pixel, and is drawn dark.
- The colors are read by measuring how far each color byte lies below the opacity byte beside it. In rows 70 to 144 of the icon, below the voice and above the second program, red, green and blue match those of the iPhone icon at 0.87, 0.86 and 0.91[@lock-sound-1][@16].

::image analysis/lock-page/icon-colour.png | The icon in color. The left panel was read in this way from LOCK's sound from 1.2 to 176 seconds, and the right panel is the iPhone icon, of which nothing but the starting place was used for the reading. Each byte is blurred into its neighbors, which makes the green too weak and the gold red. From the middle down, the second program is mixed in

<span id="nine-sizes-in-one-file"></span>A Windows icon stores one picture at several sizes, one after another. [[lock-sound#nine-sizes|All nine were found]] at the times calculated from the first, from 256 × 256 pixels down to 16 × 16.

### The program of Hearthstone

The icon is part of `Hearthstone.exe`, the game's Windows program. An icon alone could have been a separate file, but two steps exclude this:

1. **Calculate the bytes at another time.** The sound at any other time can be calculated in the same way as that of the icon. A pixel lasts 128 samples and has four bytes, so a byte lasts 32 samples, and 48,000 ÷ 32 = 1,500 bytes are played in a second. The place of the icon in the program is known. If the whole program is played backward, the four seconds from 15:29 to 15:33 must be the 6,000 bytes that begin at byte 9,836,951. That part of the program is a table and holds no picture.
2. **Search for it.** This piece of the sound was compared with every place in the 11,631,664 bytes of the program. [[lock-sound#worked-example|The settings]] are on the page of the soundtrack. It fits best at byte 9,836,951, at 0.88, and the best anywhere else is 0.21[@lock-sound-3].

The same holds from beginning to end. Forty pieces of the sound, one every 40 seconds, [[test-log-files#do-pieces-of-locks-sound-lie-where-they-should-in-both-programs|were sought in the whole of both programs]]. Of these, 38 fit `Hearthstone.exe` best within one byte of the calculated place[@lock-sound-4]:

<span id="places"></span>

::image analysis/lock-page/places.png | The place at which each piece of four seconds of the sound fits best in Hearthstone's program (above) and in [Doom 3's](#the-program-of-doom-3) (below). The gray line, calculated beforehand, falls because the programs run backward. The two pieces that do not fit Hearthstone's program there lie inside the large icon, whose rows are much alike

The alternative explanation is another program that contains the same data. Other games made with the same engine, Unity, share much of their code with Hearthstone, but would not hold Hearthstone's icon at the right distance from it. This project tested no other game. [[words#term-mnat|mnat]], a community member who works separately, compared the plain player of the engine (published on December 24, 2026), and [[test-log-files#is-unitys-player-in-locks-left-side|this project confirmed]] that version 4.6.5f1 of it fits.

The comparison can be repeated with LOCK (43 MB) and `Hearthstone.exe` (11.6 MB), which two small programs put together from parts of four archives on the publisher's server. [[lock-sound#scripts|The commands]] are given with the soundtrack, and the comparison itself takes about two minutes. The program that [[repeat#an-icon-from-sound|draws the icon]] needs LOCK alone.

<span id="the-shift"></span>The version is very likely that of May or June 2015, the current one when LOCK was posted. [[lock-sound#the-version|The comparison with the versions of 2013 to 2015]] is on the page of the soundtrack.

### The program of Doom 3

`DOOM3.exe`, the program of the game [Doom 3](https://en.wikipedia.org/wiki/Doom_3), was found through three further pictures.

1. **Draw the pictures.** The community members N25_CT13 and Dom drew three from the sound: [a cube](/wiki/sound-viewer#one-offs/lock&t=374.6&s=74.6&ch=l&view=rows&px=98.43&w=190&read=mean&slide=17&mirror=1), [a color wheel, which they called the ball,](/wiki/sound-viewer#one-offs/lock&t=448.2&s=84.2&ch=l&view=rows&px=98.41&w=202&read=mean&slide=197&mirror=1) and [a star](/wiki/sound-viewer#one-offs/lock&t=274.45&s=6.28&ch=l&view=rows&px=130.77&w=48&read=mean&slide=12&mirror=1) in a ring. The links draw them in the sound viewer.
2. **Identify them.** In June 2024 Fufeng Industries recognized the star as Doom 3's icon. This project compared the bytes of the cube and the wheel in the game's files with the sound. They match at 0.67 and 0.69, and the same bytes shuffled at 0.03 and 0.02.

::image analysis/lock-page/doom-pictures.png | Three pictures decoded from LOCK's sound, with the mirroring undone and the contrast stretched (top), and the same three in Doom 3's files (bottom). The cube and the wheel (or ball) are for choosing a color in the game's level editor, which is part of the program, and the star is the program's icon. In LOCK its ring is clear and its lines are faint, so the star alone would prove little

3. **Calculate the time of every other byte.** In all three pictures a byte lasts 32.7 samples, where one of Hearthstone's lasts 32. The two programs are therefore separate sounds at slightly different speeds. Counted on from the pictures, the last of the 5,836,800 bytes of the program (version 1.3.1, from the publisher's patch) is heard at 2.64 seconds, and all others after it.
4. **Search for other parts.** 40 stretches of 20,000 bytes of the program were each compared with the whole of LOCK, and 33 of the 40 fit best within one second of the calculated time[@lock-sound-7]. By chance a stretch would do so about once in 800 tries, since LOCK has 1,645 seconds and two of them count. 26 of the 33 lie outside the part that stores pictures. The search in the other direction, from 40 pieces of the sound to the program, found 29 at the calculated place[@lock-sound-4]. The lower half of [the drawing in the section on Hearthstone](#places) shows these places.
5. **Check the beginning.** The last 138,322 bytes of `DOOM3.exe` are all zero. Equal numbers make no sound, so the program should be silent until 1:36.9. The lower part of Hearthstone's icon is disturbed from 1:36.8 on.

<span id="seven-not-found"></span>[[lock-sound#pieces-not-found|All but one of the misses consist mostly of zeros or lie in the cube or the wheel]], whose neighboring rows are nearly alike. The last was covered by Hearthstone's icon. As a control, eight stretches of the game's separate server program, `DOOM3Ded.exe`, were sought in the same way, and none lay at its calculated time. The exact version is not proven, because the older versions 1.1 and 1.3 could not be opened for comparison and may be nearly identical.

<span id="every-picture-reported"></span>[[lock-sound#every-picture-reported|Every picture reported in LOCK's sound]] is listed on the page of the soundtrack, with who found it. All that were identified are stored inside the two programs, so they need not have been chosen for LOCK.

## The right channel

The right channel behaves like a computer file opened as [GSM](https://en.wikipedia.org/wiki/Full_Rate), an old mobile-phone sound format, and then slowed. N25_CT13 suggested this in November 2024, and in January 2025 Fufeng Industries found that a small program treated in this way sounded much like the channel.

When a file that is not sound is opened in this format, the player holds one short pattern for a long time and then replaces it at once. The right channel shows the same behavior:

::image analysis/lock-page/held-blocks.png | Comparison of the right channel with a program opened as GSM. The left panel shows 700 blocks of the channel, from about 17:24 to 20:16, one to a row. The right panel shows a part of `DOOM3.exe`, opened as GSM and played backward by this project. In both, patterns are held and then replaced at once, in the right channel after many rows and in `DOOM3.exe` more often. They are not the same file

[[lock-sound#the-right-channel|The page of the soundtrack]] explains the format, shows that the length of the pattern and the rate of its changes fit, and compares the alternative explanations. Proof would require the file itself.

The sound of the channel [is silent for the last 54 seconds](/wiki/lock-sound#the-right-channel). The file [[test-log-files#do-the-silences-of-locks-right-channel-identify-the-file|likely begins and ends within the sound]] and has about 213,000 to 220,000 bytes.

The file was not found. Four searches of 2,748, 146, 1,326 and 4,274 files, among them both games' programs, gave no match. [[lock-sound#files-compared|Their scores and limits]] are on the same page.

## Open questions <span id="what-is-not-known"></span>

- The subject of the disc, and the picture from which it was made.
- The direction in which the file in the right channel runs.
- The reason for the use of files as sound, and for the choice of Hearthstone and Doom 3. LOCK is not alone in this, since [[audio-composites|files as sound]] are in twenty-three other videos and series, in some cases only very likely, among them [[season-15-files|season 15]].
- The reason why Hearthstone's program [[test-log-files#what-happens-to-hearthstones-icon-in-lock-while-the-voice-speaks|falls silent while the voice speaks]] and is 0.149 seconds further on afterward, which shifts the top of the icon sideways ([[lock-sound#the-shift|the measurement]]).

## The order of discovery

Tomas F found the picture on April 20, 2016. The community drew the first pictures from the sound in 2023 and 2024, and noxxy suggested in February 2024 that they lie in a program file. tukkek wrote in March 2024 that the Hearthstone picture is an icon embedded in the game's program files. This project identified both programs on December 23, 2026, and mnat was the first to publish them, on December 24. [[lock-sound#the-order-of-discovery|A table on the page of the soundtrack]] gives each finding in the sound with its date and its finder.

## The name

The [[answers|answers of 2022]] say that LOCK was the first video made in reply to people noticing the channel, and that its name meant "we've locked on." Many expected the later video [[delock|DELOCK]] to be its key, but no such use was found. The answers also say that another video, [[dual|DUAL]], is LOCK's picture turned into depth. [[dual#is-it-lock-in-3d|A comparison]] found no sign of this, but could miss a heavily changed copy. [[lock-family|The LOCK family]] lists the related videos.

## Other ideas and their results <span id="what-else-people-tried"></span>

The community also tested a radio signal, Morse code and data hidden in the composite, among others, none of which led to a discovery.

<details class="data" markdown="1"><summary>What became of the community's other ideas about LOCK <span id="fold-each-idea-and-its-result-with-links-and-what-people-have-see"></span></summary>

| Idea | Result |
| --- | --- |
| The frames are pixels from [[original-series|earlier videos]] ([ForgedArtificer](https://www.reddit.com/r/UnfavorableSemicircle/comments/47hzvj/about_lock/)) | melezov [compared them](https://www.reddit.com/r/UnfavorableSemicircle/comments/4951kc/): over 90% had no match |
| The sound is a radio signal, such as [PSK](https://www.reddit.com/r/UnfavorableSemicircle/comments/47y433/psk_and_lock/) (Raketemensch23, February 2016), [slow-scan TV](https://www.reddit.com/r/UnfavorableSemicircle/comments/46lgn0/could_lock_be_sstv/) (asked on February 19, 2016, by a user whose account has since been deleted) or [fax](https://www.reddit.com/r/UnfavorableSemicircle/comments/4btk38/attempting_to_decode_lock_audio/) (piecat, March 2016) | Decoders gave nothing readable |
| It sounds like a printer ([hiandbye7](https://www.reddit.com/r/UnfavorableSemicircle/comments/477u29/at_certain_parts_lock_sounds_a_lot_like_a_printer/), February 2016) | Dom later pointed out that the buzz does draw a picture line by line |
| Data hidden in the composite ([Fiddlerblue](https://www.reddit.com/r/UnfavorableSemicircle/comments/4khjim/steganalysis_results_on_incomplete_brine_lock/)) | The program, which looks for hidden data, reported some, but did so for Fiddlerblue's own ordinary pictures as well |
| Morse code for "fear" at quarter speed (Princeton King, 2022) | No confirmation is known. mnat reports that the reading does not hold, and that the sound is no Piet code either (December 25, 2026; not checked here) |

UdderTime wondered if the picture [was unfinished](https://www.reddit.com/r/UnfavorableSemicircle/comments/5nzja2/looking_further_into_the_lock_composite/). The measured row length gives 249.7 to 250.0 rows, so little or nothing is missing at the end. piecat tried laying the frames out [as a spiral](https://www.reddit.com/r/UnfavorableSemicircle/comments/4gomnd/lock_composite_as_a_spiral/). In the picture itself people have seen [a coin](https://www.reddit.com/r/UnfavorableSemicircle/comments/4fu6bw/the_lock_frame_composite_is_a_coin/), [Saturn's hexagon](https://www.reddit.com/r/UnfavorableSemicircle/comments/4g1qcq/lock_image_comparison_to_saturns_hexagon/), [a black hole](https://www.reddit.com/r/UnfavorableSemicircle/comments/5nzn3u/have_we_considered_that_the_lock_composite_may_be/), [Escher's *Hand with Reflecting Sphere*](https://www.reddit.com/r/UnfavorableSemicircle/comments/5jfrsw/the_combined_frames_image_is_a_human_hand_holding/) (piecat, December 2016), a watch, a skull and a Poké Ball.

</details>

## Repeating the measurements

Two short programs download LOCK and draw [[repeat#pictures-from-colours|the picture from the frames]] and [[repeat#an-icon-from-sound|the icon from the sound]]. [[decoding#sound-1|Decoding, step by step]] explains the reading of the icon. The scripts that compare the sound with `Hearthstone.exe` and `DOOM3.exe` are [[lock-sound#scripts|on the page of the soundtrack]].

<details class="data" markdown="1"><summary>Two figures that depend on the program or the channel</summary>

- **The row length of the icon.** The 256 places score 0.83 here, against 0.06 at other widths. A program whose groups of 128 samples begin 48 samples earlier gives [0.81 and 0.05](/wiki/file/analysis/lock-page/recheck.txt).
- **The voice.** Its letters agree with the known clips at 0.90 to 0.93 in the right channel, and at 0.75 to 0.85 in the left. The program in the box "Check this page" prints the right channel only.

</details>

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **The number of changes in the right channel,** now on [[lock-sound#the-right-channel|the page of the soundtrack]]. The page gave only 123. The searches used 147 changed blocks, and 123 is the count after neighboring ones are joined.
- **The certainty of the two programs, December 25, 2026.** They were graded proven, although a later test had missed both of its criteria. They are now graded very likely.
- **Whole programs.** The page said that the left channel is two whole programs. About 21% of `Hearthstone.exe` and 41% of `DOOM3.exe` are heard.
- **The start of Doom 3's program.** The page said that it was faint before about 1:36. That part of the file consists of zeros, and is silent.
- **Program code.** The page said that stretches of plain program code match. The matching stretches are almost all tables and data. Only the one at 27:01 consists mainly of code.
- **The size of the missing file, December 25, 2026.** The page gave about 213,000 bytes as probable. The silence on which this rests is not the only one, but it is of another kind than the 13 before it.
- **Speeds for other widths.** The page gave 37.70 and 38.31 pixels a second for widths of 249 and 251. Those are for squares with 249 and 251 rows. With the measured 250 rows they are 37.85 and 38.15.

</details>
