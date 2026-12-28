---
title: JALVINSACH
family: Pictures
tags: [one pixel per frame, handshake, sound not explained, found by the community, found by this project, in the 2022 answers]
summary: "A video of over two hours whose frames are the pixels of one dark picture, 1,000 × 250. It holds a bent bright streak and the marks from the top of HARVEST, both moved sideways row by row, and a grid that was not moved. The grinding soundtrack is two slowed, overloaded sounds, which have been separated. What the picture shows and what the sounds are is unknown."
date: 2016-07-12
group: second
state: partly solved
shows: "A bent bright streak in random dots, 1,000 × 250"
channel: "[[second-channel|Second channel]]"
length: "2:18:53"
sources: [JALVINSACH, 3D_Composite]
evidence:
  - analysis/jalvinsach-page/v2/claims.tsv | each statement of this page and how it was checked, December 25, 2026
  - analysis/fresh-reader/jalvinsach_rows_by_hand.py | the rows below 44, repeated with the settings given here
  - analysis/fresh-reader/jalvinsach_rows_by_hand.txt | its results
  - analysis/fresh-reader/jalvinsach_sound_by_hand.py | the sound, repeated from the words of this page alone
  - analysis/fresh-reader/jalvinsach_sound_by_hand.txt | its results
  - analysis/jalvinsach-page/CHECKS.txt | what the checks for this page asked, and their results
  - analysis/jalvinsach-whole/put_back2.txt | the amount by which each row was moved
  - analysis/moved-rows/CHECKS.txt | the search for moved rows in other pictures
  - analysis/mnat-repo/files/colours.txt | the first row against 574016
  - analysis/jalvinsach-layers/CHECKS.txt | the marks for the two sounds, and the results
  - analysis/jalvinsach-whole/unseen.txt | the moved rows, tested on dots not used to find them
  - analysis/jalvinsach-whole/coordinator_check.txt | the moved rows, tested on the two borders of the streak
  - analysis/jalvinsach-whole/compare.txt | the comparison with 41 pictures
  - analysis/harvest-marks/jalvinsach_width.txt | the test of the width
  - analysis/dot-maps/band.txt | the stray dots inside the frames, by rows
  - analysis/dot-maps/switch.txt | the frame from which they lie in a band
  - analysis/dot-maps/same574016.txt | the stray dots of the first 900 frames against those of 574016
  - analysis/harvest-marks/coordinator_check.txt | the marks of HARVEST in each row
  - analysis/harvest-marks/lead_check.txt | the share of dots under white marks
  - analysis/harvest-marks/jalvinsach_picture.py | draws the picture
  - analysis/frame-speed/widths.txt | the width test
  - analysis/second-pages/measure.txt | the file, its colors and its sound, measured
  - analysis/second-pages/widths.txt | the search for a row length
  - analysis/true-sizes-page/check.txt | the row lengths of the flat pictures
  - analysis/weaves/weave.txt | the test for woven pictures, which misled at half the width
  - analysis/bring-place/leads.txt | the search around La Grande 4
  - analysis/leaning/CHECKS.txt | the search for JALVINSACH's marks and shades in BROTHER and CLEAN, repeated in the exact layout
  - analysis/woven-halves/pull.txt | the left half (even rows) and the right half (odd rows) in 3D
---
JALVINSACH is a video of 2 hours, 18 minutes and 53 seconds, posted on the [[second-channel|second channel]] on July 12, 2016. It has 250,000 frames, or single images, of 50 × 50 pixels at 30 a second. Each frame shows nearly one plain color. The frames are the pixels of one picture, 1,000 pixels wide and 250 high. This [[composites|composite]] is mostly black, with scattered colored dots, and at first sight resembles noise.

::image analysis/harvest-marks/jalvinsach-1000x250.png | Composite of JALVINSACH, 1,000 frames to a row, with the brightness doubled

Each row of the picture was moved sideways by its own amount, up to about 25 pixels. When the rows are moved back by the amounts that this project estimated, a bent bright streak with a dark band on each side becomes sharp:

::image analysis/jalvinsach-whole/put-back.png | The density of the dots, averaged by this project, without the grid and the marks described below, and drawn twice as high. The upper panel shows the rows as they stand, the lower one each row moved back

