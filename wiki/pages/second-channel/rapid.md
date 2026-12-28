---
title: RAPID
family: Pictures
tags: [one pixel per frame, handshake, sound not explained, found by the community]
summary: "A video of 2 hours 18 minutes. Its quarter of a million nearly plain gray frames form a drawing of 500 × 500 pixels that resembles a blueprint, and its sound, of 52 seconds, may contain speech. What the drawing shows and what is said are unknown."
date: 2016-11-12
group: second
state: solved
shows: "A drawing that resembles a blueprint, 500 × 500"
channel: "[[second-channel|Second channel]]"
length: "2:18:53"
sources: [RAPID]
evidence:
  - analysis/rapid-words/CHECKS.txt | the marks of the test for strokes, events and the usual voice at other speeds, and their outcome
  - analysis/rapid-voice/CHECKS.txt | the marks of the test for speech, and their outcome
  - analysis/rapid-voice/held2.txt | the scores of the held-out sounds
  - analysis/rapid-page/measure.txt | the frames, the row length, the slant of the background and the length of the sound; measure.py made it
  - analysis/rapid-page/first_frame.txt | every frame compared with the next, and the left edge of the picture
  - analysis/rapid-page/second_check.txt | the repeated frame, the slant and the rhythm of the sound, by separate code
  - analysis/first-frame/first_frame.tsv | the first two frames of every single video compared
  - analysis/rapid-page/tomasf.txt | the composites of 2016 compared with the video
  - analysis/rapid-page/community_shift.txt | the community's straightened picture, measured
  - analysis/rapid-page/bursts.txt | the rhythm of the sound
  - analysis/rapid-page/figures.py | draws the figures
  - analysis/mnat-repo/pictures/small.txt | the step between the lines of the bar
  - analysis/second-pages/measure.txt | the file, its colors and its sound, measured earlier
  - analysis/second-pages/widths.txt | the first search for a row length
  - analysis/true-sizes-page/check.txt | the row lengths of the flat pictures
---
RAPID is a video of 2 hours 18 minutes and 53 seconds. Its 250,001 frames of 50 × 50 pixels are shown at 30 a second, and each is nearly one shade of gray. The first frame is shown twice. The other 250,000 are the pixels of a [[composites|composite]], a drawing of 500 × 500 pixels that resembles a blueprint. The subject of the drawing is unknown. The sound lasts 51.7 seconds and is followed by silence.

::image analysis/rapid-page/parts.png | The drawing in RAPID, enlarged twice, with the first frame left out. The numbers and colored outlines were added by this project. The first pixel is at the top left, and the video fills one row every 16.7 seconds

| Number | Description |
| --- | --- |
| 1 | A bar 77 pixels wide at the left edge, interrupted for 70 rows. It consists of thin level stripes, and it contains 98% of the gray pixels of the drawing. Nearly everything else is black or white |
| 2 | A curved band filled with parallel lines one pixel wide, in a frame. A chain of small rings runs along the bottom |
| 3 and 4 | Rows of white dots, and below them rows of rings. In both, each mark stands 22 pixels to the right of the last and 5 below it |
| 5 | The background: slanted strips and outlines filled with fine broken lines. Where it crosses the lower end of the bar, it is black on white |

