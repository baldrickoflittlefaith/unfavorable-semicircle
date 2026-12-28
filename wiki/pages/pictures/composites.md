---
title: Composites
names: [composite, video composites, one pixel per frame, "flashing colors#contents-of-one-frame"]
finds: [who made the first composite, first composite, who discovered the composites, autocorrelation, row length]
tags: [one pixel per frame, two pictures in one, edges that join, found by the community, in the 2022 answers, method]
order: 1
summary: "A composite is a picture made by reducing each frame of a video, or each video of a series, to one colored pixel and laying the pixels out in rows. This page explains the method, how the row length is found and tested, why the result is a picture and not an accident, and which kinds of picture were found."
sources: [Video_Composites, List_of_Ideas, recursive_composites]
was: [recursive-composites]
evidence:
  - analysis/composites-page/claims.tsv | each main statement of this page and its source
  - analysis/composites-page/CHECKS.txt | the marks for the test of 19 pictures, written before it was run
  - analysis/composites-page/measure.py | the test against chance, slow drift and a repeated list
  - analysis/composites-page/measure.txt | its results
  - analysis/composites-page/fixed_list.py | the second test against a repeated list
  - analysis/composites-page/fixed_list.txt | its results
  - analysis/composites-page/turned_any.txt | turned copies with a free choice of distance
  - analysis/composites-page/weave.txt | neighbors one and two places apart, and HARVEST with and without its repeats
  - analysis/composites-page/draw.py | the drawings of this page
  - analysis/true-sizes-page/check.txt | speeds, row lengths and pixel counts of the long videos
  - analysis/weaves/weave.txt | the test for woven pictures
---

Unfavorable Semicircle posted tens of thousands of videos that show nothing but plain colors: long ones in which the color changes up to 30 times a second, and short ones that mostly show one. In many of them each color is one pixel of a picture. A **composite** is that picture, put together again: each color becomes a pixel, and the pixels are laid out like words on a page, from left to right, with a new row below when one is full.

::image analysis/composites-page/steps.png | The method applied to [[lock|LOCK]], a video of 27 minutes. The small dark dots in the frames are not part of the picture. The orange frames mark the same eight pixels in steps 2 and 3; in step 3 they are part of a pale area. The picture is made 1.5 times brighter

In the next picture the length of the rows can be changed. A few pixels more or fewer make the shapes slant, and further away they are lost:

::composite one-offs/lock@197.4 | Picture reconstructed from LOCK by taking each of its 49,342 frames as one pixel, 197.4 to a row

