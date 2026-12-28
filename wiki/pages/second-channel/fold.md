---
title: FOLD
family: Pulses, lines and noise
tags: [handshake, sound not explained, in the 2022 answers]
summary: "A video of 37 seconds in which 1,110 plain frames, mostly black or white, follow one another. No row length has been found, so whether they form a picture is unknown. Its sound begins with a piece of the handshake and likely ends with another."
date: 2016-12-04
group: second
state: open
shows: "Black and white flashes, with more colors toward the end"
channel: "[[second-channel|Second channel]]"
length: "0:37"
sources: [FOLD]
evidence:
  - analysis/fold-page/measure.txt | every pixel of every frame, measured; measure.py made it
  - analysis/fold-page/rows.txt | the search for a row length without the first frame, and the colors by tenths; rows.py made it
  - analysis/fold-page/sound.txt | the parts of the sound and the 16 pulses; sound.py made it
  - analysis/fold-page/coordinator_check.txt | shades, row lengths and pulses found again by separate code
  - analysis/fold-page/draw.py | draws the three figures
  - analysis/first-frame/first_frame.tsv | the first two frames of every single video compared
  - analysis/handshake-page/spans.txt | the two pieces of the handshake
  - analysis/mnat-repo/pictures/small.txt | the rhythm of the frames that are neither black nor white
  - analysis/overloaded-layers/second_route.txt | the handshake and the buzz added together
  - analysis/value-rates/final.tsv | the survey of steady rates; FOLD has one row
  - analysis/second-pages/measure.txt | the file, its colors and its sound, measured earlier
  - analysis/second-pages/widths.txt | the first search for a row length
---
FOLD is a video of 37 seconds with 1,110 frames of 50 × 50 pixels, shown at 30 a second. Each frame has one shade: 82% of them are black or white, and colored frames become more frequent toward the end. In many videos of this project each frame is [[composites|one pixel of a larger picture]], but for FOLD no such picture has been found, and no row length stands out. The sound consists of a buzz, 16 pulses and a noise, with a piece of the [[handshake|handshake]], a sound found in 14 videos and series, at the start and likely another at the end.

