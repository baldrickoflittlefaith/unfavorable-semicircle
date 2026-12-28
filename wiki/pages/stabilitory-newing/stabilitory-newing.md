---
title: Stabilitory Newing
names: [sn, stabilatory newing, investigation into color data in sn visuals, stabilitory]
tags: [picture from bars, moving picture, game file, found by the community, in the 2022 answers, accounts, computer file as sound]
summary: "A YouTube channel very likely by the creator of Unfavorable Semicircle: 82 videos of white bars that jump up and down. The height of one bar, followed from frame to frame, draws a hidden picture."
date: 2016-09-03
until: 2017-06-01
order: 1
sources: [Stabilitory_newing, Investigation_into_color_data_in_SN_visuals]
was: [sn-colours]
evidence:
  - analysis/shorter-pages/pictures.py | draws the three pictures, raw and averaged
  - analysis/newing-page/bar3.py | draws the hidden picture of each series from the videos
  - analysis/newing-page/again.txt | the main figures, measured a second time straight from the videos
  - analysis/newing-page/same_picture.txt | which bars resemble the third one, in each series
  - analysis/newing-page/draw.py | the drawings on this page
  - analysis/newing-page/draw_more.py | the drawings of ⊕BROTHER's last row and of the shuffled text
  - analysis/sn-bars/filler.txt | tests of whether the filler numbers are random
  - analysis/sn-bars/strip.txt | the marks under the bars
  - stabilitory-newing-composites/brother-all-50-columns.png | BROTHER, all 50 bars as pictures
  - stabilitory-newing-composites/belt-all-50-columns.png | BELT, all 50 bars as pictures
  - stabilitory-newing-composites/rate-all-50-columns.png | RATE, all 50 bars as pictures
  - analysis/sn-bars/pictures/brother-colour-settled-only-large.png | BROTHER in color, only the settled pixels
  - sources/community-wiki/docs/BELT_1_from_raw_data.jpg | BELT 1 as text, opened as a picture, 2017
  - sources/community-wiki/docs/Rate_raw2.jpg | RATE the same way, at another width
  - sources/community-wiki/docs/Gutenberg_from_raw_data.jpg | an ordinary book the same way
  - analysis/turnable/models.py | makes the views that can be turned
---

Stabilitory Newing was a YouTube channel of 2016 and 2017, very likely by the creator of Unfavorable Semicircle, whose main videos were on [[channels|two other channels]]. It posted 82 videos: the series ⊕BROTHER (56) and ⊕BELT (25), and the single video ⊕RATE. All show 50 white bars that keep changing height, with chirping sounds. Each of the three sets holds one hidden picture, which appears when the height of one bar is written down from frame to frame. What the pictures show is unknown.

::video one-offs/rate | The video [[rate|⊕RATE]], which lasts nine minutes and shows a new set of bars in every frame

<span id="certainty"></span>