| Result | Certainty |
| --- | --- |
| The frames form a drawing with rows of 500 pixels | Proven. The bar is upright, and the rings are closed, at this width only[@1][@3] |
| The first frame is a repeat, and the drawing has exactly 500 × 500 pixels | Proven. Frames 0 and 1 are identical in all pixels, and 250,000 frames remain[@2][@18] |
| The background is slanted by slightly less than one pixel a row | Proven. How it came to be slanted is unknown[@5][@6] |
| The [[handshake|handshake]], a sound found in 14 videos and series, is at both ends of the sound | Proven at the end, very likely at the start[@17] |
| The upper rows of the bar are lines of a small color picture, stored as raw numbers | [Very likely](#the-bar). The picture is unknown[@9] |
| The rest of the sound is speech | [Possible](#the-part-between-them). Two rounds of a test gave opposite answers. No word has been established[@14] |
| What the drawing shows | Unknown |

::video one-offs/rapid | The video RAPID ([original link](https://youtu.be/kvNPLt9dp_8)), which flashes. The first 52 seconds are very loud

## From the video to the drawing

One frame is one pixel. Each frame has one main shade and usually a few small stray dots, whose places differ from frame to frame. [[how-it-was-made#what-was-added-or-changed|Many other videos]] have such dots. The shade is read as the middle value of the 2,500 pixels, which the dots do not affect. Red, green and blue differ by at most 3 of 255 levels in every frame[@1], so the drawing has no color.

::image analysis/rapid-page/frames.png | Six frames, counted from 0. The dots of frames 0 and 1 are in the same places, and those of frame 2 are not

The first frame is a repeat, since frames 0 and 1 are identical in all 2,500 pixels[@2]. This is unusual among similar frames: of the 14,264 pairs of neighboring white frames, it is the only identical one[@2]. Among the darker frames there are 173 identical pairs, the first of them at frame 4,505[@2]. [[test-log-sizes#which-videos-show-their-first-frame-twice|FOLD and LOYAL]] also begin with their first frame twice, and twelve other single videos do not[@4]. The repeat is [[test-log-sizes#is-there-one-rule-for-how-the-videos-start|very likely an effect of YouTube's processing]].

A user whose Discord account has since been deleted [proposed a width of 500](https://discord.com/channels/193619269794267137/193619269794267137/246856741629722624) on November 12, 2016, because 250,000 is a square number. Three observations show that it is right:

- Without the repeat there are 250,000 frames, which is 500 × 500. The nearest alternative, 499 × 501, is 249,999.
- At this width the bar at the left edge is upright. Without the first frame it also starts exactly at the edge of the picture: the first column is lit in 358 of the 359 rows in which the bar is lit, and with the first frame kept, in 7[@3]. A bar at another width would slant, and a wrong starting point would leave a gap.
- The rings are closed and nearly round, about 8 pixels wide and 7 high. At 250 or 1,000 pixels, which also divide 250,000, each shape would appear twice or be cut into two halves.

::image analysis/rapid-page/edge.png | The top left corner of the drawing, 20 pixels wide and 24 high. With all frames (left) a black column stands beside the bar, except in the first row. Without the first frame (right) it is gone

The program below repeats the picture from the video file. It needs Python, numpy, Pillow and ffmpeg, about 0.7 GB of memory and half a minute. It prints that there are 250,001 frames and that frame 0 equals frame 1, and saves the drawing as `rapid.png`. No pixel differs by more than 3 of 255 levels from the drawing above.

<details class="data" markdown="1"><summary>A program that draws the picture from the video</summary>

```python
import glob, subprocess
import numpy as np
from PIL import Image
video = glob.glob("one-offs/second-channel/*RAPID*.webm")[0]
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-fps_mode", "passthrough",
                      "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE).stdout
frames = np.frombuffer(raw, np.uint8).reshape(-1, 2500)
print(len(frames), "frames; frame 0 equals frame 1:", (frames[0] == frames[1]).all())
picture = np.concatenate([np.median(frames[i:i + 5000], axis=1) for i in range(1, len(frames), 5000)])
Image.fromarray(picture.astype(np.uint8).reshape(500, 500)).save("rapid.png")
```

::evidence analysis/rapid-page/picture.py | the same program as a file

</details>

## The slanted background

A search for the row length alone does not give 500. Frames 499 apart are the most alike, at 0.69, where 1 is identical and the middle score of all distances is −0.05[@1]. Frames 500 apart score 0.56[@1]. The reason is the background, whose lines move about one pixel to the left with each row of 500 and are therefore nearly upright in rows of 499:

::composite one-offs/rapid@499 | The frames of RAPID in rows of 499, in which the background is nearly upright and the bar and the rings slant. The width can be changed to 500

The background is nevertheless not shown to be a layer 499 pixels wide, because an upright line of such a layer would move by exactly one pixel a row. The lines of the background move by about 0.976, and in rows of 499 they still lean by 5 pixels over 215 rows:

::image analysis/rapid-page/lean.png | A part of the background, rows 194 to 408. In rows of 499 (top) the lines drift to the right of the orange guides, which were added by this project. Moved back by 0.9765 pixels a row (bottom), they are parallel to the guides

[[test-log-pictures#does-any-other-flat-picture-hold-a-turned-picture|A separate measurement of the directions]] gives 45.7 ± 0.1 degrees between the slanted lines and the level rows; a lean of 0.9765 pixels a row is 45.68[@7]. No lines at right angles to them were found, which a turn would have left.

| Method | Movement to the left for each row |
| --- | --- |
| The place where the lines gather in the fewest columns, in five strips | 0.975 to 0.9775[@5] |
| The background compared with itself 40, 60, 80 and 100 rows lower | 0.975, 0.983, 0.975, 0.98 |
| All frames compared with themselves 40, 80, 100 and 120 rows later, by separate code. At 60 rows, other parts of the drawing outweigh the background | 0.975, 0.975, 0.98, 0.975[@6] |

The community had already straightened the background with a fractional shift. The picture below is on the community wiki, without its maker's name and with the note "pixel-shifted by +0.00233". The unit of that figure is not explained. The bar is left out, and the lines are upright to within the 0.0025 pixels a row that can be measured:

::image RAPID_shift.png | The drawing with its rows shifted by the community, so that the strips of the background stand upright and the bar and the rings slant

The cause of the slant is unknown. The background was not turned as a whole: a turn that leaves 0.0235 pixels a row at a width of 499 would also raise or lower its level edges by about 10 rows over 420 columns, and two of the three edges measured stay within one row. Two explanations remain, both of which predict what is measured. The background may have been slanted by a drawing program, by about 44.3 degrees from the upright, the same direction measured from the other side. Alternatively, it may be a picture read with a row length wrong by one, whose own lines leaned slightly before.

[[test-log-pictures#does-any-other-flat-picture-hold-drawn-letters|A search for drawn letters]] found none 5 pixels high or more at full contrast. Smaller or fainter ones could have been missed. [[words#term-mnat|mnat]], a member of the community, withdrew the letters "YOU L", once seen in the drawing, because they appear only when each dot is thickened.

## The bar at the left <span id="the-bar"></span>

Rows 0 to 22 of the bar are very likely pieces of an uncompressed color picture, whose numbers for red, green and blue stand one after another and are shown as grays. [mnat](https://github.com/MaheshNat/unfavorable-semicircle) published this on December 25, 2026 ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl), `rapid_bar_raw_color_bytes` and `rapid_bar_rows_0_22_line_step_55`)[@8].

In a picture each line resembles the one above it. If the bar shows cuts from a list of numbers, each of its rows must therefore be moved sideways by a fixed amount to fit the row before. This project compared the 23 rows at all moves from −64 to 64 places. The best is 55, with a mean difference of 19.0 of 255 levels; the median of all moves is 46.9[@9]. Rows 0 to 11 and rows 11 to 22 give 55 separately. In 1,000 random orders of the rows, no move does as well[@9]. The moves 52 and 58, three places away, are also good[@9], which is expected if three numbers make one pixel. Within a row a number is most like the one three places later, as in raw numbers for red, green and blue: the mean difference is 9.2 levels, against 12.1 for its neighbor (`bar_rows.py`). In rows 100 to 122 the difference only grows with the distance.

The width of that picture follows only with an assumption. If each row of the bar begins 499 numbers after the row before, as in the drawing with the background upright, a line has 499 − 55 = 444 numbers, or 148 pixels. This was mnat's assumption, and [[test-log-files#how-wide-is-the-small-picture-in-rapids-bar|a test by this project]] supports it: the places where pixels begin allow 499 and exclude 500, the colored areas stand in three columns that fill 148 pixels, and a width of 74 is not supported. A width of 148 is therefore very likely. The subject of the picture is unknown. Of its first 25 lines, 568 of 3,700 pixels (15.4%) are in the video: a white ground with pale areas and a few lines of small colored marks. It [[test-log-files#how-wide-is-the-small-picture-in-rapids-bar|was not found, number for number]], in any picture held here.

::image analysis/small-picture-leads/rapid-bar.png | Rows 0 to 22 of the bar as color pixels, 148 (top) and 74 (bottom) to a line. The order of red and blue and the left edge are not known

Below row 22 the sign is weak. The move of 55 [[test-log-files#were-this-projects-tests-against-mnats-findings-fair|beats 99.8% of random orders]] of rows 22 to 45, as mnat reported, but 10 to 12 other moves do better there, so that it is not singled out[@10]. Rows 46 to 91 [[test-log-files#do-rows-46-to-91-of-rapids-bar-continue-the-color-picture|show no pixels of three numbers]]: numbers three apart are no more alike than their neighbors, while in rows 0 to 22 they are. No step from row to row was found there. What these rows hold is unknown.

::image analysis/woven-and-bar/rapid-rows-46-91.png | The bar in rows 0 to 22 (top) and rows 46 to 91 (bottom), each number one square. The pattern of three stands only in the upper part

## Earlier composites

Tomas F made the first known composites of the video. The files on his site are [dated November 12, 2016](http://tomasf.se/projects/semi/RAPID_composite.png), the day on which the video was posted by UTC. They have rows of 498 and 497 pixels, and show the same two views as the widths 500 and 499 here: his copy of the video lacked about one frame in 250. Of 25 pieces of his picture, 21 were found in the video held here with a [[words#term-match-correlation-or-likeness|likeness]] above 0.8, and the distance between them grows by 1.004 frames for each of his pixels[@11]. One of his rows of 498 therefore covers 500.0 frames[@11], and one of 497 covers 499.0. His picture has 498 × 500 pixels, which is 250,000 less one in 250. Where the frames were lost is unknown.

Lukidot made pictures of the shades as points in space. Because red, green and blue are equal, the points lie [on one line](/3d#one-offs/rapid) and show no shape.

Several ideas about the drawing were published, none of which has been tested. In August 2017 Ryallin [suggested](https://www.reddit.com/r/UnfavorableSemicircle/comments/6rwp2u/) [Conway's Game of Life](https://en.wikipedia.org/wiki/Conway%27s_Game_of_Life), a program in which patterns of cells grow by simple rules. In October 2017 syntaxJedi [found it similar](https://www.reddit.com/r/UnfavorableSemicircle/comments/79tt3g/) to published examples of encrypted images. The community wiki compares it with the top left part of [[golden|GOLDEN]], which also looks like a schematic.

## The sound

The sound ends at 0:51.7[@12], and the remaining 2 hours and 18 minutes are [[soundtracks#silence|silent]][@19]. It has one channel and was [[soundtracks#which-were-once-mp3s|once stored as an MP3]]. It is **overloaded**, that is, recorded so loud that the wave is mostly at full height, up or down: 71% of the samples are above 0.8 of full scale[@12]. Most of the loudness is a rumble between 25 and 78 Hz. The weaker sound above it is best preserved where the rumble passes through zero. Overloading distorts every sound, speech included.

::image analysis/soundtracks-page/end.png | Spectrogram of the sound from 0:42 to 1:02, which stops at 52 seconds

### The handshake at both ends

The first part of the [[handshake|handshake]] is [at the start](/wiki/sound-viewer#one-offs/rapid&t=0&s=1&f=0-4000), with a likeness of 0.68, where unrelated sounds reach at most 0.55. The second part is [at 0:51](/wiki/sound-viewer#one-offs/rapid&t=50.6&s=1.6&f=0-4000), with 0.76[@17] against 0.32. A second program gives 0.63 and 0.66. Risto had seen one half of the "Pisces symbol", a shape in the spectrogram of the handshake, at each place:

<div class="tiles" markdown="1">

::image Rapid_handshake_start.png | The handshake at the start, marked by Risto. The lower half is the same without the green marks

::image Rapid_handshake_end.png | The handshake at the end, marked in the same way

</div>

The handshake is added to another sound. Both are overloaded, so each has only two heights, up and down. If two such sounds are added, the sum is at full height where they agree and at zero where they differ. The wave shows these three heights, and the other sound can therefore be calculated:

::image analysis/rapid-page/layers.png | Eight hundredths of a second from 0:51.41. The white line is RAPID's wave, with its three heights, the green line the handshake, taken from another video, ZUFCHO, and the orange line the other sound, calculated from both by this project
::sound analysis/overloaded-layers/rapid-end-as-in-the-video.mp3 | The last two seconds of RAPID's sound, from 0:49.7, made quieter
::sound analysis/overloaded-layers/rapid-end-handshake-taken-off.mp3 | The same two seconds with the handshake removed by this project

The sum forbids some combinations: at the top height the handshake cannot be down, and at the bottom it cannot be up. At the end of the sound 1.3% of 10,822 samples contradict this[@13], and 39% or more do when the handshake is laid 5 to 50 thousandths of a second wrong. At the start 2.6% of 7,742 contradict it, slightly more than the 2% that the criterion set beforehand allowed[@13]. The sum is therefore proven for the end and very likely for the start. The other sound was not found in 134 other soundtracks. The test log describes [[test-log-soundtracks#are-rapid-fold-harvest-and-dual-overloaded-sounds-laid-over-each-other|how this was tested]].

### The part between them

Listeners take this part for badly distorted speech. ShadowMorphyn reduced the noise and [published the result](https://soundcloud.com/shadowmorphyn/rapid-vocal-isolation/s-mVScv) on [November 12, 2016](https://www.reddit.com/r/UnfavorableSemicircle/comments/5ciul0/), with the remark that it is "still hard to understand." Another listener also has the impression of speech, one word at a time at uneven intervals between irregular pounding, and considers it likely indecipherable. No word has been established.

mnat calls the claim of speech refuted, but the reason given, that 99.3% of the soundtrack is silent, concerns the time after the first 52 seconds and does not decide what these contain. [[test-log-sound#would-speech-in-rapids-first-52-seconds-be-found|Programs for recognizing speech]] return nothing here, but they also get under 1% of the words of known speech damaged in the same way. 

A second test therefore looked for properties that survive the damage, such as a gliding pitch and the change between voiced and unvoiced sounds. [[test-log-sound#does-rapids-sound-have-the-properties-of-speech-that-survive-distortion|Its rule]] found 42 of 44 known pieces of speech and refused 60 of 64 other sounds[@14]. RAPID scored like speech, above all 64 other sounds. In a first round with a milder model of the damage, however, RAPID had been refused, and in both rounds the rule missed the speech in CREM[@14]. The question is open.

::image analysis/rapid-voice/scores.png | Scores of the 108 held-out sounds in round 2, damaged as RAPID is, with speech in blue. RAPID lies among the speech, but the control CREM was missed, and in round 1 RAPID was refused

::sound analysis/voice-hunt/clips/08-RAPID-0m28-cleaned.mp3 | RAPID from 0:28, with the noise reduced by this project

::sound analysis/rapid-voice/rapid-2-gains.mp3 | RAPID from 0:01 to 0:49, with the rumble removed and the loudness of 24 bands corrected

::sound analysis/rapid-voice/known-speech-1-damaged-2-undone-3-original.mp3 | Known speech for comparison, first damaged as RAPID is, then treated in the same way, then undamaged

| Idea | Test | Result |
| --- | --- | --- |
| [[unknown-voice|The usual voice]] | Compared with its 36 letters and digits at normal speed, then at 1/4 to 4 times the speed, forward and backward | [[test-log-sound#are-there-single-words-between-rapids-strokes-and-are-they-the-usual-voices|None found]]. Other people's speech fits better at every speed. Hidden characters were found in 80% of cases or more at equal loudness up to normal speed, and at 3 decibels over the other sound up to twice the speed. Above that the test is weak |
| The [NATO alphabet](https://en.wikipedia.org/wiki/NATO_phonetic_alphabet) (Alfa, Bravo, Charlie), read as in US military [HFGCS](https://en.wikipedia.org/wiki/High_Frequency_Global_Communications_System) radio messages ([sample](https://www.youtube.com/watch?v=Xi6d7F0Z3I0)). ErasablePotato's idea | Two stretches compared with the alphabet and with 400 lists of random words | [[test-log-sound#is-there-speech-that-everyone-missed|No better than most lists]]: 297th and 282nd of 401 |
| [[poem|The poem]], which [[crem|CREM]] very likely reads | The seven lines that CREM leaves out, against the same lines in 100 wrong orders | [[test-log-sound#do-other-videos-read-the-poem|No better]]: 76 of the 100 did as well. No single line or pair of lines passed |

The last two tests are weak. The programs for recognizing speech return almost nothing here, and speech much more distorted than that of [[crem|CREM]], a video in which the poem is read under strong distortion, could be missed. Their results do not show that the ideas are wrong.

The loudness has a rhythm. Between 300 and 5,000 Hz it repeats best after 0.70 to 0.74 seconds[@15], and again after two such steps. The likeness is 0.18 to 0.33, and the same sound cut into quarter seconds and shuffled stays at or below 0.13 in 99 of 100 trials[@15]. Such a rhythm would arise from a list of words read at an even pace, and equally from music, a machine or the strokes described next. It is therefore no evidence of speech.

Beneath it lies an uneven pounding. At least 45 strokes of a tone near 100 Hz, above the rumble, were found in 48 seconds[@16]. Half of the gaps between them lie between 0.71 and 1.33 seconds, and they follow no even grid. The strokes are likely one sound repeated: none of 83 known pieces of speech, damaged in the same way, has as many strokes or strokes as alike, whereas 9 of 14 drums made by this project have both. Between them are 31 events of 0.2 to 0.4 seconds, also at uneven intervals[@16]. [[test-log-sound#are-there-single-words-between-rapids-strokes-and-are-they-the-usual-voices|Dance records give similar events]], so these are no evidence of words.

::image analysis/rapid-words/strokes.png | Strokes in RAPID from 0:01 to 0:49. In the three upper rows the strokes are orange, the events in the sound above them blue, and the gray line shows how well a falling tone fits at each moment, with the limit as a dotted line. The lowest drawing shows the strokes laid over one another, and their average


## Date

The community gives November 11, 2016. The channel's page, archived on November 12 at 23:57 UTC, says "21 hours ago", so the video was posted between about 02:00 and 03:00 UTC on November 12. In the United States it was still the evening of the 11th.

November 11 is Veterans Day there and Remembrance Day in the Commonwealth. The community wiki notes other single videos on special days: [[harvest|HARVEST]] on Canadian Thanksgiving and [[brill-b|BRILL B]] on Valentine's Day. Many dates are special in some country, so that some matches are expected by chance, although their number has not been calculated. The [[answers|2022 answers]] do not mention RAPID.

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **Two layers, December 24, 2026.** This page said that the drawing was likely made in two layers, 499 and 500 pixels wide. The background is not upright at 499 or at any other whole width, so the likeness at 499 does not show a layer of that width.
- **Size, December 24, 2026.** The size was given as probable, with one frame too many. The extra frame is the first, a repeat.
- **Tomas F's composite, December 24, 2026.** This page said that everything slants in it. The bar is upright, because his copy had fewer frames.
- **Rhythm, December 24, 2026.** The bursts were said to come every 0.7 to 0.9 seconds. No measurement was found for this, and the new one gives 0.70 to 0.74.
- **Length.** The community wiki gives 9:43:20, which is the length of HARVEST. The channel's page archived in 2016 gives 2 hours 18 minutes, as here.

</details>
