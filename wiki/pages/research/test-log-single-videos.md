---
title: "Test log: LOCK and other single videos"
tags: [method]
order: 9
section: test-log
summary: How to repeat every test on the frames of LOCK, the pictures posted in 2022, and single videos such as BROTHER, DELOCK and SQEN.
filter: Filter the tests on this page
---
Part of the [[test-log]], which explains the status words. Commands run from the project folder ([[downloading#local-paths|the public files that stand for its paths]]).

**Frame colors** means the list `frame-colours`: one average color per frame for each long video, in `viewer/composites/`. **Pictures** means the list `pictures`. Searches for source pictures, and comparisons between pictures, are in [[test-log-pictures]].

## LOCK, frame by frame

### Was the GOLDEN of 2022 made from the public video?
No. In the places where GOLDEN contains pieces of DUAL, the posted picture agrees with DUAL's video better than GOLDEN's own video does. It was therefore not made from GOLDEN's video alone, and likely came from an older file.

**Question:** can the pictures that [[june-2022|the 2022 account]] posted be made from the public videos, and what differences remain?

- **Date:** December 24, 2026. **Status:** run once, then repeated by the lead with separate code. The criteria were written first. Two earlier figures that pointed to the result were known and are named there.
- **Inputs:** the three posted pictures; the stored colors (Y, U, V) of GOLDEN, DUAL 0 to 9 and LOCK; BRILL and BRILL 49999.
- **Method:** compare the posted GOLDEN, GOLDEN's video, five cleaned versions of it and two pictures made by this project with DUAL, in the rectangle of 3,276 pixels and at 345 scattered pixels. Count the colors that a video can store. Save BRILL's public rows as the posted file was saved, and look for traces of an earlier JPEG.
- **Run:** `dual_yuv.py`, `measure.py`, `later.py`, `facts.py` and `brill_jpeg.py` in `analysis/june-2022-page/`. The page gives the commands.
- **Result, GOLDEN:** 0.43 levels from DUAL in the rectangle, against 1.47 for the video and 1.53 for the best cleaned version. At the scattered pixels 0.47 against 1.27. The criterion was less than half.
- **Second check:** in decoded red, green and blue, over the rectangle, the posted picture is 0.76 levels from DUAL's video and GOLDEN's video is 2.97. The posted picture is the nearer of the two in 91% of the pixels, and equally near in 4%.
- **Controls:** a PNG made from the video gives 1.51, and [[our-fakes#golden|this project's earlier fake]] 1.53.
- **Rivals:** a better copy of the video would hold only colors that a video can store; 16% are, as among random colors. Colors pasted from DUAL's video would be equal to it; 7% are. Pasted and slightly shifted colors are not excluded, but require knowledge of DUAL's place in GOLDEN, of which no earlier publication is known. The Discord was searched for the two titles only.
- **Result, BRILL:** the difference from the videos (12.2 levels) is explained by JPEG saving and by the difference between two videos (11.9). No trace of an earlier JPEG of quality 60 to 95.
- **Failed or changed:** the share of storable colors by pixels (74.8%) met neither mark, because a few colors occur thousands of times. Counted once each and without grays it is 16.0%, against 15.6% for random ones. This count was added after the result was seen. For BRILL the color order leads by only 0.025, under the criterion of 0.05.
- **Could not see:** who posted the pictures; BRILL below row 160; a first JPEG above quality 95. No forgery with DUAL's shifted colors was made.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/june-2022-page/`

### Do LOCK's dark and bright runs come from the picture?

LOCK's frames come in runs of dark and bright. In 2021 electrojustin described these runs with a statistical model. This test shows that the picture itself predicts them better, so the runs are not a separate signal.

**Question:** electrojustin fitted a hidden Markov model to [[lock|LOCK]]'s dark and bright frames in 2021. Does the picture explain them better?

- **Date:** December 23, 2026. **Status:** Repeated for the main test, identical. The sideways check is repeatable.
- **Inputs:** list `lock-frames`: electrojustin's notebook and data, and the LOCK picture posted in June 2022.
- **Method:** split frames into dark and bright by electrojustin's rule. Forecast each frame from the video so far (Markov models with 2 and 3 states, or the last 24 frames) or from nearby pixels up to 15 away. Score on blocks of 50 rows left out of the fitting. Then turn the picture on its side and compare.
- **Run:** in `analysis/lock-frames/`: `python3 -I runs.py electrojustin/lock_frame_summary.csv`, then `python3 -I sideways.py 15 rows`, and the same with `40` and `columns`
- **Comparisons:** 9 models, 4 direct contrasts, 7 run measures against 1,000 draws, 4 sideways runs.
- **Result:** the picture wins. Rows above alone need 0.262 bits a frame, the best Markov model 0.306. Lower is better. Dark runs number 2,808 along the rows and 2,810 down the columns.
- **Left over:** adding the Markov models to the neighbors still gains 0.003 bits along rows and 0.001 down columns.
- **Could not see:** why that small gain is larger along rows. The difference is about 2.3 times its error.
- **Raw results:** `analysis/lock-frames/runs.txt`, `analysis/lock-frames/sideways.txt`

### Is anything left in LOCK's frames besides the picture?

This test removed the known picture from LOCK's frames and examined what remained. Each bright frame holds one single-pixel dot, and the dots are evenly spread and follow nothing that was measured. No second message was found, although an encrypted one would look the same.

**Question:** do the dots' place, presence or size, or the brightness, carry anything? Does it repeat in [[relock|RELOCK]]?

- **Date:** December 23, 2026. **Status:** Repeated. Identical.
- **Inputs:** list `lock-frames`: both videos and the LOCK picture posted in June 2022.
- **Method:** find each frame's dot (brightness 40 or more). Test evenness, links to the next frame and the pixel below, repeats at every distance, links to color, row and column, and LOCK against RELOCK at every shift, backward, flipped and turned. Subtract the posted picture and test the brightness left.
- **Run:** in `analysis/lock-frames/`: `python3 -I dots.py`
- **Comparisons:** 74. A result counts only under a chance of 0.00014.
- **Result:** the dots are even (0.977, where 1 is even) and follow nothing. None of 874 frames has its dot in the same place in RELOCK. All 7,453 bright frames have exactly one dot, of one pixel.
- **Passed the limit:** 9 tests of the picture's own colors, and a leftover shared with RELOCK that is no bigger than rounding in LOCK. The next smallest chances were 0.003, 0.016 and 0.049.
- **Could not see:** dots in dark frames, dots of the fifth of pixels that were dropped, and most of RELOCK's dots (881 clear ones in 11,525 frames). Encrypted data would also look random.
- **Raw results:** `analysis/lock-frames/dots.txt`

### Which picture pixel does each LOCK frame show?

LOCK's video shows one pixel of its picture in each frame. This test worked out which one, using the full picture posted in 2022. A simple rule gives the right pixel for all 49,342 frames.

**Question:** is the picture posted in 2022 exactly what the video shows?

- **Date:** December 23, 2026. **Status:** Repeated. Identical. Chosen after seeing the dot results.
- **Inputs:** list `lock-frames`.
- **Method:** frame number × 19/15 + 0.35, rounded down, gives the pixel. Turn the posted colors into video levels and compare.
- **Run:** in `analysis/lock-frames/`: `python3 -I followup.py`
- **Result:** brightness agrees to within rounding in all 49,342 frames.
- **Could not see:** whether the faint bar along the bottom carries anything. It is under 2 levels and looks like the edge of a compression block.
- **Raw results:** `analysis/lock-frames/followup.txt`

### The June 2022 LOCK holds unseen pixels

The LOCK picture posted in 2022 has more pixels than the video shows. This test examined the 13,158 extra ones. They fit their surroundings as well as the known pixels do, so they are either from the original or a careful filling-in; the next entry compares the two.

**Question:** did whoever posted LOCK in 2022 [[had-the-originals|have the original]]?

- **Date:** December 23, 2026. **Status:** Repeated. Identical.
- **Inputs:** `june_22_LOCK_version.png`, and the frame colors of LOCK and RELOCK.
- **Method:** match each frame of the video to a pixel of the posted picture. Then compare the pixels no frame shows with the rest, and with 1,000 shuffles.
- **Run:** `python3 -I analysis/june-2022/lock_missing.py`
- **Result:** 13,158 unseen pixels fit as well as the 49,342 seen ones (0.842 against 0.834). The best shuffle reaches 0.030. The first run was one pixel off in 6,580 frames, and gave almost the same numbers.
- **Could not see:** who posted it.
- **Raw results:** `analysis/june-2022/lock_missing.txt`

::evidence analysis/june-2022/lock_missing.py | the test

### Could the 2022 pictures have been forged?

**Later result, December 24, 2026:** the fake of GOLDEN is [[test-log-single-videos#was-the-golden-of-2022-made-from-the-public-video|exposed by its colors]] in the pieces of DUAL.

This test asked whether somebody with only the public videos could have made the pictures posted in 2022, by trying to make them. For LOCK, a careful forger could pass every check that was tried. By these checks alone, the LOCK picture was no proof that its poster had the original. **December 25, 2026:** the fake is [[test-log-pictures#are-the-pixels-of-lock-that-only-the-2022-copy-shows-genuine|exposed by the quarter turn]], which its invented pixels lack.

**Question:** could someone with only the public videos have made the pictures [[had-the-originals|the 2022 account]] posted?

- **Date:** December 23, 2026. **Status:** Run once. The main checks were written first, in `CHECKS.txt`. The color check was repeated with a separate script.
- **Inputs:** the videos of LOCK, RELOCK, BRILL 49999, BRINE, GOLDEN and CLEAN, the community's BRILL and LOCK pictures, and the three pictures posted in June 2022.
- **Method:** work out the size and the dropped pixels from public material. Fill them five ways, then a sixth. Score on pixels hidden on purpose. Run the same checks on these fills and on the account's picture.
- **Run:** the scripts in `analysis/forgery-test/`: `drops`, `phase`, `yuv`, `precision`, `precision2`, `lock`, `lock2`, `copies`, `copies2`, `golden`, `golden2`, `brill`, `clean`, `pictures`, then `lead_check`.
- **Result:** the size and all 13,158 dropped pixels can be worked out. The best fill passes the page's checks, but gets about 1 lit color in 1,000 right. A learned test gives 0.500 for the account, where 0.5 means it cannot tell, and 0.509 to 0.536 for the two best kinds of fill. 28% of the account's lit colors are ones a video could give, against 100% for a copy read off the video.
- **CLEAN:** this project also made "proof" for [[clean|CLEAN]], which the account never posted. It looks convincing, but simple checks expose every fill.
- **A better fake:** afterward every known tell was fixed on purpose, as this project's owner suggested, with the criteria written first (`better.py`). It passes the learned test (0.522, controls 0.507 to 0.530) and one kept back until the end (0.497, controls 0.492 to 0.502). 61 of its 49,342 shown pixels miss the strictest brightness limit by a hair. [[our-fakes|The pictures]].
- **Changed after looking:** the check on links between unseen pixels was unfair and was replaced. The offset search, the nudging test, GOLDEN's colors, the older composites and the sixth fill were added.
- **Could not see:** whether the account's unseen pixels are true. A better forger might leave no trace. The learned test on CLEAN was not finished.
- **Raw results:** the `.txt` files in `analysis/forgery-test/`

::image analysis/forgery-test/OUR-RECONSTRUCTION-clean-not-original.png | **This project's own reconstruction** of CLEAN. 8,456 of its 262,144 pixels are invented

## Single videos

### How are RECOVER's picture and sound built?
The picture is replaced every 20 frames, and its first stripes return turned by 45 degrees. Each tone is one short wave repeated, very likely the same wave at two speeds. The left channel's first slope very likely rises in equal steps.

**Question:** what do the seven seconds of [[recover|RECOVER]] consist of?

- **Date:** December 24, 2026. **Status:** run once on both copies. Criteria were written before each run.
- **Inputs:** RECOVER as WebM (2019 archive) and MP4 (2023 archive), CRIMP as MP4.
- **Method:** likeness of each frame with the one before; the still picture as 52 values against the middle values along the diagonals; 64 turnings of the parts; likeness of each tone with itself moved by 10 to 2,000 samples; one repeat of each tone against the other; flat pieces of the left round against whole multiples of one unit.
- **Run:** `measure.py`, `more.py`, `tones.py`, `same_wave.py`, `steps.py`, `levels.py` and `copies.py` in `analysis/recover-page/`
- **Result, picture:** changes at frames 17, 40, 60, 80, 100, 120, 140 and 154 (0 of 100,000 random placements do as well). The first stripes are those of frames 17 to 19, turned ([[words#term-match-correlation-or-likeness|likeness]] 0.980).
- **Result, tones:** the waves repeat every 110 and every 54 samples. Each tone begins within 2.5 milliseconds of a round of the left channel.
- **Result, left channel:** the steps are 4 to 29 times one unit, with 10 left out (0 of 3,000 random sets).
- **Failed checks:** the first test for the distance of 20 frames, because 55% of random orders did as well; the second test was set after this. The likeness of the two waves was 0.924, where 0.95 was asked; a second look at 18 overtones gave 0.952. "Pieces of one striped picture" is not supported: the true order is 9th of 64.
- **Could not see:** contents of the wave, since the copies differ by 2 to 5 of 256 steps, and whether the steps are a rounded curve or a list.
- **Raw results:** `CHECKS.txt` and the `.txt` files in the same folder

### What moves under DELOCK's grid?
A displaced copy of the still picture. The two are multiplied, and the copy moves by one cell at each of 86 steps, 51 to the right and 35 down.

**Question:** the picture under the grid of [[delock|DELOCK]] changes 86 times. What changes?

- **Date:** December 25, 2026. **Status:** run once, with a second program. The slide was not foreseen; the marks for each later step were written before it was run.
- **Inputs:** the copy in use, and the reupload VnKjjBgF3Vc, which was compressed separately.
- **Method:** the frames between two steps were averaged. Neighboring states were compared at every shift up to 12 pixels, more than 3 pixels from any line. Four ways of joining a still and a moving layer were fitted on four fifths of the states and judged on the rest. The still layer was then looked for in the moving one.
- **Run:** `delock.py`, `mosaic.py`, `cells.py`, `blend.py`, `layers.py`, `one.py`, `search.py`, `slant.py` and `second_check.py` in `analysis/held-pictures/`
- **Result, movement:** in 86 of 86 pairs the best fit is a move of 2 or 3 pixels. The step is 2.89 pixels, the width of one cell.
- **Result, joining:** multiplying has the smaller error in 17 of 17 left-out states in both copies (86 against 200 for adding).
- **Result, one picture:** the still layer lies in the moving one at a likeness of 0.842. Turned or mirrored it reaches 0.143.
- **Second check:** separate code on single frames finds 51 moves to the right and 34 down in 85 comparisons, and the still layer in the moving one at 0.54 and 0.61 in two late states, against at most 0.24 elsewhere. In two earlier states it did not find it.
- **Search:** not found in 56 pictures of the project, at one cell to one pixel. A planted copy was found.
- **Failed checks:** a window of 35 whole cells, and the exact formula of one picture times itself (error 25 to 46% above two free layers). The exact rule by which the layers are joined is unknown.
- **Seen before:** tomasfra and piecat (March 2016), aeroredbaron and Fiddlerblue (threads of April and May 2016) described the movement.
- **Could not see:** what the picture shows, cells never free of the lines, and a source at another scale.
- **Correction, December 25, 2026, layout:** BROTHER, and very likely CLEAN, leaned in the set used here. Repeated with [[test-log-pictures#were-pictures-laid-out-wrongly-in-the-set-that-many-tests-used-and-which-answers-change|the corrected layout]], the answer is the same.
- **Raw results:** `CHECKS.txt` and the `.txt` file beside each program

### Do BROTHER's edges join when it is tiled?

A texture made for a game or a 3D program joins up with copies of itself. This test placed BROTHER beside itself in both directions. The edges join almost as smoothly as neighboring rows inside the picture, so BROTHER was probably made as a repeating texture.

**Question:** with the repeated frames removed, does [[brother|BROTHER]] carry on from one copy to the next?

- **Date:** December 23, 2026. **Status:** Repeatable.
- **Inputs:** BROTHER 0 to 31, `viewer/composites/series/brother-*.rgb`. The second upload of BROTHER 2 is left out.
- **Method:** the 341,929 saved frames are spread evenly over 512 × 512 pixels. Each edge is compared with the opposite edge at all 512 shifts, and with neighboring lines inside the picture.
- **Run:** `python3 -I analysis/brother-tile/borders.py`
- **Result:** the edges join. Top to bottom, likeness is 0.32 one pixel over, against 0.38 for neighbors inside. Left to right, it is 0.47 one pixel over, against 0.50 inside. The picture is not slanted.
- **Later result, December 24, 2026:** without [[test-log-sizes#where-do-brothers-16-surplus-colours-lie|the 16 surplus colors]] the edges join left to right without a shift (0.304; one pixel over 0.299). Top to bottom they join one pixel over (0.315) or without a shift (0.295), a small difference. Neighboring lines inside give 0.40 and 0.36 (`exact.py`, `exact.txt`). In rows 256 to 319 left and right [[test-log-sizes#are-brothers-slanted-lines-a-layer-511-pixels-wide|do not join]]. The shift of one pixel at the sides came with the even spreading. That at top and bottom did not.
- **Could not see:** whether the picture was made as a texture, or shifted round after it was made.
- **Raw results:** `analysis/brother-tile/borders.txt`

::evidence analysis/brother-tile/borders.py | the test

### DELOCK's still picture

DELOCK shows moving colors under a white grid. This test compared the colors at different times, and they are the same picture throughout, against a clearly lower likeness when one is shifted. DELOCK therefore has a still picture under its grid. [[test-log-single-videos#what-moves-under-delocks-grid|A later test]] showed that a sliding copy of the same picture is multiplied into it.

- **Date:** December 23, 2026. **Status:** Repeated, with a second script.
- **Inputs:** `one-offs/first-channel/♐DELOCK-NtbGMcq_dbo.mp4`, 5,189 frames. The second script read two frames a second, 346 in all.
- **Method:** average each half of [[delock|DELOCK]], use only pixels well away from any white, and compare. Then slide one half out of place.
- **Run:** `python3 -I analysis/widths-and-delock/delock.py`, and `check/delock_halves.py VIDEO`
- **Result:** brightness 0.968, against 0.798 at best when slid. The second script used more pixels: 0.937, against 0.159. Agreement does not fade with distance from the lines, so it is not spilled light.
- **Could not see:** anything under the lines.

### Is there a message in the XOR of FOND?

XOR is a way of combining files that shows where they differ. The community combined FOND's eight videos in this way and saw strips. This test shows that the strips are only repeated frames, and that nothing readable is left once those are removed.

**Question:** why does the XOR of all eight [[fond|FOND]] videos have strips 7 and 8 pixels wide, and does it hide anything?

- **Date:** December 23, 2026. **Status:** Repeatable.
- **Inputs:** FOND 0 to 7, list `fond-xor`: one average color per saved frame, 42,751 frames each.
- **Method:** measure how long each color lasts in each video. Then keep the middle frame of each picture (5,700 a video), XOR the eight, and look for likeness between pixels at every spacing from 1 to 400. Compare with 100 tries where the videos are slid against each other.
- **Run:** `python3 -I analysis/fond-xor/xor.py`
- **Result:** the strips are there in each single video. After removing repeats, the strongest likeness is 0.024. The slid versions reached a median of 0.025, and 53 of 100 did as well or better. About half of all bits are set, and the bytes do not read as text.
- **Could not see:** a message in the exact values, which YouTube's compression would have damaged. Only all eight together were tried, not smaller groups.
- **Raw results:** `analysis/fond-xor/result.txt`

::evidence analysis/fond-xor/xor.py | the test

### Is the pattern in PER Perlin noise?
This cannot be decided from the picture. Its 256 pixels do not separate Perlin noise from other smooth pictures reliably enough, as a control on made pictures shows. The same holds for value noise, a simpler relative.

**Question:** is the pattern in [[per|PER]] Perlin noise, as ShadowMorphyn suggested in April 2016?

::image analysis/per-noise/models.png | Top: PER's filled picture, and what each formula calculates for pixels that were left out of its fit. Bottom: how pictures of known origin (rows) were classed (columns), in % of 120 of each kind. Gradient noise is the general name of Perlin noise. A usable test needed 80% or more in each of the upper three rows of the first column, and at most 5% of the other rows together

- **Date:** December 25, 2026. **Status:** run once on three sets of made pictures. Criteria were written before any fit; the third set was added when the made pictures proved less smooth than PER, before any result was read.
- **Inputs:** the brightness of the last frame before each jump to white, averaged over nine loops of the one copy held. The color is stored in 8 × 8 coarse values and was not used.
- **Method:** Perlin noise is calculated from a grid of random slopes. This formula, with free slopes, one or two octaves (layers of finer detail) or as a slice of three-dimensional noise, was fitted with free spacing and place of the grid. Its rivals were value noise, straight-line and bicubic enlargement, and low cosines. None could use more than 110 free numbers. Each pixel was calculated from a fit without it and an eighth of the others.
- **Run:** `made.py`, `run.py` and `figure.py` in `analysis/per-noise/`, with `models.py`. The first lines of each give its use.
- **Control:** 120 pictures of each of eight kinds in each set, among them parts of photographs, sent through a video like PER's: 461 frames, filled in squares, compressed twice.

| Made pictures | Grid, pixels | One octave | 2 to 4 octaves | Slice | Others wrongly called Perlin noise | Value noise found |
| --- | --- | --- | --- | --- | --- | --- |
| Asked for | | 80% | 80% | 80% | at most 5% | 80% |
| Set A, upload as good as PER's | 4 to 8 | 100% | 57% | 99% | 8.2% | 61% |
| Set B, poorer upload | 4 to 8 | 90% | 43% | 78% | 41.5% | 24% |
| Set C, as A, smoother | 8 to 16 | 68% | 53% | 66% | 13.5% | 28% |

- **Result:** the control failed in all three sets, so the figures for PER decide nothing. For the record, the errors on its left-out pixels are 1.41 levels with cosines, 1.52 bicubic, 1.54 Perlin noise, 2.05 straight lines and 3.13 value noise, on a scale of 256.
- **Why it fails:** noise of several octaves needs more numbers than 256 pixels can fix. At wide grids the formula and a bicubic enlargement give nearly the same picture. PER is as smooth as the pictures of set C: neighboring pixels differ by 0.26 of the spread of the picture, in set C by 0.27 to 0.39 for Perlin noise and in set A by 0.47 to 0.64 (middle values).
- **Failed checks:** the control, as stated. A value noise and an enlargement of few pixels with the same weights are one formula and could not be told apart by any test.
- **Could not see:** grids of 2 pixels, which need at least 162 free numbers; a change of the noise by a curve of brightness that is not a power; the original before compression.
- **Raw results:** `CHECKS.txt`, `made-A.txt` to `made-C.txt` and `result-A.txt` to `result-C.txt` in `analysis/per-noise/`

### Is SQEN's picture cut in half?

In 2016 tomasfra saw a break across the middle of SQEN's picture. This test measured how alike neighboring rows are, and found a sharp break in the exact middle. The picture was cut there, for an unknown reason.

**Question:** are the two halves of [[sqen|SQEN]]'s picture in the wrong order?

- **Date:** December 23, 2026. **Status:** Repeated. Identical.
- **Inputs:** list `sqen-halves`, 2 files.
- **Method:** how alike each row of blocks is to the next, in one frame.
- **Run:** `python3 -I analysis/sqen-halves/halves.py`
- **Result:** there is a clear cut in the exact middle: -0.12, where 0.85 is usual. Joining the bottom edge to the top gives only 0.22, because a gray line runs along it. RESQEN has no such cut.
- **Could not see:** why it was cut.
- **Raw results:** `analysis/sqen-halves/`

### Is a picture hidden in "blacker than black"?

Video can store levels darker than the black that players show. TaranLMG suggested that a picture might be hidden there. This test found such levels in 27 of 38 videos, but in the five that were drawn they only follow the edges of what is already visible.

**Question:** did anyone hide a picture in brightness levels that players cut off? TaranLMG suggested it.

- **Date:** December 23, 2026. **Status:** Repeatable. The last step was done by eye, and those pictures were not kept.
- **Inputs:** list `hidden-brightness`, 39 files. 40 frames from each of 38 videos.
- **Method:** read the raw brightness and count values outside 16 to 235. Then draw only those values for SQEN, RESQEN, LONE, JALVINSACH and MAX TEND.
- **Run:** `python3 -I analysis/blacker-than-black/range.py`
- **Result:** 27 of 38 have such values. In the five drawn, they only follow the edges of what is already visible, or there were none.
- **Could not see:** the other frames, the other 22 videos that have such values, LIMIT, and the first channel's short clips. [[test-log-single-videos#is-a-picture-or-text-drawn-under-black-or-over-white-in-any-video|A later test]] covers these and found no picture.
- **Raw results:** `analysis/blacker-than-black/`

### Is a picture or text drawn under black or over white in any video?
None was found. 1,705 videos were read, and the levels under black are what compression adds: fringes beside visible edges, stars around stray dots, and squares that are 1 to 3 levels too dark. In [[lone|LONE]] the whole black ground lies about 2 levels too low with an even shading, whose cause was not established.

**Question:** is a picture or text drawn in the brightness levels that players cut off, under 16 (black) or over 235 (white)? [[test-log-single-videos#is-a-picture-hidden-in-blacker-than-black|An earlier test]] had counted such levels in 27 of 38 videos and drawn them for five. The other 22 are LOYAL, BROAD, BROTHER, CLEAN, MOTH, CREM, LOVE, REDLOC, RELOCK, RETIO, WINGSET, the long BRILL 49999, BRING, CRIMP, FOLD, GOLDEN, HARVEST, HULL, N* BRILL, RAPID, RECOVER and UPRIGHT.

::image analysis/under-black/rapid.png | RAPID as a picture of 500 × 500, one pixel a frame. Left: as shown. Middle: only the part of each frame's ground under black (blue-green, at most 0.3 level) and over white (orange, at most 0.6). Right: the same part after this project encoded the visible picture itself, which holds nothing hidden

::image analysis/under-black/planted.png | Control: a ring, a bar and a text drawn 1, 2 and 8 levels under black, encoded in the same way and measured. Above in every frame, below as one place a frame, where the visible picture covers a part of the drawing

- **Date:** December 25, 2026. **Status:** Run once. Criteria written before the run; later additions are dated in `CHECKS.txt`.
- **Inputs:** `videos.tsv`, 1,705 videos: all single videos, all videos of the series of the second channel and of Stabilitory Newing, the third channel, up to 40 clips of each season and Twitter series, and 80 of BRILL. Of BREADTH and FEND one hour of each video was read, of DUAL, LOCUS, MOTH, SLIM and the third channel 20 minutes; ten of the third channel's 17 were read whole.
- **Method:** the stored brightness and color values are read without conversion. (1) Count values outside the limits. (2) For pixels that look black, calculate how dark compression should make them from the visible brightness around them, and test what is left: likeness of neighbors against 1,000 shuffles, and agreement of two halves of the frames. (3) For videos with one color a frame, lay out the ground's depth under black at the known row length and score it against 200 shuffles. (4) Encode the visible picture again and repeat. (5) Compare two copies of one upload. (6) Look at all drawings.
- **Run:** `list.py`, `run_scan.py`, `plant.py`, `run_remake.py`, `table.py`, `copies.py`, `draw.py` in `analysis/under-black/`. The first lines of each give its use.
- **Result, counts:** 33 of the 44 files of single videos have at least 0.01% of their pixels under 16, and 25 over 235. The most are LONE 69.5%, RETIO 24.5%, CREM 13.9% and RECOVER 10.6% under black, and RECOVER 13.0% over white. MOTH 0 has fewer than 0.0001%, and WINGSET has levels over white only. Color values outside 16 to 240 occur in nearly pure blue, red or their opposites: in FOLD, BRING, LOYAL, JALVINSACH, GOLDEN and HARVEST all of them lie in frames of such colors. They were counted and not drawn.
- **Result, composites:** at the known row length the ground under black scores 0.011 or less in GOLDEN, HARVEST, RAPID, LOYAL, BROAD, BROTHER, CLEAN and JALVINSACH, where 1 is identical. RELOCK scored 0.076. With groups that also hold the brightness of the ten frames before and after, 0.018 is left, no more than chance (1.5 times the scatter of the shuffles).
- **Result, inside the frame:** the remake gives 0.7 to 1.1 times the share of pixels under black in videos of one color a frame, and 0.4 to 1.6 times in most videos with a drawing. Its map agrees with the real one by 0.5 or more in all remade videos that stood out except DELOCK (0.42), LOVE (0.24) and LONE (0.33). In the H.264 copies of BRING and BROAD 9 and in [[node|NODE]] the first square of 16 × 16 pixels is 1 to 3 levels too bright in white frames and the next squares less, which encoding BRING at half its rate reproduces (0.77). In DELOCK 81% and in LOVE 79% of the pixels under black lie within 3 pixels of a visibly bright one, and drawn from 0 to 255, without the cut, [neither shows a new shape](/wiki/file/analysis/under-black/uncut.png).
- **Result, LONE:** black rests at 14 and both color values at about 131, where 16 and 128 are normal. An empty pause of 111 frames in RETIO, the other dark video of 16 × 16 pixels in the format VP8, has the same values and the same shading by rows (likeness 0.89). [What is steady in LONE](/wiki/file/analysis/under-black/lone.png) is this shading: the top row is about 5 levels brighter than the middle, and the bottom row 2. Without it the 21 stretches between key frames agree by 0.11 away from the marks.
- **Control:** flat black encoded with VP8, VP9 or H.264 has no pixel under 16. With ten dots a frame 0.02 to 3.5% are, with black and white blocks 0.03 to 12%, with noise 0.8 to 1.8%. A drawing in every black frame is found from 2 levels under black, and its thin letters are legible from about 6. A drawing sent one place a frame is found from 1 level (score 0.83). In UPRIGHT's moving picture the marks find it only from 11 levels, though it agrees with the drawing by 0.80 at 8.
- **Second check:** six uploads are held as VP8 and as H.264. What lies under black after the fringes agrees by 0.31 or less between the copies, and the grounds of BROAD 4, 6 and 9 and BRING by 0.17 or less. A planted level of 1 agrees by 0.99.
- **Failed checks:** the marks for DELOCK, LOVE and LONE (above), which were then decided by eye. LONE less RETIO's pause still agreed by 0.44, where under 0.2 was required; the 0.11 comes from taking off LONE's own rows, a step chosen afterward. None of 27 settings of eight encoders gives LONE's 14 and 131.
- **Could not see:** a drawing that keeps to the edges of the visible picture; one of a few frames only, unless it stood in the frames that were drawn (nine a video, and 96 averages for ten videos); thin letters under 6 levels; anything lost when YouTube encoded the upload; the clips that were not sampled; the unread parts of the long series; color values outside the limits.
- **Raw results:** `counts.tsv`, `groups.tsv`, `inside.tsv`, `composites.tsv`, `plant.txt`, `copies.txt`, `sharp.txt`, `h264.txt`, `near.txt`, `lone_retio.txt`, `black16.txt`, `header.txt` and `relock.txt` in `analysis/under-black/`

::evidence analysis/under-black/under.py | the measurement

### BERING

This entry covers a video named BERING that the community wiki does not list. Its picture is a map of the Bering Strait made of flags. The video is a tribute by a community member and not part of the original channels.

**Question:** what does the unlisted video [[bering|♐BERING]] show?

- **Date:** December 23, 2026. **Status:** Repeated, by its saved picture.
- **Inputs:** `♐BERING-8MaRI8iq-iA.webm`, in list `second-channel-short`.
- **Method:** one color per frame, then find the row width.
- **Run:** `python3 -I analysis/bering/composite.py VIDEO OUTDIR`
- **Result:** 16,066 frames, 277 wide. A map of the Bering Strait in flags.
- **Raw results:** `findings/bering.png`

::evidence analysis/bering/composite.py | the test
