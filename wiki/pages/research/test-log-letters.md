---
title: "Test log: letters and numbers"
tags: [speech, voice says letters or numbers, chosen at random, in the 2022 answers, method]
order: 4
section: test-log
summary: How to repeat every test on the spoken letters, the numbers in the titles, and random number generators.
filter: Filter the tests on this page
---
Part of the [[test-log]], which explains the status words. Commands run from the project folder ([[downloading#local-paths|the public files that stand for its paths]]) unless an entry says otherwise.

**WORK** is a folder of your choice outside the project. Make it with `bash analysis/work-folder.sh WORK`, or `bash analysis/work-folder.sh WORK videos` where an entry says it needs the videos (7 GB). The older scripts have the path of a temporary folder inside them. This makes copies that point to WORK.

**Short videos** means the list `short-videos`: the archive of 77,417 first-channel videos, and the tables made from it. The first search used the first version of `videos.csv`. Later versions filled in some labels and times, but not the letters of the letter seasons. WORK holds the first version.

**Saved again** means the output of the second run, in `analysis/log-checks/outputs/`.

## The letters

### Do NIL's letters hold a text in a fixed public form?
No. The cause was found in the same work: [[test-log-letters#did-a-random-number-generator-pick-the-characters-of-nil-point-lee-el-and-ria|a generator drew them]].

**Question:** do the letters of [[nil|NIL]] differ from evenly random letters as plain, reversed or shifted text would, or numbers read as bytes?

- **Date:** December 25, 2026. **Status:** run once.
- **Inputs:** `transcripts/nil.txt` with 19 blanks filled from saved clips; the other transcripts; the poem; 103 titles and known words.
- **Method:** counts, equal signs at up to 3,000 places, pairs, returning stretches, 396 readings scored for English (both directions, every shift, atbash, pairs of digits), known words, and base 26, 32 and 36 as bytes. Each for the first 949 numbers and for the whole.
- **Run:** `nil_letters.py` in `analysis/nil-letters/`
- **Result:** nothing. The best English score is 15.8, where 21.6 is needed. A passage of 30 letters would have been found in 91% of cases, one of 20 in 57%.
- **Titles:** the letters of April 10 have no link to the first eight numbers of the generators that gave the titles.
- **What changed:** a stretch read backward was first compared with itself. This was mended after the first run.
- **What the test shows about such tests:** every one of these letters is determined by the generator, and all the tests for order passed them as random.
- **Raw results:** `results.txt` and `CHECKS.txt` in `analysis/nil-letters/`

### Do the marks in PORT's bottom rows say something?

The top row of PORT says "help me", one pixel a bit. The bottom left corner holds marks that the community read by eye as "5 T 1 1 S S 5 1". This test tried the top row's code and small drawn characters on the last twelve rows. Neither gave text.

**Question:** do the marks in the bottom rows of [[port|PORT]] contain text, by the code of its top row or as drawn characters?

- **Date:** December 24, 2026. **Status:** Repeatable.
- **Inputs:** the video PORT, 110,224 frames without the repeats, 332 to a row. `analysis/shared-sources/set.npz` for the other pictures. 212 console fonts of the package kbd.
- **Method:** list the pixels of the last 12 rows. Decode every row as ASCII at every start, with 7 and 8 bits, both polarities, both bit orders, both directions, with and without a separator, and six ways of making 0 and 1. Compare with rows 1 to 319 and with the last 12 rows of the other pictures. Look for exact copies of 1,259 glyphs.
- **Run:** `sh run.sh PORT_VIDEO SCRATCH_FOLDER` in `analysis/port-bottom/`
- **Result, marks:** nine pixels of row 331 interrupt a purple strip in columns 0 to 63 of rows 327 to 331: columns 1, 15, 19, 37, 42, 46, 56, 59 and 62. They belong to ten upright lines; the tenth, column 33, ends one row higher.
- **Result, bits:** none. The top row's rule gives "help me" in row 0 and nothing in any other row. The longest run of plain characters in the bottom rows is 10, against 16 in rows 1 to 319. In the strip it is 5, against 9 in pieces of the same width.
- **Result, characters:** no exact glyph, in the bottom rows or in the comparison. "5T11SS51" fits no better than other strings: 17.6% and 34.8% of 2,000 fit as well, in the two usable fonts.
- **Result, rivals:** the strip does not continue the rows above, does not lie at the end of the video, and shows no doubled pixels.
- **Second check:** separate code, run on the saved picture, finds the same nine columns, and text by the top row's rule in row 0 only.
- **Changes:** three ways of making 0 and 1 and the separate test of the strip were added after the pixels were listed and before decoding.
- **Could not see:** whole-row text without separators of about 16 characters or fewer, since other rows reach that by chance. Text of 5 characters or fewer in the strip. Smoothed, enlarged or slanted letters, fonts not on the machine, brightness values used as a code, and any cipher.
- **Raw results:** `CHECKS.txt`, `pixels.txt`, `bits.txt`, `glyphs.txt` and `structure.txt` in `analysis/port-bottom/`

::evidence analysis/port-bottom/run.sh | the whole test

### Does a picture speak as a Piet program or as bits of characters?
Nothing readable was found. Run as programs in Piet, 59 pictures put out no text, and the bits of their pixels read as characters show none.

**Question:** does a [[composites|composite]] or hidden picture speak when it is run as a Piet program, or when its pixels are read as the bits of characters?

- **Date:** December 25, 2026. **Status:** run once, after trials with four pictures that led to the changes named below.
- **Inputs:** the pictures of the list `shared-sources/set.npz` (single videos, panels, hidden pictures and seasons), and the four quarters of LOYAL. Every pixel is one block of a program.
- **Method, Piet:** an interpreter written from the public description of the language ran each picture for up to 20,000 steps, held in eight ways, with colors brought to the nearest of Piet's 20 or read strictly. 40 copies with pixels or rows in random order are the comparison. mnat had tried LOCK, piecat DELOCK in 2016.
- **Method, bits:** the red, green and blue values, the brightness and the three colors in turn give bits, read in rows and columns, forward and backward, with 7 and 8 bits, at every start. Counted is the longest run of letters, blanks and six marks. 40 disordered copies are the comparison. mnat had tried the top left quarter of LOYAL.
- **Run:** `piet.py` and `pixel_bits.py` in `analysis/mnat-round15/`
- **Result, Piet:** all pictures but one put out no row of printable characters. BRILL puts out 1,993 signs, all of them `<`, from a loop. That meets the criterion in form, but it is one sign and no text.
- **Result, bits:** no picture gives readable text. Five exceed all their disordered copies. BRINE's run is a repeated `U`, which is the pattern 01010101 of an even stripe. EL's 54, LOYAL bottom right's 18, BROAD's 15 and the 12 of a GOLDEN panel are strings of unconnected letters.
- **Controls:** 20 of 20 Piet programs made here were read. A sentence of 60 characters written into one bit layer was found in 61 of 63 pictures, missed in NIL and REVI.
- **Failed checks:** Piet programs with more noise were read in 17 of 20 cases; the noise was lowered to what a frame's mean has. With all printable signs 2 of 5 planted texts were missed; the set of signs was narrowed.
- **Could not see:** text of under about 20 characters, any cipher, the lowest bit of a value, which the video loses, and pixels grouped in blocks larger than one in Piet.
- **Raw results:** `CHECKS.txt`, `piet.txt` and `pixel_bits.txt`

### Ciphers and reading orders in the original letters

The voice in the original series says one letter or digit in each video. This test tried 2.3 million combinations of order and simple cipher, and scored each for English. The best result is what chance gives in that many tries, so no message was found.

**Question:** do the letters of the [[original-series|original series]] become English under a simple cipher, or in another order?

- **Date:** December 23, 2026. **Status:** Repeated. All three parts gave the same numbers.
- **Inputs:** short videos. Letters of seasons 2, 3, 4, 5, 7, 8, 11, 13, 14 and 16, and the short seasons 18, 19, 24 and 25. The 0/1 and digit seasons go to `bits.py`.
- **Left out:** the first 270 clips of season 7, which are only 0 and 1.
- **Method:** letters are read by upload, title, color and dot, both ways, then shifted, multiplied, subtracted from neighbors, or combined with about 40 keywords. `bits.py` tries Base32, Base36, Base64, Baudot, Bacon and plain bits. Each result is scored by how English its four-letter groups are.
- **Run:** in WORK/hunt/creator: `python3 -I sweep.py`, `python3 -I sweep2.py`, `python3 -I bits.py` (2 minutes or less each)
- **Comparisons:** 831,144 + 1,323,080 + 115,334 = 2,269,558.
- **Result:** nothing beyond chance. The best, `Lh55!-\n Gjf6j`, is as good as chance gives 0.94 times in that many tries.
- **Could not see:** single words, text with videos missing in the middle, proper encryption. The language model is saved, but the text it was trained on is not.
- **Later result, December 25, 2026:** the letters were read in the order of the file times. In [[test-log-original#which-results-rest-on-the-order-of-the-original-series|a better order]] about half of the neighbors in several large seasons are others, and this search has not been repeated in it.
- **Raw results:** `sweep1.log`, `sweep2.log` and `bits.log` in `analysis/hunt/creator/`

::evidence analysis/hunt/creator/sweep.py | the main sweep

### Dictionary words in the original letters

This test counted the English words that appear in the letters of the original series. There are as many as random letters would give, and none longer than seven letters. The words that people have spotted are therefore no sign of a message.

**Question:** do words of 5 to 11 letters turn up more than luck allows?

- **Date:** December 23, 2026. **Status:** Repeated, for the keywords. The other two parts ran again with different numbers, because the saved outputs came from an earlier version of the script.
- **Inputs:** short videos, letter seasons as above. 59,808 words from two spelling dictionaries, saved in `analysis/hunt/kept/dictionary/`, and names from the project.
- **Method:** count dictionary words in 25,004 orders and substitutions, 6,092 readings of every nth letter, 21,816 keyword readings and 732 readings in blocks. Compare with the count expected from even letters.
- **Run:** in WORK/hunt/letters: `python3 -I dictrun.py . orders`, then `. dec` and `. key`, then `python3 -I keyblk.py .` (4 minutes for the first, under a minute for the others)
- **Comparisons:** 53,644 readings.
- **Result:** as many words as chance gives, and none of 8 letters or more. In the orders: 61,812 five-letter words against 62,227 expected, 2,662 six-letter against 2,674, 105 seven-letter against 90. The same words repeat in related orders, so these are not independent.
- **What changed:** the old outputs still counted the 270 zero-and-one clips. They have 64,076, 2,971 and 106. The conclusion is the same.
- **Could not see:** words of four letters or fewer, or words with a letter missing.
- **Later result, December 25, 2026:** the readings follow the order of the file times. In [[test-log-original#which-results-rest-on-the-order-of-the-original-series|a better order]] only the words read straight on were counted again: seven of five letters or more, where 5.5 are expected.
- **Raw results:** `dict_*.txt` in `analysis/hunt/letters/` (first run), and `dict_orders.txt`, `dict_dec.txt` and `keyblk.txt` saved again

::evidence analysis/hunt/letters/dictrun.py | the word search

### Anagrams and special subsets

A message might be scrambled, or spelled only by special videos such as the black ones. This test looked for both possibilities. It found fewer long anagrams than luck predicts, and no subset spelled anything.

**Question:** do anagrams, or letters picked out by black pictures, round titles, prime titles, pauses and so on, spell anything?

- **Date:** December 23, 2026. **Status:** Repeatable. The first output was not saved.
- **Inputs:** short videos and the same dictionary.
- **Method:** anagrams of 7 to 12 neighboring letters. Then about 25 subsets of videos, each read in order and searched for words.
- **Run:** in WORK/hunt/letters: `python3 -I anag.py .` and `python3 -I special.py .`
- **Result:** 9 seven-letter anagrams against 10.7 expected, 1 of eight against 1.9, none longer. No subset spells anything.
- **Could not see:** subsets nobody thought of.
- **Later result, December 25, 2026:** in [[test-log-original#which-results-rest-on-the-order-of-the-original-series|a better order]] there are 10 seven-letter anagrams against 10.6 expected, and none of eight against 1.9.
- **Raw results:** `anag.txt` and `special.txt`, saved again

::evidence analysis/hunt/letters/special.py | the subsets

### Repeating keys and links between nearby letters

Many simple ciphers leave a rhythm in the letters. This test looked for one at every distance up to 3,000 letters. The strongest sign is no stronger than chance gives in that many tests.

**Question:** is there a repeating key, or a link between letters any distance apart?

- **Date:** December 23, 2026. **Status:** Repeated. Two runs of the final script agree. The older saved output came from a version that included the 270 zero-and-one clips.
- **Inputs:** short videos, seasons 3, 4, 5, 7, 8, 11, 13, 14 and 16, and all together.
- **Method:** chi-square for every period and every distance up to 3,000, on 26, 36 and 37 symbols, for sums and differences.
- **Run:** in WORK/hunt/letters: `python3 -I stats.py .`
- **Comparisons:** 100,044.
- **Result:** nothing. The strongest would turn up 1.6 times by chance in that many tests. The older output shows a stronger one (0.0009 times by chance), which came from those 270 clips.
- **Could not see:** keys longer than 3,000, or keys broken by missing videos.
- **Later result, December 25, 2026:** in [[test-log-original#which-results-rest-on-the-order-of-the-original-series|a better order]] the strongest result would turn up 0.35 times by chance. The pairs of direct neighbors are slightly more uneven than chance usually gives.
- **Raw results:** `stats.txt`, saved again. Older version: `analysis/hunt/letters/stats.txt`

::evidence analysis/hunt/letters/stats.py | the test

### The 0/1 seasons as bits

In three seasons the voice says only 0 and 1, as in computer data. This test read them as data in the usual ways. Nothing beyond chance came out, but all three seasons have lost videos, which would damage real data.

**Question:** do seasons 6, 9 and 10, which say only 0 and 1, hold data?

- **Date:** December 23, 2026. **Status:** Repeated, except the last step, which crashed the first time and now finishes.
- **Inputs:** short videos, seasons 6, 9 and 10.
- **Method:** runs, distances and periods, then reading as 5, 6, 7 and 8-bit characters.
- **Run:** in WORK/hunt/letters: `python3 -I bits.py .`
- **Comparisons:** 23,781 statistical tests, and 4,480 words found against that background.
- **Result:** nothing beyond chance. The words, such as VALOIS and KALMUK, are ordinary luck.
- **Could not see:** data with gaps. All three seasons have lost videos.
- **Later result, December 25, 2026:** in [[test-log-original#which-results-rest-on-the-order-of-the-original-series|a better order]] 91 words of five letters and one of six are found with 5-bit characters, against 99.5 and 4.8 expected. The conclusion is the same.
- **Raw results:** `analysis/hunt/letters/bits.txt`

::evidence analysis/hunt/letters/bits.py | the test

### Letters against color, dot and title <span id="letters-against-colour-dot-and-title"></span>

Each video has a letter, a color, a dot and a number. This test asked whether any of the others predicts the letter, and found that none does. The one strong effect is a sign that exact copies were dropped, and not a message.

**Question:** does a clip's letter depend on its color, its dot or its number?

- **Date:** December 23, 2026. **Status:** Repeated. Both full result tables came out identical.
- **Inputs:** short videos, through `analysis/layout/tab.npz` (color, dot and letter of each).
- **Method:** each season alone. Letters against color channels, dot place, title and its remainders, at small shifts. Then letters as addresses, masks and shifts of the picture.
- **Run:** in WORK/hunt/pictures: `python3 -I battery.py`, `python3 -I b2.py`. In WORK/hunt/letters: `python3 -I colgrp.py .`
- **Comparisons:** 3,975 + 23,015 = 26,990.
- **Result:** nothing. The strongest result in the first set would turn up twice by chance. One in the second is stronger (0.004 by chance in its group of 1,400): in season 9, videos with the same dot tend to say different things. That is the [[duplicates|dropped copies]] showing, not a message.
- **Could not see:** links that need the lost videos.
- **Later result, December 25, 2026:** in [[test-log-original#which-results-rest-on-the-order-of-the-original-series|a better order]] the strongest result in the first set would turn up 0.8 times by chance. The effect in season 9 is the same.
- **Raw results:** `battery_all.txt` and `b2_all.txt` in `analysis/hunt/pictures/`

::evidence analysis/hunt/pictures/b2.py | the larger set

### Letters in the straightened layouts

Some series draw a clear picture once space is left for lost videos. This test read the letters along, down and across those straightened pictures. The results are what chance gives.

**Question:** once gaps are allowed for, do letters line up along, down or across the picture?

- **Date:** December 23, 2026. **Status:** Repeated. Identical.
- **Inputs:** `analysis/layout/tab.npz`, `analysis/videos.csv`, the layouts in `analysis/layout/npz/`, and the word list `analysis/layout/kept/words.txt`.
- **Method:** 224 chi-square tests of letters against rows, columns and neighbors, then a word search in six directions.
- **Run:** `python3 -I analysis/layout/letters.py analysis/layout/tab.npz analysis/videos.csv analysis/layout/npz analysis/layout/kept/words.txt`
- **Result:** 9 tests below 5%, where 11 are expected. Six five-letter words against 8 expected, none longer.
- **Could not see:** anything that depends on the exact place of each gap. Gaps are placed only roughly.
- **Raw results:** `analysis/layout/letters.txt`

::evidence analysis/layout/letters.py | the test

### One series as the key to another

One series of letters could be the key that unlocks another. This test tried 1.8 million alignments, and also drew the letters as pictures. Nothing passed, although a message planted as a check was found easily.

**Question:** does one series' letters unlock another's? Do letters, turned into numbers, draw a picture?

- **Date:** December 23, 2026. **Status:** Repeatable. The first output was not saved.
- **Inputs:** `transcripts/retranscribed.csv`, `transcripts/original-unnamed-series.csv`, `transcripts/nil.txt`, `transcripts/point.txt`. Thirteen seasons, [[brill|BRILL]], [[nil|NIL]] and [[point|POINT]].
- **Method:** add or subtract two series at every overlap of 300 letters or more, and look for uneven results. Then treat letters as brightness and look for a row width.
- **Run:** `python3 -I analysis/transcription/b36.py .`
- **Comparisons:** 1,819,956 alignments.
- **Result:** nothing. The best scores 4.6, where 5.6 is needed. A planted 1,470-letter message scores 7.7, so a real one would show.
- **One loose end:** with 0 to 9 before A to Z, season 7 passes the picture test (9.8, where 4.5 is needed). That is its first 270 clips, which are all 0 or 1. Without them it scores 0.8.
- **Could not see:** messages much shorter than the planted one, or series not listed.
- **Later result, December 25, 2026:** the seasons were taken in the order of the file times, and this search has not been repeated in [[test-log-original#which-results-rest-on-the-order-of-the-original-series|a better order]].
- **Raw results:** `b36.txt`, saved again

::evidence analysis/transcription/b36.py | the test

### Dot positions as data

Each short video has a dot at some place, which could store a number. This test measured how the places are spread. They are as even as random places, so they carry no message that this test can see.

**Question:** do the places of the dots carry anything?

- **Date:** December 23, 2026. **Status:** Repeated for LOCK. For the seasons the first output was not saved.
- **Inputs:** `analysis/layout/tab.npz` for the seasons. The videos of [[lock|LOCK]] and [[relock|RELOCK]] in `one-offs/`.
- **Method:** test whether dots fall evenly over the places in the frame, and whether each depends on the one before, or on the title.
- **Run:** in WORK/hunt/pictures: `python3 -I dots.py`. In WORK/hunt/creator: `python3 -I dots.py`
- **Result:** even. LOCK's 12,176 clear dots score 1.002, where 1 is perfectly even. RELOCK's do not (9.6), but they crowd along the top row, which looks like compression. [[test-log-dots#do-the-stray-dots-of-the-long-videos-added-up-draw-a-picture-or-a-word|A later count]] confirms this: the crowding is in the WebM copy and not in the MP4.
- **Could not see:** very faint dots.
- **Raw results:** `dots.txt` and `lockdots.txt`, saved again

::evidence analysis/hunt/creator/dots.py | the LOCK dots

### Same picture, different letters

Some videos show exactly the same picture. This test asked whether they also say the same thing. They almost never do, although chance would give many such pairs, so exact copies seem to have been removed, probably by YouTube.

**Question:** when two videos have the same picture, do they say the same thing? Did YouTube drop exact copies?

- **Date:** December 23, 2026. **Status:** Repeated for the black videos and season 9. The first outputs were not saved, so this is checked against the wiki's numbers.
- **Inputs:** short videos. The season 9 check opens the videos themselves.
- **Method:** find pure black videos and list their sounds. In season 9, find videos whose decoded pictures are identical and compare their sounds.
- **Run:** `python3 -I WORK/hunt/blk.py WORK/hunt` and `python3 -I WORK/hunt/chk.py WORK/hunt` (needs the videos). Counts for every season: `python3 -I analysis/hunt/miss.py WORK/hunt`
- **Result:** season 11 has 35 black videos with 35 different sounds, all but 0 and 1. Those two are black in season 6, once each. In season 9, 124 pairs share a picture. One pair shares its sound, where chance gives 62.
- **Lost videos:** if only copies were dropped, season 9 lost about 158 of its white videos (131 to 185 by chance). A second figure, 174, assumed dots in 48 × 48 places only. The dots reach the outermost pixels in 93 white videos, where 90 are expected if all 50 × 50 places are used, so that figure is withdrawn. The wiki's "120 to 160", and its "70 to 100" for season 11, are not in any saved output.
- **Could not see:** where in the order the copies were.
- **Raw results:** `blk.txt`, `chk.txt`, `miss.txt`, `miss2.txt` and `dedupe.txt`, saved again

::evidence analysis/hunt/chk.py | season 9
::evidence analysis/hunt/blk.py | the black videos

### Exact copies in the whole channel

This test looked for videos that are identical to another in every bit of picture and sound. There is one pair where the dot can be seen, 20 pairs in season 12, and thousands on dark colors where the dot is hidden. The rest of the copies that chance predicts are missing.

**Question:** which videos are the same as another, bit for bit?

- **Date:** December 23, 2026. **Status:** Run once.
- **Inputs:** all 77,417 videos held of the original series and BRILL.
- **Method:** take the 24,585 that share season, sound, color and any visible dot with another. Decode every frame, and compare the frames and the sound track.
- **Run:** `python3 -B analysis/letters-page/copies.py WORK > analysis/letters-page/copies.txt` (10 to 20 minutes; its top says how to make WORK)
- **Result:** where the dot can be seen, one pair, in season 9. Season 12 has 20 pairs on pure black, where random picks would give about 39. Seasons 6, 7 and 17 have thousands on dark colors where no dot shows. BRILL has none.
- **Could not see:** whether the files were already identical when they were sent.
- **Raw results:** `copies.txt`

### How short a message would we notice?

A search that finds nothing only counts if it could have found something. This test hid English messages of known length in random letters and searched for them. A run of 30 to 40 letters would nearly always have been noticed.

**Question:** how long must an English message be for these tests to catch it?

- **Date:** December 23, 2026. **Status:** Run once.
- **Inputs:** *Pride and Prejudice*, and the letter model from the cipher search.
- **Method:** hide pieces of the novel among random letters. Score them as the cipher search does, and count how level the letters are.
- **Run:** `python3 -B analysis/letters-page/power.py W > analysis/letters-page/power.txt` (its top says how to make W)
- **Result:** in a season of 7,500, the search finds 39% of 20-letter pieces, 85% of 30 and 98% of 40. The counts notice 1,000 letters in 28,845 nearly always, and 500 one time in five.
- **Could not see:** messages with letters missing, or under a cipher that was not tried.
- **Raw results:** `power.txt`. The page's counts and pictures come from `draw.py` and `numbers.txt`.

### BRILL's picture against NIL's, and their letters

BRILL and NIL draw almost the same picture on two sites. This test asked whether they also say the same letters. The colors agree at 0.998, but the letters agree only as often as chance gives, so the letters were not tied to the picture.

**Question:** BRILL and NIL draw almost the same picture. Do their letters match?

- **Date:** December 23, 2026. **Status:** Repeated.
- **Inputs:** `analysis/layout/tab.npz`, the saved NIL page `analysis/tweets/nil.html`, and `transcripts/nil.txt`.
- **Method:** line up colors by number, then compare letters at that place and at every shift.
- **Run:** in WORK/hunt/pictures: `python3 -I nil.py`
- **Result:** colors agree at 0.998 with no shift. Letters agree in 154 of 5,939 places, about what chance gives. A later count up to number 6423 gives 163 of 6,159. No shift does better than luck.
- **Could not see:** NIL past 6,321, whose colors were not on that page.
- **Raw results:** `nil.txt`, saved again

::evidence analysis/hunt/pictures/nil.py | the test

### Two versions of the "0" and "1" sounds

Seasons 9 and 10 have two slightly different sounds for 0 and for 1, which could be a second, hidden signal. This test found that the version changes in long runs and follows nothing in the videos. A change in YouTube's own processing explains it best.

**Question:** seasons 9 and 10 use two slightly different recordings of 0 and 1. Is that a hidden bit?

- **Date:** December 23, 2026. **Status:** Repeatable. The first output was not saved.
- **Inputs:** short videos, seasons 6, 9 and 10. The version is told by the fingerprint of the sound.
- **Method:** compare the version with the character, brightness, pauses and time.
- **Run:** in WORK/hunt/creator: `python3 -I var.py` and `python3 -I var2.py`
- **Result:** unrelated to character (39.6% and 40.3%), brightness or pauses. The versions come in long runs, and the share drifts from hour to hour. That fits YouTube changing its encoder.
- **Could not see:** a slow signal in the drift itself.
- **Raw results:** `var.txt` and `var2.txt`, saved again

::evidence analysis/hunt/creator/var2.py | the test

### A message in EL, RIA, LEE or April 10

Four series posted on Twitter had never been fully transcribed. This test transcribed every saved clip and looked at the letters. They are spread and repeated as random letters would be. The cause was found later: [[test-log-letters#did-a-random-number-generator-pick-the-characters-of-nil-point-lee-el-and-ria|a generator selected them]].

**Question:** what do the saved clips of [[el|EL]], [[ria|RIA]], [[lee|LEE]] and [[april-10|April 10]] say, and is there a pattern?

- **Date:** December 23, 2026. **Status:** Repeated. EL and RIA were transcribed again with identical results, and the counts were run again for all four.
- **Inputs:** list `twitter-clips`. Unpack the archive in it and use its Twitter folder. 1,394 EL, 214 RIA, 7,653 LEE and 932 April 10 clips.
- **Method:** match each clip against the 36 known sounds. Then count letters, and how often a letter follows itself.
- **Run:** `python3 -I tools/transcribe.py "FOLDER/RIA series" OUT.csv` for each, then `python3 -I analysis/log-checks/repeats.py transcripts/twitter/{el,ria,lee,april-10}.csv`
- **Result:** every clip is clear (lowest match 0.977). Letters are even: 32.4, 37.0, 38.1 and 31.6, where 35 is expected. A letter follows itself 31 times in EL (31.1 expected), 8 in RIA (4.3 expected) and 213 in LEE (205.7 expected). April 10 has random titles, so no order was tested. Its clips were later shown to [[test-log-colours#do-the-10-april-clips-belong-in-posting-order|belong in the order of posting]].
- **Could not see:** ciphers. Only even use and repeats were tested.
- **Raw results:** `transcripts/twitter/`

::evidence analysis/log-checks/repeats.py | the counts
::evidence tools/transcribe.py | the transcriber

## What the clips say

### In which order were the 19 sounds of CAB and MUL filed?
The files spell "sequence" twice in a row, and a generator picked one for each clip.

**Question:** does the order of the 19 recordings follow from .NET's `Random`, and does it show the word?

- **Date:** December 25, 2026. **Status:** proven, and checked with two further programs.
- **Inputs:** `transcripts/twitter/cab-values.csv` and `mul-values.csv`.
- **Method:** the criteria were written first. If a clip plays file number `Next(19)`, [[test-log-letters#did-a-random-number-generator-pick-the-characters-of-nil-point-lee-el-and-ria|the rule of 55 and 34 places]] puts the 19 recordings on a circle. The circle was found without using the letters. All starting numbers were then searched.
- **Run:** `order19.py`, `seq19.py`, `seed3.c` and `deep.c` in `analysis/mnat-round3/`; `label_check.py` in `analysis/nil-seed/`
- **Result:** the files read s, s, e, q, u, e, n, c, e, s, e, q, u, e, n, c, e, s and the [[handshake|handshake]]. [[cab|CAB]] agrees at 1,009 of 1,009 clips (start 223081250), [[mul|MUL]] at 3,979 of 3,979 (306479546).
- **Controls:** moved by one place, 125 and 343 clips agree at most. The rule scores 60.0 of 60.9 for MUL and 30.0 of 30.5 for CAB; other distances reach 4.8 and 5.2.
- **Second check:** each series alone gives the same circle.
- **Raw results:** `order19.txt`, `seq19.txt` and `second_check.txt` in `analysis/mnat-round3/`; `label_check.txt` in `analysis/nil-seed/`

### One recording, 36 characters

The voice in the short videos says 26 letters and 10 digits. This test compared every clip with one long recording of the alphabet and the digits. All the spoken clips are cut from that one recording, which corrected 9,595 labels and filled in 11,542.

**Question:** which character is each clip, judged by its place in the A to Z, 0 to 9 recording?

- **Date:** December 22 and 23, 2026. **Status:** Repeated from the saved groups and places on. The whole table came out identical. Finding the groups and places (`fp.py`, `alpha.py`) was not run again; their results are `fp.tsv.gz` and `rec.pkl` in `analysis/transcription/kept/`.
- **Inputs:** short videos. The recording is ♐100453, in `viewer/review/source/`, with its cuts in `viewer/review/segments.json`.
- **Method:** group clips with the same sound, then find where each fits in the recording.
- **Run:** with the videos in WORK, and COPY a copy of `transcripts`: in WORK/transcription, `python3 -I sim.py WORK COPY`, then `python3 -I fin.py WORK COPY`, then `python3 -I PROJECT/analysis/log-checks/hand_labels.py COPY/retranscribed.csv OUT.csv`. The last step adds eight sounds that were labeled by hand (43 videos). `fin.py` leaves these wrong or unresolved. **`fin.py` writes `retranscribed.csv` inside COPY**, so never point it at the project. `sim.py` makes `clips.pkl` (184 MB), which is not kept. Counts: `python3 -I analysis/log-checks/labels.py transcripts/retranscribed.csv`
- **Result:** 9,595 labels corrected and 11,542 filled. BRILL's old labels score 7,171 for unevenness and the new ones 43, where 35 is expected. 6 clips are unresolved, and 2,786 were not checked.
- **Could not see:** whether the reader really said A to Z in order. The order A to Z, 0 to 9 is supported by labels made by ear, by FREEBIRD3 and by the generator's file list. For G and Q only the list supports it, so they are very likely.
- **Raw results:** `transcripts/retranscribed.csv`

::evidence analysis/transcription/fin.py | the matching
::evidence analysis/log-checks/hand_labels.py | the labels set by hand
::evidence analysis/log-checks/labels.py | the counts

### How the clips were cut from the reading

The clips match one long recording, but either could have been made from the other. This test looked at the faint noise in the pauses. Neighboring clips share the same noise, so the clips were cut from one long file.

**Question:** were the clips cut out of the long recording, or was the long recording joined together from clips?

- **Date:** December 23, 2026. **Status:** Run once. The pass mark for overlaps was changed after seeing the first results.
- **Inputs:** the commonest clip of each of the 36 characters in the original series and in [[brill|BRILL]], and the full reading from ♐100453.
- **Method:** slide each clip along the reading and score the match from 0 to 1. Where the ends of two neighboring clips cover the same moment, compare the background noise in the shared part, and compare it with noise from the wrong pauses.
- **Run:** `measure.py`, `words.py` and `draw.py` in `analysis/voice-page/`
- **Result:** every clip scores at least 0.996 at its own letter, and at most 0.88 elsewhere. 14 of the 35 neighboring pairs share 0.06 to 0.5 s of the same noise, in both series. Compared directly after placing to an eighth of a sample, the shared stretches score 0.81 to 1.00; 99% of wrong places score below 0.06 to 0.21, depending on the pair (`analysis/unknown-voice-page/check.py`, December 25, 2026). This proves the cutting for the 22 characters in these pairs; for the other 14 it is very likely. The first run, placed only to a whole sample, had given 0.31 to 1.00.
- **Changed on the way:** the first pass mark for overlaps was 0.8, and few pairs met it, because the clips had been placed only to a whole sample, which spoils the comparison of hiss. The comparison with wrong pauses replaced it afterward.
- **BRILL's "A, B, C":** it is the start of the full reading. `lead_check.py`, written separately, scores it 0.999 there and at most 0.394 anywhere else.
- **Missing pitches:** almost nothing between about 1,700 and 4,800 Hz. The lower edge falls by 26 decibels between 1,640 and 1,730 Hz. An earlier figure of 19 came from joined pieces of the reading.
- **Could not see:** whether the long recording was itself joined from pieces, or whether the speaker is a person.
- **Raw results:** `measure.txt`, `words.txt` and `lead_check.txt` in the same folder

### Is the voice in DEPTH, 574016 or RAPID?

Some listeners hear the usual voice in these three soundtracks. This test compared them with the 36 known clips at normal speed, and none matched. The same voice saying other words, or at another speed, would not have been found.

**Question:** do these sounds contain any of the 36 clips?

- **Date:** December 23, 2026. **Status:** Run once
- **Inputs:** [[depth|DEPTH]]'s 100 sounds, [[574016]] and [[rapid|RAPID]]. As a control, [[ria|RIA]]'s 214 videos.
- **Method:** slide all 36 clips along the left side, the right side, their sum and their difference. A match is a score over 0.85.
- **Run:** `analysis/voice-page/depth_check.py`
- **Result:** no matches. The best score is 0.43, in DEPTH and in 574016. All 214 RIA videos matched.
- **Could not see:** the same voice saying something else, or these clips at another speed.
- **Raw results:** `depth_check.txt` in the same folder

### Lost BRILL letters in N_ BRILL

N_ BRILL plays many short voice clips in a row. This test showed that they are BRILL's letters in BRILL's order. That recovered the letters of 18 BRILL videos that nobody had saved.

**Question:** does [[n-brill|N_ BRILL]] hold the sound of missing BRILL videos?

- **Date:** December 23, 2026. **Status:** Repeated. The same 18 letters. The search of the video itself was not run again.
- **Inputs:** the search results for N_ BRILL, `analysis/hunt/kept/speech/out/`, and short videos.
- **Method:** find each of the 36 characters every five seconds, then line the result up with BRILL.
- **Run:** in WORK/hunt/speech: `python3 -I nbrill2.py .` To make the search results again, see "The voice in other long videos" in [[test-log-sound]].
- **Result:** 5,001 characters. All 4,983 that can be compared agree. One step to either side only 140 do. 18 missing letters recovered.
- **Raw results:** `transcripts/brill-recovered.csv`, and `nbrill2.txt` saved again

::evidence analysis/speech/nbrill2.py | the comparison

### BRILL 50000 to 50099

The last hundred BRILL videos were posted on the second channel. This test transcribed the 99 that survive, and every one gave a clear answer.

**Question:** what do the second channel's BRILL videos say?

- **Date:** December 23, 2026. **Status:** Repeated. The same file came out.
- **Inputs:** list `second-channel-short`, 99 of its videos. 50088 is missing.
- **Method:** match against the 36 known sounds.
- **Run:** `python3 -I WORK/hunt/tr2.py WORK COPY`. **This writes `transcripts/brill-second-channel.csv` inside COPY**, so make COPY a folder with links to `archive-org` and `viewer`, and a copy of `transcripts`.
- **Result:** 99 clear matches, lowest 0.998.
- **Raw results:** `transcripts/brill-second-channel.csv`

::evidence analysis/hunt/tr2.py | the test

### The lost BRILL 37067

One video from the lost part of BRILL survives in a poor copy that somebody recorded again. This test compared its voice with the 36 known characters and found that it says 8.

**Question:** which character does the only known copy of a lost BRILL video say?

- **Date:** December 23, 2026. **Status:** Repeated.
- **Inputs:** `sources/web-finds/youtube-reuploads/nTceMc5r1Jw.mkv`, somebody's re-recording.
- **Method:** match at 25 speeds from 0.97 to 1.03, in four ranges of pitch.
- **Run:** `python3 -I analysis/brill-37067.py sources/web-finds/youtube-reuploads/nTceMc5r1Jw.mkv`
- **Result:** 8 in all four ranges (0.68 to 0.79). The next best never passes 0.59.
- **Could not see:** whether the re-recording was labeled correctly.
- **Raw results:** `b37.txt`, saved again

::evidence analysis/brill-37067.py | the test

### NIL and POINT against the community's transcripts

Community members had transcribed two Twitter series, NIL and POINT. For POINT the sounds were compared by a program; how NIL was done is not recorded. This test checked them against the saved clips. They agree with the clips except in one place in NIL, and five blanks could be filled.

**Question:** did the community hear NIL and POINT correctly?

- **Date:** December 23, 2026. **Status:** Repeated for the comparison.
- **Inputs:** `transcripts/twitter/nil.csv` (4,282 clips), `transcripts/twitter/point.csv` (3,250), and the community's `transcripts/nil.txt` and `transcripts/point.txt`.
- **Method:** NIL clips are numbered. POINT clips are named by time, so they are lined up in order with the fewest mistakes.
- **Run:** `python3 -I analysis/log-checks/nil_letters.py transcripts/twitter/nil.csv transcripts/nil.txt` and `python3 -I analysis/tweets/point_match.py transcripts/twitter/point.csv transcripts/point.txt OUT.csv`
- **Result:** one difference: the saved clip of NIL 1 says F, where the transcript has 5. The generator, found later, gives 5 too, so that the transcript is probably right and the clip is the exception. Five NIL places the community left blank are D, 9, 5, X and 9 (5259 to 5263). POINT has no mistakes.
- **Could not see:** the thousands of numbers with no saved clip.
- **Raw results:** `transcripts/twitter/point-positions.csv`

::evidence analysis/log-checks/nil_letters.py | the NIL check

### The static in CAB and MUL

CAB and MUL have bursts of static in place of the voice. In 2016 piecat and Fiddlerblue read some of it as binary letters. This test read all 19 sounds: one is the handshake, and the other 18 are the letters of the word "sequence" twice over, with two extra s's.

**Question:** what bytes are the bursts of static in [[cab|CAB]] and [[mul|MUL]]?

- **Date:** December 23, 2026. **Status:** Repeated for the readings.
- **Inputs:** list `twitter-clips`: 1,009 CAB and 3,979 MUL clips.
- **Method:** group clips by identical sound. For one of each, fit eight equal slots to the loudness and try all 256 bytes.
- **Run:** `python3 -I analysis/cab-mul/1_extract.py "FOLDER/CAB series" CAB.npz` (makes a 163 MB file, not kept), then `python3 -I analysis/cab-mul/2_sounds.py "FOLDER/CAB series" CAB.npz`
- **Result:** 19 sounds. One is the [[handshake|handshake]]. The other 18 are the letters of "sequence", twice over, with two extra s's. Seventeen read directly. The last, S, was read by eye.
- **Could not see:** the opening 0 in most recordings, because it is silence.
- **Raw results:** `transcripts/twitter/cab-values.csv`, `mul-values.csv`, and `sounds.txt` saved again

::evidence analysis/cab-mul/2_sounds.py | the readings

### The order of the "sequence" bytes

The letters of "sequence" come in a scrambled order in CAB and MUL. This test asked whether that order carries any information, and found that it looks random. The cause was found later: [[test-log-letters#in-which-order-were-the-19-sounds-of-cab-and-mul-filed|a generator selected the files]].

**Question:** is the order of those bytes random?

- **Date:** December 23, 2026. **Status:** Repeated.
- **Inputs:** `transcripts/twitter/cab-values.csv` and `mul-values.csv`.
- **Method:** pairs, repeats, rows, columns and symmetry, each against 2,000 shuffles.
- **Run:** `python3 -I analysis/cab-mul/4_order_tests.py transcripts/twitter/cab-values.csv 32`, and the same with `mul-values.csv 64`
- **Comparisons:** 100 for CAB and 104 for MUL.
- **Result:** nothing beyond chance. A random order gives a result this strong 12% of the time for CAB and 48% for MUL.
- **Could not see:** links to the 15 CAB and 117 MUL clips not saved.
- **Raw results:** `order_cab.txt` and `order_mul.txt`, saved again

::evidence analysis/cab-mul/4_order_tests.py | the test

## Titles and random numbers

### Did one running generator pick BRILL's letters or the original series'?
Not in the simple forms tried. How they were picked is open.

**Question:** the Twitter series [[test-log-letters#did-a-random-number-generator-pick-the-characters-of-nil-point-lee-el-and-ria|took one number a clip]] from one generator. Did [[brill|BRILL]] and the [[original-series|original series]]?

- **Date:** December 25, 2026. **Status:** run once. Other forms have not been tested: the safety check of the AI model used for this project stopped that work before any test was run, and it is [[ledger#not-pursued|not pursued]]. This is not a negative result. [[test-log-letters#did-a-common-generator-from-any-seed-pick-the-letters-or-titles-of-the-original-series|A later search of every seed]] covered further forms for the original series and found no seed there either.
- **Inputs:** `analysis/layout/tab.npz`, with the titles, letters and dots of the original series and the letters of BRILL; `transcripts/brill-recovered.csv`; the dots of BRILL in `analysis/brill-dots/dots.npz`, and those of LOCK and RELOCK in `analysis/hunt/kept/creator/dots.npz`. The test of title and letter used 15,000 videos.
- **Run:** the programs named in `CHECKS.txt` in `analysis/mnat-round3/`

| Test | Highest | Mark | Reach |
| --- | --- | --- | --- |
| Original series, title to place of the dot | 4.2 | 7 | One planted video in 5 gives 12.1; one in 10 stays under the mark |
| Original series, title to letter | 3.9 | 6 | Weak: only 361 of 3,540 orders could have shown it |
| Seasons 1 to 17, one running generator | 5.5 | 6 | Blind if 30% of the videos are lost |
| BRILL's letters, one number a clip | 2.9 | 6 | – |
| BRILL's letters and dots as sums | 4.2 | 6 | Planted 62 numbers a clip are not seen |
| Dots of LOCK and RELOCK | 3.5, 3.1 | 6 | Planted 4 numbers a pixel are not seen |
| BRILL, seasons 7b, 5, 4 and 3: all starts, 37 files | run of 10 | 20 | Mostly starts at the first held video only |

- **Withdrawn:** earlier searches of all starts with 36 files, because EL and RIA show a 37th.
- **Raw results:** `CHECKS.txt` and `start37.txt` in the same folder

### Did a common generator, from any seed, pick the letters or titles of the original series?
No seed was found in the settings searched. This does not show that no generator was used: the search sees a generator only in the forms listed below, and only as far as planted series were found there.

**Question:** did .NET's `Random`, which [[posting-machine#random-numbers|chose the sounds of eight Twitter series]], or another common generator, started from any seed, pick the letters (the 37 sounds) or the number titles of the [[original-series|original series]]?

- **Date:** December 25 and 26, 2026. **Status:** run once in each order of the videos; marks, controls and numbers of trials written before each run. Only part of the possible forms was searched.
- **Inputs:** the 48,259 videos of `analysis/videos.csv`, in the old order (one upload clock) and in the [[test-log-original#which-order-is-right-within-a-season|new order]] (both clocks).
- **Method:** every seed of .NET's `Random` from 0 to 2,147,483,647, and every start that is a step of the Windows clock. For each seed, counts of matching letters and titles in windows of about 2,000 draws, up to 8,250 draws deep (65,536 for clock steps), at 1 to 8 draws a video, with one lost video allowed between neighbors at 1 to 4 draws. Five other orders of the 37 sounds. Seven generators with a one-number state (Microsoft C, ANSI C, Borland, Delphi, two forms of minstd, Visual Basic 6) through every state. Each screen hit then goes to a second stage: the longest run of a season's letters matched in order, with up to 5 lost videos between neighbors. A hit counts at 25 videos or more, and only if it also predicts the next 40 videos.
- **Reach:** series made with a known seed and put into the real file were found. In the new order, with order errors at near ties, the screen found 6 of 6 with up to 55% of the videos lost at 1 to 4 draws a video, and at 6 draws with up to 35% lost. The second stage gave runs of 33 to 918 for 162 planted series with up to 35% lost; random seeds give 9 to 11.
- **Run:** the commands in `analysis/original-series-random/commands.txt`

| Search | Seeds or states | Screen hits | Longest run in the second stage | Mark |
| --- | --- | --- | --- | --- |
| All seeds, new order | 2,147,483,648 | 3 | 11 | 25 |
| Clock steps, 65,536 draws, new order | 137,438,953 | 3 | 10 | 25 |
| Five other orders of the sounds, clock steps, new order | 5 × 137,438,953 | 1,107 | 14 | 25 |
| Seven one-number generators, new order | every state | 0 | – | – |
| Old order: seeds 0 to 1,073,741,823, clock steps, five orders | 1,073,741,824; 137,438,953; 5 × 137,438,953 | 5; 4; 1,193 | 10 for the clock steps, 13 for the orders; no saved second stage for the 5 hits of all seeds | 25 |

- **Control:** the same seed ranges without planted series give no hit; the planted seeds are found again with the same programs just before the last runs.
- **Chance:** about 3 billion seeds were screened, each with 8 letter settings, titles and digits. The screen passes about 1,100 of them in either order of the videos, most in the orders that put letters first. Their runs of 8 to 14 are what chance gives: unselected random seeds give 9 to 11, and the highest among about 2,300 screen hits of both orders is 15.
- **Could not see:** more than 8 draws a video; a generator that drew more than about 8,000 numbers before a season began (65,536 for clock steps); a new generator for each video beyond 12 draws; seeds from the system's own randomness; letters of the seasons with only 0 and 1; the colors of the videos. The Mersenne Twister was searched only as one running stream and in its first 64 draws per seed.
- **Raw results:** `results_g.txt`, `chains_g.txt` and `CHECKS.txt` in the same folder

### Did a random number generator pick the characters of NIL, POINT, LEE, EL and RIA?
Yes (proven). One generator of Microsoft's .NET, started once from the computer's clock, gives every character that is held, apart from one clip of RIA.

**Question:** [mnat](https://github.com/MaheshNat/unfavorable-semicircle) found that a generator started from the clock made the titles of April 10. Did it also pick the characters of other series?

- **Date:** December 25, 2026. **Status:** proven for [[nil|NIL]], [[point|POINT]], [[lee|LEE]] and [[el|EL]]; [[ria|RIA]] differs at one clip. Three separately written programs agree, and two of them found the starting numbers without knowing of each other.
- **Inputs:** `transcripts/nil.txt`, `transcripts/point.txt` and the tables in `transcripts/twitter/`.
- **The rule:** each number of .NET's `Random` is the one 55 places before it minus the one 34 places before it. If a clip plays file number `Next(36)`, its character must be the difference of those two earlier characters, or one less. This can be tested without the starting number.
- **Method:** the criteria were written first. The rule was tested on all places where the three characters are known. All 2,147,483,648 starting numbers were then tried on the first 14 characters, and the one found was compared with every clip held.
- **Run:** `own_check.py` and `start.c` in `analysis/nil-seed/`; `generator.py` in `analysis/nil-letters/`; `seed_in.py`, `starts.py`, `el_ria.py`, `ria_start.py` and `second_program.c` in `analysis/mnat-round3/`

| Series | The rule holds in | Starting number | Files | Characters given | Moved by one place |
| --- | --- | --- | --- | --- | --- |
| NIL | 28,744 of 28,744 | 205360484 | 36 | 30,009 of 30,009 | 814 |
| POINT | 5,719 of 5,719 | 74861000 | 36 | 5,804 of 5,804 | 157 |
| LEE | 6,982 of 6,982 | 260636531 | 36 | 7,653 of 7,653 | 220 |
| EL | 634 of 634 | 292334500 | 37 | 1,394 of 1,394 | 35 |
| RIA | 79 of 80 | 194592234 | 37 | 213 of 214 | 10 |

- **Controls:** characters in random order obey the rule in 5.6% of places, as expected; so do the wrong distances 54, 56, 33, 35, 21 and 24. Among 19,760 lists of 36 to 39 files, the list of 37 breaks the rule of EL and RIA at 1 of 714 places, and every other order at 22 or more.
- **Result, files:** the 36 files stand in the order 0 to 9, A to Z. EL and RIA drew from 37, with one more between P and Q. No clip of EL that is held plays it, where about 38 are expected. It is probably the reading of the whole alphabet, the 37th sound of the first channel; that is an inference.
- **Result, clock:** in .NET, `Random` starts from the milliseconds since the computer was switched on, which Windows counts in ticks of 15.625. All five starting numbers are whole ticks rounded down. One arbitrary number has a chance of 6.4%.
- **Result, April 10:** 930 of 930 characters of the [[april-10|April 10 series]] are the first of NIL's list. The list was therefore drawn before 04:18 UTC on that day.
- **Result, missing characters:** the generator gives all of them: NIL's 654 blanks and those of the other series (`fill.txt`).
- **Changed on the way:** the generator counts in 32 bits and runs over for some starting numbers. Without this LEE agreed at 897 clips. EL and RIA were first searched with 36 files, without success.
- **Failed check:** RIA 0 is heard as Q where the generator gives the extra file.
- **Could not see:** what the extra file is.
- **Raw results:** `own_check.txt` and `start-*.txt` in `analysis/nil-seed/`; `starts.txt`, `el_ria.txt`, `ria_start.txt`, `file26.txt`, `ticks.txt`, `second_check.txt`, `fill.txt` and `CHECKS.txt` in `analysis/mnat-round3/`

### When was NIL's list of characters drawn?
Before 04:18 UTC on April 10, 2016 (proven), and likely before 18:28 UTC on April 8, in an earlier session of the computer.

**Question:** [[test-log-letters#did-a-random-number-generator-pick-the-characters-of-nil-point-lee-el-and-ria|the starting number of NIL's generator]] is a running time of the computer, and [[test-log-letters#are-the-titles-of-10-april-2016-drawn-from-a-clock|the titles of April 10]] show the running time on that day. Do the two belong to one session?

- **Date:** December 25, 2026. **Status:** calculated once; the criteria were written first.
- **Inputs:** starting numbers in `ticks.txt` in `analysis/mnat-round3/`; the start value 148804013 in `analysis/mnat-repo/first/`; posting times of the first clips.
- **Method:** start value plus milliseconds since 1970, modulo 2<sup>31</sup> − 1, gives the count at any moment of April 10. With 2<sup>32</sup> as the modulus the count is 0.7 seconds less.
- **Run:** `python3 -B analysis/generator-page/make.py`
- **Result:** the count was 33.84 hours at 04:18:07, when the first clip with a character of NIL was posted, and 46.70 hours at NIL 0. It was zero at 18:27:55 on April 8. NIL's starting number is 57.04 hours, which this count reached at 03:30 on April 11, after both.
- **Conclusion:** the list was not drawn in the session that posted it. If one computer did both, it was drawn before April 8, 18:28.
- **Rivals:** a second computer drew the list, or the starting number was set in another way. The first is open. The second is unlikely, because all eight starting numbers are whole steps of the Windows clock.
- **Seen afterward:** the starting numbers of CAB and MUL are 23.17 hours apart, and their first clips 23.57 hours, as if both lists were drawn in one session.
- **Could not see:** the moment at which the list was drawn. The count also returns to zero after 49.7 days without a restart, which leads to the same date.
- **Raw results:** `make.txt` and `CHECKS.txt` in `analysis/generator-page/`

### Are the titles of April 10, 2016, drawn from a clock? <span id="are-the-titles-of-10-april-2016-drawn-from-a-clock"></span>
Yes. Each title is the first number that .NET's generator `Random` gives when it is started from the milliseconds of the computer's clock.

**Question:** mnat published on December 25, 2026, that a generator started from a clock predicts the numbers in the titles of the [[april-10|April 10 series]]. Is that so, and which generator is it?

- **Date:** December 25, 2026. **Status:** confirmed by two programs of this project. mnat's own program was not run.
- **Inputs:** the titles and posting times of 668 tweets in the community's list, and the 264 titles without a time.
- **Method:** the one unknown, the moment at which the computer began to count, was found on every second title and tried on the others. A title is met when a start within a window of 4 seconds gives it.
- **Run:** `clock_titles.py`, `clock_steps.py`, `april_cells.py` and `coordinator_check.py` in `analysis/mnat-repo/first/`
- **Result:** 332 of the 334 titles used, and 331 of the 334 withheld. In a random order 1 is met. The second, third and fourth number of the generator meet at most 2.
- **Second program:** the generator was written again from its published description. It meets all 664 titles that stand in the table of placed clips and have a time, 5 to 7 when the titles are shuffled, and none from four other starts.
- **Result, places:** with the letters and the clock 930 of 932 clips can be placed in the picture of NIL, at places 0 to 948. Their colors, which were not used, agree with BRILL for 99.3% of the clips with a time and 98.1% of the others.
- **Other titles:** the first channel's 48,259 titles do not follow the rule for clock steps of up to 200 seconds between neighbors.
- **Could not see:** a clock step above 200 seconds, or another number of the generator, in the original series.
- **Raw results:** the `.txt` files in the same folder

### Are the strings in the Google posts explained by saved material?
The four posts on the first channel's Google+ page contain enciphered code, numbers and joined words. The code and the numbers are explained. RETSPLIT, STATICINDEF and the order of the list of 2019 are not.

**Question:** does material held here explain the unexplained strings in [[google-plus|the Google+ posts]]?

- **Date:** December 24, 2026. **Status:** run once. The rules were written first, but after the posts and the decoded text had been read and the time in the page number had been tried once. The limit of 5 seconds was set when the program was written. The time in the page number was calculated a second time apart from the program.
- **Inputs:** `sources/`, `transcripts/`, `analysis/names-page/titles.tsv`, `analysis/ramps/data/english-words.txt`.
- **Method:** tags of the decoded post against saved pages, where 85% of the signs must agree; the first four bytes of YouTube's page number read as seconds since 1970; three ways of writing a date; whole words in 1,500 files; splits into two titles or song names; letter shifts, reversal and Base64; five orders of the list.
- **Run:** `python3 -I analysis/google-plus-page/webcode.py`, then `strings.py` in the same folder. `decode_posts.py` prints the posts decoded.
- **Page code:** 18 of 57 tags are on a saved Twitter profile and 28 on saved YouTube video pages, none on both. Controls: Google+ page 0, Reddit page 0, YouTube channel page 12, which shares code with video pages.
- **Page number:** March 13, 2016, 21:07:06 UTC. On 24 of 29 saved YouTube pages the rule gives the time of saving to within 5 seconds. Of the five failures, two differ by 31 and 120 seconds, two are pages whose number belongs to another capture, and one, of 2012, gives 2068. A random number falls between RELOCK and the post in 0.034% of cases.
- **Numbers:** only year, day, month gives two dates on which the channels with those signs began to post, September 3 and 23, 2016.
- **Words:** HOMESICKDELOCK and MAX_TENDMALFORM, the controls, are recognized. RETSPLIT and STATICINDEF occur only in quotations and discussion of the posts, and do not split into known names. No code turns them into words. Of 2,000 random strings of the same length, 2 and 0 gave words.
- **Order of the list:** age, discovery, two alphabets and number of videos all fail. The order of closing agrees in 12 of 12 dated pairs, but was thought of afterward, and 42 of the 5,040 possible orders fit it.
- **Could not see:** the enciphered original, of which one line and two words survive; whether one of the six signs that carry the time was replaced; most of the Discord.
- **Raw results:** `webcode.txt`, `strings.txt`, `CHECKS.txt` in `analysis/google-plus-page/`

### How were the title words chosen?
The words in the titles are shorter and more common than an even draw from an English dictionary would give. Pieces of longer words, terms of a program and an order in time were not shown. Whether a person chose the words or a program drew them from a list of common words cannot be decided.

**Question:** were the title words drawn evenly from a dictionary, chosen among common words, cut from longer words, taken from a program, or worked through in an order?

- **Date:** December 24, 2026. **Status:** run twice with the same results for the eight tests. The result on length was confirmed by a second program.
- **Inputs:** 56 different words in 52 titles of the accepted accounts (`titles.tsv`). DELOCK, RELOCK, REDLOC and RESQEN were left out, because they are made from other titles, and so were the third channel and the second Twitter account. Word lists: Hunspell en_US (38,380 entries in small letters) and `cracklib-small` (50,666), in `analysis/hunt/kept/dictionary/`; frequencies from the Python package `wordfreq`; 723 words from names in Unreal Engine files.
- **Method:** the plan and criteria were written before counting, but the titles had been read, so the test was not blind. Eight tests, mark p below 0.00625, 10,000 draws or shuffles each.
- **Run:** in `analysis/names-page`, `python3 -B words_test.py`, about 30 seconds. Needs numpy and wordfreq.
- **Result, lists:** 42 words are in Hunspell's list, four only in the other. Ten are in neither: RIA, ZUFCHO, MUL, WINGSET, RETIO, SQEN, CREM, JALVINSACH, MALFORM and CULLET. CULLET is a rare English word.
- **Result, length:** mean 4.74 letters, even draws 8.11 (95% of them 7.29 to 8.95), p 0.0002. Passes.
- **Second check, length:** `coordinator_check.py` takes all 56 words, unlisted ones included (mean 4.84). None of 5,000 draws from either list is as short; the shortest has 6.82.
- **Result, frequency:** mean Zipf value 4.12, entries of the same lengths 3.31 (2.97 to 3.64), p 0.0002. Passes. The median fits a draw from the 10,000 commonest entries, and not one from the commonest 1,000, 3,000 or 30,000.
- **Result, pieces of longer words:** 3 of 8 unlisted words (CREM, RETIO, MALFORM). Word-like strings give 2.27, p 0.39. Strings of unconnected letters give 0.61.
- **Result, order:** 27.8 of 51 titles stand later in the alphabet than the one before, shuffled 25.5, p 0.33. Letters shared by neighbors 0.160, shuffled 0.162, p 0.53.
- **Result, program:** 4 of 40 words (DEPTH, MAX, POINT, RATE), equally long and common words 2.68, p 0.28.
- **Result, first letters:** p 0.060. The test cannot decide, see below.
- **Result, time:** unlisted words stand at place 18.5 of 52 on average, shuffled 26.6, p 0.077. This was noticed before the plan was written, and the criterion is missed.
- **Controls, 300 trials each:** planted common words were found in 99% (length) and 100% (frequency), pieces of words in 100%, shared letters in 100%, program words in 100%. False alarms were at most 2%.
- **Failed check:** the test of first letters never found its plant, and the test of the alphabet found a half-ordered list in only 51% of trials.
- **Could not see:** a few cut words among others; terms of Blender, Audacity or the creator's own scripts, for which no list is held; a program that draws from a list of common words.
- **Raw results:** `CHECKS.txt`, `words_test.txt` and `coordinator_check.txt` in `analysis/names-page/`

### Are the titles even draws?

Titles in the original series are numbers of up to six digits. This test asked whether they are spread as random draws from 0 to 999,999 would be. They are, and they repeat as often as chance predicts, which rules out some simple ways of making them.

**Question:** are the numbers in the titles spread like random draws from 0 to 999,999, and do they repeat as often?

- **Date:** December 23, 2026. **Status:** Repeatable. The first output was not saved.
- **Inputs:** the 48,259 numbered titles in `analysis/videos.csv`.
- **Method:** counts in bins, every remainder up to 1,024, repeats, and the traces left by 15, 20, 24, 30, 31 and 32-bit generators.
- **Run:** `python3 -I analysis/generator/dist.py analysis/videos.csv`
- **Result:** even. 1,181 equal pairs against 1,164 expected. The low titles that 20-bit numbers would favor come up 2,364 times, where even draws give 2,344 and 20-bit numbers 4,471.
- **Could not see:** 30-bit and larger generators. They leave no visible trace here.
- **Raw results:** `dist.txt`, saved again

::evidence analysis/generator/dist.py | the test

### Common random number generators

Programs make "random" numbers with a fixed formula, so one number can predict the next. This test tried the formulas of several common programs on the titles. None predicted a run of more than three.

**Question:** do neighboring titles follow from each other in a common generator?

- **Date:** December 23, 2026. **Status:** Incomplete. Visual Basic was run again. ANSI C (two forms), Microsoft C and Numerical Recipes have saved results. Borland C and the two "minstd" generators were started and stopped, so **they are not tested**.
- **Inputs:** the 48,259 titles, in upload order.
- **Method:** go through every state of the generator. Ask whether three or more titles close together follow at a fixed step of 1 to 16. Letters are tested the same way in the longest runs without a pause.
- **Run:** in WORK/hunt/letters: `python3 -I export.py .`, `gcc -O3 -march=native -o prng prng.c`, `./prng N title`, `./prng N chars`. N is 0 to 7: ANSI 31-bit, ANSI 15-bit, Microsoft, Numerical Recipes, Borland, minstd 16807, minstd 48271, Visual Basic.
- **Result:** at most 3 titles in a row, for Numerical Recipes. A real match would run on for thousands. Visual Basic never passes 2, and its letter tests find nothing.
- **Letters:** complete for Visual Basic only. The saved letter results for the others stop part way.
- **Could not see:** programs that use more than 16 numbers per video, or that restart often.
- **Raw results:** `prng_title.txt` and `prng_chars_*.txt` in `analysis/hunt/letters/`, and `prng7.txt` saved again

::evidence analysis/hunt/letters/prng.c | the search

### Java's generator without its seed

Java's random numbers can be predicted from a few outputs without knowing how they were started. This test looked for such a run in the titles. None was found, but lost titles make the search a limited one.

**Question:** do titles follow from each other in Java's generator, also used by `drand48`?

- **Date:** December 23, 2026. **Status:** Repeatable. It was not run again, as it takes longer.
- **Inputs:** `analysis/hunt/creator/titles.txt`.
- **Method:** take a title, try every state that could have given it, and look for the next ten titles within 60 steps. Nine starting titles.
- **Run:** in WORK/hunt/creator: `gcc -O3 -march=native -o lcg lcg.c`, then `./lcg titles.txt START` with the START values in `lcg.log`
- **Comparisons:** about 563 million states for each start.
- **Result:** no run of three.
- **Could not see:** places where a needed title is lost, or more than 60 draws between titles. This is why the ledger calls it limited.
- **Raw results:** `analysis/hunt/creator/lcg.log`

::evidence analysis/hunt/creator/lcg.c | the search

### Generators started from the clock, first try

Many programs start their random numbers from the time of day. This test started several common generators at the upload times. At best 2 of 60 titles agreed, which is luck.

**Question:** does a generator started at a video's or season's upload second give the titles?

- **Date:** December 23, 2026. **Status:** Repeatable.
- **Inputs:** `analysis/hunt/creator/tt.txt` (time, number, letter and season).
- **Method:** nine ways of drawing numbers in Python, PHP, C and Microsoft C. For each season, starts from two days before to an hour after, and 60 draws. Then one start per video, from two hours before to ten minutes after.
- **Run:** in WORK/hunt/creator: `gcc -O3 -march=native -o seed seed.c && ./seed`
- **Comparisons:** 4,410,025 starts × 9.
- **Result:** at best 2 titles of 60. Single videos hit as often as chance gives.
- **Raw results:** `analysis/hunt/creator/seed.log`

::evidence analysis/hunt/creator/seed.c | the search

### Every possible 32-bit seed

Common generators have about 4.3 billion possible starting values. This test tried them all against the titles for several programming languages. No start gave more matches than luck does.

**Question:** did any seed of a common generator give the titles?

- **Date:** December 23, 2026. **Status:** Repeatable. It takes about half an hour, so it was not run again.
- **Inputs:** `analysis/generator/titles.txt`, all titles, and season 16 alone.
- **Method:** draw 64 numbers from every seed, count how many are titles, and compare the best with what chance gives. Covers C (glibc), .NET, Mersenne Twister as in Python, Ruby and newer PHP, and older PHP.
- **Run:** copy `analysis/generator/` out of the project and follow the lines at the top of `run.sh`. Needs a processor with AVX-512.
- **Comparisons:** 4,294,967,296 seeds each. .NET has 2,147,483,648.
- **Result:** the best scores are what chance gives. The highest is 19 of 64. Chance gives that 0.06 times in the part it came from, and there were dozens of parts.
- **Could not see:** programs that draw four or more numbers per title, drop many draws, or start from the system's own randomness, as Python does by default.
- **Raw results:** `full_*.log` in `analysis/generator/`

::evidence analysis/generator/full.c | the search

### Start times to the second and millisecond

This test repeated the search for a generator started from the clock with finer steps, up to 30 days before each season. Nothing beyond chance was found.

**Question:** did a generator started from the clock give a season's titles?

- **Date:** December 23, 2026. **Status:** Repeated for Java and drand48, to the second. Identical. The reference numbers of all the generators were also checked.
- **Inputs:** `analysis/generator/titles.txt`. 20 seasons to the second, 18 to the millisecond.
- **Method:** seconds: 30 days before each season, 1,000 draws. Milliseconds: one hour before, 200 draws. Eight families: C, Microsoft C, Mersenne Twister, older PHP, Python, .NET, Java, drand48.
- **Run:** as above, then `./timeseed titles.txt test`, `./timeseed titles.txt sec GROUP...`, `./timeseed titles.txt ms GROUP...`
- **Comparisons:** 14,762,662 seconds and 64,818,000 milliseconds, for each way of drawing.
- **Result:** nothing beyond chance.
- **Could not see:** the same limits as the test before, or a program started more than 30 days ahead (an hour, for milliseconds).
- **Raw results:** `sec.log`, `sec2.log` and `ms.log` in `analysis/generator/`

::evidence analysis/generator/timeseed.c | the search

### The 2022 answers against the videos

An account answered the community's questions in 2022, and its claims about upload speed and colors can be checked. This test compared them with the saved videos. They fit, although somebody could have learned the same facts from public lists.

**Question:** do the [[answers-tested|claims in the 2022 answers]] fit the upload times and colors?

- **Date:** December 23, 2026. **Status:** Repeatable. The first output was not saved, but the numbers match the page.
- **Inputs:** `analysis/videos.csv`.
- **Method:** videos per minute in each season, and the colors of seasons 1, 2 and 25.
- **Run:** `python3 -I analysis/answers_check.py analysis/videos.csv`
- **Result:** season 1 went up at 31.3 a minute, where a million in 25 days needs 27.8. Season 2 has 35 orange, 114 dark blue and 1 other. In season 1, 89% are very dark and none bright.
- **Could not see:** whether the writer knew these facts from public lists.
- **Raw results:** `answers.txt`, saved again

::evidence analysis/answers_check.py | the check

### Which true claims of 2022 were already public?

A true statement supports the author of the 2022 answers only if a stranger could not have known it. This search looked for an earlier publication of each of the twelve true claims. Eight were public before June 2022, and for four no earlier publication was found.

**Question:** which of the [[answers-tested|claims that proved true]] had been published before June 9, 2022?

- **Date:** December 23, 2026. **Status:** Run once, by reading.
- **Inputs:** the saved community wiki, the saved Reddit threads, posts on the community's Discord that name DUAL or GOLDEN, and Tomas F's file list, saved in 2017, 2019 and 2020 in `sources/web-finds/tomasf.se/`.
- **Method:** search each source for the name of the video and the words of the claim, and note the date.
- **Result, public:** each frame is a pixel; RELOCK is LOCK; REDLOC has DELOCK's song; BRILL, BRINE and NIL share a picture; DEPTH and HARVEST do too; HARVEST has the text about art; MOTH is flat; SLIM is a 3D scene. For SLIM the source is `SLIM_composite3D.stl`, dated February 4, 2017, in the list.
- **Result, not found:** DUAL speckled across GOLDEN; DUAL "partial in top right corner" of GOLDEN; how CULLET is built; pictures in Stabilitory Newing.
- **Added on December 24, 2026, from the Discord:** On March 24, 2017, Freezepond compared the two pictures on the community's Discord. The comparison concerned an outline that resembles a hammer: white lines in GOLDEN's top left panel beside DUAL's 3D shape, flipped left for right. It did not say that points of DUAL lie in GOLDEN, and it was not about the top right corner. The crop that Freezepond posted was located in GOLDEN's picture at rows 13 to 263 and columns 55 to 339 ([[words#term-match-correlation-or-likeness|likeness]] 0.999). The two statements about DUAL therefore stay under "not found".
- **Added on December 24, 2026:** two statements outside the twelve were also public before. Ryallin described the streaks in GOLDEN as comets on August 6, 2017, and Sparkswont asked about LOCK and the Golden Record in January 2017.
- **Later result:** a thirteenth statement was confirmed on December 24, 2026, that [[harvest#the-reservoir|HARVEST]] shows terrain in the Canadian north. No earlier publication of the place is known.
- **Could not see:** most of the Discord, which was searched for "DUAL" and "GOLDEN" only. All four can also be worked out from the public videos, which is how they were confirmed.
- **Raw results:** the table on [[answers-tested#pictures-and-shapes|the page of tests]]

::evidence sources/web-finds/tomasf.se/20201111205059_index.html | Tomas F's file list, with dates