| Statement | Certainty |
| --- | --- |
| The third bar draws [a picture](#from-one-bar-to-a-picture) of 128 × 128 pixels in ⊕RATE, 100 × 100 in ⊕BROTHER and 365 × 365 in ⊕BELT | Proven. The number of sets of bars is exactly that of the pixels, and heights one row apart are alike |
| [One rule](#where-the-other-23-come-from) produces all 50 bars from 37 numbers, three of which carry a picture | Proven. With the bars in 1,000 random orders, the rule fits fewer than one set in 10,000 |
| These three are the [red, green and blue](#in-colour) of one picture | Very likely. Which is which is assumed |
| The [sounds](#the-sound) of ⊕BELT and ⊕BROTHER are built from short recordings played at different speeds | Proven for the sounds tested |
| Some samples of ⊕BELT and ⊕RATE are [[belt#unreal|the search index of a Blueprint]], a file of the Unreal Engine | Proven. The engine's own name `FindInBlueprintManager` was found in eight videos of ⊕BELT, and again in a separate check, which met its criteria. [Five narrower criteria](#five-criteria) were not met |
| Five of ⊕BELT's soundtracks play the list of contents of one file of that engine | Proven that it is a list of contents. That the file is one of that engine: very likely |
| The channel was [the creator's](#how-we-know-it-is-connected) | Very likely |
| What the pictures show, what the [marks under the bars](#the-strip-under-the-bars) are, and what the name means | Unknown |

## Videos <span id="what-it-posted"></span>

| Title | Posted | Videos | The bars change | Sets of bars | Picture |
| --- | --- | --- | --- | --- | --- |
| [[sn-brother|⊕BROTHER]] 0 to 55 | September 3 to October 9, 2016 | 56 of 3:00 | Once a second | 10,000 | 100 × 100 |
| [[rate|⊕RATE]] | May 17, 2017 | 1 of 9:06 | 30 times a second | 16,384 | 128 × 128 |
| [[belt|⊕BELT]] 0 to 24 | May 17 to June 1, 2017 | 25 of 6:10 | 15 times a second | 133,225 | 365 × 365 |

A **set of bars** is one state of all 50 bars, before they change again, and gives one pixel. In a full ⊕BELT video the bars stop after 5,500 sets, about four seconds before the sound.

The channel was created on August 24, 2016, by the date on [its page](https://www.youtube.com/channel/UCEUj7apDhQq5hh87U8iP4-w/about), and removed on September 15, 2017. All 82 videos survive. The titles begin with ⊕, and those of the main channels with ♐, the sign for Sagittarius. The main channel's [[brother|♐BROTHER]] is a different series.

## From one bar to a picture

A video is 50 pixels wide and 50 high. The upper 38 rows hold the bars, each one pixel wide, of which only the third from the left is needed:

::image analysis/newing-page/one-frame.png | One frame of ⊕RATE, at 2:09, enlarged. The orange was added by this project, and the bar is white in the video

Each height, from 0 to 38, becomes one pixel of a picture, where 0 is black, 38 is white, and the values between are grays.

::image analysis/newing-page/eight-frames.png | The steps from bar to picture. Eight frames, about a quarter of a second, give eight pixels. The lower part shows a piece of the finished picture

The pixels are laid out as in any [[composites|composite]]. In ⊕RATE a row is 128 pixels, or about four seconds.

::image analysis/newing-page/filling.png | The picture drawn by the same bar after more and more of the video. The part still to come is dark blue

The picture is therefore never on the screen. In ⊕BROTHER and ⊕BELT it runs on from each video to the next, in the order of their numbers.

### Procedure

The program below makes the picture of ⊕RATE in a few seconds. It needs Python with numpy, and ffmpeg ([[repeat#requirements|how to install them]]).

1. [[downloading|Download]] the video with `python3 get_files.py files.tsv RATE --archive 2019`. The file wanted is `RATE.webm`.
2. Save the program in the same folder as `bar3.py`, and start it with `python3 bar3.py 128 1 RATE.webm`.
3. It prints `16384 heights; the first ten: 38 38 38 1 38 1 38 38 0 1` and writes the picture as `bar3.pgm`, a plain format that most image programs open.

::data analysis/newing-page/bar3.py | The program `bar3.py`

In the third column of the frame it counts the pixels brighter than 127, on a scale from 0 to 255, among the upper 38. In the command, 128 is the row length, and 1 is the number of frames for which the bars stand still. For ⊕BROTHER these are 100 and 30, and for ⊕BELT 365 and 2, followed by the names of all the videos. The three results equal the pictures on this page in every pixel. The smaller file `RATE.mp4` gives a rougher copy: 45% of its heights differ, most by one or two pixels.

### Evidence that the picture is real <span id="how-we-know-the-picture-is-real"></span>

The alternative explanation is that any moving bar, laid out in rows, seems to make some picture. Three results exclude it.

First, [[composites#finding-the-width|one row length stands out]]. Each height was compared with the one a full row later, on a scale where 1 is identical and 0 unrelated. Of all lengths from 20 to 600, ⊕RATE scores highest at 128, with 0.45, and ⊕BELT at 365, with 0.27. ⊕BROTHER scores 0.22 at 100 and 0.28 at 200, which is two rows [@1]. That two rows match better than one is [[sn-brother#the-picture|unexplained]].

Second, another bar gives static. The second bar, treated in the same way, never scores more than 0.03 at any of these lengths.

::image analysis/newing-page/widths.png | Pictures from ⊕RATE with different bars and row lengths. The upper row shows bar 3 with the right row length, and with one pixel too few, which makes it slant. The lower row shows bar 3 with 110 to a row, and bar 2 with the right length

Third, the bars stop when a square is full. The numbers of sets in the table above are exact squares, of the same row lengths. This is unlikely by chance, because near the size of ⊕BROTHER only one number in 200 is a square, near ⊕RATE one in 256, and near ⊕BELT one in 730. For ⊕BROTHER, whose rows alone would allow 200 as well, the square decides for 100. In the last videos of ⊕BROTHER and ⊕BELT the bars stop early, at 1:40 and 1:22, while the sound goes on.

<details class="data" markdown="1"><summary>Picture: how the last video of ⊕BROTHER fills the last row</summary>

The first 55 videos have 180 sets of bars each and fill 99 rows. ⊕BROTHER 55 needs only 100 more.

::image analysis/newing-page/full.png | The end of ⊕BROTHER 55. The upper part shows frames from the video, as they are. The lower part shows the picture from bar 3, in which the rows already full were darkened and the last row stands under the orange line

</details>

These tests do not show which way up the pictures belong. Rows filled from right to left or from the bottom would score the same, and give them mirrored or upside down.

## The hidden pictures

::image analysis/shorter-pages/newing-rate.png | The picture from ⊕RATE, with one square for each height (left) and with neighboring squares averaged by this project, which removes the grain (right). The names on the arrows describe shapes only, here and below
::image analysis/shorter-pages/newing-brother.png | The picture from ⊕BROTHER, shown in the same way
::image analysis/shorter-pages/newing-belt.png | The picture from ⊕BELT, shown in the same way. It is nearly white

Their subjects have not been recognized. In June 2022 an account that is likely the creator's posted [[answers|answers]] to questions of the community, the people who study these videos. They name a source image for ⊕RATE and for ⊕BELT, but [[answers-tested|neither can be recognized]] in the pictures. The pages of the three series give the details.

### The rule behind the 50 bars <span id="where-the-other-23-come-from"></span>

N25_CT13, the member of the community who found the pictures, listed 27 bars that show them, for all three sets together: 3, 4, 8 to 14 and 19 to 36. The other 23 are bar 1, which is always full, and 22 that look like static.

::image stabilitory-newing-composites/rate-all-50-columns.png | All 50 bars of ⊕RATE, each turned into a picture, ten to a row, with bar 1 at the top left. The black block at the top right of a tile marks those with the picture

This pattern is produced by one rule, which this project found on December 23, 2026 [@2], and mnat published first, a day later. Behind each set of bars stand 37 hidden numbers, called number 2 to number 38 here after their places. Their values run from 0 to 38, like the heights. Every bar after the first is as high as the smallest number in one run of neighbors. Bar 8, for example, shows the smallest of numbers 5 to 8, bar 15 the smallest of 9 to 15, and bar 3 number 3 alone. The run ends at the bar's own number, and begins one after half of it, rounded up. Half of 15 is 7.5, or 8 when rounded up, so the run of bar 15 begins at 9. No number follows 38, so the runs of the last bars stop there.

Only numbers 3, 8 and 19 carry a picture. The other 34 look random, and are called filler here. A low value holds down every bar whose run it is in: number 3 bars 3 and 4, number 8 bars 8 to 14, and number 19 bars 19 to 36. These are the 27 bars.

::image analysis/newing-page/smallest-of.png | Hidden numbers and bars in one frame of ⊕RATE. Number 3 (blue) holds down bars 3 and 4, and number 8 (orange) bars 8 to 14. These two colors are only labels. "11+" means 11 or more, because the bars show only the smallest number of a run and a larger one is not known exactly

The later bars are fainter because more of the other numbers are mixed in. In ⊕RATE and ⊕BELT all 27 resemble the third bar. In ⊕BROTHER, bars 8 to 14 look like static too, and number 8 shows only in a closer measurement.

<details class="data" markdown="1"><summary>How the rule for the bars was tested <span id="fold-tests-of-the-rule-the-27-bars-in-each-series-and-the-nature"></span><span id="fold-how-the-rule-was-tested-the-27-bars-in-each-series-and-what"></span></summary>

Most sets of bars would break the rule. Bar 4, for example, shows the smaller of numbers 3 and 4, so it can never be taller than bar 3. For each set of bars it was tested whether any hidden numbers could give it, which is the case for all 10,000 sets in ⊕BROTHER, all but one of ⊕BELT's 133,225, and 99.2% of ⊕RATE's 16,384. Every miss in ⊕RATE is a bar off by a single pixel, likely from video compression, which blurs the tops of the bars.

Other rules fit less well or explain no more. With the bars in 1,000 random orders, fewer than one set in 10,000 fitted. Runs that begin one number earlier fit fewer than 1% of the sets. If the numbers ended at 37, 95 to 96% would fit. An end at 39 fits as well as 38, because a 39th number with the value 38 would leave no trace in the bars. The number 37 is therefore the smallest that explains them.

To find which bars carry a picture, the pictures of the bars were averaged in small squares and compared with that of bar 3. In parentheses is a control: the highest value reached when the rows of the one picture were shifted up or down against the other.

| Bar | ⊕RATE | ⊕BELT | ⊕BROTHER |
| --- | --- | --- | --- |
| 4 | 0.94 (0.54) | 0.72 (0.30) | 0.61 (0.36) |
| 8 | 0.88 (0.52) | 0.56 (0.24) | 0.16 (0.15) |
| 14 | 0.79 (0.49) | 0.53 (0.24) | −0.13 (0.15) |
| 19 | 0.88 (0.54) | 0.53 (0.23) | 0.87 (0.49) |
| 36 | 0.88 (0.51) | 0.52 (0.21) | 0.86 (0.49) |
| 37, no picture | 0.08 (0.07) | 0.02 (0.03) | −0.09 (0.15) |

In ⊕BROTHER number 8 is likely never below 19, so it seldom holds a bar down. If only the places are counted where bar 8 is higher than 19, the [[words#term-match-correlation-or-likeness|likeness]] is 0.51 (0.32).

::evidence analysis/newing-page/same_picture.txt | the comparison

The other 34 numbers look like random filler. Each takes every value from 1 to 38 about equally often, and has no link to the one before or to the row above [@3]. The bars without a picture are made only of these, apart from the first. A well-encrypted message would look just as random, so one cannot be ruled out, but nothing indicates one. The details are given in [[test-log-colours#what-makes-stabilitory-newings-50-bars|the test]].

</details>

## In color <span id="in-colour"></span>

Numbers 3, 8 and 19 are very likely the red, green and blue of one picture. Every color on a screen is a mix of these three, so a color picture needs three values for each pixel. Exactly three numbers carry a picture, and in ⊕RATE they plainly show the same shapes:

::image analysis/newing-page/three-bars.png | Three bars of ⊕RATE, and the picture composed of them. The black block at the top right and the black shape near the middle are in all four. The colors are this project's reconstruction

Three copies of one gray picture are excluded. Among the 859 pixels of ⊕RATE where number 3 is between 6 and 15, number 8 is certainly higher by 5 or more in 22%, whereas with copies this would be 0%. Three differently processed versions of one gray picture are not excluded, but nothing suggests them.

The assignment of the numbers to the colors is assumed, from the usual order red, green, blue. Most of the color is also estimated, because a smaller filler number in the same run hides the value: all three are certain in 14% of the pixels of ⊕RATE, 4% of ⊕BELT and 2.5% of ⊕BROTHER [@3].

::image analysis/sn-bars/pictures/brother-colour-filled-large.png | ⊕BROTHER in color, as reconstructed. It uses only eight colors, which in a [[sn-brother#a-wedge-that-red-alone-doesnt-show|wedge at the upper right]] pair up differently than elsewhere, for an unknown reason. A separate file shows [the pixels known without estimates from their neighbors](/wiki/file/analysis/sn-bars/pictures/brother-colour-settled-only-large.png)

<details class="data" markdown="1"><summary>How the picture was colored <span id="fold-method-of-filling-the-gaps-belt-in-colour-and-the-colours-in"></span><span id="fold-how-the-gaps-were-filled-belt-in-colour-and-the-colours-in-3"></span></summary>

In the 859 pixels above, number 8 is usually the highest, then 3, then 19. Read as green, red and blue, that is a yellow-green, which is common in photographs. This supports the usual order weakly. For ⊕BROTHER and ⊕BELT the order was taken over from ⊕RATE.

Number 3 is always known. Where number 8 or 19 is hidden, it is known only that it is at least as high as the bars. The rest was estimated from the pixels around them. For ⊕RATE and ⊕BELT the grayest color that fitted was chosen, so ⊕RATE's tint is in the data, but a bright area is only assumed to be near white. In ⊕BROTHER the certain values come in only a few combinations. That settles another 34% of its pixels, and leaves 63% partly estimated. The details are given in [[test-log-colours#stabilitory-newing-filler-colour-and-the-strip|the test]].

::image analysis/sn-bars/pictures/belt-colour-filled-large.png | ⊕BELT in color, as reconstructed. It is mostly near white, and the scattered colors are weak estimates

<span id="in-3d"></span>Some videos of the main channels make [[3d-composites|a 3D shape]] when each color is plotted as a point in space. A test for the same in these pictures found no object, but too few colors are certain to rule one out. The lines and clusters below come mostly from this project's estimates.

::cloud models/newing-colours@-0.62,0.42 | The colors of the three pictures as points in space, enlarged and lightened. The button "Certain" shows only the pixels whose three colors are known, which are 2,285 of 16,384 in ⊕RATE, 5,367 of 133,225 in ⊕BELT and 247 of 10,000 in ⊕BROTHER. There are fewer points than pixels, because many pixels share a color

</details>

## The sound

The videos chirp and buzz like a robot or a data signal.

- **Samples.** The sounds of ⊕BELT and ⊕BROTHER are built from **samples**, short recordings that are played again at other speeds. A sound that is played more slowly becomes lower. ben's fractals, a member of the community, found this, and [[belt#built-from-replayed-samples|measurements confirm it]]: of 20 sounds of ⊕BELT, 9 have a copy at another speed, and of 20 sounds from other series none [@5]. The series are also proven to share samples: one of ⊕BROTHER 32 occurs in five of ⊕BELT's soundtracks, and ⊕BROTHER 13 and 32 [[test-log-files#do-the-other-soundtracks-of-brother-play-the-samples-of-belt-and-rate|play many samples of ⊕BELT and ⊕RATE]].
- **Computer files.** For three quarters of a second, at 4:34, ⊕BELT 20 plays part of a computer file, its numbers used directly as the heights of a sound wave. The part is a list of 141 rows, each with a size and a position, and it is proven that each position plus its size gives the next position. The Unreal Engine, a program for making games, writes such lists with rows of the same length and layout, so it is very likely the source. Another program with the same layout is not excluded. Four more of ⊕BELT's soundtracks play [[belt#unreal|other parts of the list]], very likely of the same file: a Blueprint, a program drawn as boxes and lines, likely saved by version 4.8 to 4.10 of the engine. Many other samples of ⊕BELT and [[rate|⊕RATE]] are [[test-log-files#are-the-other-samples-of-belt-brother-and-rate-computer-files|very likely pieces of computer files]] too. Some of them, in ⊕BELT and ⊕RATE, are proven to be [[test-log-files#what-are-the-sounds-of-belt-and-rate-in-which-every-second-value-is-constant|the search index of a Blueprint]]; five narrower criteria of that test [were not met](#five-criteria).
- **The same notes at two tempos.** The first 3 minutes and 24 seconds of ⊕RATE play [[rate#the-sound|notes of ⊕BROTHER 16]] again, with samples 1.132 times slower and a tempo 1.144 times slower (proven for the first 1:28). Two parts with other beats follow. They very likely [[test-log-soundtracks#are-rates-second-and-third-parts-one-melody-and-do-they-stand-in-another-video|share a phrase of 39 beats]], and they use samples that are also in ⊕BROTHER 16 and 13.
- **Repeats.** The 56 videos of ⊕BROTHER have only 11 soundtracks between them, and the 25 of ⊕BELT have 12. Videos with the same sound have different bars, so the sound does not hold the hidden picture as the bars do.

<details class="data" markdown="1"><summary>Criteria not met by the test of the search index</summary>

<span id="five-criteria"></span>Five narrower criteria of the test of the search index were not met: its rule for text accepted only 2 of 12 samples of text inside programs; it wrongly accepted 2 of 22 samples of landscape heights, where 1 in 20 was allowed; the number before each text followed the length of the text with a correlation of only 0.55 to 0.64, where 0.8 was asked; the usual distance between two texts occurred in 48% of the cases instead of more than half; and the engine's name fitted closely in 280 places instead of 300.

</details>

::sound analysis/sn-samples/belt2-slowed-14-semitones-then-belt2.mp3 | One sample at two speeds, played six times: a sound of ⊕BELT 2, slowed by this project, and then the place in the same video that it matches

## The strip under the bars

Small gray marks at the bottom left change with the bars. Whether they are text is unknown. In ⊕BROTHER, where they are clearest, 6,407 of the 10,000 sets of bars have one line of about ten marks, each two pixels wide. No two of these lines are the same, and they fit none of 793 fonts. The marks look random, and no link to the third bar was found. [[test-log-colours#are-the-marks-under-stabilitory-newings-bars-text|A second test]] found no sign of text either [@4]: marks two or more places apart are unrelated, while those of English text would not be. The marks of ⊕BELT and ⊕RATE are linked with each other, but [[test-log-colours#what-links-the-marks-under-the-bars-of-belt-and-rate|compression very likely makes this link]]: it is strongest inside the blocks of 4 × 4 pixels in which a video is compressed, and the unlinked marks of ⊕BROTHER get the same link when they are compressed like ⊕RATE or ⊕BELT. mnat, [[investigation#mnat|a member of the community who works independently of this project]], [noted](https://github.com/MaheshNat/unfavorable-semicircle) on December 25, 2026, that the compression mixes the bars into the marks. A weak order is not excluded, above all in ⊕RATE. The marks have only about seven shapes, each with a width of its own, and a set that can be seen whole has ten marks, also where they are broken into several lines. [[test-log-colours#are-the-marks-under-brothers-bars-very-small-digits|Drawings of small digits, letters, and 0 and 1]] in 268 typefaces do not give these shapes. A typeface that was not tried is not excluded.

## How the pictures were found

- **June 2022.** The answers mentioned above said "yes, there are Stabilitory Newing composites." No method was given.
- **June 2025.** N25_CT13 posted all three pictures in the community's chat, with the method: [⊕BROTHER](https://github.com/ufscwiki/Unfavorable-Semicircle-Wiki/blob/11faeac78f2c42f5e60aa6acdebf613c1cdb5f5e/docs/SN.brother.png), [⊕BELT](https://github.com/ufscwiki/Unfavorable-Semicircle-Wiki/blob/11faeac78f2c42f5e60aa6acdebf613c1cdb5f5e/docs/SN.belt.webp) and [⊕RATE](https://github.com/ufscwiki/Unfavorable-Semicircle-Wiki/blob/11faeac78f2c42f5e60aa6acdebf613c1cdb5f5e/docs/rate.3.webp).
- **December 2026.** This project measured the bars with its own program. For the third bar, more than 99% of the heights equal N25_CT13's in each series [@6].

The find is [[answers-tested|weak evidence]] in favor of the answers being genuine, because the main channels were known to be full of pictures and a stranger could have guessed it.

::evidence sources/community-wiki/docs/SN.7z | the heights measured by N25_CT13, as data files and plain text

### An earlier attempt with the bars as letters <span id="an-earlier-try-the-bars-as-letters"></span>

In May 2017 two community members, extra and unfavorablist, wrote each frame as a line of 50 letters and opened the text as a picture. It has a regular pattern, which comes from the shape that all frames share and not from the hidden picture.

<details class="data" markdown="1"><summary>How the row length was found earlier, and how it was checked <span id="fold-method-of-extra-and-unfavorablist-the-pattern-and-the-check"></span><span id="fold-their-method-the-pattern-and-the-check-with-shuffled-frames"></span></summary>

On May 18, 2017, the day after ⊕RATE, extra and unfavorablist became the first people known to have measured the bars. They took the heights as 0 to 35, and gave each one of 36 characters, A to Z and 0 to 9 ([the result for ⊕BELT 1](https://pastebin.com/raw/X82VLNA9)). An image editor then showed each character as one dot, whose brightness is the character's number in the computer. An ordinary book treated in the same way gave plain noise.

::image RATE_width_572.png | The picture made by extra and unfavorablist from ⊕RATE as text, opened with 572 characters to a row, which is 11 lines of text. The upright lines are the ends of the lines of text. Further pictures of this kind show [⊕BELT 1](https://github.com/ufscwiki/Unfavorable-Semicircle-Wiki/blob/11faeac78f2c42f5e60aa6acdebf613c1cdb5f5e/docs/BELT_1_from_raw_data.jpg), [⊕RATE at another width](https://github.com/ufscwiki/Unfavorable-Semicircle-Wiki/blob/11faeac78f2c42f5e60aa6acdebf613c1cdb5f5e/docs/Rate_raw2.jpg) and [the book](https://github.com/ufscwiki/Unfavorable-Semicircle-Wiki/blob/11faeac78f2c42f5e60aa6acdebf613c1cdb5f5e/docs/Gutenberg_from_raw_data.jpg)

In every frame the bars are tall on the left and short on the right, and this repeats on every line of the text. As a check, the same text was made with the frames in random order, which destroys any picture. The pattern stays almost as strong: compared with the text 11 lines later, on the scale of 0 to 1 used above, it scores 0.70, against 0.72 in the right order.

::image analysis/newing-page/text-shuffled.png | A small part of such a text of ⊕RATE, made by this project and enlarged. The stripes are the same with the frames in order (top) and in random order (bottom)

extra's [script](https://hastebin.com/ficubivoze.py) runs on a folder of frames, skips duplicates, and works best on videos downloaded in the webm format. They suggested trying all of ⊕BROTHER next.

</details>

## Evidence of the connection <span id="how-we-know-it-is-connected"></span>

The alternative explanation is a stranger's channel that the creator of Unfavorable Semicircle knew and pointed to.

| Evidence | Under the alternative explanation |
| --- | --- |
| The list of 2019. In March 2019 the [[google-plus|Google+ page]] that belonged to the first channel's account posted a list headed "♐REAL", with the addresses of its accounts. This channel is among them | The creator would have claimed a stranger's channel. No reason for that is known |
| The removal. On September 15, 2017, this channel and the main channel were [[reset-strange-yd|removed within minutes of each other]], by the community's report | A stranger would have had to watch and follow at once. Removal of both by YouTube would also fit, but [[reset-strange-yd|the page on that day]] gives reasons against it |
| The post of September 22, 2016. The same Google+ page gave ⊕ and ♐, in code, with a date for each | Expected as well. The date for ⊕ was already past, and public |
| The word "stabilitory". The sound of [[clean|CLEAN]], posted on the [[second-channel|second main channel]] in November 2016, is a text file played as sound, which repeats this word | Expected as well. It shows only that CLEAN's maker knew the name |
| The shared program. ⊕BELT and videos of the main channels, such as [[hull|HULL]] and, very likely, [[holdout#the-file-behind-the-noises|HOLDOUT]], play files of the Unreal Engine or pieces of them | Expected as well. Many people use the program |

The first two carry the conclusion. It is very likely and not proven, because the list is a statement by whoever could log in to that page. A takeover of the page cannot be excluded, though no sign of one was found. The answers of 2022 also call the channel the creator's own, but the account that gave them is trusted mainly because it is on the same list, so this is not independent evidence.

<details class="data" markdown="1"><summary>The post of September 22, 2016, and its interpretation <span id="fold-the-post-of-22-september-2016-and-how-it-is-read"></span> <span id="fold-the-post-of-22-september-2016-and-its-interpretation"></span></summary>

```
&#8853201639#98082016239
```

`&#` and a number is how web pages write a character by its code. 8853 is the code of ⊕ and 9808 that of ♐. The digits after each read as a date, in the order year, day, month. The first is September 3, 2016, when ⊕BROTHER 0 was posted. The second is September 23, the day after the post, when ♐BROTHER began on the main channel. The writer therefore knew the main channel's plans.

::image Maxtendmalform_gplus_post.jpg | The post of September 22, 2016, from the first channel's Google+ page

</details>

## Name <span id="the-name"></span>

"Stabilitory Newing" is an anagram of "initial bytes wrong" and of "login is betray twin". The second was connected with Gemini, the twins, opposite Sagittarius in the zodiac. A name of 17 letters has many anagrams, so either could be chance. The answers explain only the sign ⊕: this channel stood for a message from Earth, and ♐ for one from space.

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **⊕BROTHER's bars 8 to 14.** This page said that all 27 bars show the picture in every series. In ⊕BROTHER these seven look like static, and only a closer measurement finds number 8 in them.
- **The marks under the bars.** This page said that no line of marks in ⊕BROTHER comes twice. That was tested on the 6,407 sets that have a single line, not on all 10,000.
- **The creator.** The first sentence gave the connection as a fact. It is very likely.

</details>
