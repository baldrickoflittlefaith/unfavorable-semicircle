---
title: BRINE
family: The BRILL picture again
families: [brill-family]
tags: [BRILL picture, one pixel per frame, computer file as sound, sound used again, found by the community, in the 2022 answers]
summary: "Sixteen videos of three minutes that hold the top 160 rows of the BRILL picture. Their loud hiss is program code played as sound: a library that comes with the video editor Shotcut, and a second one, `libcef.dll`. Both libraries are parts of programs that display web pages. Seven videos have another sound under it."
date: 2016-05-16
until: 2016-05-23
count: "16"
held: "all"
group: second
state: solved
shows: "The top 160 rows of the BRILL picture"
channel: "[[second-channel|Second channel]]"
length: "3:00 each"
sources: [BRINE, BRILL_Composite]
evidence:
  - analysis/brine-page/v2/measure.txt | clock and sides
  - analysis/brine-page/v2/figures.py | pictures
  - analysis/brine-rows/lead_check.txt | Shotcut's library, found blind in the sound
  - analysis/brine-rows/parts.txt | which library each part plays
  - analysis/brine-program/CHECKS.txt | the library in BRINE 0
  - analysis/slow-files/table_scan.txt | the table
  - analysis/resampler/lead_check.txt | the edge
  - analysis/better-copies/lead_check.txt | copies
  - analysis/depth-brine-mp4/CHECKS.txt | copies joined
  - analysis/mnat-repo/files/voices.txt | the library's bytes subtracted
  - analysis/audit/dates.txt | dates
  - analysis/numbered-brine/streams.txt | numbered copies