::video one-offs/jalvinsach | JALVINSACH ([original link](https://youtu.be/H1YIGZS9Ozs), [mirror](https://www.youtube.com/watch?v=fLgazTpDAW0))

## Summary of results

| Statement | Main evidence | Certainty |
| --- | --- | --- |
| [The frames are one picture of 1,000 × 250](#the-size) | A mask and a grid cross the middle in step | Proven |
| [The marks of HARVEST's top row lie over rows 2 to 44](#the-marks-of-harvest-as-a-mask) | In rows 2 to 29, 4.4% of the dots lie under white marks; chance gives about 53% | Proven |
| [The rows were moved sideways](#the-content-of-the-picture) | The left and right borders of the streak move together, with a correlation of 0.70; pictures with unmoved rows give 0.21 at most | Proven. The amounts are known for rows 2 to 44 and estimated below |
| [A grid of 12 pixels lies over the picture and was not moved](#the-grid) | Its upright lines are straight | Proven |
| [The first row was posted before, as 574016](#the-first-row) | An average difference of about 1 of 255 levels | Proven |
| [The first row was written over the picture's own](#the-first-row) | The grid starts at the corner only if this row is counted | Likely |
| [The soundtrack is two sounds added](#the-sound) | Two playings of the repeated sound have opposite signs at 9 of 18.9 million samples, where one sound with noise would give many | Proven |
| [Both sounds were slowed 51.4 times](#the-handshake) | The handshake fits at 48,000 values a second and not at 44,100 | Very likely |
| Subject of the picture, nature of the two sounds | [Searches without a result](#searches-for-the-subject) | Unknown |

The words of certainty are [[how-this-project-works#degrees-of-certainty|defined on a page of their own]]. Rows and columns are counted from 1. A **dot** is a pixel in which red, green or blue reaches 50 of 255 levels.

## Size of the picture <span id="the-size"></span><span id="two-pictures-in-alternate-rows"></span>

The [[true-sizes|test for repeated frames]] finds none, so that each frame is one pixel. The row length follows from the distance at which the colors resemble each other. After slow changes of brightness are removed, by subtracting from each frame the average of the 101 frames around it, frames 1,000 or 2,000 apart have a [[words#term-match-correlation-or-likeness|likeness]] of 0.11, whereas the distances 500, 999 and 1,001 give −0.003 to −0.006[@1]. The value is low because most dots are random, but no other distance from 100 to 2,099 stands out.

[[test-log-sizes#is-jalvinsach-one-picture-1000-pixels-wide|Two features confirm the width]][@2]. The upright lines of the [grid](#the-grid), 12 columns apart, cross the middle of the picture in step, and the [mask](#the-marks-of-harvest-as-a-mask) is laid anew every 1,000 frames. At 500 pixels to a row the video looks like two pictures woven together row by row, but these are the left and the right half of one.

piecat [drew the picture 1,000 wide](https://www.reddit.com/r/UnfavorableSemicircle/comments/51paik/) on September 8, 2016, and thought that this was the intended size. The composite on the community's page, by Tomas F, is 995 wide and slants, because one frame in 225 is missing from it, at regular distances and 1,110 in all[@3]. It also has red and blue exchanged.

<details class="data" markdown="1"><summary>How the picture looks at a width of 995 and of 1,000 <span id="fold-the-picture-at-995-with-missing-frames-a-smoothed-copy-at-1"></span></summary>

Of each 1,000 pixels about 995.6 are left in the picture by Tomas F, so that no whole number fits.

::image JALVINSACH_composite.png | The composite by Tomas F, 995 × 252. The upright lines of the grid slant to the right

::image analysis/harvest-marks/jalvinsach-smooth.png | The brightness of the dots at 1,000 wide, averaged over 9 × 9 pixels by this project and drawn twice as high. The upright stripes are the grid. The rows are not moved back

::composite one-offs/jalvinsach@1000 | The picture in the viewer, where the width can be changed

</details>

## The marks of HARVEST as a mask

In rows 2 to 44, [[harvest#marks-in-the-top-row|the top row of HARVEST]], which consists of 700 pixels, 370 white and 330 black, is proven to serve as a mask, a pattern laid over a picture that hides the parts beneath it. In JALVINSACH dots occur almost only where that row is black.

Row 2 may serve as an example. HARVEST's row is read from the first 750 frames of that video, without the 50 that [[harvest#from-video-to-picture|repeat the frame before]], and laid over row 2 of JALVINSACH, first in place and then moved by every whole number of pixels from 40 to the left to 40 to the right. In place, 53 of 109 dots lie under white marks. Moved by 18 to the right, 2 of 109 do, and at the next best place, one pixel away, 28[@4]. Row 2 was therefore moved 18 pixels to the right.

::image analysis/jalvinsach-page/v2/row-2.png | The share of dots under white marks in row 2, for each of the 81 places. The circle marks the only place at which nearly all dots stand under black marks

All rows from 2 to 44 were read in this way, and the amounts lie between 20 pixels to the left and 24 to the right. In rows 2 to 28 red, green and blue, read separately, have the same best place in every row. In rows 2 to 29 together 106 of 2,436 dots lie under white marks, or 4.4%. The program `marks_of_harvest.py`, in the box "Check this page" of [[harvest|HARVEST]], finds the move of each row by itself and gives 3.4%, against 43% with the marks shuffled. The marks were moved together with the streak described below. After the 700th mark the pattern begins again. Further down more dots appear under white marks, and below row 44 the pattern can no longer be followed.

::image analysis/jalvinsach-page/moved-rows.png | The rows moved back by means of HARVEST's row. The upper part shows a part of that row, and the same part of JALVINSACH before and after the rows are moved back, with the brightness doubled. The graph below gives the amount for each row, + to the right and − to the left, with blue for amounts read from the marks and orange for those estimated from the picture

The same row stands at the top of [[depth|DEPTH]], which began on June 17, 2016, before JALVINSACH on July 12 and HARVEST on October 10. The three pictures were therefore made with a common piece. The marks were found in no other picture held, and what they mean is [[test-log-colours#what-are-the-marks-in-harvests-first-and-last-rows|not known]].

## The content of the picture

Every row but the first consists of random dots. [[test-log-pictures#what-is-jalvinsachs-picture-made-of|A test]] separated the patterns that determine how dense and how bright they are[@5]:

::image analysis/jalvinsach-whole/layers.png | The parts of JALVINSACH, separated by this project. Panel 1 shows the marks of HARVEST, at the amount of each row. Panel 2 shows the density of the dots, with the rows moved back. Panel 3 shows dim dots in orange and bright dots in blue. Panel 4 shows the places where the upright lines of the grid are visible

### The streak and the moved rows

Once the rows are moved back, the streak runs from column 79 near the top to column 286 near the bottom. It is slightly bent: its middle lies near column 75.1 + 1.258 × *r* − 0.0016 × *r*² in row *r*. To its left nearly all dots are dim, with levels near 100, and to its right most are bright, near 255.

The rows below 44 were moved back by calculation, because the marks are lost there. Starting from rows 2 to 44, whose amounts are known, each row was tried at every place from 25 pixels to the left to 25 to the right, and kept where the rows around it predict its dark, dim and bright pixels best.

<details class="data" markdown="1"><summary>The settings of the calculation, and a repetition with a second program</summary>

- **Pixels.** Each pixel counts as dark (under 50), dim (50 to 177) or bright. The rows and columns of the grid are left out, and so are the places under white marks in rows 2 to 44.
- **Prediction.** For each place the shares of the three kinds are taken from the other rows. A row *d* rows away counts with the weight exp(−*d*²/200), and the shares are smoothed along the row by a bell curve with a standard deviation of 6 pixels. A small constant share is added. The place with the highest sum of logarithms is chosen.
- **Order.** The rows are treated in random order, 40 times over, from random beginnings. Chance is mixed into the choice at first, and withdrawn after about 60% of the rounds. The final amount is the likeliest place, averaged over the last 15 rounds and four beginnings.
- **Tests with known amounts.** In a picture made by this project, 91% of the rows came back to within 4 pixels. For the hidden rows of JALVINSACH the marks were not used, because they would show the amount by themselves.
- **Repetition.** A second program, written from this description, arrives within 4 pixels of the same amount in 95% of 189 rows; the same amounts in random order agree in 29% at most. The calculation can therefore be repeated; whether each amount is right is a separate question.

</details>

Two tests show that these rows were moved as well[@5]:

- **Borders of the streak.** The left and the right border were located in each row from separate dots. If whole rows were moved, both borders deviate together. In rows 45 to 250 their deviations from a slow average have a correlation of 0.70, where 2,000 random orders reach 0.29 at most, and 200 pictures made by this project with unmoved rows 0.21.
- **Unused dots.** Because moving rows until they fit could sharpen a streak by itself, the amounts were found from one half of the pixels and applied to the other. There the streak rises from about 22 to 30 dots per 100 pixels, and the dark bands, counted 35 to 60 columns from its middle, fall from about 3 to 1.

The amount for a single row below 44 is uncertain. In two trials some of the rows 2 to 44, whose amounts are known, were hidden from the method, which brought 55% of 22 hidden rows back to within 4 pixels, and of 17 others 29%, where chance gives 18%. The sharp streak is therefore reliable as a whole, but not each row of it.

<span id="fold-tests-of-the-amounts-and-the-search-for-moved-rows-in-other"></span>The amounts follow no rule that was tested, and [[test-log-pictures#were-rows-moved-in-other-pictures-as-in-jalvinsach|13 common random generators]] did not produce them. A filter that displaces each row at random has this effect, but the program is unknown. In 43 other pictures no moved rows were found; in about half of them the test would have missed them.

### The grid

The upright lines of a square grid of 12 pixels are proven to stand at columns 7, 19, 31 and so on[@3]. In rows 7, 19, 31 and so on more dots are gray or white. Outside the upright lines there are 13.5 such dots a row, where other rows have 0.9 to 3.6. HARVEST's marks hide the grid as well: 4.4 dots per 100 pixels of it lie under white marks, and 40.7 under black. The upright lines are straight although the rows were moved, so the grid was not moved with them. They are visible only in some areas (panel 4 above). piecat [noticed something like a grid](https://www.reddit.com/r/UnfavorableSemicircle/comments/51paik/) in September 2016.

Apart from the picture, each frame of 50 × 50 pixels carries about ten small [[how-it-was-made#what-was-added-or-changed|stray dots]], as in most videos of the channel. Elsewhere they lie anywhere in the frame. In JALVINSACH they do so only on the first 900 frames, the first row described below. From frame 901 to the end [[test-log-dots#do-the-stray-dots-of-the-long-videos-added-up-draw-a-picture-or-a-word|nearly all of them lie in rows 25 to 27]], a band three pixels high in the middle of the frame. The community wiki notes, without a date, that the frames are marked by "horizontal lines of dots that look similar to braille". Added up, the dots fill the band evenly, without letters and without the gaps of a fixed grid of braille signs. The purpose of the band is unknown.

::image analysis/dot-maps/jalvinsach-band.png | Stray dots of JALVINSACH, from left to right: frame 420, all dots of frames 1 to 900 added up, frame 1,001, and all later dots added up

## The first row

The first row is the only one not made of random dots. It has 900 pixels, mostly gray, white, dark blue and violet, followed by black with five white pieces. What it represents is unknown.

::image analysis/jalvinsach-whole/first-row.png | The first row of JALVINSACH in four pieces, enlarged

These 900 pixels are proven to have been posted before. The 773 frames of [[574016#the-picture|574016]], a video on Twitter of June 16, 2016, are the same pixels with 127 left out: number 16 and every seventh after it, [[test-log-sizes#which-program-left-out-one-frame-in-seven-in-574016|as the program ffmpeg, versions 2.8 to 3.4, does]] when it brings 35 frames a second to 30. JALVINSACH followed 26 days later. The colors differ by 0.9 of 255 levels on average[@1]. If 574016 is laid one frame too far along, [[574016#the-picture|the difference is about 30]], and if the gaps are placed one pixel later, it is about 7.

::image analysis/jalvinsach-page/with-574016.png | The first 400 pixels of 574016, with black where a pixel is missing (upper strip of each pair), and of the first row of JALVINSACH (lower strip)

mnat, [[investigation#mnat|a member of the community who works independently of this project]], [published this](https://github.com/MaheshNat/unfavorable-semicircle) on December 25, 2026 (`tw_574016_is_jalvinsach_opening`)[@6]. According to mnat, tomasf had pointed out on July 13, 2016, that the two beginnings look alike.

The row has the right length, since with it the video has exactly 250 rows of 1,000, but its content does not belong to the picture. It is lit over 91% of its length, whereas rows 2 to 29 are lit over 12%, and it does not follow HARVEST's marks[@7].

The row was likely written over the first row of the picture. The alternative explanation is that it was added above. Counted with this row, the lines of the grid stand at 7, 19, 31 both across and down, so that the grid starts at the corner of the picture. Without it they would stand at 6, 18, 30 down and at 7, 19, 31 across. The two could also agree by chance, with odds of 1 in 12, or the grid could have been placed freely, so that [[test-log-pictures#was-jalvinsachs-first-row-written-over-the-picture-or-added-above-it|the conclusion]] is not proven[@3].

<details class="data" markdown="1"><summary>How the first row ends, and what follows without it <span id="fold-the-last-100-pixels-of-the-row-and-the-picture-without-the-f"></span></summary>

The [[test-log-dots#do-the-stray-dots-of-the-long-videos-added-up-draw-a-picture-or-a-word|stray dots inside the frames]] also change after the 900th pixel, from places anywhere in the frame to a band three rows high. The dots of these 900 frames were therefore made with another setting than those of the rest. In 574016 the same colors carry other dots, so that these were drawn anew.

All ten dots among the last 100 pixels are white, whereas in the same columns of rows 2 to 29 only 19 of 216 are, so that they are not a remainder of the picture. [[test-log-pictures#does-the-first-row-of-jalvinsach-belong-to-the-picture|If only the 900 pixels are taken out]], 249.1 rows remain, and everything stands 100 columns further right.

::image analysis/jalvinsach-page/first-rows.png | The top 36 rows as posted, and the same without the first 900 pixels, with each row drawn six pixels high and the brightness doubled except in the first row. In the lower panel the dense group of dots stands 100 columns further right

</details>

## The sound

The soundtrack is a grinding noise in one channel that lasts until 2:18:50. kissingforcompany [sped it up by 42 semitones](https://www.reddit.com/r/UnfavorableSemicircle/comments/4t5snz/), or 11.3 times, on July 16, 2016, and compared it with [[limit|LIMIT]]. The community's page reports other sounds underneath, once the noise is removed.

::sound analysis/jalvinsach-layers/as-in-the-video-10m00.mp3 | The soundtrack from 10:00, made quieter

The noise is proven to be two sounds played at once[@8]. Each was made so loud that its wave has only two heights, +1 and −1, and both were then slowed. Where the two agree, their sum is at full height, and where they differ, it is zero. One sound, called A here, is started at 1:30, 1:01:39 and 2:02:34. The other, B, plays from beginning to end without a repeat. The second start of A follows the first by 3,609.5226 seconds, and the third follows the second by 3,654.7447[@11]. The third playing stops at 2:15:40, before the end of the video.

::image analysis/jalvinsach-page/sound-plan.png | Plan of the soundtrack, and its wave. The marks for the handshake in the plan are drawn wider than they are. The waves below cover a tenth of a second of both sounds, separated by this project, and of the soundtrack, which is their sum

Ten values from 600.112 seconds show how they were separated[@4]. The wave changes only at [[test-log-files#which-soundtracks-play-values-at-a-steady-rate|933.5705 regular moments a second]], so one value is read between each two. The second line is read 3,609.5226 seconds later. Values are given as shares of full height, rounded.

| Sound | Ten values, one after another |
| --- | --- |
| Soundtrack, first playing of A | 0, 0, −1, −1, −1, 0, 0, 0, 0, 0 |
| Soundtrack, second playing of A | 0, 0, 0, 0, 0, +1, +1, +1, +1, +1 |
| A, from whichever line is not 0 | ?, ?, −1, −1, −1, +1, +1, +1, +1, +1 |
| B during the first playing | ?, ?, −1, −1, −1, −1, −1, −1, −1, −1 |
| B during the second playing | ?, ?, +1, +1, +1, +1, +1, +1, +1, +1 |

At the third value the first line is at −1, so that A and B are both −1 there. The second line is 0, so B has become +1 at that later time. At the first two values both lines are 0, and A cannot be read directly. A quarter of the values in two playings are of this kind, and were filled in by estimate. A third playing, held back as a check, agrees with 98.5% to 99.3% of the estimates.

If the soundtrack were a single sound with noise added, the two playings would sometimes contradict each other, +1 against −1. In the half hour from 10:00, both exceed 20,000, about two thirds of full height, at 18.9 million samples. Only 9 of these have opposite signs, and none of the 17.5 million at which both exceed 26,000. When one playing is moved by 1,000 values, about a second, 63% have opposite signs.

::sound analysis/jalvinsach-layers/sound-A-separated-10m00.mp3 | Sound A alone, separated by this project, from 10:00

::sound analysis/jalvinsach-layers/sound-B-separated-10m00.mp3 | Sound B alone, from the same place

### The handshake and the speed <span id="the-handshake"></span>

The [[handshake|handshake]] is a buzz of one second found in 14 videos and series. It stands at both ends of the soundtrack, cut in two: its second part plays from 0:01 to 0:25 and its first part from 2:18:20 to 2:18:45. The cut is at about 0.50 seconds, as in [[dual|DUAL]]. At 19,190 values the side of the wave could be compared with the copy in [[zufcho|ZUFCHO]], and 100.0% agree.

The handshake very likely shows how much the sounds were slowed. If ZUFCHO's copy is read at 48,000 values a second, the likeness is 0.93 at both ends[@8]. At 44,100, the other common rate, it is 0.24 and 0.28. The slowing is therefore 48,000 ÷ 933.5705 = 51.416 times.

mnat [published](https://github.com/MaheshNat/unfavorable-semicircle) the same rate and the same three starts on December 25, 2026 (`jalvinsach_sound_was_stretched`, `jalvinsach_sound_contains_a_loop`), and suspected two sounds[@9]. That work assumes an original of 44,100 values a second, which gives a slowing of 47.24 times.

### The two sounds at their original speed

At their original speed A lasts 67 seconds and B 162. A has steady tones that come and go, and one that slides down from about 960 to 660 Hz. B has a tone that slides from about 400 to 120 Hz. What the sounds are is unknown, and [[test-log-files#do-seven-more-of-mnats-entries-hold|whether they are music]] could not be decided. Neither was found in 567 other soundtracks at the speeds tried. No speech was recognized in them, but the speech program works badly on sound that is so overloaded.

::image analysis/jalvinsach-page/sound-tones.png | Spectrograms of both sounds at their original speed, with time running to the right. The bright falling lines are the sliding tones and their multiples

::sound analysis/jalvinsach-layers/sound-A-separated-unslowed.mp3 | Seconds 20 to 35 of sound A at its original speed, which is harsh

::sound analysis/jalvinsach-layers/sound-B-separated-unslowed.mp3 | Seconds 60 to 75 of sound B at its original speed, which is harsh

The soundtrack was once [[soundtracks#which-were-once-mp3s|stored as an MP3]]. The test log describes [[test-log-soundtracks#what-lies-under-jalvinsachs-grinding-noise|how the sounds were separated, and what was searched for]].

## Searches for the subject <span id="the-2022-answers"></span>

The [[answers|2022 answers]], likely from the creator, say "layered noise/patterns, includes modified Golden Record"[@10]. The Voyager Golden Record is also given there as the source of [[lock|LOCK]]. The layers are confirmed, since the streak, the marks of HARVEST and the grid are separate patterns. The Golden Record was not found, and none of the other sources tried fits.

<details class="data" markdown="1"><summary>The six searches, their results, and what each could have missed</summary>

| Explanation | Result | What could have been missed |
| --- | --- | --- |
| [[test-log-pictures#what-is-jalvinsachs-picture-made-of|A picture held here]], 41 compared | None fits clearly better than unrelated photographs do | Bent copies, small crops, turns other than quarter turns |
| The Golden Record, as LOCK shows it | LOCK's picture, unbent and at sizes from half to twice, scores no higher than unrelated pictures. In a control it was found down to a quarter of its strength | A bent or oddly resized copy, or slowly changing stripes made from it |
| [[test-log-dots#are-the-other-woven-in-pictures-made-from-pictures-we-hold|A second picture woven in]], 39 compared in every quarter turn and flip | None | The same |
| [[test-log-pictures#can-brings-place-be-found-on-a-map-and-does-another-picture-show-the-country-round-la-grande-4|The country around the reservoir La Grande 4]], which [[harvest#the-reservoir|HARVEST]] shows; 300 × 300 km on satellite pictures | One place met one criterion, but came out no more than 6% ahead of others, where 20% was asked | How weak a landscape would have been found was not measured |
| [[test-log-pictures#were-pictures-laid-out-wrongly-in-the-set-that-many-tests-used-and-which-answers-change|Marks or shades shared with BROTHER or CLEAN]] | None. Both pictures had been laid out wrongly in the set used, and the tests repeated in the right layout give the same answer | – |
| [[test-log-dots#are-the-dots-in-golden-harvest-and-jalvinsach-dithering|Dithering]], the drawing of shades with dots, by 20 methods | None fits. The nearest, random dots, differs by 0.243, where pictures made with it by this project differ by 0.07 to 0.10 | Other methods |

</details>

### The cube in 3D

Drawn as points in space, with red, green and blue as the three directions, the colors fall on the corners and edges of a cube, and on the line from black to white through its middle:

::cloud one-offs/jalvinsach

The cube does not show a drawn shape. Each of red, green and blue nearly always has one of three levels, 0, about 100 or 255, and such colors land on the edges of a cube by themselves.

<details class="data" markdown="1"><summary>Whether the colors form an object in 3D <span id="fold-a-test-with-shuffled-colours-the-line-from-black-to-white-an"></span></summary>

When the reds, greens and blues were [[test-log-dots#what-do-the-halves-of-fond-and-jalvinsach-look-like-in-3d|shuffled between the dots]] of the left half, 49% landed on the edges, against 42% before. The dots do not follow any edge in order either.

The line from black to white is explained in part. In the left half 2.8% of the dots lie on it, against 0.9% with shuffled colors. About half of them lie in the grid's rows or in ten upright lines of gray dots.

piecat spoke of "the cubes" in JALVINSACH on Discord on the evening before February 4, 2017, the date of a [model](http://tomasf.se/projects/semi/stl.html?path=JALVINSACH_composite3D.stl) by Tomas F. By February 10 the community's page spoke of "the outline of some cubes." It now shows a plot by N25_CT13, without a date.

</details>

## Date and name

The video was posted on the day of the first [[numbered-second-channel|numbered videos]] and two days before [[max-tend|MAX TEND]]. [[rapid|RAPID]] has one frame more, its first, which is shown twice.

The meaning of the name is unknown. The letters JALVIN appear in the text of [[point#love-and-jalvin|POINT]] when its alphabet is shifted. This is a coincidence, because a random number generator selected the letters.

## Further identification <span id="open-questions"></span>

A source of the picture must have a bent bright line between two dark bands, with darker shades on one side of it. The first row is undamaged and can be compared directly with a candidate. The two sounds would be identified by a recording or file with the same sliding tones. The program that moved the rows and the exact amounts below row 44 are also unknown.

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **Two pictures.** The page described two pictures of 500 pixels in width, woven together row by row. They are the left and right half of one picture.
- **The first row, December 25, 2026.** The page left open whether the row was written over the picture or added above it. The place of the grid makes the first likely.
- **574016 laid wrongly, December 25, 2026.** The page gave a difference of about 30 for gaps placed one pixel later. That figure belongs to the whole of 574016 moved by one frame. For the gaps alone it is about 7.
- **Second start of sound A, December 25, 2026.** It was given as 1:01:40. It is at 1:01:39.8, and times are cut to whole seconds.

</details>
