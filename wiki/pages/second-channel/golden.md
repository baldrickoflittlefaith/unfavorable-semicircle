---
title: GOLDEN
family: Pictures
tags: [one pixel per frame, two pictures in one, text in a picture, computer file as sound, found by the community, found by this project, first published by mnat, in the 2022 answers]
summary: "A picture of 769 × 769 pixels in four panels, with parts of the video DUAL woven into it and a line of tiny text that reads \"THERE IS ALWAYS MORE\". Its sound holds records of Windows event logs, files in which Windows notes what its parts do."
date: 2017-03-18
group: second
state: solved
shows: "Four panels, one with tiny text, 769 × 769"
channel: "[[second-channel|Second channel]]"
length: "5:33:49"
sources: [GOLDEN]
evidence:
  - analysis/undither/CHECKS.txt | the estimates of the original shades: marks, changes and failures
  - analysis/undither/made.txt | the error of the estimate on pictures with known shades
  - analysis/undither/coordinator_check.txt | the main result, by separate code
  - analysis/golden-strip/seam.txt | the panels compared with the strip across its upper edge
  - analysis/golden-strip/coordinator_check.txt | the same by separate code
  - analysis/golden-date/table.txt | the date of the log, in every calculation
  - analysis/golden-source/run.sh
  - analysis/golden-source/lead_check.txt
  - analysis/mnat-repo/pictures/hole.txt | the place without scattered points
  - analysis/golden-page/v2/picture.py | the picture, repeated from the words of this page
  - analysis/golden-page/v2/picture.txt | its results
  - analysis/golden-page/v2/edge.txt | the row in which the strip begins
  - analysis/golden-page/v2/text.txt | the tiny text, repeated
  - analysis/golden-page/v2/sound.txt | the sentence compared as a wave
  - analysis/golden-page/v2/claims.tsv | each main statement and its source
  - analysis/mnat-round4/golden_version.txt | the version number of Windows, by this project's own calculation
  - analysis/golden-page/example.py | the worked example, begun again from the video
  - analysis/golden-page/example.txt | its results
  - analysis/golden-page/chunk.txt | the blocks of the event log
  - analysis/golden-page/average.txt | the example sentence as read at 85 places
  - analysis/golden-page/sound_figures.py | the drawings and clips of the sound
  - analysis/golden-page/facts.txt | the shares of 128 and 255, in the video and in the copy of 2022
  - analysis/fresh-reader/golden_sound_by_hand.py | the example sentence, read again from this page's description
  - analysis/fresh-reader/golden_sound_by_hand.txt | its results, with each setting left out in turn
  - analysis/fresh-reader/golden_harvest_by_hand.txt | the picture and the weave, measured again
  - analysis/golden-page/rectangle.txt
  - analysis/ramps/results/golden-words.txt
  - analysis/dual-lock/check/golden_dual_slides.py
  - analysis/turnable/models.py
  - analysis/second-pages/measure.txt
  - analysis/second-pages/widths.txt
  - analysis/true-sizes-page/check.txt