::video one-offs/fold | The video FOLD ([original link](https://youtu.be/C2a46R3xjVQ), [mirror](https://www.youtube.com/watch?v=QMYIz1CJmvo)), which flashes and has a harsh sound

| Result | Certainty |
| --- | --- |
| The first frame is shown twice, which leaves 1,109 frames | Proven. The two frames differ by 3 levels at most, and the next most similar pair by 8 |
| No row length from 5 to 554 frames stands out from chance | Proven. The best score is 0.10, and more than 90% of 1,000 random orders reach as much |
| The sound begins with the first part of the handshake | Proven. The [[words#term-match-correlation-or-likeness|likeness]] is 0.73, and of unrelated sounds 0.55 at most |
| The buzz that follows the handshake also plays under it | Very likely |
| The sound ends with a tenth of a second of the handshake | Likely |
| Subject of the frames, and nature of the buzz, the pulses and the noise | Unknown |

## The picture

::image analysis/fold-page/frames.png | All 1,110 frames in the order shown, one second to a row, with the first frame and its repeat outlined in orange. The rows of 30 are a choice of this project, not a picture found in the video

The shade of a frame is the middle value of its 2,500 pixels. At most 30 pixels of a frame depart from it by more than 25 of 255 levels; such [[how-it-was-made#what-was-added-or-changed|stray dots]] occur in many videos. The shade changes at 661 of the 1,109 steps, about 18 times a second[@1]. The last 18 frames are white.

| Shade, without the repeated frame | Frames |
| --- | --- |
| White or nearly so (at least 245 of 255) | 486 |
| Black or nearly so (at most 10) | 420 |
| Grays between them | 82 |
| Colored (red, green and blue differ by more than 10) | 121 |

The colors are unevenly spread. The first 119 frames have none, and the last 222 have 55 of the 121. In the first 17 seconds every colored frame but one is blue or yellow, that is, red and green are nearly equal in it. Other colors are common only from 0:19 on. The cause is unknown.

The first frame is a repeat. Frames 0 and 1 differ by at most 3 levels in any pixel[@1]. No other pair of neighbors is as alike: the next differs by 8, and the middle value of all pairs is 191. [[rapid|RAPID]] and [[loyal|LOYAL]] [[test-log-sizes#which-videos-show-their-first-frame-twice|also begin with their first frame twice]], [[test-log-sizes#is-there-one-rule-for-how-the-videos-start|very likely through YouTube's processing]]. Without the repeat 1,109 frames remain, which is a prime number, so they cannot fill a rectangle. A picture would have to have lost frames, as [[true-sizes|others did]] when their speed was changed, or to stop partway through a row.

No row length was found. In a [[composites#finding-the-width|picture laid out in rows]], frames one row apart are alike. Each frame was therefore compared with the one 5 to 554 places later, where 1 is identical and 0 unrelated. The best score is 0.10, and 0.11 when slow changes of brightness are first removed. For comparison, the same frames were put in random order 1,000 times, with neighbors of the same shade kept together. More than 90% of these orders had a best score at least as high[@2]. The test cannot detect a picture whose neighboring rows are not alike, or one that has lost many frames at uneven intervals.

A video can be turned into colors by an older or a newer rule. mnat [published](https://github.com/MaheshNat/unfavorable-semicircle) on December 25, 2026, that FOLD needs the older one and shows no picture by either. [[test-log-colours#do-fold-retio-and-recover-need-another-colour-rule|Both are confirmed]]: the newer rule gives impossible colors in 3.42% of the frames and the older in none, and the best score is 0.09 with each.

A weak rhythm was found in the frames. [mnat](https://github.com/MaheshNat/unfavorable-semicircle) published on December 25, 2026, that the frames which are neither black nor white return about every 34.3 to 34.6 frames ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl), `fold_rhythm_of_34_6_frames`). This project counts 196 such frames and finds 34.7[@3]. When they are shuffled within stretches of 100 frames, none of 500 orders has as strong a rhythm. The second half of the video gives 34.6 and the first, with few such frames, 24.6; mnat's test of the two halves failed as well. The rhythm is therefore only likely, and whether it is the row of a picture or an effect in time is unknown. The test above could not show it, because it compares all shades, most of them black or white.

::composite one-offs/fold@37 | The frames of FOLD in rows of 37, the width ShadowMorphyn used

The usual width of 37 scores 0.05. The rectangle of 37 × 30 is complete only because the video lasts 37 seconds at 30 frames a second, and only if the repeated frame is counted.

In some videos red, green and blue give [[3d-composites|the position of a point in space]], and Lukidot drew FOLD in this way. Black and white are then the two ends of one line, and 906 of the 1,109 points lie at these ends. No shape has been recognized in the rest:

::cloud one-offs/fold

The [[answers|2022 answers]], likely from the creator, call FOLD "layered noise/patterns, started with image of boat." This cannot be tested while no picture is known.

## The sound

The sound has one channel and was once [[soundtracks#which-were-once-mp3s|stored as an MP3]]. As Risto noticed, it is [[dc-offset|off-center]]: its average is −0.62, where −1 is the lowest value a file can hold. In the first four parts below, the wave rests at −0.96 and rises from there.

::image analysis/fold-page/sound.png | The whole sound as the height of the wave (top) and as a spectrogram, in which brighter means louder (bottom). The numbers are those of the table

| Part | Time | Contents |
| --- | --- | --- |
| 1 | 0:00.0 to 0:00.4 | The first part of the handshake, with the buzz of part 2 |
| 2 | 0:00.4 to 0:04.7 | A regular buzz of 123.4 pulses a second |
| 3 | 0:04.7 to 0:21.2 | 16 tall pulses. Before each, the buzz returns and grows |
| 4 | 0:21.2 to 0:24.0 | The buzz again |
| 5 | 0:24.0 to 0:36.7 | A noise, strongest below 1,800 Hz, with a high point every 1.11 seconds |
| 6 | 0:36.7 to 0:36.8 | A piece from near the end of the handshake, then silence |

Risto described this order first, without part 4, and gave 120 Hz for the buzz, a wave close to a square one, and about 2 seconds for the cycle of the noise. The cycle measures 1.11 seconds: the slow movement of the noise scores 0.78 against itself 1.11 seconds later, 0.76 after two cycles, and 0.04 after 2.00 seconds[@4]. The same interval separates most of the pulses in part 3. The [[test-log-soundtracks#when-do-the-pulses-in-folds-sound-come|log entry]] gives the times. Whether the pulses continue beneath the noise was not examined.

<details class="data" markdown="1"><summary>Risto's six pictures of the sound</summary>

::image FOLD_handshake_start.png | The handshake at the start, with green marks added by Risto
::image FOLD_audio_1.png | The wave of parts 1 and 2
::image FOLD_audio_2.png | The wave of some pulses of part 3
::image FOLD_audio_3.png | The wave of the buzz, which is nearly square
::image FOLD_audio_4.png | The wave of the noise in part 5
::image FOLD_handshake_end.png | The handshake at the end. Solid green lines mark what Risto saw, and broken ones what is missing

</details>

The buzz [[test-log-sound#do-other-soundtracks-hold-held-letters-or-short-looped-words|has only two heights]], 5.3 and 50.6 on the scale of a byte, and is high for one third of each cycle. A line of text could give such a wave, but two heights are too few to show it.

[The first 0.42 of the handshake's 0.98 seconds](/wiki/sound-viewer#one-offs/fold&t=0&s=1&f=0-4000), at the start of FOLD, score 0.73[@5] against the copy in [[zufcho|ZUFCHO]] and unrelated sounds reach 0.55. The piece stops where those in [[handshake#it-is-one-recording|RAPID and HARVEST]] also stop.

The buzz very likely plays beneath this piece. If the buzz of part 2 is continued backward under the handshake, the two are added, and the sum is cut off at the bottom, the wave should stand at one of three heights at each moment. The calculated height is right at 95.8% of 10,631 samples[@6]. With the buzz moved by a quarter, a half or three quarters of its period it is right at 80% at most. The test log describes [[test-log-soundtracks#are-rapid-fold-harvest-and-dual-overloaded-sounds-laid-over-each-other|this test]]. In RAPID, too, another sound plays under the handshake.

[The last tenth of a second](/wiki/sound-viewer#one-offs/fold&t=36&s=1&f=0-4000) of the sound likely holds another piece of the handshake. It scores 0.80, where unrelated sounds reach 0.51 because the piece is so short. Risto heard "the third quarter" of the handshake there. The measured piece lies at 0.83 to 0.93 of its 0.98 seconds. Its clearest 0.08 seconds score 0.92, but 0.81 when the handshake is played backward, so the copy is only likely. Louder noise covers what comes before.

The rest of the sound is [[soundtracks#unidentified-sounds|unidentified]]. A computer file played as sound would show values at a steady rate. In parts 2 to 5, [[test-log-files#are-the-sounds-that-rest-at-the-lowest-value-computer-files|no such grid was found]] at 3,570 to 3,930 values a second. A [[test-log-files#which-soundtracks-play-values-at-a-steady-rate|survey of all soundtracks]] from 80 to 12,000 values a second found one steady line in FOLD, at 1,850.5, which is the fifteenth multiple of the buzz and therefore no sign of a file.

### The pulses as binary

ShadowMorphyn heard "a printer modem hybrid" with "16 blips" and wrote them as `11111-111-111111`, with a dash "where it stutters a bit." With 0 for each dash this gives `1111101110111111`, the numbers 251 and 191, or "Û¿" as text. (In Unicode 251 is the small letter û.) ShadowMorphyn added that it "could mean anything or nothing at all."

::image analysis/fold-page/pulses.png | The 16 pulses of part 3. Those numbered in orange follow the one before sooner than the others

The count of 16 is right. Twelve of the 15 intervals are 1.111 seconds[@4]. Pulses 6 and 10, the two dashes, come early, after 0.69 and 0.75 seconds. Pulse 15 is also early, after 0.98 seconds. If every early pulse were a 0, the second number would be 189 and not 191. Any row of 16 marks of two kinds gives two such numbers, so the reading is not evidence of a message.

## Name and date

FOLD was posted on December 4, 2016, nine days after [[crimp|CRIMP]] and a day before [[breadth|BREADTH]]. [[second-channel|Only the day is known]], not the hour. The meaning of a fold is close to that of a crimp. In programming, a [fold](https://en.wikipedia.org/wiki/Fold_(higher-order_function)) reduces a list to one value. The word is one letter from [[fond|FOND]]. No link between the name and the contents is known.

## Repeating the measurements

The scripts are in `analysis/fold-page/` and require Python with numpy, scipy, matplotlib and Pillow, and ffmpeg. They are run from the project folder and take a few seconds each.

    python3 -B analysis/fold-page/measure.py
    python3 -B analysis/fold-page/rows.py
    python3 -B analysis/fold-page/sound.py
    python3 -B analysis/fold-page/draw.py
