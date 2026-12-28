---
title: NODE
family: "Third channel: pictures and shapes"
families: [hidden-text]
tags: [one pixel per frame, text in colors, sound not explained, found by the community, disputed author]
summary: "A video of over two hours whose colors are the pixels of one picture, likely assembled from several smaller ones. Marks in its corner say \"help song\". The soundtrack is silent except for five short passages, the last of which is a melody."
date: 2018-01-23
group: disputed
state: partly solved
shows: "Several small pictures in one, 699 × 299, with the words \"help song\" in the corner"
channel: "[[third-channel|Third channel]] (disputed)"
length: "2:19:20"
sources: [NODE]
evidence:
  - analysis/node-page/walk/node_read.py | the program on this page
  - analysis/node-page/walk/check.txt | the pictures compared with the video, and the color rule
  - analysis/node-page/walk/edges.txt | the edges of the parts
  - analysis/node-page/walk/figures.py | draws four of the figures
  - analysis/node-page/walk/claims.tsv | the main statements, each with its support
  - analysis/node-page/measure.txt | the picture, the marks and the striped rectangle, measured from the video
  - analysis/node-page/sound.txt | the five sounds
  - analysis/node-page/extra.txt | finer comparisons of sounds, the tuning, the scores and NKC1982's numbers
  - analysis/mnat-repo/third/sounds.txt | the notes of the melody
  - analysis/node-page/CHECKS.txt | the marks set beforehand, and every later change
---