| Statement | Certainty |
| --- | --- |
| In 19 long videos and series tested here, colors one row apart are [more alike than chance or slow change explains](#a-picture-or-an-accident) | Proven. All 19 score higher than copies with their rows moved: LOCK 0.73 against 0.17, and the lowest, JALVINSACH, 0.12 against 0.04 |
| The lists of colors in LOCK, [[brill|BRILL]], [[harvest|HARVEST]] and [[golden|GOLDEN]] are pictures sent row by row | Proven. For HARVEST a satellite picture agrees at 0.61, for BRILL the numbers of the videos give the same rows as two long videos, and complete pictures of LOCK, BRILL and GOLDEN posted in 2022 fit |
| Every list of colors is a picture | Wrong. [Some are lists of points in space, or text](#kinds-of-picture), and for some no rows were found |
| What the pictures show | [Unknown](#subjects), except for one part of HARVEST |

"Picture" means here that the colors belong in rows and columns. A calculated pattern counts as well, and the word does not say that anything is depicted. mnat, named below, is a member of the community who works independently of this project. The words of certainty in the table are used [[how-this-project-works#degrees-of-certainty|with fixed meanings]].

## Contents of one frame

A long video holds one pixel in each frame. A frame, one still image of the video, usually has 50 × 50 points of the same color, with one or more stray dots. The average of the 2,500 points is taken as the pixel. A single black dot moves it by at most 0.1 of 255 levels of brightness, so the dots can be ignored here.

A series of short clips holds one pixel, or a few, in each clip. A video of BRILL shows one color for five seconds and is one pixel, whose place is given by the number in its title. A clip of [[depth|DEPTH]] shows four colors one after another, and one of [[point|POINT]] 44.

One picture can also run through several long videos, as that of [[brother|BROTHER]] does through 32.

## Finding the width <span id="how-do-you-find-the-width"></span>

The videos do not state how many pixels make a row. In a picture, however, a pixel usually resembles the one directly above it. If a row has 197 pixels, the pixel above was shown 197 frames earlier. The row length is therefore found by comparing the list of colors with itself:

1. Every frame is reduced to its brightness, the mean of red, green and blue.
2. For one distance, for example 50 frames, each brightness is compared with the one 50 frames later. The result is their [[words#term-match-correlation-or-likeness|likeness]], here the correlation.
3. This is repeated for every distance. At the length of one row the likeness rises sharply.

For LOCK this gives [@how-it-was-made-1]:

| Frames apart | 50 | 100 | 150 | 190 | **197** | 205 | 250 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Likeness | 0.09 | −0.15 | 0.10 | 0.56 | **0.73** | 0.565 | 0.07 |

A wrong length can be recognized in the picture. One pixel too many or too few moves each row one place further than the last, so that upright shapes lean. With a larger error the shapes break up into stripes. In the composite maker LOCK can be seen [at 190](/viewer#composites/one-offs/lock@190), [at 198](/viewer#composites/one-offs/lock@198) and [at 197.4](/viewer#composites/one-offs/lock@197.4). At twice the true length two rows stand side by side, and the picture appears doubled, as LOCK does [at 394.7](/viewer#composites/one-offs/lock@394.7).

The highest likeness is not always the row. [[making-composites#calculated-width|A calculation over many rows]] avoids most of the errors described here. In 14 of the 19 videos and series tested below it lies within one place of the row length. In [[clean|CLEAN]], [[broad|BROAD]] and [[jalvinsach|JALVINSACH]] near neighbors or a fine regular pattern score higher, and in GOLDEN and [[bring|BRING]] a distance of about two rows does. Slow changes are then removed first, and the number of pixels is used as a second test. If the last row is exactly full, this supports the length; if it is not, nothing follows, because a video can stop early. [[true-sizes#how-we-find-the-true-size|True sizes]] describes this.

For some videos no row was found. [[fold|FOLD]] has 1,109 frames, not counting its repeated first one. Its best likeness at any distance from 20 frames on is 0.10, and random orders of the same frames reach 0.12. A width of 37 is often used for it, but that is only its length in seconds.

## Fractional row lengths <span id="repeated-and-missing-frames"></span>

A row of LOCK is about 197.4 frames long, which is no possible number of pixels. The fraction is explained by a change of speed. If a picture is made at one speed and saved at another, frames are repeated to fill a gap, or left out for lack of room. LOCK is very likely 250 pixels wide and was made at 38 pixels a second; at 30 frames a second its row takes 250 × 30 ÷ 38 = 197.4 frames. A composite cannot hold part of a pixel, so the program begins each row at the nearest whole frame: the rows are 197 or 198 frames long and 197.4 on average. With 197 throughout, the picture would shift by 0.37 pixels in every row, and by about 90 pixels over the 250 rows. In HARVEST and PORT the repeats can be counted and are proven to come in a fixed rhythm; for LOCK the losses fit the same explanation. The effect can be shown with a complete copy of LOCK's picture, 250 × 250 pixels, which was [[lock#lock-size|posted in 2022]]:

::image analysis/composites-page/changed.png | One picture, changed by this project in three ways. The top row shows it complete, and with 60 single pixels taken out, which moves the lower part to the left, where it leaves the picture and returns at the right. In the middle row every sixth frame repeats the one before, as in a picture made at 25 pixels a second and saved at 30. In the bottom row about one pixel in five is left out (8 of 38), as in LOCK

- **Regular repeats** make the rows longer. In the example a row takes 300 frames, and the picture is whole but too wide. HARVEST repeats every 15th frame: [with its repeats](/viewer#composites/one-offs/harvest@750) it is 750 wide, and [without them](/viewer#composites/one-offs/harvest@700,norepeats) 700. If they are left in, [700 is wrong](/viewer#composites/one-offs/harvest@700). The switch "Leave out repeated frames" in the composite maker shows the difference.
- **Regular losses** make the rows shorter. The picture is narrower but whole at the shorter length. The lost pixels cannot be recovered from the video.
- **Single losses** at irregular places move everything after them by one place, so that the picture leans and tears. This happens where [[missing-videos|a clip of a series was never posted]]. The gaps can only be estimated.

Once repeats and losses are allowed for, [[true-sizes|most sizes are round]]: LOCK is very likely 250 × 250, and HARVEST is 700 × 700[@true-sizes-2]. For [[port|PORT]], [[decoding#frames-1|Decoding, step by step]] carries out the whole correction with controls for each step.

## Picture or accident <span id="a-picture-or-an-accident"></span>

Any list of colors can be laid out in rows, and an eye finds shapes in many of them. Four other explanations were therefore tested.

::image analysis/composites-page/rivals.png | The colors of LOCK in three orders, two of them made by this project, and the likeness at each distance. Only the order as sent has sharp peaks, at one row and at two

Nineteen long videos and series with a known row length were used, five of them from the [[third-channel|third channel]], which may be the work of somebody else. Repeated frames were taken out first. The criteria for tests 1 to 3 [were written down beforehand](/wiki/file/analysis/composites-page/CHECKS.txt).

1. **Chance.** Twenty copies of each list were put in random order. Their best likeness at any distance from 20 to 3,400 was 0.005 to 0.044. The lists as sent have 0.12 to 0.96 at one row, so all 19 pass [@1].
2. **Slow change.** A list whose colors change gradually also has alike neighbors. In twenty further copies each row was kept whole but turned around by a random amount, like a ring. This keeps the colors that stand side by side and the change from row to row, and destroys only what stands one above the other. All 19 lists score higher than their copies: LOCK 0.73 against at most 0.17, and JALVINSACH, the lowest, 0.12 against 0.01. The row lengths had been chosen from the same likeness, which could favor the lists as sent. The copies were therefore also allowed their best distance between half a row and one and a half. All 19 lists still score higher, JALVINSACH with 0.12 against 0.04 [@2].
3. **A short list played repeatedly.** Such a list would be alike at one row, and just as alike at ten. In 15 of the 19 the likeness at ten rows is lower by more than a tenth of its value, but in GOLDEN, JALVINSACH, [[rapid|RAPID]] and CLEAN it does not. A second test, planned after this result, took the average row away from every row, which would leave nothing in common if one list were repeated. All 19 keep a likeness of 0.03 to 0.96 and stay above their turned copies [@3]. JALVINSACH has the 0.03, because most of its likeness comes from upright lines that run through the whole picture.
4. **A short list that changes a little on every round.** The tests above cannot exclude this, because such a list, laid in rows, is the same thing as a picture with upright forms. A pattern calculated with a fixed period would also pass, and [[fond#the-upright-lines|half of FOND]] very likely is one. The tests thus prove rows, but not that somebody meant a picture, for which there are three kinds of other evidence:

- **Known content.** The lower part of HARVEST agrees with a satellite picture of [[harvest#the-reservoir|one reservoir in Canada]] at 0.61. When the two are laid over each other wrongly, in 1,330 ways, they reach 0.16 at most [@4]. HARVEST and GOLDEN also contain [[hidden-text|lines of small writing]], with letters several rows high that exist only when the rows are right.
- **Independent order.** The titles of BRILL's videos are numbered, and their colors in that order give a picture 1,000 wide. BRILL 49999, which is one long video, and the 16 videos of [[brine|BRINE]] [[shared-brill-picture|show the same picture]] at one pixel for each frame[@brill-49999-1, brine-3]. Their rows are shorter in frames, 789.5 and about 541, because pixels were lost in saving.
- **A statement.** In 2022 an account that is [[answers-tested|likely the creator's]] wrote that "each frame was a pixel from a bigger image" [@5], and posted complete pictures of LOCK, BRILL and GOLDEN that fit the videos.

For the other pictures the intention is inferred from these cases, and from sizes such as 512 × 512. A sequence of colors that merely repeats after a fixed number of frames would have no reason to end at a full square.

<details class="data" markdown="1"><summary>The 19 videos and series: every score</summary>

"Shuffled" is the best of 20 copies at any distance from 20 to 3,400. "Turned" is the highest of 20 copies at one row. "Ten rows" is the likeness of pixels ten rows apart. "Less average row" is the likeness at one row after the average row was taken away, the second test under point 3. Rows are given in pixels, or in frames for the first four and for CLEAN and BRING, which have lost pixels. BRINE was scored at 540.6, before [[brine|540.7]] was found to be the row length of its joined videos.

| List | Row | One row | Shuffled | Turned | Ten rows | Less average row |
| --- | --- | --- | --- | --- | --- | --- |
| LOCK | 197.36 | 0.73 | 0.019 | 0.17 | 0.52 | 0.70 |
| RELOCK | 197.36 | 0.73 | 0.022 | 0.18 | 0.53 | 0.70 |
| BRILL 49999 | 789.5 | 0.86 | 0.023 | 0.15 | 0.51 | 0.76 |
| BRINE | 540.6 | 0.90 | 0.015 | 0.14 | 0.75 | 0.80 |
| BROTHER | 512 | 0.35 | 0.008 | 0.01 | 0.19 | 0.34 |
| HARVEST | 700 | 0.65 | 0.007 | 0.13 | 0.49 | 0.60 |
| FOND | 200 | 0.55 | 0.022 | 0.06 | 0.29 | 0.52 |
| GOLDEN | 769 | 0.18 | 0.006 | 0.03 | 0.17 | 0.13 |
| BROAD | 1000 | 0.22 | 0.005 | 0.04 | 0.09 | 0.20 |
| JALVINSACH | 1000 | 0.12 | 0.010 | 0.01 | 0.11 | 0.03 |
| RAPID | 500 | 0.56 | 0.008 | 0.04 | 0.55 | 0.28 |
| LOYAL | 256 | 0.22 | 0.016 | 0.03 | 0.07 | 0.20 |
| CLEAN | 495.5 | 0.21 | 0.009 | 0.09 | 0.19 | 0.18 |
| BRING | 73.5 | 0.31 | 0.044 | 0.07 | 0.22 | 0.26 |
| PORT | 332 | 0.65 | 0.014 | 0.05 | 0.20 | 0.62 |
| RUN | 449 | 0.46 | 0.011 | 0.11 | 0.29 | 0.42 |
| NODE | 699 | 0.45 | 0.010 | 0.03 | 0.25 | 0.42 |
| CFO | 365 | 0.20 | 0.014 | 0.05 | 0.04 | 0.19 |
| GEN | 240 | 0.96 | 0.018 | 0.39 | 0.67 | 0.96 |

</details>

## Kinds of picture

::image analysis/composites-page/kinds.png | Six lists of colors laid out in rows. BRILL, from the copy posted in 2022, has a pale disc, HARVEST several panels in one frame, BROTHER outlines at 45 degrees, and the quarter of JALVINSACH shown a fine grid. MOTH is a chart that changes evenly. STEM is no picture, because its colors are places in space, which give only stripes in rows. BROTHER and JALVINSACH are made 1.6 times brighter

The last column gives the certainty of the kind and does not concern the subject.

| Kind | Examples | Appearance | Certainty |
| --- | --- | --- | --- |
| Picture in one long video | [[lock|LOCK]], [[harvest|HARVEST]], [[golden|GOLDEN]], [[jalvinsach|JALVINSACH]], [[rapid|RAPID]] | LOCK: a swirling disc. HARVEST and GOLDEN: several panels. JALVINSACH: dots, a grid, and a bent streak once its rows are moved back. RAPID: rings and a bar | Proven |
| Picture across several long videos | [[brine|BRINE]], [[brother|BROTHER]], [[broad|BROAD]], [[clean|CLEAN]] | BRINE: a pale disc in gray grain. BROTHER: outlines at 45 degrees. BROAD: a faint pattern like a circuit. CLEAN: bright blocks | Proven |
| One or a few pixels for each short clip | [[brill|BRILL]], [[nil|NIL]], [[lee|LEE]], [[depth|DEPTH]] | One picture in BRILL and NIL, repeated later in BRINE; tall rectangles without color in LEE; the top of HARVEST in DEPTH | Proven |
| The same, with many clips missing | The [[original-series|original series]], seasons 5, 7b and 17 | Large areas of color | Likely |
| Two patterns in alternate pixels | GOLDEN, HARVEST, [[fond|FOND]] | [Woven pictures](#woven-pictures) | Proven |
| Color chart | [[moth|MOTH]], the start of [[fend|FEND]] | Even change from corner to corner in MOTH | Proven |
| No picture: [[3d-composites|points in space]] | [[stem|STEM]], [[breadth|BREADTH]], [[locus|LOCUS]], [[cullet|CULLET]] | Stripes in rows; an object when red, green and blue are used as positions | Proven |
| On [[third-channel|disputed accounts]] | [[port|PORT]], [[run|RUN]], [[node|NODE]], [[cfo|CFO]], [[gen|GEN]] | Colored strokes; hair-like lines; several small pictures; marbled bands; fine curves | Proven as pictures; the maker is disputed |
| No row found | FOLD | Flicker | Unknown |

Pictures were also found outside the colors: [[audio-composites|in sound]], and [[stabilitory-newing#the-hidden-pictures|in moving bars]]. The [[composite-gallery|gallery]] has every composite.

### Subjects <span id="subjects"></span><span id="what-the-pictures-show"></span>

One subject is proven: mnat published on December 24, 2026, that the bottom panel of HARVEST shows the reservoir [La Grande 4](https://en.wikipedia.org/wiki/La_Grande-4_generating_station) in northern Quebec, and this project confirmed it[@harvest-9, 4]. All other names given to the pictures are impressions. Agreement between viewers does not settle them: in [[test-log-pictures#can-ai-viewers-name-the-subject-of-a-damaged-picture|a test with 40 known pictures]], damaged to resemble composites, three AI viewers agreed on a wrong subject in 10 of 38 cases [@6].

### Woven pictures

In two videos and one series, pixels that belong to different patterns alternate:

| Picture | Alternation | Contents |
| --- | --- | --- |
| [[golden#two-pictures-woven-together|GOLDEN]], three panels and the strip | One pixel in four, in odd rows and odd columns if both are counted from 0, belongs to the second | In two panels the second is the first without most of its colors of half strength (the value 128 on a scale to 255). Elsewhere it contains parts of [[dual|DUAL]] |
| [[harvest#the-two-pictures-at-the-top-left|HARVEST]], top left | The same. The page counts from 1 and therefore names even rows and even columns | The second is very likely the first with a turned copy of itself laid on top |
| [[fond#two-pictures-in-alternate-columns|FOND]] | By columns; at 30 places two of one kind stand side by side | A list of corners of a 3D surface, and upright lines that were very likely calculated |

Weaving can be tested, because in an ordinary picture a pixel is most like its nearest neighbors. In FOND the likeness of brightness is −0.20 between neighbors in a row and 0.40 two places apart (−0.09 and 0.39 if the three colors are compared); in LOCK the figures are 0.73 and 0.68[@9]. [[test-log-dots#which-other-pictures-are-two-woven-together|A search of 28 versions of the pictures]] found no case besides these [@7].

For GOLDEN and HARVEST another origin remains possible. One picture edited through a fine mask would give the same result as two pictures woven together.

::image analysis/fond-page/walk/halves.png | The two patterns of FOND. In the enlarged part at the top, pale and dark columns alternate. Below it, the columns of each kind are put together and give bands (left) and upright lines (right)

<details class="data" markdown="1"><summary>How woven pictures are separated, and how a false sign was recognized <span id="fold-golden-and-harvest-taken-apart-and-a-false-sign-of-weaving"></span></summary>

One sign of weaving is misleading. At half its true width, every picture has rows that agree two apart and not side by side. JALVINSACH at 500 to a row gives 0.03 and 0.12[@9], and [[test-log-sizes#is-jalvinsach-one-picture-1000-pixels-wide|is one picture 1,000 wide]]. Alternation along a row cannot arise in this way.

::image analysis/woven-rule/woven-rule.png | Three woven panels, taken apart. The left and middle columns belong to GOLDEN and show, from top to bottom, the first picture, the same with color value 128 set to 0, and the second picture. In the middle column the rule holds in the upper part only. The right column shows HARVEST's two pictures and a map by this project, in which gray is lit in both and orange only in the second

</details>

tomasfra [separated FOND's columns](https://www.reddit.com/r/UnfavorableSemicircle/comments/4ntjpr/) on June 13, 2016, and in the same month [took every other pixel of DEPTH](https://www.reddit.com/r/UnfavorableSemicircle/comments/4oyeb4/), which is the top of HARVEST. For GOLDEN no report before December 2026 is known.

### Pictures that tile

Copies of some pictures join at the edges. The community wiki calls them recursive and names three, which the measurements support only in part:

- **[[brother#tiling|BROTHER]]** joins on all sides, near the corners. A square from the middle of the picture was copied over the corners, which is a known way of making a repeating tile. That it was made for this purpose is very likely.
- **[[redloc#the-picture|REDLOC]]** likely joins on all four sides, by eye. Its edges are too simple for [[test-log-pictures#do-other-flat-pictures-join-up-with-copies-of-themselves-at-the-edges|a measurement]] to confirm it. Its picture is not a composite in rows, but all frames laid over each other.
- **[[cfo#joining-copies|CFO]]** joins from left to right only.

::image analysis/brother-tile/brother-tiled.png | Four copies of BROTHER at its true size, laid side by side

### Laying composites over each other <span id="laying-composites-over-each-other"></span>

Some pictures share a source: LOCK with [[relock|RELOCK]], the [[shared-brill-picture|BRILL family]], and DEPTH with HARVEST. A [[test-log-pictures#which-pictures-share-a-source-at-their-true-sizes|comparison of 1,691 pairs]] at the true sizes found no further pair [@8]. A shared part smaller than about a quarter of a picture could have been missed; [[574016|574016]], which is a single row of JALVINSACH, was found later by mnat.

## Discovery <span id="how-it-was-discovered"></span>

| Date | Who | What |
| --- | --- | --- |
| March 2016 | rossreed88 | [Asked](https://www.reddit.com/r/UnfavorableSemicircle/comments/4ajzlq/) for "a mosaic of the brill images," and noted that the start of the next row was unknown |
| April 11, 2016 | Tomas F (tomasfra) | [Drew the videos of NIL](https://www.reddit.com/r/UnfavorableSemicircle/comments/4e6onu/) as one pixel each, 50 and 100 to a row: the first known composite. It showed nothing obvious |
| April 18, 2016 | Tomas F | [Drew NIL and BRILL](https://www.reddit.com/r/UnfavorableSemicircle/comments/4fb78z/) at 1,000 to a row, which shows their picture |
| April 20, 2016 | Tomas F | [Drew the frames of one video, LOCK](https://www.reddit.com/r/UnfavorableSemicircle/comments/4fo16c/lock_frames_combined_into_one_image/): "with the width set to 197 pixels, something appears"[@lock-3] |
| April 25, 2016 | piecat | [Published a program](https://www.reddit.com/r/UnfavorableSemicircle/comments/4gd91u/) that does the same as Tomas F's |

LOCK was posted nine months before the method was published, and BRILL two. Their pictures were therefore not made in response to it, whereas HARVEST, GOLDEN and all shapes in space came later and may have been made to be found.

<details class="data" markdown="1"><summary>Composites by Tomas F: links to the originals, and their known faults <span id="tomass-originals"></span><span id="composites-by-tomas-f"></span></summary>

Many of the first composites were made by Tomas F, who kept them on his site:

LOCK ([normal](http://tomasf.se/projects/semi/LOCK_composite.png), [huge](http://tomasf.se/projects/semi/LOCK_composite_huge.png)) · [RELOCK](http://tomasf.se/projects/semi/RELOCK_composite.png) · [REDLOC](http://tomasf.se/projects/semi/REDLOC_composite.png) · [BRILL](http://tomasf.se/projects/semi/BRILL_composite.png) · [BRILL 49999](http://tomasf.se/projects/semi/BRILL49999_composite.png) · [N* BRILL](http://tomasf.se/projects/semi/BRILLN_composite.png) · [MUL](http://tomasf.se/projects/semi/MUL_composite.png) · [LEE, incomplete](http://tomasf.se/projects/semi/LEE_composite.png) · [the original series, by date](http://tomasf.se/projects/semi/numbered_composite_bydate.png) · NIL ([plain](http://tomasf.se/projects/semi/nil/composite.png), [brightness](http://tomasf.se/projects/semi/nil/NIL_composite_brightness.png), [hue](http://tomasf.se/projects/semi/nil/NIL_composite_hue.png), [combined](http://i.imgur.com/AbJboYf.png)) · QUOT ([normal](http://tomasf.se/projects/semi/QUOT_composite.png), [enlarged](http://tomasf.se/projects/semi/QUOT_composite_enlarged.png)) · BRINE ([plain](http://tomasf.se/projects/semi/BRINE_composite.png), [brightness](http://tomasf.se/projects/semi/BRINE_composite_brightness.png), [hue](http://tomasf.se/projects/semi/BRINE_composite_hue.png), [all](http://tomasf.se/projects/semi/BRINE_composite_adjusted.png)) · FEND ([plain](http://tomasf.se/projects/semi/FEND_composite.png), [A](http://tomasf.se/projects/semi/FEND_composite_A.png), [B](http://tomasf.se/projects/semi/FEND_composite_B.png), [C](http://tomasf.se/projects/semi/FEND_composite_C.png)) · FOND ([all](http://tomasf.se/projects/semi/FOND_composite.png), [side A](http://tomasf.se/projects/semi/FOND_composite_A.png), [side B](http://tomasf.se/projects/semi/FOND_composite_B.png)) · [574016](http://tomasf.se/projects/semi/574016_composite.png) · DEPTH ([A](http://tomasf.se/projects/semi/DEPTH_composite.png), [B](http://tomasf.se/projects/semi/DEPTH_composite_alt.png), [C](http://tomasf.se/projects/semi/DEPTH_composite_flipped.png)) · [JALVINSACH](http://tomasf.se/projects/semi/JALVINSACH_composite.png) · [HARVEST](http://tomasf.se/projects/semi/HARVEST_composite.png) · [SLIM](http://tomasf.se/projects/semi/SLIM_composite.png) · [RAPID](http://tomasf.se/projects/semi/RAPID_composite.png) · [BROTHER](http://tomasf.se/projects/semi/BROTHER_composite.png) · [LOCUS](http://tomasf.se/projects/semi/LOCUS_composite.png) · [BREADTH](http://tomasf.se/projects/semi/BREADTH_composite.png)

In four of these pictures red and blue are exchanged: FOND, FEND, 574016 and the numbered videos. JALVINSACH's picture on the community's wiki has the same fault. [[test-log-pictures#which-composites-on-the-wiki-differ-from-the-videos|The comparison with the videos]] lists what else differs. The [STEM](http://www.unfavorablesemicircle.com/wiki/images/9/91/STEM_Composite_by_hellajt.png) composite is by hellajt.

</details>

## Open questions <span id="what-is-unknown"></span>

- What the pictures show, apart from HARVEST's bottom panel, and which originals they were made from.
- Whether each picture was meant as one, or is a calculated pattern.
- Whether videos without a clear row, such as FOLD, hold a picture that the method cannot detect. It fails if neighboring rows are not alike, or if many frames are lost at irregular places.
- The true row length of most seasons of the original series.

## Related pages <span id="find-your-way-around"></span>

- [[making-composites|Making a composite]] describes the tools and the manual method, and [[repeat#pictures-from-colours|Repeating the work]] has a program for any video file.
- The [[clip-wall|wall of clips]] shows series in which each video is one pixel, such as season 4 of the original series [at 68 to a row](/wiki/clip-wall#season-4&w=68).
- [[video-scopes|Video scopes]] shows brightness graphs of the same pictures.
- [[investigation|The history of the investigation]] describes how the method spread.

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- REDLOC was said to repeat without a visible seam. No measurement confirms this.
- Woven pictures were said to have been unknown before December 2026. tomasfra separated those of FOND, and in part those of DEPTH, in June 2016.
- The second pattern of FOND and the second picture of HARVEST were called unknown. Later results describe both.

</details>
