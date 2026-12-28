---
title: FORM
tags: [one pixel per frame, computer file as sound, disputed author]
family: "Third channel: pictures and shapes"
summary: "The third channel's last posts: three videos around New Year 2020 that make the first strip of an unfinished picture. Their sound is a computer file that holds other pictures, two of them landscapes."
date: 2020-01-01
until: 2020-01-06
count: "3"
held: "all"
group: disputed
state: partly solved
shows: "The first strip of an unfinished picture"
channel: "[[third-channel|Third channel]] (disputed)"
sources: [FORM]
evidence:
  - analysis/mnat-round17/form_dots.txt | the two layers of dots at the right edge
  - analysis/form-game/CHECKS.txt | the tests of the animations, written before they were run
  - analysis/form-game/search/results.txt | the search for the original
  - analysis/form-file/lead_check.py | draws the landscape, and compares its two sizes
  - analysis/form-file/count.txt | how many pictures each animation has
  - analysis/form-file/controls.txt | the ways of storing pictures that were compared
  - analysis/widths-and-delock/form.txt | the width, and how the three videos join
  - analysis/disputed-pages/facts.txt | the count of rows, measured again
  - analysis/mnat-repo/third/CHECKS.txt | the tests of mnat's results, with the marks set beforehand
  - analysis/mnat-repo/third/colours.txt | the constant brightness, and the dots at the right edge
  - analysis/mnat-repo/third/rgba.txt | the single picture in FORM 2's sound
  - analysis/third-channel/widths.txt | which row widths fit the channel's videos
---

FORM is a series of three videos of 1 hour 3 minutes 15 seconds each, the last that the third channel posted. Together their frames make the first rows of a picture that was never finished. Their sound is a computer file played as a recording, and it holds other pictures.