NODE is a video of 2 hours 19 minutes 20 seconds, posted on January 23, 2018, at 02:55 UTC. It shows one nearly plain color after another, 25 a second on average, and is almost entirely silent. It is still at [youtu.be/CCPFWvziyCc](https://youtu.be/CCPFWvziyCc).

It is on the [[third-channel|third channel]], a YouTube account with the name of the original series, made after the accounts accepted as the creator's had closed. Whether the creator ran it is [disputed](#authorship), mainly because a later list of real accounts leaves it out.

Each new color is one pixel of a [[composites|composite]]. In rows of 699 the colors give this picture:

::image analysis/widths-and-delock/pictures/node-699.png | Composite of NODE with 699 new colors to a row, shown at its true size of 699 × 299 pixels

::video one-offs/node

The words of certainty have [[how-this-project-works#degrees-of-certainty|fixed meanings]].

| Statement | Certainty |
| --- | --- |
| The colors are [one picture of 699 × 299 pixels](#from-video-to-picture) | Very likely. The colors repeat most clearly after 699 frames, and 209,001 frames are exactly 699 × 299, but the speed of 25 a second is itself only very likely |
| It is [assembled from several smaller pictures](#its-parts) | Likely |
| Marks at the top left [say "help" and "song"](#help-song) | Proven. All 64 pixels are clearly black or white and read as eight letters without a correction |
| The sounds at 8:04 and 20:40 [are one recording](#the-squeals-and-the-noises) | Proven. Their waves agree at 0.95, and below 0.1 with one of them backward |
| The squeal at 8:04 comes [from the video](#windowlicker) of Aphex Twin's "Windowlicker" | Claimed by ear, not compared |
| The [melody](#the-melody) is tuned near A = 430 Hz, 0.4 of a semitone below the usual 440 | Very likely |
| What the picture and its parts show, and which song is meant | Unknown |

## The picture

### From video to picture

The saved file has 250,801 frames of 50 × 50 points, at 30 a second.

1. One color is taken for each frame. The 2,500 points of a frame are averaged. A color is three numbers, for red, green and blue, from 0 to 255. One step on this scale is a **level**.
2. Repeated frames are left out. With the frames counted from 0 in sixes, number 4 of each six has the color of the frame before it, to within 6 levels, in 99.6% of cases. At the other places this happens in about 3%. Without number 4, 209,001 frames remain[@1].
3. The row length is measured. The list is [[composites#finding-the-width|compared with itself]], moved by every number of places from 12 to 2,100. The [[words#term-match-correlation-or-likeness|likeness]] (correlation: 1 is identical, 0 unrelated) is highest at 699, with 0.334. At 698 it is 0.321, and the median of all 2,089 values is 0.005.
4. The rows come out whole, since 209,001 is 699 × 299 exactly, whereas at 698 or 700 the last row would be incomplete.

A member of the community named extra had found a width of 839 with the repeats still included. A row and its repeats take 838.8 frames, so that picture is the same but slightly slanted.

The repeats very likely arose because the video was made at 25 pictures a second and saved at 30, which shows every fifth picture twice. The alternative explanation, that the maker listed every fifth color twice, would look the same. In [[port|PORT]] and [[run|RUN]], from the same channel, frames carry a few stray dots of other colors, and these are repeated too, [[test-log-files#which-repeats-are-a-change-of-speed|which shows a change of speed]]. In NODE no dots are seen, so the conclusion rests on the common channel and the same repeat.

The program `node_read.py` repeats these steps. It needs Python with numpy, and ffmpeg ([[repeat#requirements|how to install them]]). The video, 91 MB, comes from [[downloading#lists-and-download-program|the download program]].

::data analysis/node-page/walk/node_read.py | The program `node_read.py`

`python3 node_read.py ♐NODE.mp4` writes the picture as `NODE.ppm` and printed this in about ten seconds:

```
frames: 250801
same as the frame before, places 0 to 5: 2.9% 3.0% 3.0% 2.5% 99.6% 3.2%
without the repeats: 209001 = 699 x 299.0
best row lengths: 699: 0.334, 698: 0.321, 700: 0.319 | middle one 0.005
row 1 01101000 01100101 01101100 01110000 = help
row 4 01110011 01101111 01101110 01100111 = song
8:04 forwards on 20:40: likeness 0.95
8:04 backwards on 20:40: likeness 0.06
```

<details class="data" markdown="1"><summary>How NODE's colors are to be read <span id="fold-the-colours-a-wrong-label-in-the-file-and-the-view-in-3d"></span></summary>

A video file stores brightness and two color differences. One of two standard rules, BT.601 or BT.709, turns them into red, green and blue. NODE's file is labeled BT.709. Read by that rule, 20% of the frames give a color more than 10 levels outside the range of 0 to 255, which no real color can be. By BT.601 it is 0.01%. The label is therefore very likely wrong, and the picture above uses BT.601. A player that follows the label shows colors that differ by 7 levels on average. [A second program](/wiki/file/analysis/node-page/walk/lead_check.py) gives the same shares.

Used as [positions in space](/3d#one-offs/node), the colors show no pattern, as expected of a flat picture.

</details>

### Its parts

::image analysis/node-page/walk/parts.png | The picture smoothed by this project, with six parts outlined. Part 1 is the marks, part 2 the striped rectangle, parts 3, 4 and 5 are areas with little noise, and part 6 is a band across the whole width

Several smaller pictures seem to be laid into a larger one, for three reasons:

- Parts 3, 4 and 5, chosen by eye, have straight edges, which end at vertical and horizontal lines. Across them the colors, averaged over small blocks, change by 50 to 88 levels. Across other lines nearby the medians are 18 to 31, and the highest value is 62.
- Shapes are cut off at the upper edge of the band, after row 261, across which the pixels above and below are not alike (likeness −0.28). A few rows away, neighboring rows have about 0.7.
- The roughness is unequal. Most of the picture is covered with colored specks, and two neighboring pixels in a row typically differ by 66 levels in the whole picture, and by 28, 19 and 32 in parts 3, 4 and 5.

::image analysis/node-page/walk/edges.png | The surroundings of part 5, rows 180 to 299 and columns 470 to 669, enlarged five times. The orange ticks mark the sides of part 5. At the arrows the band begins, and the shapes above it stop

One picture painted with such edges would look the same, so the assembly is not proven. mnat reports that the parts do not stand in a regular grid, with or without gaps ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl), `node_picture_has_no_gapless_regular_grid`, `node_picture_has_no_regular_gapped_grid`). [[test-log-files#do-seven-statements-of-mnat-on-tiles-borders-and-tones-hold|A test by this project]] confirms it for a grid without gaps. For one with gaps it found nothing either, but it misses 9 of 40 such grids made for comparison[@2]. The parts have not been found elsewhere. [[test-log-dots#are-the-striped-rectangles-in-harvest-and-node-pieces-of-other-videos|One search]] compared squares of 16 × 16 pixels with 63 other pictures from the videos and found no match for NODE[@3]. A copy in other colors, with added noise, or at a size other than full or half would have been missed. Raketemensch compared the whole to paintings by [Wassily Kandinsky](https://en.wikipedia.org/wiki/Wassily_Kandinsky), an impression.

### The striped rectangle

Part 2 has bands of yellow, green, light blue and white under strong noise, and two small dark red marks. It fills columns 10 to 52 and rows 16 to about 58, where its white lower edge is lost in the noise. The community calls it a "flag", after the one in [[harvest|HARVEST]], a video of the second channel, and suggested that it helps in finding the row length.

::image analysis/node-page/walk/rectangles.png | The top left of the pictures from NODE and HARVEST, at the same scale. The rectangle has four broad bands in NODE and many thin stripes in HARVEST

No source of the rectangle was found, although the search could have missed it. The rectangle was laid on 119 lists of colors from other videos, at very many places and row lengths. The best place was chosen with one half of the rows and checked on the other. A true copy should differ by 6 levels or less on both. The best places differ by 43 to 50 levels on the first half and by 101 to 113 on the second. Within one row of the rectangle, however, the colors scatter by about 50 levels. If this noise was added when NODE was made, the right source would differ by about 50 levels on both halves. The best places do so on the first half only, but the right one could have ranked behind them.

## "help song"

::image analysis/node-page/walk/marks.png | The first six rows, columns 1 to 39, enlarged. Each group of eight pixels in rows 1 and 4 is one letter. The letters and orange lines were added by this project

Rows 1 and 4 hold four letters each, as computer text. Black stands for 0 and white for 1. Eight pixels are one binary number, and the common code ASCII assigns a letter to it. The first group is black, white, white, black, white, black, black, black, or 01101000. That is 64 + 32 + 8 = 104, the letter h. The others give 101, 108, 112 (e, l, p) and, in row 4, 115, 111, 110, 103 (s, o, n, g). [[port#reading-procedure|PORT's page]] has the general procedure.

All 64 pixels are clearly black or white, and nothing had to be corrected. Eight random groups would all give printable characters once in about 2,800 tries, and English words far more rarely.

Gray pixels follow each letter, in columns 9, 18, 27 and 36. They run through rows 2 and 3 as well, which otherwise hold colored noise. Read as text in 12 simple ways, this noise gave no words. Whether anything is stored there is unknown.

PORT says "help me" and RUN "Did you hear my song". Which song is meant is unknown. NKC1982 suggested the melody near the end of NODE.

<span id="the-first-reading"></span>The first reading was made by NKC1982 in 2018, from a picture that still contained the repeated frames. These add one or two digits to each letter: h, 01101000, becomes 011**0**01000. NKC1982 left out the first digits to return to seven, a usual length for such codes, and 1001000 is a capital H. The result was `HE\psoNG`. NKC1982 took the backslash for an error in one digit and read "help song". The words were right; the capitals and the backslash came from the repeats ([all eight letters](/wiki/file/analysis/node-page/extra.txt)).

## The sound

The soundtrack has one channel. Five sounds last 51.5 seconds together. Outside them it never rises above −93 dB, which is inaudible.

::image analysis/node-page/timeline.png | The places of the five sounds in the video

::sound analysis/node-page/squeal-8-04.mp3 | Sound 1, the squeal at [8:04](/wiki/sound-viewer#one-offs/node&t=482&s=7&f=0-12000), 3.0 seconds, at half volume
::sound analysis/node-page/squeal-20-40.mp3 | Sound 2, the squeal at [20:40](/wiki/sound-viewer#one-offs/node&t=1239&s=7&f=0-12000), 3.0 seconds, at half volume
::sound analysis/node-page/high-noise.mp3 | Sound 3, the high noise at [23:28](/wiki/sound-viewer#one-offs/node&t=1406&s=5&f=0-12000), 0.9 seconds, at half volume
::sound analysis/node-page/crunching.mp3 | Sound 4, the crunching at [58:49](/wiki/sound-viewer#one-offs/node&t=3527&s=38&f=0-12000), 33.3 seconds. Community listeners heard a shorter sound hidden in it
::sound analysis/node-page/melody.mp3 | Sound 5, the melody at [2:16:59](/wiki/sound-viewer#one-offs/node&t=8218&s=14&f=0-4000), 11.3 seconds, at double volume

The community joined [all five without the gaps](https://clyp.it/0g5p0e31).

### The squeals and the noises

Sounds 1 and 2 are one recording, played twice. Laid over each other, their waves have a likeness of 0.95, on the same scale as above[@1]. With one played backward, as a control, it is below 0.1. Two separate squeals could sound alike, but their irregular waves would not agree for three seconds.

::image analysis/node-page/squeals.png | The waves of sounds 1 and 2 in the same 8 thousandths of a second. The small differences may come from the compression of the video

The community suspected that sound 3 is one of the others, raised in pitch. It is likely not a faster copy of the squeal: at every speed from 1 to 4 times the best likeness is 0.13, no better than backward (0.14). As a control, a copy made 1.777 times as fast, with added noise, was found with 0.68. A change of pitch at the same speed was not tested. Neither the squeal nor sound 3 was found in the crunching; other speeds, and the melody, were not tried.

The community found the squeal similar to the sounds of [[limit|LIMIT]], an accepted video of 2016. The recording was not found there: the best likeness is 0.05, and the squeal, mixed into LIMIT by this project as a control, gave 0.67. This does not exclude a common source. LIMIT's own sounds [[limit#return-of-the-first-six-sounds|return with a changed wave]], which the test would also miss.

::sound analysis/flash-timing/limit-1-19-3-21.mp3 | Two sounds of LIMIT, each with its return, for comparison

<span id="windowlicker"></span>scottywiththebody found the squeal like the screeching limousine in [Aphex Twin](https://en.wikipedia.org/wiki/Aphex_Twin)'s [Windowlicker video](https://youtu.be/UBS4Gi1y_nc?t=3m46s), at about 3:50. Ryallin heard its mechanical groans in the crunching. alexander called it "100% a blatant sample of windowlicker." All three judged by ear, and this project holds no copy of that video.

### The melody

Two members of the community wrote the melody down. In each of the first 16 quarter notes, at their speed of 160 a minute, this project measured the strongest tone. alexander's score gives the same note name in 15 of 16 cases, and A Hidden Waffle's in 12[@4].

All 41 tones that last a tenth of a second or longer belong to the seven notes C, D, E, F, G, A and B, with A at 430.3 Hz. Of tones drawn at random, seven in twelve would. mnat published this on December 24, 2026, and a day later for about 27 longer notes ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl), `yt3_node_pulldown_fix_and_burst4_organ_melody`). The number of notes depends on the shortest length that is counted: 25 last 0.15 seconds or longer. The seven notes are those of C major and of A minor, and the test does not decide between the two.

::image analysis/node-page/melody.png | The tones of the first six seconds of the melody, in which brighter means stronger. Between each pair of orange lines, a note of alexander's score or its octave is expected

<span id="tuning"></span>Instruments are usually tuned so that the note A is 440 Hz. alexander wrote that NODE is tuned to 432 Hz, to which some [ascribe special powers](https://attunedvibrations.com/432hz/) and others [do not](https://motherboard.vice.com/en_us/article/xywy74/the-fringe-audiophiles-who-want-to-topple-standard-tuning). The melody is indeed low: the average of 1,086 measurements of its tones lies 38.4 hundredths of a semitone below the 440 Hz scale, which is A = 430.3 Hz. A tuning to 432 Hz would give 31.8. It fits less well but is not firmly excluded, because the notes are not evenly tuned: of eight measured singly, seven lie 33 to 42 hundredths low and one only 10 (mean 35.4).

The tuning does not show an intention, because a recording at 440 Hz, played 2.2% too slowly, gives the same result.

<details class="data" markdown="1"><summary>How the tuning was measured <span id="fold-the-measurement-of-the-tuning-and-both-scores"></span></summary>

The margin of the average is 37.7 to 39.2 hundredths: the middle 95% of 2,000 repeats, each with half-second pieces drawn at random. It covers chance, not uneven notes. The same program, given test melodies made by this project at 430.3, 432 and 440 Hz, returned their tuning to within 0.2 hundredths. The note that lies only 10 low is the last one measured, 0.9 seconds before the end; the reason was not examined.

::image Node_transcription_-_Full_Score.png | The score of the melody written by alexander

::image Node_transcription.png | The score of the melody written by A Hidden Waffle, which can be [heard on Flat](https://flat.io/score/5a6a5602403e3b06e6ab05ee-ufsc)

</details>

## Authorship

Nothing in NODE decides who made it. [[third-channel#authorship|The evidence suggests that it was not the original creator]], mainly because [[third-channel#the-list-of-real-accounts|a list of real accounts]], posted in 2019 on the first channel's page at Google+, a social network, leaves the channel out. NODE adds three observations:

- The method of the picture, HARVEST's striped rectangle and the sounds of LIMIT had all been public for at least 15 months, so an imitator could have used or copied them as well as the creator. They carry no weight either way.
- NODE was very likely made at 25 pictures a second, and [[third-channel#speed|no accepted picture is known to have been]]. This is weakly against the creator, since for an imitator 25 is an easy choice, because common software uses it.
- alexbassguy, a member of the community, found the distortion of the sound unlike that of the older videos, "clipped really badly" and easy to recreate. This was not measured.

## Open questions <span id="what-is-unknown"></span>

| Question | Evidence that would settle it |
| --- | --- |
| Subjects of the smaller pictures | Their sources. Parts 3, 4 and 5 have the least noise for a search by image |
| Origin of the striped rectangle | A search that compares only the averages of its rows, which the noise affects little |
| Origin of the squeal and the crunching in "Windowlicker" | A comparison of the waves, as for sounds 1 and 2 |
| The song that is meant | The melody's source. [[run#comparison-with-the-channels-other-sounds|A comparison with RUN]] found no common recording |

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- The two squeals were described as the same kind of sound. They are the same recording.
- The tuning was described as not checked. It is now measured, nearer to 430 than to 432 Hz.

</details>
