---
title: "Test log: sizes and missing videos"
tags: [lost videos, method]
order: 7
section: test-log
summary: How to repeat every test on how many pixels wide and tall the pictures are, and on finding the places of lost videos.
filter: Filter the tests on this page
---
Part of the [[test-log]], which explains the status words. Commands run from the project folder ([[downloading#local-paths|the public files that stand for its paths]]).

**Frame colors** means the list `frame-colours`: one average color per frame for each long video, in `viewer/composites/`. **Pictures** means the list `pictures`. Searches for source pictures, and comparisons between pictures, are in [[test-log-pictures]].

## Sizes and shapes

### How wide is SECOND, and are STRAND's clips cut from it?
SECOND is 2,999 pixels wide. STRAND 100 to 198 are the first 60 seconds of its clips.

**Question:** do SECOND's rows line up when the missing clips are put back, and does STRAND repeat its frames?

- **Date:** December 25, 2026. **Status:** first published by mnat; repeated with separate code.
- **Inputs:** extra's pictures of SECOND and STRAND, and five clips of SECOND from YouTube.
- **Method:** at each clip the likeness with the row above was compared with and without one missing clip. STRAND's clips were searched in SECOND, also backward.
- **Run:** `second.py`, `second_copies.py`, `strand_in_second.py` and `strand_spacing.py` in `analysis/mnat-repo/first/`
- **Result:** the ten gaps that mnat lists and two more are the 12 strongest places. The [[words#term-match-correlation-or-likeness|likeness]] is 0.56 at a width of 2,999 and 0.45 at 2,998 and 3,000. Of STRAND's 99 clips 98 stand at their own number (0.97; backward at most 0.42).
- **Corrects:** the width of 3,598 came from a picture that still contained the repeated frames. STRAND had been taken for one picture of 599 × 499.
- **Changed after looking:** a first version took 2,159 pixels a clip; 2,159.52 was then measured.
- **Could not see:** clips 4656 to 4899, which extra's picture lacks, and the source of STRAND 0 to 99.
- **Raw results:** the `.txt` files in the same folder

### Are BROTHER's slanted lines a layer 511 pixels wide?
No. They go on across the edges as lines at 45 degrees do in a tiled square picture, and not as a layer 511 pixels wide would. Their lean is one pixel a row to within about 0.01.

**Question:** some slanted lines of [[brother|BROTHER]] stand upright when the picture is laid out 511 pixels wide. Were they made as a separate layer of that width, as was once supposed for [[rapid|RAPID]]?

- **Date:** December 24, 2026. **Status:** run once. The criteria were written first; the method for the lean was changed three times after results had been seen.
- **Inputs:** BROTHER 0 to 31 in [[test-log-sizes#where-do-brothers-16-surplus-colours-lie|the exact layout]]; BROTHER 5 and 20 also read again from their files.
- **Method, lean:** the last of four methods counts pairs of pixels that lie on one thin line, 8 to 64 rows apart. Lines leaning by 0.97, 0.99, 1.00 and 1.01 were planted in BROTHER as controls.
- **Method, layer:** a line that leaves at the left edge comes in at the right edge in the same row if it belongs to a layer 511 wide, and one row lower if a square picture is tiled. The 12 pixels along the line on either side were compared at 15 row steps.
- **Run:** `lean.py`, `lines.py`, `single.py`, `pairs.py`, `width.py`, `remove.py`, `second_check.py`, `seam.py` and `figures.py` in `analysis/brother-layers/`; each names its command.
- **Result, lean:** 1.003 ± 0.006 for lines that move left going down. RAPID's 0.976 is excluded. The lines that move right are too few to measure.
- **Result, layer:** the likeness is 0.283 one row lower and 0.096 in the same row. Both halves and all three color channels agree. The lines that move right also fit the tiled picture best (0.166, against 0.087 for a layer 513 wide). All planted layers and planted tiled pictures were named rightly.
- **Second check:** `coordinator_check.py`, separate code, gives 0.346 one row lower and 0.097 in the same row. At 58 cuts inside the picture the values are 0.334 and 0.122.
- **Result, width of the whole:** 511 × 513 is only one less than 512 × 512, so the whole picture could have been 511 wide. In the speckled areas the pixel below is as alike as the pixel beside at 512 (0.181 and 0.194), and not at 511 (0.078).
- **Result, edges:** left and right join only in part. Of 72 lines at the cut, 32 go on, against about 72% at cuts inside the picture. Rows 256 to 319 do not join (0.05 in the second check, where the rows above and below give 0.36 to 0.40).
- **Result, removal:** the lines that move left were estimated from other rows and taken out. On rows left out, this saves 6% of the squared error; the best other lean saves 1.4 to 2.5%. The removal is partial.
- **Failed checks:** all four methods for the lean did not meet the criterion of 0.002. Curved outlines, short lines and lines side by side disturb them. The last one reads planted leans up to 0.010 too near to 1.
- **Changed after looking:** the partial join was seen in a picture and counted afterward.
- **Could not see:** whether the lean is exactly one; a layer made at 512 pixels, which would leave no such trace; how the lines were made.
- **Raw results:** the `.txt` files in the same folder

### Which videos show their first frame twice?
Three videos do: RAPID, FOLD and LOYAL. In twelve others the first two frames differ, and in 28 files the question cannot be answered.

**Question:** [[rapid|RAPID]]'s surplus frame is its first, shown twice. Does this explain the one frame too many in [[loyal|LOYAL]], and is it found elsewhere?

- **Date:** December 24, 2026. **Status:** run once, by the lead.
- **Inputs:** 43 files of the single videos on all accepted accounts, the first 301 frames of each (60 for large pictures).
- **Method:** the largest difference over all pixels is taken between frames 0 and 1, on a scale of 0 to 255, and between the next neighboring frames. A first frame counts as repeated if it differs by at most 3 and fewer than 5% of the other pairs do. If 5% or more are as alike, the picture is too still for an answer. This rule was set beforehand, after RAPID and LOYAL had been seen.
- **Run:** `python -B analysis/first-frame/first_frame.py` and `loyal_edge.py`

| Video | Difference between frames 0 and 1 | Middle difference of the other pairs |
| --- | --- | --- |
| RAPID | 0 | 180 |
| LOYAL | 2 | 167 |
| FOLD | 3 | 196 |
| The twelve others | 46 to 255 | 81 to 255 |

- **Result, LOYAL:** without the repeat it has 65,536 frames, exactly 256 × 256.
- **Result, FOLD:** its first pair is the only one alike in the whole video. Without the repeat it has 1,109 frames. That is a prime number, so the colors cannot fill a rectangle, unless some were lost.
- **The twelve:** JALVINSACH, RATE in two copies, RELOCK, BRILL 49999, BRING, DIAGONAL, GOLDEN, HARVEST, QUOT, STEM and CULLET.
- **Later result, December 25, 2026:** [[test-log-sizes#is-there-one-rule-for-how-the-videos-start|YouTube's processing is very likely the cause]].
- **Could not see:** what repeated the frame. A setting of the program that saved the videos is a possible cause; none was tested. Series and the disputed channel were not included.
- **Not a contradiction:** in LOYAL the colored quarter begins one column inside the left edge when the repeat is left out. The count shows that no further frame is missing.
- **Raw results:** `first_frame.tsv` and `loyal_edge.txt` in `analysis/first-frame/`

### Is there one rule for how the videos start?
No single rule was found. The starts are of at least three kinds. RAPID, FOLD, LOYAL, LOCUS, CLEAN, BROTHER 16 to 31 and MOTH 5 to 26 and 30 to 33 show their first finished frame twice, very likely an effect of YouTube's processing. SLIM and FEND have two additional frames made before the dots were drawn. BRINE and BREADTH show the trace of one way of lowering the frame rate. Seven others start in step in every file, and DIAGONAL in one of its two copies.

**Question:** every [[slim|SLIM]] video begins with two additional frames. Is there one general rule for the start of a video, and does it show how the frames were made?

- **Date:** December 25, 2026. **Status:** run once. The criteria were written before each measurement; the frame counts were known. Four additions were written after earlier results had been seen.
- **Inputs:** 268 files of the second and OT channels: the WebM files, and YouTube's MP4 files where held. Three files of the third channel were measured apart and are no evidence for the original creator. 13 further MP4 files were unpacked from the archive of 2023.
- **Method:** the first and last twelve frames of each file were compared, with their dots, and ten stretches of 60 frames at random places served as the control. The place of the list in each frame was read from groups, repeats, a formula or a published picture. The start of the sound was measured in samples, 44,100 a second. Numbered films were made and saved again with ffmpeg.
- **Run:** `files.py`, `ends.py`, `sound.py`, `lists.py`, `brine_start.py`, `fend_start.py`, `fend_corners.py`, `copies.py`, `days.py`, `made.py`, `settings.py` and `figure.py` in `analysis/first-frames/`; each names its command.

::image analysis/first-frames/first-frames.png | The first six frames of six videos, DIAGONAL in two copies. Below each frame: the entry of the list that it shows

| Start | Videos | Dots of the additional frame |
| --- | --- | --- |
| First frame twice, all others one late | RAPID, FOLD, LOYAL, LOCUS 0 to 15, CLEAN 0 to 7, BROTHER 16 to 31, MOTH 5 to 26 and 30 to 33, the MP4 file of DIAGONAL | The same |
| Two additional frames | SLIM 0 to 3, FEND 0 to 19 | New |
| First frames one entry each, then entries left out | BRINE 0 to 15, BREADTH 0 and 1 | No frame is repeated |
| First color one frame too long | FOND 0 to 7 | The same, as in all its held colors |
| In step from frame 0 | STEM, CULLET, DUAL, GOLDEN, BROAD, JALVINSACH, HARVEST, DIAGONAL's WebM file. BROTHER 0 to 15 and the other MOTH videos have no additional frame | None |

- **Result, first frame twice:** the sound goes with the frame. In MOTH all 25 files with sound that repeat the frame have sound beginning 1,024 samples (0.023 seconds) later than the 29 that do not. MOTH 20 repeats it and is held without sound. In BROTHER sound begins at sample 1,280 in all 16 files with the repeat and at 0 in all 16 without.
- **Result, cause:** YouTube's two copies of DIAGONAL disagree. In the MP4 file the first frame is repeated, 190 of 191 frames stand one place later than in the WebM file, and the sound is 1,024 samples later than the usual distance between such copies. A repeat in the creator's file would be in both. In the other videos both copies agree where two are held.
- **Result, mechanism:** in a film made for this test, a picture beginning 1,024 samples late gave 301 frames instead of 300, with the first shown twice. At 15 frames a second it gave none. BREADTH and STEM, posted among the affected videos, have silent soundtracks and no repeat.
- **Result, FEND:** the list runs two frames late in all 20 videos, at the start and at the end. The two surplus frames are thus the first two, and very likely not the last two. Frames 2 and 3 are alike (middle distance 0.18 levels; the same pair three frames later 1.51). Where the first two entries differ (FEND 8, 11, 13), frame 1 shows the first and frame 2 the second. This is SLIM's order from frame 1 on.
- **Result, BRINE and BREADTH:** ffmpeg's constant frame rate leaves out a frame only when the film is more than 1.1 frames behind. With a lateness of 0.3 to 0.4 frames it gives BRINE's order from the first frame (error 2.62, against 2.79 for the next and 3.22 or more for the two other ways of saving). It also gives BREADTH's count of 788,571 and its equal pairs (0.49, against 0.00 or less for the other ways). BRINE has 5,407 frames, one fewer than predicted. CLEAN's count of 31,714 also follows, with the repeated frame. **Corrected on December 25, 2026:** the lateness came from testing today's ffmpeg. [[test-log-sizes#which-pixels-were-lost-in-brine-breadth-and-clean|The rule of ffmpeg 2.8 to 3.4]] fits all three videos without any lateness, and no frame is missing.
- **Result, ends:** wherever the list could be followed to the last tenth of a file, it is as many frames late there as in the first tenth. The other lists were followed only by their number of frames: RAPID, LOYAL, GOLDEN, BROAD and JALVINSACH.
- **Third channel:** PORT, RUN and NODE have the repeats of a change from 25 to 30 frames a second and no additional frame at the start. ROOT, a copy of LOCUS 12, has its one additional frame.
- **Control:** neighboring frames with the same picture make up at most 0.5% of the random pairs in every file with the first kind of start, except BROTHER (4 to 23%), whose rate change repeats frames, and MOTH 20 (11%).
- **Second check, FEND:** `lead_check.py`, separate code, uses only the jumps of more than 60 levels. Counted from frame 2 of each video, those of all videos except FEND 1 fall at the beginning of a group of three. The older programs, which joined the first 50,000 frames of each video, therefore have the same groups. Only the entries at the 19 joins between the videos are affected.
- **Third check, FEND:** in FEND 2 to 19 the changes into the last two frames follow the rhythm of three (2.5 times as large between squares as inside, 2.8 elsewhere). Those into the first two do not (0.2 times, lower than all of 2,000 random choices). Program: `surplus.py` in `analysis/fend-page/v2/`
- **Failed checks:** two videos with disagreeing copies were asked for as proof that YouTube made all first repeats; only DIAGONAL was found. No single rule and no single way of saving passed. BROTHER, FOND and the long BRILL 49999 do not fit the way that fits BRINE and BREADTH. All readings written beforehand for BRINE's first frames failed. The test of FEND's corners was undecided by its own rule, since no file had corners far enough apart; the pairs above were noticed by eye. The rule "a repeat wherever there is sound at 30 frames a second" is wrong: many earlier and later videos have such sound and no repeat.
- **Could not see:** the cause of the two additional frames in SLIM and FEND. Their new dots exclude YouTube and a repeated finished frame. DIAGONAL's MP4 file carries no video address, so a second upload is not excluded. CRIMP's grainy first frames could not be judged. POINT was not measured again: its clips hold exactly 44 colors of three frames.
- **Raw results:** `ends.tsv`, `sound.tsv`, `copies.tsv` and the `.txt` files in `analysis/first-frames/`; the marks are in `CHECKS.txt`

### Can the row length be calculated from the colors alone? <span id="can-the-row-length-be-calculated-from-the-colours-alone"></span>
Yes, for most pictures. A new calculation finds BRINE's joined rows at 540.699 frames without being told, and gave 34 of 35 real videos that it had not seen the right width. It is wrong for BROTHER, finds nothing for REVI, and a width called clear is not proof of a picture.

**Question:** a [[composites|composite]] needs the number of pixels in a row. Can it be calculated from the colors alone, exactly enough that the last row stands under the first?

- **Date:** December 25, 2026. **Status:** settled for the cases in the table. The criteria were written before each run. The method was changed twice after faults were seen; both changes are recorded in `CHECKS.txt`.
- **Inputs:** the colors of every video held, one per frame (`viewer/composites/`), 378 lists; 104 films made for the test from pictures, with lost or repeated frames, noise and late beginnings.
- **What was wrong with the older formula:** it compared the brightness of neighboring rows only, in steps of 0.05. An error of a tenth of a frame is invisible between neighbors and moves the 160th row of BRINE by 16 columns. Slow changes of brightness favored short distances, and two rows often scored as well as one.
- **Method:** (1) What each pixel shares with its neighbors in the list is removed. (2) The list is compared with itself at every distance. (3) A width is judged at 1, 2, 3 and up to 512 rows together, with near and far rows counting alike. (4) If half, a third or a fifth of the width does as well, it is taken. (5) Colors and edges together settle the last digits. (6) Each half of the list, and five copies in scrambled order, are judged in the same way. (7) For joined videos, the program measures how late each one begins.
- **Words used:** "clear" means a score of 10 or more, above 1.2 times the best scrambled copy, with the same width in both halves. "Rough" means that the halves differ slightly. "Weak" means a lower score or one half without the width.
- **Run:** `python3 tools/best_width.py $(ls viewer/composites/brine/*.rgb | sort -V)`, with numpy. The files must be joined by number, which `sort -V` ensures: in the order of `brine/*.rgb`, where 10 comes before 2, the result is 540.700 with a score of 96.0. All runs are in `commands.txt`. The [composite maker](/viewer#composites/brine) does the same under "Calculate row length".

| Known cases | Number | New: right width | New: straight | Older: right width | Older: straight |
| --- | --- | --- | --- | --- | --- |
| Real, used in the design | 35 | 31 | 31 | 25 | 13 |
| Real, kept aside, first version | 16 | 16 | 15 | 12 | 0 |
| Real, new for the second version | 35 | 34 | 32 | 15 | 14 |
| Made films, used in the design | 24 | 24 | 21 | 24 | 1 |
| Made films, kept aside, first version | 40 | 38 | 28 | 38 | 4 |
| Made films, new for the second version | 40 | 40 | 34 | 37 | 6 |

"Right width" is within one frame and 1% of the known row. "Straight" is a tilt of at most one column over the whole height. All rows give the final version. The second and third rows were seen in the first run and are no longer unseen for it.

- **Result, BRINE:** joined 540.699, with a score of 102.8 where scrambled copies reach 3.7. Single videos give 540.500 in most cases, 0.04 below the calculated 540.54, which is a tilt of 0.4 columns in ten rows.
- **Result, all videos:** the width that the composite maker used was corrected for LOCK and RELOCK (197.4 to 197.368, 8 columns), BRILL 49999 (789.5 to 789.474, 1 column), single videos of BRINE (540.7 to 540.54, 1.6 columns), RATE (127.8 to 128, 26 columns), and for CLEAN (495.484), FORM (1,664) and BREADTH (1,214.118), which had opened as squares.
- **Joined series:** CLEAN needs 495.531, because each video begins about three frames late, and FOND 1,500.035, one frame late. Single videos need 495.484 and 1,500.
- **Control:** of 280 lists without rows (scrambled, cut in pieces, noise, and colors held for 2 to 30 frames), none was given a width. Scrambled copies usually reach 3 to 5. The limit is 6.
- **Failed checks:** the single videos of BRINE did not meet their criterion, 540.54 within 0.03, by 0.01. In the first run 12 of 16 real cases and 27 of 40 films were straight, where 13 and 32 were required. The second version named bar charts, whose colors are held for 30 frames, "clear"; the third does not. The browser and the program give the same word for all 378 lists and the same width to 0.001 for 369. Four of the other nine have a width, and differ by up to 0.016 frames.
- **Wrong or missing widths:** [[brother|BROTHER]] gives 666.503 instead of 667.826, and most of its single videos the same with the word "clear", because [[test-log-sizes#are-brothers-slanted-lines-a-layer-511-pixels-wide|its lines run at 45 degrees]]. BROAD 9 gives 997.773 instead of 1,000. COEF as saved gives 99.172 instead of 99.6. REVI, with 1,024 pixels, gives none.
- **Could not see:** whether lines that slant the same way all over a picture belong to it or come from a wrong width. Lists that are no picture can line up as well: STEM, a 3D shape, gives a clear 192. MOTH and LOCUS were judged one video at a time only.
- **Raw results:** `table.tsv` (every case), `everything-*.tsv` (every video), `differences.tsv`, `agreement.txt` and the pictures in `analysis/best-width/`

### Which pixels were lost in BRINE, BREADTH and CLEAN?
Yes. One rule without a free number says which pixels were lost in BRINE, BREADTH and CLEAN: that of the program ffmpeg in its versions 2.8 to 3.4, which leaves a picture out when it is more than 2.1 frames late. By this rule no frame of BRINE is missing. The pictures do not become visibly straighter. Only the edge of CLEAN changes: a black line of one pixel now stands in its last column.

**Question:** does one exact rule say which pixels were lost when the frame rate of [[brine|BRINE]], [[breadth|BREADTH]] and [[clean|CLEAN]] was lowered, and do their pictures become straighter or sharper with it?

- **Date:** December 25, 2026. **Status:** run once. The criteria were written before each measurement. Seven additions were written after earlier results had been seen, among them the test that decides CLEAN.
- **Inputs:** one mean color for each frame of BRINE 0 to 15, BREADTH 0 and 1, CLEAN 0 to 7, LOCK, RELOCK, the long BRILL 49999, BRING, BROTHER 0 to 31 and DUAL 0 to 9 (`viewer/composites`), and the pictures of LOCK and BRILL posted in 2022.
- **Method:** picture *k* of a film of *F* pictures a second is due at place 30 *k* / *F*. It takes the next free place *n*, unless it is more than *E* places late; then it is left out. *E* is the only number. A video shows it to within a cell of 1/37 (BRINE), 1/17 (BREADTH) or 1/31 of a frame (CLEAN). Every cell from 0 to 3.2 was scored by the likeness of pixels one row apart, and also by the picture of 2022 (BRINE), by the corners sent twice (BREADTH) and by a black line (CLEAN). One half of the videos chose the cell and the other tested it.
- **Run:** `rule.py`, `plant.py`, `scan.py`, `fine.py`, `stamps.py`, `beside.py`, `missing.py`, `others.py`, `joins.py`, `draw.py`, `seam.py`, `border.py`, `size.py` and `edge.py` in `analysis/frame-rule/`; each names its command.

::image analysis/frame-rule/clean-edge.png | The last 40 columns of CLEAN, rows 1 to 128, in three placements. Lost pixels are filled from the left. With the rule the black line stands in the last column

| Video | Cell of *E* found | ffmpeg 2.8 to 3.4: 2.1 | Today's ffmpeg: 1.1 + 30 / *F* | Frames by the rule, and held |
| --- | --- | --- | --- | --- |
| BRINE | 2.081 to 2.108, in 16 of 16 videos | Inside | 1.641, outside | 5,407, and 5,407 |
| BREADTH | 2.059 to 2.118, in both videos | Inside | 1.982, outside | 788,571, and 788,571 |
| CLEAN | 2.097 to 2.129 | Inside | 2.068, outside | 31,713 and one repeat, and 31,714 |

- **Result, today's ffmpeg:** it would need a lateness of 0.44 to 0.47 frames for BRINE, 0.08 to 0.14 for BREADTH and 0.03 to 0.06 for CLEAN. No common value exists. The [[test-log-sizes#is-there-one-rule-for-how-the-videos-start|earlier reading]] of 0.3 to 0.4 for all came from a test in which the lateness was rounded to whole pictures.
- **Result, CLEAN:** the likeness could not separate the two programs. Column 512 is black in 96% of the rows, column 511 in 19%. In 16 places the old program alone puts a frame on column 512, and 15 of these are black. Where today's alone does, 4 of 16 are (p = 0.0002, Fisher).
- **Result, CLEAN's size:** eight films of exactly 32,768 pictures give the count, and together 512 × 512. The 25 surplus pixels calculated earlier disappear. The black line returns every 495.46 to 495.51 frames. This allows 11 of 264 pairs of speed and width, 512 at 31 a second among the best. It excludes four of the six that had scored highest by likeness; 863 at 52.25 and 735 at 44.5 are just allowed.
- **Result, BRINE's frame:** the rule gives 5,407 frames and no pixel 9,999. It beats a missing frame at the start, at the end or at any place inside in 16 of 16 videos.
- **Result, size of the effect:** today's formula places BRINE's pixels 3 or 4 columns too far right, and CLEAN's 2 or 3. Between pixels exactly one row apart the likeness rises from 0.846 to 0.875 in BRINE and from 0.233 to 0.244 in CLEAN. In the filled pictures it rises by 0.001 and 0.009, below the limit of 0.02 set for a visible change. BRINE's likeness to the picture of 2022 rises from 0.81 to 0.94, because the pixels lie at their own columns. In BREADTH only the first 11 frames of each video change place.
- **What the counts show:** a second program, written apart, gives the same counts for BRINE and CLEAN. It gives them for today's ffmpeg as well, so the counts do not separate the versions. Only the places of the lost pixels do.
- **Other videos:** the rule holds for the repeats of [[brother|BROTHER]] (0.4% of the changes of color at a wrong frame, the first frame of videos 16 to 31 taken off) and [[dual|DUAL]] (0.01%), which lost no pixels. It fails for [[lock|LOCK]], [[relock|RELOCK]] and [[brill-49999|BRILL 49999]], where *E* is 0.47 to 0.53 in both halves: the first picture on the nearest place is kept. For [[bring|BRING]] it gives 10,807 frames for 147 × 147 pixels, where 10,806 are held. Its picture cannot decide, because every value of *E* leaves out every second pixel.
- **Who lowered the rate:** likely the creator's side. In CLEAN the losses do not count the repeated first frame, which is [[test-log-sizes#is-there-one-rule-for-how-the-videos-start|very likely YouTube's]], so they came first. If YouTube had treated all videos alike, the three would follow LOCK's rule, and they do not. The rival is an old ffmpeg used by YouTube for some uploads. It predicts the same lists and is not excluded.
- **Control:** the rule was planted in known pictures with 20 random values of *E* for each kind of video; the exact cell was found in 60 of 60. An error of one cell costs 0.005 (CLEAN), 0.007 (BRINE) and 0.048 (BREADTH) in likeness there. Losses at random places cost the real videos 0.061, 0.008 and 0.003.
- **Failed checks:** by likeness alone no video met the criterion: a cell nearby scored higher in one half or both, by 0.0007 or less. For BRINE and BREADTH the second measures had been set beforehand; for CLEAN the black line was noticed while a failed test was examined. Two finer tests of CLEAN stayed undecided, as did the rows at the joins between its videos. Times rounded to milliseconds are excluded for BRINE. One control was built wrongly and run again.
- **Could not see:** which program was used, since others may share the rule; the old ffmpeg was calculated from its source and not run. Widths of CLEAN with the same row length, such as 1,024 at 62 a second or 640 at 38.75, are not excluded.
- **Raw results:** the `.txt` files in `analysis/frame-rule/`; the marks are in `CHECKS.txt`. The pictures by the rule are `clean-by-rule.png` and `brine-by-rule.png`

### Which program left out one frame in seven in 574016?
Yes: the missing frames are those that the program ffmpeg, versions 2.8 to 3.4, leaves out when a film of 35 pictures a second is saved at 30. All 80 places that can be decided agree with this rule, and none with two other rules. Whether the creator or Twitter ran the program is open.

**Question:** 127 of JALVINSACH's first 900 pixels are missing from [[574016]]. Does a change of speed account for the place of every one?

- **Date:** December 26, 2026. **Status:** run once. The criterion was written before the run. The test was not blind, because the first place and the distance of seven were already published.
- **Inputs:** the 773 frame colors of 574016; the first 900 pixels of [[jalvinsach|JALVINSACH]]; three rules read from the source of ffmpeg or found in other videos ([[test-log-sizes#which-pixels-were-lost-in-brine-breadth-and-clean|entry on lost pixels]]).
- **Method:** the frames were laid on the 900 pixels in rising order, with any number left out, by the least difference in color and without any rule. A place counts as decided if the missing pixel differs from both neighbors by more than 6 of 255 levels.
- **Run:** `python3 -B analysis/574016-frames/places.py WORK`
- **Result:** 127 pixels are left out, and 80 of the places are decided. All 80 are those of ffmpeg 2.8 to 3.4 (15, 22, 29 and so on, counted from 0). None agrees with today's ffmpeg (14, 21, 28) or with the rule found in [[lock|LOCK]] (4, 11, 18).
- **Result, all frames:** with the rule laid on without fitting, the colors differ by 0.90 levels on average. Today's rule gives 5.45, and LOCK's 38.78.
- **Control:** the 900 pixels were thinned by each of the three rules and sent through H.264 video at two qualities. The right rule was named in all six cases, each time by 80 of 80 places. With the pixels in 200 random orders the difference is at least 43.5 levels, against 0.89.
- **Could not see:** 47 places, where neighboring pixels are too much alike. The speed of 35 pictures a second follows from the rule and was not seen. Today's rule would give the same places if the film began 0.05 to 0.18 of a frame late.
- **Rival explanation:** Twitter may have used the same version of ffmpeg. This would remove the same frames, so the test shows the rule and not who applied it.
- **Raw results:** `CHECKS.txt` and `places.txt` in `analysis/574016-frames/`

### What is RAPID's exact size, and is its background a layer 499 pixels wide?
RAPID is 500 × 500 pixels once its first frame, a repeat, is left out. Its background is slanted by 0.976 pixels a row and is therefore not upright at 499 or at any other whole width.

**Question:** [[rapid|RAPID]] has 250,001 frames, one more than 500 × 500, and its background lines up best in rows of 499. Which frame is too many, and is the background a separate layer?

- **Date:** December 24, 2026. **Status:** run once; the main figures were repeated by separate code. No criteria were set beforehand, and the parts of the drawing were chosen by eye.
- **Inputs:** RAPID's WebM file; `RAPID_composite.png`, `RAPID_composite_497.png` and `RAPID_shift.png` from the community wiki.
- **Method:** every frame is compared with the next. The background is compared with itself 1 to 100 rows lower, and the slope is sought at which its lines gather in the fewest columns, in steps of 0.0025. 25 pieces of 400 pixels of each composite of 2016 are searched for in the video.
- **Run:** `measure.py`, `first_frame.py`, `tomasf.py`, `community_shift.py`, `bursts.py` and `second_check.py` in `analysis/rapid-page/`; each names its command.
- **Result, size:** frames 0 and 1 are identical, the only such pair among 14,264 pairs of white frames. Without the first frame the bar stands at the left edge in 358 of its 359 brighter rows, and with it in 7.
- **Result, background:** the slant is 0.975 to 0.983 pixels a row. A layer 499 pixels wide would give exactly 1.
- **Result, earlier composites:** one of Tomas F's rows of 498 covers 500.0 frames, because his copy lacked about one frame in 250.
- **Result, sound:** its loudness repeats after 0.70 to 0.74 seconds, with a likeness of 0.18 to 0.33. In 99 of 100 shuffled copies the likeness is at most 0.13.
- **Second checks:** `second_check.py` finds the same repeat, a slant of 0.975 to 0.98 and a rhythm of 0.73 seconds. `coordinator_check.py`, written separately, finds frames 0 and 1 equal, and the first column white in 273 rows without the first frame and in 12 with it.
- **Failed checks:** at 60 rows the comparison without a mask finds other parts of the drawing. One of three level edges varies by 3 rows. A copy of Tomas F's picture rebuilt with regular gaps agrees at only 88.6%, against 83.5% for a typical wrong setting.
- **Could not see:** what slanted the background; where Tomas F's frames were lost; whether the rhythm is speech.
- **Raw results:** the `.txt` files in the same folder

### Is JALVINSACH one picture, 1,000 pixels wide?
JALVINSACH is one picture, 1,000 pixels wide and 250 high. This wiki had described it as two pictures of 500 pixels in width, woven together row by row. The even rows are its left half and the odd rows its right half.

**Question:** are the 250,000 frames of [[jalvinsach|JALVINSACH]] two pictures in alternate rows of 500, or one picture with rows of 1,000?

- **Date:** December 24, 2026. **Status:** proven by two independent signs.
- **Inputs:** the colors of JALVINSACH's 250,000 frames, and for the mask the first row of HARVEST.
- **Why it was asked:** the [[test-log-colours#what-are-the-marks-in-harvests-first-and-last-rows|marks of HARVEST]] lie over JALVINSACH as a mask, and the mask is laid anew every 1,000 frames.
- **What each case predicts:** if the halves are two unrelated pictures, a pattern that reaches the right edge of one goes on at the left edge of the other only by chance. In one picture it goes on in step.
- **First sign, the mask:** marks 1 to 500 and marks 501 to 700 cross the middle, and give the same shift in 28 of the first 28 rows. By chance this would be 1 in 81 for each row. The shift changes from one row of 1,000 to the next and never in the middle.
- **Second sign, the stripes:** upright stripes, 11.99 columns apart (exactly 12: they are [[test-log-pictures#what-is-jalvinsachs-picture-made-of|the lines of a grid]]), were fitted on columns 300 to 495 alone and carried on to columns 505 to 585. They fit there with a likeness of 0.384. Of 2,560 other distances and phases none does noticeably better (0.385 at most). The phase is 5 degrees off, of 360. In three places without stripes the likeness is −0.11 to 0.07.
- **Run:** `python -B analysis/harvest-marks/jalvinsach_width.py`; the mask: `lead_check.py` and `coordinator_check.py` in the same folder
- **Seen beforehand:** the stripes had been seen to cross the middle before the test was written. The mark, better than 95% of other phases, was set before measuring.
- **Did not decide:** the step in the density of dots at column 500 is larger than at 89% of other columns. The measure is coarse and does not follow the stripes.
- **How the mistake arose:** the [[test-log-dots#which-other-pictures-are-two-woven-together|test for woven pictures]] finds that rows two apart agree and neighboring rows do not. At half the true width every picture gives this result. The page named the width of 1,000 as a rival and called it less likely, without a test.
- **Other pictures with this result:** in [[fond|FOND]], [[golden|GOLDEN]] and [[harvest|HARVEST]] the pictures alternate along a row, pixel by pixel. A wrong width cannot produce that.
- **Earlier tests:** those that took the even and odd rows apart hold for the left and right half. Those that compared the whole at a width of 500 mixed the halves and have to be repeated.
- **Raw results:** `jalvinsach_width.txt` and `coordinator_check.txt` in `analysis/harvest-marks/`

### Where do BROTHER's 16 surplus colors lie? <span id="where-do-brothers-16-surplus-colours-lie"></span>
Very likely one in each of videos 16 to 31. Without them the 32 videos hold exactly 512 × 512 colors, and the picture can be drawn with every pixel in its place.

**Question:** with the repeated frames removed, [[brother|BROTHER]]'s videos hold 262,160 colors, and 512 × 512 is 262,144. Laid out as they are, the picture leans by 16 pixels from top to bottom. Which 16 are too many?

- **Date:** December 24, 2026. **Status:** run once. The first prediction, 8,192 colors in every video, was wrong. The second was written after the counts were seen and before the picture was tested.
- **Inputs:** BROTHER 0 to 31, 23 colors a second in videos of 30 frames a second.
- **Counts:** videos 0 to 15 hold 8,196 colors each, 16 to 30 hold 8,197, and 31 holds 8,069. If every video had 8,196 and the last the rest, 8,068, the total would be 262,144. So one is expected to be too many in each of 16 to 31.
- **Method:** the row before a join between two videos should resemble the row after it. The likeness was compared with and without one color dropped, and for 300 random choices of 16 videos.
- **Run:** `python -B analysis/brother-texture/lead_check.py`, with numpy and Pillow
- **Result:** between videos 0 and 15, 14 of 15 joins are better with nothing dropped (mean 0.34 against 0.22). Between 16 and 31, 9 of 15 are better with one dropped (0.39 against 0.36). With one dropped from each of 16 to 31 the rows at the joins have a likeness of 0.356. The random choices reach 0.321 in the middle and 0.350 at most.
- **Edges, with the first color of videos 16 to 31 left out:** left meets right without a shift (0.30, neighboring columns inside 0.40). Top meets bottom one pixel over (0.32, inside 0.36), and without a shift nearly as well (0.30). The prediction of no shift failed there by this small margin. Many lines in the picture run at 45 degrees, which makes neighboring rows fit about as well one pixel over. With the last color left out instead, the sides give 0.44 and top meets bottom two pixels over. This entry and others first gave those figures; the next point excludes that layout.
- **First or last:** the joins above do not tell which color of a video is the extra one. A second program (`surplus.py`) used the lines of the picture, which run at 45 degrees [[test-log-sizes#are-brothers-slanted-lines-a-layer-511-pixels-wide|to within about 0.01 pixel a row]], to count the extra colors at each join separately. All 15 joins from 0-1 to 14-15 fit best with none, and all 16 from 15-16 to 30-31 with exactly one. **The first color of videos 16 to 31 is therefore the extra one.** Top then meets bottom one pixel over, as neighboring rows inside do. The pictures were made again with this.
- **Raw results:** `lead_check.txt`, `brother-exact.png` and `brother-exact-tiled.png` in `analysis/brother-texture/`

### True sizes

Many videos were made at one frame rate and saved at another, so some frames are repeats and the picture comes out with an odd width. This test removed the repeats. Round sizes appear, such as 512 × 512 for BROTHER, which is good evidence that the pictures' real sizes have been recovered.

**Question:** how many pixels did each picture have before the video changed its frame rate?

- **Date:** December 23, 2026. **Status:** Repeated for BROTHER and the row widths.
- **Inputs:** frame colors.
- **Method:** find the original speed from where frames repeat or vanish. Then frames × speed ÷ 30 gives the pixels.
- **Run:** `python3 -I analysis/pictures-study/widths.py FILE.rgb...` and `python3 -I analysis/pictures-study/unrate.py 23 OUT.rgb $(ls viewer/composites/series/brother-*.rgb | sort -V)`
- **Result:** BROTHER gives 262,160 frames, 512.02 squared. LOCK repeats every 197.
- **Could not see:** the exact speed on its own, for speeds above 30. The round sizes are what confirm it. FOND was only likely here; [[fond#size|a later count of every frame]] gives exactly 45,600 colors, or 200 × 228 (`analysis/fond-page/walk/output.txt`). BRINE was only likely too, until [[test-log-sizes#checking-the-sizes-against-the-2022-pictures|a later check]].
- **Raw results:** `unrate.txt` and `widths.txt`, saved again

::evidence analysis/pictures-study/unrate.py | puts frames back

### The tiny text in HARVEST and GOLDEN

Both pictures hold a line of text too small to read plainly, for which a sentence had been proposed. This test drew the proposed sentence and others and compared them with the marks. HARVEST's sentence fits twice as well as the best of 60 others. GOLDEN's cannot be confirmed from the video, and rests on a clearer picture posted in 2022. **Later result, December 25, 2026:** [[test-log-pictures#do-goldens-marks-alone-show-the-words-there-is-always-more|a better way of drawing]] confirms GOLDEN's as well.

**Question:** do the guessed sentences fit better than other sentences?

- **Date:** December 23, 2026. **Status:** Repeatable. The first output was not saved.
- **Inputs:** frame colors of HARVEST and GOLDEN. Fonts: Liberation Sans, Liberation Serif, DejaVu Sans, DejaVu Sans Condensed.
- **Method:** draw the sentence small, stretch it to the measured length, outline it and compare. Do the same with 60 or 150 other sentences.
- **Run:** `python3 -I analysis/pictures-study/textfit.py viewer/composites/one-offs FONT...`
- **Result:** HARVEST's sentence fits at 0.223, and the best of 60 others at 0.111. **GOLDEN's does not hold up on the video:** it fits at 0.233, and 135 of 150 others fit better. The support for it comes from the 2022 picture, a separate test.
- **Could not see:** other fonts, or a sentence with a wrong letter or two.
- **Raw results:** `textfit.txt`, saved again

::evidence analysis/pictures-study/textfit.py | the test
- **Run again, December 23, 2026:** `analysis/colour-text/tiny_text.py`, with the same fonts and other sentences. HARVEST at 700 wide fits at 0.224, and the best of 60 others at 0.119. GOLDEN with the second picture left out fits at 0.222, and 137 of 150 others fit better. The second picture is not the reason that GOLDEN's sentence fails. Raw results: `analysis/colour-text/tiny_text.txt`

### EL is 70 wide

EL, RIA and LEE are series of short clips in which each clip is one pixel. This test looked for the row width that makes neighboring rows most alike. The widths are 70 for EL, 25 for RIA and 128 for LEE.

**Question:** how wide are the rows of [[el|EL]], RIA and LEE?

- **Date:** December 23, 2026. **Status:** Repeated for the widths the wiki gives. The first output was not saved.
- **Inputs:** clip colors in `analysis/blends/data/`, from list `twitter-clips`.
- **Method:** compare the colors of clips a fixed distance apart, for every distance up to 400 (100 for RIA). Missing clips are skipped.
- **Run:** make EL.npz as in "Shapes shared by the numbered pictures", then `python3 -I analysis/blends/8_width.py EL.npz 400`
- **Result:** EL 70, RIA 25, LEE 128, each the clear winner. EL 70 stands 5.2 spreads out from the rest, against 4.1 for the runner-up.
- **Could not see:** a width over the limit.
- **Raw results:** `width_el.txt`, `width_ria.txt` and `width_lee.txt`, saved again

::evidence analysis/blends/8_width.py | the test

### Row widths of FMI, REVI and STRAND

These series of the second Twitter account were made at 25 pictures a second and saved at 30. Without the repeated frames FMI is 78 × 92, REVI 32 × 32 and STRAND 599 wide.

**Question:** how large are the pictures of [[fmi|FMI]], [[revi|REVI]] and [[strand|STRAND]]?

- **Date:** December 23, 2026. **Status:** Repeated.
- **Inputs:** the 16 videos of FMI, REVI, two copies of STRAND from YouTube, and extra's picture of STRAND.
- **Method:** leave out every sixth frame, then compare pixels a fixed distance apart, for every distance. In FMI only pairs inside one video were used.
- **Run:** `python3 -B analysis/twitter-pages/later.py WORK`, then `python3 -B analysis/twitter-pages/draw.py WORK`
- **Result:** FMI scores 0.93 at 78 and has 7,176 pixels, exactly 78 × 92. Its bottom is unbroken only with FMI 15 before FMI 14. REVI has 1,024 pixels, and 32 stands out most from its neighbors, narrowly. STRAND scores 0.29 at 599. extra's picture has the right width but kept the repeats.
- **Also measured:** [[ria|RIA]] is best at 25 again, on only 124 pairs of clips.
- **Could not see:** a row length for the lower half of STRAND.
- **Changed after looking:** the exchange of FMI 14 and 15.
- **Raw results:** `later.txt` and `draw.txt` in `analysis/twitter-pages/`

::evidence analysis/twitter-pages/later.py | the sizes

### How wide are the third channel's pictures?

The disputed third channel has 17 videos whose pictures need a row width. This test tried the possible widths for each. Six gave a clear answer, and the other eleven gave none.

**Question:** which row widths fit the [[third-channel|third channel]]'s videos?

- **Date:** December 23, 2026. **Status:** Repeatable.
- **Inputs:** 17 videos in `viewer/composites/one-offs/`
- **Method:** compare each pixel with the one a given number of places later, for up to 3,000 places, and look for narrow peaks.
- **Run:** `python3 analysis/third-channel/widths.py viewer/composites/one-offs`
- **Result:** clear widths for PORT 398, RUN 539, NODE 839, COEF 99 to 100, CFO 438 and GEN 288. None for the other eleven.
- **Since then:** these widths count repeated frames. The [[test-log-sizes#true-sizes-on-the-third-channel|next entry]] gives the true ones.
- **Could not see:** wider pictures. For AZO 0 the poorer copy was used.
- **Raw results:** `analysis/third-channel/widths.txt`

### True sizes on the third channel

This test looked for exact sizes in the third channel's videos by removing repeated frames, as had worked for the accepted channels. It gave five exact sizes, and a width of 1,664 for the three parts of FORM joined together.

- **Date:** December 23, 2026. **Status:** Repeatable. PORT, RUN and NODE's sizes were checked with a second script.
- **Inputs:** list `third-channel-text-and-widths`.
- **Method:** take out the repeated frames, then compare the colors with themselves at every shift from 12 to half the length.
- **Run:** `widths.py`, `form.py` and `sizes25.py` in `analysis/widths-and-delock/`
- **Result:** the [[true-sizes|table of true sizes]], and FORM at 1,664. That scores 24.7 joined, where chance gives about 5. A second look at 400 other widths found none as good in any of the three videos.
- **Could not see:** COEF's exact size, or how tall FORM was meant to be.

### Which other videos have a round size?

This test searched the remaining videos for repeated frames and for frame counts that fill an exact square. It gave 500 × 500 for JALVINSACH, which [[test-log-sizes#is-jalvinsach-one-picture-1000-pixels-wide|proved to be 1,000 × 250]]. Its result for FEND, 10 colors a second, was doubted at first and then confirmed.

**Question:** which videos hold an exact, whole-number picture?

- **Date:** December 23, 2026. **Status:** Repeatable.
- **Inputs:** everything in `viewer/composites/`. No list of files was made.
- **Method:** look for a rhythm of repeated frames, count the frames, and test the width of three videos.
- **Run:** `python3 -I analysis/frame-speed/speeds.py`, then `python3 analysis/pictures-study/widths.py viewer/composites/one-offs/{jalvinsach,stem,harvest}.rgb --max 1600`
- **Result:** FOND runs at 4 pictures a second and BROTHER at 23. [[jalvinsach|JALVINSACH]] has 250,000 frames, enough for 500 × 500. This test also gave FEND 10 a second. [[test-log-sizes#checking-the-sizes-against-the-2022-pictures|A later check]] found no exact repeats in FEND 0 and 1 and withdrew it for them. It holds after all: their colors last three frames too, with small changes added inside each group (`analysis/joining/fend_rate.txt`, `analysis/text-pages/fend_check.txt`).
- **Could not see:** speeds above the saved one, and videos whose colors change slowly.
- **Raw results:** `analysis/frame-speed/`

### Checking the sizes against the 2022 pictures

An account posted clean versions of several pictures in 2022. This test used them, and the videos, to check the sizes found earlier. BRINE is confirmed at 1000 × 160, CULLET is 960 wide and not 722, and STEM has no width that fits.

**Question:** are the [[true-sizes|true sizes]] on this wiki right, and can the speed be found when pixels were lost?

- **Date:** December 23, 2026. **Status:** Run once. The lead checked CULLET and STEM with a separate script.
- **Inputs:** one color per frame of every video on the true sizes page, and the BRILL and LOCK pictures posted in 2022.
- **Method:** count color changes where repeats are due, take the repeats out, and score every row length. Then lay [[brill-49999|BRILL 49999]] and [[brine|BRINE]] on the 2022 BRILL picture at every speed from 30 to 70 (BRINE 50 to 60). For [[lock|LOCK]] and [[clean|CLEAN]], score pairs of speed and width from the video alone.
- **Run:** `check.py`, `against2022.py`, `dropped.py` and `lead_check.py` in `analysis/true-sizes-page/`. Each gives its command in its first lines.
- **Result, BRINE:** 1000 × 160 at 55.5 a second. All 16 videos fit best there (0.96 to 0.99).
- **Result, BRILL 49999:** 38.00 a second, 0.987. At 37.98 and 38.02 it is 0.57.
- **Result, [[cullet|CULLET]]:** 960 pixels wide, not 722. The entry first said "made at 25 a second"; this explanation of the repeated frames [[cullet|has been withdrawn]]. The lead's script agrees, and at 960 its edges stand upright (`cullet-960.png`).
- **Result, [[stem|STEM]]:** first read as made at 25 a second. This [[test-log-files#which-repeats-are-a-change-of-speed|has been withdrawn]]: one corner in six is sent twice. About 833,333 of its million frames are pixels, and nothing points to a row of 1,000. Its best row lengths are 80, 240, 320 and 400. [[test-log-sizes#how-wide-is-stem|The next test]] shows why.
- **Later check, December 25, 2026:** BRILL's numbered short videos give the same speeds without the 2022 picture, 38.00 for BRILL 49999 (0.98) and 55.50 for BRINE 0 and 1 (0.985 and 0.986) (`rivals.py`).
- **Could not see:** LOCK's and CLEAN's speeds from the video alone. For LOCK the right answer came third of 186. DUAL and JALVINSACH have the right count for a square, but no picture that proves it.
- **Raw results:** the `.txt` files in the same folder

### How wide is STEM?

No row width had made a picture of STEM. This test found the reason: its colors are not pixels but points in space. They draw one shape, of six flat discs, a ball and a small lump, about 3.4 times over, turned each time.

**Question:** how wide and tall is [[stem|STEM]]'s picture?

- **Date:** December 23, 2026. **Status:** Run once, and the main result checked by a second method. The first measures were written beforehand, in `CHECKS.txt`. Later steps were added after seeing results, and are marked there.
- **Inputs:** the frame colors of STEM, CULLET, PORT, RUN and six MOTH videos in `viewer/composites/`.
- **Method:** take out the repeated frames and look for one row length, testing the measures first on CULLET, PORT and RUN. Then find how long each color lasts and where the pattern comes around, and fit each round to the first as a solid body that has been turned.
- **Run:** `widths.py`, `explore.py`, `fives.py`, `solid.py FOLDER` and `shape.py FOLDER` in `analysis/stem-size/`, from the project folder.
- **Result:** no width. STEM is a 3D shape. Each color lasts six saved frames, so there are about 166,667 colors. The same 49,032 come round about 3.4 times, turned by 91, 50 and 152 degrees from the first round. A turn and one scale explain 0.954 to 0.958 of the later rounds, on points not used for the fit, where 1 is perfect. With the rounds slid by random amounts, the best of 20 tries was 0.36.
- **Second check:** `lead_check.py` fits nothing. It compares the distances between 200,000 pairs of points, which a turn does not change. They agree at 0.976, 0.978 and 0.977 in the later rounds. The best of 579 other places is 0.793, and the middle one 0.08. The colors themselves disagree: green in the fourth round runs opposite to the first (-0.95).
- **Result, the shape:** six flat, round discs, five with a radius of 12 to 16 color steps and one of 7, a ball, and a small lump.
- **Later:** the list of points in order showed eight discs, not six ([[stem|STEM's page]]).
- **Failed:** counting upright edges by column got all three known widths wrong. Comparing each pixel with the one a row later got all three right, but on STEM its best length changes from part to part. The count of key frames is not reliable either: the file has 27,322 more packets than shown frames.
- **Not reproducible:** the first and last point of each disc came from a script that was not kept. The ranges are typed into `shape.py`.
- **Could not see:** what the object is. Points are only good to about one color step.
- **Raw results:** the `.txt` files in the same folder

### Are STEM's groups of frames squares?

STEM's frames come in groups of six. This test measured the first seven groups, which are large enough to see, and found that each traces the four corners of a square and returns to the first. The later groups fit the same pattern but are too small to measure one by one.

**Question:** each group of six frames in [[stem|STEM]] seemed to hold one color. The first seven groups hold several bright ones. What are they?

- **Date:** December 23, 2026. **Status:** Run once. Found by looking at the first frames, after Lukidot's 3D picture showed lone dots there, then measured.
- **Inputs:** STEM's frame colors.
- **Method:** leave out the repeated frame, and take the other five as places in space. A closed square needs its fifth point on the first, both diagonals with the same middle and length, and 90 degrees between them.
- **Run:** `squares.py` in `analysis/stem-size/`. `outliers.py` finds the lone dots.
- **Result:** all of the first seven groups are squares. The diagonals are 47 to 265 color steps long and differ by at most 6. Their middles are at most 5 apart, they cross at 86 to 95 degrees, and the fifth point is within 5 of the first.
- **The rest of the video:** the squares are too small to measure one by one. In the 28,093 later groups with the clearest movement, the fifth point is 1.8 steps from the first, and the third is 3.7. These distances are the differences in red, green and blue added up. A held color with noise would give the same for both.
- **Could not see:** why the first seven are large. The size and direction of the small squares would need the rounds averaged.
- **Raw results:** `squares.txt` and `outliers.txt`

### What size is BRING?

This test looked for the row length and the size of BRING's picture. A row takes 73.5 frames, and the picture is probably 147 × 147, sent at 60 pixels a second and saved at 30, so that every second pixel is missing.

- **Date:** December 23, 2026. **Status:** Run once. No criteria were written beforehand.
- **Inputs:** `viewer/composites/one-offs/bring.rgb`, 10,806 frame colors.
- **Method:** compare the brightness of every frame with that of a later one, at every distance from 5 to 2,199 frames. Then find the best distance near each whole number of rows, up to 40. Then place the frames as every second pixel of a square.
- **Run:** `python3 -I analysis/second-pages/widths.py` and `python3 -I analysis/second-pages/bring.py`
- **Result:** the best distance is 147 frames (0.313; the median of all is -0.001), and 73 and 74 give 0.265 and 0.311. Every even number of rows that was scored gives exactly 73.500 frames a row; at 40 rows the peak is at 2,940. That makes 147.02 rows. A square of 147 needs 10,804.5 frames, 1.5 fewer than there are.
- **Could not see:** whether the picture is a square. That is assumed, and the speed of 60 follows from it. No complete copy is known.
- **Raw results:** `widths.txt`, `bring.txt` and `bring.png` in `analysis/second-pages/`

### Does FOLD have a row length?

This test looked for a row length in FOLD, which has usually been laid out 37 wide. None was found, and 37 is only the video's length in seconds.

- **Date:** December 23, 2026. **Status:** Run once. No criteria were written beforehand.
- **Inputs:** `viewer/composites/one-offs/fold.rgb`, 1,110 frame colors.
- **Method:** as for BRING above, for distances of 5 to 369 frames, with and without slow drifts.
- **Run:** `python3 -I analysis/second-pages/widths.py`
- **Result:** the highest scores are 0.093 (at 35 and 52) as saved, and 0.101 (at 166) without drifts. Over 365 distances, unrelated frames would reach about that. 37 is not among the ten best. 37 × 30 is complete only because the video lasts 37 seconds at 30 frames a second.
- **Could not see:** a row in a picture whose neighboring rows are not alike, or one longer than 369 frames.
- **Second run, December 24, 2026:** `python3 -B analysis/fold-page/rows.py` leaves out the repeated first frame and takes distances of 5 to 554 frames. The best scores are 0.10, and 0.11 without slow drifts. In 1,000 random orders with runs of like frames kept together, 90.5 to 96.9% have a best score at least as high. No criteria were set beforehand. Separate code (`coordinator_check.py`) gives 0.11 at best and 0.05 at 37.
- **Raw results:** `analysis/second-pages/widths.txt` and `analysis/fold-page/rows.txt`

### Do DIAGONAL's colors come in groups of three? <span id="do-diagonals-colours-come-in-groups-of-three"></span>

**Later result, December 24, 2026:** the groups are very likely triangles that [[test-log-colours#do-diagonals-triangles-join-or-are-they-corners-of-squares-as-in-slim|join to one surface]].

This test asked how often DIAGONAL shows a new color. Most clear changes fall on every third frame, so its 44,100 frames form 14,700 groups of three; whether a group is one color or three points is not known.

- **Date:** December 23, 2026. **Status:** Run once. No criteria were written beforehand.
- **Inputs:** the frame colors of [[diagonal|DIAGONAL]] and of eight other videos, from `viewer/composites/`.
- **Method:** list the frames where a channel changes by more than 6 of 255, and count them by their place in groups of 2, 3, 5, 6 and 12 frames. Repeat for each tenth of the video.
- **Run:** `python3 -I analysis/second-pages/diagonal.py`
- **Result:** 74.0% of 2,028 changes fall on the first frame of a group of three, where chance gives 33.3%. In the tenths of the video it is 57 to 81%. JALVINSACH, RAPID, GOLDEN, BRING, FOLD and BROAD 0 give 32 to 35% on every place. No row length was found, at 210 or elsewhere (`widths.txt`).
- **Could not see:** whether each color was held for three frames, with small changes added by compression, or whether each group is three points, such as the corners of a triangle.
- **Raw results:** `analysis/second-pages/diagonal.txt`

### Do the first frames of season 11 hold a text?
No text was found. The colors in Suspects' file are right, but neither row length is supported, and the shapes are not shown to differ from those in shuffled copies. A text in another order or row length is not excluded.

**Question:** on December 25, 2026, Suspects reported what might be characters or a cipher in the 411 videos of season 11, drawn from their first frames in rows of 58 and 90, and connected them with the "10x10" speech. Do they hold up?

- **Date:** December 25, 2026. **Status:** run once; the blind test with two of three viewers.
- **Inputs:** Suspects' `Season11.json` and picture; the 411 clips; the list of upload times; seasons 9, 10, 12, 13 and 14 for comparison.
- **Method:** row lengths of 12 to 205 were compared with 1,000 copies in which pieces of 5 to 20 videos were shuffled. For shapes, the brightest 100 videos were marked and compared with 36 characters of a pixel font fixed beforehand. The score is the mean likeness of the best eight places.
- **Run:** see `commands.txt`.
- **Result, data:** all 411 videos and colors are identical to those read here. The order is that of the file times. By upload time only 69 videos have the same place.
- **Result, row length:** the best is 97, and 26.6% of the copies reach as much. By upload time it is 180 (18.9%). `tools/best_width.py` reports no width.

| | Season 11 | Above shuffled copies | Above 144 neighboring stretches |
| --- | --- | --- | --- |
| Rows of 58 | 0.493 | 96.2% | 97.2% |
| Rows of 90 | 0.586 | 37.1% | 47.2% |

- **Result, shapes:** 97.5% was required in both columns. Rows of 58 miss it narrowly, but seven of the 61 lengths from 40 to 100 score higher than 58 (added later).
- **Result, viewers:** two viewers ranked season 11 fifth of 25 panels in rows of 58, and not among the first five in rows of 90.
- **Result, "10x10":** the phrase belongs to [[nameless|the nameless video]] of January 2016, almost seven months later. The sounds of season 11 are 397 single characters and 14 whole readings, and "10X" occurs in neither order.
- **Control:** written words of six characters with 20% of the cells changed pass the test of shapes in 200 of 200 cases (58) and 189 of 200 (90). The viewers placed a damaged word first and second.
- **Failed checks:** letters in rows of 58 were recognized by their row length in only 60 of 200 cases, so the missing row length does not exclude a text. No viewer read a character of the damaged word correctly. A third viewer was stopped by a safety check and gave no answer; the mark could no longer be met.
- **Could not see:** other alphabets, codes, other orders of the videos, and text in the red or black layer beyond a brief comparison.
- **Later result, December 25, 2026:** in [[test-log-original#which-results-rest-on-the-order-of-the-original-series|a better order]] the best row length is 141, which 67.3% of the copies reach. Rows of 58 lie above 55.9% of the shuffled copies, and rows of 90 above 90.7%. No row length is supported.
- **Raw results:** `CHECKS.txt`, `data.txt`, `shapes.txt`, `later.txt` and `viewers.tsv` in `analysis/skill-share/`

::image analysis/skill-share/sheet-a.png | Season 11 in rows of 58 (panel 23) among 24 comparisons made by the same steps

## Pictures with videos missing

### Does a trained model of pictures place the videos better?
Yes, on known pictures and on seasons 4, 5, 7b and 17. On season 16 it scores slightly lower than the earlier picture.

**Question:** the two earlier programs put about 41 of 100 neighboring pixels in the right place when 10% are lost. Can a model that has learned what pictures look like do better?

- **Date:** December 24, 2026. **Status:** run once. One rule was changed after season 17's first picture had been seen, on known pictures only; all tests were then repeated.
- **Inputs:** the colors and both upload times of seasons 17, 16 and 4. For the test, 24 public-domain pictures and ten stretches of [[brill|BRILL]], none of them used in the design.
- **Method:** a network trained on 1,215 public-domain pictures and 500 drawings states how probable a color is at each place. Many layouts are drawn from these probabilities and combined into one. The network adds no colors.
- **Run:** `sh analysis/straighten2/run.sh 17:100 16:100 4:92 5:100 7b:100`

| Right pairs within one column | 10% lost | 20% | 35% |
| --- | --- | --- | --- |
| New method, pictures | 0.71 | 0.59 | 0.41 |
| Better of the two earlier programs | 0.42 | 0.37 | 0.31 |
| New method, BRILL | 0.80 | 0.71 | 0.49 |
| Better of the two earlier programs | 0.66 | 0.56 | 0.41 |

| Score on hidden videos | Season 17 | Season 16 | Season 4 | Season 5 | Season 7b |
| --- | --- | --- | --- | --- | --- |
| Earlier alignment | 0.579 | 0.392 | 0.402 | 0.212 | 0.291 |
| `st.py` alone | 0.222 | 0.392 | 0.332 | 0.206 | 0.271 |
| New alignment | 0.640 | 0.355 | 0.479 | 0.290 | 0.408 |

- **Control:** the seasons with runs of 20 to 60 videos in random order score at most 0.539, 0.049 and 0.350 on one hidden fifth. The true order scores 0.709, 0.369 and 0.468. Seasons 5 and 7b, run on December 25, score 0.256 and 0.403; in pieces they reach at most 0.109 and 0.230, and fully shuffled 0.029 and 0.022.
- **Seasons 6 and 10, December 25, 2026:** these had not passed the earlier test. Season 10 scores 0.088 in its true order; the ten scrambled copies reach at most 0.023. The margin is 0.065, where the earlier test required 0.10, so the season does not pass. Its first fifth scores below zero. Season 6 scores −0.025, below eight of its copies, and shows nothing at this width.
- **Seasons 1, 3, 9 and 13, December 25, 2026:** none passes. Season 3 scores 0.211 against 0.136 for its best copy, and season 9 scores 0.165 against 0.124. Both stand above all ten copies, but the margins of 0.075 and 0.041 are below the 0.10 required. Season 13 scores 0.158, below the best of its copies in pieces (0.188). Season 1 scores −0.010, below six of its copies. 
- **Seasons 14 and 11, December 25, 2026:** neither passes. Season 14 scores 0.111, below the best of its copies in pieces (0.201). Season 11 scores −0.034, below seven of its ten copies. All 13 seasons have now been tried with this method.
- **Second check:** `coordinator_check.py`, separate code on the saved layouts, counts 0.70 right pairs in the pictures at 10% loss, against 0.41 for the better earlier program. In season 17 a hidden video resembles the one above it more than 66 to 68% of the colors nearby; in copies with runs in random order it is 52 to 61%, and by chance 50%. For season 16 the figures are 66 to 67% against 51 to 52%, and for season 4 they are 66 to 69% against 58 to 64%.
- **Width:** season 17 fits best at 99 to 102, where the upper end is less certain. The second half of season 16 needs at least 100. Season 4 allows 84, and 92 to 112. Seasons 5 and 7b fit best at 104. The range used held the true width in 90% of 30 known cases.
- **Failed:** correcting the order of neighboring videos by their colors.
- **Limits:** the method's own estimate of its right pairs is too high, 0.78 where 0.71 is true. With 35% missing and the poorer order of season 4, 34 of 100 pairs are right. Season 4's new picture has a step near row 51 that five check runs do not share.
- **Could not see:** the true number of missing videos, the slant of the picture, and single gaps in areas of one color.
- **Raw results:** `CHECKS.txt`, `test.txt`, `steady.txt`, `fine.txt`, `coordinator_check.txt` and `season-*` in `analysis/straighten2/`

### Do the rows of season 17 line up, and at what width? <span id="what-did-the-earlier-alignments-of-season-17-give"></span>
They line up better than in all 36 scrambled copies, also when the runs are repeated, so a picture is likely. The width is not settled: 116 scores highest, but 112, 124 and 156 score almost the same. At their true widths none of 24 known pictures reaches the score of the best copy, so the test misses most real pictures.

**Question:** [[season-17|season 17]] has 5,367 videos, one color to a video, and its rows repeat at about 95 as posted. When a program leaves places empty for missing videos, do the rows line up better than in scrambled copies, if the season and every copy may each take the best of the same row widths?

- **Date:** December 25 and 26, 2026. **Status:** this test was run once, with one change of plan. It was not the first of the season: [[test-log-sizes#can-the-pictures-of-the-original-series-be-straightened|two earlier programs]], [[test-log-sizes#does-a-trained-model-of-pictures-place-the-videos-better|the trained model]] and [[test-log-sizes#do-seasons-4-5-7b-16-and-17-stand-above-copies-with-turned-rows|the strict test]] had been run on it at a width of 100. The videos and the model are the same, so the result is a stricter repetition and not independent evidence. The marks, widths and copies were written down before the first run. **The repeated runs, and a shorter test of the known pictures, were decided after provisional scores at 13 of the 26 widths had been seen.** The marks for the repeated runs were written before those runs.
- **Discarded runs:** the test was begun with the uncompiled program and started again after 60 runs, before any score of the season was looked at, according to the notes. In those runs the season scored highest at 100 wide, 0.703, and 0.662 at 116. In the counted runs it scores 0.661 at 100 and 0.685 at 116. The best width therefore changes from run to run. The files are in `version-1/`.
- **Earlier work:** Lukidot, a member of the community, shared an alignment of this season made by hand on May 30, 2026. This test did not use it, and its layout is not compared here.
- **Inputs:** the colors and upload order of all 5,367 videos, and eight public-domain pictures. Eight of the videos are saved as sound only; the program took their missing color as black. The pictures were not used to train or design the program, but had been used in its own final test.
- **Method:** the program of [[test-log-sizes#does-a-trained-model-of-pictures-place-the-videos-better|the trained model]], with the same weights and steps, compiled to run faster. One fifth of the videos is hidden. The score states how much closer their colors are to the video above than to those beside it. Every list was placed at the 26 widths 60, 64 ... 160 and counts with its highest score.
- **Copies:** 36. In 20 the rows are turned around by a random amount, with row lengths drawn from 60 to 160; 10 are in pieces of 20 to 60 videos in random order; in 6 every video is moved by up to 50 places.
- **Slow lists:** eight lists with exactly the season's colors and no rows. Four drift slowly. Four have a color cycle about 95 videos long whose length and pattern change.
- **Marks:** the season must score above all 36 copies. It counts toward a picture only if it also scores above all slow lists, and its large shapes continue better than in all 20 turned copies. For the repeated runs, the lead holds if the season's mean is above that of each of its three closest copies by more than two standard errors.
- **Run:** `run.py` from a list of 1,333 runs, then `report.py`, `starts.py` and `draw.py`, in `analysis/season-17-width/`. About 11 hours on a graphics card.

| Best of 26 widths | Score | Its width | Large shapes |
| --- | --- | --- | --- |
| Season 17 | 0.685 | 116 | 0.582 |
| Highest copy in pieces (of 10) | 0.663 | 128 | 0.052 |
| Highest copy with turned rows (of 20) | 0.605 | 120 | 0.417 |
| Highest copy with moved videos (of 6) | 0.095 | 64 | 0.002 |
| Highest list with a color cycle (of 4) | 0.285 | 120 | 0.432 |
| Highest list with slow drift (of 4) | 0.162 | 132 | 0.054 |

The large shapes are the highest of each kind, not always those of the list with the highest score.

| Eight more runs each, other random starts | Mean score | Lowest to highest | Same video above in two runs |
| --- | --- | --- | --- |
| Season 17, 116 wide | 0.653 | 0.636 to 0.673 | 62% |
| Turned copy 20, 120 wide | 0.547 | 0.518 to 0.582 | 42% |
| Copy in pieces 1, 116 wide | 0.391 | 0.206 to 0.542 | 25% |
| Copy in pieces 2, 128 wide | 0.267 | 0.159 to 0.349 | 19% |

- **Result:** all marks are met. The first lead, 0.022, is smaller than the usual difference between two runs. In the repeated runs the season leads the closest copy by 0.105, which is 12 standard errors. The copy that came nearest at first, 0.663, had been lucky: its mean is 0.267.
- **Width:** the season scores 0.685 at 116, 0.681 at 112, 0.680 at 156 and 0.678 at 124. Compared with the mean of the turned copies at each width, 124 is best. At the widths from 113 to 119, tried afterwards and not judged, it scores 0.613 to 0.691, the highest at 117.
- **Gaps from run to run:** by the mark set beforehand, a mean of 50% or more, the season's gaps land in the same places. Between videos 2,100 and 2,330 they do not: the eight runs leave 96 to 250 places empty there, and disagree on how far the lower part lies to the side.
- **Known pictures:** eight pictures with the season's colors and length, each with 10, 25 and 40% of the pixels removed, were placed at their true widths. None of the 24 scores above 0.663; the highest has 0.601. The bar is a single run of one copy, and a lucky one. A miss therefore says little against a picture.
- **Finding the width:** four of the pictures, picked by a fixed rule, were also placed at all 26 widths. The best width is right within 4 in one of them (88 for 84). In the others it is 136 for 95, 132 for 108 and 148 for 120. The best width of the season is therefore weak evidence for the true one. With its choice of widths one of the four, 0.674 at the wrong width, also scores above the best copy.
- **Moving parts of the picture:** after the drawing had been seen, two further steps were tried on seasons 17, 4 and 5, with marks set beforehand. One looked for the picture's own left and right edge, the other moved everything below a break to the side. Neither was shown to help: 27, 26 and 9 of 36 copies gained as much from the second step. The files are in `frame-slide/`.
- **Limits:** one hidden fifth. Only three of the 36 copies were repeated, and they were chosen by their scores. Copies in pieces and with turned rows still hold parts of the real order. Without a picture, the first mark is met by chance in about 1 of 37 such tests.
- **Could not see:** the true width, what the picture shows, the place of single gaps, and widths above 160. A cycle of colors that changes a little on each round is not fully excluded.
- **Raw results:** `CHECKS.txt`, `report-final.txt`, `starts.txt` and the `runs-2-*.tsv` files in `analysis/season-17-width/`. The layouts that part B of `starts.txt` and `draw.py` need are in `layouts/`

### Why do two programs disagree on seasons 4, 5 and 7b?
For seasons 5 and 7b, because `season_gaps.py` sorted the videos by a less exact order. In the better order both pass. For season 4 the order is not the cause: the two programs judge it differently whichever scrambled copies they are given.

**Question:** `season_gaps.py` had passed season 4 and failed 5 and 7b in the row score. [[test-log-sizes#do-seasons-4-5-7b-16-and-17-stand-above-copies-with-turned-rows|The strict test]] gave the reverse. Is the order of the videos the cause, or the copies?

- **Date:** December 26, 2026. **Status:** run once, with criteria written first.
- **Inputs:** `analysis/videos.csv`, the community's list of upload times of February 23, 2016, and the copies of both tests.
- **Method:** the program was run again with only the order changed, to the earlier of two upload times, as in the strict test. For season 4, each program was then also given the scrambled copies of the other.

| Season | Row score, first order | Row score, better order | Highest copy | Shape score, better order | Highest turned copy |
| --- | --- | --- | --- | --- | --- |
| 4 | 0.289 | 0.449 | 0.337 | 0.578 | 0.428 |
| 5 | 0.026 | 0.191 | 0.146 | 0.340 | 0.238 |
| 7b | 0.117 | 0.336 | 0.269 | 0.543 | 0.411 |
| 16 | 0.387 | 0.434 | 0.260 | 0.089 | 0.077 |
| 17 | 0.561 | 0.593 | 0.466 | 0.561 | 0.382 |

- **Result:** all five seasons pass both scores in the better order. Season 16 passes the shape score by 0.012, which decides nothing. Seasons 6, 9 and 10 still fail the row score.
- **Season 4:** `season_gaps.py` places it above all copies of both tests, by 0.112 and 0.167. The network of the strict test places two copies as high in both, and season 4 lies 0.078 and 0.047 below the highest. Which program is right is not known, and season 4 remains open.
- **Number of gaps:** in the better order, season 17 has fewer gaps than three of its five copies, and seasons 4, 5, 6 and 10 have fewer than one or none. The number is still no count of missing videos.
- **Limits:** one hidden fifth and the middle 1,800 videos. The better order had been chosen because it fits the colors of these seasons best, which may favor the true order.
- **Raw results:** `CHECKS.txt` and the outputs in `analysis/order-and-copies/`

### Does the lead of seasons 5, 7b and 16 survive a free choice of row width?
It does for seasons 5 and 7b, and their leads do not shrink. Season 16 also stays above all of its copies, but large shapes do not continue better in it than in four of them, so it remains undecided. No row width is settled.

**Question:** in [[test-log-sizes#do-seasons-4-5-7b-16-and-17-stand-above-copies-with-turned-rows|the strict test]] seasons 5, 7b and 16 scored above 36 scrambled copies each, at a row width of 100 for all. That width had been chosen on the true order, which favors it. Does the lead remain when the season and every copy may each take the best of the same eight widths?

- **Date:** December 25, 2026. **Status:** run once. The marks, widths and controls were written down before any season or copy was run at a width other than 100.
- **Inputs:** the middle 1,800 videos of seasons 5, 7b and 16 and the 36 copies of each from the strict test: 20 with rows turned around by a random amount, 10 in pieces of 20 to 60 videos in random order, and 6 with every video moved by up to half a row. Four public-domain pictures not used in the design of the program.
- **Method:** the program of the strict test, unchanged, with the same fifth of the videos hidden. Each list was placed at the widths 76, 84, 92, 100, 108, 116, 124 and 132, and counts with its highest score. The score is 0 if a hidden video is no closer in color to the one above it than to those beside it. The runs at 100 are those of the strict test; two of them were repeated and agreed in every place.
- **Marks:** a season's lead survives if its best score is above the best of all 36 copies, its large shapes at that width continue better than in all 20 copies with turned rows, and no slow list scores as high. If only the first condition is met, the season is undecided.
- **Run:** `python analysis/free-width/free.py season:5 season:16 season:7b control:5 control:16 control:7b`, then `report.py` and `draw.py`. 969 new runs, 6.1 hours on a graphics card.

| Middle 1,800 videos, best of eight widths | Season 5 | Season 7b | Season 16 |
| --- | --- | --- | --- |
| Score, true order | 0.303 | 0.546 | 0.500 |
| Highest copy with turned rows (of 20) | 0.194 | 0.404 | 0.392 |
| Highest copy in pieces (of 10) | 0.169 | 0.341 | 0.186 |
| Highest copy with moved videos (of 6) | 0.073 | 0.091 | 0.089 |
| Copies as high as the true order | 0 of 36 | 0 of 36 | 0 of 36 |
| Lead over the best copy (at 100 only) | 0.109 (0.092) | 0.142 (0.141) | 0.108 (0.125) |
| Large shapes, true order | 0.243 | 0.539 | 0.047 |
| Large shapes, highest copy with turned rows | 0.194 | 0.247 | 0.095 |
| Highest slow list (of 4) | 0.066 | 0.140 | 0.104 |
| Known pictures above all 36 copies | 3 of 4 | 3 of 4 | 1 of 4 |
| Result | survives | survives | undecided |

- **Result:** a free width raises the copies with turned rows by 0.057 (season 5), 0.098 (7b) and 0.108 (16) on average. The true orders gain 0.051, 0.058 and 0.045. Even at 100 alone, each season scores above the best of eight of all its copies.
- **Season 16:** the second mark is missed more clearly than before. Four of 20 copies with turned rows reach its value for large shapes; in the strict test it was one.
- **Width:** the best widths are 84 (season 5), 92 (7b) and 124 (16), not 100. This does not establish them. The known pictures were all 100 wide, and only 2 of 12 scored highest at 100, and 5 of 12 at 92 to 108.

::image analysis/free-width/widths.png | The middle 1,800 videos of seasons 5, 16 and 7b as placed by the program. Left: 100 wide. Right: the width with the highest score. Black places were left empty. Neither width is established

- **Control, known pictures:** they had the season's length, colors and share of lost videos (28% in season 5, 26% in 7b, 21% in 16). Seven of 12 scored above all copies of their season. A real picture can therefore miss the first mark. Added after the runs: the second mark is met by 1 of 4 in season 5, 1 of 4 in 7b and 4 of 4 in 16.
- **Control, slow lists:** four random lists for each season have its colors and the same likeness between neighbors, but no rows. None scores above 0.140. They are an easy control, since copies with turned rows score higher.
- **Failed checks:** the second mark for season 16. Fewer than three of four known pictures passed there, so the first mark is hard to meet with its colors.
- **Limits:** one hidden fifth, and only the middle of each season. The width is chosen on the videos that give the score, which raises every score, but by the same rule for the season and its copies. By chance alone, at least one of three seasons would pass the first mark in about 1 of 13 such tests.
- **Could not see:** the true widths, what the pictures show, and whether the first and last parts line up. A cycle of colors that changes a little on each round is not excluded.
- **Raw results:** `CHECKS.txt`, `report.txt`, `runs.tsv` and `best.tsv` in `analysis/free-width/`

### Does the lead of season 17 survive a free choice of row width?
It does. At the best of eight widths, season 17 scores 0.725, and the highest of its 36 scrambled copies 0.537. No row width is settled.

**Question:** seasons 5, 7b and 16 were [[test-log-sizes#does-the-lead-of-seasons-5-7b-and-16-survive-a-free-choice-of-row-width|compared with their copies at the best of eight widths]]. Does season 17 also keep its lead there?

- **Date:** December 26, 2026. **Status:** run once, with the program, widths, copies and criteria of the test of seasons 5, 7b and 16. The result of [[test-log-sizes#do-the-rows-of-season-17-line-up-and-at-what-width|the test of the whole season]] was known.
- **Inputs:** the middle 1,800 videos and the 36 copies of the strict test; four known pictures with 25% of their pixels removed; four slow lists.

| Middle 1,800 videos, best of eight widths | Season 17 |
| --- | --- |
| Score, true order | 0.725 at 132 |
| Highest of 36 copies | 0.537 |
| Large shapes, true order | 0.357 |
| Large shapes, highest copy with turned rows | 0.239 |
| Highest slow list (of 4) | 0.258 |
| Known pictures above all 36 copies | 2 of 4 |
| Result | survives |

- **Width:** 132 is the widest that was tried. The known pictures, all 100 wide, score highest at 124, 124, 116 and 84, so the best width does not measure the true one.
- **Limits:** the videos are part of those of the test of the whole season, so this is no independent confirmation. One fifth of the videos was hidden.
- **Raw results:** `CHECKS.txt` and `report.txt` in `analysis/free-width/season-17/`

### Do seasons 4, 5, 7b, 16 and 17 stand above copies with turned rows?
Three of the five do: 5, 7b and, by a small margin, 17. Season 4 fails the mark, and season 16 stays undecided. Only the middle 1,800 videos of each season were tested.

**Question:** in [[test-log-sizes#can-the-pictures-of-the-original-series-be-straightened|an earlier test]] the rows of these seasons agreed better than those of ten scrambled copies. Seasons 9 and 10 [[test-log-sizes#do-seasons-3-9-and-10-carry-a-picture|later failed]] against copies that keep the slow change of color. Do seasons 4, 5, 7b, 16 and 17 stand above such copies?

- **Date:** December 25, 2026. **Status:** run once. The marks and the number of copies were written down before any of these seasons was run.
- **Inputs:** the colors and upload order of the 1,800 videos in the middle of each season, and five public-domain pictures not used in the design of the program.
- **Method:** the program of the test before, unchanged, at the widths of the pictures shown: 92 for season 4 and 100 for the others. One fifth of the videos is hidden, in the true order and in every copy alike. The score states how much closer their colors are to the video above than to those beside it. Each season has 36 copies: 20 with rows as posted, each turned around by a random amount; 10 in pieces of 20 to 60 videos in random order; and 6 with every video moved by up to half a row.
- **Criteria:** a season fails if any copy scores as high as the true order. It passes if, in addition, a second measure is higher than in all 20 copies with turned rows. That measure compares each hidden video with the blurred colors 2 to 8 rows above it, and so asks whether large shapes continue over many rows. If only the second mark is missed, the season is undecided.
- **Run:** `python analysis/straighten4/run4.py known season:17 widths:17 season:7b season:4 season:5 season:16`, then the same with `spread:` and each season, then `report4.py`. About three hours on a shared graphics card.

| Middle 1,800 videos | Season 17 | Season 7b | Season 4 | Season 5 | Season 16 |
| --- | --- | --- | --- | --- | --- |
| Score, true order | 0.547 | 0.488 | 0.494 | 0.252 | 0.455 |
| Highest copy with turned rows (of 20) | 0.403 | 0.347 | 0.541 | 0.160 | 0.331 |
| Highest copy in pieces (of 10) | 0.529 | 0.246 | 0.473 | 0.129 | 0.170 |
| Highest copy with moved videos (of 6) | 0.107 | 0.032 | 0.051 | 0.068 | 0.055 |
| Copies as high as the true order | 0 of 36 | 0 of 36 | 2 of 36 | 0 of 36 | 0 of 36 |
| Large shapes, true order | 0.386 | 0.552 | 0.478 | 0.271 | 0.045 |
| Large shapes, highest copy with turned rows | 0.179 | 0.293 | 0.276 | 0.129 | 0.053 |
| Result | passes | passes | fails | passes | undecided |

- **Result, season 4:** the first mark is missed. Two of the 20 copies with turned rows score as high as the true order (0.494), the higher one 0.541. The second measure is clearly above every copy, but by the rule fixed beforehand this does not change the result.
- **Result, season 16:** the score is above every copy. The second mark is missed, because one of the 20 copies with turned rows reaches 0.053 against 0.045.
- **Row width:** the widths were first chosen on the true order, which favors it. In season 17 each copy with turned rows was therefore also allowed the best of eight widths from 76 to 132, chosen in the same way. This raises the copies by 0.118 on average and the highest to 0.537, still below 0.547. By the same rule the true order takes 92 and scores 0.617.
- **Spread:** with each of the five fifths hidden in turn, the true orders score 0.516 to 0.567 (season 17), 0.459 to 0.547 (7b), 0.457 to 0.587 (4), 0.204 to 0.266 (5) and 0.438 to 0.470 (16). These figures were not used for the marks. The lowest of season 17 is below its best copy, so its pass is a narrow one.
- **Check on known pictures:** with 25% of the pixels lost, the true order scores above both of its copies with turned rows in 4 of 5 pictures, and in the second measure in 5 of 5. The missed one has 0.492 against 0.522. A real picture can therefore fail the first mark.
- **Agreement of the layouts:** five runs of the whole season, each without another fifth of the videos, were compared with the full run. The share of neighbors kept within one column is 0.80 in season 17, 0.71 in 7b, 0.66 in 4, 0.68 in 5 and 0.90 in 16. The longest stretches of rows in which at least half are kept are rows 34 to 70 of season 17, 39 to 84 of 7b, 19 to 46 of 4, 1 to 29 of 5 and 26 to 81 of 16, counted from 0.
- **Limits:** the first and last parts of the seasons were not tested. Copies were allowed a width of their own only in season 17; [[test-log-sizes#does-the-lead-of-seasons-5-7b-and-16-survive-a-free-choice-of-row-width|a later test]] allowed it for seasons 5, 7b and 16, with the same results. Season 5's lead over its best copy is 0.092, that of season 16 is 0.124 and that of 7b is 0.141. A copy with turned rows still holds parts of a real picture, which the program can partly put back. Agreement of the layouts shows that the program is steady, not that it is right. For a single season, the chance to pass the first mark without a picture is about 1 in 37, and with several seasons it is higher.
- **Could not see:** what any of the pictures shows, the true widths, and whether season 4 carries a picture. A cycle of colors that changes a little on each round is not excluded, because turning the rows destroys it as well.
- **Raw results:** `CHECKS.txt`, `report.txt`, `runs.tsv`, `shapes.tsv`, `widths.tsv` and `steady.txt` in `analysis/straighten4/`

### Do seasons 4 and 16 pass when every fifth of the videos is hidden in turn?
Both do. Averaged over the five fifths, the rows of seasons 4 and 16 agree better than those of all 36 scrambled copies. The test was designed after the first results were known.

**Question:** in [[test-log-sizes#do-seasons-4-5-7b-16-and-17-stand-above-copies-with-turned-rows|the strict test]] season 4 failed and season 16 was undecided. The copies had been run with only one hidden fifth of the videos. Do the results depend on which fifth is hidden?

- **Date:** December 27, 2026. **Status:** run once, with criteria written first. The averages of the true orders were known. The result does not replace that of the strict test.
- **Inputs:** the middle 1,800 videos of each season, and the 36 copies of the strict test.
- **Method:** the same program, widths and 36 copies. Each order was run five times, with another fifth hidden each time, and the five scores were averaged. A season passes if its row score is above that of every copy and its shape score above that of every copy with turned rows.

| Season | Row score | Highest copy | Shape score | Highest turned copy | Strict test | Five fifths |
| --- | --- | --- | --- | --- | --- | --- |
| 4 | 0.525 | 0.437 | 0.527 | 0.140 | fails | passes |
| 5 | 0.239 | 0.136 | 0.280 | 0.081 | passes | passes |
| 7b | 0.494 | 0.315 | 0.541 | 0.191 | passes | passes |
| 16 | 0.453 | 0.220 | 0.066 | 0.032 | undecided | passes |
| 17 | 0.550 | 0.406 | 0.429 | 0.128 | passes | passes |

- **One fifth alone:** if every order draws one of its fifths at random, season 4 meets both criteria in 48% of cases, season 16 in 76%, season 17 in 93%, and seasons 5 and 7b in all.
- **Limits:** averaging also lowers the highest copy. Only the middle 1,800 videos, one set of copies and one row width for each season were used. The shape score of season 16 is small.
- **Raw results:** `CHECKS.txt`, `report.txt` and `runs5.tsv` in `analysis/straighten4/five-fifths/`

### Do seasons 3, 9 and 10 carry a picture?
Not shown for any of the three. Each fails a criterion fixed beforehand. Season 3 remains a lead.

**Question:** in [[test-log-sizes#does-a-trained-model-of-pictures-place-the-videos-better|the test before]], these seasons scored above all ten scrambled copies, but by less than the margin required. Does the result hold with more copies, and with copies that keep the slow change of color?

- **Date:** December 25, 2026. **Status:** run once. The number of copies was reduced for lack of time before any season was run. One repetition was added after a result had been seen.
- **Inputs:** the colors and upload order of seasons 3, 9, 10 and 11, and 12 public-domain pictures not used in the design of the program.
- **Method:** the program of the test before, unchanged, at the same widths. A fifth of the videos is hidden, and the score states how much closer their colors are to the video above than to those beside it. There are four kinds of copy: pieces of 20 to 60 videos in random order; rows as posted, each turned around by a random amount; every video moved by up to half a row; and full shuffling. The second and third keep the slow change of color.
- **Criterion:** the true order must score above every copy of every kind.
- **Run:** `python analysis/straighten3/run.py LIST...`, then `report.py`. The lists are in `CHECKS.txt`. About 3.5 hours on a shared graphics card.

| Score on hidden videos | Season 3 | Season 9 | Season 10 |
| --- | --- | --- | --- |
| True order, five folds | 0.229 | 0.173 | 0.058 |
| Highest copy in pieces | 0.239 (of 40) | 0.159 (of 40) | 0.045 (of 16) |
| Highest copy with turned rows | 0.155 (of 6) | 0.183 (of 6) | 0.067 (of 6) |
| Highest copy with moved videos | 0.127 (of 6) | 0.086 (of 6) | 0.030 (of 6) |
| Highest shuffled copy | 0.079 (of 4) | 0.096 (of 4) | −0.008 (of 2) |
| Copies as high as the true order | 2 of 56 | 1 of 56 | 1 of 30 |
| Known pictures above every copy | 8 of 12 | 7 of 12 | 4 of 4 |

- **Result, season 3:** the criterion is missed. The copies had two hidden fifths each and the true order ten, so the copies scatter more. With all five fifths for every copy, the true order (0.229) stands above all 56, the highest of which scores 0.178. This repetition was begun after the failure had been seen and does not replace it.
- **Result, season 9:** the criterion is missed. The season scores above all copies in pieces, but one of six copies with turned rows scores higher. The repetition with five fifths was not run.
- **Result, season 10:** the criterion is missed in the same way. Four known pictures with the season's colors, length and an assumed loss of 35% score 0.128 to 0.389, all above the season.
- **Control:** season 11 scores 0.022, and 6 of its 16 copies score as high.
- **Season 7:** season 7a holds videos that 7b lost, which proves 45 places of loss without any use of rows. The new layout of 7b leaves a gap within three steps of 76% of them; the same places shifted along the series give 72%. At the exact step it is 20% against 28%. The layout is therefore not confirmed at 7b's opening.
- **Limits:** the widths were first chosen on the true order, which favors it. The known pictures were placed with their width given, so the share recognized is an upper bound. By chance alone, at least one of the three seasons would pass in up to about 1 of 10 such tests.
- **Could not see:** whether seasons 3 and 9 pass with new copies that have five hidden fifths each; whether other widths change the result.
- **Raw results:** `CHECKS.txt`, `report.txt`, `report-all-folds.txt`, `runs.tsv` and `seven.txt` in `analysis/straighten3/`

### Can the pictures of the original series be straightened?
In part. In five of 13 seasons, 4, 5, 7b, 16 and 17, the rows line up better than in ten scrambled copies. Season 17 was run first and failed the rule fixed beforehand, which was then replaced. [[test-log-sizes#do-seasons-4-5-7b-16-and-17-stand-above-copies-with-turned-rows|A stricter test]] confirms this for seasons 5, 7b and, narrowly, 17: season 4 fails it, and season 16 is undecided. The place of a single pixel is not certain, and no width is settled.

**Question:** lost videos shift every later pixel. Can the gaps be found from the colors, in each [[original-series-seasons|season]] of the original series?

- **Date:** December 24, 2026. **Status:** run once with fixed seeds, then checked by the lead with a separate program. The rule for passing replaced an earlier one, after season 17 had failed that and before the result of any of the 12 other seasons had been looked at. The rule fixed first passed seasons 4, 5 and 16, and failed on 17 and 7b.
- **Inputs:** `analysis/videos.csv`, ten known pictures, and BRILL.
- **Method:** two programs place gaps so that each video resembles those above it. A fifth of the videos at a time is hidden and used only for the score, which is 0 if a pixel is no more like the one above it than like those beside it. The program with the better hidden score draws the season, and ten scrambled copies get the same choice: five cut into pieces of 20 to 60 videos, and five fully shuffled.
- **Pass marks:** above all ten copies, and at least 0.10 above the best copy in pieces.
- **Run:** `sh analysis/straighten/run.sh 17 16 4 5 7b 6 10 9 1 13 3 14 11`, then `rule2.py` and `pictures.py` for each season. About 6 hours.

| Season | Width drawn | Places left empty | Score as posted | Score with gaps | One hidden fifth: true order / best pieces / best shuffled | Rows uncertain by more than 3 columns |
| --- | --- | --- | --- | --- | --- | --- |
| 4 | 92 | 2,945 (32%) | −0.040 | 0.402 | 0.404 / 0.137 / 0.059 | 52 of 99 |
| 5 | 100 | 2,100 (28%) | −0.021 | 0.212 | 0.238 / 0.051 / 0.042 | 57 of 75 |
| 7b | 100 | 2,451 (26%) | −0.028 | 0.291 | 0.305 / 0.131 / 0.031 | 63 of 96 |
| 16 | 100 | 1,980 (21%) | 0.119 | 0.392 | 0.367 / 0.092 / 0.019 | 52 of 95 |
| 17 | 100 | 826 (13%) | 0.155 | 0.579 | 0.556 / 0.360 / 0.034 | 23 of 63 |

- **Not passed:** seasons 1, 3, 6, 9, 10, 11, 13 and 14. This does not show that they hold no picture.
- **Second check:** `coordinator_check.py`, a simpler program that shares no code with the others, places gaps of its own and is scored on videos it never saw. The true order leads all six scrambled copies in every season that passed: 0.500 against 0.347 at most in season 4, 0.287 against 0.195 in 5, 0.467 against 0.238 in 7b, 0.326 against 0.134 in 16, and 0.721 against 0.595 in 17. It counts far more gaps in season 16, 7,849, so the number of lost videos remains open.
- **`st.py` alone:** these are the figures of the newer of the two programs, whichever of them draws the season:

| Season | Width drawn | Places left empty | Score as posted | Score with gaps | One hidden fifth: true order / best pieces / best shuffled |
| --- | --- | --- | --- | --- | --- |
| 4 | 92 | 3,217 (34%) | −0.040 | 0.332 | 0.334 / 0.081 / 0.059 |
| 5 | 100 | 2,589 (33%) | −0.021 | 0.206 | 0.238 / 0.044 / 0.042 |
| 7b | 100 | 3,066 (30%) | −0.028 | 0.271 | 0.305 / 0.049 / 0.031 |
| 16 | 100 | 1,980 (21%) | 0.119 | 0.392 | 0.367 / 0.021 / 0.015 |
| 17 | 100 | 6,087 (53%) | 0.155 | 0.222 | 0.088 / 0.078 / 0.021 |

- **An earlier rule failed.** The rule fixed first passed seasons 4, 5 and 16, and failed on 17 and 7b. It was replaced after season 17 had been seen.
- **How exact the pictures are:** in known pictures with 10, 20 and 35% of the pixels removed, 48 to 51, 39 and 25 to 31 of 100 pixels had their true neighbor above them, within one column.
- **Width:** wrong by 17 columns on average in known pictures. With 35% lost it was too narrow in all ten cases, by 8 to 35 columns, so seasons 4, 5 and 7b may be wider than drawn.
- **BRILL:** its 116 true gaps are not found one by one. Between 9 and 17% were found to within 5 places.
- **Season 7:** the gaps found for 7b do not agree with [[season-7|the second copy of its opening]], 7a (56%, where chance gives 56%).
- **Upload pauses:** longer where season 4's layout has a loss (12.97 seconds against 11.89; none of the shifted copies as high). Weaker in 5, and absent in 16 and 17. The test was written after the averages had been seen.
- **Failed:** a complete known picture was given 81 gaps, where at most 10 were allowed.
- **Could not see:** the exact width, a slant of the whole picture, the start, and the place of single losses.
- **Raw results:** `CHECKS.txt`, `season-*-rule2.txt`, `order-gain.txt`, `pauses.txt`, `seven.txt`, `brill.txt`, `known.txt` and `coordinator_check.txt` in `analysis/straighten/`

### Does a better order of the videos straighten season 17?
The picture can be straightened in part. Sorting the uploads more exactly raises the score of season 17's picture from 0.51 to 0.58, more in its first half than in its second. [[test-log-sizes#does-a-trained-model-of-pictures-place-the-videos-better|A later method]] replaces this picture and the widths below. [[test-log-sizes#can-the-pictures-of-the-original-series-be-straightened|The other seasons]] have an entry of their own. A new program that was meant to replace the old one failed.

**Question:** the lines of [[season-17|season 17]]'s picture are torn where videos are missing or out of order. Can a better order and a better program straighten them?

- **Date:** December 24, 2026. **Status:** run once; not checked by a second program. The rule that chose the program was changed after this season's result.
- **Inputs:** the colors and both upload times of 5,367 videos; ten known pictures, cut into rows with 10%, 20% or 35% of the pixels removed.
- **Method:** the order combines two clocks, the time of the file and the listed time of upload. Gaps are then placed where the colors fit the rows above. A fifth of the videos at a time is hidden and used only for the score, which is 0 if a pixel is no more like the one above it than like those beside it.
- **Run:** `ST_TMP=EMPTYFOLDER PY=PYTHON sh analysis/straighten/run.sh 17`; then `rule2.py`.

| Hidden score, five folds | Whole | First half | Second half |
| --- | --- | --- | --- |
| As posted, without gaps | 0.155 | – | – |
| Old program, old order | 0.506 | 0.353 | 0.686 |
| Old program, better order | 0.579 | 0.458 | 0.716 |

This table first compared the old order on one hidden fifth (0.530) with the better order on five. On that one fifth the scores are 0.530 and 0.556.

- **Control:** season 17 with runs of 20 to 60 videos in scrambled order scores 0.277 to 0.360, and in fully random order at most 0.034. The true order scores 0.556 in the same test. More than half of the score therefore comes from the order within short runs.
- **Failed:** the rule fixed beforehand gave the season to the new program, which spread each row over two and scored 0.088, against 0.00 to 0.08 for the scrambled copies.
- **Changed after looking:** the program with the better hidden score now draws a season. On the known pictures this choice is right in 21 of 30 cases, exactly the 70% asked. The change was written down before any other season was examined.
- **How exact the picture is:** in the known pictures 52 of 100 pairs of neighbors, one above the other, are right within one column at 10% loss, and 39 at 20%. Season 17 has 13% of places empty. A mark set earlier asked for 70 of 100 before a picture is offered as a result, so this one is provisional.
- **Width:** 100, not settled. The season as a whole scores best at 108, its second half at 100 and its first at 62. On known pictures the best width was wrong by 17 columns on average.
- **Rows:** 40 of 63 are uncertain by more than one column, and 23 by more than three: 0, 1, 3, 5, 6 and 12 to 29.
- **Could not see:** the true number of lost videos. Titles are random numbers, and upload times show no link with the gaps.
- **Raw results:** `CHECKS.txt` and the files `season-17-*` in `analysis/straighten/`

### Does the program that leaves gaps line up scrambled seasons too?
The program does so in part. Scrambled copies of seasons 16 and 17 score less than half of the true order; [[test-log-sizes#does-a-better-order-of-the-videos-straighten-season-17|in a later test]] those of season 17 reached half to two thirds. For seasons 4, 5, 6 and 10 the estimates of missing videos say nothing.

**Question:** a program that may leave gaps can line up any colors to some degree. How much of its result is this effect?

- **Date:** December 24, 2026. **Status:** run once with the older program.
- **Inputs:** the colors of six seasons; for each, five copies cut into pieces of 20 to 60 videos and put in random order; five fully shuffled copies of seasons 16 and 17; the 2022 picture for BRILL, reduced to 100 × 60.
- **Method:** the marks were written first (seasons 4, 5, 6 and 10 were added after the first results). Every fifth video is hidden from the program and scored afterward. Width 100.
- **Run:** `controls.py` and `controls_old.py` in `analysis/missing-page/`
- **Season 17:** 0.52 as posted, 0.17 to 0.24 for scrambled pieces.
- **Season 16:** 0.45 as posted, 0.04 to 0.08 for scrambled pieces.
- **Seasons 4, 5, 6 and 10:** the true order needs more gaps than the scrambled copies, so the condition is not met. Seasons 4 and 5 score slightly above their copies.
- **Known picture:** with 10% taken out the program estimates 547 to 574 of about 600, but the middle error of position is 6 to 34 places. With nothing taken out it still leaves 48 gaps.
- **Limits:** five copies of each kind, one known picture, one width.
- **Raw results:** `controls.txt` and `controls_old.txt` in the same folder

### Finding gaps from colors alone: the check on BRILL <span id="finding-gaps-from-colours-alone-the-check-on-brill"></span>

When a series has lost videos, its picture is torn at each gap. This test asked whether the gaps can be found from the picture alone, using BRILL, where the true gaps are known. The number of gaps comes out right, but a third of their places do not.

**Question:** can [[missing-videos|missing videos]] be found from the picture? BRILL is numbered, so the answer is known.

- **Date:** December 23, 2026. **Status:** Repeated for the best setting. The first output was not saved.
- **Inputs:** `analysis/layout/tab.npz` and `analysis/videos.csv`.
- **Method:** line up each row of 1,000 with the ones above, allowing jumps. The second script adds pauses in upload time.
- **Run:** `python3 -I analysis/layout/brill.py analysis/layout/tab.npz` and `python3 -I analysis/layout/brill_times.py analysis/layout/tab.npz analysis/videos.csv`
- **Result:** at the best setting, 117 missing where the truth is 116. 99% of videos land within one pixel of their place. **67%** of gaps are found to within 25 places. With times, 35% are found to within 5 places instead of 24%. Other settings give 117 to 121 missing.
- **Could not see:** the setting was chosen knowing the answer, so other series may do worse.
- **Raw results:** `brill_gaps.txt` and `brill_times.txt`, saved again

::evidence analysis/layout/brill.py | colors only
::evidence analysis/layout/brill_times.py | with times

### Do upload times show the gaps in seasons 16 and 17?

A lost video might leave a longer pause between uploads. This test looked for such pauses in two series with gaps, after trying the method on BRILL. The pauses do not help, and the width of season 17's picture remains unsettled.

**Question:** do pauses in the upload times show where videos are missing, and do they settle season 17's width?

- **Date:** December 23, 2026. **Status:** Run once. The marks were written first, in `CHECKS.txt`.
- **Inputs:** `analysis/layout/tab.npz`, `gaps.csv` and `kept/` from the same folder, and `analysis/videos.csv`.
- **Method:** place gaps from pauses alone, with a rule chosen on BRILL. Compare them with the gaps found from colors, and with the same list slid along the season. Then score how much more each pixel is like the one above than like those 6 to 12 columns to its side. Only every fifth video is scored, and the color method never sees those.
- **Run:** set `TIMES_TMP` to an empty folder, then run `brill_test.py`, `agree.py A .57`, `pictures.py A .57` and `figures.py` in `analysis/season-times/`, from the project folder. They need numpy, Pillow, matplotlib and gcc.
- **Result, BRILL:** the rule finds 113 of 116 missing videos to within 5 places, but also places 8,114 false ones. Slid lists find 94 on average, and none of 297 found as many.
- **Result, seasons 16 and 17:** no help. 78% and 83% of color gaps have a time gap within 3 places. Slid lists give 78% and 86%.
- **Straightness, 100 wide:** season 17 scores 0.17 as posted, -0.04 with gaps from times, 0.52 from colors and 0.51 from both. Season 16 scores 0.15, -0.03, 0.45 and 0.43. A score of 0 means that the pixel above is no more alike than those to the side.
- **Result, season 17's width:** not settled. With colors and times, 120 scores 0.597 and 111 scores 0.585, a lead smaller than its error (0.030). The two halves of the season pick 111 and 119.
- **Could not see:** the color gaps are rough themselves, so a weak link with the pauses could be missed. The rule places more than twice as many gaps as the colors do: 1,657 against 264 in season 16, and 1,769 against 690 in season 17.
- **Raw results:** `brill_test.txt`, `agree.txt` and `pictures.txt`

### Does the lead of season 4 survive a free choice of row width?
It does not, by a narrow margin. At the best of eight widths the rows of season 4 score 0.534, and one of 36 scrambled copies 0.539.

**Question:** season 4 [[test-log-sizes#do-seasons-4-and-16-pass-when-every-fifth-of-the-videos-is-hidden-in-turn|stands above its copies at a width of 92]] when every fifth of the videos is hidden in turn. Does it also do so when the season and every copy may each choose the best of [[test-log-sizes#does-the-lead-of-seasons-5-7b-and-16-survive-a-free-choice-of-row-width|the eight widths used for seasons 5, 7b and 16]]?

- **Date:** December 27, 2026. **Status:** run once, with criteria written first. The scores at 92 were known.
- **Inputs:** the middle 1,800 videos of season 4, and the 36 copies of the strict test.
- **Fifths:** five were planned. At the time limit set beforehand four were complete, and by the plan only these count.

| Mean of four fifths, best of eight widths | Season 4 | Highest copy | Result |
| --- | --- | --- | --- |
| Row score | 0.534 at 124 | 0.539 at 84 | fails |
| Shape score, copies with turned rows | 0.529 | 0.162 | passes |

- **Width:** the season scores 0.477 to 0.534 at all eight widths, so its true width is not shown.
- **Limits:** the result rests on one copy, and the last fifth could change it. Only the middle 1,800 videos and one set of copies were used. The known pictures and slow lists of the test of seasons 5, 7b and 16 were not run.
- **Raw results:** `CHECKS.txt`, `report.txt` and `runs4w.tsv` in `analysis/free-width/season-4/`

### Row widths of seasons 16, 17 and others

This test tried to measure how wide the pictures of several damaged series are, and how many videos they have lost. Season 16 is most probably 100 wide and season 17 about the same. Neither is certain, because a wider row with more gaps fits almost any width.

**Question:** how wide are the seasons' rows, and how many videos are lost?

- **Date:** December 23, 2026. **Status:** Repeatable.
- **Inputs:** `analysis/layout/tab.npz`.
- **Method:** two measures. `scan.py` adds up the misfit of the whole season at each width. `tail.py` does that for clean stretches, and also finds the best distance between rows in windows of 200 videos.
- **Run:** `python3 -I analysis/layout/scan.py analysis/layout/tab.npz SEASON FROM TO STEP LAG GAP Q...` and `python3 -I analysis/layout/tail.py analysis/layout/tab.npz`
- **Result, season 16:** in the last 2,100 videos the distance is 100 in 64% of the clear windows, and never more. This is the reason for giving 100. **The misfit does not pick 100:** it is lowest at 114 for the whole season, and at 107 to 111 for the clean end. Wider rows allow more gaps, which makes them fit more easily.
- **Lost in season 16:** at 100 wide, 463 after video 2,450 from colors alone, and 314 with the times added.
- **Later result, December 24, 2026:** the count depends on the settings, which give 199 to 487 at the same width. [[test-log-sizes#does-the-program-that-leaves-gaps-line-up-scrambled-seasons-too|Scrambled seasons]] line up in part as well.
- **Result, season 17:** the misfit is lowest at 104 for the whole season, and near 101 to 102 for the end. Seasons 4, 5, 7 and 10 give 82, 94, 100 and 82, with no clear winner.
- **Could not see:** the settings of each saved scan were not all written down. Compare with the first lines of each file.
- **Raw results:** `scan_*.txt` in `analysis/layout/kept/`, `gaps_with_time_*.csv` in `analysis/layout/`, and `tail.txt` saved again

::evidence analysis/layout/tail.py | the clean stretches
::evidence analysis/layout/scan.py | the whole season

### Are the eight large seasons 100 videos wide?
Not as posted. Season 16 is alike at a distance of 99 videos and season 17 at 95; the other six are alike at 64 to 78 and not at 100.

**Question:** mnat gives a width of 100 for the eight large seasons 4, 5, 6, 7, 9, 10, 16 and 17. This project had found that no width stands out in most. Was its measure able to see 100?

- **Date:** December 25, 2026. **Status:** run once, marks first.
- **Inputs:** the average colors of 43,115 videos, in the order of their posting.
- **Method:** the likeness of videos 60 to 140 places apart, after slow changes were taken off, against 200 copies shuffled within 25 places. Controls: ten made pictures for each season, 100 wide, with the season's own noise and 3% of the videos lost.
- **Run:** `seasons.py` in `analysis/mnat-round13/`
- **Result:** best distances are 68, 70, 69 and 78 for seasons 4 to 7, 64 and 67 for 9 and 10, 99 for 16 and 95 for 17. At 100 the first six are less alike than average.
- **mnat's measure:** likeness at 100 against shuffled copies alone. By it season 16 and 17 pass, but so do 9 and 19 other distances there.
- **Failed checks:** the controls were to be named at 98 to 102 in 8 of 10 cases and were in 0 to 5. The criterion was set wrongly: 3% of lost videos shorten the distance to 97. All 80 were named at 96 to 99.
- **Could not see:** a width of 100 with a quarter to a third of the videos lost would also give 67 to 78. It is not excluded.
- **Later result, December 25, 2026:** in [[test-log-original#which-results-rest-on-the-order-of-the-original-series|a better order]] the best distances are 68, 70, 66 and 77 for seasons 4 to 7, 66 and 64 for 9 and 10, 99 for 16 and 95 for 17. The conclusion is the same.
- **Raw results:** `seasons.txt` and `CHECKS.txt` in the same folder