[FORM 0](https://youtu.be/nfXy8nP6CLU) was posted on January 1, 2020, at 02:42 UTC, a year after [[root]], [FORM 1](https://youtu.be/RrS0BtaOddc) on January 3 and [FORM 2](https://youtu.be/Z-tWbT63470) on January 6. They are the channel's only posts after the [[google-plus|list of real accounts]] left it out. All three are still online.

::video one-offs/form-0

## The picture

::image analysis/widths-and-delock/pictures/form-1664.png | Picture reconstructed from FORM 0, 1 and 2, joined at 1,664 pixels to a row

The picture is [[true-sizes|1,664 pixels wide]]. Each video has 113,850 frames, one pixel each, and none is repeated or lost.

1. Each video was tested by itself at 40,001 widths between 1,500 and 1,900. The best were 1,664.02, 1,663.98 and 1,664.02.
2. Joined, the three score 0.36 at 1,664 (1 is identical, 0 is unrelated). The best width more than three pixels away scores 0.19.
3. If the videos follow one another without a gap, FORM 1 must lie 698 pixels further along than FORM 0. It fits best at 700. FORM 2 must lie 1,396 along, and fits best at 1,395.

The three together make 205 full rows and 430 pixels of the next, a smooth band of color. Its intended height is unknown. For a square, 24.3 videos would be needed; mark mcmarkins had reached 24 in the same way.

### Brightness and dots

[mnat](https://github.com/MaheshNat/unfavorable-semicircle) published on December 25, 2026, that most of the picture has one brightness, and that the dots at its right edge form a regular pattern ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl), `yt3_form_continuous_constant_luma_chroma_cycle`). This project measured both with its own program:

- It is proven that only the color changes from column 342 to column 1,613. The brightness, stored as a number from 16 to 235, lies between 80.5 and 83.5 at every one of the 260,760 points.
- The dots are proven to repeat every 8 rows and every 8 columns. Within each video this rule, taken from one half of the rows, foretells in the other half whether a point belongs to a dot in 99.4%, 98.0% and 96.9% of cases. The commonest answer alone is right in 62 to 65%. Many dots in the first 66 rows are black, and below them almost none is.

mnat's title calls the three videos one repeated cycle of 1,664 frames. That number is the width of the picture, and the rows do change: the slanted edge between brown and blue-green moves steadily from column 555 at the top to column 613 at the bottom. The colors of FORM 0 and FORM 1 agree no better than any two neighboring rows do.

::image analysis/mnat-repo/third/form-edge.png | The dots at the right edge, enlarged ten times, in rows 40 to 109 and columns 1,564 to 1,663. The black dots end at row 65
::image analysis/mnat-round17/form-black-dots.png | The upper right corner of FORM 0 and the first rows of FORM 1, as posted (left), and the black dots alone, drawn light by this project (right). Twelve form an unbroken slanting line, and the two lowest rows are complete

A Hidden Waffle joined the three earlier, lining the parts up by hand:

::image Form0+1+2.png | FORM 0, 1 and 2 as joined by A Hidden Waffle

::image FORM_0_-_right_side_detail.png | The dots at the right edge of FORM 0. Their meaning is unknown. They are [[test-log-pictures#what-are-the-dots-at-forms-right-edge|two layers]]: colored dots whose color depends only on the column, and black ones in the first 66 rows, twelve of which form an unbroken slanting line. mnat reports that they are not a complete DotCode, a printed code made of dots. The black pattern is cut off at the upper and right edges, so no such code could be complete

## The sound

### The stretching

The sound was made about 4.2 times longer. Chris noticed that FORM 2 stutters in the same way as a recording of Chris's own voice stretched in Audacity. [[test-log-soundtracks#how-were-neo-form-harvest-limit-and-clean-stretched|Measurement agrees]], for all three videos: there is a join every 5,160 samples in all 24 places tested, eight in each video[@1]. The exact distance is 5,160.000 samples, so [[test-log-soundtracks#which-programs-lay-pieces-of-exactly-these-lengths|the sound was stretched at 44,100 samples a second]], unlike NEO's. [[neo#how-it-was-slowed|NEO's page]] explains the method and why the program is not certain.

::image Time_stretching_1_by_chris.png | Spectrogram of FORM 2 by Chris, with arrows at the repeats

::image Time_stretching_2_by_chris.png | Chris's own voice, stretched, with arrows at the repeats

### The sound before the stretching <span id="what-the-sound-is"></span>

[[test-log-soundtracks#what-were-neo-and-form-before-they-were-stretched|With the stretching undone]], each video holds 14 minutes 57 seconds of sound, and the three are one long sound cut into three. A block of 11 minutes 27 seconds comes twice in a row, so most of FORM 1 repeats FORM 0[@2]. mnat found the slowing, by 4.21 to 4.25 times, and the repeat independently and published both on December 25, 2026 ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl), `form_sound_was_slowed`, `form_1_opens_where_form_0_stops`).

::sound analysis/unstretched/form0-restored-first-minute.mp3 | The first minute of FORM 0 at its original speed. It is loud and harsh

The restored sound was made by following the stretching program. Every 5,160 samples the program starts a new piece, which begins on average 1,219.8 samples further on in the original. The place of each piece was found by comparing it with its neighbors, and the pieces were then laid over each other at those places. [[test-log-soundtracks#what-were-neo-and-form-before-they-were-stretched|The test log]] describes the check. The restored videos can be heard whole at low quality: [FORM 0](/wiki/file/analysis/unstretched/form0-restored-whole-low-quality.mp3), [FORM 1](/wiki/file/analysis/unstretched/form1-restored-whole-low-quality.mp3), [FORM 2](/wiki/file/analysis/unstretched/form2-restored-whole-low-quality.mp3).

The sound is a computer file, played as if it were a recording, since sound programs can open any file in this way. Many files store their data in records of equal size, and played as sound these give tones at exact fractions of 44,100 Hz, the number of sound values played each second. Fifteen of the 16 tones measured do so to within 0.01%[@3], for example 787.50 Hz, which is 44,100 ÷ 56. Ordinary music or speech has no reason to. Season 15 of the original series was [[season-15-files|made from files]] too, but none of its noises matches this one.

mnat proposed that the sound was made from values played at 11,025 a second, because its spectrum is mirrored at that spacing ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl), `form_sound_clocked_at_11025`). The mirror is there in all three videos, but so is one at 5,512.5 Hz, which the published scan of 8 to 14 kHz did not cover. The two are 44,100 ÷ 4 and 44,100 ÷ 8. Records of 4 and 8 bytes, played one byte to a sample, produce both, so a slower rate is not needed to explain them. A slower rate alone does not explain them either: sounds played at a plain 11,025 a second and treated in the same way [[test-log-files#were-this-projects-tests-against-mnats-findings-fair|show no mirror at 5,512.5 Hz]].

The idea is therefore shared with the original videos. Those had been public since 2015, but nobody is known to have found files in their sound before FORM was posted in January 2020. Babokon had [suggested the idea](https://www.reddit.com/r/UnfavorableSemicircle/comments/4i7rgh/) in public in May 2016, and Freezepond asked on Discord in May 2017 whether the sound could be exported as a picture or a program. N25_CT13 drew the first pictures from [[lock#a-picture-in-the-left-channel|LOCK's sound]] in December 2023. An imitator would therefore have had to notice it unannounced, or to arrive at the idea independently. The second is easy to imagine, because opening any file in a sound program is an old trick of noise music and glitch art. This is [[third-channel#files-as-sound|weak evidence for a common maker]].

<details class="data" markdown="1"><summary>Corrections to this page</summary>

On December 25, 2026, the single picture before the animations was added, which had been missing from this page.

On December 24, 2026, a statement was corrected that files as sound "had been public since 2015" and that the shared idea therefore showed nothing. The videos were public, but the method was not known.

</details>

### The pictures in the sound

#### The single picture

A single picture of 512 × 512 points comes before the animations in FORM 2 (size: very likely; subject unknown). mnat published on December 25, 2026, that a stretch of FORM 2 has rows of 2,048 samples ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl), `form_2_power_of_two_raster`). The check by this project gave[@4]:

- From 44.3 to 68.1 seconds of the restored sound, which is 3:07 to 4:48 in the video, 2,048 is the best of 1,101 distances in every piece of four seconds. The [[words#term-match-correlation-or-likeness|likeness]] there is 0.41 to 0.52, and at least 0.14 less at any distance more than eight samples away. In the sound as posted the rows do not show, because the stretching repeats pieces.
- The stretch lasts as long as 512 rows. With 4 bytes for each point, a usual way of storing colors without compression, a row of 2,048 bytes has 512 points.
- A copy at half size should then fill the 5.9 seconds before it. The two resemble each other at 0.20, against 0.04 at most when one is turned over or moved by a quarter. The criterion set beforehand was 0.5, so this part is likely and not proven.

::image analysis/mnat-repo/third/form2-first-picture.png | The picture at full size (right), and the copy of half its size before it, enlarged (left). The four values of each point are averaged. The left edge is not known for certain. The bright broken line lies at the same height in both

::sound analysis/mnat-repo/third/form2-first-picture.mp3 | The same stretch with its smaller copies, at its original speed, 32 seconds. It is loud and harsh

#### The animations

[[test-log-soundtracks#which-file-is-forms-sound-and-what-do-its-pictures-show|FORM 2 also holds moving pictures.]] At least four short animations follow one another in the file, with 34, 46, 47 and 51 pictures. Each is stored at several sizes, smallest first. Video games keep pictures this way, so that a distant object can use a small copy.

The third animation (47 pictures) shows a landscape from a fixed viewpoint. Averaging several pictures weakens the noise and keeps what they share. The result has a dark slope on the left, a bright horizon, and a sky with streaks resembling clouds. The smaller copies occupy a separate stretch of the sound, and averaged by themselves they show the same scene:

::image analysis/form-file/landscape-two-sizes.png | Average of 42 large pictures (top) and of the 42 smaller ones stored before them (bottom), from 44:25 to 57:28 in FORM 2, with the stretching undone. Each dot of the upper one stands for 4 × 4 points of the original picture. The left edge is not known for certain, so the picture may be shifted sideways

The slope and the horizon remain in place while the sky and the lower part change. The end of the animation leads back to its beginning: averages of five pictures have a likeness of 0.78 when adjacent, 0.69 when half the animation apart, and 0.76 for the first and the last.

::image analysis/form-game/set-c.png | The third animation, with five pictures averaged at a time. Light and dark may be reversed

The fourth animation (51 pictures) shows a second landscape, also from a fixed viewpoint, with a light sky above dark ground that rises to the right. The available copies do not show whether it repeats.

::image analysis/form-game/set-d.png | The fourth animation, from its half-size copies, with five pictures averaged at a time

The second animation (46 pictures) shows a round object, which drifts slowly to the right. The rings are what smooth shading looks like when this kind of picture is played as sound. An earlier reading of these pictures as slices through a solid object was wrong.

::image analysis/form-file/round.png | Twelve of the 46 pictures of the second animation, in order

::sound analysis/unstretched/form2-restored-from-7m30-the-pictures.mp3 | The part with the round object, with the stretching undone. It is loud and harsh

The first animation (34 pictures) has pictures of 1,024 × 512 points. Its subject has not been made out.

The colors could not be recovered. In a test picture made by this project and passed through the same processing, red returned with a likeness of 0.97, but green and blue with only 0.26 to 0.36.

#### Possible origin

The file may come from a game that uses Valve's [Source engine](https://en.wikipedia.org/wiki/Source_(game_engine)), such as Half-Life 2 or Garry's Mod. The way the numbers are packed fits a common way of compressing game pictures, called DXT, and the order fits VTF, the picture format of that engine. This is likely and not proven, for three reasons: the file's own label could not be read, a newer format uses the same order, and the original has not been found. [[test-log-soundtracks#what-moves-in-forms-pictures-and-which-game-are-they-from|Public file lists]] on archive.org and GitHub contain about 630,000 entries in this format, many of them duplicates, and none has a fitting size[@5]. Those lists do not cover the Steam Workshop or files packed inside game maps. Finding a game file with animations of 34, 46, 47 and 51 pictures in a row would settle it.
