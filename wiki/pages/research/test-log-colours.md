---
title: "Test log: text and shapes in the colors"
tags: [3D shape, text in colors, Blender, method]
order: 5
section: test-log
summary: How to repeat every test on colors that turn out to be letters, bar heights or points in space.
filter: Filter the tests on this page
---
Part of the [[test-log]], which explains the status words. Commands run from the project folder ([[downloading#local-paths|the public files that stand for its paths]]).

## Text in the colors <span id="text-in-the-colours"></span>

### What are the marks in HARVEST's first and last rows?
The last row of HARVEST is the first row turned by 180 degrees with its colors swapped. The same 700 marks lie over the first rows of JALVINSACH as a repeating mask. They were not read as text, and match no published code tested.

**Question:** are the black and white marks in row 1 of [[harvest|HARVEST]], and the dark yellow ones in row 700, written data, a by-product, or decoration?

- **Date:** December 24, 2026. **Status:** the two relations are proven, and were repeated with two separate programs. The meaning of the marks is open.
- **Inputs:** HARVEST, PORT, RUN and NODE, decoded again from the video files. The `.rgb` files in `viewer/composites/`. The community's picture of DEPTH.
- **Method:** criteria were written first. Row 1 was compared with shuffles that keep the number of white marks, and with shuffles that keep the lengths of the runs. It was compared with every row, column and color bit of HARVEST at every shift, with 349 color files, and with published codes. The known sentences were also written in those codes and laid along the row.
- **Run:** `sh analysis/harvest-marks/run.sh WORK`. The file was put together afterward; its lines were run one by one. The main results alone: `python3 -B analysis/harvest-marks/lead_check.py`
- **Result, last row:** row 700 read backward with colors swapped equals row 1 in 700 of 700 places. 10,000 shuffles reach 63.1% at most.
- **Result, JALVINSACH:** in 43 consecutive blocks of 1,000 frames the colored dots avoid the white marks of row 1. In the first 28, 4.4% of 2,436 lit frames lie on them, where chance gives about 53%. Each block is shifted by up to 24 frames. After mark 700 the pattern begins again (272 of 275 places).
- **Result, randomness:** 183 runs, where random order gives about 350. Against shuffled runs none of 12 tests passes (lowest corrected p 0.018, limit 0.01).
- **Result, codes:** none. Best 3.71 units where 6.05 were needed; 213 of 1,000 shuffles score as high. The layout of [[port|PORT]], [[run|RUN]] and [[node|NODE]], with a gray pixel after each letter and a first digit of 0, is absent. These videos are [[third-channel#authorship|disputed]], so its absence is not evidence against text.
- **Controls:** a planted relation was found with up to 30% of the marks wrong. Planted text over the whole row was found in 15 to 20 of 20 cases, depending on the code. Over 40% of the row most were missed.
- **Third check:** `coordinator_check.py` slides the marks over the whole of each row of JALVINSACH, 1,001 places. In 28 of 28 rows the best place lies within 25 of the row's start, with 0 to 12% of the dots on white marks. Its first run failed (10 of 28), because HARVEST's repeated frames had been left in and put the marks out of step.
- **Rival:** marks that only look alike would not find their place in 28 rows running. Which of the two videos had the marks first cannot be told from this. JALVINSACH was posted on July 12, 2016; DEPTH, which has the same row, began on June 17.
- **Changed after looking:** the turned last row was seen by eye and then counted. The tests on JALVINSACH were added when a search of all files pointed there. Each was described in `CHECKS.txt` before it was run.
- **Failed checks:** the yellow of row 700 was expected within 12 levels of row 699. Green differs by 20.
- **Could not see:** short texts, ciphers with a key, codes not listed, a checksum of the columns, and which of the two rows was made first.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/harvest-marks/`

### Are any videos' colors text, at one value for each true pixel? <span id="are-any-videos-colours-text-at-one-value-for-each-true-pixel"></span>

The colors of every long video were read as text again, with repeated frames removed, to the end of each file, and with woven pictures separated. Only the seven videos already known, NEO, the five of AZO and DIFF, hold running text.

**Question:** do the colors of any other video hold text, when read with one value for each true pixel and each woven picture by itself?

- **Date:** December 23, 2026. **Status:** Settled for plain English of about 400 characters or more. Run once.
- **Inputs:** every `.rgb` file in `viewer/composites/`. The clip colors of EL, RIA, LEE, CAB, MUL, NIL, POINT and April 10. FMI and two clips of STRAND, decoded again. The 2022 copies of LOCK, BRILL and GOLDEN, and the community's picture of STRAND.
- **Method:** criteria were written first and every change was dated. Each of 611 lists of colors was turned into 462 rows of characters: halves of a byte from two channels or two values, whole channels, and one, two or eight bits a value. Each row was read in full and as every 2nd, 3rd, 4th and 6th character, both ways. Pieces of 128 characters were scored by English letter pairs learned from this wiki. Even pieces were used for finding and odd ones for checking.
- **Run:** `sh analysis/colour-text/run.sh WORK PYTHON`. The file was put together afterward; its lines were run one by one.
- **Comparisons:** 66.7 million readings, shuffled copies included.
- **Result:** in NEO, AZO 0 to 4 and DIFF 96 to 100% of the pieces pass in both halves, and the order of the letters is far from chance. No other list meets the criterion. The nearest, GOLDEN's top right panel and SLIM, reach 24%, and shuffled 21 to 51%.
- **Result, short marks:** the words in PORT, RUN and NODE were found again, and no others.
- **Controls:** two shuffled copies of each list. Five photographs, of which at most 0.8% of the pieces pass. Text planted in GOLDEN and FOND by this project was found in every way tried, except as whole characters with an error of one level, and 200 characters in one case of two.
- **Read by eye:** 52 lists that went beyond the photographs. They show smooth changes of color and no words.
- **Changed after looking:** the limits on the variety of letters, and the comparison with shuffled copies, after a trial on four videos. The bar for small shares was raised after the photographs. The four complete pictures were added after the main run.
- **Could not see:** ciphers, other languages, whole characters in one channel if the video changed them by a level, shorter texts, characters lost with dropped frames, missing clips, and the bar heights of Stabilitory Newing.
- **Raw results:** `CHECKS.txt`, `results.txt`, `results.tsv`, `eye.txt`, `planted.tsv` and `natural.tsv` in `analysis/colour-text/`

### Are any videos' colors text? <span id="are-any-videos-colours-text"></span>

NEO's colors spell out a book when each is read as a character. This test read every saved color file in the same way. Only NEO, the five AZO videos and DIFF hold text.

**Question:** [[hidden-books|NEO's colors]] spell out a book. Do any others?

- **Date:** December 23, 2026. **Status:** Repeatable. The text of NEO, AZO and DIFF was decoded twice, with separate scripts.
- **Inputs:** every `.rgb` file in `viewer/composites/`. No input list was made.
- **Method:** split each frame's color into two halves of a letter, in every order of channels, with four frame rates. Also try each channel as one whole letter. Score the share of printable characters and how English the letter counts are.
- **Run:** `python3 -I analysis/colour-text/scan.py`
- **Comparisons:** 371 files, 72 readings each.
- **Result:** NEO, AZO 0 to 4 and DIFF score 0.84 to 0.995. The next is 0.61, from smooth colors that happen to fall in the range of letters.
- **Could not see:** letters coded another way, languages other than English, and anything past the first 300,000 frames of a file.
- **Raw results:** `analysis/colour-text/scan.txt`

### Does a picture hold a QR code?
None was found in 204 pictures and in the colors of 372 videos and series, laid out in 76,608 ways. A QR code put there by this project was read in 40 of 40 pictures.

**Question:** does a picture made from the videos hold a QR code or another printed code of squares? Two people had wondered about it in 2016, for [[delock|DELOCK]] and [[brine|BRINE]].

- **Date:** December 25 and 26, 2026. **Status:** run once, with the method and the control written first.
- **Inputs:** 204 flat pictures of the [[composite-gallery|gallery]], and 372 tables of colors with 100 to 1,200,000 frames.
- **Method:** two reading programs, ZXing (QR, Data Matrix, Aztec and PDF417) and ZBar (QR), were given each picture four times: as brightness, and as red, green and blue alone. The tables were laid at their known row lengths, 142 of them, or else as a square. The 212 longer ones without a known row length were also laid at each length from 16 to 400, in brightness only.
- **Run:** the commands in `analysis/code-readers/commands.txt`

| Search | Layouts | Codes read |
| --- | --- | --- |
| Pictures of the gallery | 204 | 0 |
| Tables at a known row length or as a square | 451 | 0 |
| Tables at every row length from 16 to 400 | 76,157 | 0 |

- **Control:** a QR code of 29 × 29 squares, each of 2 × 2 pixels, was laid over a corner of 40 tables. It was read in 40 of 40 at full strength and in 39 of 40 when mixed half and half with the picture. The criterion was 36.
- **Could not see:** codes that are damaged, bent, drawn in 3D or spread over several videos, and codes at another row length than those tried. The control was a QR code, so the result says less about the other three kinds. Bar codes of a single row of lines were left out, because they are read by chance in noise.
- **Raw results:** `CHECKS.txt`, `control.txt`, `pictures.txt`, `tables.txt` and `widths.txt` in the same folder

### Were the hidden books changed?

Six books and one speech are hidden in the colors of NEO, AZO and DIFF. This test compared them with the public copies, in case a changed word carried a message, and found that no word was changed.

- **Date:** December 23, 2026. **Status:** Repeatable. The texts were decoded twice, with separate scripts.
- **Inputs:** list `third-channel-text-and-widths`. The public copies and their addresses are in `analysis/widths-and-delock/public/`.
- **Method:** compare every character of the [[hidden-books|six books]] with Project Gutenberg's files. Compare [[diff|DIFF]] with the Gettysburg Address, and test its green channel for links to the text and to itself.
- **Run:** `python3 -I analysis/widths-and-delock/text.py`, then `compare_books.py`, `diff_text.py` and `diff_green.py`
- **Result:** no changed words. Three books lack one header line, and all lack the last line break. DIFF has 977 of 1,024 characters right.
- **Could not see:** what DIFF's green is. It passed for random in every test: 2,048 shifts with the text, 511 with itself, and 64 links between bits.

### What do the black and white corner marks say?

Three videos of the third channel have black and white marks in the top left corner. This test read them as binary letters. PORT says "help me", RUN "Did you hear my song", and NODE "help", with a second word found in the next entry.

**Question:** [[port|PORT]], [[run|RUN]] and [[node|NODE]] have marks in the top left corner. Are they text?

- **Date:** December 23, 2026. **Status:** Repeated, with a second script written separately. Both give the same words.
- **Inputs:** the 67 `.rgb` files in `viewer/composites/` and `viewer/composites/one-offs/`.
- **Method:** drop one frame in six, then read groups of nine: a gray frame, then eight black (0) or white (1). Try all 6 drop places and 60 starting points. Keep only runs of three or more printable characters.
- **Run:** `python3 -I analysis/widths-and-delock/check/corner_words.py`
- **Comparisons:** 67 files, 360 readings each.
- **Result:** "help me", "Did you hear my song" and "help", which is only half of NODE's words: see the next entry. No other file gives anything. In all three, every dropped frame equals the one before it, as it should.
- **Changed after looking:** the first version of the second script stopped too early and found only NODE. Its limits were widened before this run.
- **Could not see:** marks later than the first 600 frames, or built another way.
- **Raw results:** `analysis/widths-and-delock/check/corner_words.txt`

### NODE's second word

The first reading of NODE's corner marks found one word, "help". This test looked at more of the video and found "song" on the fourth row. No other file gave a word.

- **Date:** December 23, 2026. **Status:** Repeated, with a second script.
- **Inputs:** the videos PORT, RUN, NODE, COEF, CFO and GEN from the 2023 archive; 377 files of frame colors in `viewer/composites/`. The second script read those of PORT, RUN and NODE.
- **Run:** `python3 -I analysis/widths-and-delock/corner_bytes.py`, `corner_scan.py`, and `check/node_song.py`
- **Result:** [[node|NODE]] says "help" on the first row and "song" on the fourth. The first check looked only at the first 600 frames and missed "song". In 377 files the only other hit is three characters in [[golden|GOLDEN]], which is chance.
- **Corrected, December 24, 2026:** the pixel before "song" is green, not gray. The program counts every pixel that is neither black nor white as gray. The gray pixels stand in columns 9, 18, 27 and 36 of rows 1 to 4, after each letter. A separate program (`analysis/node-page/lead_check.py`) shows the same. The words are unchanged.

### The top row of HARVEST and DEPTH

The top row of HARVEST and DEPTH has marks like those that spell words in other videos. This test read them as plain text in many ways. None gave more letters than the same marks shuffled, so the row is not plain text and remains unread. A [[test-log-colours#what-are-the-marks-in-harvests-first-and-last-rows|later test]] found where else the marks were used.

- **Date:** December 23, 2026. **Status:** Repeatable. Failed.
- **Inputs:** the frame colors of HARVEST, `viewer/composites/one-offs/harvest.rgb`, and the community's composite of DEPTH, `sources/community-wiki/docs/DEPTH_composite.png`.
- **Run:** `python3 -I analysis/widths-and-delock/harvest_top_row.py`
- **Result:** not plain text. Best 0.25 letters or spaces, against up to 0.36 in 300 shuffles. The two rows hold the same marks (99.9%).
- **Repeated on December 23, 2026:** the first run still held the 50 repeated marks. `analysis/harvest-page/top_row.py`, on the 700 real marks, also finds no text: 27% letters and spaces at best, against up to 38% for the same marks shuffled.

## Clips with several colors, and their order <span id="clips-with-several-colours-and-their-order"></span>

### Do other short clips hold several colors, like POINT? <span id="do-other-short-clips-hold-several-colours-like-point"></span>

Every held clip of the short series was read frame by frame, to see whether other series hold several colors that had been averaged into one. None does, apart from POINT, DEPTH and FMI, where it was already known.

**Question:** in which series of short clips does one clip hold several colors, and what do they form when joined in order?

- **Date:** December 23, 2026. **Status:** Settled for changes of about 4 levels or more in one color channel. Run once.
- **Inputs:** all 100,240 separately held clips of 36 series with clips under 30 seconds, and 6,621 clips of [[depth|DEPTH]] in a joined video.
- **Method:** criteria were written first. The background of each frame is the mean of the pixels within 6 levels of the middle value, so that stray dots drop out. A change is a step of more than 1 level. The four quarters of the frame were measured in the same way.
- **Run:** the commands in `analysis/clip-colours/run.sh`. The file was put together afterward and has not been run from start to end.
- **Result, one color:** in 34 series, 96,971 clips, no clip has a change. The background moves by 0.73 levels at most, and the quarters differ by 2.0 at most.
- **Result, several colors:** [[point|POINT]] changes at every third frame (44 places), DEPTH at every 15th (4 places), [[fmi|FMI]] at every frame except the repeats.
- **Result, joined:** 1,330 pairs of places in groups of 2 to 20 and 1,499 row lengths gave only the known forms: faces in POINT, 78 to a row in FMI.
- **Controls:** POINT was recognized without being told. Planted changes every 2, 3 and 6 frames were found at all sizes from 1 to 5 levels. Of 360 constant clips made by this project, 2 showed a false change.
- **Second check:** `lead_check.py`, written apart, counts the pixels that move, in up to 60 clips of each series. None of the 34 series has a frame in which over half of them move; POINT has 59 of 60 clips, FMI 16 of 16. Read from the saved clips of all 3,250 numbers, 100.0% of POINT's groups of six have equal 3rd and 4th and equal 1st and 6th colors, and at most 16.8% at another start.
- **Changed after looking:** DEPTH was measured again, because the first run had read the black border around the clip. A lower limit of 0.7 level was added for information.
- **Failed checks:** DEPTH's row length did not stand out by the factor asked (best 1,398, near two rows of 700).
- **Could not see:** a step of 1 to 3 levels in one channel alone can be missed. In made clips the lower limit catches about half of the one-level steps, and 2 of the 96,971 real clips pass it.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/clip-colours/`

### BRILL's numbers as places in its picture

Each BRILL video has a number and one main color. This test asked whether the number is the video's place in the BRILL picture posted in 2022. It is, for the saved videos, for the last hundred on the second channel, and for six lost ones known only from thumbnails.

**Question:** is a [[brill|BRILL]] video's number its place in the picture posted in 2022, including the last hundred videos and the lost ones?

- **Date:** December 23, 2026. **Status:** Repeated, both scripts. Identical. The second comparison for the lost videos was added after a reader doubted the first.
- **Inputs:** the main color of 29,158 saved videos, of 99 of BRILL 50000 to 50099, and of every small picture of a lost video that is held (six). The 2022 picture (`june_22_brill_composite.jpg`) and the long [[brill-49999|BRILL 49999]].
- **Run:** `analysis/brill-page/measure.py`, sections 2 to 5
- **Result for the saved videos:** brightness matches the pixel with the same number at 0.984 (1 is identical). Moved along by 1 pixel it is 0.868, by 5 it is 0.635, and by 500 it is 0.027.
- **Result for the last hundred:** out of 901,000 places, the start of row 51 fits best (0.979). Nothing more than ten rows away beats 0.722.
- **Result for the lost six:** they differ from the picture by 3.9 levels of 255 on average. Six random places in the lost part come that close in 2 of 100,000 tries, and six random dark places in 4 of 10,000.
- **Second check:** `lead_check.py`, written separately, uses all three colors and every starting place for the last hundred. The start of row 51 is best, with a mean difference of 7.0. The next best are the rows above and below (11.0 and 11.3), and a typical place gives 90.
- **Could not see:** most of the lost videos. Five of the six are close together, between 40181 and 40210.
- **Raw results:** `measure.txt` and `lead_check.txt` in `analysis/brill-page/`

### Do the April 10 clips belong in posting order? <span id="do-the-10-april-clips-belong-in-posting-order"></span>

The titles of the April 10 series are numbers in no order. Sorted by posting time, neighboring clips have similar colors, so that order is meaningful.

**Question:** does the order of posting join the colors of [[april-10|the April 10 series]]?

- **Date:** December 23, 2026. **Status:** Repeated.
- **Inputs:** the 668 clips whose times are in the old database.
- **Method:** the largest change of a color channel from one clip to the next, averaged, against 1,000 random orders.
- **Run:** `python3 -B analysis/twitter-pages/draw.py WORK`
- **Result:** 11.3 levels of 255, against 34.8 in random orders and never below 32.5.
- **Could not see:** the places of the other 264 clips. No row length was looked for.
- **Raw results:** `draw.txt` and `april-10-in-order.txt` in `analysis/twitter-pages/`

### What is in the two joined DEPTH files?

Most of DEPTH's clips are lost, but two joined recordings of them survive. This test identified their contents: DEPTH 0 to 6709 in order, and 662 to 0 backward. It also fixed the exact link to HARVEST, whose top 172 rows are DEPTH.

- **Date:** December 23, 2026. **Status:** Repeated, with the same result.
- **Inputs:** both files in `one-offs/twitter/depth-joined/`, tomasf.se's composite, `analysis/tweets/depth.json` and HARVEST's frame colors.
- **Method:** split at every change of picture, four pictures to a clip. Slide the colors along the composite. Check the order again with the silent clips.
- **Run:** `sh analysis/depth/run.sh EMPTYFOLDER quick`
- **Result:** 6,621 clips, DEPTH 0 to 6709 in order, and 661 clips, DEPTH 662 to 0 backward. The composite runs to DEPTH 30000, and is HARVEST's top 172 rows without 50 copied columns, every 15th.
- **Second check:** `lead_check.py`, written separately, finds the same columns. All 118,988 pixels are within 12 of 255.
- **Raw results:** the `.txt` files and `clips.tsv` in `analysis/depth/`

## Stabilitory Newing's bars

### What makes Stabilitory Newing's 50 bars?

Each frame on the Stabilitory Newing channel shows 50 bars, and 23 of them looked like noise. This test found one rule that produces every bar from a few numbers. The noisy bars therefore hold nothing beyond filler numbers and the hidden picture.

**Question:** do the 23 bars that look like noise hold anything of their own?

- **Date:** December 23, 2026. **Status:** Repeated, with a second script written separately.
- **Inputs:** `brother.col`, `belt.col` and `rate.col` in `viewer/composites/columns/`.
- **Method:** the rule says bar k is the smallest of hidden numbers from half of k, rounded up, plus 1, up to k, and there is no number after 38. Work out the smallest hidden numbers the bars allow, then rebuild every bar and compare.
- **Run:** `python3 -I analysis/sn-bars/window.py`
- **Result:** all 49 bars come out right in 100%, 99.999% and 99.2% of frames. With each bar shuffled in time, in none. A later test put the bars themselves in 1,000 random orders, and fewer than one frame in 10,000 fitted.
- **Could not see:** the filler numbers exactly. Often the bars only say how small a number can be.
- **Raw results:** printed by the script

### Do Stabilitory Newing's videos fill a square, and is the row length right?

The pictures hidden in this channel need a row length. This test derived it without looking at the pictures: the number of values fills an exact square in all three series, 100, 128 and 365 on a side. Each of these lengths also makes neighboring rows most alike.

**Question:** can the size of the hidden pictures be shown without looking at them?

- **Date:** December 23, 2026. **Status:** Run once. The end of the bars was checked again from the videos with a separate script.
- **Inputs:** `brother.col`, `belt.col` and `rate.col` in `viewer/composites/columns/`, and the last two videos of ⊕BROTHER and ⊕BELT.
- **Method:** count the different sets of bars. Compare each height of bar 3 with the one 20 to 600 sets later. Do the same with bar 2, which holds no picture.
- **Run:** `measure.py` and `lead_check.py` in `analysis/newing-page/`
- **Result:** ⊕RATE has 16,384 sets, 128 squared. ⊕BELT has 133,225, 365 squared, and ⊕BROTHER 10,000, 100 squared. The [[words#term-match-correlation-or-likeness|likeness]] is best at 128 (0.45) and 365 (0.27), and at 200 for ⊕BROTHER (0.28), which is two rows. One row, 100, gives 0.22. Bar 2 never passes 0.03. ⊕BELT 24's bars end at 1:22 and ⊕BROTHER 55's at 1:40, when the squares are full.
- **Also found:** the pattern that extra saw in 2017, with the bars as text, does not come from the hidden picture. With ⊕RATE's frames in random order it scores 0.70, against 0.72.
- **Raw results:** `measure.txt` and `lead_check.txt`

### Stabilitory Newing: filler, color and the strip <span id="stabilitory-newing-filler-colour-and-the-strip"></span>

This test examined what remains in the bars once the hidden pictures are read. The filler numbers look like even random draws. The bars also carry partial color, which shows that at least RATE was not a gray picture. The strip under the bars was not read.

- **Date:** December 23, 2026. **Status:** Repeated in part. The rule and RATE's green were checked with separate scripts.
- **Inputs:** list `sn-bars`, 159,609 readings of 50 bars.
- **Run:** `window.py`, `describe.py`, `filler.py`, `extract.py`, `prepare.py`, `run_boxes.sh`, `bright.py`, `colour_brother.py`, `colour_photo.py`, `brothers.py`, `strip.py` and `strip_fonts.py` in `analysis/sn-bars/`, in that order. Most need an empty temporary folder. The green check is `check_green.py`.
- **Result:** the filler numbers fit even random draws from 1 to 38. All three channels are exact in 2.5% of BROTHER's pixels, 13.9% of RATE's and 4.0% of BELT's. In RATE's middle tones the 8th number is surely higher than the 3rd in 22% of pixels. If the picture were gray it would be 0%.
- **Could not see:** most values of the 8th and 19th numbers, and the strip in BELT and RATE. That no line of the strip comes twice was tested only on the 6,407 of ⊕BROTHER's 10,000 sets that have a single line.
- **Added on December 24, 2026:** in ⊕BROTHER bars 8 to 14 do not show the hidden picture as the other bars of their group do. Their likeness to bar 3 is 0.16 for bar 8 and −0.13 for bar 14, where shifted copies reach 0.15. In RATE and BELT the same bars reach 0.53 to 0.88 (`analysis/newing-page/same_picture.txt`).
- **Changed after looking:** the rule, the color steps and the strip were worked out from the same data. The filler tests were fixed first.
- **Raw results:** the `.txt` files in `analysis/sn-bars/`

## Shapes in space: tests of several videos <span id="shapes-in-space"></span>

### Are the marks under Stabilitory Newing's bars text?
The marks under ⊕BROTHER's bars show no sign of text: neighboring marks two or more places apart are unrelated. Those of ⊕BELT and ⊕RATE stayed undecided here; [[test-log-colours#what-links-the-marks-under-the-bars-of-belt-and-rate|a later test]] traces their link to the compression. They are drawn on purpose, but the compression mixes the bars into them. No large letter was recognized in RATE's picture, and the test could only have seen a very strong one.

**Question:** are the gray marks under the bars of [[stabilitory-newing|Stabilitory Newing]] text, and does [[rate|RATE]]'s hidden picture show one large capital letter?

- **Date:** December 25, 2026. **Status:** run once. The tests of the marks' cause were added after the first result, each with its own mark.
- **Inputs:** list `sn-bars`, 10,000 sets of bars of ⊕BROTHER, 16,384 of ⊕RATE and 133,225 of ⊕BELT; the hidden picture of RATE and 37 other pictures of the project.
- **Method, marks:** each line is cut into ten cells of 2 × 2 pixels, sorted into 35 groups. The link between cells is measured at each distance, where 1 is none. English text drawn with the same cells and the same errors is the control.
- **Method, letter:** 26 capitals in four typefaces and eight heights are laid at every place. The place is chosen on half of the picture and the likeness read on the other half.
- **Run:** `marks_below.py`, `marks_rival.py`, `marks_cause.py`, `marks_rows.py` and `rate_letter.py` in `analysis/mnat-round15/`
- **Result, drawn or not:** the marks lie more than 20 levels above the ground in 98 to 99% of the frames of all three series, 157 to 159 in the middle case. They are not a trace of the bars.
- **Result, link:** two to five cells apart ⊕BROTHER has 1.16, 1.03, 1.02 and 1.04, English 3.28, 1.98, 1.61 and 1.54. ⊕RATE has 1.60, 1.27, 1.20 and 1.17, and ⊕BELT 3.65, 2.62, 2.49 and 2.57, which meets the criterion set for text.
- **Result, cause:** the marks fill two rows of pixels. The upper row lies in the same compression block as the feet of the bars, the lower one in the next. The link with bar 3 is 8.98 above no link in the upper row and 0.22 in the lower one in ⊕RATE, 5.26 and 0.03 in ⊕BELT. The compression therefore causes this part, as mnat says. In the lower row a link between the cells remains (⊕BELT 9.59, 6.55, 6.06 and 5.87; ⊕RATE 3.12, 1.97, 1.59 and 1.38). Its cause is unknown.
- **Result, letter:** RATE's best letter has a likeness of 0.320. Of 100 random pictures with the same smoothness 2 reach this, and so do 18 of 37 other pictures.
- **Failed checks:** the explanation that marks of the preceding frame shine through failed: returning lines are no neighbors, and ⊕BROTHER read from one frame shows no link. The control for returning lines found 70% in ⊕RATE and 74% in ⊕BELT, where 90% was asked. Planted letters with up to 20% of the picture's variance were never above both limits, and with 40% in 3 of 40 cases. Against the random pictures alone they were found in 33 and 40 of 40 cases.
- **Could not see:** which signs the marks might be; a letter in RATE weaker than 40% of the variance; a word of several letters.
- **Raw results:** `CHECKS.txt` and the `.txt` files with the names of the programs

### What links the marks under the bars of BELT and RATE?
Compression very likely links the marks under the bars of ⊕BELT and ⊕RATE. Marks put in random order by this project and compressed in the same way are linked just as strongly, and so are the unlinked marks of ⊕BROTHER once they are compressed like the other two. No order that could carry signs was found, but most orders tried would have been overlooked in ⊕RATE, and a weak one in ⊕BELT.

**Question:** the small gray marks under the bars of [[belt|⊕BELT]] and [[rate|⊕RATE]] are linked with each other, those of [[sn-brother|⊕BROTHER]] are not. Is the cause a drawing rule, repeated stamps, a slow change of density, the compression, or an order that could carry signs?

- **Date:** December 25, 2026. **Status:** run once. Several steps were changed after trials with own videos; each change is dated in `CHECKS.txt`.
- **Inputs:** list `sn-bars`. Full lines of ten marks, 20 pixels wide: 5,381 of ⊕BROTHER, 8,606 of ⊕RATE, 63,934 of ⊕BELT.
- **Method, link:** each mark is 2 × 2 pixels. It is sorted by its levels into seven shapes, after the effect of the mark before it has been taken off. The link is chi squared less its degrees of freedom, per 1,000 lines; 0 is none. The measure of the [[test-log-colours#are-the-marks-under-stabilitory-newings-bars-text|earlier test]] grew with the number of lines, so its figures for the three series cannot be compared.
- **Method, own videos:** the real bars and places, with new marks in a known order, pass a first lossy step and then VP8 at 27 kbit/s (as ⊕RATE) or H.264 at 42 kbit/s (as ⊕BELT). The strength of the first step is set on the error of the bars, not on the marks.
- **Run:** `headers.py`, `step0.py` to `step0g.py`, `control.py`, `decide.py`, `real.py`, `matched.py` and `figure.py` in `analysis/bar-marks/`
- **Result, place:** the link follows the blocks of 4 × 4 pixels in which both formats compress. In ⊕BELT two neighboring marks inside one block have a link of 46 to 57, two neighbors in different blocks 2.9 to 5.4. In ⊕RATE it is 188 to 284 against 38 to 70. ⊕BROTHER has −1.2 to 2.6 everywhere.
- **Result, BROTHER compressed again:** at one to five marks apart its link rises from 0.7, 1.2, 0.3, 1.4 and 0.9 to 152, 38, 13, 9.0 and 6.2 in ⊕RATE's compression, where ⊕RATE has 130, 21, 6.1, 4.8 and 2.7. In ⊕BELT's it rises to 45, 7.4, 4.0, 2.5 and 1.8, where ⊕BELT has 25, 2.3, 1.1, 0.8 and 1.3.
- **Result, other causes:** a slow change of density is excluded: the same place in sets 20 apart has a link of 0.2 in ⊕RATE and −0.2 in ⊕BELT. No link in either series exceeds the limit set by ten own videos with independent marks.
- **Result, drawing:** two effects of the drawing were found on the way. Each mark changes the left column of the next. Each mark also has a width of its own in fractions of a pixel: with 0, 1, 2, 3 and at least 4 marks of the darkest shape among the first eight, 1, 8, 28, 61 and 89% of ⊕BROTHER's lines are 19 pixels wide instead of 20, and 1, 5, 19, 45 and 63% of ⊕BELT's. The shapes are not equally common in ⊕BROTHER: three make up about a fifth each and four about a tenth. Ten equally common marks, of which three pairs look alike at this size, would give this. That is not proven.
- **Control:** ten own videos for each cause. The right cause was named for slow change in 10, for compression in 9 and for no link in 10.
- **Failed checks:** a drawing rule, stamps and an order with signs were each named in 5 of 10 cases, where 8 were asked. They cannot be told apart, and in ⊕RATE's compression 10 of 15 such orders were not noticed at all; in ⊕BELT's 2 of 15. The first own videos had 2.3 times the real link between distant marks in both series, where at most twice was allowed: they were compressed too coarsely. With a finer first step, chosen afterward, every measure lies within a factor of two. The prediction that the link fades in the best frames failed for real and own videos alike, since all frames are about equally coarse.
- **Could not see:** which signs the marks are; most orders in ⊕RATE, among them English at one mark a letter with 84% of the marks kept; the same in ⊕BELT with 59 and 69% kept; the cause of a remainder of 1.3 to 1.8 between marks five to seven apart in ⊕BELT, which ⊕BROTHER has too.
- **Raw results:** `CHECKS.txt`, the `.txt` files with the names of the programs, and `links.png`

::image analysis/bar-marks/links.png | How strongly each pair of marks in a line is linked. The bright steps are pairs inside one block of the compression. Right: this project's own videos with marks in random order, at the finer first step

### Are the marks under BROTHER's bars very small digits?
Not shown, and unlikely for the typefaces tried. None of four sets of signs (the digits, hexadecimal digits, the letters a to z, 0 and 1) passed the test. The best drawing of the digits, among 82,440, misses the seven shapes of ⊕BROTHER by 35.6 levels; known digits in an installed typeface missed by at most 25.8. A typeface that was not tried is not excluded. The marks were not read.

**Question:** each set of bars in [[sn-brother|⊕BROTHER]] has a line of gray marks under it, 2 × 2 pixels each, in seven shapes. Are they text drawn very small, such as the digits 0 to 9?

- **Date:** December 25, 2026. **Status:** run once. The marks for passing were written first. The control was changed after a trial, before the criterion was set and before ⊕BROTHER was scored.
- **Inputs:** list `sn-bars`, ⊕BROTHER: 6,092 lines of ten marks, 3,020 from odd and 3,072 from even videos. 268 typefaces: those installed on the test machine and those the project holds.
- **Method, drawing:** lines of ten random signs at 3 to 12 pixels, and drawn large. They are smoothed or not, dark on light or light on dark, cut to three heights, and shrunk in five ways to 2 pixels a sign. Only drawings whose lines keep one length count: 82,440 for digits, 62,505 for hexadecimal, 31,815 for letters, 81,630 for 0 and 1.
- **Method, score:** the typical distance between each measured shape and the nearest sign, and the reverse, as four brightness levels taken together. 0 is a perfect match. How common the shapes are is not used.
- **To pass:** a score under 47, a limit set on trial lines; a lower score than 95% of 200 sets of random patterns; six to eight distinguishable signs; widths within 0.10 pixel.
- **Run:** `draw.py`, `score.c`, `step0.py`, `twos.py`, `control.py`, `final.py`, `more.py` and `figure.py` in `analysis/bar-digits/`. The 20 typeface files of the project are downloaded by `tools/get_fonts.py`.
- **Result, scores on the even videos:** digits 35.6, hexadecimal 38.1, letters 39.7, 0 and 1 45.1. All are under the limit and better than the random patterns, whose middle scores are 52 to 66.
- **Result, number of signs:** all four fail. The best drawings have 4.5, 13, 16 and 2 distinguishable signs, not seven. The darkest shape, light above and nearly black below, is missed by 75 levels in the best drawing of the digits.
- **Result, three pairs that look alike:** 1,044 drawings of the digits have exactly three such pairs. The best of them misses the shapes by 47.3.
- **Result, how common:** the shares are 0.208, 0.195, 0.194, 0.105, 0.103, 0.098 and 0.098. They lie within 0.008 of whole tenths, but up to 0.027 from sixteenths and 0.018 from twenty-sixths. This fits ten equally common kinds, or seven kinds of unequal use, and speaks against hexadecimal digits or letters used equally often.
- **Result, length:** sets that can be seen whole have ten marks, judged by their width. In 8,381 sets all lines end inside the picture, and in 8,379 of these they are together 19 to 21 pixels long, also when they are broken into two or three lines.
- **Control:** ten sets of own lines for each kind, compressed like ⊕BROTHER, with the true typeface family left out of the search. The right kind was named for letters in 10 of 10 and for random patterns in 9.
- **Failed checks:** the control asked for 9 of 10 and gave 7 for digits, 8 for hexadecimal and 8 for 0 and 1. Digits and hexadecimal digits are taken for each other, so the test cannot say which of the two is nearer. With the typeface left out, 1 of 10 known lines of digits scored as badly as ⊕BROTHER; with it kept in, none. A test whether each common shape is two signs did not work; if so, the two are less than 15 levels apart, where different shapes are at least 24 apart.
- **Added after the result:** the seven shapes with their levels in random places are a fairer rival. The real shapes fit the digits better than 97.5% of these, and hexadecimal digits better than 92.5%. All 94 signs of a keyboard fit the real shapes no better than the shuffled ones.
- **Could not see:** typefaces not on the test machine, among them those of Windows; signs outside the four sets; several signs in one mark; ⊕RATE and ⊕BELT, which are compressed too strongly.
- **Raw results:** `CHECKS.txt`, `final.txt`, `more.txt`, `control-count.txt` and the other `.txt` files

::image analysis/bar-digits/shapes.png | Top: the seven shapes measured in ⊕BROTHER. Bottom: the digits in the drawing that comes nearest. It has no match for the last shape, which is light above and nearly black below

### Do other videos hold a list of corners that was not noticed?
No other list was found. The method finds all the known ones, but a small or faint list could have been missed.

**Question:** half of [[fond|FOND]] and the dark bands of [[harvest|HARVEST]] turned out to be lists of a surface's corners. Do other videos hold such a list, whole or in part, hidden by a change of brightness, by one channel, or by other pixels between?

- **Date:** December 25, 2026. **Status:** run once; not repeated with a second program. The criteria were written before each run.
- **Inputs:** 104 lists of colors from `viewer/composites/`, reduced to true pixels. Five videos stand for MOTH and two for LOCUS.
- **Method:** in a list of corners the step from one color to the next depends on its place in the group. The series of steps therefore has a line at exactly 1/3, 1/4 or 1/6 of a cycle a pixel. This was measured in full colors, directions, pairs of channels, hue and brightness; in whole lists, pieces, rows, columns, and every second pixel, row or column. All other frequencies served as the control. In 16 pictures of known width, the phase of the line was also followed from row to row in panels.
- **Run:** `sh analysis/hidden-lists/run.sh PYTHON`. The file was put together afterward; its lines were run one by one.
- **Result, known lists:** all were found: FOND, HARVEST's bands, STEM, CULLET, DUAL, FEND, SLIM, DIAGONAL, POINT, LOCUS, ROOT, BREADTH and MOTH. FOND shows in its directions (1,066 times chance, highest neighbor 23). The phase moves by 120.0 degrees a row in FOND and by 59.1 in HARVEST's bands, as six colors a square require.
- **Result, others:** no new list. The other strong lines come from stripes six rows apart (HARVEST's rectangle), upright lines (JALVINSACH), a screen of dots (FORM), slanted lines (BROTHER), a row length divisible by four or six (LOYAL, GEN, BRILL 49999), and repeated frames (REVI, DIFF, the second copy of BROTHER 2).
- **Controls:** pieces of CULLET's list were planted in panels 240 pixels wide of BROAD 3 and GOLDEN. With squares of 4 levels they were found from 32 rows on in 3 to 5 of 5 trials, also with the brightness changed. With squares of 2 levels, 64 rows were found in 4 or 5 of 5 trials, and with the brightness changed in 1 of 5.
- **Failed checks:** the first program missed SLIM, which the second found. FORM's dots passed the marks of the third program and were excluded by the missing return of corners. SLIM with pixels dropped as in LOCK scored 11, where 16 was asked.
- **Changed after looking:** a stricter mark for the first program, after 865 lines had passed. The third program was added after the first test with planted lists had found too few.
- **Could not see:** squares of about one level, panels of 16 rows, a list in every second column of one panel, a list as noisy as SLIM in LOCK, RELOCK or BRILL 49999, and a list added to another picture. In pictures without a known whole row length (CLEAN, BRINE, LOCK, BRING, N BRILL, OR 110001 and HOLDOUT) panels were not tested. The series of short clips have too few colors.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/hidden-lists/`

### Do FOLD, RETIO and RECOVER need another color rule? <span id="do-fold-retio-and-recover-need-another-colour-rule"></span>
FOLD's colors need the older color rule, as mnat says, but show no picture with either rule. That RETIO and RECOVER use the full range of brightness is not supported.

**Question:** by which rule are the stored colors of [[fold|FOLD]], [[retio|RETIO]] and [[recover|RECOVER]] to be read, and does another rule show a picture?

- **Date:** December 25, 2026. **Status:** run once. The tests by single pixels were added after the first result.
- **Inputs:** the WebM and MP4 copies of FOLD, RETIO and RECOVER, the MP4 of GEN, and two grids of colored squares made here.
- **Method:** a video stores brightness and two color differences. Two rules, BT.601 (older) and BT.709, turn them into red, green and blue, with a narrow or a full range of brightness. A wrong rule gives impossible colors, more than 10 levels outside 0 to 255.
- **Run:** `colour_rule.py`, `colour_pixels.py` and `colour_control.sh` in `analysis/mnat-round15/`
- **Result, FOLD:** impossible in no frame by BT.601 and in 3.42% by BT.709, in both copies. The MP4 is labeled BT.709, which is therefore wrong. The best row likeness is 0.094 and 0.095. At least as high a score is reached by 77 to 84% of 200 random orders.
- **Result, RECOVER:** the pixels lie nearest to pure colors with the narrow range (middle distance 0.4 to 2.0 levels, against 28 to 29 with the full range).
- **Result, RETIO:** with the full range fewer pixels are impossible (13 to 26% against 41 to 59%), as mnat reports. A grid made here in the narrow range shows the same drop (from 26 and 39% to 13 and 14%), so this measure cannot tell the ranges apart. The distance to pure colors favors the narrow range, 33 to 46 against 50 to 60, less clearly than the mark asked.
- **Failed checks:** GEN, the control for the rule, gave 0 and 0.74%, where over 1% was asked. The control with AZO was not run. For FOLD 200 random orders were used, not the 1,000 announced. No criterion was met for RETIO, or between the two rules for RECOVER.
- **Could not see:** which of the two rules RETIO and RECOVER need. In both, BT.709 gives fewer impossible colors, which was noticed afterward and not tested.
- **Raw results:** `CHECKS.txt`, `colour_rule.txt` and `colour_pixels.txt`

### Do mnat's findings on the 3D shapes hold?
Those that could be tested here do. Half of FOND is a 3D surface, MOTH's order is that of a grid cut up in Blender, and SLIM shares sound with HARVEST.

**Question:** which of the 65 results on the 3D shapes that mnat published on December 25, 2026, are new to this project, and are they right?

- **Date:** December 25, 2026. **Status:** MOTH's order proven; FOND's order and the program Blender very likely. Parts of FOND and SLIM were confirmed by a second program.
- **Inputs:** the colors and sounds of FOND, MOTH, LOCUS, FEND, DIAGONAL, CULLET, SLIM and HARVEST.
- **Method:** programs of this project, with marks set before each run. No Blender was run.
- **Run:** the scripts in `analysis/mnat-repo/solids/`, and `coordinator_check.py` there
- **Result, FOND:** 93.9% of 3,245 squares not used for the fit lie in Remesh's order. Shuffled 25.9%, best other arrangement of the axes 69.0%. In the second program the first and sixth color of a group differ by 0.96 degrees in direction; with groups begun one, two or four places later, by 2.52 to 2.55.
- **Result, MOTH:** a grid of 99 × 99, subdivided, split, and subdivided three times, gives all 2,509,056 places of a round. Without the split 50.0% agree.
- **Result, SLIM:** the left side of SLIM 1 and 3 shares 222 seconds with HARVEST (0.986 or more in each of 55 pieces). In the second program a piece of 20 seconds is found in HARVEST at 0.999, the next best place at 0.573. SLIM 0 reaches 0.05.
- **Result, others:** LOCUS's eight copies are in the order of the tool Mirror. CULLET's open boxes are one shape turned by 171.3 degrees. DIAGONAL's sound has a clock of 802.109 a second.
- **Failed checks:** seven halvings give FOND 91.9%, where under 75% was asked. FEND's second chart misses the turned first by 2.4 levels, not 1.5. MOTH's phaser has no certain number of stages ([[test-log-soundtracks#do-moths-sloping-lines-come-from-one-setting-of-a-phaser|settled later on the same day]]: 24, with feedback). The second program at first read FOND's frames instead of its pixels, and showed nothing.
- **Changed after looking:** a comparison of the smoothness of the phaser settings, and the search of other shifts for SLIM.
- **Could not see:** the game files behind LOCUS, and anything that needs Blender.
- **Correction, December 26, 2026:** FOND's order had been graded proven. One of its criteria was not met, and no later test on new data has replaced it.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/mnat-repo/solids/`; every record in `analysis/mnat-repo/solids.tsv`

### Which closed surface agrees with FOND's whole list?
A closed body with several flat, tapering arms, about 52 × 52 × 54 boxes in size. It places 7,395 of the 7,600 squares, and predicts 95.5% of 422 hidden squares within one box. The result rests on the order of Remesh with six halvings, which is graded very likely.

**Question:** [[fond#the-surface|FOND's surface]] had 4,220 of its 7,600 squares placed and was full of holes. Which closed surface agrees with the whole list at once, in the number of the squares as well as in their directions?

- **Date:** December 26, 2026. **Status:** run once on FOND, with criteria written first. The program was corrected four times, as listed under "Changed on the way".
- **Inputs:** the 45,600 colors of FOND 0 to 7; the programs of [[test-log-colours#do-mnats-findings-on-the-3d-shapes-hold|the first calculation]], which gave their published figures again.
- **Method:** two calculations in turn. The first counts: every square of the list takes one of the 762,048 places in Remesh's order, so the squares between two others must be as many as their numbers say. The second closes: each point of the grid is inside or outside, and a minimum cut chooses the surface between them that agrees best with the first. Ten starts, each with a random 60% of the squares placed before. A square counts as placed if nine starts agree on it.
- **Run:** `sh analysis/fond-closed/run.sh WORK PYTHON`, then `shuffled.py`, `score.py` and `figure.py` in the same folder (see `commands.txt`)

| Test | Criterion | Result |
| --- | --- | --- |
| Six closed objects made for the test, with FOND's lost colors, brightness and errors | 90% of the boxes in each | 98.6 to 99.7%. Of the boxes found, 99.6 to 99.96% are right |
| 422 placed squares of FOND, hidden with all their colors | 80% within one box | 95.5%, and 91.0% on the same edge |
| Squares placed by nine of ten starts | 6,000 | 7,395. In single starts 7,495 to 7,528 |
| FOND's squares in random order | Must fail | Failed, as required: nine starts agree on 2 squares, and single starts place 194 to 272. No hidden squares were tried on it, since with 2 squares placed none can be predicted |

- **Simple guess for comparison:** the place of the nearest placed square in the list lies within one box of the hidden one in 34.8%.
- **Without the older places:** the hidden colors lie within one box of the predicted corners in 98.6% of 1,208 cases (28.0% for the simple guess). Squares without a prediction are not in this number; with them it is 94.8% of 1,257.
- **Form:** 7,644 squares without an open edge, in one piece, without closed hollows. 7,318 have a color of their own, and 326 rest on closure alone. The ten starts differ on 94 of 274,625 points of the grid. A loose piece of 6 squares, without any color of its own, was left out.
- **Agreement with the first calculation:** 95.2% of its 4,220 squares are at the same edge.
- **Seven halvings:** one start only, from a simpler beginning than above. With six halvings it places 7,524 squares and predicts 97.6% of the hidden ones; with seven it places 735 squares after the first round and 6 after the second, and then breaks off. No made object was tried with seven halvings, so this favors six without excluding seven.
- **Failed checks:** the test of the counting rule by itself was undecided. An open side can be closed under this rule in 96.1% of cases in FOND, 92.4 to 97.0% in complete made lists, and 90.7 to 93.5% in lists that lack a tenth of their squares, so the last two overlap.
- **Changed on the way:** the band of numbers was widened, and very small numbers were kept, after the program had broken off on the first made object. On the shuffled list a program of the first calculation did not finish, so its squares before cleaning served as the start, 1,203 instead of 156. The count was then repeated in logarithms, because it had broken off there too. On FOND both forms give the same figures. No setting and no criterion was changed.
- **Could not see:** whether the order is that of Remesh, which is assumed; detail finer than a box; squares that Remesh itself dropped; what the body represents. The closed surface has 44 squares more than the list, so some of its small steps are wrong.
- **Second check, December 26, 2026:** a separate program confirmed the directions (median error 0.44 degrees, against 2.7 with the list moved by five squares and at least 9.8 with the body turned or mirrored), and each half of the list alone gave 98% of its squares at the same place; but the number placed is no evidence by itself, since 89.5% of 1,520 foreign squares mixed into a made list were also counted as placed, and 300 hidden squares in a row were not recovered (under 1%) (`analysis/fond-closed/second/`).
- **Raw results:** `CHECKS.txt`, `score.txt`, `gate.txt`, `figure.txt` and `seven.txt` in `analysis/fond-closed/`

::image analysis/fond-closed/fond-closed.png | The closed body from six directions, calculated by this project. Gray: squares with colors of their own. Orange: squares that rest on closure alone. The shading and the colors were added

### Is FOND's closed body one of the 3D objects held here?
None was found. The best of 4,224 objects overlaps FOND's body by 0.49. Twenty objects of the collection, treated like FOND's body, were each found first, with 0.73 to 0.97. The body has four single flat arms and a larger compound one, all tapering outward, and no symmetry. Whether it is a simple combination of plates or a standard body with moved corners remains open, because those tests failed on their own known cases.

**Question:** is [[fond#closed|FOND's closed body]], turned, mirrored, moved or resized, one of the 3D objects held in this project, or a simple combination that a program can write down?

- **Date:** December 26, 2026. **Status:** run once on FOND, with criteria written first. The test on known objects was begun three times before FOND was compared, as listed under "Changed on the way".
- **Inputs:** `analysis/fond-closed/fond-closed.obj`; the collection of [[test-log-colours#is-slims-surface-a-known-3d-model-and-does-it-hold-a-sphere-in-a-sphere|the test of SLIM]], 4,224 models in 7,890 forms; 109 further public models; SLIM's surface.
- **Method:** the score is the overlap, that is, the grid points inside both bodies divided by those inside either, at the best turn, mirror image, place and size. Every model was also compared in the form it has after Remesh's losses. A match needs 0.70 and a lead of 0.05 over the second model.
- **Known cases:** the objects were turned at random, half of them mirrored, and brought to FOND's size on a grid of 64. Detail under a box was smoothed away, loose parts were dropped, and 4% of the points next to the surface were set wrong.
- **Run:** the commands in `analysis/fond-objects/commands.txt`

| Test | Criterion | Result |
| --- | --- | --- |
| 20 objects of the collection | Found first in 18 | 20. Overlap 0.73 to 0.97 |
| 20 bodies that are not in it: 10 public models, 10 with flat arms made here | No match | None. Overlap 0.59 to 0.77 and 0.39 to 0.51. The seven of 0.70 or more lead the second model by 0.02 at most |
| FOND, all 10,987 forms of the 4,224 models | 0.70, and 0.05 ahead | No match. Best 0.488, second 0.481 |
| FOND, the 109 further models and SLIM's surface | The same | No match. Best 0.438 |
| Any even stretch allowed | 18 of 20, no false match | 18 of 20, but one false match (0.720 against 0.664). FOND was not compared |
| The 28,368 objects made for [[point|POINT]] | 18 of 20 | 16 of 20. FOND was not compared |
| Union of up to ten convex pieces of eight faces | 9 of 10 bodies with arms reach 0.90 | 7 of 10. FOND was not tried |
| Ball with its surface moved in or out | 9 of 10 made balls are seen to 97% from one point | 8 of 10. FOND was not tried |
| Standard body with its corners moved along their rays | 9 of 10 made bodies fit at 90% of directions, 5 points above corners at random | 6 of 10. With a longer search, on new bodies, 1 of 4, then stopped. None of 10 bodies with arms passed. FOND was not tried |

**Description of the body**, in boxes of the grid of 64, without criteria:

- **Size:** 10,405 grid points inside, 7% of the box around it. The volume is 10,319 and the area 5,457, so the mean thickness is 3.8.
- **Arms:** five parts separate at 12 boxes from the point that sees most of the body (96%). Four are single flat arms, 27 to 37 boxes long. The fifth has 4,860 points and fills only 37% of its convex hull. Beyond 20 boxes it divides into two parts, one of them bent.
- **Not sheets of one box:** the four single arms are 2 to 4 boxes thick near the middle and 1 to 1.4 at the tip. The middle of each lies within 0.2 box of a plane, as a typical deviation. The planes pass the middle point at 0 to 2 boxes and stand at 49 to 85 degrees to each other.
- **Flat faces:** 35 planes cover 86% of the surface, with typical deviations of 0.1 to 0.3 box. The largest covers 7%.
- **Symmetry:** none. The body overlaps its best mirror image by 0.46 and itself after a turn of 180, 120 or 90 degrees by 0.36, 0.32 and 0.26. Ten made bodies without symmetry give 0.34 to 0.48 for the mirror, and one with a mirror plane 0.78.

- **Changed on the way:** with the first method two of twelve known objects were missed, because the collection held them whole, while Remesh drops thin and loose parts. Every model was then added in its reduced form. In the second draw two of six were missed. They have open surfaces, and the program that made the cases had not closed them as Remesh does. The third draw used 20 objects not drawn before. No criterion was changed, and FOND was compared only afterward.
- **Failed checks:** two of the first ten public models "not in the collection" gave a match, because the collection holds them under another name. Seven of the ten were replaced by models of which no name occurs in it.
- **Could not see:** objects that are not in the lists, and objects that were bent, cut, joined or stretched. For 1,382 models only points on the surface are held, and the search is weaker for them. The result depends on the closed surface and thus on the order of Remesh, which is graded very likely. What the body represents remains unknown.
- **Raw results:** `CHECKS.txt`, `describe.txt`, `outer.txt`, `symmetry.txt`, `compare-third.txt`, `compare-absent.txt` and `fond.txt` in `analysis/fond-objects/`; the failed tests are in `deformed.txt`, `half.txt`, `pieces.txt`, `rays.txt` and the `standard` files

::image analysis/fond-objects/fond-objects.png | The best overlap with an object of the collection, for known objects, for bodies that are not in it, and for FOND. The dashed line is the least overlap for a match; a match must also lead the second object by 0.05

### What is the lower layer in FEND's second list?
It is the lid with which Blender's Remesh closes the open surface. It is no second list, no second object and no shifted copy.

**Question:** in the second list of [[fend|FEND]] some squares lie away from the surface of chart 3, over the dark shape. mnat calls them a second layer, made when Remesh closes the open sheet. Is this so?

- **Date:** December 25, 2026. **Status:** run once, and repeated the same day with the corrected list. The criteria were written first; the distance in space replaced the distance in blue after the first run.
- **Inputs:** FEND's list, frames 2 to 50,001 of each video, counted from 0 ([[test-log-sizes#is-there-one-rule-for-how-the-videos-start|why]]): 303,930 squares after the charts. The list that Blender 2.79b had made from chart 3 on December 23, 2026. Blender was not run again.
- **Method:** squares more than 8 levels in space from the sheet were taken from both lists and compared by place and order.
- **Run:** `fend19.py`, `fend19b.py`, `fend19c.py` and `fend19d.py` in `analysis/mnat-round19/`

::image analysis/mnat-round19/fend-lid.png | Left: chart 3. Middle: the squares of FEND that lie away from it. Right: those in Blender's list, up to the place where FEND stops. They span the dark hollows at the height of the plate around them | 3D: models/fend-lid@0,0,1.5 | Front @0,0,1.5 | From below @0,-1.25,1.5

| Explanation | It predicts | Found |
| --- | --- | --- |
| Lid made by Remesh | The same squares in the calculated list | 98.7% of the 2,183 calculated ones have one of FEND's within 3 levels, and 84.7% of FEND's 2,323 the other way. Turned, mirrored or moved lists: at most 22% |
| The sheet again, shifted | One distance everywhere | The distance varies by 54 levels, and the blue does not follow the sheet's (−0.60) |
| A second list | One stretch of its own | They are spread over the list in 2,017 runs |
| A second object | Squares that chart 3 does not foretell | 356 are left, all within 8 levels of the calculated lid |

- **The 356 left over:** they lie over the same hollows, 3 to 5 levels lighter than the calculated lid. This was seen afterward. The prediction made for them, pieces that Remesh's option for loose parts removes, was wrong (0 of 356).
- **Older results:** the corrected list adds one square, on the sheet. No other figure of this test changes. The net given to Blender lies wholly inside FEND 1 and is the same in both ways of counting.
- **Failed checks:** by blue alone (45 levels, mnat's limit) only 46% of FEND's squares have a partner, since steep places of the sheet count as well. The order agrees by 0.975, where 0.99 was asked.
- **Could not see:** another program with the same method as Remesh.
- **Raw results:** `CHECKS.txt` and `fend19*.txt` in the same folder; `*-oldlist.txt` are the runs with the former list

### Can the colors alone show which loose pieces are in FEND's second list?
The colors alone cannot decide this reliably enough. On six new made lists as inexact as FEND, 446 of 489 decided pieces were right (91.2%), but 35 of the 162 absent pieces were called present (21.6%), where at most 15% was allowed. The method was therefore not applied to FEND, and no piece is named.

**Question:** Remesh drops 248 loose pieces from the five boxes that [[fend|FEND]] completes, 95 of them with 20 squares or more. Can the colors of the second list alone show which of these 95 were sent?

- **Date:** December 26, 2026. **Status:** stopped at the test on made lists, with criteria written first. This is the second attempt. The first, [[test-log-colours#which-loose-pieces-are-in-fends-second-list|by the running numbers of the squares]], had failed the same day.
- **Inputs:** chart 3 of FEND; Remesh in Blender 2.79b at eight halvings, with the option "Remove Disconnected Pieces" on and off. No piece was looked for in FEND's second list.
- **Method:** a chart and its list were sent through a video made by this project, with half of the loose pieces or with none. An error was added to the chart as read back, and it was put through Remesh again. For each loose piece of this second calculation, only its squares more than 1.5 levels from every main square were used. The score is the share of them that have a sent square within 1.66 levels. A piece is absent at 0.48 or less, present at 0.68 or more, and open between these limits or with fewer than five such squares. All settings come from two practice lists, and six other lists were judged.
- **Inexactness:** two uses of one point of the chart differ by 3.35 levels in blue in FEND, and by 3.40 to 3.51 in the six lists. This was measured before the lists were judged.
- **Run:** the commands in `analysis/fend-colors/commands.txt`

| Made lists | Pieces of 20 squares or more | Decided | Right, of those decided | One answer for all | Absent, called present | Present, called absent |
| --- | --- | --- | --- | --- | --- | --- |
| Three with half of the pieces sent | 280 | 89.6% | 94.0% | 75.3% | 12 of 62 (19.4%) | 3 of 189 (1.6%) |
| Three with no loose piece sent | 277 | 85.9% | 88.2% | 58.0% | 23 of 100 (23.0%) | 5 of 138 (3.6%) |
| **All six** | **557** | **87.8%** | **91.2%** | 66.9% | **35 of 162 (21.6%)** | 8 of 327 (2.4%) |
| Criterion | | 80% in each group | 90%, and 85% in each group | exceeded by two standard errors in each group | at most 15% | at most 15% |

- **Control:** one answer for all decided pieces would be right for 66.9%. The colors do better in both groups, by more than two standard errors.
- **Pieces present although none was sent:** in the lists without loose pieces, 138 of the 238 decided pieces are present. They hung on the main sheet in the first calculation and came loose in the second, because of the errors of the chart.
- **Cause of the wrong answers (examined after the result, without a criterion):** of the 35 pieces wrongly called present, 26 had been sent in part (5 to 50% of their squares) and 9 not at all. 27 of the 35 have fewer than 50 squares.
- **Failed checks:** the 15% for absent pieces called present. The check planned for FEND, agreement with the running numbers, was met in four of the six made lists, where five were required, and could not have confirmed an answer.
- **Could not see:** the pieces that lie against the main sheet and those under 20 squares. All made charts have the shape of FEND's chart, so the six lists are not independent. The added errors are normal; 14 frames near the end of FEND's chart, over 20 levels off, were not imitated. The colors had been right for 90.6% of the pieces on the easier lists of the first attempt; this was known before the criteria were set and is not counted as a result.
- **Raw results:** `CHECKS.txt`, `noise.txt`, `practice.txt`, `lists.txt`, `gate.txt` and `wrong.txt` in the same folder

### Which loose pieces are in FEND's second list?
This cannot be decided from the running numbers of the squares. On three lists made for the test, the method was right for 205 of 274 pieces of 20 squares or more (74.8%), and 80% was required. It was therefore not applied to FEND, and no piece is named.

**Question:** Remesh drops 248 loose pieces from the five boxes that [[fend|FEND]] completes. Which of them are in FEND's list? A piece that is present moves the number of every later square up by its own size.

- **Date:** December 26, 2026. **Status:** stopped at the test on made lists, with criteria written first. The answer for FEND is open.
- **Inputs:** chart 3 of FEND; Remesh in Blender 2.79b at eight halvings, with the option "Remove Disconnected Pieces" on and off. Of FEND's second list only the published share of squares that can be paired (41.7%) was used.
- **Method:** a chart and its list, with some of the loose pieces, were sent through a video made by this project. The chart was read back and put through Remesh again. The sent squares were paired with this second calculation, but only at places more than 2.2 levels from every piece. Each piece was then decided by least squares from the surplus in the numbers, with a price for every correction.
- **Run:** the commands in `analysis/fend-pieces/commands.txt`

| Made list | Pieces of 20 squares or more | Right from the numbers | One answer for all pieces |
| --- | --- | --- | --- |
| A1, half of the pieces sent | 87 | 82.8% | 62.1% |
| A2, the same | 95 | 62.1% | 69.5% |
| A3, the same | 92 | 80.4% | 71.7% |
| **A1 to A3 together** | **274** | **74.8%** (criterion 80%) | 67.9% |
| B1, no loose piece sent | 84 | 85.7% | 67.9% |
| B2, the same | 75 | 76.0% | 54.7% |

- **Control:** with the true chart in place of the one read back, 92 of 95 pieces are right (96.8%). The errors of chart 3 therefore cause the failure, and not the program.
- **Cause:** within 2.2 levels of a piece, the number of ordinary squares varies about 25 times as strongly (as a variance) as elsewhere. This hides the size of the piece.
- **Size of the pieces:** on average 63 pieces in each of A1 to A3 are larger than the usual miss between two sure squares, where at least 40 were required. This criterion was met.
- **Different pieces come loose:** in B1 and B2, Remesh had dropped every loose piece from the first list. Of the pieces that the second calculation drops, 27 of 84 and 34 of 75 were nevertheless in that list. The errors of a video are thus enough to change which pieces come loose, as [[test-log-colours#why-has-fend-more-squares-than-the-calculated-list|the entry on the number of squares]] assumed. They changed the number of squares in the five boxes by −1.48 to +0.29%, whereas FEND's calculated list is 3.6% short.
- **Failed checks:** the 80% above. A second rate of drift near the pieces and a lower weight for large jumps were tried on a practice list and did not help.
- **Could not see:** the made lists are easier than FEND. Two uses of one point of chart 3 differ by 2.0 to 2.1 levels in blue there, and by 3.35 in FEND. The colors alone were right for 241 of 266 pieces in A1 to A3 (90.6%), but they were planned only as a second check and had no criterion of their own. [[test-log-colours#can-the-colors-alone-show-which-loose-pieces-are-in-fends-second-list|A later test with its own criteria]] found them not reliable enough on lists as inexact as FEND.
- **Raw results:** `CHECKS.txt`, `planted.txt`, `planted-b.txt`, `gate.txt` and `counts.txt` in the same folder

### Why has FEND more squares than the calculated list?
The difference probably arises because Blender's Remesh dropped slightly different loose pieces. With no piece dropped, the calculated list comes within 0.54% of [[fend|FEND]]'s number of squares. Both lists break off at the same place.

**Question:** the second list of FEND, calculated from its chart 3 with Remesh, is about 4% short of the squares that were sent. Where are the others?

- **Date:** December 24, 2026. **Status:** run once. The cause was looked for after the shortfall was known; no criterion was set.
- **Inputs:** the 303,929 squares read from FEND's videos (303,930 in the [[fend#the-first-two-frames|corrected list]], with the same result); chart 3, put through Remesh in Blender 2.79b at eight halvings ([[test-log-colours#which-versions-of-blender-can-stand-for-one-another|why that version may be used]]).
- **Method:** Remesh has an option, "Remove Disconnected Pieces", which drops small loose parts. The list was made with it and without it, and compared in the five boxes that FEND holds complete.
- **Run:** the scripts in `analysis/fend-page/walk/`
- **Result:** 288,637 squares with the option, 297,860 without it, about 299,500 in FEND. The option adds 9,223 squares in 248 pieces.
- **Against this:** only 58% of these squares have a square of FEND near them, against 80% of the others. FEND also has holes. The option was therefore probably on, and the video's errors in chart 3 decide which pieces fall off.
- **Stopping place:** in the sixth box, where FEND ends, the calculation has 4,284 squares up to the last one that could be paired, and FEND 4,290 (corrected list of December 25, 2026, both counted with the same cut of the cube).
- **Rival:** other settings of Remesh could change the number of squares. They were not varied here.
- **Raw results:** `pieces.txt` and `stop.txt` in the same folder

### Six tests of shapes and pixel orders with present inputs
Older tests rested on inputs or methods that were replaced later. Run again, none reverses its answer. DUAL is not symmetrical as a whole, and SLIM's surface is not built in layers.

**Question:** do the answers on dithering, pixel orders, differences between videos, layers, symmetry and free 3D models hold with present knowledge?

- **Date:** December 24, 2026. **Status:** run once, after known results of the old runs had been repeated. DUAL's symmetry was checked with a program written apart.
- **Inputs:** DUAL as 197,120 triangles and as a closed solid; LOCUS and STEM averaged over their copies; the faces of CULLET and POINT; SLIM's recovered surface; the videos without a known width.
- **Method:** the older scripts with new inputs. Criteria were written first; tests added after looking are dated in `CHECKS.txt`.
- **Run:** `run.sh` in `analysis/rerun-shapes/`, not run in one go

| Test | Result | Controls |
| --- | --- | --- |
| DUAL dithered between layers | No. 0.002% of corners are loose, 0.084% lie inside the solid | With 3% of the triangles moved by one layer: 0.912% |
| Other pixel orders, 29 series | No new picture | Without repeats the right order passes in 0 to 10 of 12, rising with size. With repeats, bent orders are hardly ever seen |
| One video minus another | Only the known relatives LOCK and RELOCK, BRINE and BRILL, BRILL 49999 and BRILL | 10% of another picture is seen in 8 of 12 at 25 × 25, and in all cases tried at larger sizes |
| Layers like DUAL's | None in CULLET, POINT, SLIM, STEM, BREADTH or DIAGONAL | DUAL's solid, brought to the state of each shape, passes, except as LOCUS |
| DUAL's symmetry | None. Best overlap with a mirror image 0.48; 178 other models have a middle of 0.94 | One half mirrored: 0.99. With a quarter of one side cut away: 0.71 |
| Free 3D models, by overlap | None of 4,183 for DUAL (0.514), CULLET (0.589) or POINT (0.369) | Known models come first and over 0.70 in 11 of 12 |
| Free 3D models, by gap score: the typical distance between two shapes laid on each other, as a share of their size | None of 1,958 for LOCUS, STEM, CULLET, DIAGONAL, POINT or BREADTH. The nearest are at 0.069 to 0.103. The mark was under 0.07 and 0.02 ahead of the second. Only one, for CULLET, is under 0.07, at 0.069, with the second at 0.073 | Noisy copies of each shape: 0.033 to 0.061. Known models come first in 11 or 12 of 12 |

- **DUAL's symmetry, checked apart:** `lead_mirror.py` measures the distance between the surface and its mirror image. The best plane misses by 6.0% of the radius, a plane in any direction by 14%, and half of DUAL with its own mirror image by 0.0%. The criterion was 2%.
- **Corrects:** [[slim|SLIM]] had been compared with this project's own shapes, which one script read wrongly (`collect.py` in `analysis/slim-model/`; its rows on them are wrong). Read rightly, the best overlap is 0.419, and the answer stands.
- **Failed on the way:** the first mark for differences read as lists was badly set. 161 of 8,862 combinations passed it, as many as by chance; two added checks left none. 27 to 41% of ordinary models pass the test for layers, so a pass would have meant little.
- **Could not see:** layers in LOCUS; bent orders in videos of under about 1,000 pixels; by overlap, a source of LOCUS, STEM, BREADTH or DIAGONAL; a source that was cut, joined or strongly changed; a mirror tool used before Blender's Remesh.
- **Correction, December 25, 2026, layout:** BROTHER, and very likely CLEAN, leaned in the set used here. Repeated with [[test-log-pictures#were-pictures-laid-out-wrongly-in-the-set-that-many-tests-used-and-which-answers-change|the corrected layout]], the answer is the same.
- **Raw results:** the `.txt` and `.tsv` files in `analysis/rerun-shapes/`

### What are the colors in MOTH, FEND, DUAL, LOCUS, BREADTH and GOLDEN? <span id="what-are-the-colours-in-moth-fend-dual-locus-breadth-and-golden"></span>

Six series change color smoothly instead of drawing an ordinary picture. This entry gathers the tests of what each one is. MOTH is a color chart, FEND's beginning was called the key to the rest ([[fend|since corrected]]: the rest is very probably calculated from it), DUAL is an object, LOCUS one piece eight times, and BREADTH a set of rings. GOLDEN holds a line of text.

**Question:** are the smooth colors in these series maps, objects, sound or text?

- **Date:** December 23, 2026. **Status:** Repeated. All were run twice from the saved files.
- **Inputs:** the lists in the table below, saved in `analysis/inputs/`.
- **Run:** `sh analysis/ramps/run.sh` runs everything, in about 10 minutes. Add `quick` to skip the slow word test. That file has the exact command for each test. The fonts for the tests of GOLDEN are downloaded by `tools/get_fonts.py`.
- **Raw results:** `analysis/ramps/results/`, one file per test

| Series | Input list | What was compared | Result |
| --- | --- | --- | --- |
| [[moth|MOTH]] | `ramps-moth` | One formula against 52 videos | Fits to 1.2 to 2.0 levels on average. [[test-log-colours#does-every-frame-of-moth-follow-the-formula|Later run on every frame]] |
| [[fend|FEND]] | `ramps-fend` | The shape at the start against the rest, and 200 shuffles | 0.96, best shuffle 0.015 |
| [[dual|DUAL]], order | `ramps-tree-order` | 48 possible orders, on four series | One order clearly wins |
| DUAL, colors | `ramps-colour-match` | 622 pictures, 48 ways each | No match |
| [[locus|LOCUS]] | `ramps-locus` | Piece 1 against the other seven | The same piece, to 1.5 levels |
| [[breadth|BREADTH]] | `ramps-breadth` | Delays, frequencies and turn lengths | Rings, not sound |
| [[golden|GOLDEN]] | `ramps-golden-text` | 1,187 other phrases and 29,969 other words | "THERE IS ALWAYS MORE" fits near the top |

**Could not see:** BREADTH 1. MOTH 52 to 54 [[test-log-colours#do-the-last-three-moth-videos-follow-the-formula|were checked later]]. LOCUS was read at every second frame; [[test-log-colours#do-locus-and-slim-list-their-points-in-the-same-order-as-stem|six frames have since been found to be the corners of one small square]]. The color match covers only pictures we hold. GOLDEN's word gaps were placed by someone who knew the suggested reading.

::evidence analysis/ramps/run.sh | every command
::evidence analysis/ramps/notes.txt | the working notes

### What order are the points of the 3D shapes posted in?

The points of a shape can be sent in any order, and the order can show what made them. DUAL, LOCUS and most of FEND are sent box by box, as if a cube were halved again and again. That points to one tool, with Blender as a candidate.

**Question:** which shapes are sorted, how, and does that say what made them?

- **Date:** December 23, 2026. **Status:** Four of the twelve scripts were run twice, with the same numbers. DUAL and FEND were checked again with a separate script.
- **Inputs:** the raw colors of [[dual|DUAL]], [[locus|LOCUS]], [[fend|FEND]], [[breadth|BREADTH]], [[diagonal|DIAGONAL]], [[jalvinsach|JALVINSACH]], [[root|ROOT]], [[slim|SLIM]], [[moth|MOTH]], [[point|POINT]], [[stem|STEM]], [[lock|LOCK]], and the panels of [[golden|GOLDEN]] and [[harvest|HARVEST]]. Also 181 other color files. No input list was made.
- **Method:** the list of orders and the criteria were written first. The score is the share of random pairs of points the wrong way around. An order counts under 0.10, and at half the next best kind or less.
- **Run:** `sh analysis/point-order/run.sh`
- **Result:** DUAL, LOCUS and FEND's last 90% are in halving order, in a cube split at its middle: 0.026, 0.033 and 0.010. Splitting at the middle point of the points gives 0.13 to 0.30. MOTH is row by row. No other shape had a known order at that time. [[stem|STEM]]'s discs and [[cullet|CULLET]] have since been found to follow Blender's subdivision, which was not among the orders tried. In LOCUS the cube is 32 grid cells to a side, and points on the cutting planes come last, in the order of Tao Ju's dual contouring code. Blender's Remesh contains that code.
- **Against Blender:** its code writes the corners of a mesh in plain box order. Only the faces are listed with the last points on the cuts. LOCUS's cube is 1.16 times its size, not Blender's usual 1.11.
- **Second check:** `lead_check.py` gives 0.026 for DUAL and 0.010 for FEND. Moving the cube by 15 levels gives 0.057 and 0.060 at best.
- **Changed after looking:** the cube, the tail and the walls were tested because the data suggested them. The k-d test had a fault, now fixed.
- **Failed checks:** the strict mark for "middle of the box" was narrowly missed. Giving points to whole faces failed. The walls model works only for LOCUS.
- **Could not see:** boxes under about 4 levels in DUAL and FEND, or which program was used. PoissonRecon's own order was not checked.
- **Raw results:** `CHECKS.txt` and `results/` in `analysis/point-order/`

### Are the other 3D shapes built in layers, like DUAL?

DUAL is built in layers. This test looked for layers in the other shapes. Only FEND, a flat picture whose brightness serves as height, passes. DUAL itself does not meet the criterion on its raw colors, so the test is a strict one.

> **Done again on the raw colors,** December 23, 2026, run twice with the same numbers. The entry below used a copy whose contrast had been stretched, and is kept as a record.
>
> **Result now:** only FEND passes, as before. DUAL itself gives 0.45, 0.41 and 0.36, and needed 0.50. It passed before only because its depth was stretched. The other shapes were always measured on raw colors. Raw results: `layered.txt`
>
> **Run:** `sh analysis/dual-raw/run.sh`, with `analysis/dual-layers/dual-raw-769x769.png`

- **Date:** December 23, 2026. **Status:** Run twice.
- **Inputs:** the colors of [[locus|LOCUS]] (one piece), [[fend|FEND]], [[breadth|BREADTH]], [[jalvinsach|JALVINSACH]], [[diagonal|DIAGONAL]], [[root|ROOT]] and the panels of [[golden|GOLDEN]] and [[harvest|HARVEST]], and the stacked frames of [[hull|HULL]].
- **Method:** the criterion was written first. Measure which way small patches of surface face. Layered means that sheets and walls make up half or more along one axis, 0.20 ahead of the other two.
- **Run:** `layered.py`, `views.py OUTDIR`, `after.py OUTDIR` and `after2.py OUTDIR`, in `analysis/shape-views/`
- **Result:** only FEND passes, with 0.86 to 0.90 along blue. It is a flat picture with brightness as depth. BREADTH, HULL, DIAGONAL, JALVINSACH, two GOLDEN panels and three HARVEST panels do not. LOCUS, ROOT and the other panels cannot be told.
- **Could not see:** layers in a rough shape. What a shape looks like is a judgment by eye.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/shape-views/`

### Which versions of Blender can stand for one another?

The 3D shapes were tested in Blender 2.79b and 4.2.23, which are both later than the videos. This entry collects what was compared to show that a later version makes the same list. It also tests which version's cube [[stem|STEM]]'s half cube follows.

**Question:** for each tool, in which versions is the list of faces the same, and is STEM's half cube that of an older or a newer version?

- **Date:** December 23, 2026. **Status:** Run once. The comparisons are by reading the source, except where the table says "run".
- **Inputs:** the public source of 2.76b, 2.77, 2.77a, 2.78c and 2.79b, and STEM's squares 25,727 to 25,918, averaged over three rounds.
- **Method:** criteria were written first. The function that writes the small faces was compared after the locks, the table of edges and the layout were removed. Then all six halves of both cubes, subdivided three times, were laid on STEM's squares with one turn, one shift and one scale.
- **Run:** `python3 analysis/blender-versions/subdivision.py FOLDER`, where FOLDER holds the files that `analysis/breadth-steps/versions.py` fetches, and `python3 -B analysis/blender-versions/stem_cube.py`
- **Result, subdivision:** the function is the same in all five versions. In the file that calculates the places, 4 of 1,316 lines differ, all on the display.
- **Result, STEM's half cube:** the best half of the cube of 2.78 and later misses by 1.26 times the noise. The best half of the cube of 2.74 to 2.77a misses by 2.20 times the noise.
- **Known before:** the half cube had been proposed with the list of 2.78, so its good fit is no new evidence. Only the poor fit of the older cube is.
- **Could not see:** a run of 2.77a or 2.78, extrusion in 2.78 against the later versions, and which program version was in use when a saved cube was opened.
- **Raw results:** `CHECKS.txt`, `subdivision.txt` and `stem_cube.txt` in `analysis/blender-versions/`

| Part of Blender | What was compared | Result | Used for |
| --- | --- | --- | --- |
| Subdivision Surface, order of the small faces | 2.76b, 2.77, 2.77a, 2.78c and 2.79b | [The same in all five](/wiki/file/analysis/blender-versions/subdivision.txt). 4.2.23 differs, in the source and when run | CULLET, STEM, BREADTH |
| New cube, order of its six faces | 2.69 to 4.2 | The same from 2.78 on. 2.74 to 2.77a have [another order](/wiki/file/analysis/breadth-steps/versions.txt), and 2.73 and earlier a third | CULLET, STEM, BREADTH |
| Remesh | 2.78, 2.79b and 4.2.23 | [The same file](/wiki/file/analysis/remesh-order/source.txt) in 2.78 and 2.79b. In 4.2.23 the parts that set the order are the same. [2.77a](/wiki/file/analysis/blender-versions/remesh_unsubdivide.txt) has the same file too | FEND, LOCUS, DUAL, one disc of STEM |
| Solidify | 2.77a, 2.78c and 2.79b read; 2.79b and 4.2.23 run | 2.78c and 2.79b have the same order. 2.77a starts the second copy of a face at another corner. 4.2.23 lists the rim of an [open surface](/wiki/file/analysis/dual-faces/oldnew.txt) differently | STEM, BREADTH |
| Extrusion of faces | 2.78 read, 4.2.23 run | Both order the sides by memory address. The two were not compared line by line | CULLET, STEM |
| Un-Subdivide | 2.77a, 2.78c and 2.79b read; 2.79b and 4.2.23 run | In the runs, the numbers of triangles agree to within one, but [at most 0.6% stand at the same place](/wiki/file/analysis/dual-faces/oldnew.txt). The source of 2.77a, 2.78c and 2.79b [differs only in the names of number types](/wiki/file/analysis/blender-versions/remesh_unsubdivide.txt) and of helper functions, which were not read | DUAL |

### Does Blender's Remesh give the order of DUAL, LOCUS and FEND?

Blender's Remesh tool also builds shapes box by box. This test wrote a copy of its method and compared the order. The corners it produces do not fit, but points placed on its faces do. The next entry repeats this with Blender itself.

**Question:** which of Blender's output orders, if any, matches the three shapes?

- **Date:** December 23, 2026. **Status:** Not settled. Run once, with this project's copy of the method. Blender itself was not run, because its site refuses automated downloads.
- **Inputs:** the source code of Blender 2.79b, read only. Three test shapes made here. The raw colors of [[dual|DUAL]], [[locus|LOCUS]] and [[fend|FEND]].
- **Method:** the criteria were written first. The code that decides the order was written again in Python, and each output order was scored: under 5% of pairs wrong in box order, and the points on the cuts last, in the right order.
- **Run:** `sh analysis/blender-remesh/run.sh`
- **Result:** corners come out box by box, but with no points left for the end. Points taken face by face have the right ending, and pass both marks when the cube is halved seven times. LOCUS scores 0.015 in that order, against 0.041 for plain boxes. It also repeats at about 128 boxes to a side, which is seven halvings.
- **Against it:** "five halvings, walls last" fits LOCUS better still, at 0.009. So the number of halvings is not settled.
- **Changed after looking:** seven halvings was planned for one test shape only. LOCUS was tried at other depths after the first results. The search for repeats had no mark.
- **Failed checks:** at five and six halvings, no planned order passed. The test for order inside LOCUS's small cubes could not decide. DUAL and FEND did not meet the criterion for face order.
- **Could not see:** what Blender itself writes, or face order in DUAL and FEND, where the video's blur hides it. LOCUS's clumps and the size of its cube are not explained.
- **Raw results:** `CHECKS.txt` and `results/` in `analysis/blender-remesh/`

### Does the real Blender give the order of DUAL, LOCUS and FEND?

The test above used a copy of Blender's method; this one used Blender. The two agree, and points placed on the faces come in the right order for all three shapes. The clumps in LOCUS are still not explained, and another program with the same method would give the same order.

**Question:** does Blender itself list points as this project's copy of its method said, and does that explain LOCUS?

- **Date:** December 23, 2026. **Status:** Run once. The order is settled for Blender 4.2.23. Who or what made the shapes is not.
- **Inputs:** Blender 4.2.23 from PyPI, where the Blender Foundation publishes it. The three test shapes of the entry above, as meshes, and a fourth one like coral. The raw colors of [[locus|LOCUS]].
- **Method:** the criteria were written first. Remesh was run in three modes at five, six and seven halvings. Seventeen kinds of output, and the 2016 file rules, were scored as before. Then LOCUS was compared with 27 ways of using Remesh, on five marks.
- **Run:** `python3.11 -m venv WORK/env`, `WORK/env/bin/pip install --no-cache-dir --only-binary :all: bpy==4.2.23`, then `sh analysis/blender-real/run.sh WORK`. `run.sh` was put together afterward and has not been run from start to end.
- **Result:** given the same inside and outside, that copy and Blender agree on the place of all 521,742 corners and 521,748 faces. With seven halvings, points taken face by face pass both marks in all three shapes: face centers, STL files, hair, and particles with "Random" off. Corners never do. The code that sets the order is the same in the Blender of 2016.
- **LOCUS:** nothing met all five marks in all three shapes. The nearest was Remesh twice, first into blocks and then finer, with four.
- **Against it:** that double Remesh leaves too few points away from the middle of the small boxes: 0.08 to 0.28, where LOCUS has 0.41. LOCUS also has 55 points a box, against about 16 face centers.
- **Changed after looking:** the comparison using Blender's own inside and outside, the check on the double Remesh, and a mended control.
- **Failed checks:** the first comparison missed its 100% mark, because the rays used here and Blender disagreed about up to four corners or faces in two shapes. The first control for "the same small object in every box" failed.
- **Could not see:** the Blender of 2016 itself, or any difference between Blender and another program with the same method.
- **Raw results:** `CHECKS.txt` and `results/` in `analysis/blender-real/`

### Are DUAL and FEND lists of faces from Blender?

FEND draws one shape twice, first as a small chart and then as a long list of points. The list is what the 3D program Blender makes when its Remesh tool is given the chart; DUAL is also a list of faces, and [[test-log-colours#which-tool-made-duals-list-of-triangles|a later test]] found its likely tools.

**Question:** are [[dual|DUAL]] and [[fend|FEND]] lists of mesh faces, and does the Blender of 2016 and 2017 fit them better than version 4.2.23?

- **Date:** December 23, 2026. **Status:** Very likely for FEND. For DUAL, proven that it lists triangles, and open which tool made them. FEND's numbers were confirmed by a second program without Blender.
- **Inputs:** the videos of DUAL and FEND (VP8), decoded again. Blender 2.79b from the Blender Foundation's snap package, and 4.2.23 from PyPI, both run.
- **Method:** criteria were written first and every change was dated. FEND's third chart was given to Remesh as a mesh of 100 × 100 points, and the faces were compared with FEND's groups of three frames by number, order and corners. For DUAL, neighboring groups were compared in brightness, and 43 chains of Blender tools were run.
- **Run:** `sh analysis/dual-faces/run.sh WORK OLD BPY PYTHON CAGES LUTS`. The file was put together afterward and has not been run from start to end.
- **Result, FEND:** each frame is one point, and three frames are three corners of a square. At depth 8 and scale 0.9 the five boxes that FEND completes hold 21,043, 98,262, 45,721, 82,506 and 41,550 faces; FEND has 20,764, 102,252, 46,247, 88,491 and 41,783. In list order, 41.7% of the groups fall on calculated faces, against 1.3 to 2.1% for a mirrored, turned or reversed chart. The corners are 2 3 1, as in the charts.
- **Result, DUAL:** three points of two frames each form a triangle. Faces of four corners are sent as 1 2 3, 3 4 1, with many three-cornered faces between.
- **Result, versions:** both give the same Remesh list, so neither series shows the version. The order of [[cullet|CULLET]] and [[stem|STEM]], known before from source code, was confirmed by running 2.79b; 4.2.23 does not give it.
- **Controls:** FEND's calculated list, sent through a video made by this project, reached 52.5%, and the corners put in were recovered. Loose points sent in the same way showed no pairs.
- **Second check, FEND:** Remesh makes one square wherever a surface crosses a line of its grid. `lead_cross.py` counts these crossings for chart 3 by plain geometry. With eight halvings the five boxes hold 303,496 crossings, and FEND 299,470 groups there. Seven or nine halvings give a quarter or four times as many. In 550 smaller boxes the likeness is 0.973, but points spread evenly over the same surface give 0.961, so the total is the stronger evidence.
- **Changed after looking:** the idea that chart 3 is the input, and the brightness test for DUAL. A first test of DUAL's shared edges was withdrawn, because the video's loss of color caused its result.
- **Failed checks:** FEND has 4.7% more groups than calculated faces; the criterion was 3%. The lead over a simpler box order was 0.124, and the criterion was 0.15. For DUAL, Remesh followed by Un-Subdivide was the nearest chain, but reached 0.62 to 0.69 on numbers kept aside; the criterion was 0.9.
- **Could not see:** which step picks corners 2 3 1, DUAL's starting mesh, or a difference between Blender and a program with the same code.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/dual-faces/`

::image analysis/fend-page/v2/fend-remesh.png | Left: FEND's third chart. Middle: the first 289,739 faces that Blender 2.79b makes from it, calculated by this project. Right: the rest of FEND as sent. Colors, added by this project, show the place in the list. Below: the number in each of the five boxes that FEND completes | 3D: models/fend-order@0,0,1.8
- **Added December 25, 2026:** in the MP4 files of 2023, pairs of neighbors that share two corners exactly in the order 1 2 3, 3 4 1 number 9,532 of 63,313, and the next of the 18 possible ways 564. With the groups begun one or two points late they number 217 and 118. Loose points sent through a video give 30 against 43, and a list of four-cornered faces only gives 5,320 against 22. Triangles whose corners lie on one line are left out, because a video can create them. DUAL is therefore a list of triangles. The pairs begin equally often at even and odd places (4,764 and 4,768), so three-cornered faces are mixed in. mnat published such a count on the same day (3,959 against 22).
- **Run of the addition:** `colours.py`, `joins.py` and `loose.py` in `analysis/dual-page/`
- **Run again, December 25, 2026, FEND:** with the [[fend#the-first-two-frames|corrected list]] of 303,930 squares, the number (4.7% apart), the order (41.7%), the rivals (1.3 to 2.1%) and the corners are the same. Results: `runs.txt` in `analysis/fend-page/v2/`

### Are BREADTH's and POINT's colors lists of faces from Blender? <span id="are-breadths-and-points-colours-lists-of-faces-from-blender"></span>

Two shapes made of colors were compared with the lists of faces that Blender writes. BREADTH is such a list, made by turning thousands of short edges about one axis; POINT matches none that was tried.

**Question:** are the colors of [[breadth|BREADTH]] and [[point|POINT]] the corners of a 3D shape's faces, in Blender's order?

- **Date:** December 23, 2026. **Status:** BREADTH settled for 83.6% of its frames, with a second program, and very likely for the rest. POINT: nothing found.
- **Inputs:** the raw colors of BREADTH 0 and 1, [[cullet|CULLET]] and [[stem|STEM]]. The community's flat picture of POINT. Blender 2.79b and 4.2.23, both run.
- **Method:** criteria were written first and added to after each look. Equal colors were counted by place in the 90-frame pattern, which gave the six entries of a face. Each band of 16 faces was turned back to one edge. The axis was fitted on 60,000 frames of BREADTH 1 and tested on BREADTH 0. POINT was laid on 21,486 lists from 331 shapes, with one turn, one shift and one scale.
- **Run:** `sh analysis/breadth-point/run.sh WORK OLD NEW_PYTHON PYTHON`. The file was put together afterward and has not been run from start to end.
- **Result, BREADTH:** six entries a face, 1 2 3 3 4 1. Sixteen faces are one edge turned about blue in 16 steps. This explains 99.2% of the spread (variance) of the positions, with a miss of 1.26 times the noise. Blender's Screw modifier gives the same axis, steps, corners and order at its default settings, in both versions.
- **Second check:** `lead_turn.py` fits any rule of 12 numbers between a corner and the same corner one face later. It finds a turn of 22.45 degrees about blue, which holds for 95% of the half not used. Two, three and four faces give 44.97, 67.47 and 89.99 degrees.
- **Result, first 16.4%:** the same order, with each color holding the x, y or z of its corner. This would explain the three discs, which lie where two colors are equal. **Correction:** [[test-log-colours#by-which-rule-are-the-colours-at-the-start-of-breadth-mixed|a later test]] found another rule: the hue of each color was replaced.
- **Result, POINT:** the best list explains 30.7%, and 35.8% with POINT backward. No list has 5,804 entries.
- **Controls:** 15 or 17 steps explain 73.8% and 71.0%, another axis 25.1% at most, shuffled faces 35.0%. The same program found STEM's disc (98.7%) and CULLET's cube (93.9%), and did not take either video for turned edges.
- **Changed after looking:** the turned edges were proposed after 75 bands of BREADTH 1 had been printed. BREADTH 0 was split where its clean part begins. The mixing of colors was proposed after one band had been read by eye.
- **Failed checks:** neighboring rings share no edge. Two marks for the mixed part were missed (78.6% where 80% was asked; a mixed list made here scored up to 0.17 higher). 39% of the edges are twisted about the axis, where 50% was asked. Two controls for the mixed part tested nothing.
- **Could not see:** the mesh that was turned, why the colors are mixed at the start, the Blender version, or faces in POINT smaller than its steps.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/breadth-point/`

### Do LOCUS and SLIM list their points in the same order as STEM?

**Later result, December 24, 2026:** the threes are [[test-log-colours#are-slims-points-the-corners-of-one-joined-surface|corners of squares]]. Part of the noise is a tint that comes and goes with the wave of 342.5 frames. The four clumps belong to the cloud of colors, not to the surface.

STEM sends small squares, in rows of 16. This test looked for the same in two other videos. LOCUS also sends small squares, but not in rows of 16. SLIM sends its points in threes, and its order does not help to remove its noise.

**Question:** do six frames of [[locus|LOCUS]] hold one color or a small face, does [[slim|SLIM]] have a period, and can that period reduce SLIM's noise?

- **Date:** December 23, 2026. **Status:** Settled that LOCUS holds small squares and that SLIM goes in threes. LOCUS was confirmed by a second program.
- **Inputs:** the raw colors of LOCUS 0 to 15, SLIM 0 to 3, [[stem|STEM]] and [[breadth|BREADTH]]; the sixteen LOCUS videos (VP8).
- **Method:** the criteria were written first. LOCUS's eight copies were turned back onto the first. A difference between two frames of a group counted only if separate copies agreed on it, and only at right angles to the plane in which a late encoder can move a color. SLIM was compared with itself at every distance up to half its length.
- **Run:** the scripts in `analysis/slim-order/`, `locus.py` first. Each file's first lines give its command.
- **Result, LOCUS:** a group of six is a square listed as corners 1 2 3 3 4 1. Pairs 3-4 and 1-6 agree to 0.0016 and 0.0037 square levels; every other pair differs by at least 0.043. The sides average 1.01 levels. The four mirrored copies list the corners the other way around. No rows of 16.
- **Result, SLIM:** points come in threes. Averaging by this order raises the miss against SLIM 3 from 19.5 to 28.4 levels, so the noise cannot be reduced in this way. The averaged shape has four clumps, or three with more smoothing.
- **Result, all of SLIM:** brightness rises and falls every 342.5 frames, by 2 to 5 levels, in all four videos.
- **Second check:** `lead_check.py` multiplies the differences of copy 1 with those of the seven others. Between places 2 and 5 the product is +0.32 for copies of the same hand and −0.34 for mirrored ones, which a held color cannot give. Places 3 and 4 give 0.02. Places 1 and 6 give 0.21 to 0.25, less than half of 1 and 4 (0.48 to 0.68), so the difference does not grow with time. This simpler program does not remove the effect of late arrival.
- **Controls:** a held color encoded by this project gave at most 0.0025. Squares put in by this project were recovered to within 3%. BREADTH's period was found under SLIM's noise.
- **Changed after looking:** the exchange of corners in the mirrored copies was proposed after a negative value was seen, and written down before it was tested. The rule for threes was fixed on SLIM 1 and 2 and tested on SLIM 0 and 3.
- **Failed checks:** LOCUS failed the strict pattern before the exchange. The search over distances did not find STEM's groups. BREADTH as six-point groups gave 13 of 15 repeats, and the criterion was 15.
- **Could not see:** whether LOCUS's repeated corner was in the original list or was added before the bright dots and the black frames, or what SLIM's clumps represent.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/slim-order/`

### Which tool's order do DIAGONAL's and SLIM's triangles follow?

**Later result, December 24, 2026:** SLIM's list [[test-log-colours#are-slims-points-the-corners-of-one-joined-surface|is in the order of Blender's Remesh]]. This test looked for an order in the colors, which are not the positions of its surface. DIAGONAL's list [[test-log-colours#do-diagonals-triangles-join-or-are-they-corners-of-squares-as-in-slim|has two passes]] of about 2,613 and 12,087 triangles. The search for a second pass had looked only for faces with four corners, whose second pass begins at half of the list.

The order of a list of triangles can show which tool wrote it. DIAGONAL's list was compared with the orders of common tools. None was identified, and several were excluded.

**Question:** in what order are the triangles of [[diagonal|DIAGONAL]] and [[slim|SLIM]] listed?

- **Date:** December 23, 2026. **Status:** Not settled. Exclusions for DIAGONAL: each check was run on a known list after video. Run once.
- **Inputs:** the video of DIAGONAL, decoded again. The raw colors of SLIM, [[breadth|BREADTH]], [[stem|STEM]], [[locus|LOCUS]] and [[cullet|CULLET]]. Lists of up to 14,700 triangles made by this project, partly in Blender 4.2.23, and sent through VP8 at DIAGONAL's bit rate.
- **Method:** criteria were written first and added to after each result. For every distance in the list, one free rule of 12 numbers was fitted between a triangle and the later one, on half of the pairs, and tested on the other half. Grid rows, halving order in any turn, split faces and regular blocks were tested separately.
- **Run:** `sh analysis/diagonal-order/run.sh WORK BLENDER_PYTHON PYTHON`. The file was put together afterward and has not been run from start to end.
- **Result, copies:** beyond 200 places no rule fits more than 3.9% of DIAGONAL's triangles. A mirrored test body gave 80%, and a turned one its true angle to 0.1 degrees.
- **Result, orders:** halving order, as in Blender's Remesh, puts 42.0% of DIAGONAL's pairs the wrong way around, as many as in shuffled lists. A Remesh list gave 9.2%. Rows of a grid explain 4.6% of the order, against 98.4% in a marching-cubes list. Neither split four-cornered faces nor blocks of 4 or 16 were found.
- **Result, SLIM:** no copy, row or block was found. SLIM 0, placed behind the matching part of SLIM 3, was found at the right distance.
- **Correction, December 24, 2026:** the search inside a video stopped at 10,801 frames. SLIM's pattern returns after 14,130, [[test-log-colours#do-the-four-slim-videos-send-one-list-again-and-again|as a later test found]].
- **Likeness:** of twelve kinds of list, DIAGONAL is nearest to a Remesh list triangulated by Blender, which sends one triangle of each face at a time. The other checks refuse Remesh, so this names no tool.
- **Also found:** the video itself makes two corners alike in 56 to 77% of the test triangles. DIAGONAL has 59%.
- **Controls:** 40 shuffled lists for each search over distances. The naming of kinds was right for 20 of 24 test lists.
- **Changed after looking:** the Remesh list was made again, because Blender's Triangulate puts the second triangle of every face in the second half of the list. The lags were extended, STEM's tolerance was reduced, and the checks for cut lists and blocks were added.
- **Failed checks:** grid lines did not survive the video. LOCUS's mirrored copy fitted 91% but did not meet the criterion for a peak. No kind of list was twice as near as the next in the table of shared corners.
- **Could not see:** irregular lists, such as joined, cut or decimated meshes, or lists sorted for a graphics card. For SLIM, any order other than copies, rows and blocks.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/diagonal-order/`

::image analysis/diagonal-order/diagonal-order.png | Share of triangles that one fixed rule, or no change, carries onto the triangle a given number of places later. Above and middle: two test bodies made by this project, after the same video compression. The mirrored half and the turned outline stand out. Below: DIAGONAL, where only the next few triangles are near. Drawn by this project

### Are DUAL and LOCUS meshes from Unreal's starter content?

The creator used files from the Unreal game engine, so this test compared DUAL and LOCUS with 3D models supplied with it, and then with models from public projects. None matched.

- **Date:** December 23, 2026. **Status:** Repeatable. The wider run on 1,958 models was run once.
- **Inputs:** 272 starter files, which hold 47 different shapes. [[dual|DUAL]], one piece of [[locus|LOCUS]], and the whole of LOCUS.
- **Method:** points on each surface, 4,608 turns and mirrors, with and without stretching. The score is the average gap as a share of the shape's size.
- **Run:** steps 3 to 7 in `analysis/unreal/README.txt`
- **Result:** no match. Best scores are 0.105 for DUAL and 0.092 for LOCUS. Noisy copies of the real shapes score 0.04 to 0.07. In the wider run the best are 0.073 to 0.099. Those are mostly bushes and trees, and lined up they are plainly different shapes.
- **Could not see:** part of a mesh, several joined together, or 44 files with no readable mesh.
- **Raw results:** `starter-shape-scores.tsv`, `shape-controls.txt`, and `shape-scores.tsv` and `shape.txt` for the wider run, in `analysis/unreal/results/`

### Are DUAL and FEND made from drawings in the free collections?

DUAL and FEND might have been made from a ready-made drawing, given thickness in a 3D program. Their outlines were compared with about 41,000 free drawings and 41,000 font characters, and no source was found.

**Question:** is [[dual|DUAL]]'s object, or [[fend|FEND]]'s dark shape, made from a drawing in one of the large free vector collections?

- **Date:** December 23, 2026. **Status:** No source found among the files compared. The search was run twice, with repairs between; the best score for DUAL was the same.
- **Inputs:** DUAL's raw colors, FEND's third chart (`analysis/dual-faces/chart3.npy`). Openclipart 0.18, five of the 18 parts of a copy of openclipart.org, Tango, GNOME, Adwaita, Breeze, Oxygen, Twemoji, EmojiOne, Noto Emoji, Font Awesome, game-icons.net, a set of flags, and 868 installed fonts. Addresses and SHA-256 are in `sources.txt`.
- **Method:** the criteria were written first. Twelve drawings were extruded, rebuilt on a grid and measured like DUAL. Then each drawing's whole outline and its 24 largest paths were laid over the two shapes at every turn, both ways around and in several sizes. The score is the overlap: the shared part over the joined part. Candidates were tested again by their inner pieces, which the search does not use.
- **Run:** `sh analysis/vector-sources/run.sh WORK PYTHON FONTLIST`. The file was put together afterward and has not been run from start to end.
- **Comparisons:** 280,334 outlines for DUAL (before March 2017) and 202,641 for FEND (before May 2016).
- **Result, kind of object:** DUAL is not a plainly extruded drawing. Its outer wall leans by 8.7 degrees, against 0.9 to 1.8 in the controls. Its thicknesses are not shared more than chance allows (p 0.056).
- **Result, DUAL:** the best overlap is 0.850. The inner pieces of its 271 candidate outlines overlap DUAL's by 0.23 at most. In the controls 18 of 21 true drawings reach 0.31 or more, and the middle is 0.68.
- **Result, FEND:** the best overlap is 0.546. True drawings in the controls give 0.963 in the middle, and 0.887 at the 5% point.
- **Controls:** of 30 drawings treated like DUAL 19 came first among all, and of 30 treated like FEND 28.
- **Changed after looking:** faults shown by the controls were mended before the second run. The first form of the second test passed one drawing, `ocal17|419`, by a small margin. It also failed 10 of 21 true drawings, and was replaced. In the new form that drawing's pieces overlap by 0.08.
- **Failed checks:** the mark for the DUAL controls was 27 of 30. The limit for the inner pieces came out too high (0.86), because a second version of a control's own drawing counted as wrong; only one true drawing passes it. The comparison given above was made afterward. The mark for constant thickness was missed in the first run and met in the second.
- **Could not see:** the other 13 parts of the Openclipart copy, files over 400,000 bytes, drawings of thin lines, drawings that were stretched or combined, or a single piece of DUAL taken from a drawing.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/vector-sources/`

::image analysis/vector-sources/vector-sources.png | Left: the outlines of DUAL and FEND. Second: the drawing with the largest overlap. Third: a control, a drawing that was imitated and found again. White is shared, blue is only in the target, orange only in the drawing. Top right: how well the inner pieces fit, for DUAL's candidates and for the controls. Bottom right: the overlap of whole outlines for FEND and its controls

## BREADTH

### Is BREADTH's hidden picture among the pictures held?
No match among 5,093 pictures, color lists and calculated patterns. The test that compares single pixels found 23 of 24 known pictures. A second test, on the areas of red alone, failed its control.

**Question:** is the picture whose hues [[breadth|BREADTH]] carries, or a strip of it, one of the creator's other pictures, a published texture or a common calculated pattern?

- **Date:** December 24, 2026. **Status:** run once; not checked by a second program.
- **Inputs:** the hues from `analysis/breadth-hidden/`. Candidates, in `candidates.tsv`: 255 color lists, 59 pictures of the project, 1,868 textures, 2,061 public photographs, 557 community pictures, 11 pictures of season 15 and 282 calculated patterns. At the end 60 pictures of the project at their true size were added.
- **Method:** each color of a candidate was darkened by 58 factors, sharpened six times and compared with BREADTH pixel by pixel, at every place and four ways around. Pictures were used as they are, 1,024 wide, and squeezed to 1,024 × 128. A second test compared only the areas with and without red.
- **Run:** the commands in `analysis/breadth-source/run.sh`. Written afterward; not run from start to finish.
- **Result, pixels:** the best score is 0.093, where 0.10 was asked. BREADTH's hues shifted by a random amount reach 0.089. The 60 added pictures reach 0.081.
- **Result, areas of red:** the best picture, a panel of [[harvest|HARVEST]], scores 0.736. The criterion was 0.755, and shifted copies reach 0.735. The panel scores at chance in the pixel test.
- **Controls:** 24 held pictures were treated as BREADTH's was, with the same pixels lost and 5% wrong readings. The pixel test found 23, at 0.14 to 0.85.
- **Failed:** the test on areas of red put the true picture first in 8 of 24 cases, and in 9 after a change of method; 20 were asked. It excludes nothing.
- **Changed after looking:** the pixel test was altered after a trial, before the search. A width of 2,048 was added for 207 pictures after HARVEST's panel had come first.
- **Could not see:** pictures not held; other angles and sizes; pictures blurred, blended or changed in tone before the sharpening; random patterns with an unknown seed; and any source if BREADTH's picture was not sharpened as assumed.
- **Correction, December 25, 2026, layout:** BROTHER, and very likely CLEAN, leaned in the set used here. Repeated with [[test-log-pictures#were-pictures-laid-out-wrongly-in-the-set-that-many-tests-used-and-which-answers-change|the corrected layout]], the answer is the same.
- **Raw results:** `CHECKS.txt`, `result.txt`, `follow.txt`, `late.txt` and `exact-controls.txt` in `analysis/breadth-source/`

### Which steps in Blender made BREADTH?

The edges of [[breadth|BREADTH]] were laid on Blender's own list, and the missing ones were explained step by step. A chain of nine steps gives the clean part of the list in order. Its number of edges is 0.31% too high.

**Question:** which steps turn a cube into BREADTH's list of 18,618 edges and its five distances?

- **Date:** December 23, 2026. **Status:** The steps are found and were run in Blender 2.79b. The exact number of edges is not reached. A second program, with another way of scoring, confirmed the three random steps.
- **Inputs:** the 15,565 clean edges from `analysis/breadth-point/`. Blender 2.79b, run. The source of versions 2.69 to 2.79b, read.
- **Method:** criteria were written before each program and added to after each look. The edges were laid on Blender's list as one rising path. Missing corners were compared with the random numbers of Blender's Select Random for every possible start. The remaining numbers were fitted on the first half of the clean list and tested on the second.
- **Run:** the commands in `analysis/breadth-steps/run.sh`. The file was put together afterward and has not been run from start to end.
- **Result, order:** 15,553 of 15,565 edges (99.92%) lie in order on the list made by Blender. The same edges shuffled give 6.9%, and read backward 6.6%.
- **Result, test half:** 7,774 of 7,783 edges, with 0.6% surplus.
- **Result, random steps:** seed 1 explains 385 of the 386 corners of the first deletion. Seed 2 explains the second deletion (z = 90.6, next best 4.5), and seed 4 the shrinking (z = -88).
- **Result, number:** 18,675 calculated, 18,618 sent.
- **Result, version:** the cube's face list is that of 2.74 to 2.77a. Of the versions read, 2.77a is the first in which the seed rises by itself.
- **Controls:** a set made by Blender's own operator was found with its seed. With another seed for the second deletion 14% of the test half fits, with another for the shrinking 29%, and without the boxes 8%.
- **Second check:** `lead_seeds_blender.py` runs the whole chain in Blender 2.79b with one number changed at a time, and `lead_seeds.py`, written apart from the other programs, compares each list with the edges read from the videos. With the seeds 1, 2 and 4, 97.6% of the 15,566 clean edges stand in the calculated order, within 2 levels. With another first or second seed the figure is 8.6 to 11.6%, with another third seed 26.5 to 28.9%, and with the list shuffled 6.1%. Without the extra deleted corner it is 11.3%, because every later random draw then falls on other corners.
- **Later result, December 25, 2026:** the number of clean edges is 15,565, as under "Result, order". The 15,566 of the second check was one too many; its origin was not traced.
- **Version of the runs:** 2.79b is later than the video. `python3 versions.py FOLDER` compares its public source with that of 2.77a. The code of Select Random, its seed, its generator and its table of numbers is identical. The changes in Subdivision Surface, Solidify and Screw do not touch the order of corners or edges. The new cube differs, and the older one was typed in. Raw result: `versions.txt`.
- **Changed after looking:** the turns, Solidify, seed 4 and the boxes were proposed after looking at the data. The clamp was first fitted on distances, then on order. A step that put the corners on a sphere was removed.
- **Failed checks:** the exact number; one corner of the first deletion; several first fits, listed in `CHECKS.txt`. The limit of 60 chains was exceeded.
- **Could not see:** the use of seed 3, the exact sides of the boxes, and the rule of the mixed colors in the first 16.4%. Version 2.77a was not run.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/breadth-steps/`

### Which 3D model was turned to make BREADTH?

The edges of [[breadth|BREADTH]] were turned back about Z and compared with shapes from Blender 2.79b. They follow a cube subdivided three times, turned about X and then about Y.

**Question:** which mesh was given the last turn?

- **Correction, December 23, 2026:** [[test-log-colours#which-steps-in-blender-made-breadth|a later test]] confirmed the cube, but the first two turns are about Z and then Y, and the cube had lost about half of its corners before the turns.
- **Date:** December 23, 2026. **Status:** Confirmed by a second program that works in another way. The cube is very likely. The number of edges is not explained.
- **Inputs:** the 15,565 clean edges from `analysis/breadth-point/`, and cubes, icospheres and UV spheres made in Blender 2.79b.
- **Method:** the steps about X and Y were taken off the edges of the two outer spheres, and the remaining directions were compared with the corners of each shape. For the inner spheres, the place in the list predicts a corner number. The score is charged for the number of candidates.
- **Run:** the commands in `CHECKS.txt` and at the head of each script in `analysis/breadth-model/`
- **Result:** 17 directions match corners of the cube with a middle miss of 0.09 degrees; random directions miss by 4.17. The order of corners beats 20 shuffled lists by at least 4.2 log units an edge, and the next shape by 1.15. In 335 of 335 cases, two outer edges that meet have the same radius at the shared corner.
- **Second check:** `lead_votes.py` turns every end of the outer edges back by all 256 pairs of steps about Y and X, and counts how often each direction results. The highest pile has 631 votes, where 19 are expected without structure. With 15, 17 or 18 steps to a circle the highest has 94 to 152. The forty highest piles lie 0.23 degrees from a corner of the cube (middle value). Random directions lie 4.20 degrees away, and the same piles turned by 3 degrees 2.68.
- **Known answers:** lists made by this project from three shapes were each identified correctly. STEM and CULLET were not used.
- **Changed after looking:** the structure was found by inspection before the marks for it were written. The first score did not charge for candidates and was replaced.
- **Failed checks:** the number of edges (394,240 calculated, 18,618 sent), the order of the 17 outer corners, free joining of ends, and the first score against a cube subdivided four times.
- **Could not see:** which edges are left out and why, the cause of the two radii, the smallest ball, and the rule of the mixed colors in the first 16.4%.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/breadth-model/`

### By which rule are the colors at the start of BREADTH mixed? <span id="by-which-rule-are-the-colours-at-the-start-of-breadth-mixed"></span>

In the first 16.4% of [[breadth|BREADTH]]'s list, the hue of every color was replaced and its largest and smallest number were kept. The three flat discs are a result of this step and not part of the model.

**Question:** by which rule do the first 3,053 rings differ from the calculated corners?

- **Date:** December 23, 2026. **Status:** The rule is found. The source of the new hues is unknown.
- **Inputs:** the 18,675 calculated edges in `analysis/breadth-steps/real.npz`, and the frame colors of BREADTH 0. Blender 2.79b, run.
- **Method:** each ring was given its calculated edge by one rising path. The rule was looked for in the even rings, written down, and tested on the odd ones.
- **Run:** the commands in `analysis/breadth-mixed/run.sh`. The file was put together afterward and has not been run from start to end.
- **Result, alignment:** all 3,053 rings have an edge, with a middle score of 0.941. Five edges away it is 0.41.
- **Result, rule:** the largest and the smallest number are the calculated ones in 99.9% of the frames of the odd rings (wrong ring: 19.7%). Of 6,986 frames whose numbers can be told apart, 98.6% are unchanged or have one of six hues, 60 degrees apart. The middle number is left in 0.2% of the changed frames.
- **Result, independence:** the new hue changes as often between two frames of the same corner (36.7%) as between others (38.2%).
- **Result, repeat:** the hues return after 1,376 corners of the list. In repeating stretches, the hue of 1,214 frames earlier predicts all three colors in 92.8% of 933 frames; a random hue gives 21.7%.
- **Result, order of steps:** the repeat fits a count in corners (96.6%) better than one in frames (88.2%). The hues were therefore replaced before corners were left out.
- **Result, end:** the last changed frame is 258,608, the last of ring 3,052. None of the 529,835 later frames of BREADTH 0 is changed.
- **Controls:** 1,500 clean rings mixed by this project were all aligned correctly. Clean rings with the rule applied gave 99.9% and 100%. A slip of the colors gave 31.0%, a random choice 26.1%, and a hue mode that keeps brightness 18.0%.
- **Second check:** the Mix node of Blender 2.79b in Hue mode gives the same seven forms in 48 of 48 cases, when the second color is a gray whose numbers differ by one step.
- **Follow-up:** laid out 1,376 wide, the hues form shapes that continue from row to row, and at 1,300 wide they do not (`lead_first_look.py` in `analysis/breadth-hidden/`). The number of changed corners, 293,088, is 213 rows of 1,376. The hues therefore very likely come from a second picture. This was seen by eye, and [[test-log-colours#what-picture-is-hidden-in-the-hues-at-the-start-of-breadth|then measured]].
- **Changed after looking:** the first mark for a rule asked for a formula without a free choice. It was replaced, because the hue does not come from the model. The repeat and the last changed frame were first seen on all rings.
- **Could not see:** what the second set of hues shows, which program was used, and whether the second layer ended some corners after the last change. BREADTH 1 was not searched.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/breadth-mixed/`

### What picture is hidden in the hues at the start of BREADTH?

The hues of the first part of [[breadth|BREADTH]] come from a second picture, 1,024 pixels wide and 128 high. Its hues can be read for four fifths of its pixels, but its brightness is lost and its subject is unknown.

**Question:** what picture is hidden in the hues of the first 293,088 corners, and can it be recovered?

- **Date:** December 23, 2026. **Status:** The width is settled, the height is very likely. The subject and the program are open. Run once.
- **Inputs:** the frame colors of BREADTH 0 and the calculated corners from `analysis/breadth-mixed/`. For the comparison, 58 pictures and 552 color lists of this project.
- **Method:** each frame was given a probability for each of six hues and for "unchanged". Widths and enlargements were chosen on one half of the rows or columns and tested on the other. All frames of one source pixel were then put together.
- **Run:** the commands in `analysis/breadth-hidden/run.sh`. The file was put together afterward and has not been run from start to end.
- **Result, width:** of all widths from 100 to 4,000, 1,376 is best on the even and on the odd rows, at 2.03 and 2.02 times the middle.
- **Result, enlargement:** the picture was enlarged by repeating pixels, from 1,024 to 1,370 and then to 1,376 columns. Repeated columns agree in 95.5% on the test rows, other neighbors in 45.6%. The next pair of widths is 403 log units behind. The rows fit 128 made into 214, with the first one missing: repeats agree in 89.0%, others in 8.5%.
- **Result, hues:** 81.8% of the source pixels are read. Two separate readings of one pixel agree in 90.2% of 56,463 cases, where chance gives about 19%.
- **Result, shapes:** some long slanted patches contain no red, and others no unchanged pixel. The map of red from the even columns agrees with that from the odd columns (correlation 0.838; pixels shuffled -0.011).
- **Result, edges:** the first and the last column have a steady blue hue, 209 and 201 degrees. The last row is almost only unchanged or cyan.
- **Result, comparison:** no other picture or list of the project matches. The best score is 0.613, and mirrored or turned copies reach 0.641. For lists it is 22.0 standard errors, and 23.6 backward.
- **Program:** the source code of Blender 2.77a and GIMP 2.8.22 gives this rule. That of ImageMagick 6.9.6 and Krita 3.0.1 does not, and Paint.NET's manual lists no Hue mode for layers.
- **Controls:** hues laid by this project on clean rings were read correctly in 99.9% of the kept readings.
- **Changed after looking:** the enlargement was noticed in the data and then tested on held-out halves. Later tests were moved from the list to the source picture. The first comparison of lists had a fault in its scale and was repeated.
- **Failed checks:** the start of the rows could not be found from a seam. A single enlargement of the columns gave 85%, where 90% was asked. The rows and the double readings stayed under the 93% asked. Two controls of the test for shapes were higher than allowed (0.298 and 0.162, 0.1 asked). The test for separate zones failed for one zone.
- **Could not see:** the brightness of the picture, its strength of color, and why green and blue switch from row to row. No blocks of JPEG or video were found. Photoshop was not checked.
- **Raw results:** `CHECKS.txt`, `source-hues.npz` and the `.txt` files in `analysis/breadth-hidden/`

### Were BREADTH's replaced hues laid on the rings or on the rows?
They were laid on the rows of the flat list. The hues return after one row of 1,376 entries and after no multiple of a ring, and the discs appear with any order of the same six hues.

**Question:** was the hidden picture of [[breadth|BREADTH]] applied to the rings of the model or to the flat list, and which of its properties makes the three discs?

- **Date:** December 25, 2026. **Status:** run once. All three criteria were written beforehand and held.
- **Inputs:** the frame colors of BREADTH 0 and 1, the calculated corners and the hues read, from `analysis/breadth-mixed/`. Its programs `align.py` and `rule.py` were run again first, with identical output.
- **Method:** the gain of a distance is the share of equal hues at that distance, less the mean share at the distances 8 to 20 entries to either side. Frames more than 95 levels from the middle were counted before and after the last replaced hue. Three sets of hues were laid on the calculated corners of 112,128 frames.
- **Run:** `python3 -B analysis/breadth-page/v3/texture.py WORK`, where WORK holds the output of `align.py` and `rule.py`
- **Result, rings or rows:** the gain is 21.2 percentage points at 1,376 entries (mark: over 10), and at most 0.3 at the 14 multiples of 96 up to 1,344 (mark: under 3). The highest gain at any distance from 100 to 1,340 is 0.9.
- **Result, place of the discs:** 6,356 of 258,609 frames lie beyond 95 levels up to the last replaced hue, and 1 of 1,318,533 after it.
- **Result, cause of the discs:** beyond 95 levels lie 5.5% of the frames with the hues of BREADTH, 6.3% with the same hues in random order, and 2.9% with hues drawn evenly from the whole circle. In the third set 16.6% of these lie on the planes of the discs, in the other two all, by the rule itself. The calculated model alone has none.
- **Could not see:** whether the discs were intended, which program laid the picture on, and why it covers only the first 213 rows. The frames whose hue cannot be read, mostly near the middle, are left out.
- **Raw results:** `CHECKS.txt`, `texture.txt` and `discs.png` in `analysis/breadth-page/v3/`

### Is a second picture hidden in the hues of other lists, as in BREADTH?
No other list holds one, where the test could judge. BREADTH 0 remains the only known case.

**Question:** in the first part of [[breadth|BREADTH]] 0 the hue of each color comes from a second picture, while the largest and the smallest of its three numbers belong to the 3D shape. Does another list of points hide a picture in the same way?

- **Date:** December 25, 2026. **Status:** run once. The final mark was set after the first results were seen.
- **Inputs:** the frame colors of BREADTH 0 and 1, STEM, CULLET, DIAGONAL, DUAL 0 and 5, SLIM 0 and 1, FEND 1 and 5, FOND 0, MOTH 0, LOCUS 0 and 1, ROOT, and the lowest band of HARVEST.
- **Method:** among frames one to eight apart whose largest and smallest numbers agree within 2, the share is counted whose hue differs by more than 20 degrees. Each list is divided into 64 stretches. A stretch is judged if it has 30 such pairs, and marked if the share is 20% or more.
- **Run:** in the project folder: `hue.py OUTDIR`, `hue2.py OUTDIR` and `harvest_band.py OUTDIR` in `analysis/mnat-round9/`
- **Result:** the share is at most 0.4% in CULLET, DIAGONAL, DUAL, MOTH, LOCUS, FEND 5, ROOT and HARVEST's band, 3.3% in FOND 0 and 6.7% in FEND 1.
- **Control:** in BREADTH 0 it is 41% to 66% in 19 of the first 21 stretches, the part where the second picture is known, and at most 11% after it. The other two of the 21 have too few pairs.
- **Smallest thing:** a layer of hues over 1% of a list, laid on by this project, was seen in 18 to 20 of 20 places in CULLET, DUAL 5, FEND, FOND, MOTH, LOCUS, ROOT and HARVEST's band. In DIAGONAL this needs 2%, and in DUAL 0 5%.
- **Failed check:** the criterion written beforehand also asked for four times the share that two other numbers give. BREADTH 0 itself missed it, at about three times.
- **Rival seen at work:** in HARVEST's landscape above the band the share is 61% to 80%, because its colored dots all have the same largest and smallest number. A high share alone therefore does not prove a second layer.
- **Could not see:** STEM (6 of 64 stretches judged), SLIM (4 and 8), and most of BREADTH 1 (17). The other parts of the series and POINT were not tested. A layer that also replaces the largest or smallest number would not show.
- **Raw results:** `CHECKS.txt`, `hue.txt`, `hue2.txt` and `harvest_band.txt` in `analysis/mnat-round9/`

### Which process made the pattern of hues in BREADTH's hidden picture?

The row-to-row pattern of hues in [[breadth|BREADTH]]'s hidden picture is reproduced by sharpening a picture with almost no red several times. A smooth picture cannot be recovered from it, only the areas where red was 0 or about 1 of 255.

**Question:** which process gives the pattern of hues, and can a smooth picture be recovered by undoing it?

- **Date:** December 23, 2026. **Status:** Dithering of the usual kinds is excluded. Repeated sharpening fits and is likely. The program and the number of passes are open. Run once.
- **Inputs:** `source-hues.npz` of `analysis/breadth-hidden/`, and the frame colors behind it. Source code of Blender 2.49b, 2.63, 2.77, 2.77a and 2.79 and of GIMP 2.8.22, read only.
- **Method:** five statistics were fixed first: agreement with neighbors, changes of one color at a time, a fixed grid, periods, and patches without red or without unchanged pixels. Each process was applied to 48 pictures made by this project, with the unread pixels of BREADTH and 5% wrong readings.
- **Run:** the commands in `analysis/breadth-dither/run.sh`. The file was put together afterward and has not been run from start to end.
- **Result, pattern:** no fixed grid (2.9 standard errors, 5 asked) and no period of 2, 3, 4 or 8. In the patches without red, green and blue are independent of each other, and each is on in half of the pixels.
- **Result, dithering:** none of 44 processes fits. The nearest dithering is 0.111 away in the agreement with neighbors, where 0.08 was allowed.
- **Result, sharpening:** a 3 x 3 filter with 9 in the middle and -1 around, cut to 0 to 255 after each pass, meets all five marks in 3 of 48 pictures at 6 passes, and in 1 each at 8 and 10. None does at 12 or more. The pictures had a red of 0 to a few levels.
- **Result, undoing:** red was 0 in 19.2% of the picture and even at about 1 of 255 in 18.3%. The rest is open. Green and blue cannot be recovered.
- **Result, comparison:** the map of red matches none of 58 other pictures (0.608; mirrored or turned copies up to 0.642).
- **Controls:** in pictures made by this project, 98% of the labeled places were right. With BREADTH's pixels in random order, 0.31% were labeled.
- **Changed after looking:** sharpening was tried after the maps of green and blue had been seen as mazes. The five marks are older. For BREADTH the map of red was made stricter after the first control had failed (8.3% labeled, under 1% asked).
- **Failed checks:** one smooth number behind all states (42% and 34% right, 60% asked), a regular wave in each channel (70% and 67%, 85% asked), and a small constant red measured directly. The long runs in the first and the last row do not appear in any sharpened picture.
- **Could not see:** which program was used, how often it was applied, and whether filters that were not tried give the same pattern.
- **Raw results:** `CHECKS.txt`, `red-levels.npy` and the `.txt` files in `analysis/breadth-dither/`

### Was the list of BREADTH a flat picture?

This is very likely. The corners of both [[breadth|BREADTH]] videos fill exactly 1,299 rows of 1,376, the width of the rows in which the second picture lies.

**Question:** was the list of corners laid out as a picture before it was turned into frames, and at what size?

- **Date:** December 24, 2026. **Status:** run once. No criterion was set beforehand. This entry was written from the saved script and its output during the seventeenth audit.
- **Inputs:** the mean color of each of the 788,571 frames of BREADTH 0 and of BREADTH 1.
- **Method:** each frame was put at its place in the common list, as in [[test-log-colours#what-picture-is-hidden-in-the-hues-at-the-start-of-breadth|the test of the second picture]]. The list was then laid out 1,376 to a row.
- **Run:** `python3 -B analysis/breadth-flat/flat.py BREADTH0.npy BREADTH1.npy`
- **Result, size:** 1,787,424 places, which is 1,376 × 1,299 without a remainder. The videos show 1,577,138 of them, or 88.2%.
- **Result, hues:** in rows 1 to 213, where the hues were replaced, a pixel agrees with the one above it at 0.185. Four other widths give 0.057 to 0.074.
- **Against this:** in rows 214 to 1,299 the width of 1,376 does not stand out (0.039; the others 0.022 to 0.087). The size therefore rests on the exact count and on the first 213 rows.
- **Rival:** the hues alone could have been laid on the list in rows of 1,376. The list consists of whole rings of 96 corners, so it would then fill a whole number of such rows by chance in one case of 43 (`analysis/breadth-hidden/sheet.txt`).
- **Could not see:** the 11.8% of the corners that no frame shows. In the drawing each copies the one before it.
- **Raw results:** `flat.txt` and the two pictures in the same folder

## CULLET

### Does a second count give CULLET 36 parts too?
The second count does not give 36 parts: it gave 33, and 49 to 51 with a stricter rule. The number 36 remains likely.

**Question:** one program joined [[cullet|CULLET]]'s faces into 36 parts. Does a program written apart find the same parts?

- **Date:** December 24, 2026. **Status:** three tries, each with the criterion written first. All missed it.
- **Inputs:** CULLET's faces, from the video and from the list in its sound.
- **Method:** the list was cut into blocks of 16 or 8 faces, which the video itself shows. Two blocks were joined if a whole border of one is a whole border of the other. The mark: 36 parts at two neighboring limits of distance, with the same blocks together.
- **Run:** `parts.py` in `analysis/cullet-page/walk/`
- **Result:** the first try had a fault: short sides were left out. The second gave 33 parts, because three pairs that touch were joined. The third, in which each border may have one partner only, gave 49 to 51, because parts with open rims fell apart.
- **What holds in all tries:** no block lies in two of the 36 parts.
- **Control:** with every block moved by a random step the blocks stay apart, at 2,510 to 5,252 pieces.
- **Other support for 36:** Blender [[test-log-colours#from-which-shapes-and-steps-do-cullets-other-parts-come|gives 29 of the parts as complete shapes]]. The doubt concerns the other seven.
- **Raw results:** `parts.txt` in the same folder

### Is CULLET a surface of faces?

CULLET's frames come in groups of six that return to their start. This test asked whether each group is one face of a 3D object, and found that it is: 86,880 faces join into a closed, rough object.

**Question:** the test above found that each group of six frames is a closed ring. Is each ring a face of a 3D object?

- **Date:** December 23, 2026. **Status:** Confirmed by a second program.
- **Inputs:** the numbers read from the sound of CULLET, and the frames of the video.
- **Method:** the first program used the numbers in the sound. The second, `lead_check.py`, used only the frames of the video. It drew every group as a filled face at the place its colors give, with no other processing.
- **Run:** `nice python -B analysis/cullet-shape/lead_check.py OUT.png`
- **Result:** in the sound's numbers, the fifth place equals the first exactly in 94% of the 60,142 groups that move, and the third place in 4%. In the video, the fifth is within 1.8 levels of the first in 99.7% of the 40,571 faces larger than 1.5 levels. The drawn faces form one closed, rough object.
- **Failed:** the check that the faces are flat gave no number, because some have two corners in one place. The two halves of a larger face turn the same way in only 63%, so many faces are bent or crossed. Noise added to the corners would do that, but so might rounding, and the two have not been separated.
- **Raw results:** `analysis/cullet-moth/inside_group.txt` and `analysis/cullet-shape/lead_check.txt`

### What is CULLET built from?

This test joined CULLET's faces and removed the roughness, to find the parts underneath. There are 36 pieces of about ten kinds, such as blocks, drums and rods. What they represent together is unknown.

**Question:** which parts make up the object in [[cullet|CULLET]], and what does it look like without the noise?

- **Date:** December 23, 2026. **Status:** The order of the faces is confirmed by a second program. The list of parts and the smoothing come from one program.
- **Inputs:** `viewer/composites/one-offs/cullet.rgb`, and the video's sound read as text.
- **Method:** the criteria were written first, after the first eight faces had been seen. The order of the faces was tested, the corners were joined, and the coarse model was found by least squares.
- **Run:** `sh analysis/cullet-shape/run.sh READ.txt WORK`. `READ.txt` is made by `analysis/sound-files/cullet_read.py`. The second program is `lead_check_order.py`.
- **Result:** faces come in blocks of 16, one block for each corner of a larger face. Inside a block, 90 to 92% of joins are exactly equal in the text; faces picked at random match in 0.007%. The 1,318 larger faces form 36 separate pieces.
- **Second program:** from the video alone, faces 1 to 3 of a row of four join the next face in 99.9% of cases, and face 4 in 0.2%. Rows of 3 or 5 show no such pattern. Rows 1 to 3 of a block join the row below in 99.4% to 99.9%, and row 4 in 0.3%.
- **Where it stops:** the last four frames begin another face. It fits a four-sided hole in the last part to 2.8 levels.
- **Other videos:** in STEM, HULL, DIAGONAL, DUAL, LOCUS, FEND and BREADTH no video met the criterion of 0.8. The highest was FEND 1, at 0.712. This is no evidence against faces in them: STEM (0.503) and LOCUS (0.51 to 0.55) were [[test-log-sizes#are-stems-groups-of-frames-squares|later shown]] to send squares, so the test misses noisy lists.
- **Changed after looking:** how rings of blocks and partners of edges are chosen, limits on the ring shape, a second noise test, and the extra evening of five parts.
- **Failed checks:** no part passed the mark for fitting a simple shape, because the parts are bent. The noise is 71% along the surface's normal, and the criterion was 80%. Whether its pattern belongs to each part or to the whole space was not settled.
- **Could not see:** how many faces were left out at the end, why 192 faces are missing from the sleeve, or which program made the model.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/cullet-shape/`

### Does Blender give CULLET's list of faces?

A 3D program writes the faces of an object in an order of its own. This test compared CULLET's order with that of several programs. It matches Blender 2.78 or 2.79 where it could be compared, so CULLET was very probably made there.

**Question:** do Blender's own starting shapes, subdivision and displacement reproduce the faces of [[cullet|CULLET]], corner for corner?

- **Date:** December 23, 2026. **Status:** Settled for the subdivision, the plain cube and the 20 small blocks. Not settled for the drums, rods, open boxes and noise.
- **Inputs:** the 1,318 coarse faces from `analysis/cullet-shape/`. Blender 4.2.23 from PyPI (`bpy`). The source code of Blender 2.70 to 4.2, OpenSubdiv and Wings 3D, read only.
- **Method:** the first criteria were written before Blender was run. Two lists are the same if one renaming of the corners turns one into the other, with every face and every first corner in place.
- **Run:** `sh analysis/cullet-blender/run.sh SHAPEWORK WORK`. The file was put together afterward and has not been run from start to end.
- **Result:** inside a coarse face, the rule in the source of Blender 2.78 and 2.79 gives 256 of 256 corners in place. Blender 4.2.23 gives 8, OpenSubdiv's rule 14. A [later run](/wiki/file/analysis/dual-faces/claims.txt) of 4.2.23 on a whole cube gave 12 in each of its six faces. The two programs [count in different ways](/wiki/file/analysis/cullet-page/two_counts.txt): the first by the corner's position on the larger face, the second by the order of first appearance. Either number excludes that version. The plain cube agrees in 24 of 24 corners (1 in 122,880 by chance) with the cube of Blender 2.78 and later, and not with that of 2.77 and earlier. Twenty squares extruded three times in Blender 4.2.23 gave all 280 faces of the small blocks in 2 of 6,000 runs, which differ only in memory addresses.
- **Taken from CULLET:** the order of the edges and the facing of each square, read from 80 of the 280 faces. 180 faces were not used.
- **Controls:** with a plain order of edges, none of 1,000 runs agreed. The search found a planted list.
- **Second check:** the cube was compared by hand with the source of 2.77 and 2.78, with the same result.
- **The repeated corner:** `triangles.py` compared the six places of a group in the text of the sound. Places 3 and 4 are equal in 87.2% of groups and places 1 and 6 in 86.6%, other neighbors in 13 to 17%. The repeat is therefore in the list itself. A conversion from 25 to 30 frames before the text was written would predict the same, and it would have to come before the list was cut to 722 × 722. This entry also argued that such a conversion falls on corner 3 only by chance, in one case of five. That was wrong: [[test-log-files#which-repeats-are-a-change-of-speed|the stray dots replace the argument]].
- **Changed after looking:** the test of the blocks was changed four times. Each change is dated in order in `CHECKS.txt`.
- **Failed checks:** the first mark for the blocks was missed. No list agreed for the drums, rods and open boxes in 1,094,259 sequences of steps. All ten default textures of Displace did not meet the criteria for the noise.
- **Could not see:** Blender 2.78 itself, which was not run; the exact order of Wings 3D; programs whose source is closed.
- **Raw results:** `CHECKS.txt` and `results/` in `analysis/cullet-blender/`

### From which shapes and steps do CULLET's other parts come?

Fifteen parts of CULLET had not been reproduced in Blender. The drums, rods and open boxes now are, corner for corner, and so is one end of the hollow body; the sleeve, the plate and the scraps are not.

**Question:** which starting shapes and steps in Blender give the lists of larger faces of [[cullet|CULLET]]'s drums, rods, open boxes, sleeve, plate, hollow body and scraps?

- **Date:** December 23, 2026. **Status:** Drums and one end of the hollow body: very likely. Rods and open boxes: likely. Sleeve: steps likely, start not found. Plate and scraps: not found. Run once.
- **Inputs:** the 1,318 larger faces from `analysis/cullet-shape/`. Blender 2.79b, run.
- **Method:** criteria were written first. Earlier subdivisions were undone. Candidates were run with the editor's tools, and place, first corner and direction of every face compared. Steps whose order depends on memory were repeated.
- **Run:** the commands in `analysis/cullet-parts/run.sh`. The file was put together afterward and has not been run from start to end.
- **Result, drums:** a cylinder of 32 sides with its bottom lid beveled in three segments gives 130 of 130 faces. The best other of 106 candidates gives 32.
- **Result, rods:** a square mirrored at its left edge and extruded gives 10 of 10 faces in 38 of 400 runs, and the same round of sides in all 400. 213 candidates.
- **Result, open boxes:** a quarter of a square, extruded, one side extruded, one long side deleted, gives 8 of 8 faces in 31 of 150 runs. 8,045 candidates.
- **Result, hollow body:** one side of a cube subdivided once, extruded three times, gives 24 sides in CULLET's three rounds in 100 of 100 runs. Nothing was read from CULLET for this.
- **Result, blocks:** in 2.79b all 280 faces agree in 17 of 3,000 runs, and in 4 of 200 with the editor's own tool.
- **Taken from CULLET:** the round of the rod's sides and the place of the open box's first cap were used to choose the candidates. The blocks' edge order was read as before.
- **Controls:** shuffled faces reach 3 of 130 (drum) and 8 of 10 (rod). Blocks with plain edge order: 0 of 1,000. A planted list was found by the search.
- **Second route:** 3,101,781 random recipes met the rod's list 86 times; the four shortest printed are the same recipe. Of 906,049 step sequences, two gave the open box's set of faces, both by the same route.
- **Third check:** `lead_check.py` renames the corners of both drums' lists by first appearance and demands that the lists be identical. All 576 corner numbers agree, for ten of the 106 candidates, all of them the bevel of three segments. The same faces begun at random corners, or with two neighbors exchanged, agree in 0 of 1,129 lists.
- **Changed after looking:** candidates were added in steps, each dated. An error in the sleeve's edge patterns was mended and the test repeated.
- **Failed checks:** the sleeve's order from its second round on, in 2,020 starts read from CULLET and 2,360 others.
- **Could not see:** a cylinder and a cut-off cone give the same list. No candidate was run for the plate. Version 2.78 was not run.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/cullet-parts/`

### Are MOTH's chart and FEND's first charts one sheet?
No. Both charts are flat sheets of 99 × 99 points with a similar tilt, but the steps between neighboring points differ by ten times the error, and the small bumps are unrelated.

**Question:** [[moth|MOTH]]'s chart and the first two charts of [[fend|FEND]] have the same size and are tilted alike. mnat noted the likeness and left the comparison open. Are they one object?

- **Date:** December 25, 2026. **Status:** run once. The criteria were written first.
- **Inputs:** three rounds of MOTH, 15 million frames each, and FEND's charts 1 to 3
- **Method:** a flat sheet was fitted to the colors of each chart, read as places in 3D. The steps and the tilt were compared, and then the heights of the single points above the sheet, in eight positions and both signs.
- **Run:** `moth_fend.py` in `analysis/mnat-round14/`
- **Result, steps:** to the right 2.582 levels in MOTH and 2.570 in FEND's charts 1 and 2; downward 1.983 against 2.569. Different halves of one chart agree within 0.002.
- **Result, tilt:** 42.55 degrees against 42.82 and 42.91.
- **Result, bumps:** the likeness is 0.056 at most, where shifted copies reach 0.117. Two rounds of MOTH reach 0.573 with each other.
- **Failed checks:** the marks for "one object" and for "the same recipe" were both missed.
- **Left out:** the fourth round, which the program placed wrongly.
- **Could not see:** whether both began as the same plain grid of a 3D program and were then turned and stretched differently.
- **Raw results:** `CHECKS.txt` and `moth_fend.txt`

### Was CULLET made from a MOTH video?

ShadowMorphyn suggested that CULLET is a changed copy of a MOTH video. This test compared their colors, allowing for any simple change of color. No MOTH video fits, and STEM, which is unrelated, fits slightly better.

**Question:** ShadowMorphyn thought that [[cullet|CULLET]] was made from a video of [[moth|MOTH]]. Was it?

- **Date:** December 23, 2026. **Status:** Run once. The criteria were written first, in `CHECKS.txt`. Later additions are marked there.
- **Inputs:** `viewer/composites/one-offs/cullet.rgb`, CULLET's sound read as text, the MOTH files held as colors, and MOTH's formula in `analysis/ramps/model.py`.
- **Method:** the thickness of the two clouds of colors was compared. CULLET's order of colors was then sought in MOTH's full round, forward and backward, at 1/4 to 8 times the speed, after any linear change of color. It was also sought in resized pictures of MOTH, and by the distances between colors, which survive a turn. The same searches were run on STEM, DUAL, LOCUS and HARVEST.
- **Run:** the scripts in `analysis/cullet-moth/`, in the order first, inside_group, moth_rings, distances, `run_search.sh`, `run_resized.sh`, holdout, resized_holdout. Set `CM_WORK` to an empty folder first.
- **Result:** no source found. MOTH's colors are a sheet 1.6 levels thick and CULLET's are 10.9, so no single linear change turns one into the other. CULLET's best fit explains 90% of a stretch of 5,430 colors, but STEM reaches 92% in the same search. None of CULLET's 16 best places carried on into the next stretch. MOTH 20's own file did in 11 of 16.
- **Since then:** CULLET was found to be [[test-log-colours#is-cullet-a-surface-of-faces|a 3D object sent as a list of faces]], which MOTH's color chart is not.
- **Could not see:** a copied piece of under about 1,000 colors, a copy with strong noise added, or different changes in different parts.
- **Raw results:** the `.txt` files in `analysis/cullet-moth/`

## DIAGONAL and SLIM

### Are DIAGONAL's groups of three the corners of triangles?

**Later result, December 24, 2026:** SLIM's groups are [[test-log-colours#are-slims-points-the-corners-of-one-joined-surface|three corners of a square]], not triangles. The surface closes once the fourth corner is added. DIAGONAL's are whole triangles, and [[test-log-colours#do-diagonals-triangles-join-or-are-they-corners-of-squares-as-in-slim|they do join]]: many partners stand far apart in the list, and the checks of area and volume also fail for closed surfaces made by this project.

DIAGONAL's colors come in threes, and each three could be one color held or three corners of a triangle. They are three different points, and neighboring threes share edges in the way the triangles of a 3D model do.

**Question:** are the 44,100 frames of [[diagonal|DIAGONAL]] 14,700 triangles of a 3D shape, and are [[slim|SLIM]]'s threes the same?

- **Date:** December 23, 2026. **Status:** Triangles: very likely. A whole or closed surface: not shown. SLIM: probable, not confirmed. Each step was run once.
- **Inputs:** the video of DIAGONAL, decoded again. The raw colors of [[cullet|CULLET]] and SLIM. Three videos made by this project, in which each three is one held color.
- **Method:** the criteria were written first, after 192 frames had been seen. In a surface whose triangles are all listed the same way around, two neighbors run along their shared edge in opposite directions. By chance half would. Shared edges were counted both ways.
- **Run:** `WORK=... PY=... sh analysis/diagonal-shape/run.sh`. The file was put together afterward and has not been run from start to end.
- **Result:** frames 2 and 3 of a three differ by over 6 levels in 4.2% of threes, against 0.1 to 0.3% in the held videos with dots. Of 65 shared edges, 56 run in opposite directions. The best of 1,000 random turnings gave 44. CULLET, a known list of triangles with every second one removed, gave 1,249 of 1,551.
- **Controls:** counted from frame 1 or 2, 25 of 72 and 41 of 86. With corners swapped between threes of like color, 451 of 940.
- **SLIM:** counted from frame 2, opposite edges lead by 159 to 17, 162 to 13, 201 to 24 and 241 to 33 in the four videos. From frame 0 or 1 they do not lead. About 4 to 7% of the long edges are shared.
- **Changed after looking:** the edge test was changed three times, because CULLET failed the first two forms as well and threes with two equal corners then proved to count both ways. The width limit was set on CULLET alone. SLIM's start at frame 2 was found by trying all three starts.
- **Failed checks:** the triangles do not add up to a closed surface (15.9% of the area is left over) or to the volume of the body (11 to 13%). Threes with a partner were not more common than in shuffled lists. In SLIM, 27 to 32% of shared edges came back in the other copy, where 50% was asked, and a control made from DIAGONAL with noise failed.
- **Could not see:** how the triangles join. Most are smaller than one or two steps of the video's colors, and 59% have two corners alike. The video compression alone [[test-log-colours#which-tools-order-do-diagonals-and-slims-triangles-follow|produces this in 56 to 77%]] of test triangles.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/diagonal-shape/`

### Do DIAGONAL's triangles join, or are they corners of squares, as in SLIM?
The groups join. They are the triangles of one surface, not three corners of squares. The list runs over the surface twice in the same order, as when a program cuts larger faces into triangles.

**Question:** are the 14,700 groups of three in [[diagonal|DIAGONAL]] corners of four-cornered faces with one left out, as in [[slim|SLIM]], and do they form a surface?

- **Date:** December 24, 2026. **Status:** squares excluded; one joined surface very likely; two passes proven, their cause likely. The steps were run once, and two further programs checked the main results.
- **Inputs:** the video of DIAGONAL, decoded again. Seven lists of faces made by this project, sent through the same video compression.
- **Method:** the video keeps brightness almost exactly and color poorly, so the two were given separate limits. For each side of a triangle, the partners running the opposite way were counted in the whole list, less those running the same way, which measure chance.
- **Run:** the programs in `analysis/diagonal-mesh/`, in the order given at the end of `CHECKS.txt`.
- **Result, surface:** 0.625 partners for each side (0.58 to 0.67). Closed surfaces made by this project give 0.62 and 0.68 after the video.
- **Result, squares:** with the same corner always left out the value is -0.05 to -0.08, with a changing corner 0.23. No side of DIAGONAL's groups is the longest at a fixed place, as it would be in squares.
- **Result, two passes:** the first 2,613 triangles (2,602 to 2,618) and the other 12,087 cover the surface in the same order.
- **Reading:** this project saw on December 23 that Blender's Triangulate leaves one triangle in the place of each face and puts the others behind all faces. The list would then come from about 2,613 faces with 7.6 corners on average. Blender 2.79b also [[test-log-colours#can-diagonals-larger-faces-be-put-together-again|does so with faces of 3 to 92 corners]], and another program may do the same.
- **Result, order:** neither pass follows the order of Remesh (39 and 38% of pairs the wrong way around, as in shuffled lists).
- **Controls:** counted from frame 1 or 2: -0.16 and -0.03. Half of the groups turned around: 0.00. The number of faces of a known list was found exactly (3,676).
- **Second check:** `second.py` finds a rank correlation of 0.895 between the two passes. `lead_check.py`, written apart, tries every place at which the list could be split, without being given the number. The best is 2,610 to 2,630. There 74% of the triangles before the split have their nearest neighbor behind it at the matching place, against 5% with the second part reversed. Its test of sides did not meet its criterion: an opposite partner is nearer for 56% of sides, where 65% was asked, because 26% are ties, which the criterion had not foreseen. Without the ties it is 76%, against 46 and 51% counted from frames 1 and 2.
- **Correction of earlier tests:** closed surfaces made by this project also fail to add up after the video (7.8 and 9.4% of the area left over). The earlier failure of DIAGONAL (15.9%) is therefore no evidence against a closed surface.
- **Failed checks and changes:** the first four tests could not tell. The known squares missed their expected pattern, which had been set wrongly. The share of far pairs in one rising order was 33%, where 50% was asked. The two passes were first noticed by looking at twelve pairs. All are listed in `CHECKS.txt`.
- **Could not see:** the corners of single faces, small openings, whether faces are doubled, and which program or shape the larger faces come from. A shape bent after Remesh is not excluded.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/diagonal-mesh/`

### Can DIAGONAL's larger faces be put together again?
This is not decided. Two tests of the rule failed on lists made for the purpose, so DIAGONAL was never judged. On made lists as hard as DIAGONAL, a hidden triangle's own run was the best fit in only 7 to 8% of the cases, where 50% was required.

**Question:** was the list of [[diagonal|DIAGONAL]] made from about 2,613 many-sided faces, each now one triangle of the first pass (its lead) and one unbroken run of the second, and can hidden leads be predicted from that rule?

- **Date:** December 26, 2026. **Status:** both tests stopped at the made lists, with criteria written first. The answer for DIAGONAL is open, and the question is closed for now.
- **Inputs:** Blender 2.79b; closed curved bodies made by this project. Of DIAGONAL's video only the bit rate, the dots, the mean color and the sizes and spacing of its triangles were used.
- **Method:** flat neighbors were joined with Limited Dissolve into 2,611 to 2,615 faces, cut with Triangulate, and sent through a video like DIAGONAL's. A face and its run must hang together by shared sides that are run through in opposite directions. The run of every face was found as the best path through the whole list. Then a tenth of the leads was hidden, the path sought again, and each hidden lead compared with the runs.
- **Run:** the commands in `analysis/diagonal-faces/commands.txt`. They were run step by step and not as a whole.
- **Result, order:** Blender writes faces of 3 to 92 corners in the two passes without exception, if the joined mesh is written and read again before it is cut, as when Edit Mode is left. Without that step the new triangles fill free places in the list, and there are no two passes.

**First test: does the hidden lead share a side with the outline of its run?** In the three lists P1 to P3, 93.0 to 93.7% of the faces were put together correctly (criterion 80%), but only 37.0, 41.4 and 45.4% of the hidden leads met the count (criterion 60%). The count was badly defined: many sides are shorter than the limits of error, and even with the true runs only 47 to 54% meet it.

**Second test: is the lead's own run the best fit among the 21 nearest?** This count was chosen after the first failure, when 74.0 to 82.5% had been seen for it in P1 to P3. The bodies were new. The lists of the first test proved easier than DIAGONAL: triangles 50 places apart lie 57 to 58 levels apart there, and 12.2 in DIAGONAL. Three new lists were therefore given a compact order, and their hardness was measured before they were judged.

| Made list | Distance over 50 places (DIAGONAL 12.2) | Middle sides over 2.8 levels (DIAGONAL 24.8%) | Faces right | Own run the best fit (criterion 50%) | By chance |
| --- | --- | --- | --- | --- | --- |
| N1, N2, like the first test | 59.4, 58.9 | 39.6, 44.1% | 94.9, 93.9% | 79.1, 75.9% | 5.9, 6.2% |
| X1, 0.6 of the size | 35.9 | 24.9% | 90.5% | 70.0% | 6.3% |
| **H1 to H3, as hard as DIAGONAL** | 9.3 to 10.5 | 21.9 to 25.7% | 5.0 to 6.3% | **6.7 to 8.1%** | 17.0 to 19.4% |
| K1 to K3, no faces | 10.8 to 12.6 | 20.7 to 24.2% | – | 7.6 to 11.3% | 14.9 to 17.3% |

- **Control:** K1 to K3 hold the triangles of H1 to H3 in one walk from neighbor to neighbor, with some drawn at random and sent first. With the second pass backward or in shuffled pieces, 8.8 to 10.0% are right in N1, N2 and X1, where at most 20% was allowed.
- **Failed checks:** the 60% of the first test in all three lists, and all three criteria of the second in H1 to H3. No criterion was changed.
- **Cause:** the measure, not the search. In H1 to H3 the path found has a higher sum than the true one (for example 119,819 against 115,373). In a compact order the triangles of neighboring faces also seem to share sides. The path then joins them into a few long runs and leaves about 2,000 of 2,613 faces without a run, where 381 to 487 truly have none.
- **Fault of the program:** for backward and shuffled lists the path was at first not a valid one. This was corrected during the second test, and P1 to P3 and the whole second test were run again. The results for the true order did not change.
- **Could not see:** whether DIAGONAL's list follows the rule. The failure is no evidence against it, because lists that do follow it fail in the same way. H1 to H3 are slightly more compact than DIAGONAL. The tool that joined the faces remains unknown.
- **A sum that depends on the rule:** if DIAGONAL is a closed surface without handles and was cut from 2,613 faces, at least 2,130 of its 7,352 points lie between only two faces. Three faces at every point would need 22,056 corners, and the faces have 19,926.
- **Raw results:** `CHECKS.txt`; `gate.txt`, `gate-again.txt` and `why.txt` for the first test; `hard.txt`, `gate-2.txt` and `why_hard.txt` for the second

### Do the four SLIM videos send one list again and again?

**Later result, December 24, 2026:** the groups of three are corners of squares and [[test-log-colours#are-slims-points-the-corners-of-one-joined-surface|form one closed surface]], which the cloud of colors does not show. Each file has two additional frames at its start, and the list occupies frames 2 to 21,601, so the turn at frame 5,852 is exactly the start of round 6. Round 6 is round 1 turned only approximately, and the beginning of round 7 repeats round 2 in the same way.
When joined in order, the four videos of [[slim|SLIM]] repeat one pattern of equal points every 14,130 frames, about six times. All four hold the same shape. Earlier searches had found nothing in SLIM 1 and 2.

**Question:** do SLIM 1 and 2 belong to the shape found in SLIM 0 and 3, and is the list of points sent more than twice?

- **Date:** December 24, 2026. **Status:** Run once, and checked by a second program. The effect was seen before the criteria were written, and `CHECKS.txt` says so.
- **Inputs:** the four WebM files and the raw colors made from them. The first 21,600 of the 21,602 frames of each were used.
- **Method:** some frames have the same color as one a few frames later. The test asks at which distance in the joined videos the same pairs are equal again. This does not depend on where the points stand.
- **Run:** `measure.py`, `rounds.py`, `clouds.py` and `figures.py` in `analysis/slim-page/`, with `nice PYTHON -B`, from the project folder.
- **Result, pattern:** at one to five rounds of 14,130 frames (471 seconds, 4,710 groups of three), 174 to 686 pairs return, where chance gives 4 to 20. At 300 other distances the most is 1.9 times chance. Of all distances from 1,000 to 85,000 frames the best six are 1 to 6 rounds exactly.
- **Result, order:** the order 0, 1, 2, 3 scores 255, and the best of the 23 others 157.5.
- **Result, shape:** the clouds of rounds 2 to 5 match round 1 at 0.98 to 0.99, as two halves of round 1 do (0.99). A plain cloud of the same spread gives 0.72. Single points change places from round to round, and return to them after five rounds, turned by 51 degrees. That return is seen once.
- **Result, turn:** it sets in at frame 5,852 of SLIM 3 (5,844 to 5,853), at 3:15. Five rounds end at frame 5,850.
- **Result, slow wave:** it runs on through all four videos to within 2 degrees. Random phases do so in 0.03% of cases.
- **Second check:** `lead_check.py`, written apart, compares each two of the videos without joining them, with other pairs (3 to 60 frames apart, equal within 1 level). The rule predicts certain offsets for each two. In six of six the best offset is a predicted one, and all 15 predicted offsets lead their lists, at 19.6 to 100 units; no other offset exceeds 7.5, and none exceeds 7.6 with one video backward.
- **Controls that did not meet their criteria:** SLIM with its groups of three shuffled gave 24 units, because few frames overlap there and four pairs were enough. Counted against chance it shows nothing. SLIM 1 and 3 backward gave 39, because that arrangement contains a true match. DIAGONAL gave 3.1, as required.
- **Rival for the turn:** a change of hue also turns a cloud of colors. A free turn agrees at 0.809 on frames not used for the fit, a turn about the gray axis at 0.783, and a change of hue as in a picture editor at 0.737. A turn in space is therefore likely, not proven.
- **Could not see:** why the points change places, whether the groups of three form one surface, and what the shape represents.
- **Raw results:** `measure.txt`, `rounds.txt`, `clouds.txt` and `lead_check.txt` in `analysis/slim-page/`

### How does each SLIM video begin, and is its slow wave the tint?
Each of the four videos begins with two additional frames: its first five frames show corners c, a, b, b, c of the first square it carries. The slow wave of brightness is an effect of the tint.

**Question:** what do the first frames of each [[slim|SLIM]] video show, and is the slow wave of brightness separate from the tint?

- **Date:** December 25, 2026. **Status:** run once. The pattern of the first frames was seen first, and its test was written afterward.
- **Inputs:** the colors of the four WebM files in `viewer/composites/`, and YouTube's MP4 files of SLIM 0, 2 and 3 from the 2023 archive. The three corners that a square sends are called a, b and c in the order of the list.
- **Method:** each of the first frames is compared with the color of the same corner elsewhere in the same round. For the wave, the lowered colors are raised again and the wave that remains is measured.
- **Run:** `python3 -B analysis/slim-page/v2/start.py MP4FOLDER`, then `more.py` and `again.py` in the same folder
- **Result, first frames:** all 11 frames that have a reference lie within 10 levels of the corner expected. The score is 2.8 levels, against 10.9 for the best of 4,000 other squares. From frame 3 on every frame is at its place.
- **Result, equal frames:** frames 2 and 3 are equal in 4 of 4 files. Inside the videos this occurs in 51 of 28,798 squares.
- **Result, wave:** raising the lowered colors removes 93% of it. The criterion set beforehand was 80%.
- **Result, second copies:** the MP4 files show the tint in the same frames (0.94, against 0.19 one frame later) and the same differences in round 6 (0.98), so neither comes from YouTube's compression.
- **Could not see:** the cause of the two additional frames. No MP4 file of SLIM 1 is held.
- **Raw results:** `start.txt`, `first_two.txt`, `more.txt` and `again.txt` in `analysis/slim-page/v2/`

### Are SLIM's points the corners of one joined surface?
SLIM's points are three corners of each of 4,710 squares of one closed surface, in the order in which Blender's Remesh writes them. The surface was recovered from the connections, not from the colors, which do not show it.

**Question:** which of the 14,130 places in a round of [[slim|SLIM]] are the same corner, do they form a surface, and what moves the corners from round to round?

- **Date:** December 24, 2026. **Status:** surface and order proven, checked by two further programs. The rule behind the positions was not found. The programs were run singly.
- **Inputs:** the four WebM files, first 21,600 frames of each.
- **Method:** a corner that belongs to several faces is sent several times, always with the same color within a round. Every pair of places was therefore scored over six rounds. The links found were placed on a cubic grid without using the order of the list, and the order was compared afterward. It was then used to place the rest.
- **Run:** the programs in `analysis/slim-mesh/`, in the order given at the end of `CHECKS.txt`.
- **Result, surface:** 4,710 squares and 4,035 corners, in one piece without an open side. It fills 25 × 27 × 25 boxes.
- **Result, order:** none of 2,148 neighboring faces is out of the order of Remesh. This project's older copy of the order of Remesh, given only the points inside the surface, writes all 4,035 corners and 4,710 squares in the same order.
- **Result, scatter:** once in every slow wave of 342.5 frames, for about 60% of it, most frames are tinted: one or two of the three colors are lowered by 11 to 13%.
- **Result, rounds:** in rounds 1 to 5 each corner has unrelated colors, within the same cloud. Round 6 is round 1 turned by 52.5 degrees, with real differences of about 14 levels.
- **Controls:** with the rounds misaligned 234 pairs pass, against 22,610. With the third corners exchanged no patch of more than 3 groups of corners forms.
- **Second check:** `lead_check.py` uses only the finished list and the videos. All 17,684 directed sides have a partner in the other direction. Each of the 3,232 corners sent three times or more was tested by itself: its uses are 8.6 levels apart (median), with the list moved 40.8. All but one lie under the lowest 1% of the moved lists, so no part of the surface is wrongly filled. The fourth corner of each square, which is not sent, agrees with its square's frames no better than chance (40.8).
- **Rival:** links found by chance, which would not close, and would fail corner by corner. That another program with the same order made the list is not excluded.
- **Failed checks and changes:** five criteria were not met and three changed after looking, among them the choice of the three corners in the comparison with Remesh. All are listed in `CHECKS.txt`. One program, `merge3.py`, was run with a higher memory limit than the rules of this project allow; nothing depends on it.
- **Result, return and tint:** checked again by `analysis/slim-page/lead_check_round7.py`. With the turn taken from rounds 1 and 6 only, the first 1,618 frames of round 7 agree with round 2 at 0.81, and with rounds 1, 3, 4 and 5 at 0.10 at most. The tint was added after the turn: it explains 23% of the differences in round 6 as posted, 25% in rounds 1 to 5, and 9% in round 6 with the turn undone. The first form of this check could not decide and was replaced.
- **Could not see:** the exact places of the corners inside their boxes, the depth and the scale set in Remesh separately, or what the colors are the positions of.
- **Raw results:** `squares.csv`, `corners.csv`, `CHECKS.txt` and `lead_check.txt` in `analysis/slim-mesh/`

### Is SLIM's surface a known 3D model, and does it hold a sphere in a sphere?
No known model matches. Whether the surface holds a sphere in a sphere cannot be determined.

**Question:** is the surface of [[slim|SLIM]] a freely available model after Blender's tool Remesh, what is its form in numbers, and does it bear out the description of 2022, "eyeball shaped object/half sphere within a sphere"?

- **Date:** December 24, 2026. **Status:** run once. Criteria were set beforehand, except those of the last test on spheres, which was added after a result was seen.
- **Inputs:** `analysis/slim-mesh/inside.csv`, the grid points inside the surface; 4,224 models from six collections, from this project and from Blender; 109 more scored separately.
- **Method:** each model was turned into points inside a grid of the same fineness. The overlap is the number of points in both shapes divided by the number in either, at the best turn, mirror image, size and place.
- **Run:** the order at the end of `analysis/slim-model/CHECKS.txt`. `compare.py MODEL` scores any one model.
- **Result, models:** best overlap 0.448, the next 0.446, by different shapes, with no gap below them.
- **Controls:** 36 known models were remeshed by this project and looked for in the same way. In 33 the right one came first. The middle overlap was 0.91 when turned by right angles and 0.89 when turned freely. Three scored about 0.4 and would have been missed.
- **Result, form:** one piece with 59 tunnels, no mirror plane (0.39, where 0.80 was asked), no large flat side, and three full lumps that are close to ellipsoids but not to spheres. The source reached at least three grid lines beyond the surface on one side. What was there was thinner than a square, or was removed by Remesh as a loose piece.
- **Second check:** `lead_check.py` counts the tunnels in another way, from the points, links, squares and cubes of the solid, and also gives 59.
- **Result, 2022:** one place in the surface meets the marks for a sphere in a sphere, at the smallest size the test allows. Of 77 equally ragged models 35% meet them too, and so does SLIM with its inside exchanged for another part of itself, in 91.5% of cases. The result is therefore not counted. As a whole the solid is not a sphere in a sphere (0.81, where 1.00 was asked).
- **Rival:** a source outside the collection, or one of which Remesh kept only a part. Remesh as set by default deletes a ball that lies loose inside a hollow sphere.
- **Failed checks and changes:** 19 of 24 planted models passed 0.70, where 20 were asked. One way of filling a model was added after the first calibration, before SLIM was scored. Two program errors were corrected.
- **Could not see:** parts of larger scenes, stretched models, models that are sold, and most of the 1,353 known only as points on their surface: of 36 such, 10 were found again.
- **Raw results:** `search.txt`, `scores.tsv`, `calib.txt`, `geometry.txt`, `eye.txt`, `eye2.txt` and `eye3.txt` in `analysis/slim-model/`. The list of downloads is not kept in the repository, because it holds account names.

## DUAL

### Is DUAL a drawing pushed out into 3D?

DUAL's colors form a solid in space. This test asked whether that solid was made by giving a flat drawing thickness. It is built in layers, as such a solid would be, but it does not have the straight walls that plain thickening gives.

> **Done again on the raw colors,** December 23, 2026, run twice with the same numbers. The entry below used a copy whose contrast had been stretched, and is kept as a record.
>
> **Result now:** yes, in layers, but not with straight walls. Points pile up at 16, 37, 59, 71 and 88. Sheets facing along blue are 15 to 17% of clear surface, against 3% for a random shape. Surfaces side-on to blue are 29, 24 and 19%, against 26%. The stretched copy gave 76%. The front lumps fall from 11 to 16 levels deep toward their edges. The peak at 59 goes with the widest smoothing. Raw results: `walls.txt`, `count.txt`, `depths.txt`
>
> **Run:** `sh analysis/dual-raw/run.sh`, with `analysis/dual-layers/dual-raw-769x769.png`

- **Date:** December 23, 2026. **Status:** Repeated, same scripts, during the audit. The numbers are identical.
- **Inputs:** `analysis/pictures-study/gallery/dual-769x769.png`, DUAL's 591,361 points.
- **Method:** An idea of this project's owner. Measure which way each small patch of surface faces, slice the object along blue, and draw the first surface met from the front.
- **Run:** `layers.py OUTDIR`, `face.py OUTDIR` and `walls.py`, in `analysis/dual-layers/`. Run from the project folder, with a Python that has numpy, scipy, Pillow and matplotlib
- **Result:** yes, along blue. 76% of clear surfaces stand side-on to blue, 17% to red and 11% to green. A smooth random shape would give 26% for each. Bigger patches give 65% and 52% along blue, still far ahead of the others. The front shows four lumps and a ring of spikes. The front pieces fall from 5 to 17 levels deep toward their edges, so they are rounded.
- **Counting the layers:** `count.py OUT.png` counts the points at each level. Along blue they pile up at 0, 18, 65, 117, 144, 177, 189 and 255. Those at 0 and 255 are in all three colors, so they come from cutting off. A looser rule gives 10 peaks and a stricter one 6.
- **Failed checks:** the criteria written first could not be judged, because the patches were too small to show a surface. The larger patches were chosen afterward. Part a) of `face.py` cannot tell walls from sheets, and is not used.
- **Could not see:** which way around the object goes, or what program made it.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/dual-layers/`

### Is DUAL separate shapes, or one picture turned into height?

DUAL could be several solid shapes placed together, or a single picture whose brightness became depth. This test compared both descriptions with the points. On the raw colors the difference is too small to decide.

> **Done again on the raw colors,** December 23, 2026, run twice with the same numbers. The entry below used a copy whose contrast had been stretched, and is kept as a record.
>
> **Result now:** cannot tell. Separate shapes score 0.70 and one picture 0.64, and the mark was a lead of 0.10. The back is neither flat nor a mirror of the front. The middle piece has a lump behind it, and the outlines overlap by 0.57. The script needed four repairs to keep the pieces apart. Scores are good to about 0.03. Raw results: `pieces-raw.txt`, `dual-pieces-raw.tsv`
>
> **Run:** `sh analysis/dual-raw/run.sh`, with `analysis/dual-layers/dual-raw-769x769.png`

- **Date:** December 23, 2026. **Status:** Run three times with the same numbers.
- **Inputs:** `analysis/pictures-study/gallery/dual-769x769.png`
- **Method:** the criteria were written first. Find the flat sheets at the front, split them into 19 pieces, and measure where each starts and stops. Score both ideas by the share of points within 6 levels of the model.
- **Run:** `pieces.py OUTDIR`, in `analysis/shape-views/`
- **Result:** separate shapes fit better, 0.76 against 0.63. The back is neither flat nor a mirror of the front.
- **Failed checks:** many backs slope, so flat pieces are not the whole story. DUAL's own front and back together score 0.95.
- **Could not see:** backs buried inside other pieces. The pieces were chosen by eye and fitted to DUAL, which helps their score. Two height pictures, one for each side, were not tested here; [[test-log-pictures#can-duals-solid-be-written-as-two-height-pictures|a later test]] excludes them as the exact form.
- **Raw results:** `pieces.txt`, `dual-pieces.tsv` and `dual-outlines.tsv` in `analysis/shape-views/`

### Are DUAL's points dithered between layers?

DUAL's layers might have been an effect of dots scattered between two depths. This is not the case, since almost no points are loose. DUAL is a solid object with a front and a back.

> **Done again on the raw colors,** December 23, 2026, run twice with the same numbers. The entry below used a copy whose contrast had been stretched, and is kept as a record.
>
> **Result now:** no. 0.015% of points are loose. About 59% of small patches hold points at two depths or more. A line meets one solid piece in 93% of places and two in 7%. Raw results: `depths.txt`
>
> **Run:** `sh analysis/dual-raw/run.sh`, with `analysis/dual-layers/dual-raw-769x769.png`

- **Date:** December 23, 2026. **Status:** Repeated, same scripts, during the audit. The numbers are identical.
- **Inputs:** the picture of DUAL used in [[test-log-colours#is-dual-a-drawing-pushed-out-into-3d|the test for a drawing]].
- **Method:** the criterion was written first. A loose point has fewer than 4 others within 6 levels, and under 1% loose means no dithering. Then build the surface in small cubes, fill the inside, and count what a line from front to back meets.
- **Run:** `depths.py OUTDIR`, in `analysis/dual-layers/`
- **Result:** no dithering. 0.04% of points are loose. About 61% of small patches hold points at two depths or more. In 89% of places a line meets one solid piece, and in 10% it meets two.
- **Could not see:** the exact inside. Three cube sizes give volumes that differ by up to 13%, so the thicknesses are rough.
- **Raw results:** `depths.txt`, `depths.png` and `xray.png` in `analysis/dual-layers/`

### Is DUAL's object symmetrical?

This test looked for the best mirror through DUAL's shape, which would show that it has two matching halves. No clear symmetry was found. A [[test-log-colours#six-tests-of-shapes-and-pixel-orders-with-present-inputs|later test on the surface]] shows that the object is not symmetrical as a whole.

**Question:** does the [[dual|DUAL]] object have two matching halves?

- **Date:** December 23, 2026. **Status:** Repeatable.
- **Inputs:** every different color in `viewer/composites/series/dual-*.rgb`, 188,970 points. LOCUS 0 and FEND 10 for comparison.
- **Method:** mirror 3,000 points in 1,500 directions at five positions each, then refine the best. Score by how far the mirrored points land from the object.
- **Run:** `python3 -I analysis/dual-face/symmetry.py`
- **Result:** no clear symmetry. The best mirror misses by 6.7 levels on average. A typical one misses by 12.5, and the best 1% by 7.9.
- **Could not see:** an object that is symmetrical but turned, uneven, or only part of the whole. The later test covers a turned object.
- **Raw results:** `analysis/dual-face/result.txt`

::evidence analysis/dual-face/symmetry.py | the test

### Do DUAL's points fit another color system, or four inks? <span id="do-duals-points-fit-another-colour-system-or-four-inks"></span>

A color can be described by red, green and blue, or by other systems such as those used in printing. This test asked which one makes DUAL's shape simplest. The raw colors do not settle it.

> **Done again on the raw colors,** December 23, 2026, run twice with the same numbers. The entry below used a copy whose contrast had been stretched, and is kept as a record.
>
> **Result now:** cannot tell. RGB gives 0.52, HSV 0.77, CMYK 0.99, Lab 0.50 and YCbCr 0.46. CMYK's score is built in, because one of its three inks is always zero, and HSV's has nothing to be compared with. The stretched copy had RGB ahead. Raw results: `colour.txt`
>
> **Run:** `sh analysis/dual-raw/run.sh`, with `analysis/dual-layers/dual-raw-769x769.png`

- **Date:** December 23, 2026. **Status:** Repeated, same scripts, during the audit. The numbers are identical.
- **Inputs:** the picture of DUAL used in [[test-log-colours#is-dual-a-drawing-pushed-out-into-3d|the test for a drawing]].
- **Method:** the rule was written first. Convert the points to CMY, CMYK, HSV, YCbCr and Lab, and measure how well the walls line up with an axis. Then fill the outline of each of the four layers and use them as cyan, magenta, yellow and black, in all 24 orders.
- **Run:** `colour.py OUT.png`, in `analysis/dual-layers/`
- **Result:** RGB is best, with 0.84 of clear surfaces side-on to one axis. That is higher than the 76% in [[test-log-colours#is-dual-a-drawing-pushed-out-into-3d|the test for a drawing]], because this test sizes its patches differently. HSV reaches 0.71, CMYK 0.69, YCbCr 0.63 and Lab 0.32. CMY scores the same as RGB, as it must, because it is RGB turned inside out. The 24 ink pictures show nothing new, and are for looking at only.
- **Could not see:** a picture whose colors were changed before it was made into 3D.
- **Raw results:** `colour.txt` and `inks.png` in `analysis/dual-layers/`

### Do the MP4 files of 2019 show DUAL's triangles?
Yes. The shared sides of neighboring triangles appear in the MP4 files of DUAL 5 and 9 by themselves, and the MP4 of DUAL 5 also gives the sentence freely.

- **Question:** [[dual#the-triangles|the triangles of DUAL]] were found in the WebM copies. Are they also in the MP4 files, which YouTube compressed separately?
- **Date:** December 25, 2026. **Status:** run once.
- **Inputs:** the MP4 files of DUAL 5 and 9 from the 2019 archive; the WebM of DUAL 5.
- **Method:** that of `joins.py`, written anew: for each pair of neighboring triangles, which two of their corners agree. Triangles that nearly lie on a line were left out.
- **Run:** `python -B analysis/fresh-reader/dual_by_hand.py`; its head names the inputs.
- **Result, triangles:** in DUAL 5, 858 of 7,994 pairs share a side in the expected way, and 95 in the next most frequent one. In DUAL 9 it is 646 of 7,061 against 58.
- **Result, sentence:** the MP4 of DUAL 5 gives THEREISALWAYSMORE without a word being supplied. The WebM gives a false step between the characters and no words, because silence stands at 127.6 there.
- **Control:** with the groups begun one point later the two files give 28 and 23.
- **Could not see:** the other videos of the series, of which no such MP4 was examined.
- **Raw results:** `analysis/fresh-reader/dual_by_hand.txt`

### Does DUAL's list show the marks of Blender's Remesh?
It shows most of them and excludes none of the two tools proposed, Remesh and then Un-Subdivide. The cube of its order lies 4.5 levels lower than the object. If Remesh was used, it was therefore given an object that reached about 9 levels further down.

**Question:** [[fend|FEND]]'s second list was made with Remesh, which closes open surfaces. Does [[dual|DUAL]]'s list show the marks of this tool: kinds of faces, closed surface, order, cube, equal spacing, a lid?

- **Date:** December 25, 2026. **Status:** run once; the middle of the cube was confirmed by a second program. Criteria were written first. That the two middles differ in green was known before from an older result file.
- **Inputs:** the videos of DUAL and FEND (VP8, archive of 2019), FEND without the two additional frames of each video. The lists that Blender 2.79b made on December 23, 2026. Blender was not run.
- **Method:** the cube was fitted to the order alone, on DUAL and on two lists with a known cube. The spacing of the corners on flat sheets was measured for all distances from 0.7 to 1.7 levels. In the list calculated for FEND the lid's corners were compared with the others.
- **Run:** `marks.py`, `middle.py`, `axes.py` and `figure.py` in `analysis/dual-page/v2/`; each names its command
- **Settled before:** [[test-log-colours#are-dual-and-fend-lists-of-faces-from-blender|three-cornered faces stand among the four-cornered ones]], which excludes Remesh alone; the surface is closed, as any solid is; [[test-log-colours#which-tool-made-duals-list-of-triangles|the order is that of Remesh]], broken off before its end; the corners seem to run the other way around.
- **Result, cube:** side 251.6, and 0.9 times this is 226.4; the object measures 225.7. Middle of the cube 124.3, 127.6, 60.6; of the object 124.0, 132.1, 61.5. Green is off by 4.5, with a limit of 1.5.
- **Second check:** the level that parts the points of neighboring boxes with the fewest errors lies in green at 127.4, 127.6, 127.8 and 128.4 in the four pairs of boxes.
- **Result, spacing:** cannot be told. DUAL does not meet the criterion (0.023 against 0.036 elsewhere), but so does the calculated list once whole levels and an error of 0.3 levels are added. FEND as sent passes narrowly (0.0127 against 0.0114).
- **Result, lid:** cannot be told. The corners of FEND's calculated lid stand in the middle of their small cube in 1.3% of cases, the others in 0.9%.
- **Result, axes:** with boxes along red, green and blue 1.5% of pairs are in the wrong order, along brightness and the two color differences 12.1%.
- **Controls:** the cube of two calculated lists was found to within 0.7 levels.
- **Failed checks:** of twelve turned sets of axes one, turned by 10 degrees about red, has 3.7% of pairs in the wrong order, where 4.4% was asked.
- **Could not see:** what filled the missing height, whether the original was open, or another program with the same method. A loose piece removed by Remesh's default setting would explain the height; this was not tested.
- **Raw results:** `CHECKS.txt` and the `.txt` files in the same folder

::image analysis/dual-page/v2/cube-middle.png | DUAL from the near side in the cube of its order. The strip at the bottom shows the missing height | 3D: models/dual-cube@3.14,0,1.6

### Which tool made DUAL's list of triangles?

The solid drawn by DUAL was rebuilt and put through the tools of the 3D program Blender. Remesh followed by Un-Subdivide comes nearest in number, order and pairs, but two of the criteria were not met.

**Question:** which steps in Blender turn the solid of [[dual|DUAL]] into its list of 197,120 triangles?

- **Date:** December 23, 2026. **Status:** Likely: Remesh at depth 8, then Un-Subdivide with two or more rounds. Not confirmed.
- **Inputs:** the videos of DUAL (VP8), decoded again, not stretched. Blender 2.79b, run.
- **Method:** the criteria were written first. A closed solid was made from the points without using their order. It was put through chains of Blender tools, and the triangles were counted in 8 and 64 boxes. Boxes 0 to 3 chose the chain, boxes 4 to 7 tested it. The limit was 60 chains, controls included, and all were used.
- **Run:** `sh analysis/dual-solid/run.sh WORK OLD FACES PYTHON`. The file was put together afterward and has not been run from start to end.
- **Result, end of the list:** the list stops inside the last planes of Remesh's order. It was cut at 769 × 769 points, so 197,120 is not the tool's total.
- **Result, number:** Remesh alone gives 326,396 triangles, and with one, two and three rounds of Un-Subdivide 212,678, 190,946 and 187,126. Two rounds give 0.990 of DUAL's number in the first four boxes and 0.951 in the other four.
- **Result, pairs and order:** sent through a video, two rounds give the swing of DUAL's pairs to within 0.013 at the first five distances. Of the pairs of triangles, 2.4% are in the wrong box order, against 1.9% in DUAL. Collapse gives 25.6% and no such swing.
- **Controls:** a ball made by this project with the same two tools was recognized among 10 chains, with 1.003 and 0.994 of its number. DUAL's own solid, sent through a video and rebuilt, gave 0.967 and 0.969 for the true chain.
- **Changed after looking:** the first control was replaced, because it had surfaces inside. The first 32 chains had lost small pieces to a default setting of Remesh; five were run again with it off. The idea that corners were rounded to whole colors was added and failed.
- **Failed checks:** the number in boxes 4 to 7 is 4.9% short, and the criterion was 3%. The error over the 32 small boxes of the test half is 0.116, and the criterion was 0.092; the control has 0.048. Where the rebuilt solid is complete, the numbers are 0.992 and 0.997, but this was looked at afterward.
- **Could not see:** the number of rounds beyond one, the order and corners of single triangles, thin blades that the rebuilt solid lost, or why DUAL's faces seem to be listed the other way around. Blender 4.2.23 was not run.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/dual-solid/`

::image analysis/dual-solid/dual-solid.png | Above: triangles in each small cell, seen along blue, in DUAL and in two lists calculated in Blender 2.79b from the rebuilt solid. Thin blades at the top and on the right are incomplete in the calculated lists. Below left: the number of triangles, with DUAL's as a line. Below right: how strongly pairs of triangles repeat along the list, after a video. No 3D view of this comparison is offered, because the lists calculated in Blender were not kept

## LOCUS and ROOT

### How are LOCUS's eight copies related?

LOCUS draws one shape eight times. This test found the movement that turns one copy into another. The copies are the eight combinations of three mirrors at right angles, as three doublings by reflection would give.

**Question:** which movement turns one copy of the piece in [[locus|LOCUS]] into each of the others, and are the videos complete?

- **Date:** December 23, 2026. **Status:** Confirmed by a second program.
- **Inputs:** `viewer/composites/series/locus-0.rgb` to `locus-15.rgb`. Copy k is in videos 2k and 2k + 1.
- **Method:** one point for every six frames. The best rigid movement from copy 0 to each other copy was fitted on half of the points and tested on the rest.
- **Run:** `nice python3 analysis/locus-page/lead_check.py`. The first program is `analysis/locus-page/check.py`.
- **Result:** the copies fit with an average miss of 1.2 to 2.2 levels; the same points in reversed order miss by 25. Copies 1, 2 and 4 are each one reflection of copy 0. The three mirrors are at 89.6° to 90.0° to one another. The other four copies are the combinations of these three reflections, in the order that doubling three times gives.
- **Also found:** six videos hold one long black stretch, of 234 to 3,813 frames: LOCUS 3, 4, 8, 10, 14 and 15.
- **Changed on the way:** the second program first compared videos 0 to 7 one by one. That pairing was wrong, and it was corrected to every second video.
- **Could not see:** whether the black stretches are in other saved versions of the videos. The [[test-log-colours#were-the-long-black-stretches-in-locus-uploaded|next entry]] finds that they are.
- **Raw results:** `check.txt`, `models.txt` and `lead_check.txt` in `analysis/locus-page/`

### Do LOCUS's points lie on a grid?

LOCUS draws a rough shape from a very large number of points. This test found that the points gather in small cubes on a tilted grid, 15 to 34 times more strongly than in a scrambled copy. That suggests a program that builds shapes from boxes.

- **Date:** December 23, 2026. **Status:** Run twice, with the same main numbers. The grid was checked again with a separate script.
- **Inputs:** all sixteen `viewer/composites/series/locus-*.rgb`, and the half-rate copies in `analysis/ramps/data/`. [[dual|DUAL]], [[fend|FEND]] and [[golden|GOLDEN]] for comparison.
- **Method:** a 3D Fourier transform of each of the eight copies. The criteria were written first. Then the tilt is undone, points are counted in each cell, and possible orders are scored.
- **Run:** `sh analysis/locus-grid/run.sh`
- **Result:** a grid of cubes 4.96 levels wide, 15 to 34 times stronger than in a scrambled copy. The eight copies are mirrored along its directions, to within 0.34 degrees. The piece is about 29 × 20 × 29 cells. Its points are in nearest-box order along the grid: 0.054 of pairs are wrong, against 0.159 along red, green and blue.
- **Failed checks:** "the grid must turn with the copies" could not decide, because mirroring leaves this grid unchanged. It was replaced after the peaks were seen. With points moved by only 2 levels, two of the three directions are 8 and 9 times stronger, not 10. None of the three models of a cell fits.
- **Could not see:** detail finer than about a quarter of a cell. What the slices look like is a judgment by eye.
- **Raw results:** `CHECKS.txt`, `lead_check.txt` and `results/` in `analysis/locus-grid/`

### Is LOCUS a list of faces from Blender's Remesh?

Blender's Remesh tool rebuilds an object as small squares and lists them in a fixed order. The squares of LOCUS are in that order, with their corners listed in the same way, but the video is too coarse to show whether they form the closed surface that Remesh makes.

**Later result, December 26, 2026:** the squares [[test-log-colours#do-locuss-squares-form-one-closed-surface|form one closed surface]].

**Question:** are the squares of [[locus|LOCUS]] listed as Blender's Remesh lists its faces, and do they form such a surface?

- **Date:** December 23, 2026. **Status:** Settled for the order and the corners. Not settled for the surface. DUAL and FEND were not tested.
- **Inputs:** the raw colors of LOCUS 0 to 15, averaged over the eight copies. The source code of Blender 2.78, 2.79b and 4.2.23, read only. Blender 4.2.23, run.
- **Method:** the criteria were written first. Every edge of a grid of 128 boxes to a side was numbered in the order given by the source. Each square was put on an edge within one box of its middle, and the longest rising chain was counted. Seven other kinds of order had the same treatment. Two test objects were remeshed in Blender, sent through video at LOCUS's bit rate in eight mirrored copies, and measured in the same way.
- **Run:** `sh analysis/remesh-order/run.sh WORK PYTHON BLENDER_PYTHON FACES`. The file was put together afterward and has not been run from start to end.
- **Result, order:** 98.5% of 242,050 squares fit Remesh's order at seven halvings. The same tables with the planes in another order fit 83.6% at best, boxes without planes 46.3%, rows 5.6%, and a shuffled list 0.7%. The test objects fit 97.7 and 99.8% after video.
- **Result, corners:** the source allows two of the eight ways to list the corners of a square. They hold 69 to 74% of LOCUS's squares and are the two commonest on all three axes.
- **Result, extent:** the list runs to the end of the order. No squares are missing between LOCUS 0 and LOCUS 1. The whole has 262,050 squares, half in each video.
- **Controls:** the real Blender gave 344,618 and 259,670 faces in the calculated order, without exception.
- **Changed after looking:** the test for a closed surface was replaced, and the test objects were sent through video, because the first ones had only noise added.
- **Failed checks:** two of the four criteria were not met. The share of grid squares closed is 0.35 in LOCUS, and 0.58 and 0.71 in the test objects, but one of these still gives 0.57 with its surface destroyed. The solid worked out from LOCUS has 344,618 faces in Blender, not 262,050. A true Remesh list fails this test too after video.
- **Could not see:** whether the squares form a closed surface, why the cube is 1.16 times the size of the piece and not Blender's usual 1.11, or any difference between Blender and another program with the same tables.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/remesh-order/`

### Do LOCUS's squares form one closed surface?
Yes, at the second attempt: one closed surface of 260,684 squares agrees with the list. It places 96.6% of the 262,050 squares and predicts 88.1% of 13,102 hidden single squares within one box. The first attempt did not meet its criteria, because the video draws each square of LOCUS toward the one before it more strongly than in the lists made for the test.

**Question:** the squares of [[locus|LOCUS]] are listed [[test-log-colours#is-locus-a-list-of-faces-from-blenders-remesh|in the order of Blender's Remesh]], which makes closed surfaces. Do the running number of the squares and the closure of the surface, the two rules used for [[test-log-colours#which-closed-surface-agrees-with-fonds-whole-list|FOND]], give one such surface?

- **Date:** December 26, 2026. **Status:** run once in two attempts. The criteria were written first and were not changed. The second attempt was conceived after the first had failed and was written down before it was run, so it counts for less.
- **Inputs:** the colors of LOCUS 0 to 15, averaged over the eight copies; five lists of 23,490 to 34,826 squares made for the test, and one for practice, for one eighth of the cube, and sent through video in eight mirrored copies.
- **Method:** as for FOND, with whole colors in place of directions. A chain over the 6.2 million edges of the grid counts the squares, and a minimum cut decides inside or outside for each of the 129 × 129 × 129 grid points. The chain is worked in blocks of 100,000 edges, which needs 0.2 GB in place of 12 GB. On two made bodies the blocks give exactly the result of the whole.
- **Second attempt:** the received middle of a square lies about 0.15 of the way toward the square before it in the list, and less toward three other neighbors. In the made lists this drag is 0.06 to 0.09. It was measured on the squares placed in the first attempt and undone from the places of the neighbors alone. The surface was then calculated again, with other hidden squares.
- **Run:** `sh analysis/locus-closed/gate.sh WORK PYTHON`, then `locus.sh`, `again.sh`, `later.sh` and `figure.py` in the same folder (see `commands.txt`)

| Test | Criterion | First attempt | Second attempt | Three made closed bodies, second attempt | Made list without a surface, second attempt |
| --- | --- | --- | --- | --- | --- |
| Hidden single squares within one box, drawn from all squares | 80% | 74.0% | 88.1% | 85.8 to 91.4% | 6.5% |
| Misses, against the better of two simple guesses | at most 0.5 | 0.92 | 0.41 | 0.21 to 0.24 | 1.55 |
| Squares given the same edge by the starts | 90% | 94.0% | 96.6% | 94.8 to 98.4% | 32.3% |
| Of these, colors that fit within one box | 90% | 76.2% | 94.3% | 93.6 to 96.5% | 94.7% |
| Squares of one half of the copies found in the other | 80% | 89.4% | 92.8% | 90.3 to 96.4% | 45.5 to 46.5% |
| Squares of the surface against the list | within 5% | −1.6% | −0.5% | −0.3 to −1.2% | +4.8% |

- **Gate:** the three closed bodies were recovered to 97.4, 95.9 and 98.7% of their boxes by nine of ten starts. One of them is as crowded as LOCUS.
- **Simple guess for comparison:** the middle between the two neighbors in the list lies within one box of the hidden square in 71.1%. LOCUS's squares stand close together, so this guess is far better than in FOND (34.8% for the nearest square).
- **Does the drag explain the first failure?** LOCUS's drag was added to the crowded body and to the list without a surface. The body then fails the first attempt as LOCUS did (67.3% of hidden squares, 79.9% fitting), and passes the second (88.7%, 96.5%), with 98.3% of its boxes found. The list without a surface is still refused (6.2%, and 31.3% placed).
- **Other controls:** of LOCUS's squares in random order, 0.04% are placed. In random order within runs of 64, 14.3% are placed, and the surface has 36.6% too many squares. If the list is moved by 1, 5 or 50 squares against the finished surface, 13.4, 2.1 and 0.1% of the colors fit.
- **Squares moved on purpose:** in a copy of the crowded body, each square was moved by up to half a box before the video. The second attempt still finds 97.6% of the boxes, but only 85.0% of the placed squares fit in color, below the criterion. LOCUS has 94.3%.
- **Form:** 260,684 squares without an open edge, 113 × 113 × 80 boxes in extent. Of these, 238,671 have a number and fitting colors of their own, and 22,013 rest on the count and the closure. The main piece holds 99.2% of the inner grid points; 198 small pieces hold the rest. In a full cube of 4 × 4 × 4 boxes about 20 of the 64 grid points lie inside.
- **Failed checks:** both criteria named above in the first attempt. Of the squares hidden in runs of 100, only 3.3% are predicted, as in the made bodies (2.1 to 3.1%), so long gaps are not bridged.
- **Changed on the way:** because the machine was busy, LOCUS had fewer than ten starts: in the first attempt two, one with hidden squares and one for each half, in the second three, three and one. On the list in random order the chain first ended outside its band; one constant, which changed nothing on a made list, was raised for the two shuffled lists.
- **Could not see:** the order and the seven halvings are assumed. The halves share every error that all copies have in common. Detail finer than a box, 1.24 levels, is not seen, and the small loose pieces may be errors. The surface has 1,366 squares fewer than the list, so some small parts are wrong or missing. What the body represents was not asked.
- **Raw results:** `CHECKS.txt`, `blocks.txt`, `gate.txt`, `first.txt`, `second.txt`, `dragged.txt`, `loose.txt`, `drag.txt` and `figure.txt` in `analysis/locus-closed/`

::image analysis/locus-closed/locus-closed.png | The closed surface of LOCUS, calculated by this project. Above: from two sides; gray squares have fitting colors of their own, orange ones rest on the count and the closure. Below: four of 115 slices through the grid, with the points inside the surface in white. The shading and the colors were added

### Does a Solidify between two Remeshes give LOCUS's clumps?

Chains of Blender tools were compared with the way the squares of LOCUS gather inside its small cubes. One chain comes nearer than two Remeshes alone, but it does not meet the criteria.

**Question:** which steps before the last Remesh give the clumps of [[locus|LOCUS]]?

- **Date:** December 23, 2026. **Status:** Not explained. Run once.
- **Inputs:** the grid places of LOCUS's squares from `analysis/remesh-order/`. Blender 2.79b, run: 173 lists.
- **Method:** the squares were counted by their place in a block of 4 x 4 x 4 boxes (192 places). The lists got LOCUS's noise and the same placing.
- **Run:** `locus_gen.py`, `locus_gen2.py`, `locus_score.py`
- **Result:** Remesh in Blocks at depth 5, Solidify by 0.4 of a cube, Remesh at depth 7: correlation 0.815. Without Solidify 0.755. The two halves of LOCUS agree at 0.940.
- **Failed checks:** the criterion was 0.85. The best chain has 32 squares a cube, LOCUS 55.
- **Could not see:** other starting shapes. Two of the three tried lie differently on the grid and cannot be compared.
- **Raw results:** `locus_score.txt`, `locus_score2.txt`

### Were the long black stretches in LOCUS uploaded?

In six LOCUS videos the color goes black for a while. This test compared two separately encoded versions of each. Both have the same gaps, and the stray dots continue through them, so the color was already missing when the videos were uploaded.

**Question:** are the black stretches in LOCUS 3, 4, 8, 10, 14 and 15 part of the upload, or a fault in one saved copy?

- **Date:** December 23, 2026. **Status:** Settled that they were uploaded. Whether they were intended is not known.
- **Inputs:** all sixteen videos of [[locus|LOCUS]] in two versions made separately by YouTube: VP8 (WebM) and H.264 (MP4), from two Internet Archive items. Tomas F's composite. [[dual|DUAL]], [[fend|FEND]], [[breadth|BREADTH]] and [[stem|STEM]], also in both versions.
- **Method:** the criteria were written first. Every frame was decoded with its time, and the black stretches were compared between the versions. The colors after each stretch were compared with the other copies of the piece at the same frame, and at 10,000 other shifts.
- **Run:** `sh analysis/locus-gaps/run.sh WORK`, where `WORK` is an empty folder with 9 GB free. The file was put together afterward and has not been run from start to end.
- **Result:** all six stretches are in both versions, with the same start and end to within 0.03 of a frame. The other ten videos have none in either. After each stretch the colors go on where the other copies are at that frame (0.63 to 0.79 levels away, against 3.2 to 28.3 if the video had paused). The sound goes on unbroken.
- **Also found:** the black frames carry about nine small bright dots each, in new places every frame. Between 78% and 93% of them are at the same pixel in both versions, against 0.6% or less seven frames later. The color was therefore lost before YouTube encoded the video, while the dots went on.
- **Other series:** no black stretch in DUAL, FEND, BREADTH or STEM.
- **Changed after looking:** the test of the dots was added when they were seen. Its criteria were written before counting.
- **Failed checks:** the strict mark for exact black was missed, because of the dots. A test of keyframes could not decide. The first comparison of the sounds of LOCUS 3 and 10 was wrong, because of inexact seeking, and was corrected.
- **Could not see:** whether the blanking was meant, or what caused it.
- **Raw results:** `CHECKS.txt` and `results/` in `analysis/locus-gaps/`

### Is ROOT a set of 3D points?

ROOT, on the disputed third channel, might draw a shape in space like its relative LOCUS. Two of three tests said that it does. The question is now settled another way: ROOT's stored picture is that of LOCUS 12, which is a set of 3D squares.

- **Date:** December 23, 2026. **Status:** Repeatable. The three tests disagree, and a [[test-log-files#is-root-locus-12-with-its-colours-changed|later entry]] answers the question: yes.
- **Inputs:** ROOT's WebM from the 2023 archive, without its 12,492 black frames; the frame colors of DUAL 0 to 9 and LOCUS 0 to 7 for comparison; 40 and 100 series made from ROOT's own colors with random timing.
- **Method:** compare [[root|ROOT]] with series that drift as it does but have no order.
- **Run:** `root.py`, `root_control.py` and `root_split.py` in `analysis/widths-and-delock/`
- **Result:** passes two tests, against 40 and 100 such series. Fails the third: at least one of 20 did better.

## MOTH and POINT

### Does every frame of MOTH follow the formula?
Every frame follows the formula. Of 54.89 million frames none is off by more than 12 levels of 255. The larger misses reported earlier came from reading 26 videos one frame out of step.

**Question:** the earlier test of [[moth|MOTH]] read every second frame. Does the formula hold for every frame, so that no second picture lies in the order of the colors?

- **Date:** December 24, 2026. **Status:** run once.
- **Inputs:** all 55 videos of MOTH, one average color for each frame.
- **Method:** the chart of 99 × 99 colors is the average of all videos at the places given by the formula. Each frame is compared with its square. The miss is the largest of the three color errors.
- **Run:** `python3 analysis/moth-page/walk/every_frame.py`. `chart.py` in the same folder does it for two chosen videos in under two minutes.
- **Result:** the average miss is 1.2 to 2.0 levels in each video. 2,702 frames miss by more than 8 levels, none by more than 12. The first 1,667 frames of MOTH 48 are black and were left out.
- **Correction:** in 26 files the first frame is shown twice. The older test read them one frame out of step, which gave misses of more than 20 levels at the edges of rows, and faint edges in the picture of what was left over. What is left now is a pattern of faint slanting stripes of up to 0.9 levels.
- **Control:** with the chart from MOTH 0 alone, 149 of 891,668 frames of MOTH 55 miss by more than 8 levels. Read 200,000 frames too late, 885,551 do.
- **Rival:** a picture hidden in the order of the colors would show as misses that lie together. The longest run above 8 levels in any video is under two seconds.
- **Could not see:** differences within the usual miss of up to 3 levels; the stray dots inside the frames, which the average removes; the cause of the stripes.
- **Raw results:** `every_frame.txt` and `output.txt` in `analysis/moth-page/walk/`

### Do the last three MOTH videos follow the formula?

One formula predicts every color in MOTH, but the last three videos had not been checked. This test found that they follow the formula as well, so nothing unexpected is in them.

**Question:** is there anything unexpected in [[moth|MOTH]] 52, 53 or 54?

- **Date:** December 23, 2026. **Status:** Repeated. Identical.
- **Inputs:** list `moth-last`, 14 files.
- **Method:** learn the color chart from MOTH 0 to 10, predict the last three, and try again from the wrong moment for comparison.
- **Run:** `python3 -I analysis/ramps/moth_last.py`
- **Result:** no. The average miss is under 3 levels, and 13 to 46 of 500,000 colors miss by more than 8. From the wrong moment all of them do.
- **Could not see:** anything fainter than about 3 levels.
- **Raw results:** `analysis/ramps/results/moth-last.txt`

### Is POINT half of a ball, and do its colors follow a path? <span id="is-point-half-of-a-ball-and-do-its-colours-follow-a-path"></span>

A ball was fitted to the colors of POINT. They form about half of a rough, thick shell, and each clip is close in color to the one before.

**Question:** what shape do the colors of [[point|POINT]] make?

- **Date:** December 23, 2026. **Status:** Repeated.
- **Inputs:** the 3,250 clips held, and the community's flat picture, which has all 5,804.
- **Method:** least squares fit of a ball. Count the clips on each side of its center, and compare the step to the next clip with random pairs.
- **Run:** `python3 -B analysis/twitter-pages/draw.py WORK`
- **Result:** radius 89 levels, with the middle 90% of the clips 65 to 111 from the center, and 92% on one side of it. The middle step is 5 levels, against 99 between random clips.
- **Could not see:** whether another rounded shape fits better. Only a ball was tried.
- **Raw results:** `analysis/twitter-pages/draw.txt`

### Is POINT a list of faces from Blender's Remesh?

The colors of POINT were compared with the order in which Blender's Remesh tool lists its faces. They follow Remesh, but the depth of 6 and the completeness stated here were wrong and are corrected by [[test-log-colours#which-object-did-blenders-remesh-turn-into-point|a later test]].

**Question:** in what order are the 5,804 colors of [[point|POINT]] listed?

- **Date:** December 23, 2026. **Status:** Very likely. Two strict criteria were not met, and a true list fails them in the same way. Run once.
- **Inputs:** the community's picture of POINT, 5,804 of 5,819 numbers. Blender 2.79b, run.
- **Error in the input:** the middle of the 44 colors of each clip was used, as if a clip held one color. The clips hold 44 different places. With all of them, the depth is 5, followed by two subdivisions, and the list is cut off before its end.
- **Method:** criteria were written first. A cube, its turn and its three sides were fitted on half of the boxes and tested on the other half. Every place was then put on an edge of the grid with rising numbers, at four depths and in five orders.
- **Run:** `point_tree.py`, `point_grid.py`, `point_ball.py`, `last_checks.py` in `analysis/blender-steps/`
- **Result, blind part:** 2.09 on the boxes not used. Ten smooth paths give 0.28 to 0.84, and POINT backward 0.61. The three free sides came out equal (4.4, 4.5, 4.4).
- **Result, grid:** at depth 6, 91.5% of the places not used in the fit lie within one box in rising order; at depths 4, 5 and 7 it is 36.9%, 80.3% and 68.7%. Over all places, the best other order gives 77.5%.
- **Result, ends:** the first colors stand at 5% of the whole order and the last at its end.
- **Controls:** a rough ball made by this project with Blender 2.79b's own Remesh, with noise added: 93.9 to 88.8%, best other order 83.5 to 79.4%.
- **Second check:** `lead_planes.py`, written apart from the others, fits three free planes at right angles to windows of 400 colors. Of the last 400, 80% of those not used in the fit lie within 3 levels of a plane, as the end of a Remesh list requires. In nine other windows it is 29 to 54%.
- **Changed after looking:** the search distance was reduced from 1.5 boxes to 1 after a fault.
- **Failed checks:** 95% placed; three times as many places left out by the nearest rival (2.3 times). The idea that half of a whole ball was removed failed.
- **Could not see:** the object before Remesh, or single missing faces. Another program with the same tables would give the same list.
- **Raw results:** `CHECKS.txt` and the `point_*.txt` files in `analysis/blender-steps/`

### Which object did Blender's Remesh turn into POINT?

The object was not found. POINT holds 44 colors in each clip, not one, and they are the corners of a Remesh surface at depth 5 that was then subdivided twice.

**Question:** which object was put through Remesh to make [[point|POINT]]?

- **Date:** December 23, 2026. **Status:** Object not found. Steps from Remesh on: settled for depth and subdivision, very likely for the Sharp mode. Run once.
- **Inputs:** the community's picture of POINT, all 255,376 known pixels; two saved clips checked frame by frame and the first color of all 3,250. Blender 2.79b, run.
- **Method:** criteria were written first and replaced, with date, when the 44 colors were seen. Faces were read from groups of six colors and larger faces from groups of 16. The larger faces were fitted to Remesh's order on half of the list and tested on the other half. The full and empty grid corners were then compared with objects made by this project.
- **Run:** the commands in `analysis/point-source/run.sh`. The file was put together afterward and has not been run from start to end.
- **Result, faces:** 99.0% of the groups of six read 1 2 3 3 4 1; at any other start at most 14.3%.
- **Result, order:** at depth 5, 0.23% of the larger faces not used in the fit are left out; at depths 4, 6 and 7 it is 52.3%, 6.2% and 31.3%. The best other order leaves out 12.6% in the position fitted for Remesh. With a [fit of its own](/wiki/file/analysis/point-page/orders.txt), the best of five other orders leaves out 12.2%.
- **Result, surface:** 2,672 larger faces, of which 2,667 were sent whole. The full list needs 5,830 clips; the series has 5,819 numbers. One group of 16 small faces was left out at first; [[test-log-colours#where-do-points-16-left-over-small-faces-belong|it belongs to a small box]].
- **Result, object:** 28,368 objects in 48 turns. The best agreement in the expected turn is 0.27, where 0.90 was asked.
- **Controls:** lists made by this project in three modes were read back with at most 1 wrong grid corner. With the right seed and a thickness up to 14% off, the blurred score is at least 0.91; wrong seeds reach 0.69, POINT 0.70.
- **Second check:** `lead_faces.py`, written apart from the others. From the picture, 97.8% of the groups of six have equal 3rd and 4th and equal 1st and 6th colors, and at most 6.5% at another start. In two saved clips the color changes at every third frame, and their 44 colors lie in the picture at one number each, with a miss of 0.3 to 0.4 levels. Later [all 3,250 saved clips were read](/wiki/file/analysis/point-page/read_clips.txt): every one changes at every third frame, and 99% of 143,000 colors differ from the picture by one level at most.
- **The same groups in STEM:** `lead_groups.py` measures whether every 16th step is a jump, in stretches of 2,000 squares. In the discs that step is 5 to 14 times the middle one, except where a stretch holds mostly disc 4 or an edge. In the lump and in the rest of the ball it is 1.23 times at most, as at group lengths that are not possible. Those two parts were not subdivided last.
- **Changed after looking:** the premise of 5,804 faces at depth 6, from an earlier test, was withdrawn.
- **Failed checks:** the object's length (26 boxes, 28.8 asked); a search for random selections by direction, which also failed on its own control.
- **Could not see:** thin walls between grid corners, Solidify with other options, or tools such as Screw before Remesh.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/point-source/`

## STEM

### Do the 3D models of POINT and DUAL share a part?
No shared part was found. At any size from 0.58 to 1.73, turned, mirrored or stretched, the two models agree no better than unrelated shapes do. mnat had found the same for whole copies. Two halves of one object that have no piece in common would not have been noticed.

**Question:** do the 3D models of [[point|POINT]] and [[dual|DUAL]] show one object, or do they share a part?

- **Date:** December 25, 2026. **Status:** run once, in both directions. Criteria were written before the run on the real pair.
- **Inputs:** `analysis/point-source/` (2,672 larger faces of POINT, subdivided twice) and the 591,361 raw colors of DUAL's ten videos. Both are reduced to one point in each box of 2 levels. For comparison: the points of CULLET, FOND, SLIM, STEM, BREADTH, DIAGONAL, LOCUS and FEND, and 12 shapes made here.
- **Method:** eight pieces with a radius of 50 levels, and the whole, are cut from one model and looked for in the other: 1,200 turns, plain and mirrored, seven sizes, three stretches along blue, every position. The best 63 places are fitted finely. The score is the share of each surface that lies near the other one, the smaller of the two. The middle score of the same piece in the unrelated shapes is subtracted.
- **Run:** `solids.py` in `analysis/mnat-round15/`; the picture is by `figure.py`
- **Result, pieces of POINT in DUAL:** 0.140. The highest unrelated shapes reach the same 0.140 (FEND) and 0.117 (CULLET). Known cases, which contain half of POINT, reach 0.406 to 0.510 in 18 of 20 cases.
- **Result, pieces of DUAL in POINT:** 0.122. Unrelated: 0.148 (FEND) and 0.122 (CULLET). Known cases: 0.258 to 0.431.
- **Result, whole:** POINT in DUAL agrees by 0.540, where six unrelated shells and reliefs reach up to 0.671. DUAL in POINT agrees by 0.673, above the highest unrelated shape (0.603). No criterion was set for this measure alone, and it has no known cases.
- **Controls:** 19 of 20 and 10 of 10 known cases lie above every unrelated shape. They were turned freely, half of them mirrored, resized, partly stretched, resampled and joined to another shape.
- **Tool steps:** both went through Blender's Remesh, but differently. POINT has a coarse grid tilted against the color axes, sharp edges and two subdivisions. DUAL has a finer grid along the axes and was then simplified with Un-Subdivide.
- **Failed checks:** the first search preferred the smallest pieces and was replaced after a trial on one known case. One known case (0.117) was missed.
- **Could not see:** two parts of one object without a common piece of this size, a shared part much smaller than a radius of 50 levels, and a bend.
- **Raw results:** `CHECKS.txt` and `solids.txt`

::image analysis/mnat-round15/point-in-dual.png | Four slices through the best agreement of a piece of POINT (orange) with another shape (blue). Top: DUAL. Bottom: a test shape that contains half of POINT

### Where do POINT's 16 left-over small faces belong?
They are very likely one side of a small closed box, one of the model's 11 separate pieces. This project's own matching had left them out. They are not a further object, a repeat or an effect of lost clips.

**Question:** one group of 16 small faces of [[point|POINT]] had no place on the recovered surface. What is it?

- **Date:** December 24, 2026. **Status:** Very likely. Run once. Criteria were written first, in four sets; the last was written after seeing the figures of the third, with the same percentages.
- **Inputs:** the community's picture of POINT, and the surface recovered in [[test-log-colours#which-object-did-blenders-remesh-turn-into-point|the test before]]. The group is the 282nd larger face, small faces 4,497 to 4,512, clips 613 to 615. No clip below 2562 is saved.
- **Method:** the group was compared with the calculated face, with the colors of its neighbors and with all other groups. Then the six groups of its box were laid on the six sides in all 720 orders. Counted were the points shared by two or three sides at which all colors are equal.
- **Run:** `python3 -B analysis/point-page/sixteen_left.py` and `sixteen_box.py` in the same folder
- **Result, neighbors:** 16 of 16 outline points have exactly a neighbor's color; for unrelated faces the average share is 0.07.
- **Result, order:** 90.9% of 44 shared points are equal in the order of the list. Two other orders describe the same box turned around. The best of the remaining 717 has 43.2%.
- **Result, rivals:** the nearest other group is 2.0 levels away, in the same box. No color is missing; the nearest missing number is 912.
- **Cause:** two sides of the flat, slanted box face the wrong way, which `state.py` charges as an error. The right places cost 12.8, leaving a group out 12.4.
- **After the correction:** all 2,667 larger faces sent lie on the surface in the order of the list. The corners lost with the 15 missing clips are 33, not 42.
- **Controls:** five other boxes have 88.6 to 100% equal points, and 43.2 to 50.0% in the best other order. The group moved by 5 levels, and another group in its place, have 0 of 16.
- **Failed checks:** the first position (2.11 levels, limit 1.44) and the first order; the exchange of the two opposite sides (1.32 times the distance, 1.5 asked); 90% equal points in two control boxes. The first form of the equal-color mark overlooked that a box can be turned around. The guess that the box is inside out was wrong.
- **Could not see:** the clips themselves, and so any error in the picture's colors for these numbers.
- **Raw results:** `CHECKS.txt`, `sixteen_left.txt` and `sixteen_box.txt` in `analysis/point-page/`

### Is STEM's shape BREADTH's, and is any other shape sent again turned?

**Later result, December 24, 2026:** SLIM's colors return turned by 52.5 degrees, with [[test-log-colours#are-slims-points-the-corners-of-one-joined-surface|real differences of about 14 levels]], not only noise.

STEM and BREADTH both draw discs in space, so this test asked whether they are one object, and found that they are not. The same search found that SLIM 3 is SLIM 0 turned by 51 degrees.

**Question:** is [[stem|STEM]]'s shape the same object as [[breadth|BREADTH]]'s? Does any other video send one 3D shape more than once, turned?

- **Date:** December 23, 2026. **Status:** Run once. The [[slim|SLIM]] result was confirmed by a separate program working from the videos.
- **Inputs:** 377 color lists in `viewer/composites/` (one-offs, series, clips, and the joined BELT, BRINE and BROTHER lists), of which ten are too short or of one color.
- **Method:** a turn keeps the distances between points. Distances between fixed pairs of points were compared at every other place. A turn was then fitted on half the points and scored on the other half. For STEM and BREADTH, the angles, outlines, order and path were also compared.
- **Run:** `order.py`, `inside_compare.py`, `search.py`, `between.py`, `linked.py` and `slim.py` in `analysis/turned-shapes/`, from the project folder
- **Result, STEM and BREADTH:** not the same. Three BREADTH discs cross at 60 degrees, and no three of STEM's do. STEM's discs score 0.33 to 0.37 in BREADTH, where STEM's own rounds score 0.98 and unrelated shapes 0.40 to 0.51.
- **Result, inside one video:** only STEM.
- **Result, between videos:** LOCUS's eight pieces, already known, and SLIM 3, which is SLIM 0 turned 51 degrees with noise on both.
- **Second check:** `slim_check.py` read the colors from the saved videos again and compared all six pairs of SLIM videos at 41,203 offsets. SLIM 0 and 3 score 269 at 5,850 frames. Nothing else scores above 21.
- **Correction, December 24, 2026:** this search asked for positions that agree after one turn. SLIM 1 and 2 hold the same shape with the points at other places, [[test-log-colours#do-the-four-slim-videos-send-one-list-again-and-again|as a later test found]]. The turn of SLIM 3 begins at 3:15.
- **Coincidence ruled out:** STEM's third round is also turned by 51 degrees, but about a different axis, 74 degrees apart as turns.
- **Changed on the way:** the criteria were written first, in `CHECKS.txt`. The first method missed LOCUS because of near-black frames, and was mended on LOCUS and rerun. SLIM was not predicted, and `linked.py` was written after it appeared.
- **Could not see:** copies shorter than 1/64 of a video, at another speed or in another order. MOTH was not searched at every place between videos.
- **Raw results:** the `.txt` files in `analysis/turned-shapes/`

::evidence analysis/turned-shapes/slim_check.py | the separate check of SLIM
::evidence analysis/turned-shapes/search.py | inside each video
::evidence analysis/turned-shapes/between.py | between videos

### Are STEM's discs subdivided squares from Blender?

STEM's 3D shape contains flat round discs. This test asked whether they are a simple starting shape of the 3D program Blender, and found that they are: a square, rounded by five subdivisions and listed in the order used by Blender 2.78.

**Question:** are the parts of [[stem|STEM]] simple Blender shapes after subdivision, listed in Blender's order?

- **Date:** December 23, 2026. **Status:** Settled for the order of the discs, 34.0% of the shape. The ball and the lump are not explained.
- **Inputs:** the raw colors of [[stem|STEM]] and [[breadth|BREADTH]] 1. The source code of Blender 2.78, read only. Blender 4.2.23 from PyPI, run.
- **Method:** the first criteria were written before any program was run. A square was subdivided five times and listed in the order of Blender 2.78. It was laid on each disc, averaged over three rounds, with one turn, one shift and one scale, and all 1,024 places were compared in order. Fifteen other shapes and orders had the same fit.
- **Run:** `sh analysis/stem-blender/run.sh WORK BLENDER_PYTHON PYTHON`. The file was put together afterward and has not been run from start to end.
- **Result:** seven discs of 2,176 faces agree to 1.04 to 1.15 times the noise. Other orders are 9 to 14 times worse on the largest disc. The 128 faces around the rim follow the order of Blender's extrusion. Blender 4.2.23, given the square in the 2.78 order, returned the disc's order in 800 of 800 runs apart from where the rim starts, and the whole list in 4.
- **Disc C:** the same disc after Blender's Remesh, at depth 5 and scale 0.9, has 1,446 faces, as C has. All are in order, at 1.34 times the noise.
- **Also found:** the seven large squares are sent once, before the first round. Each group of six frames is two triangles, corners 1 2 3 and 3 4 1.
- **Second check:** `lead_check.py`, with its own subdivision, tried the square at every start in the round. It found the same discs without being told where they are, and explains up to 98.7% of the spread of a disc. A plain order of 32 rows explains 29.3% at best, and shuffled places 0.9%.
- **Controls:** BREADTH and other parts of STEM were refused. A disc made here with the same noise was found.
- **Changed after looking:** extrusion replaced the Solidify modifier, which did not fit. The Remesh test and the averaging of five discs were added.
- **Failed checks:** the averaged discs differ from the model by more than chance (chi-square 2.95, and 1.69 after a correction, limit 1.3). About 0.8 levels are missing after every jump, in discs of all sizes. A circle filled in the same order fits only 3 to 8% worse, so the outline is less certain than the order. The ball and the lump did not meet the criterion for Remesh's order.
- **Could not see:** the starting shapes of the ball and the lump, why the seven squares are there, or Blender 2.78 itself running.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/stem-blender/`

::image analysis/stem-blender/stem-blender.png | Above: one side of a square subdivided five times, calculated (left), and disc F of STEM, averaged over three rounds (right). Below: the thickened disc after Blender's Remesh (left) and STEM's disc C (right). Each dot is one face, darker the later it is sent. The colors are added. The 3D viewer shows [the upper pair](/3d#models/stem-disc-order@0,0,1.8)

### Which version of Blender's cube is in STEM?

New cubes in Blender list their faces differently up to 2.77a and from 2.78 on. STEM's half cube has the later list.

**Question:** does the half cube of [[stem|STEM]] have the face list of Blender 2.77a or that of 2.78?

- **Date:** December 23, 2026. **Status:** Settled between these two lists. Run once.
- **Inputs:** STEM's squares 25,727 to 29,054, averaged over three rounds. Both cubes typed into Blender 2.79b.
- **Method:** the criterion was written first. All six halves of both cubes were subdivided three times, thickened four times and compared in order after one turn, shift and scale.
- **Run:** `cube_version.py`, then `cube_version_score.py`
- **Result:** the list of 2.78 misses by 0.795 levels, 1.22 times the noise. The best half with the older list misses by 1.687, 2.59 times.
- **Result, first 192 squares, which the thickness does not move:** 86.8% of the positions explained, against at most 44.2% for the older list. With mirror images allowed, as in [another run](/wiki/file/analysis/blender-versions/stem_cube.txt), the figures are 86.9% and 60.1%.
- **Control:** the typed cube of 2.78 equals the cube that 2.79b adds itself.
- **Failed checks:** the eighth unit still misses, at 1.16 levels.
- **Could not see:** 2.78 from 2.79. Versions 2.77a and 2.78 were not run. The thickness of 1.41 had been found with the later list.
- **Raw results:** `cube_version.txt` and `first192.txt`

### Is part of STEM's ball a cube cut in half?

About a third of STEM's shape was known to be discs made in Blender, and the rest was unexplained. This test found that the first part of the ball is very probably half a rounded cube, thickened four times.

**Question:** by which Blender steps were the parts of [[stem|STEM]] made that are not discs?

- **Date:** December 23, 2026. **Status:** Very likely for 3,328 faces, 6.8% of the shape. With the discs, 40.8% is explained. The repeats were confirmed by a second program, the half cube was not.
- **Inputs:** the raw colors of STEM and [[breadth|BREADTH]] 1. Blender 4.2.23 from PyPI, run. The face order of Blender 2.78, from its source code.
- **Method:** criteria were written first. Distances between corners were measured by multiplying differences from separate rounds, so that noise cancels. A cube was subdivided three times, its upper half was removed, and the rest was thickened four times by Blender's Solidify modifier. The 3,328 faces were compared in order with groups 25,727 to 29,054, after one turn, one shift and one scale.
- **Run:** `sh analysis/stem-ball/run.sh WORK BLENDER_PYTHON PYTHON`
- **Result:** the miss is 0.81 levels, 1.22 times the noise, and 83% of the positions are explained. One thickness serves all four steps: 1.41 times half the cube's side. Chosen on one half of the list, it explains 81% and 86% of the other.
- **Copies:** the part is eight units of 416 faces. Units 2, 3 and 5 are the same points, and so are 4, 6 and 7. Repeated thickening gives exactly this.
- **Second check:** `lead_units.py` compares the eight units in the raw colors of each round, with nothing turned or fitted. It finds the same two sets of three in all three rounds. Its control, sliding a unit by one face, says little, because neighboring faces lie close together.
- **Controls:** an object made here with the same noise was recovered. Shuffled faces, other parts of STEM and BREADTH reach 0.1%, 3.4% and 1.0%.
- **Changed after looking:** the half cube was proposed after the order inside the units had been seen, and written down before the model was made.
- **Failed checks:** rivals with nearly the same places, such as the upper half of the cube, are 1.6 to 1.95 times worse; the criterion was 2. Unit 8 alone misses by 1.7 times its noise. None of 984 Remesh settings gives the number of faces of the lump or of the rest of the ball. The seven large faces fit no disc.
- **Could not see:** how the small faces of the rest of the ball are joined. Sides this short do not survive the video, as a disc of known shape shows.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/stem-ball/`

### Do STEM's five rings start on the edge of the half cube?
Not known. The method placed only 6 of 8 rings of known origin with the certainty required, where all 8 were demanded. It was stopped there and not applied to the five rings.

**Question:** do squares 29,055 to 29,214 of [[stem|STEM]], five rings of 32 faces, start on the open edge of the half cube, which also has 32 sides?

- **Date:** December 26, 2026. **Status:** not settled. The test ended at its controls, run once.
- **Inputs:** the colors of STEM, `viewer/composites/one-offs/stem.rgb`, rounds 1 to 3. The fourth round ends before this part.
- **Method:** criteria were written first. The half cube was calculated again without Blender (3,328 faces, miss 0.807 levels, 1.22 times the noise, as recorded) and laid on its own squares only. The 32 middles of one side of a ring are then laid one to one on the 32 edges of the half cube, with no free turn, shift or scale and with the order left open. After four thickenings the open edge exists in eight different places, with radii from 0.6 to 3.7 levels, and all were allowed.
- **Criteria:** a miss of at most 2.0 times the noise, reached by at most 1% of 1,000 half cubes turned at random and moved by 2 levels, and each later ring starting where the one before ends.
- **Run:** `PYTHON -B analysis/stem-rings/half.py`, then `rings.py known` and `rings.py gate` in the same folder. PYTHON needs numpy and scipy. The last takes two and a half minutes.
- **Result:** none for the five rings. Their squares were not measured, so another test can still be written without knowledge of the outcome.
- **Controls:** the eight known rings are the rims of the half cube's own blocks. All miss by 1.00 to 1.40 times the noise, but for two of them a moved half cube does as well in 2.2% and 1.5% of the cases. Of 20 calculated strips of five rings with the errors of the video, 20 were found on the edge. Of 20 strips placed elsewhere, none was accepted, and of 200 other stretches of STEM, none.
- **Failed checks:** the known rings, 6 of 8. The first plan had asked for a miss of at most 1.3 times the noise and for controls three times worse. Six of the 16 sides of the known rings miss by more than 1.3 times, so this was replaced before the controls were run.
- **Could not see:** the edges are hardly larger than the noise of a side, 0.7 to 1.2 levels. A row of faces next to the edge could not be told from the edge. A ring that was attached to an earlier or later state of the object would not be found.
- **Raw results:** `CHECKS.txt`, `known.txt` and `gate.txt` in `analysis/stem-rings/`

### Do STEM's seven squares or five rings come from a Blender shape and a few steps?
No shape on the list tried gives the squares or the rings. Whether the rings are an edge pulled out five times stays undecided.

**Question:** parts of [[stem|STEM]] are [[test-log-colours#are-stems-discs-subdivided-squares-from-blender|subdivided squares]] and [[test-log-colours#is-part-of-stems-ball-a-cube-cut-in-half|half a cube]] from Blender. Do its seven large squares and its five rings also come from a standard shape and a short series of steps?

- **Date:** December 27, 2026. **Status:** run once, with criteria written first.
- **Inputs:** STEM's rings, the average of three rounds, and its squares, which are sent once. Blender 2.78c, run.
- **Method:** Blender 2.78c made 23,395 different lists of faces from 24 starting shapes and up to three steps each. They were compared with STEM's faces in order, turned, shifted and scaled. The limit was a miss of 1.5 times the noise.

| Part | Smallest miss, in multiples of the noise | Same search on shuffled parts |
| --- | --- | --- |
| Seven squares, turned, shifted and scaled | 22.7 | 21.5 to 24.4 |
| Five rings, as part of a whole list | 3.41 | none within the limit |
| Five rings, as an open edge pulled out five times | 1.77 | 3.26 at best |

- **Controls:** a disc of STEM was found again at 1.06 times the noise, and two sets of planted squares at 0.93 and 1.02.
- **Pulled-out edge:** undecided. A check added after the result showed that this test also refuses three of the eight known edges of the half cube.
- **Could not see:** longer series of steps, other settings, corners moved by hand, imported objects, and lists of more than 6,000 faces.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/blender-steps/squares-and-rings/`

### Is the rest of STEM's ball a Remesh list?

The 19,824 small squares of STEM's ball were tested against the order of Blender's Remesh. They fit it if the object was narrower in two directions when it was remeshed, and was stretched afterward.

**Question:** which tool listed the small squares of [[stem|STEM]]'s ball and lump?

- **Date:** December 23, 2026. **Status:** Ball: likely to very likely. Lump: not settled. Run once.
- **Inputs:** STEM's rounds, turned back and averaged. Blender 2.79b, run.
- **Method:** criteria were written first and added to after each result. The boxes of Remesh were given three free sides, chosen on half of the boxes and tested on the other half.
- **Run:** `gain.py`, `tree.py`, `treefit.py`, `squeezed.py`, `last_checks.py` in `analysis/blender-steps/`
- **Result, ball:** sides of 5.7, 28.6 and 22.7 levels give 0.89 on the boxes not used, equal sides 0.64. The squares on the three middle planes number 350, 1,275 and 1,108.
- **Result, lump:** 0.64, against 0.32 to 0.41 for smooth paths. The first cut gives 0.51, where 1.0 was asked.
- **Controls:** an object made by this project and remeshed in 2.79b: squeezed four times first, 0.94 against 0.53; not squeezed, equal sides (1.18). Five smooth paths: at most 0.56.
- **Changed after looking:** the first score rewarded a single box and was replaced. The unequal sides were proposed after a plot. Flat sheets seen in the ball were steps of the video's colors, and that look was withdrawn.
- **Failed checks:** equal sides at the second cut; 1.5 times better than equal sides (1.4); none of 3,048 sources has the right number of faces. A second search for the source ended in a crash and saved nothing.
- **Could not see:** the object before Remesh, the exact depth, and the exact sides.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/blender-steps/`