---
GOLDEN is a video of five and a half hours, posted on March 18, 2017, two weeks after the last video of the series [[moth|MOTH]] and one day before the first of the series [[dual|DUAL]]. Its frames are the pixels of one picture, a [[composites|composite]] 769 pixels wide and 769 high. The picture consists of four panels, whose subjects are unknown, a line of tiny text, and parts of DUAL. The sound is computer data played as if it were a recording, and holds records of [[golden#the-sound|Windows event logs]], files in which the Windows system notes what its parts do.

::composite one-offs/golden@769 | Composite of the video GOLDEN, 769 frames to a row. The slider changes the number of pixels in a row

::video one-offs/golden

The words of certainty are [[how-this-project-works#degrees-of-certainty|defined on a page of their own]].

|Result|Certainty|
|---|---|
|The frames are [one picture](#the-size-769-769) of 769 × 769 pixels|Proven[@23]|
|Three panels and the strip each contain [two interleaved sets of pixels](#two-pictures-woven-together)|Proven[@2][@3]|
|The bottom left panel is a single picture|Very likely|
|The [bottom right panel](#bottom-right) runs on to the last row|Very likely[@5]|
|[Parts of DUAL](#dual-is-scattered-through-it) are in it|Proven[@9][@11]|
|The [tiny text](#the-text) reads "THERE IS ALWAYS MORE"|Proven. In the picture alone, THERE could also be THREE or THEME, and MORE could be NONE; [[dual#the-sentence-in-the-sound|DUAL's sound]] settles these|
|The [original shades](#all-panels-as-estimates) can be estimated from the dots|Likely. A second program confirmed it for the top left panel only|
|The [copy of 2022](#the-2022-version) was not made from this video alone|Proven. That it came from an older file: likely[@13][@21]|
|The [sound](#the-sound) holds a Windows event log|Proven. Two logs: very likely[@16][@24]|
|The [pitch of the sound was raised](#how-it-became-this-sound) by the method of SoundTouch, a program library|Very likely[@19]|
|The subjects of the panels|Unknown|

## The picture

::image analysis/golden-page/v2/fig-parts.png | The parts of the picture, darkened and marked by this project. The bottom right panel and the strip overlap

### The size: 769 × 769

Each frame of 50 × 50 pixels has one color, apart from stray dots, and its average color is used. Rows and columns are counted from 0.

ShadowMorphyn [counted 591,360 frames](https://discord.com/channels/193619269794267137/193619269794267137/292870034483707906) on March 19, 2017, and a user whose Discord account has since been deleted [answered with the width 769](https://discord.com/channels/193619269794267137/193619269794267137/292872765692968960) minutes later. The size follows from the number of frames, 591,361, which is exactly 769 squared[@23]; of numbers of this size only one in 1,500 is a square. DUAL has the same number of pixels. The width is confirmed [[composites#finding-the-width|by the rows]]. The brightnesses of frames 769 apart have a [[words#term-match-correlation-or-likeness|likeness]] of 0.17, where 1 is identical[@1]. This is the highest value at any distance from 300 to 1,100, and the middle value is 0.01 [@1]. Only 370 frames are exact copies of the one before, at uneven gaps, so [[true-sizes|every frame is a pixel]].

### Two pictures woven together

The pixels in odd rows and odd columns, one in four, have a mixture of colors of their own. They are called the **second picture** here, and the other three in four the **first picture**. On March 19, 2017, yam00 [had proposed](https://discord.com/channels/193619269794267137/193619269794267137/293071121715298325) that parts of GOLDEN might be four "interlaced" images.

::image analysis/golden-page/fig-weave.png | Diagram of the first eight rows and columns, showing how the two pictures are woven together, drawn by this project

|Part|Rows and columns|Difference between the two|Content|
|---|---|---|---|
|Top left|Rows 0 to 375, columns 0 to 383|Yes, proven|The second is the first without most half-strength colors|
|Top right|Rows 0 to 375, columns 385 to 768|Yes, proven|Both have three streaks. The second also has stripes made from DUAL|
|Bottom left|Rows 385 to 673, columns 0 to 383|No, very likely|One picture|
|Bottom right|Rows 385 to 768, columns 385 to 768|Yes, proven for the colors|To row 559, the second is the first without most half-strength colors. From row 560 they are nearly the same|
|Strip|Rows 676 to 768, all columns|Yes, proven|The first has dots made from DUAL. The second has fewer dark dots, perhaps from DUAL|

A color is three numbers from 0 to 255, for red, green and blue. Two values matter below, 128 (half strength) and 255 (full strength), and the shares given count pixels in which at least one of the three numbers has the value. They come from the [copy posted in 2022](#the-2022-version), whose values are exact [@2]; the video gives [the same differences](#repeating-the-work) [@3].

One picture changed through a fine mask would look the same as two woven together, and neither is shown to be likelier. [[composites#woven-pictures|HARVEST in part and FOND]] also hold two alternating pictures.

## The panels

Of [[test-log-dots#are-the-other-woven-in-pictures-made-from-pictures-we-hold|39 pictures]] compared with the panels, only DUAL was found in them. Bent or resized copies could have been missed.

### Top left

Bands of parallel white lines with angled corners lie on colored dots, a little like a circuit diagram or the picture of [[rapid|RAPID]].

::image analysis/golden-page/fig-top-left.png | The two pictures of the top left panel. Dark dots, such as those in teal at the left, are fewer in the second

The second picture is the first without most of its half-strength colors. The value 128, half strength, occurs in 5.8% of the first picture's pixels and in 0.9% of the second's, whereas 255, full strength, occurs in 16.7% and 16.4%. Of 256 rules tested, [[test-log-pictures#what-rule-turns-one-woven-picture-into-the-other|"128 becomes 0, everything else stays"]] fits best. A second picture drawn anew with fewer strengths of color is excluded, because it would have more values of 255. The removal of everything below a certain brightness is excluded too, because it would have taken other grays.

The thin lines run at 45 and 135 degrees, as in [[brother#band|BROTHER]], and the community wiki suggested that the panel could be folded back into place like BROTHER. [[test-log-pictures#does-any-other-flat-picture-hold-a-turned-picture|The test for turned pictures]] required the two directions in shapes of 8 pixels and more as well, and did not find them there. A drawing made with slanted lines would also look the same as a turned one.

::image analysis/turned/golden-top-left-turned-45-soft.png | The first picture of the top left panel, turned by 45 degrees and softened by this project. Which side was the upper one is unknown, and no object has been recognized in the panel

### Top right

Three streaks lie on black, and [a line of text](#the-text) stands at the foot.

::image analysis/golden-page/fig-top-right.png | The two pictures of the top right panel. Both contain the three streaks, and only the second contains the stripes

The streaks are redder in the second picture. The stripes and a dim rectangle in the corner [come from DUAL](#dual-is-scattered-through-it).

Ryallin saw [comets](https://www.reddit.com/r/UnfavorableSemicircle/comments/6rwp2u/) in the streaks on August 6, 2017 [@4], and the [2022 answers](#the-2022-version) describe them in the same way. This was not tested.

### Bottom left

Soft curved patches, white with red and blue-green edges, lie on black.

::image analysis/golden-page/fig-bottom-left.png | The two pictures of the bottom left panel. The two sets of pixels do not differ, except in a few brown dots, which are [[golden#scattered-points|points of DUAL]]

In both sets 11% of the pixels are lit. The dots have eight pure colors and stand at random. This is [[test-log-dots#are-the-dots-in-golden-harvest-and-jalvinsach-dithering|dithering]], a way of drawing shades with dots, in which a brighter original gives more dots. Of 20 methods of dithering, the others fit less well. The program that placed the dots is unknown, and two copies of one picture, woven together, are not excluded.

### Bottom right

Lines of pale green and yellow dots cross dark red areas.

::image analysis/golden-page/fig-bottom-right.png | The two pictures of the bottom right panel, down to row 673. In the second, dark red is missing down to a straight edge

Down to row 559 the second picture is again the first without most of its half-strength colors: 128 occurs in 10.4% of the first picture's pixels and in 0.8% of the second's[@2]. From row 560 to 673 the two are nearly the same, with shares of 8.6% and 7.4%.

::image analysis/golden-page/fig-step.png | Single pixels of the bottom right panel, rows 536 to 583 and columns 386 to 425, with all pixels (left) and those of the second picture only (right). The white line is the edge at row 560. In the second picture, dark red (128, 0, 0) occurs only below it, and pale green (128, 255, 128) appears as pure green

The panel [[test-log-dots#what-are-the-white-streaks-in-goldens-bottom-strip-made-from|very likely runs on through the strip]] to the last row, because its lines cross the strip's upper edge. The bright dots in the 8 rows above and below the edge have a likeness of 0.58, whereas the middle value inside the panel is 0.50, and none of 341 sideways shifts does as well [@5]. The panel is then a square of 384 × 384 pixels, and two such squares with one line between them make 769.

::image analysis/golden-strip/fig-bottom-right-whole.png | The bright dots of the bottom right panel down to the last row, enlarged three times, with nothing filled in. The white ticks mark where the strip begins

One reader compared this panel with a map of Europe. According to two tests, a plain map of Europe that fills the panel, flat or [[test-log-pictures#is-goldens-bottom-right-panel-europe-seen-at-a-slant|seen at a slant]], is very unlikely. [[test-log-pictures#is-goldens-bottom-right-panel-a-map|Compared with the coasts of the world]], the red areas reach a likeness of 0.84 with western Europe, but one in 18 comparable places fits as well[@6]. Ten true maps drawn as dots by this project reach 0.92 to 0.99 [@6]. A loose drawing, or a map in a part of the panel only, remains possible. The 93 rows inside the strip were not compared.

<details class="data" markdown="1"><summary>Where the rule for the two pictures does not hold <span id="fold-limits-of-the-rule-for-the-two-pictures-pale-colours-and-the"></span></summary>

The edge at row 560 concerns dark red. Pale green mostly loses its 128 down to row 641, and pale yellow keeps it in rows 386 to 417. If the second picture is laid 16 pixels away from its place, it fits the first almost as well, so the rule is shown for the mixture of colors and not for each dot. Because this panel has few grays, a removal of everything below a certain brightness is not excluded here.

In the top left panel, the remaining values of 128 lie mostly in the left quarter.

</details>

<details class="data" markdown="1"><summary>Whether the panel shows a map <span id="fold-the-comparisons-with-maps-and-the-panel-estimated-from-its-d"></span></summary>

::image analysis/undither/bottom-right-without-hatching.png | The upper 289 rows of the bottom right panel, down to row 673, estimated from its dots as described [below](#all-panels-as-estimates), and brightened by this project. In the strip below it only the bright dots could be used, because the panel's dark red cannot be told from DUAL's

The best place for the panel is western Europe, 1,830 km wide, turned by 18 degrees and slightly bent. The black areas then lie roughly on the Bay of Biscay, the Channel, the north-west Mediterranean and part of the Adriatic. The comparable places lie on real or invented worlds, and the criterion set before the test was one in 20. The four longest lines are not single arcs, as simple flight paths would be, and they do not follow coasts, borders or rivers. Slanted views of regions other than Europe were not tested.

::image analysis/golden-map/golden-map.png | Comparison of the panel with maps, in which coast and land are blue. The upper row shows the panel with its dots brightened (left) and the shapes found in it without a map (right). The lower row shows its best place in Europe (left) and the best place in the world without bending, in southern Mexico (right). Neither passed the test. Map data: Natural Earth

A map in a game is often seen at an angle. With any tilt up to 70 degrees allowed, the best view of Europe is nevertheless flat. Its likeness is 0.80 without bending, and 14 of 230 other places fit as well, whereas ten true slanted maps reach at least 0.95.

::image analysis/golden-map/tilt-coast.png | The panel with the coast of Europe, in blue, in the best slanted view found, which is almost flat. Map data: Natural Earth

::image analysis/golden-map/tilt-scores.png | Results of the comparisons with slanted maps. Each dot is one comparison, and a better fit lies further to the right and higher. The panel's fit to Europe (red) lies among its fits to 230 other places, far from ten true slanted maps (green). A separate file has [all four drawings](/wiki/file/analysis/golden-map/golden-map-tilt.png), with one of the true maps

The question would be settled by a source picture: a map or a game screen with the same straight-topped dark box, dark wedge and fan of pale lines.

</details>

### The strip along the bottom

Dark dots in rows of one color cover the strip, with bright dots between them. A violet line in row 674 closes the bottom left panel, and slanted white bands follow. On the right the lines of the bottom right panel continue.

::image analysis/golden-strip/fig-panels-run-on.png | The bright dots of rows 500 to 768, enlarged by this project. On the right the lines cross the edge of the strip, whereas on the left the picture changes there

The dark dots are [made from DUAL](#dual-in-the-strip). The white bands are proven to [[test-log-pictures#were-rows-moved-in-other-pictures-as-in-jalvinsach|alternate by rows]]. The density of white dots in the even rows has a likeness of 0.12 with that in the odd rows, whereas rows of the same kind reach 0.90 and 0.82.

::image analysis/moved-rows/strip-even-odd.png | The left part of the strip as it is (top), its even rows only (middle) and its odd rows only (bottom). The white bands stand at different places in the even and the odd rows

The two versions are not one picture moved sideways, since such rules score 0.60 to 0.83, where 0.77 in both directions was required. [[test-log-dots#what-are-the-white-streaks-in-goldens-bottom-strip-made-from|No source was found]] for the bands, and the reason for the two versions is unknown.

<details class="data" markdown="1"><summary>The measurements at the edge and in the white bands</summary>

The violet line stands in row 674, in the left half only, and the dots from DUAL begin in row 676.
The [[test-log-dots#what-are-the-white-streaks-in-goldens-bottom-strip-made-from|first program]] compared the 6 to 12 rows on each side of the edge. In the right half they have a likeness of 0.57 to 0.70, which beats 92 to 96% of sideways shifts, where 99% had been required. In the left half the likeness is 0.03 or less, against 0.80 to 0.88 inside the panel. The white bands turn colored from about column 300.
For the two versions of the bands, rows of the same kind were compared as the 1st, 5th and 9th against the 3rd, 7th and 11th. The bands lie 70 to 72 columns apart, and those of the odd rows about 23 columns further left.

</details>

### All panels as estimates

If neighboring dots are averaged over an area whose shape is chosen at each place, the result [[test-log-dots#can-goldens-dots-be-turned-back-into-smooth-pictures-better-than-by-averaging|predicts dots that were withheld slightly better than any plain average tested]]. On test pictures as bright as the bottom left panel, the error is 4 to 11 of 255 levels. In the two upper panels the estimate shows the density of dots, not proven shades of an original.

::image analysis/undither/golden-together-brightened.png | All parts of GOLDEN, estimated from their dots and brightened by this project. Fine hatching may come from the order of the dots. In the strip at the lower left, even and odd rows are two separate estimates

<details class="data" markdown="1"><summary>How reliable the estimates of the panels are <span id="fold-the-bottom-left-panel-beside-its-estimate-and-the-limits-of"></span></summary>

::image analysis/undither/bottom-left-beside.png | The bottom left panel as sent (left) and this project's estimate of its original shades (right)

A simpler, second program confirmed the gain for the top left panel, but not for the bottom left one. The bottom left panel is nowhere bright enough to have lost its white over an area of 81 pixels, but differences between its darkest shades may be lost. Of 20 methods of dithering tried, none clearly fits the other panels.

</details>

## The text

At the foot of the top right panel stands a line of [[hidden-text|small marks]]. In the video they are only the outlines of letters three pixels high; in the copy posted in 2022 the letters are filled in. Iaiz read the words on June 2, 2022: "[i think the text says 'there is always more'](https://discord.com/channels/193619269794267137/193619269794267137/982009138538233926) and repeats that, but its a bit hard to tell." They were [confirmed](https://discord.com/channels/193619269794267137/193619269794267137/982047881794031707) on the same evening. The Discord user && read that copy as "THERE IS ALWAYS MORE THERE IS ALWAYS MORE..." FesterCluck [wrote in 2024](https://www.reddit.com/r/UnfavorableSemicircle/comments/1bu7xnv/) of having found the sentence earlier with another user [@7], but the sources held here contain no record of it from before 2022.

::image analysis/golden-page/fig-text.png | Part of the text, rows 360 to 370, in the video (top) and in the version of 2022 (bottom), both made 2.5 times brighter. The text is green, and the red and yellow pixels belong to the stripes

The marks in the video fit the phrase. Drawn 4 pixels high in the typeface Verdana and outlined, it [[test-log-pictures#are-the-tiny-texts-of-golden-and-harvest-drawn-in-verdana|agrees with them at 0.921]][@8], where 1 is identical. The best of 1,200 other phrases reaches 0.571, and the phrase in the next best typeface 0.562 [@8]. The way of drawing was settled on [[harvest#the-sentence-about-art|HARVEST]], whose sentence is known.

Some letters leave equal marks: THREE and THEME have the same outlines as THERE, and NONE the same as MORE. The words left open are settled by DUAL, whose [[dual#the-sentence-in-the-sound|sound]] spells "THERE IS ALWAYS MORE", as [[words#term-mnat|mnat]], a member of the community, published on December 24, 2026. The [[answers|answers]] of June 2022, likely from the creator, also state the words. This is weaker evidence, since somebody could have read the outlines.

::image analysis/tiny-typeface/tiny-typeface.png | The lines of GOLDEN and HARVEST, each shown as it is in the video (brightened by this project), drawn in Verdana, and drawn in the second-best typeface. For GOLDEN the figure shows rows 363 to 369 and two rounds of the line, in which red pixels belong to the stripes; for HARVEST, rows 290 to 298 and columns 379 to 480

The phrase repeats every 51 columns, without a space after MORE, from column 388 to the edge of the picture, 7.5 times.

<details class="data" markdown="1"><summary>How the line of text was read by others, and how the reading was tested <span id="fold-the-marks-as-the-community-enlarged-them-tests-on-the-copy-o"></span></summary>

Drawn at the size of the marks of the 2022 copy, the phrase fits better than 492 of 500 others with the same word lengths. Of 180 phrases with one word exchanged, 42 fit better, such as "THERE IS ALWAYS NINE". When English words of similar length were ranked by their likeness to those marks, THERE came 3rd of 10,122, IS 1st of 149, ALWAYS 1st of 13,515 and MORE 13th of 6,187. The places of the gaps between words were set by someone who knew the reading, which favors it.

Before the way of drawing was settled on HARVEST, [[test-log-pictures#do-goldens-marks-alone-show-the-words-there-is-always-more|two attempts with other ways]] had failed.

An older test drew the phrase large and stretched it to the length of the line. It gave 0.222 to 0.233, and 135 to 137 of 150 other sentences fitted the outlines better. That method was too coarse for letters three pixels high.

::image analysis/ramps/golden-text-pattern-and-drawn-phrase.png | The marks of the 2022 copy, enlarged in three ways (top), and the phrase drawn large for the older test (bottom)
::image GOLDEN_text.png | The line in the community's composite, by ShadowMorphyn
::image golden_text_oldthought.png | The line in the 2022 version, by &&
::image GOLDEN_there_is_always_more.png | The proposed reading, written below the line
::image golden_text_interpolation.png | The line smoothed by alexanderpanos
::image golden_text_xor.png | XOR analysis of the line by &&

</details>

## DUAL inside GOLDEN <span id="dual-is-scattered-through-it"></span>

DUAL's ten videos, joined, show each color for two frames. Taken once each and laid out in rows of 769, these colors fill a picture of GOLDEN's size, and four kinds of its pixels are in GOLDEN:

|Kind|Place in GOLDEN|Change|Evidence|
|---|---|---|---|
|[Scattered points](#scattered-points)|All five parts|None, same row and column|345 points in 218 rows; 31 rows at most in 3,000 other positions [@9]|
|[Stripes](#the-stripes-in-the-top-right)|Second picture of the top right, rows 175 to 375|Flipped left for right, four colors|A rule gives 95% of the colors; 74% with DUAL moved by one row [@10]|
|[Rectangle](#the-rectangle-in-the-top-right)|Top right corner|None, but moved|Best of 3.7 million placings|
|[Strip](#dual-in-the-strip)|Rows 676 to 768|Four colors|90% of the colors predicted; 58% at most with DUAL moved by one to four rows [@12]|

The stripes and the strip keep only a few of DUAL's colors, so DUAL cannot have been made from them. DUAL, or a source of both, therefore existed before GOLDEN was posted. The scattered points come from [[test-log-dots#do-goldens-scattered-points-come-from-all-ten-videos-of-dual|DUAL 1 to 9 by two counts, and from DUAL 0 by one]], so practically the whole list existed by then.

The [[answers|answers]] of June 2022 had already stated that parts of DUAL are in GOLDEN. [[words#term-mnat|mnat]], a member of the community who works independently of this project, was the first to publish evidence that the two videos share pixels, on December 24, 2026. This project had found it by December 23.

### Scattered points

A point is a colored pixel over 40 steps from both its neighbors in the row, and at most 6 from DUAL's pixel at the same place.

::image analysis/speckle/golden-points.png | GOLDEN, darkened by this project, with each of the 345 pixels enlarged to a round dot in DUAL's color

No such points stand in the place from which [the rectangle](#the-rectangle-in-the-top-right) was taken. In rows 19 to 121 and columns 489 to 614 none of the 546 points of a second count lies, where 12 would be expected. The rectangle was therefore very likely moved out of DUAL first, and the points were taken from what was left. mnat [published](https://github.com/MaheshNat/unfavorable-semicircle) the move on December 24, 2026, and the order on [December 25](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl "Entry yt2_golden_2x2_sublattice_speckle_hole_and_layers"), and this project confirmed both.

<details class="data" markdown="1"><summary>How the points from DUAL were counted and tested <span id="fold-other-counts-of-the-points-the-test-of-the-empty-place-and-o"></span></summary>

The three counts of the points differ in their criteria. The first, 345, uses the public video and the criterion stated above. It fixes the row exactly but the column only to within a few places, because DUAL changes little from one column to the next. The second, 546, uses the copy of 2022 and leaves out 4 of 550 points that do not lie on odd rows and odd columns. The third, 571, took only colors that GOLDEN has at most five times. Its points lie in all five parts, and 560 of them are in the second picture; the other 11 are as many as chance would give.

Points stand close to all four sides of the empty place. Of 6,804 other placings of an area of this size, 12 are empty.
[[test-log-pictures#do-other-pictures-share-scattered-pixels-and-what-is-the-grain|Among 23 pictures and 21 more videos]], no other pair shares points.

</details>

### The stripes in the top right

GOLDEN's pixel in row r and column c comes from DUAL's pixel in row r and column 1152 − c. DUAL's green value [[test-log-dots#how-were-duals-rows-turned-into-goldens-stripes|sets the brightness]]: black below 160, dark from 160, bright from 224.

::image analysis/golden-stripes/fig-golden-stripes-rule.png | The stripes of GOLDEN (left), DUAL flipped (center), and the stripes that the rule makes from DUAL (right)

<details class="data" markdown="1"><summary>How the rule was checked <span id="fold-controls-pixels-that-break-the-rule-and-the-colours"></span></summary>

The stripes lie in odd rows 175 to 375 and in odd columns. The four colors are dark red (128, 0, 0), olive (95, 96, 32), bright red (255, 1, 1) and orange (192, 127, 64). If DUAL's blue plus half the difference of green and red is 160 or more, the color is olive when dark and orange when bright, and otherwise red. Without the flip the rule is right for 80%, and with DUAL moved by more than one row for 40% at most. The rule was found by inspection; fitted on half the rows, it gives 94 to 97% on the others.

About one stripe pixel in seven is black where the rule requires a lit one, and no pattern was found in these. The four colors are round numbers when written as hue, saturation and lightness, as in the color chooser of a paint program; the program is unknown.

</details>

### The rectangle in the top right <span id="fold-the-test-of-the-rectangle"></span>

In the first picture, a dim rectangle fills the pixels in even rows 0 to 102 and odd columns 643 to 767. It is [[test-log-dots#is-the-rectangle-in-goldens-top-right-panel-a-piece-of-dual|a piece of DUAL]] in its own colors, not flipped, from 19 rows lower and 154 columns further left[@11]. This is the best of 3.7 million placings for the upper half of the rectangle. The lower half, which was not used for the choice, then agrees everywhere to within 6 of the 255 steps of color [@11].

::image analysis/golden-page/fig-rectangle.png | The pixels of the rectangle in GOLDEN, closed up (left), and the piece of DUAL (right)

### DUAL in the strip

In the first picture of the strip about four places in ten are lit, and DUAL's pixel at the same place decides whether the color is dark red, purple, gray or olive. [[test-log-dots#are-the-other-woven-in-pictures-made-from-pictures-we-hold|To test this]], the color of each dot was predicted from the five dots of other rows at whose places DUAL has the most similar color.

::image analysis/golden-page/fig-strip.png | The right half of the strip, from top to bottom as it is, with its gaps filled with the color of the nearest dot, in DUAL, and as predicted from DUAL. The predicted colors resemble those with the gaps filled

## The 2022 version <span id="the-2022-answers"></span>

In June 2022 @unfavorablesem posted a copy of the picture with the word "_OLDTHOUGHT", among [[june-2022|tweets]] that linked to the [Voyager Golden Record](https://en.wikipedia.org/wiki/Voyager_Golden_Record).

::image june_22_GOLDEN_version.png | The picture of GOLDEN as posted in June 2022: four panels and a strip below them

It differs from the video by more than 16 of 255 steps at 994 pixels only, all in the text, which anybody could have added [@13]. In the rectangle, however, its colors are 0.43 levels from DUAL's video, and those of GOLDEN's own video 1.47 [@21]. The copy was therefore [[june-2022#golden-colours-from-dual|not made from this video alone]], and likely came from [[had-the-originals|an older file]].

A week later the account's [[answers|answers]] stated that parts of DUAL are "speckled across whole image & partial in top right corner." Both statements are true, and [[test-log-letters#which-true-claims-of-2022-were-already-public|no earlier description]] of either was found.

<details class="data" markdown="1"><summary>What else the answers of 2022 say about GOLDEN <span id="fold-the-other-statements-on-golden-and-an-earlier-comparison-wit"></span></summary>

The answers also describe several "separate ideas in one image," with "layered noise/patterns," which fits the weave. According to them the top right panel is "designed to be a depiction of comets entering the atmosphere," which was not tested. On March 24, 2017, Freezepond had compared the outline of DUAL's shape with lines in the top left panel.

</details>

## The sound

The sound holds a Windows event log. Each time a part of Windows starts, stops or fails, the system adds a **record** to such a file, with an identifying mark, a length, a number that goes up by one, a time and a message. The file is a list of **bytes**, numbers from 0 to 255. Because a sound is also a list of numbers, a sound program can [[audio-composites#how-a-file-becomes-sound|play any file]]. The sound has one channel and ends at 5:33:49, five minutes after the picture.

### One sentence, from the wave to the words

At [4:53:06](/wiki/sound-viewer#one-offs/golden&t=17586.38&s=1.36&f=0-400) an error text of Windows is played: "This network connection does not exist."

::sound analysis/golden-page/sound-as-heard.mp3 | The sentence as it is in the video, 1.36 seconds, played three times. The tones lie below 100 Hz and need headphones or a large loudspeaker
::sound analysis/golden-page/sound-laid-back.mp3 | The same sentence without the repeated pieces, 0.46 seconds, played three times
::sound analysis/golden-page/sound-both-fast.mp3 | Both versions, four times as fast, for small loudspeakers. The first is played three times, then the second three times

1. Take out the repeats. The wave has a break 27.3 times a second, and thus consists of pieces of 36.6 milliseconds, each of which begins with the last two thirds of the one before. Move each piece back to where its wave agrees with the one before, and average the overlaps.

::image analysis/golden-page/fig-pieces.png | Four neighboring pieces of the wave, as heard (top) and moved back to where they agree (bottom). Where they overlap, they are the same wave

2. Find the rate. The narrow peaks and dips of the wave lie on a steady grid of 171.47 places a second, which is the rate of the numbers. The lowest height of the wave, −1, stands for 0, and the highest, 1, for about 255.
3. Compare the sentence. In computer text each letter has a number, such as 84 for T and 104 for h. Windows stores a letter as two bytes, here the letter and a zero. Turn the bytes of the sentence into the smooth curve that a sound program draws through such numbers, without tones above 82 Hz. This curve has a likeness of 0.993 with the sound, whereas the same letters in 1,000 random orders reach 0.745 at most[@14]. With 1.5% more or fewer numbers a second the likeness falls to 0.75 and 0.78 [@14].

The numbers can also be calculated from the wave, most of them one to three too high or too low. The sentence is then found at 85 places of the sound with a difference under 2 (root mean square)[@15]. With its letters in random orders the difference is never under 18.6, and none of 40 other error texts of Windows comes under 4 [@15].

<details class="data" markdown="1"><summary>How the numbers are calculated: the method, its settings, the assumption about the zeros, and two repetitions</summary>

The list of numbers from 0 to 255 was calculated whose smooth curve comes closest to the wave (the method of least squares).

::image analysis/golden-page/fig-values.png | The wave (gray) and the numbers calculated from it, on the scale of 0 to 255. Every second number is orange and has its letter above it, and the numbers between them are blue. The wave runs about halfway between the dots, because a smooth curve cannot follow a jump up and down at every step

The result depends on five settings:

- *Ends of the pieces.* The first 145 and the last 80 of the 1,616 samples of each piece were left out, because the program blends neighboring pieces there. Tones above 1,500 Hz, the whine of the copies, were removed. Each piece was laid on the average of the others, within 172 samples of a step of 506, in several rounds.
- *Scale.* A height h of the wave, from −1 to 1, stands for the number (128 h + 128 − 1.25) / 0.966. The volume 0.966 was measured on a name found in the sound. [[test-log-files#can-goldens-event-log-be-read-better-and-from-which-year-is-it|Later]] it was found too low for large numbers, for which it is 1.00.
- *Curve.* Its highest tone is 0.955 of half the rate, about 82 Hz. A change from high to low at every number would be a tone of 86 Hz and is therefore lost.
- *Lower limit.* The sound cannot go below −1, although the curve would. Where the wave lies at this limit, it only states that the curve is there or lower.
- *Zeros.* Two heights were used for each number. The square of each number x, multiplied by a weight, was added to the error of the curve. The weight is the square of 2 / (x + e), with x from the round before, between 0.01 and 1.5. In seven rounds e falls from 30 to 1.5. Small numbers thereby become 0, and large ones are hardly changed.

The numbers begin at an unknown fraction of a step. All fractions were tried, and the one whose curve came closest to the wave was taken, without regard to the sentence.

The zeros are partly assumed. The wave shows the sum of a letter and its neighbor well, but not how the sum is divided. Of all lists that fit, the one with most zeros was taken. Wrong sentences have the same zeros in the tests, so the assumption does not favor the right one.

A second program of this project repeated the example from the video, with a cruder way of moving the pieces back. The difference is then 4.3, and 16.4 for the best of 10,000 random orders.

A third program was written from the description above. With the scale but without the volume, the limit, the highest tone and the rule for zeros, it does not find the sentence (difference 47). With all settings the difference is 1.60, and 16.5 for the best of 10,000 random orders. Of the 39 letters 11 are exact, 20 are off by one and 8 by more. The settings for the curve, the lower limit and the zeros are each necessary, since without any one of them the difference is 32 or more; without the volume it is 2.75.

The rate of 171.47 was measured before any record had been found.

The errors of reading are largely the same at all places. The average of the 85 readings of the sentence is no better than one: 2 of its 39 letters are exact, 22 are off by one and 15 by more.

</details>

### Evidence that it is an event log

The beginning of a record was found 682 times[@16]. An event log requires that records are multiples of 8 bytes long. Of 578 distances 575 are, where chance gives one in eight[@16]. In 405 of 486 pairs the number rises by one, give or take the error of reading [@16].

::image analysis/golden-page/fig-records.png | The first nine bytes of ten successive records, as read from the sound, beginning at 0:13:48. The mark of every event log is 42 42 0 0, and the differences are errors of reading. The records are 832 numbers apart, and a length of 832 is written 64 3 0 0 (64 + 3 × 256). The last column, added for comparison, counts up by one

The log names two parts of Windows, AppReadiness, which prepares apps, and SettingSync, which copies settings between computers. "Microsoft-Windows-AppReadiness/Operational" is read with a difference of 0.7, whereas its letters in 300 other orders reach 10.5 at best. [[test-log-files#can-goldens-event-log-be-read-better-and-from-which-year-is-it|A later calculation]] found 832 records, very likely of two logs that are each numbered from 1 [@17].

The Windows version is very likely Windows 10, version 1511. mnat, who found the log independently, published on December 25, 2026, that the sound holds the version number 10.0.10586.0 [@18]. mnat's program, run by this project, reads it in 68 of 68 sections. This project's [[test-log-files#does-a-second-copy-settle-the-date-of-goldens-event-log|own calculation]] reads it at three places.

The alternative explanation is another file that contains the same words. A program or a list of names would not have numbered records at the right distances, but a larger file with a whole log inside it, such as a copy of a disk, is not excluded.

<details class="data" markdown="1"><summary>Further evidence that the sound is an event log <span id="fold-further-evidence-blocks-words-of-the-format-program-numbers"></span></summary>

- **Blocks.** An event log is divided into blocks that begin with the letters "ElfChnk", and the first record follows exactly 512 bytes later. Something close to these letters was found at 17 places, which is weak evidence, since one other order of them fits almost as well. At 13 of them a record begins exactly 512 numbers on, and at [[test-log-files#what-is-under-the-repeated-pieces-of-goldens-sound|no other distance tried]] does one begin at any of the 17.
- **Words of the format.** Every event log contains certain names of fields. All eight that were tried are there, and so is a [[test-log-files#what-is-under-the-repeated-pieces-of-goldens-sound|long web address]] that belongs to the format, whereas eight words from other kinds of file are not. The shortest names are weak evidence by themselves, since their letters in another order fit almost as well.
- **Windows 10.** The name Cortana, a part introduced with it, is read at 23 places. In this project's own calculation the version number 10.0.10586.0 has a difference of 0.65 at three places, and the next version, 14393, 1.71. Whether the number stands inside a record could not be shown. mnat gives 0.185 and 1.583 for 68 sections.
- **Program numbers.** The number of the program part that writes such records is also found. In mnat's published comparison the right one is the best of 1,104 public ones, clearly for AppReadiness (35.88 against 49.11) and narrowly for SettingSync (42.03 against 43.45). This project ran mnat's program on the video with the same order.
- **Earlier idea.** N25_CT13 suggested in [a message of February 17, 2024](https://discord.com/channels/193619269794267137/193619269794267137/1208249953856786453) on the community's Discord that GOLDEN might be a computer file. mnat credits N25_CT13 with it too.
- **Another rate.** With 0.5 to 2% more or fewer numbers a second, no record is found.

</details>

### How it became this sound

1. The file was opened as sound, one byte to a number, and played at 53.7 numbers a second. This is the measured 171.47 divided by the 3.193 of the next step.
2. The pitch was raised about 3.19 times. A sound played faster becomes higher, but also shorter. To keep the length, a program first plays short pieces more than once.
3. The result was cut and pasted. At about 130 places the regular beat of the pieces is broken, and the record numbers jump there.

The method is very likely that of SoundTouch 1.4 to 1.9.2. Before the pitch was raised, GOLDEN's pieces lasted 117 milliseconds, which is [[test-log-soundtracks#which-programs-lay-pieces-of-exactly-these-lengths|the length that this library uses]] with Audacity's settings [@19]. Other programs contain it too. The disputed video [[neo#how-it-was-slowed|NEO]] has pieces of the same original length.

<span id="returning-passages"></span>Apart from the short pieces, [[test-log-soundtracks#which-soundtracks-play-a-passage-again-and-is-fonds-passage-in-any-of-them|81 to 84% of the soundtrack]] has been heard earlier in it. [[test-log-soundtracks#does-one-playing-of-a-passage-hold-a-sound-that-the-other-lacks|No sound lies on one playing only]]; a spoken character as loud as the sound would have been noticed.

The date of the log is [[test-log-files#which-of-three-dates-does-goldens-event-log-carry|not settled]]. Every record carries a time. April 2016 fits best in most calculations, June 2015 almost as well, and March 17, 2017, the day before the video was posted, worst [@20]. The Windows version is of November 12, 2015. If the computer that wrote the log ran it and its clock was right, June 2015 is excluded and April 2016 is likely.

<details class="data" markdown="1"><summary>Further measurements of the sound <span id="fold-the-length-of-the-pieces-the-returning-passages-the-older-te"></span></summary>

An event log can hold the name of a computer or a user. This project did not look for them and does not keep the values it read.

The community noticed that downloaded copies have a high whine, not heard on YouTube.

The exact rate of the pieces, 27.29225 joins a second, fits [[test-log-soundtracks#which-programs-lay-pieces-of-exactly-these-lengths|a rise of 20.10 semitones at 48,000 samples a second]], which predicts the same figure to six digits. Raised 3.193 times in pitch, such a piece lasts 36.6 milliseconds. The length and spacing of GOLDEN's pieces together give back the original length: 5,156 to 5,161 samples of 44,100 a second in eight of eight stretches, where the library's rule gives 5,160. If another program could have any length from 1,000 to 8,000, it would come so close about once in 100 to 200 cases. The same program used first to lengthen the sound and then to speed it up by the same factor would give the same result.

The stretch from 2:01:14 to 2:56:40 returns 6,361.361 seconds later, and that from 0:49:50 to 1:30:47 returns 4,273.53 seconds later[@22]. Two samples of 20 seconds from each have a likeness of 0.89 to 1.00 with the sound that much later, and of 0.14 at most with a place 99 seconds further on.

An earlier test found that the sound is [[test-log-sound#is-goldens-sound-a-text-file|not plain text]], which remains true: the text in a log has two bytes to a letter and lies between other data.

The wave is [[dc-offset|off-center]]. On a scale from −1, the lowest height, to 1 it averages −0.66, because an event log consists largely of zeros, the lowest value.

::image analysis/golden-source/golden-event-log.png | Two readings from the event log. The upper part shows a piece of the same sentence at another place. The lower part shows the beginnings of 18 successive records, 16 bytes of each
::image analysis/resting-low/golden-pieces.png | Five neighboring pieces from another place, each moved back over the one before and drawn 60 higher

</details>

## In 3D

Each pixel can be placed in space at its red, green and blue values. inkfish, a member of the community, did so with the panels and shared [one video](https://www.unfavorablesemicircle.com/golden_3d.mp4) and [others](https://www.unfavorablesemicircle.com/golden3d.inkfish.zip). No shape has been found.

<details class="data" markdown="1"><summary>The whole picture and its panels in 3D, to turn</summary>

::cloud one-offs/golden

::cloud models/golden-panels@-0.62,0.42 | The panels as points in space, lightened by this project. The top left panel forms lines from black to the corners of the cube, which means pure colors at every brightness. The top right panel forms a cloud and small clumps

</details>

## Open questions <span id="what-is-unknown"></span>

The subjects of the panels and the meaning of the sentence are unknown, as are the reason for the edge at row 560, the origin of the white bands, the owner of the computer that wrote the log, and any connection between the log and the picture.

## Repeating the work <span id="date"></span>

On December 25, 2026, the main results were repeated with new programs, written from the words of this page and from the videos. The colors were read from the videos of GOLDEN and DUAL and not rounded, which explains small differences.

<details class="data" markdown="1"><summary>The repeated figures that differ from those of the page <span id="fold-the-repeated-figures-beside-those-of-the-page"></span></summary>

The other figures of the page agree with the repeated ones to the last digit given or within 0.1: the likeness of frames 769 apart, the shares of 128 in the bottom right panel, the place of the rectangle in DUAL (the best of 428,904), and the 994 pixels of the copy of 2022 that differ from the video.

|Quantity|On this page|Repeated|
|---|---|---|
|Top left, share of 128 in the first and second picture (video, within 16 steps)|7.0%, 2.0%|7.0%, 1.9%|
|Scattered points; rows; most rows in other positions|345; 218; 31|315; 207; 29|
|Stripes: colors given by the rule; one row away|95%; 74%|92.5%; 72 and 73%|
|Strip: colors predicted; one to four rows away|90%; 58% at most|93%; 59% at most|
|Strip, right half: likeness across its upper edge; inside the panel|0.58; 0.50|0.65; 0.55|
|White bands, even rows against odd; rows of one kind|0.12; 0.90 and 0.82|0.14; 0.90 and 0.89|
|The phrase in Verdana; best of 1,200 other phrases (1,000 in the repetition)|0.921; 0.571|0.922; 0.548|
|Records from 0:13:58: their distance|832 numbers|830 to 831, or twice that. The shorter way of moving the pieces back is not exact|

[Program for the picture](/wiki/file/analysis/golden-page/v2/picture.py) and [its output](/wiki/file/analysis/golden-page/v2/picture.txt); [for the text](/wiki/file/analysis/golden-page/v2/text.py) and [its output](/wiki/file/analysis/golden-page/v2/text.txt); [for the sound](/wiki/file/analysis/golden-page/v2/sound.py) and [its output](/wiki/file/analysis/golden-page/v2/sound.txt).

</details>

<details class="data" markdown="1"><summary>The commands, for the new programs and the older ones</summary>

The commands need a copy of the project with its folders, [prepared as described on another page](/wiki/repeat#requirements), whereas the programs in the box ["Check this page"](#check-this-page) need none.

The new programs are [picture.py](/wiki/file/analysis/golden-page/v2/picture.py), [text.py](/wiki/file/analysis/golden-page/v2/text.py) and [sound.py](/wiki/file/analysis/golden-page/v2/sound.py). The older ones are [run.sh](/wiki/file/analysis/golden-page/run.sh), [example.py](/wiki/file/analysis/golden-page/example.py), [chunk.py](/wiki/file/analysis/golden-page/chunk.py), [average.py](/wiki/file/analysis/golden-page/average.py), [sound_figures.py](/wiki/file/analysis/golden-page/sound_figures.py), [run.sh for the source of the sound](/wiki/file/analysis/golden-source/run.sh), [golden_words.py](/wiki/file/analysis/ramps/golden_words.py) and [get_fonts.py](/wiki/file/tools/get_fonts.py).

The new programs need the videos, numpy, scipy, Pillow and ffmpeg, and for the text a file of the typeface Verdana. FOLDER is an empty folder. The picture takes two minutes, the text and the sound under a minute each:

    PYTHON -B analysis/golden-page/v2/picture.py FOLDER
    PYTHON -B analysis/golden-page/v2/text.py FOLDER VERDANA.TTF
    PYTHON -B analysis/golden-page/v2/sound.py

All commands are run from the project folder. The older programs repeat the picture (three minutes) and the worked example of the sound (15 seconds):

    sh analysis/golden-page/run.sh PYTHON FOLDER
    PYTHON -B analysis/golden-page/example.py FOLDER

The whole sound takes about 75 minutes. The list of steps has [[test-log-files#what-is-under-the-repeated-pieces-of-goldens-sound|been run once from an empty folder]] and gave the same decoded values and matches, with differences of 0.01 or so in most fitted figures. It is followed by the test of the blocks, the 85 places and the drawings:

    sh analysis/golden-source/run.sh PYTHON EMPTYFOLDER
    PYTHON -B analysis/golden-page/chunk.py EMPTYFOLDER
    PYTHON -B analysis/golden-page/average.py EMPTYFOLDER
    PYTHON -B analysis/golden-page/sound_figures.py EMPTYFOLDER FOLDER

`python3 -I analysis/ramps/golden_words.py 1000000` repeats the word test and replaces its results. Its fonts are downloaded by `python3 tools/get_fonts.py`.

</details>

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- The video's text is not faint: it has only outlines.
- The filled-in text of the 2022 version is no evidence for the originals. Its colors are.
- The words found in the sound that every event log contains are eight names and one address, not twelve.
- The strip along the bottom begins at row 676. This page gave row 673, which is the last row of the bottom left panel.
- The version 10.0.10586.0 was said to show which Windows the computer ran when the records were written. It shows this only if the number belongs to the log, which is very likely but could not be shown.

</details>
