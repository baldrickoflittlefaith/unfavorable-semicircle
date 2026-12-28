---
title: "Test log: dots and woven pictures"
tags: [two pictures in one, method]
order: 8
section: test-log
summary: How to repeat every test on stray dots, dithering, copied columns, and pictures woven together from two others.
filter: Filter the tests on this page
---
Part of the [[test-log]], which explains the status words. Commands run from the project folder ([[downloading#local-paths|the public files that stand for its paths]]).

**Frame colors** means the list `frame-colours`: one average color per frame for each long video, in `viewer/composites/`. **Pictures** means the list `pictures`. Searches for source pictures, and comparisons between pictures, are in [[test-log-pictures]].

## Dots, weaves and copied columns

### Do BRILL B's dots follow the rule of BRILL's dots, and is BRILL's width visible without the 2022 picture?
Yes to both, as far as ten dots can show. BRILL B's dots fit random places and random colors, as in BRILL, and the saved videos alone give a width of 1,000.

**Question:** do the ten ringed dots of [[brill-b|BRILL B]] and those of ordinary [[brill|BRILL]] videos share a rule of place or color? Do the videos alone show the width? How many were posted out of order?

- **Date:** December 25, 2026. **Status:** run once. Criteria were written first; the places and ring colors of BRILL B were already known.
- **Inputs:** the colors of 29,158 videos, their 250,101 dots, the ten dots of BRILL B, and the two times of the files.
- **Method:** likeness of brightness at distances of 1 to 5,000 numbers. Places shared by BRILL B with each video, against 2,000 random sets of ten. For color, whether each dot was stronger than the ground, read from its ring. Place in time against number.
- **Run:** `width.py`, `brill_b_dots.py` and `clocks.py` in `analysis/brill-page/`
- **Result, width:** 1,000 is best (0.855); more than 50 numbers away from it and its multiples nothing passes 0.101.
- **Result, place:** no difference by the marks. At most 2 places are shared with one video; 13 videos share two, and random sets 14.
- **Result, color:** stronger than the ground in red, green and blue in 9, 4 and 4 dots; random colors give 8.8, 5.0 and 5.5. Black and gray dots are excluded.
- **Result, order:** 114 videos are five or more places late, the latest 84. The header time exists only up to 21001.
- **At the limit:** three dots on the edge, as many in 2.9% of random sets.
- **Could not see:** a fine rule, since there are only ten dots. The colors rest on the outline filter, which is very likely.
- **Raw results:** `CHECKS.txt`, `width.txt`, `brill_b_dots.txt` and `clocks.txt` in the same folder

### Are the rings around BRILL B's dots an effect of compression? <span id="are-the-rings-round-brill-bs-dots-an-effect-of-compression"></span>
No. Each of the ten dots is one pixel with an even ring of eight, in which light and dark are exchanged.

**Question:** the dots of [[brill-b|BRILL B]] have borders, which had been taken for damage by compression. mnat [reported](https://github.com/MaheshNat/unfavorable-semicircle) that the borders are the dots with their brightness inverted. Is this so, and does it occur elsewhere?

- **Date:** December 25, 2026. **Status:** run once.
- **Inputs:** BRILL B, all 1,500 frames; first frames of 200 clips each of [[brill|BRILL]] and the original series, of 100 each of CAB, EL, LEE, MUL, NIL and RIA, and of 28 single videos of 50 × 50 pixels.
- **Method:** the brightness of each dot is compared with that of its eight neighbors. A model of an outline filter is fitted.
- **Run:** `rings.py` and `rings2.py` in `analysis/mnat-round2/links/`
- **Result:** seven rings are whole, and three are cut by the edge of the frame. Middle and ring add up to 246 to 255.
- **Result, elsewhere:** of all the other frames only one dot in [[max-tend|MAX TEND]] has such a ring. Compression would give the dots of the other videos rings as well.
- **Result, cause:** a filter that keeps only outlines very likely made them. Its error is 11,785, against 63,463 if the edge lines are filtered too.
- **Failed checks:** the filter does not meet its criterion against a freer model, whose error is 6,606.
- **Raw results:** `rings.txt`, `rings2.txt` and `CHECKS.txt` in the same folder

### Can GOLDEN's dots be turned back into smooth pictures better than by averaging?
Likely yes, by a small amount. An average whose shape is chosen at each place foretells left-out dots better than the best plain average in every part of GOLDEN tested, in four parts of HARVEST and in JALVINSACH. A second program confirmed this for GOLDEN's top left panel, but not for the bottom left. No subject was identified by this test.

**Question:** which estimate of the original shades of [[golden|GOLDEN]]'s panels is best, and is it better than a plain average?

- **Date:** December 24, 2026. **Status:** run once. The criteria were written before any fit; later changes are dated in `CHECKS.txt`.
- **Inputs:** the 2022 copy of GOLDEN, the frame colors of [[dual|DUAL]], [[harvest|HARVEST]] and [[jalvinsach|JALVINSACH]], and the row shifts of `analysis/jalvinsach-whole/`. Places with DUAL's colors and the line of text were left out. In three panels of GOLDEN only the first of the two woven pictures was used.
- **Method:** a fifth of the places was hidden at random, eight times. Each method gave the chance of every dot color at the hidden places, and the score is the mean log likelihood. Settings were chosen on half of the blocks of 32 × 32 pixels and scored on the other half. The methods were plain averages of eight widths, averages that grow only over like places, total variation, averages of like surroundings, and a vote among round and long, thin averages. No trained picture generator was used.
- **Run:** `sh analysis/undither/run.sh PY WORK`. The steps were run one by one; the file as a whole was not.
- **Result, GOLDEN:** the vote, alone or mixed with the others, passes in all seven parts. In thousandths per place it gains 27.5 in the top left (spread between the sets 2.2), 13.7 in the top right (1.6), 4.1 in the bottom left (0.9), 4.5 in the bottom right (0.8), and 13.2 and 6.2 in the even and odd rows of the strip (2.5 and 4.4). The plain averages score −984, −103, −353, −324, −297 and −392.
- **Result, others:** the gains are 46.6, 37.0, 1.4 and 66.5 in four parts of HARVEST, and 4.8 in JALVINSACH with its rows moved back.
- **Result, lost shades:** in GOLDEN no disc of 5 pixels radius is filled with full-strength dots, so white was not cut off over areas of that size. In the bottom left 39 to 48% of the discs hold no dot, depending on the color; differences between the darkest shades are lost there or were never present. In HARVEST's top left panel red is at full strength in 10 to 14% of the discs.
- **Controls:** five made pictures with the brightness of the bottom left panel were drawn as random dots. The true error is 4.2 to 11.0 of 255 levels, against 4.3 to 13.8 for the plain average of the same width. The estimate is better in five of five, once by only 0.01 level, and in four of five against the best width chosen with hindsight.
- **Second check:** `coordinator_check.py`, separate code, uses lit and unlit places only, and a simpler choice among averages in 12 directions. Compared with the round width that is best in hindsight, it gains 4.8 in the top left (spread 0.5), but loses 0.7 in the bottom left (0.4). Its long averages are thinner than the round one that is best there. The gain is thus confirmed for the top left only.
- **Missed its mark:** the error foretold by drawing new dots counts chance only. On the made pictures the true error is 0.4 to 3.1 times as large. The test of whether the dots are random around the estimate cannot decide, since three of five made pictures miss its mark too.
- **Did not work:** a formula for one random number per pixel lowered the score, and the averages that grow over like places were below the plain average in every part of GOLDEN.
- **Changed after looking:** lists of settings were widened after a first try on the choosing blocks. After the scores, extra pictures without the thinnest averages were drawn, since these cause fine hatching that may be the order of the dots.
- **Could not see:** errors in levels for panels other than the bottom left, grays of 40 or less, and the dark red of the bottom right panel inside the strip, which cannot be told from DUAL's. A better forecast of dots does not prove that each visible detail was in the original.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/undither/`

### What are the white streaks in GOLDEN's bottom strip made from?

No source was found for the streaks, and the reason why even and odd rows differ is unknown. The test showed something else: the strip's right half very likely continues the bottom right panel, and its left half is a separate picture that shares nothing with the panel above it.

**Question:** what are the white streaks in the left half of [[golden|GOLDEN]]'s bottom strip made from, and why do even and odd rows show them in different places?

- **Date:** December 24, 2026. **Status:** Run once; the search among pictures was run twice. The criteria were written before measuring, but after enlargements of GOLDEN had been looked at.
- **Inputs:** the frame colors of GOLDEN and [[dual|DUAL]], and the pictures of `analysis/shared-sources/set.npz`. The copy of 2022 was used for the drawings and for one comparison.
- **Method:** only places with a color of 200 or more were used, which leaves out DUAL's dark dots. They were smoothed into a density, for even and odd rows apart. Each candidate was fitted on one part of the strip and scored on another. The candidates were DUAL at every row offset; every panel and picture at scales from 1/4 to 4 on each axis, slanted, flipped and turned; one set as the other set moved or stretched; and the panels above, continued downward.
- **Run:** `sh analysis/golden-strip/run.sh`
- **Results, streaks:** DUAL foretells them with a [[words#term-match-correlation-or-likeness|likeness]] of 0.05 at most, and shuffled DUAL with 0.03. No picture reaches the criterion of 0.6 in both directions: the best is 0.41 for the even rows and 0.30 for the odd ones. The odd rows are not the even rows moved: the best such rules score 0.60 to 0.83, where 0.77 in both directions was required.
- **Results, panels:** the 6 to 12 rows on each side of the strip's upper edge have a likeness of 0.57 to 0.70 in the right half. Inside the bottom right panel the middle value is 0.53 to 0.64. In the left half the likeness is 0.03 or less, and inside the bottom left panel 0.80 to 0.88. The share of bright places falls from 24% to 9% at column 384, where the panels meet.
- **Controls:** 19 of 24 planted copies, drawn with the strip's own density of dots, were found at the right place. Planted moves of the even rows were recovered with 0.96 to 0.98.
- **Second check:** `coordinator_check.py`, separate code, compares the 8 rows above and below row 675. The right half gives 0.58, where the middle value inside the panel is 0.50, and none of 341 sideways shifts does as well. The left half gives −0.08, against 0.85 inside its panel.
- **Missed its mark:** the right half beats 92 to 96% of sideways shifts, not 99%. The panel itself meets that criterion at only 18 to 33% of its own places.
- **Added after looking:** the bands lie 70 to 72 columns apart, and those of the odd rows 21 to 23 columns further left, about a third of the spacing, in all parts of the strip. Fine stripes sampled by the rows would, in the simplest case, give half the spacing.
- **Changed after looking:** the first search used steps of scale that were too coarse and found one of the first seven planted copies. A refining step was added for real and planted pictures alike.
- **Could not see:** a source that is not held, a bent copy, a slant above 2.5, or a copy reduced to less than a fifth. Five of the 24 planted copies were missed, two of them cut from BROAD. A picture made of two overlaid pictures was not tested.
- **Correction, December 25, 2026, layout:** BROTHER, and very likely CLEAN, leaned in the set used here. Repeated with [[test-log-pictures#were-pictures-laid-out-wrongly-in-the-set-that-many-tests-used-and-which-answers-change|the corrected layout]], the answer is the same.
- **Raw results:** `CHECKS.txt`, the `.txt` files and the `.tsv` files in `analysis/golden-strip/`. The files ending in `-first.tsv` are the first, coarser run.

### Does the video format change the dots, and with them the comparison with the disputed accounts?
Where dots are seen, the format does not change them. YouTube's MP4 copies of accepted videos have as many dots as the WebM copies, and as many dark ones. However, a copy can lose all its dots, as BRING's MP4 has, so "no dots" is not certain for the disputed videos that show none.

**Question:** the disputed videos with dots are held only as MP4, the accepted long ones mostly as WebM. [[test-log-dots#which-videos-have-dots-and-were-they-there-to-make-files-differ|The comparison of dots]] did not notice this. Could the format turn many dots, dark and light, into two or three light ones?

- **Date:** December 24, 2026. **Status:** run once. The prediction for the pairs was written before running. The second part, on videos without dots, was added after BRING's result was known.
- **Inputs:** DUAL 5 and 9 and BROAD 4, 6 and 9 in both of YouTube's formats; 574016 and CULLET, accepted and held as MP4; PORT, RUN, CFO, FORM 0, FMI and REVI, disputed; BRING in both formats; NEO, NODE, DIFF, GEN and AZO.
- **Method:** the rule for a dot is that of the older second check, unchanged. If the format made the difference, the MP4s of accepted videos would have under 4 dots a picture and under 5% dark ones.
- **Run:** `python3 -B analysis/dots-formats/formats.py` and `none.py`
- **Result, pairs:** DUAL 5 has 4.2 dots a picture in the WebM and 5.3 in the MP4, 42 and 43% of them dark. DUAL 9 has 4.6 and 5.6, 81 and 78% dark. Of the light dots in the WebM 71 and 75% are in the MP4, of the dark ones 67 and 79%. The format does not spare one kind.
- **Result, MP4 against MP4:** the accepted 574016 has 5.1 dots, 61% dark, and CULLET 5.4, 15% dark. The six disputed ones have 2.0 to 2.9, 0 to 5% dark.
- **Result, no dots:** BRING has 3.8 dots a frame in the WebM and 0.02 in the MP4, although both spend about as much data on a frame (426 and 322 bits). NODE, DIFF and GEN have 266 to 408 bits a frame and faint remains like those in BRING's MP4. NEO and the AZO videos tested have 314 to 397 bits and almost no remains.
- **Conclusion:** the difference in number and shade is one of the videos, not of the format. That NODE, DIFF and GEN had no dots cannot be claimed. For NEO and AZO it is likely.
- **Could not see:** BROAD has too few plain frames of middling brightness to count. No disputed video with dots is held as a WebM. Accepted videos listed as without dots and held only as MP4, such as POINT, are open to the same doubt.
- **Raw results:** `formats.txt` and `none.txt` in `analysis/dots-formats/`; `bring_dots.txt` in `analysis/least-known/`

### Are the striped rectangles in HARVEST and NODE pieces of other videos?

No source was found for either rectangle among the videos held. The one in HARVEST is very probably not an unaltered piece of any list of 3D points held, because its colors follow a rule that none of those lists follows.

**Question:** are the rectangles in [[harvest|HARVEST]] and [[node|NODE]] unaltered pieces of another video's picture, as [[test-log-dots#is-the-rectangle-in-goldens-top-right-panel-a-piece-of-dual|the one in GOLDEN is of DUAL]]?

- **Date:** December 23 and 24, 2026. **Status:** Run once after corrections. The criteria were written first, in `CHECKS.txt`; the search with fixed saturation was added after the rectangle's colors were seen.
- **Inputs:** HARVEST at 700 to a row, NODE at 699, GOLDEN at 769, DEPTH's composite, and the frame colors of 119 sequences (34.7 million frames), with the columns of the known pictures among them.
- **Method:** the rectangle was laid on each sequence at every 48th frame, with every second row step from 50 to 3,000 frames and every fourth up to 12,000, in both directions, and the best places were then refined. The row length of the source need not be known. The place was chosen on one half of the rows and scored on the other. The search was repeated with the colors refitted, and for HARVEST with every source given the same fixed saturation. Known pictures were also compared in 8 turns and at sizes from 1/4 to 1.
- **Run:** `rects.py`, `colours.py`, `resized.py`, `lists.py` (then with `sat`), `pictures.py`, `windows.py` and `second.py` in `analysis/flags/`. The first lines of each give its command.
- **Result, GOLDEN (control):** DUAL was found without being named, with 769 to a row, at 2.9 levels and 3.1 on the unused half.
- **Result, HARVEST:** the nearest places differ by 21 to 28 levels, and by 52 to 57 on the unused half. With fixed saturation they differ by 18 to 26, and 52 to 60.
- **Result, NODE:** 43 to 50 levels, and 101 to 113 on the unused half.
- **Also found:** in HARVEST's rectangle the lowest of red, green and blue is 0.14 times the highest plus 7.8, to within 1.6 levels. Only hue and brightness vary.
- **Second check:** `second.py` finds the same rule in DEPTH's separately encoded copy, to within 0.9 levels. The closest of 7,647 windows from ten lists is 2.3 levels off such a line.
- **Third check:** `lead_check.py` finds the rule again in HARVEST: 0.141 times the highest plus 7.7, to within 1.47 levels. It takes 300 stretches of the same size from each of 11 lists. Most lists never vary as widely as the rectangle. Where they do, in CULLET, DIAGONAL and FEND, the least distance from a line is 2.8, 8.6 and 15.3 levels.
- **Other windows:** 38,258 blocks of 16 × 16 pixels were compared with the other pictures and the lists. Only the known copies were found: GOLDEN and DUAL, HARVEST and DEPTH.
- **Controls:** of windows planted by this project, the right row step was found in 7 of 8 with unaltered colors, in 14 of 16 with fixed saturation, and in 3 of 8 with hue and saturation changed. Only 4, 6 and 0 of them passed every criterion.
- **Rival:** stripes made separately in colors of one saturation would also have no source. A plain gradient does not explain the detail inside the rows, which HARVEST and DEPTH share (likeness 0.75 to 0.98).
- **Could not see:** a piece whose hue was changed ([[test-log-dots#does-harvests-striped-rectangle-follow-the-brightness-of-another-video|searched for later]] by brightness alone, without a find), one that was shrunk by an uneven factor, or a source that is not held. NODE's rectangle has 44 rows and strong noise, so its result is weaker: the noise inside its rows is about 50 levels, where the limit was 6 and the planted pieces had 3. If the noise was added in NODE, the true source would have been missed.
- **Correction, December 25, 2026, layout:** BROTHER, and very likely CLEAN, leaned in the set used here. Repeated with [[test-log-pictures#were-pictures-laid-out-wrongly-in-the-set-that-many-tests-used-and-which-answers-change|the corrected layout]], the answer is the same.
- **Raw results:** the `.txt` files in `analysis/flags/`. `lists-first-run.txt` and `pictures-first-run.txt` are faulty runs, kept for the record.

### Does HARVEST's striped rectangle follow the brightness of another video?
No source was found. By brightness alone, HARVEST's striped rectangle fits none of the 165 lists of colors searched: on the rows not used for choosing the place, it does no better than its own rows in a false order. In the same search 20 of 24 pieces planted with changed colors were found.

**Question:** do the rows of [[harvest#the-striped-rectangle|HARVEST's striped rectangle]] follow the brightness of a stretch of another video? [[test-log-dots#are-the-striped-rectangles-in-harvest-and-node-pieces-of-other-videos|The earlier search]] compared colors, and hardly recognized a piece whose hue had been changed.

- **Date:** December 26, 2026. **Status:** run once in full, after a fault in the input was mended. The criteria were written first and not changed.
- **Inputs:** 99 × 74 pixels of the rectangle in HARVEST and in [[depth|DEPTH]]'s separately encoded copy. As sources, 376 files with one color per frame, joined into series, and the columns of the known pictures: 165 lists with 89 million colors. HARVEST and DEPTH were left out as sources.
- **Method:** every color was reduced to the highest of red, green and blue, which a change of hue or saturation leaves as it is. The rectangle was laid on every list with row steps from 50 to 12,000 frames, forward and backward, also between two rows. The place was chosen on the odd rows, by the order of the row averages (A) or by the detail inside the rows (B), and scored on the even rows.
- **Run:** `python3 -B analysis/harvest-stripes/stripes.py SCRATCH known`, then the same with `harvest`; `figure.py` draws the picture
- **Criterion:** on the even rows, a [[words#term-match-correlation-or-likeness|likeness]] of at least 0.95 for the averages and 0.3 for the detail in both copies, and more detail than in all 20 controls.
- **Result:** not met. The best place by the averages, in [[fend|FEND]], has 0.671 for the averages and 0.066 and 0.040 for the detail. The best by the detail, also in FEND, has 0.703, and 0.188 and 0.191.
- **Control, rearranged:** the rectangle's rows in 20 false orders, moved in blocks of 11, reach 0.740 for the averages and 0.226 for the detail on the even rows. On the odd rows, used for choosing, the best averages are 0.878 for the true order, 0.858 at most for the false ones, and at least 0.981 for the planted pieces found.
- **Control, known case:** [[test-log-dots#is-the-rectangle-in-goldens-top-right-panel-a-piece-of-dual|GOLDEN's rectangle]] led to DUAL, which was not named to the program, with 0.993 and 0.886.
- **Control, planted:** 24 pieces of eight videos had their hue, saturation and contrast changed and noise added. All 24 led to the right list and row step and met the criterion. Four of them count as not found, because their place was off by more than the width allowed beforehand; 18 were required. Of 8 further pieces whose highest color value was changed as well, 6 were found.
- **Failed checks:** the first run on HARVEST is void. Its input had empty places where the second picture is woven in, which showed as a difference of 38 levels from DEPTH, where 1 is right. All parts were run again from the videos' own lists. Three faults of the program were found on trial pieces before the criteria were applied.
- **Rival:** stripes made separately, for example with a gradient, would have no source either. The test cannot tell the two apart.
- **Could not see:** a source that is not held; a negative; a piece resized by an uneven factor, or turned by other than a quarter turn; quarter turns outside the known pictures; row steps under 50 or over 12,000 frames; a piece under strong added noise. The rectangle in [[node|NODE]] was left out, because 85% of its highest values are at 250 or more of 255.
- **Raw results:** `CHECKS.txt`, `known.txt`, `harvest.txt`, `trial.txt`, and the void or repeated runs `harvest-faulty-input.txt` and `known-first-run.txt`, in `analysis/harvest-stripes/`

::image analysis/harvest-stripes/places.png | The striped rectangles of GOLDEN and HARVEST, each beside the best place found by the averages, in brightness only. GOLDEN's returns in DUAL down to single pixels. HARVEST's shares only the dark upper part and the lighter lower part with the place in FEND

### Is the rectangle in GOLDEN's top right panel a piece of DUAL?

A dim striped rectangle in GOLDEN's top right panel is an unaltered piece of DUAL's picture. Every pixel of it agrees with DUAL to within a few brightness levels.

**Question:** what is the rectangle in even rows 0 to 102 and odd columns 643 to 767 of [[golden|GOLDEN]]?

- **Date:** December 23, 2026. **Status:** Run once, and checked by a second script. The rectangle was noticed while GOLDEN's page was rewritten.
- **Inputs:** GOLDEN's frame colors, 769 to a row, and the 2022 picture of GOLDEN. [[dual|DUAL]]: every second frame of its ten videos joined, 769 to a row.
- **Method:** the upper 26 rows of the rectangle were laid on DUAL at every place, with row and column steps of 1 and 2, flipped or not. The best place was then scored on the lower 26 rows, which had not been used.
- **Run:** `nice python3 -B analysis/golden-page/rectangle.py`
- **Comparisons:** 3,745,040 places.
- **Result:** the best place differs by 0.76 levels of 256 on the upper half and by 0.76 on the lower. The middle of all places is 50.7. In the lower half all pixels lie within 6 levels. GOLDEN (row, column) is DUAL (row + 19, column − 154), without a flip.
- **Second check:** `lead_check.py` uses the video's colors alone and first shows that the rectangle is not flat: its colors range from 10 to 129. The likeness is 0.987 and the difference 3.0 levels. The place is the best of 857,808, with DUAL flipped included. The best place at least 8 pixels away lies on the same rows and has 0.964 and 4.3 levels, because DUAL changes slowly along a row. The other pixels in the same area differ from DUAL by 64 levels or more.
- **Rival:** both could come from a third picture, which was not published. The test does not separate this from a copy of DUAL.
- **Could not see:** why the piece is there. Other pieces of this kind may exist: the [[test-log-dots#are-the-other-woven-in-pictures-made-from-pictures-we-hold|wide search]] for sources missed this one.
- **Raw results:** `rectangle.txt` and `lead_check.txt` in `analysis/golden-page/`

### Are the dots in GOLDEN, HARVEST and JALVINSACH dithering?

Dithering imitates many shades with dots of a few colors, and each method leaves its own pattern. This test compared the speckled parts of three pictures with the known methods. One part of GOLDEN matches random dots in eight pure colors; no method could be named for the others.

**Question:** were the speckled panels made by dithering, and by which method?

- **Date:** December 23, 2026. **Status:** Run once. The criteria were written first, after looking at the pictures. The widening of HARVEST and the DUAL places were checked with a separate script.
- **Inputs:** `june_22_GOLDEN_version.png`, and the frame colors of [[harvest|HARVEST]], [[jalvinsach|JALVINSACH]], [[rapid|RAPID]] and [[dual|DUAL]].
- **Method:** average the dots into a smooth picture, dither it again with 20 methods (random, Bayer, halftone, blue-noise mask, ten kinds of error diffusion, over-sharpening) and up to 4 palettes, and compare how often neighbors are both lit. Settings are chosen on half the squares and scored on the other half.
- **Run:** the scripts in `analysis/dithering/`, with `methods.py real` and `methods.py made` for the main test.
- **Result:** [[golden|GOLDEN]]'s bottom left is random dots in 8 pure colors, with one random number per pixel (gap 0.046, next best family 0.111). No other panel passes. On 60 made pictures the right family was named 60 times.
- **Also found:** HARVEST is 700 wide with one column in every 14 repeated. These are [[test-log-dots#which-other-pictures-are-two-woven-together|more likely repeated frames]] than a widened picture. Every 15th is then a copy (none of 16,930 lit pairs differ by over 30 levels). GOLDEN and HARVEST's top left hold a second picture on every second pixel of every second row. 560 of 571 matches with DUAL are on those places. In JALVINSACH, dim dots fill 6.0% of the even rows and 0.9% of the odd ones, and the bright ones lean slightly the other way, which looks like two layers (`dotted.txt`).
- **Second check:** `lead_check.py` finds exactly 50 copied columns in HARVEST, 15 apart. The next most alike pair differs in 47% of its lit places. In GOLDEN, 570 of 590 matches with DUAL are on the grid. With DUAL slid by 5,000 points, 24 match.
- **Changed after looking:** the grid, the DUAL places and the noise in HARVEST were added after looking.
- **Could not see:** panels with drawn lines or two layers are harder than the made pictures, so "no method shown" does not rule dithering out. The program used is unknown.
- **Raw results:** the `.txt` files in `analysis/dithering/`. For HARVEST use the ones ending in `-harvest700`.

### Which videos have dots, and were they there to make files differ?

Most videos carry a few stray dots. In 2016 tomasfra suggested that they stop YouTube from refusing a video as a copy of an earlier one. The missing copies fit that idea, but long videos, which needed no such protection, have dots too. The disputed accounts draw their dots differently from the accepted ones.

**Question:** which videos have stray dots, how many and what kind, and does that fit tomasfra's idea that they stop YouTube refusing copies?

- **Date:** December 23, 2026. **Status:** Run once. Criteria written before measuring. Comparing on dark frames, and the dots' whiteness, were added after looking.
- **Inputs:** 3,143 files from 107 series and one-offs; the color, dot and sound of all 77,417 first-channel videos; 17,728 files of Twitter clips, three of them duplicates.
- **Method:** a dot is a pixel over 10 levels from the background and over 0.3 of the strongest pixel near it. Count dots, and the share darker than the background. Then count pairs with the same color and sound, against shuffled sounds.
- **Run:** `survey.py`, `measure.py`, `compare.py`, `pairs.py`, `twitter.py`, `extra.py` and `figure.py` in `analysis/dots-survey/`. Each file's first line gives its use.
- **Result, kinds:** one black dot until February 5, 2016, about ten mixed ones from February 14. 22 of 24 long plain accepted videos or series have dots, and [[test-log-dots#does-the-video-format-change-the-dots-and-with-them-the-comparison-with-the-disputed-accounts|BRING too, in its WebM copy]], which makes 23. The second Twitter account and third channel have mostly 0 to 5 dots, nearly all light, or none.
- **Result, copies:** pure black pairs with the same sound: 0, luck 16.5. Same color and dot place: 2, luck 77. Same color, any place: 358,892, luck 358,856. BRILL: 915,749, luck 915,979. In the April 10 series all 1,100 pairs with the same color and sound are identical.
- **Second check:** `lead_check.py` counts dots by another rule on backgrounds of middling brightness. In seven accepted videos 15 to 48% of the dots are darker than the background, and 2 to 4% of the lighter ones are close to white. In eight disputed ones 0 to 5% are darker, and 30 to 84% of the lighter ones are close to white. 6 to 18% of the disputed pictures have no dot, against 0 to 2%.
- **Exceptions:** two silent black videos in season 22 are identical.
- **Failed first:** `videos.csv` and `tab.npz` are in different orders after season 10. Pairing them by row gave false results, which were thrown away.
- **Could not see:** dots close to the background's brightness, most of their color, and whether the script or YouTube dropped the copies. Whether the places of the dots draw something was [[test-log-dots#do-the-stray-dots-of-the-long-videos-added-up-draw-a-picture-or-a-word|tested later]]; JALVINSACH, "unclear" here, has them in a narrow band.
- **Raw results:** `CHECKS.txt`, `survey.tsv`, `compare.txt`, `pairs.txt`, `twitter.txt`, `extra.txt`, `series.tsv` and `lead_check.txt` in the same folder

### Do the stray dots of the long videos, added up, draw a picture or a word?
No picture or word was found, where eight of eight hidden in made videos were. In JALVINSACH the dots form a plain band: from frame 901 to the end nearly all of them lie in three of the 50 rows.

**Question:** most long videos carry a few [[how-it-was-made#what-was-added-or-changed|stray dots]] on each frame. If the places of all dots of a video are laid over each other, is there a picture or a word?

- **Date:** December 26, 2026. **Status:** run once, with measure, limits and rule written before any real map was judged. The part on the band was added after the result.
- **Inputs:** 135 videos of 50 × 50 pixels from 20 series and single works of the [[second-channel|second channel]], each in two copies by YouTube, MP4 and WebM: 15.4 million frames with 108 million dots in the WebM copies. Four videos of [[locus|LOCUS]] and three of [[moth|MOTH]] were taken, and of the other series all that are held in both formats.
- **Method:** a dot is a pixel over 10 levels from the ground and over 0.3 of the strongest near it. Up to 100,000 frames, spread evenly over the video, give a map of dots at 2,500 places. The map is evened by rows, columns and the blocks of the coding, and the average map of the other series is taken away. The measure is how often the 200 fullest places touch each other. A hit must be above the limits in both formats, in the whole and in six halves: odd and even frames, odd and even stretches, first and second half.
- **Run:** the commands in `analysis/dot-maps/commands.txt`
- **Gate:** 38 videos made by this project, with the ground of real ones, ten dots a frame, and coded about as strongly as YouTube's. All eight new drawings and words, each in 5% of the dots, were found. None of 30 videos without a drawing gave a hit.
- **Result:** of 77 maps, 65 of single videos and 12 of series added up, 76 show nothing. Their whole values are 0.34 to 0.86 in MP4 (limit 1.06) and 0.52 to 0.83 in WebM (limit 0.81, exceeded only by [[dual|DUAL]] 9, whose MP4 stays far below). [[jalvinsach|JALVINSACH]] has 2.03 and 2.57.
- **Result, JALVINSACH:** on the first 900 frames the dots lie anywhere, 9 in 10 of them outside rows 24 to 28, as even dots would. From frame 901 on, in the WebM copy, none of 3,488 strong dot pixels in the next 400 frames does. Over the whole video 97% (WebM) to 99.9% (MP4) of the strong dot pixels on black frames lie in rows 25 to 27, and 94% to 96% on colored frames. Along the band every column is used about equally, so that there are no letters in it and no fixed grid of braille signs with gaps.
- **The first 900 frames** are the colors of [[574016]]. Laid over each other, the two agree to 0.1 levels in the ground, but their dots do not: 19 pixels are shared, where chance gives 18. The dots were therefore drawn anew.
- **Controls:** no hit in [[lock|LOCK]] and [[n-brill|N* BRILL]], whose dots are known to be even, and none after the dots of each stretch were moved together by a random step.
- **Failed checks:** by the letter of the rule JALVINSACH's hit does not count. It was to hold in the brighter and in the darker half of the stretches, and nearly all stretches of this video are black. The separate count on black and colored frames replaces this condition and was made afterward. The controls LOCK and N* BRILL are weak: LOCK has five dots to a place, and N* BRILL shows each picture for many frames, so that a drawing laid into it by this project was not found.
- **Weaker for three series:** the gate's drawings were also laid into the real counts. In MOTH and [[rapid|RAPID]] the MP4 copies, written by Google in 2020 and 2021, have a grain that hides them (0 of 8), and only the WebM copies show them (8 of 8). For these two the answer rests on one format. In a single [[fond|FOND]] video 3 of 8 were found, in all eight added up 7 of 8.
- **Could not see:** a drawing in less than about 5% of the dots or in a small part of a video; an area merely without dots; an order in the sequence of the dots; the other 52 MOTH and 12 LOCUS videos. For straight lines across the whole frame, which the measure removes, the plain totals of rows and columns were compared: only JALVINSACH stands out.
- **Reconciled:** RELOCK's dots had seemed to [[test-log-letters#dot-positions-as-data|crowd in the top row]]. They do so only in the WebM copy (1.39 times the average row) and not in the MP4 (1.02), so this is an effect of compression. The [[test-log-dots#which-videos-have-dots-and-were-they-there-to-make-files-differ|survey of the dots]] had listed JALVINSACH's as very uneven without following it up.
- **Raw results:** `CHECKS.txt`, `gate.txt`, `real.txt`, `planted.txt`, `band.txt`, `switch.txt` and `same574016.txt` in the same folder

::image analysis/dot-maps/jalvinsach-band.png | JALVINSACH, from left to right: frame 420, all dots of frames 1 to 900 added up, frame 1,001, and all later dots added up

::image analysis/dot-maps/made-by-us.png | A video made by this project, with a word in 5% of its dots, MP4 left and WebM right. No real video shows anything of this kind

### What are the dots in BRILL videos?

Each BRILL video carries small colored dots. This test asked whether their number, places or colors follow the title, the letter, the picture or the next video. There are ten in each, random in place and color, and no link was found, so they do not appear to carry a message.

**Question:** are the number, places and colors of the dots in [[brill|BRILL]] videos random, or do they depend on something?

- **Date:** December 23, 2026. **Status:** Run once. Criteria were written first. The shuffles were changed once, after the files turned out to be coded differently from BRILL 21002 on.
- **Inputs:** all frames of the 29,158 BRILL videos up to 29273, and up to 300 videos of each other numbered series.
- **Method:** average the frames. A dot is a pixel over 10 levels from the background and at least 30% as strong as its neighbors. Compare number and colors with simulated random dots put through the same kind of compression. Test places and shades against number, letter, background, picture and next video by shuffling. Then repeat for eight groups of dots, such as the brightest in each video.
- **Run:** `run.sh` in `analysis/brill-dots/` lists every command. The steps were run one at a time, not through the script.
- **Comparisons:** 347: 69 for links, 6 for another picture, 272 for the groups.
- **Result:** ten dots, opaque, at even places (0.997, where 1 is even), with red, green and blue each random. No link to number, letter, place in the picture or next video. Place explains 1.60% of the shade, and chance gives 1.62%. No two videos share more than four places.
- **Second check:** `lead_check.py` counts dots by another rule in 300 dark videos after 21002. 95 show ten, 123 nine, and none more than ten.
- **Passed the limit:** 13 comparisons, all about background, smudges or how much color survives. Compression explains them: most also appear in simulated random dots, and the rest fade when smudges are removed or in the later, better files.
- **Missed its mark:** over the whole series the count varies more than simulated (variance 2.21 against 1.80). In the later files it matches (1.16 against 1.27).
- **Also found:** from BRILL 21002 the files are coded differently (H.264 Main instead of Constrained Baseline, about 66,600 bytes instead of 50,000) and keep far more color in the dots. [[test-log-files#why-do-the-brill-files-change-at-21002|They are another of YouTube's copies]]. Tests on the dots' shades should treat the two parts separately. CAB shows ten dots in 92% of its videos. RIA, EL and LEE also most often show ten. NIL, POINT, FMI and April 10 have none.
- **Changed after looking:** the simulated compression for the earlier files was fitted to the real shades. For the later files only a cap on its quality step was carried over.
- **Could not see:** rules that scramble their output, such as encryption. A simple rule would show if 0.2 to 5% of the dots followed it, depending on the rule.
- **Raw results:** the `.txt` files and `dots.npz` in the same folder

### The dots in MWire's picture of lost BRILL videos

MWire saved one picture described as combining 996 BRILL videos, all since lost. This test read 1,045 dot positions from it. They are spread much like the dots in the surviving videos, but none can be assigned to a particular video. **Later result, December 25, 2026:** [[test-log-dots#does-the-long-brill-49999-show-the-dots-of-the-lost-brill-videos|the long BRILL 49999]] shows the dots of each lost video, and the picture holds only about 31810 to 32085.

**Question:** can the dots be read off the picture, and are they like the dots in the [[brill|BRILL]] videos held?

- **Date:** December 23, 2026. **Status:** Reading the picture: repeated, identical. The rest: run once. Criteria written before the dots were read, and changed once, before any comparison, when real BRILL videos turned out to have up to ten dots and not one.
- **Inputs:** `sources/web-finds/imgur/BcV2zCW.png`, and frame 31 of the 29,158 BRILL videos up to 29273.
- **Method:** fit a 50 × 50 grid and note which places hold a dot. A real dot is a pixel over 20 levels from the background. Compare with blocks of consecutive real videos that fill as many places: spread over columns and rows, touching neighbors, share on the edge, and overlap with other blocks.
- **Run:** `read.py`, `real.py`, `extra.py`, `compare.py`, `after.py` and `figure.py` in `analysis/brill-lost-dots/`. Each file's first line gives its use.
- **Comparisons:** 10: five measures, for all places and for the sure ones. Outside the middle 99% of real blocks counts as different.
- **Result:** 1,045 places, 800 of them sure. 9 of 10 comparisons are inside the range of real blocks. The places cannot be tied to video numbers, letters or background colors.
- **Passed the limit:** the sure dots lie on the edge too often (11.4%, real blocks 6.3 to 10.2%). Dots look bigger at the edge of the picture, so more of them count as sure.
- **Missed its mark:** 82% of separate blobs sit on a grid place, not 90%, because touching dots merge. Of blobs up to 8 pixels across, 98% do (split made afterward).
- **Also found:** BRILL videos have up to ten dots each, 97% of them lighter than the background. `dx`, `dy` and `depth` in `analysis/layout/tab.npz` hold the darkest pixel, so they are wrong for BRILL. No published test used them for BRILL.
- **Second check:** `lead_check.py` counts pixels that stand out in 60 BRILL videos, early and late in each. The middle count is 10. Compression smudges push some higher.
- **Could not see:** how many videos the picture really holds. It fills as many places as about 171 videos do, and 996 would fill nearly all 2,500. No held video is in it, so the reading has no direct check.
- **Raw results:** `CHECKS.txt`, `read.txt`, `extra.txt`, `compare.txt`, `after.txt`, `lost-dots.csv` and `real.npz` in the same folder

### Which other pictures are two woven together?

Part of GOLDEN is two pictures in alternate pixels. This test looked for the same in every other picture. FOND is two pictures in alternate columns. JALVINSACH was taken for two in alternate rows, but [[test-log-sizes#is-jalvinsach-one-picture-1000-pixels-wide|is one picture 1,000 wide]]. The test also corrected an earlier claim: HARVEST was not widened, but holds repeated frames.

**Question:** were other pictures woven like [[golden|GOLDEN]], or stretched as [[harvest|HARVEST]] was thought to be?

- **Date:** December 23, 2026. **Status:** Run once. The first criteria were written before measuring. The tests that settled FOND, JALVINSACH and GOLDEN's stripes were added after looking.
- **Inputs:** frame colors of 28 versions of the pictures at their true sizes, including the GOLDEN, LOCK and BRILL posted in 2022. Stabilitory Newing was left out.
- **Method:** compare pixels by row and column number, in twos, threes and fours. Look for rows or columns that copy their neighbors, and for frames that repeat at even steps. Pull the woven ones apart and compare each part with every other picture.
- **Run:** `python3 -I analysis/speckle/build.py PICS.npz`, then the scripts in `analysis/weaves/`. Each has its command at the top or in `CHECKS.txt`.
- **Result:** two more appeared to be woven; for JALVINSACH [[test-log-sizes#is-jalvinsach-one-picture-1000-pixels-wide|this was an error]], caused by half the true width. At that width [[jalvinsach|JALVINSACH]] seems to have one picture on even rows and another on odd rows (rows two apart agree at 0.84 and 0.60, neighbors at 0.14 or less). [[fond|FOND]] alternates by column (0.90 and 0.87 against -0.70 or less). No others were found.
- **Also found:** the stripes in the second picture of GOLDEN's top right are [[dual|DUAL]]'s rows, in place. One brightness level sorts 186 of 188 rows, and none of 394 other shifts does as well.
- **Corrected:** HARVEST was probably not widened. It was made at 14 pictures a second and saved at 15, so every 15th frame is a repeat. The pixels alone cannot tell the two apart, because 750 is a multiple of 15. The stray dots can. In `analysis/harvest-page/frames.py`, each repeated frame shares all its dots with the frame before (1.000), and other neighbors share 0.4%. The frames were therefore repeated after the dots were added, which is a change of speed.
- **Second check:** `lead_check.py` counts lit pixels in squares, line by line. FOND's columns: 0.98 and 0.95 two apart, 0.30 to 0.40 for neighbors. JALVINSACH's rows: 0.63 and 0.48 against 0.18 or less. LOCK, RELOCK, BROTHER and RAPID score 0.96 or more both ways.
- **Did not work:** inside a row, GOLDEN's stripes do not follow DUAL's pixels unless DUAL is flipped, as in the next entry. Apart from DUAL, no second picture matched a known one.
- **Could not see:** copied columns in pictures that hardly change along a row, such as STEM and MOTH. The search for moved copies is weak for striped pictures.
- **Raw results:** the `.txt` files in `analysis/weaves/`

### Is a second picture woven into LOYAL?
In the top left quarter of [[loyal|LOYAL]] the even and the odd rows differ from top to bottom. This entry took them for two different pictures; [[test-log-dots#are-the-two-kinds-of-row-in-loyal-two-pictures|a later test]] leaves this open and leans toward one picture with two tints. The even rows are bluer, the odd ones redder, in the same order from top to bottom. The other three quarters show no such weave. Neither half was recognized in another picture.

**Question:** is a second picture woven into LOYAL, as in [[fond|FOND]], [[harvest|HARVEST]] and [[golden|GOLDEN]]?

- **Date:** December 25, 2026. **Status:** run in four rounds. The marks of the first round were written before measuring; those of the later rounds were written after the top left quarter had been seen to alternate, and each before its own run.
- **Inputs:** the 65,536 frame colors of LOYAL without the repeated first frame, 256 × 256, in four quarters of 128 × 128. Known woven: FOND, GOLDEN's bottom right, HARVEST's top left. Known plain: LOCK, BROTHER, RAPID, CLEAN, HARVEST's bottom.
- **Method:** compare rows and columns one to six apart; compare the mean colors of even and odd lines; look for one pixel of four that differs, as in GOLDEN. The rival is repeated sharpening, which also makes neighbors unlike each other.
- **Run:** `python3 -I analysis/speckle/build.py PICS.npz`, then `PYTHONPATH=analysis/small-picture-leads python -B analysis/small-picture-leads/NAME.py PICS.npz` for `loyal_weave`, `loyal_lines`, `loyal_rival` and `loyal_last`, and `figures.py`
- **Result, top left, rows:** rows two apart have a likeness of 0.157, neighbors -0.124, rows three apart -0.040. FOND's columns give 0.278, -0.193 and -0.170. Neighbors are below 0 in all 8 bands of 16 rows. Even rows have 35.8 levels less red (all 8 bands) and 22.0 levels more blue (6 of 8).
- **Result, fixed order:** the color difference learned in one half of the quarter names the even rows in 26 of 32 groups of four rows in the other half (24 asked, chance 16). Within the upper and the lower pattern of 64 rows it names 13 and 14 of 16.
- **Result, the rest:** the columns of the top left and both directions of the other quarters show neighbors more alike than lines two apart (0.155 to 0.363 against 0.061 to 0.310). No quarter has one pixel of four that differs.
- **Pulled apart:** each half has 64 × 128 pixels. The highest likeness with the other half, the other quarters or 28 versions of the other pictures is 0.13, and nothing exceeds its own luck by more than 0.02.
- **Control:** 1,200 pieces of plain pictures were sharpened 5 to 60 times in many ways. 3 (0.25%) reach the evenness of order and the strength of alternation of the top left together; one alone is reached by 12.8% and 5.1%. The one-of-four test found 12 of 12 planted quarters.
- **Rival:** one picture whose rows were given two different tints before it was sharpened, or the two fields of a video picture, would look the same. The likeness of the two halves (0.07, equal to luck) speaks against one picture, but sharpening can destroy it.
- **Failed checks:** the first test found only 7 of 12 planted weaves of LOYAL's own quarters and did not pass FOND, so it could not have given a "no". A block test in the second round could not give any other result than chance and is void. The first set of sharpened pictures held two unsuitable ones and was replaced. BROTHER passed the one-of-four test although it is plain.
- **Could not see:** weaves of two pictures of the same color whose rows are as rough as LOYAL's; for the three other quarters "no" therefore means no weave as strong as the one in the top left.
- **Seen by the way:** the even and odd rows of BROTHER differ by 6 levels throughout. In the bottom right quarter the columns have a border at every 16th place (4.8 deviations, both halves), which may be a trace of compression.
- **Raw results:** `CHECKS.txt`, `loyal_*.txt`, `loyal-rows-apart.png`, `loyal-top-left-even-rows.png` and `loyal-top-left-odd-rows.png` in `analysis/small-picture-leads/`

### Are the two kinds of row in LOYAL two pictures?
It is open whether the even and the odd rows of [[loyal|LOYAL]]'s top left quarter are two pictures. A program that tells such cases apart gives two pictures a chance of 0.27, which leans toward one picture with two tints but does not meet the criterion set beforehand. Neither set of rows was found in 464 pictures held here.

**Question:** are the even and odd rows of the quarter two pictures, one picture with two tints or two fields of a video, and are they in any picture held here?

- **Date:** December 25, 2026. **Status:** run once with a second try for the first question and a second round for the search. The criteria were written before each run; those of the second round of the search came after its first scores had been read.
- **Inputs:** rows 0 to 127 and columns 0 to 127 of LOYAL without the repeated first frame. For comparison 50 composites and woven panels of known width (`analysis/shared-sources/set.npz`) and 414 pictures of the community wiki.
- **Method, kind:** 200 made cases of each kind (two pictures in alternate rows, one picture with two tints, two fields moved sideways) were sharpened 5 to 60 times, and only those as clipped and as alternating as the quarter were kept. A program learned from them, mostly from the places of borders: one picture keeps its borders in both kinds of row, two pictures do not share them. It was tested on pictures it had not learned.
- **Method, search:** each half was laid on every picture in 8 orientations, two shapes (rows two apart or directly below each other) and sizes in steps of 1.19, by brightness and color.
- **Run:** `python -B analysis/woven-and-bar/loyal_kind.py`, `loyal_learn.py`, then `loyal_search.py WORK`, `loyal_search2.py WORK`, `loyal_rest.py WORK`, from the project folder with `PYTHONPATH=analysis/woven-and-bar`
- **Result, kind:** chance given to two pictures 0.27 in the whole quarter, 0.39 in the upper and 0.29 in the lower 64 rows; 0.2 or less, or 0.8 or more, was asked for an answer. Of the made pairs of pictures 5% score as low, of the pictures with two tints 20% as high, of the video fields 4%.
- **Result, borders:** borders three rows apart stand at the same place 0.97 times as often as chance gives; the middle made pair of pictures has 0.68, the middle tinted picture 1.02.
- **Result, search:** the even rows reach 0.328 and the odd rows 0.256 at best. With their blocks of rows in another order they reach up to 0.378 and 0.287, and 2 of 10 orders do better in each. The upper and the lower part of each half name different pictures.
- **Shape of the halves:** the even rows have a mean color of 58, 49, 67 (red, green, blue), the odd rows 94, 65, 45. Both are brighter on the left than on the right, and just over half of the pixels are black (55% and 51%).
- **Control:** the program placed 92.5% of the made cases rightly, and 98.8% of those it called with 0.8 or more. The search found 37 of 40 planted halves at the right place, above the highest score of the mixed rows.
- **Failed checks:** a first measure, detail shared by the sum and the difference of the two kinds of row, placed only 23% rightly; it rested on a wrong idea, since a strong picture beside a weak one shows in both. Undoing the sharpening did not help: in made cases the result is as like the true picture (0.80) as the plain rows blurred to two pixels (0.82). In the first round of the search the limit came from pictures that had relatives in the list and was far too high (0.685).
- **Known case that fails:** the two pictures of [[fond|FOND]], set in alternate rows, get 0.19, or 0.39 when sharpened, although they are two. The program can therefore misread kinds of picture that were not among the made cases.
- **Could not see:** videos whose picture width is unknown, except where the community wiki has a picture of them; pictures under 128 pixels on the community wiki; a source that is not held here. The known violin duet in the sound was not used.
- **Raw results:** `CHECKS.txt`, `loyal_*.txt` and `loyal-halves.png` in `analysis/woven-and-bar/`

### Do GOLDEN's scattered points come from all ten videos of DUAL?
Yes for DUAL 1 to 9, by two counts. For DUAL 0 one count passes and the other does not meet its criterion, but GOLDEN's rectangle comes from DUAL 0 and 1.

**Question:** [[golden|GOLDEN]], posted the day before [[dual|DUAL]] 0, holds single points of DUAL. Do they come from the whole list, so that all of it existed by then?

- **Date:** December 25, 2026. **Status:** run once. Criteria were written before the count.
- **Inputs:** `golden.rgb` and `dual-0.rgb` to `dual-9.rgb` in `viewer/composites/`; the copy of GOLDEN posted in 2022.
- **Method:** count 1 takes pixels of the video unlike both neighbors and within 6 levels of DUAL's point at the same place, and counts the rows that hold one, for each video of DUAL. The criterion is more rows than the highest of 3,000 random slides. Count 2 takes colors that the copy of 2022 has at most five times, within 4 levels of DUAL. The criterion is at least 5 points, and at least 90% on odd rows and odd columns, where chance puts one in four.
- **Run:** `python3 -B analysis/dual-page/v3/points.py`
- **Result, count 1:** 345 points. DUAL 1 to 9 have 17 to 28 rows, against 14 at most by chance. DUAL 0 has 11, against 17, and does not meet the criterion.
- **Result, count 2:** 546 of 550 points lie on odd rows and odd columns: 49 of 53 for DUAL 0 and all 497 for the others, 44 to 71 for each video. The last is the 590,035th of 591,361.
- **Rival:** a source of both, with the points in the same order, would give the same result.
- **Could not see:** the 1,326 points of the list after the last one found.
- **Raw results:** `CHECKS.txt`, `points.txt` and `points.png` in `analysis/dual-page/v3/`

### How were DUAL's rows turned into GOLDEN's stripes?

The striped second picture in the top right of GOLDEN was known to come from DUAL's rows. This test worked out the change: DUAL is flipped left for right and its colors are cut down to four. That rule gives the right color for 95% of the pixels.

**Question:** the stripes in the top right of [[golden|GOLDEN]] are [[dual|DUAL]]'s rows. What was done to them?

- **Date:** December 23, 2026. **Status:** Run once. Criteria were written first, but the flip and the rule were found by looking, then tested by refitting on half the rows.
- **Inputs:** `june_22_GOLDEN_version.png`, and the frame colors of GOLDEN and DUAL.
- **Method:** list the exact colors, find which DUAL pixel each stripe pixel comes from, and try rounding, thresholds, palettes, ten blend modes and dithering. Fit on half the rows, test on the other half, and compare with DUAL moved up and down.
- **Run:** the scripts in `analysis/golden-stripes/`. Each has its command at the top.
- **Result:** DUAL is flipped left for right inside the panel and cut into steps. GOLDEN's (row, column) comes from DUAL's (row, 1152 - column). Green under 160 gives black, 160 to 223 a dark color, 224 or more a bright one. If blue + (green - red)/2 is 160 or more the color is olive or orange, otherwise red. This gets 95.4% of 12,000 lit pixels right. Refitted on half the rows it gets 93.9 to 97.0%. The best of 544 moves up or down gets 40.3%, or 73.4% refitted.
- **Second check:** `lead_check.py`, written separately, gives 95.4%, and 80.3% without the flip. Moved by one row it still gets 74%, because neighboring rows are alike.
- **Also found:** the four colors are exact steps of hue, saturation and lightness. Rows 365 and 367, which broke the older one-level rule, are covered by the line of text. The strip along the bottom probably follows DUAL unflipped.
- **Corrects the entry above:** the colors inside a stripe do follow DUAL's pixels, once DUAL is flipped.
- **Did not work:** no single operation that was tried gives both the steps and the colors. The best blend, out of 43,740 settings, gets 69.9% on new rows. Nothing was found for the bottom right panel.
- **Could not see:** which program did it. The black specks (14.7% of the stripes) follow nothing that they were compared with, which does not show how they were made. The edge between red and orange is only roughly right.
- **Raw results:** the `.txt` files in `analysis/golden-stripes/`

### Are the other woven-in pictures made from pictures we hold?

GOLDEN's top right is made from DUAL. This test asked whether the other woven pictures also come from pictures held here. The strip along the bottom of GOLDEN is DUAL again, not flipped. No source was found for any of the others.

**Question:** the stripes in the top right of [[golden|GOLDEN]] are [[dual|DUAL]], flipped and cut into levels. Do the other woven pictures in GOLDEN, [[harvest|HARVEST]], [[jalvinsach|JALVINSACH]] and [[fond|FOND]] also come from pictures we hold?

- **Date:** December 23, 2026. **Status:** Run once, and the main result checked by a second method. Criteria were written first. The strip's color rule was found by looking, then refitted on half the rows and tested on the other half.
- **Inputs:** `june_22_GOLDEN_version.png`, the frame colors of the four pictures, and 39 possible sources at their true sizes.
- **Method:** cut each source at one level of one channel, turn and flip it eight ways, and slide it over each part. Row and column averages are taken off, so only fine detail counts. Two halves of the part must choose the same place. The bar is the best score of ten sources that cannot be related: six later pictures and four shuffled ones. A narrower test looks for DUAL in each GOLDEN panel.
- **Run:** the scripts in `analysis/woven-sources/`. Each has its command at the top.
- **Result:** the strip along the bottom of GOLDEN is DUAL, not flipped, in the same rows and columns. In its first picture a fitted rule gives the right one of four colors for 84.8 and 87.7% of the dots on rows not used for fitting. The best of 56 other positions gets 72%, and naming each row's commonest color 80%.
- **Second check:** `lead_check.py` uses no rule. It guesses each dot from the five dots of other rows whose DUAL color is nearest. In place 89.9% are right, one row away 51.9 and 55.6%, flipped 59.5%, and at 75 places further away 56.5% at best. Sideways it falls slowly (88% at one column, 81% at four), because DUAL's rows change slowly.
- **The strip's second picture:** follows DUAL only narrowly: 0.534 and 0.529 inside rows, against 0.524 and 0.523 for the best other positions (0.5 is chance).
- **Control:** without being told where to look, the search put DUAL in GOLDEN's top right, flipped (0.285, best unrelated 0.086), and DEPTH in HARVEST (0.947, best unrelated 0.453). DEPTH only just passed the second score, 1.04 times its bar.
- **None found:** the other GOLDEN panels, HARVEST's top left, JALVINSACH's two halves, FOND's two. The same at three other scales.
- **Did not work:** the first full run lost DUAL in the control, because of a fault in the score. It was thrown away and run again.
- **Could not see:** the wide search missed DUAL in the strip, so it can miss sources made of slowly changing stripes. Bent or oddly scaled copies, mixed-channel cuts, very small sources, LOCUS, BREADTH and Stabilitory Newing were not covered.
- **Raw results:** the `.txt` files in the same folder

### What do the halves of FOND and JALVINSACH look like in 3D?

FOND is two pictures woven together, and JALVINSACH was thought to be; its even and odd rows are [[test-log-sizes#is-jalvinsach-one-picture-1000-pixels-wide|the left and right half of one picture]]. This test plotted the colors of each half as points in space, to see whether either is a solid shape. Neither is: FOND gives straight rays and a cloud (the cloud was later found to be [[fond#the-surface|a surface whose brightness was changed]]), and JALVINSACH's cube outline is what a picture with few color levels gives by itself.

**Question:** [[fond|FOND]] and [[jalvinsach|JALVINSACH]] are each two pictures woven together. Is either half a shape in 3D, and can FOND's two be separated cleanly?

- **Date:** December 23, 2026. **Status:** Run twice, identical. The first criteria were written before measuring. The tests on hue, rays and stray pixels were added after looking.
- **Inputs:** frame colors of both pictures at their true sizes. FOND from row 30 to 219, JALVINSACH from row 4 down.
- **Method:** plot each half with red, green and blue as a place. Compare with the same values shuffled between pixels. For FOND, follow the places where the two pictures stop taking turns.
- **Run:** the scripts in `analysis/woven-halves/`. Each has its command at the top.
- **Result, JALVINSACH:** 78% of the points on the cube's edges and 96% of those on the diagonal are on even rows. They are not in order along any edge (0 of 23 passed). Shuffled colors land on the edges slightly more often (49% against 42% in the even rows), so the outline comes from each channel being nearly always about 0, 100 or 255. The diagonal is more than luck: 2.8% against 0.9%.
- **Result, FOND:** the picture of lines is a set of straight rays from the black corner, one per column (0.7 levels from the ray, 30.9 when shuffled). The picture of bands is a wide cloud. Neither reads as a height map.
- **Second check:** `lead_check.py` gives the same shares for JALVINSACH. In FOND, 104 of 200 columns keep one steady hue all the way down.
- **Did not work:** a clean separation. The slips are in the same columns all the way down, but drawn lines break the turn-taking, and 9% of the pixels in the lines' columns hold the bands' color, scattered at random.
- **Missed marks:** the edges' 78% is just under the 80% set for "one half's work". The lines failed one of two tests for curves, because their shuffled colors are thinner still.
- **Could not see:** a thick or blurred shape in the bands. The closeness test gives them 0.78, but BREADTH, a known shape, gets 0.83.
- **Raw results:** the `.txt` files in `analysis/woven-halves/`

### Is each row of FOND worked out from the row above?

FOND's stripes run downward with small changes, as in patterns that compute each row from the one before. This test looked for such a rule. It found none for the places where a color changes from one kind to another. A later test found that the colors of the lines [[fond#the-upright-lines|settle downward by a simple rule]].

**Question:** does a fixed rule turn each row of [[fond|FOND]] into the next, or is it an ordinary picture with noise?

- **Date:** December 23, 2026. **Status:** Run once. The criteria were written first, in `CHECKS.txt`, except two tests added after looking and labeled there.
- **Inputs:** FOND at 200 × 228 from `analysis/speckle/build.py`, and the column split in `analysis/woven-halves/pull.txt`.
- **Method:** even out the brightness. Teach a program (extra-trees, many decision trees averaged) to predict each pixel from up to 7 pixels in the row above, then test it on rows and columns it has not seen. Only pixels where the color changes count. Compare with the row below, and with neighbors from the wrong place. Then list the small marks by a fixed definition and test what comes before them.
- **Run:** `classes.py`, `predict.py` (with `posted`, then `past`), `marks.py`, `updown.py`, `missing.py` and `bright.py` in `analysis/fond-rows/`. The first line of each gives its arguments. They need numpy, scipy and scikit-learn.
- **Result:** no rule found. 12% of changes are predicted from above and 10% from below. Neighbors from the wrong place give 5 to 8%. A rule needed 50%.
- **Result, strays:** where a stray pixel of the bands' color interrupts a stripe, and nothing near it in the row above has the stripe's color, the color comes back under it in 92% of 640 cases. That is what would be seen if the strays were scattered over a finished picture. It rules out a rule that uses only the row above as posted.
- **Result, marks:** 86, alike but not identical. They do not start at strays (36, luck 34). The same seven colors above led to a mark in 13 of 438 other places. 29 start more sharply than they end, and 6 the other way. 23 of 59 start beside a missing pixel of the bands (luck 3).
- **Result, brightness:** not evenly spread. Stripes lean dark and bands lean bright. In the stripes it has nothing to do with the neighbors.
- **Could not see:** a rule using hidden values, several earlier rows or more than 7 columns. There were only 857 changes to learn from. The last two results on marks were tested after being noticed by eye.
- **Raw results:** `classes.txt`, `predict.txt`, `marks.txt`, `updown.txt`, `missing.txt` and `bright.txt`
- **Later test, December 25, 2026:** where two of the three numbers are left, a pixel keeps 0.75 of its distance from the column's resting color from one row to the next. The share was fitted on red and green in columns 1 to 100. On unused pixels the median error is 1.6 degrees for red and green (184 pixels), 1.5 for green and blue (111) and 0.9 for red and blue (32). If the color above stayed unchanged, it would be 3.2, 2.8 and 2.4 degrees; with a rule fitted upward, 4.8, 3.6 and 3.2.
- **Second check of the later test:** `coordinator_check.py`, with ratios instead of angles, finds a share of 0.67 to 0.80 in four groups of columns and colors. With the resting color of another column it finds 0.82 to 0.92.
- **Limits of the later test:** a first form of the rule, with criteria set beforehand, passed narrowly on 41 and 17 pixels. The simpler form was made after looking and had no mark of its own. A filter that smears a picture downward is not excluded.
- **Run of the later test:** `down.py`, `down2.py`, `down3.py`, `bright.py` and `coordinator_check.py` in `analysis/fond-page/lines/`

### Are the dots in Stabilitory Newing's hidden pictures dithering?

The three hidden pictures of the Stabilitory Newing channel are speckled. This test compared the speckle with known dithering methods and named none. It did find that ⊕BROTHER has two kinds of dots, and that one kind fills a wedge which the other does not show.

**Question:** were ⊕RATE, ⊕BELT and ⊕BROTHER dithered, woven from two pictures, or widened, as [[golden|GOLDEN]] and [[harvest|HARVEST]] were?

- **Date:** December 23, 2026. **Status:** Run once. The criteria were written before the pictures were opened. The two kinds of dots were checked with a separate script.
- **Inputs:** the bar heights of [[rate|⊕RATE]], [[belt|⊕BELT]] and [[sn-brother|⊕BROTHER]]. Only certain values: red everywhere, and whether green or blue is 0. No estimates.
- **Method:** the same as for GOLDEN, on red alone: smooth the dots, dither them again with 19 methods, and compare neighbors. Also a search for repeating grids and copied rows or columns.
- **Run:** the scripts in `analysis/sn-dithering/`, with `family.py real` and `family.py made` for the main test.
- **Result:** no method shown for any of them. BROTHER has 3 shades of red and is nearest to random dots (gap 0.041, next family 0.046, too close to call). RATE and BELT use all 39 heights, so they are not dithered to a few colors. No weave, and no copied row or column.
- **Also found:** BROTHER's dots are of two kinds. In one, red 128 and blue 0 fall on the same pixels. In the other they avoid each other. The second kind fills a wedge at the upper right that red alone does not show. With blue slid 200 ways, no such area appears.
- **Second check:** `lead_check.py` measures the link in plain squares of 10 × 10. 35 squares are above 0.8 and 7 below -0.8, where 1 means always together and -1 never. With blue slid 63 ways, the strongest square anywhere is 0.51.
- **Changed after looking:** the two kinds of dots, and a link between BROTHER's rows (0.16 at two rows down, where random stays under 0.04), were seen first and counted after.
- **Could not see:** at 100 and 128 pixels wide the test cannot tell random dots from a blue-noise mask. It named the right family for 84 of 87 made pictures, and 6 of BELT's were not run. The link between rows is unexplained.
- **Raw results:** the `.txt` files in `analysis/sn-dithering/`.

### Does the long BRILL 49999 show the dots of the lost BRILL videos?
Yes. Every frame of the long video shows the ten small dots of the BRILL video with the same number. It therefore also shows the dots of 8,643 of the 10,947 BRILL numbers after 29273, nearly all of them lost videos.

**Question:** the frames of the long [[brill-49999|BRILL 49999]] hold small dots. Are they the dots of the single [[brill|BRILL]] videos, and can the dots of the lost videos be read from them?

- **Date:** December 25, 2026. **Status:** run once; proven, with an independent witness for the lost videos.
- **Inputs:** the long BRILL 49999 and [[n-brill|N* BRILL]] as WebM; 399 BRILL videos between 21002 and 28200 and 199 under 4000; the 1,045 dot places read from [[test-log-dots#the-dots-in-mwires-picture-of-lost-brill-videos|MWire's picture of February 24, 2016]].
- **Method:** the criteria were written first. Frame *k* of the long video shows pixel 38 × *k* ÷ 30 + 0.35, rounded down. Each frame, less its background, was compared with the video of that number and with the videos 1, 2, 3, 10 and 1,000 numbers away.
- **Run:** `dots_same.py`, `lost_dots.py` and `which.py` in `analysis/reddit-reading/`. Each explains itself in its first line.
- **Result, saved videos:** the middle likeness is 0.707 with the video of the same number, and 0.00 with all others. The own number is best in 396 of 399. N* BRILL gives 0.947, and 199 of 199.
- **Result, lost videos:** MWire laid the dots of lost videos over each other while they were still public. The places in his picture agree with those of the same numbers in the long video at 0.367. Thirty other blocks of numbers give at most 0.048, and the same block mirrored or turned at most 0.044.
- **Correction:** MWire's picture was described as BRILL 31089 to 32084. It holds only about 31810 to 32085. Of the strong dots of 31800 to 32099, 90 to 95% stand in it where the numbers belong to the block; outside it 37 to 48% do, and 42% are expected by chance. With that block alone 804 of the 895 places in the long video are in the picture, against 374 by chance. This explains why the picture fills fewer than half of the places.
- **What follows:** the long video was put together from the finished single frames, dots included, and not from the picture. For the 9,778 numbers from 40221 to 49998, which were never posted singly, such frames therefore existed too. They have as many dots in the long video, 5.1 of 30 levels or more for each frame, as the saved and the lost ones (5.2 and 5.0).
- **Control:** other numbers, other blocks, and the block mirrored and turned, as above.
- **Failed checks:** none of the marks. The limits of MWire's block were found by a search over 832 blocks after the comparison, without a mark.
- **Could not see:** the 2,304 lost numbers that the long video leaves out. Weak dots, and the exact colors of dots, are changed by the compression. A dot of 10 levels may be a trace of it.
- **Later result:** [[test-log-dots#can-the-frames-of-the-lost-brill-videos-be-put-together-again|dots under 30 levels are mostly traces of compression]], and the newer table leaves them out.
- **Raw results:** `CHECKS.txt` (T1b, T1c), `dots_same.txt`, `lost_dots.txt`, `which.txt` and `lost-dots-of-49999.tsv.gz` (number, place and strength of 86,694 dots of 8,550 lost videos) in `analysis/reddit-reading/`

::image analysis/reddit-reading/lost-dots-two-witnesses.png | The dots of about 276 lost BRILL videos, 31810 to 32085. Left: the places in MWire's picture of February 24, 2016. Middle: the places in the long BRILL 49999. Right: both together. White is in both, orange only in MWire's, blue only in the long video, which leaves out one number in five

### Which lost clips survive inside longer videos, by their dots?
Two long videos preserve finished frames of lost clips: BRILL 49999 and N* BRILL, both for BRILL. BRINE has the same colors with other dots. No other series was found again inside a longer video.

**Question:** which lost or never-posted clips survive inside longer videos, to be recognized by their small dots?

- **Date:** December 25, 2026. **Status:** run once; the part on DEPTH twice.
- **Inputs:** 29,158 saved [[brill|BRILL]] videos and 99 of the second channel; the saved clips of [[cab|CAB]], [[mul|MUL]], [[lee|LEE]], [[el|EL]] and [[ria|RIA]]; [[depth|DEPTH]] 0 to 6709; every long video of 50 × 50 pixels held, those over 1,700 seconds in five samples of 6,000 frames, [[harvest|HARVEST]] in its first 130,000.
- **Method:** the criteria were written first. (1) Each frame of [[brine|BRINE]] was compared with the BRILL video of the number it shows, and with those 1, 2, 3, 10 and 1,000 numbers away. (2) In all pictures the ten strongest dots were found. Two pictures from different videos match if six dots agree in place and sign. (3) The [[original-series|original series]] has one dot a clip, so runs of clips with the right dot and color were sought in the long videos.
- **Run:** `harvest.py`, `brine.py`, `pairs.py`, `lines.py`, `onedot.py`, `short.py` and `gaps.py` in `analysis/lost-frames/`. Each explains itself in its first lines.
- **Result, BRINE:** other dots. Its frame *k* shows pixel 1.85 × *k* − 2.9 of its 10,000, rounded down, and 99.9% of the frames have the brightness of the saved BRILL video within 3 of 255 levels. The likeness of the dots is 0.00, with the own number as with others. BRILL 49999 gives 0.69 in the same test.
- **Result, the short BRILL 49999:** the clip posted on March 9, 2016, is the last frame of the long video of February 26, with the same dots: likeness 0.757, the best of 39,474 frames; the second best has 0.289. At least this clip was therefore finished 12 days before it was posted.
- **Result, the missing numbers of BRILL:** of the 116 up to 29273, the two long videos show 94 with dots of their own. None of the 89 in BRILL 49999 is in a saved video under another number (highest likeness 0.43). The clips had been made, and only their upload failed or was undone. BRINE has the color of 10 more.
- **Result, all others:** no pair of series passed besides BRILL with its two long videos, and BRINE with [[numbered-second-channel|its numbered copies]]. DEPTH's clips and HARVEST show the same picture with different dots. In 1,615 comparisons of a season with a long video the fullest run has 39 clips, and 36 with the dots turned by half a turn.
- **Control:** N* BRILL was found again in 4,696 of its 4,768 usable places, the numbered videos in every usable frame. A made video of season 17 gave a run of 3,247 clips.
- **Failed checks:** at six dots only about 56% of the frames of BRILL 49999 found their own video, where 80% were asked for. Whole series would still show in thousands of frames; a few single clips could be missed. CLEAN, FEND, MOTH and LOCUS have single matches with BRINE, about as many when one side is moved by a compression block of 16 pixels, so they are traces of compression. The half turn planned as control does not show them.
- **Mistake, corrected:** DEPTH's joined copy was first read as an enlargement. The clips stand in it at their true size inside a black border. That part was run again.
- **Could not see:** series without dots ([[nil|NIL]], [[point|POINT]], [[april-10|April 10]]); [[second|SECOND]] and [[strand|STRAND]], of which seven clips are held; frame sizes other than 50 × 50, among them [[delock|DELOCK]], [[redloc|REDLOC]] and [[limit|LIMIT]]; short passages between the samples. [[lock|LOCK]] and [[relock|RELOCK]] had been [[relock#dots|compared before]]: different dots.
- **Raw results:** `CHECKS.txt`, `brine.txt`, `pairs.txt`, `lines.txt`, `onedot.txt`, `short.txt`, `gaps.txt` and `depth_grid.txt` in the same folder

::image analysis/lost-frames/who-has-the-dots.png | Four numbers in the saved single video, in the long BRILL 49999 and in BRINE 2. On the right, the short BRILL 49999 above the last frame of the long one. The dark smudges are effects of compression

### Can the frames of the lost BRILL videos be put together again?
Yes, in part. For 8,643 of the 10,947 numbers after 29273 the long BRILL 49999 gives the main color and the brighter dots. Four pictures of lost videos, taken in February 2016, each match the frame of their number and no other. Sound and character are not recovered.

**Question:** can the frames of the lost [[brill|BRILL]] videos be put together again from the long [[brill-49999|BRILL 49999]], and how reliable are they?

- **Date:** December 25, 2026. **Status:** run once; two of three marks missed.
- **Inputs:** BRILL 49999, [[n-brill|N* BRILL]] and [[brine|BRINE]] as WebM; 400 saved BRILL videos from 21002 to 29273; [two](http://i.imgur.com/N2AraFz.jpg) [screenshots](http://i.imgur.com/Rlmh9gG.jpg) of February 25, 2016.
- **Method:** the criteria were written first. 200 saved numbers served to fix a rule: a dot counts if it differs from the main color by 28 of 255 levels or more. The other 200 were treated as lost, and the result was compared with the saved videos. In the screenshots the small pictures were read square by square, and compared with all 39,474 frames.
- **Run:** `recover.py`, `thumbs.py` and `figure.py` in `analysis/lost-frames/`
- **Result, the screenshots:** passed. BRILL 40181, 40182, 40208 and 40210 match the frame of their own number best of all, at 0.47 to 0.63. The second best has 0.33 to 0.43. This is a second witness for the lost videos, besides [[test-log-dots#does-the-long-brill-49999-show-the-dots-of-the-lost-brill-videos|MWire's picture]].
- **Result, the dots:** of the 1,703 dots of 20 levels or more in the 200 saved videos, 998 were found (59%). Of the 1,094 dots given, 96 are false (9%). Dots of 100 levels or more are found in 96% of cases, those under 40 almost never. In the long video, a dot of 50 levels or more is real in 99% of cases, one under 30 in 9 to 17%.
- **Result, the color:** within 4 levels in red, green and blue in 88% of the videos, within 8 in 99.5%.
- **What was made:** a table of 18,823 numbers. It has 8,643 lost ones with 45,827 dots, 7,719 that were never posted singly, and 94 of the 116 early gaps. For the other 2,367, 1,244 of them lost, BRINE gives the color alone. The 18 gaps below 5,000 come from N* BRILL, where 84% of the dots were found and 11% were false in 100 saved videos.
- **What it is not:** these are reconstructions by this project from the long video, and not copies of the lost files.
- **Control:** the same dots compared with the saved video of another number: 0.4% agree.
- **Failed checks:** the dots found (59%, 70% were asked for) and the color (88%, 95% were asked for). The share of false dots passed (9%, at most 15% allowed).
- **Correction:** the earlier list of 86,694 dots includes everything from 10 levels up. Most of its faint dots are traces of compression, and the new table gives each dot its chance of being real.
- **Could not see:** faint dots, the colors of the dots, and the 2,304 lost numbers that the long video leaves out. BRILL 40183 and 37067 are among these, so their pictures of 2016 could not be compared.
- **Raw results:** `CHECKS.txt`, `recover.txt`, `thumbs.txt` and `lost-frames.tsv.gz` in the same folder

::image analysis/lost-frames/lost-dots-witnesses.png | Above: six lost videos in copies made in February 2016, five from screenshots and one, 37067, from a recording. Blue: cut off or covered. Below: the frame of the same number in the long BRILL 49999

::image analysis/lost-frames/lost-frames.png | 400 lost BRILL videos, about every 26th from 29274 to 39887, put together again by this project: the main color, and the dots of 28 levels or more, drawn in shades of the main color