---
BRINE is a series of sixteen videos of three minutes on the second channel. Their flashing frames, joined as a [[composites|composite]], form the top of the [[shared-brill-picture|picture behind BRILL]]. Tomas F (tomasfra) [saw the likeness](https://www.reddit.com/r/UnfavorableSemicircle/comments/4jk4ce/) on May 16, 2016, and thisiss [that the videos continue each other](https://www.reddit.com/r/UnfavorableSemicircle/comments/4joow6/) when three of them were out. On May 17 Yam0048 [supposed](https://www.reddit.com/r/UnfavorableSemicircle/comments/4jomgl/) that BRINE holds the frames of BRILL, and on May 20 MWire [compared them](https://www.reddit.com/r/UnfavorableSemicircle/comments/4k7kc5/) and saw that the background colors change in the same way. Their sound is a loud hiss, which is program code from two Windows libraries played as sound, and in seven videos another sound lies under it.

::composite brine@540.7 | Composite of all 16 videos in order, 540.7 frames to a row

::video brine/0

The words of certainty are [[how-this-project-works#degrees-of-certainty|defined on a page of their own]].

| Statement | Certainty |
| --- | --- |
| The videos are the first 160 rows of the BRILL picture | Proven. They fit at 0.96 to 0.99 |
| The hiss is code from `Qt5WebKit.dll` and [`libcef.dll`](#a-part-of-qt5webkitdll), played as sound | Proven. Both files were identified |
| The sound under the hiss in seven videos is the recording that [[depth|DEPTH]] cuts into pieces | Proven. The likeness is 0.977 to 0.997 |
| The bytes were turned into sound with the library libsoxr | Very likely |
| From which program the copy of `libcef.dll` was taken, and what the recording is | Unknown |

BRINE 0 went up at 06:45 UTC on May 16, 2016, still May 15 in the western United States. The others followed until about May 23, mostly every twelve hours, as frhnbrrg [noticed at the time](https://www.reddit.com/r/UnfavorableSemicircle/comments/4juf4d/). In July, BRINE 0 to 10 without 5 were posted again as [[numbered-second-channel|numbered videos]], with picture and sound identical bit for bit[@1].

::cloud all/brine | The colors of the frames as [[3d-composites|points in space]]. Because the frames are the pixels of a flat picture, the cloud shows which colors occur and does not form an object

## Place in the picture

Each frame shows one pixel. The pixels ran at 55.5 a second, but the video holds 30 frames a second, so that nearly half were lost. [[test-log-sizes#which-pixels-were-lost-in-brine-breadth-and-clean|Which ones were lost]] follows in all 16 videos from the rule of the program ffmpeg, versions 2.8 to 3.4[@2].

The videos are the first 160 rows of a [[true-sizes|picture 1,000 pixels wide]], 540.5 without the lost ones, as is proven. Tomas F [had found on May 16, 2016](https://www.reddit.com/r/UnfavorableSemicircle/comments/4jk4ce/), that 1,081, two such rows, makes BRINE 0 stand upright. Each video was compared with the [[brill-family#the-whole-picture|copy posted in 2022]] at speeds from 50 to 60 pixels a second, BRINE 0 from pixel 0, BRINE 1 from pixel 10,000 and so on. All fit best at 55.5, with a [[words#term-match-correlation-or-likeness|likeness]] of 0.96 to 0.99, against 0.06 or less at most other speeds[@3]. The copy's first 50 rows also agree with [[brill|BRILL]] (0.984) and [[brill-49999|BRILL 49999]] (0.987), both of 2016. Rows 51 to 160 have no other source, except the start of row 51.

The [[answers|answers]] of 2022, likely from the creator, call it a "heavily modified picture of the sun." [[shared-brill-picture#what-it-shows|This could not be confirmed]].

The dots in the frames are proven to be new. The frames have the colors of the BRILL videos, within 3 of 255 levels in 99.9% of the frames, but [[test-log-dots#which-lost-clips-survive-inside-longer-videos-by-their-dots|not their dots]], whose likeness is 0.00, where the long BRILL 49999 gives 0.69. BRINE was therefore not put together from BRILL's finished frames.

::image analysis/lost-frames/who-has-the-dots.png | The dots of four numbers in the saved single video, in the long BRILL 49999 and in BRINE 2. In the column on the right, the short BRILL 49999 stands above the last frame of the long one. The dark smudges are effects of compression

The joined videos need rows of 540.7 frames, although within a video a row takes 30 ÷ 55.5 × 1,000 = 540.54. Ten rows would take 5,405.4 frames, but each video has 5,407, because the rule that left pixels out starts late. Each new video therefore begins about 1.6 frames late, which adds up to about 25 frames over 16 videos and makes the picture lean. At 5,407 ÷ 10 = 540.7 it stands upright. Rows 40 apart in the joined videos are most alike at 540.70 (0.538, against 0.516 at 540.55), and neighboring rows at 540.55[@4]. Tomas F had [adjusted his picture of the joined videos](https://www.reddit.com/r/UnfavorableSemicircle/comments/4kgnas/) "to make it more straight" on May 22, 2016, without saying by how much.

::image analysis/brine-page/joined-width/widths.png | The joined videos at three row lengths. At 540.5 the bright oval leans, and at 540.7 it does not

## A Windows program as sound

A file is a row of bytes, numbers from 0 to 255, and a sound program can take each as a height of a wave. BRINE plays 5,000 bytes a second, or 900,000 in each video.

::image analysis/brine-page/v2/bytes-to-wave.png | A word of a license text, and BRINE 0 where it is played. The wave, scaled to fit, misses the bytes by 4 on average. In part 3, in which bright means loud, the duller patch holds the text

::sound analysis/brine-page/v2/hiss-licence.mp3 | BRINE 0 at 1:16, a harsh noise that was made quiet (−36 dB of full scale)

### Speed and kind of data

- **Edge.** Values at 5,000 a second can hold no pitch above 2,500 Hz. The hiss ends just below that, as Fiddlerblue [had measured in May 2016](https://www.reddit.com/r/UnfavorableSemicircle/comments/4jjzmo/).
- **Clock.** Such a wave has the heights of the bytes at 5,000 moments a second, and blends of them in between. The sound was read 5,000 times a second, starting at 24 slightly different moments. Blends are distributed differently from the bytes themselves, so the distribution of the readings must change with the starting moment. It does in all 16 videos: the kurtosis, a figure for how often extreme values occur, changes by 8% to 14%. At 4,999 or 5,001 readings a second it changes by at most 1%.
- **Content.** Noise made at this speed would have the same edge and clock, but not the text and table described below. In the other videos neighboring bytes form the same pairs as in machine code (likeness 0.72 to 0.85; with other parts of programs 0.1 to 0.35). These are the code of [the two libraries below](#a-part-of-qt5webkitdll).

### Two browser engines <span id="a-part-of-qt5webkitdll"></span>

BRINE plays pieces of two Windows libraries, files of program code that other programs use. Both of these serve to show web pages.

| Library | Where in BRINE | Certainty |
| --- | --- | --- |
| `Qt5WebKit.dll` 5.5.0, as shipped with **Shotcut**, a free video editor | All of BRINE 4, parts of 0, 9, 10, 12 and 15: a quarter of the sound | [[test-log-files#which-file-holds-the-rows-of-brine-12|Proven]][@5] |
| `libcef.dll` 3.2272.2029, which contains the engine of the browser Chromium 41 | The rest: three quarters of the sound | [[test-log-files#which-copy-of-libcefdll-is-played-in-brine|Proven]][@6]. Several programs carried it |

::image analysis/brine-rows/brine-two-libraries.png | The two libraries in the sound of BRINE. The upper part shows which library each part of BRINE plays. The end of BRINE 9, drawn dark, was found in `libcef.dll` after the drawing was made. The lower part shows 24 of the 79 nearly equal rows in BRINE 12, as read from the sound and as they stand in Shotcut's file, from black for 0 to white for 255. The dotted columns are bytes that change from row to row

The shares can be repeated with `brine_shares.py`, which listens to all 16 videos every 20 seconds. Of 144 moments 33 (23%) play `Qt5WebKit.dll` and 110 (76%) `libcef.dll`; one, in BRINE 12, fits neither, and read backward none fits[@12].

Shotcut's file was found through a repetition: BRINE 12 repeats a block of 432 bytes 79 times with small changes, then one of 256 bytes 35 times. Of 14 library files examined, only the one in Shotcut contains such a pair of runs[@7]. The rest of the sound was then compared:

- **Match.** Seven stretches of the sound, 11 minutes in all, each follow the file without a break. Ten seconds of raw sound from each, laid on every place of the whole file of 30 million bytes, fit best at the expected place, at 0.91 to 0.96, where 1 is identical. Played backward, five of the seven reach 0.04 at most, and the other two are [[test-log-files#which-file-holds-the-rows-of-brine-12|explained]].
- **Version.** Shotcut 15.09, of September 2015, and 16.05, of May 2016, contain the identical file. Shotcut 15.08 and the official builds of Qt do not fit.
- **Other sources.** Another program may contain the same file, and the sound could not distinguish the two. mnat, [[investigation#mnat|a member of the community who works independently of this project]], [names one](https://github.com/MaheshNat/unfavorable-semicircle): a package of Qt for developers, Qt64-NG, of July 8, 2015 (December 25, 2026; not checked here). The file therefore suggests that the maker had Shotcut installed, without proving it.

The second library is `libcef.dll` 3.2272.2029, built on February 12, 2015. Five videos, BRINE 1, 2, 6, 7 and 8, follow it from start to end without a break: in every block of 4,096 bytes the likeness is 0.9 or more. Three other builds of the same version manage this in 7% to 24% of the blocks. [[test-log-files#which-copy-of-libcefdll-is-played-in-brine|A second search]], of ten seconds of raw sound from seven other places, met the predicted byte each time[@8].

::image analysis/brine-cef/brine-libcef-place.png | Comparison of BRINE with the files. The upper part shows the share of BRINE 6 that follows each build of `libcef.dll` 3.2272 on one line. The lower part shows the place of every video in its file. BRINE 14 has the sound of BRINE 8, and Shotcut's file ends at 30.5 million bytes

The program from which `libcef.dll` was taken is unknown. The build was offered to all developers. It came with BLUI, a free plug-in for the Unreal Engine 4, whose files the creator [[season-15-files|played in 2015]]. It is also in the Rockstar Social Club, a part of the game GTA V, version 1.1.6.8, as mnat [showed](https://github.com/MaheshNat/unfavorable-semicircle): apart from the added signature it is the file compared here. mnat had found both libraries independently, and looked for a program that holds both in 59 packages, without success. The sound does not show which copy was used. [[locus#files-in-the-sound|LOCUS]] plays a later version of the library, 3.2623, of which Epic Games shipped a copy with a game. No file by Epic with BRINE's version was found.

The sound is not one file from start to end. Ten of the videos change place or file on the way, BRINE 0 twice. BRINE 5 continues in BRINE 11, and BRINE 12 in BRINE 3 and then in BRINE 0, exact to the byte. Between the end of BRINE 11 and the start of BRINE 6 exactly one video's length is missing. BRINE 14, which repeats the sound of BRINE 8, may have been meant to fill it.

<details class="data" markdown="1"><summary>The first library found in BRINE 0, before its source was known</summary>

::image analysis/brine-page/v2/library.png | BRINE 0 in blocks of 1.2 seconds, each at its best place in version 5.5.1 of the library, whereas Shotcut has 5.5.0. At "table" and "other" the control scores as high, so the library does not match. The code differs between builds

From 1:11 to 2:33 BRINE 0 plays the Web Inspector, a tool for examining pages. This stretch is [[test-log-files#which-program-is-brines-64-bit-windows-program|the same in five versions]] of the library from 5.3.1 on, which is why it alone could not name the file. The first half of Google's published license text, sought alone, finds 1:17.0; there the second half agrees at 0.87, reversed at 0.06.

</details>

### The table of a 64-bit program

A 64-bit Windows program contains a table of its functions, the sections of its code. The last 103 seconds of BRINE 3 and the first 21 of BRINE 0 are proven to play such a table, of about 52,000 entries. It [[test-log-files#which-copy-of-libcefdll-is-played-in-brine|belongs to `libcef.dll`]]: all 108 pieces of 400 entries in BRINE 3, and all 21 in BRINE 0, were found in it by the lengths of the functions, and none in Shotcut's file.

<details class="data" markdown="1"><summary><span id="fold-the-three-marks-by-which-the-table-was-recognised"></span>The three features by which the table was recognized <span id="fold-the-three-features-by-which-the-table-was-recognised"></span></summary>

Each entry has three addresses of four bytes: where the function begins, where it ends, and where it is described.

- Bytes 4 and 8, which are 0 in such a table, vary least: 0.3 and 0.35 of the ordinary spread.
- Byte 5 is close to byte 1 of the next entry, because the next function begins there. The likeness is 0.75, and with later entries 0.08 or less.
- Byte 10, the middle of the third address, rises slowly and restarts about every 15 seconds.

::image analysis/brine-page/v2/table.png | The table in BRINE 0, with one line for every 40th entry and higher bytes brighter (left), and the likeness of byte 5 with byte 1 of later entries (right)

Seven ordinary 64-bit programs give 0.70 to 0.81 for the second feature. Shuffled entries, and rows of 11 or 13 bytes, give no table. Another kind of record would pass only if each ended where the next begins.

The table very likely runs on from BRINE 3 to BRINE 0, although BRINE 0 was posted first. [Byte 10 keeps its rhythm](/files/analysis/slow-files/brine-program.png), and the [second sound](#the-recording-under-the-hiss) resumes in BRINE 0 where BRINE 3 left it.

</details>

### Method of slowing

A sound file needs tens of thousands of heights a second, so a program calculated those between the bytes. Each method of doing so fades out the highest pitches in its own way, and BRINE's is very likely that of **libsoxr**, a library in the sound editor Audacity. In eleven videos the hiss has fallen by 3 dB at 2,367 to 2,386 Hz and by 20 dB at 2,419 to 2,426[@13]. libsoxr gives 2,376 and 2,421, and the nearest alternative, libsamplerate, 2,402 and 2,443. Because the program SoX gives the same curve in its ordinary setting, the program used is not identified. [[test-log-files#do-brine-lock-and-the-fire-effect-end-where-audacitys-resampler-ends|BRINE 0, LOCUS and two other sounds]] fit libsoxr too, measured where their bytes are known. In a control, 10 of 13 methods applied to BRINE 0's bytes were recognized, and the rest were taken for similar ones.

<details class="data" markdown="1"><summary>The edge beside three calculated ones</summary>

::image analysis/brine-page/v2/edge.png | The upper edge of the sound in the WebM copies of eleven videos, beside the edges calculated for three methods. Below −25 dB the sound leaves libsoxr's curve, and the cause was not examined

</details>

<span id="undecided-points"></span>Compression moves the bytes by about 12 levels of 256, so that text can be read only beside a candidate.

## The recording under the hiss

Seven videos contain another sound, called the recording here. Listeners found it in May 2016, and some took it for a voice. ShadowMorphyn noticed it at 0:33 of BRINE 0, and Fiddlerblue [isolated a "voice" from that video](https://www.reddit.com/r/UnfavorableSemicircle/comments/4jjzmo/); piecat [removed the noise from BRINE 0 to 3](https://www.reddit.com/r/UnfavorableSemicircle/comments/4js0rf/) on May 17, ShadowMorphyn [isolated it in BRINE 8](https://www.reddit.com/r/UnfavorableSemicircle/comments/4k6bgy/) on May 20 after frhnbrrg had pointed to 1:38, and frhnbrrg [reported it at the end of BRINE 9](https://www.reddit.com/r/UnfavorableSemicircle/comments/4kaxiz/) the same day. This project measured where it begins, and showed that [[depth|DEPTH]], a series posted on Twitter a month later, holds the same sound, cut into 100 pieces.

The hiss is one sound, louder on the left, as Fiddlerblue [had noticed in May 2016](https://www.reddit.com/r/UnfavorableSemicircle/comments/4jjzmo/). The factor measured here is 1.65 to 1.67 in the WebM copies and 1.68 in the MP4 copies, two forms in which YouTube served each video. The recording is louder on the right.

The hiss can be removed with the video alone, by dividing each height of the left side by the factor and subtracting it from the height of the right side at the same moment. In four stretches of five seconds with hiss alone, from BRINE 0, 2, 7 and 8, this lowers the right side by 18 to 19 dB in the WebM, to about an eighth of its height, and by 51 to 53 dB in the MP4, to about a 400th[@9]. The larger figure is [an effect of compression](#silence-in-the-mp4-copies). Where the recording plays, it remains: from 1:44.7 in BRINE 2 the right side falls by only 5 dB.

A cleaner result is obtained by calculating the hiss from the bytes of the two libraries and subtracting that from the right side. mnat [published this method](https://github.com/MaheshNat/unfavorable-semicircle) on December 25, 2026. This project repeated it with its own code on all eight stretches, and joined the WebM and the MP4 copy. Measured against DEPTH, which has the recording without hiss, the error is smaller in all eight: in the middle by 2.6 dB from 300 to 800 Hz and by 4.8 dB from 800 to 1,700 Hz, compared with clips made by subtracting the left side. That subtraction also removed a part of the recording, because the recording is on both sides.

::image analysis/diagrams-sound/two-sides.png | The two sides of BRINE 0 at 2:14, from the sound of the MP4 copy, and the right side after subtraction of the left (orange). The perfect silence is [an effect of that copy](#silence-in-the-mp4-copies)

::sound analysis/brine-page/v2/posted-then-freed.mp3 | BRINE 0 at 2:14, first the right side as posted, then the same with the hiss subtracted. The harsh first part was made quiet, and the second 12 dB less so
::sound analysis/mnat-repo/files/clips/BRINE-2-at-1m44s.mp3 | BRINE 2, with the library's bytes subtracted, both copies joined and the level set
::sound analysis/mnat-repo/files/clips/BRINE-8-at-1m38s.mp3 | BRINE 8, treated in the same way

::image analysis/mnat-repo/files/brine-voice.png | Pitches in BRINE 2, as posted and with the hiss removed in two ways. The gliding lines, overtones of one tone, are clearer above 1,000 Hz in the lowest picture

| Video | Begins, and lasts | Cleaned |
| --- | --- | --- |
| 0 | 0:33.9 and 1:45.2, 1.5 s; 2:14.7, 2.5 s | [Sound](/wiki/file/analysis/mnat-repo/files/clips/BRINE-0-at-0m33s.mp3), [sound](/wiki/file/analysis/mnat-repo/files/clips/BRINE-0-at-1m45s.mp3), [sound](/wiki/file/analysis/mnat-repo/files/clips/BRINE-0-at-2m14s.mp3) |
| 2 | 1:44.7, 5.4 s | Above |
| 3 | 2:10.7, 3.2 s | [Sound](/wiki/file/analysis/mnat-repo/files/clips/BRINE-3-at-2m10s.mp3) |
| 7 | 1:24.0, 5.4 s | [Sound](/wiki/file/analysis/mnat-repo/files/clips/BRINE-7-at-1m23s.mp3) |
| 8, 14 | 1:38.7, 6.7 s | Above. One soundtrack |
| 9 | 2:54.6, 3.0 s | [Sound](/wiki/file/analysis/mnat-repo/files/clips/BRINE-9-at-2m54s.mp3) |

The [earlier clip of BRINE 2](/wiki/file/analysis/depth-brine-mp4/clips/BRINE-2-at-1m44s.mp3) had the left side subtracted. mnat describes the recording as a man's voice cut off above 506 Hz. This project finds no such cut: in BRINE overtones are visible to about 1,500 Hz. In DEPTH the level [[test-log-files#were-this-projects-tests-against-mnats-findings-fair|falls by 11 to 13 decibels]] there, where a voice cut off at 506 Hz falls by 58 to 60. Whether it is a voice is [[depth#kind-of-sound|discussed at DEPTH]].

The recording is very likely not part of the file, because it has [[test-log-soundtracks#is-the-recording-under-brines-hiss-also-a-computer-file|no clock]] from 500 to 12,000 a second, and the hiss runs on unchanged beneath it.

### Silence in the MP4 copies

YouTube's WebM and MP4 copies are both held, the MP4 from an [[archives|archive of 2023]]. With the hiss subtracted, the MP4 is silent around the recording. That silence is an effect of compression. Its format, AAC, can store both sides as one sound at two levels, in steps of 2<sup>1/4</sup>. In 85% to 88% of the blocks of plain hiss, 1,024 samples each, the right side is exactly the left times 2<sup>−3/4</sup>. Subtraction then leaves nothing, whatever was there before. Quiet parts of the recording are lost too.

::image analysis/brine-page/v2/copies.png | BRINE 2 with the hiss subtracted, in the WebM copy (top) and the MP4 copy (bottom). The dark gaps in the lower picture were made by compression

DEPTH is proven to hold the same recording without hiss[@10]. In five pieces the likeness is 0.986 to 0.997 with the MP4 and 0.977 to 0.994 with the WebM. Because the copies err independently, they differ from DEPTH by 5.5 dB less than the WebM alone when they are [[test-log-soundtracks#do-brines-mp4-copies-change-the-order-of-depths-pieces-or-the-pauses|joined by weight]][@11].

<details class="data" markdown="1"><summary>What is heard under the hiss <span id="fold-all-soundtracks-without-the-hiss-and-further-sounds"></span></summary>

::image analysis/side-difference/brine-remainders.png | The 15 different soundtracks, from the WebM copies, each with the hiss subtracted in its lower strip. The thin lines of 30 seconds are caused by the method. The drawing is also available at [full size](/files/analysis/side-difference/brine-remainders.png)

A drawing compares [both copies of BRINE 2, 7 and 8](/files/analysis/better-copies/brine-side-by-side.png), and BRINE 0 can be examined in the [sound viewer](/wiki/sound-viewer#brine/0&t=128&s=14&ch=b&f=0-2000&detail=4&contrast=36|brine/0&t=128&s=14&ch=d&f=0-2000&detail=4&contrast=36|together). The results from the WebM alone are [BRINE 8](/wiki/file/analysis/depth-elsewhere/clips/BRINE-8-99s-hiss-removed.mp3) and [BRINE 2](/wiki/file/analysis/depth-elsewhere/clips/BRINE-2-104s-hiss-removed.mp3). Tomas F's WAV of BRINE 0 is the MP4's sound, decoded; separate clips give [its three places](/wiki/file/analysis/side-difference/clips/BRINE-0-recording-alone.mp3).

</details>

### DEPTH, 574016 and the pauses

The video [[574016]] plays other pieces. [[depth#the-recording|DEPTH's page]] describes the recording itself. All eight stretches [[test-log-soundtracks#is-depths-recording-in-order-in-another-soundtrack-at-another-speed|lie inside it]]; none runs past its beginning or end.

DEPTH's pieces are numbered sound files, [[depth#order-of-the-sounds|whose order is known]] from the random number generator that selected them. The order was found without BRINE, and agrees with it at all 13 joins that BRINE plays. The parts under the hiss are:

| Video | Files of DEPTH | Time in the files joined in order |
| --- | --- | --- |
| BRINE 8 | 30 to 33 | From about 1:09 |
| BRINE 2, then 7 | 51 to 56 | From about 1:57 |
| BRINE 9 | 75 and 76 | From about 2:53 |
| BRINE 3, then 0 | 89 to 93 | From about 3:25 |

BRINE therefore plays four separate parts of the recording, and not in the order of its own numbers.

Four times the recording stops inside a piece known from DEPTH and resumes in the same piece, after 28 to 154 seconds of hiss: from BRINE 3 to 0, twice within BRINE 0, and from BRINE 2 to 7. Measured along DEPTH's piece, it resumes within 0.001 seconds of where it stopped in the WebM copies, and 0.009 in the MP4 copies. A track running on unheard would have moved by the whole gap. A track with pauses is likely, although one cut up would give the same.

Nothing was found under the other nine videos. As a control, 22 of DEPTH's pieces were mixed into real hiss, 30 dB fainter than in the known places, and 21 were found.

## Repeating the measurements

<details class="data" markdown="1"><summary>The commands that repeat the measurements</summary>

The WebM copies are in the project's folder `brine/`. The first two lines unpack the MP4 copies. `PYTHON` stands for a Python that has numpy, scipy and matplotlib. The script also prints the expected figures. The last line needs only numpy and ffmpeg, and repeats the simple subtraction of the hiss.

```
A=archive-org/unfavorable-semicircle-archive
7z e "-o$A/extracted-brine-mp4" "$A/Unfavorable Semicircle Archive.rar" "Unfavorable Semicircle Archive/Second YouTube/BRINE series/*.mp4"
bash analysis/brine-page/v2/repeat.sh PYTHON
PYTHON analysis/fresh-reader/brine_season15_by_hand.py
```

Neither library is held, only the scores, so that the comparisons with the libraries, and the cleaner method of removing the hiss, need [[test-log-files#which-copy-of-libcefdll-is-played-in-brine|the files fetched again]].

</details>

## Further details <span id="more-about-it"></span>

- **Playback.** The community reports more playback errors than for any other series, above all on phones and consoles.
- **Earlier ideas on the sound.** A radio enthusiast asked by ben's fractals, a community member, thought of a recording of FM, and "definetly some kind of phase shift keying," a way of sending data. ben's fractals also found it very similar to the sped-up [[locus|LOCUS]], likewise program files.
- **Name.** [[hull|HULL]] and [[port|PORT]] are likewise nautical names, and a [[brill|brill]] is a sea fish.
- **Composites** by Tomas F: [brightness](http://tomasf.se/projects/semi/BRINE_composite_brightness.png), [hue](http://tomasf.se/projects/semi/BRINE_composite_hue.png) and [both](http://tomasf.se/projects/semi/BRINE_composite_adjusted.png).

## Links <span id="watch-the-rest"></span>

[All sixteen are in the player](/viewer#brine/0). The original YouTube links are dead: [0](https://www.youtube.com/watch?v=cSHu0M0jJRI), [1](https://www.youtube.com/watch?v=MJHPcdBuQFo), [2](https://www.youtube.com/watch?v=8IFXh_87c4o), [3](https://www.youtube.com/watch?v=-q9aFyZcgJ0), [4](https://www.youtube.com/watch?v=KuEb_ktmZmg), [5](https://www.youtube.com/watch?v=C_fsWfDX8nU), [6](https://www.youtube.com/watch?v=VoyCqn0jlRU), [7](https://www.youtube.com/watch?v=SbhVt0VKPvM), [8](https://www.youtube.com/watch?v=dM17sYXXLos), [9](https://www.youtube.com/watch?v=rLtAuguFtAA), [10](https://www.youtube.com/watch?v=rwZ-JWuLaM0), [11](https://www.youtube.com/watch?v=ME2x6UiUoOM), [12](https://www.youtube.com/watch?v=2bkOyzaMo2E), [13](https://www.youtube.com/watch?v=Q9sb5h0kGPo), [14](https://www.youtube.com/watch?v=U0pb1JXuftk), [15](https://www.youtube.com/watch?v=QwgQQwZwipk)

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **Other sources of Shotcut's library, December 25, 2026.** The page said that none is known. mnat names one.
- **Loudness of the hiss.** The page said that it is 1.68 times louder on the left. The factor is 1.65 to 1.67; 1.68 is a step of the MP4's format.

</details>
