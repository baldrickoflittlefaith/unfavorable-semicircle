---
title: "Test log: pictures and their sources"
tags: [method]
order: 6
section: test-log
summary: How to repeat every search for a source picture, and every comparison between two pictures.
filter: Filter the tests on this page
---
Part of the [[test-log]], which explains the status words. Commands run from the project folder ([[downloading#local-paths|the public files that stand for its paths]]).

**Frame colors** means the list `frame-colours`: one average color per frame for each long video, in `viewer/composites/`. **Pictures** means the list `pictures`.

Tests on the size of the pictures are in [[test-log-sizes]], tests on dots and woven pictures in [[test-log-dots]], and tests on LOCK's frames and on single videos in [[test-log-single-videos]]. Tests on MOTH, FEND's shape, DUAL's colors and solid, LOCUS, BREADTH and GOLDEN's text are in [[test-log-colours]].

## Looking for a source picture

### Is the sentence in HARVEST certain to its last character?
The words are confirmed by separate code. The dash and the comma after "artifacts" are not settled, and 11 columns in the middle of the line are empty.

- **Question:** can the sentence in HARVEST be found again from the description on its page alone, and is its punctuation certain?
- **Date:** December 25, 2026. **Status:** words confirmed, punctuation open.
- **Inputs:** the frames of HARVEST, rebuilt as a picture of 700 × 700 pixels without the 50 repeated columns; the line in rows 291 to 297, columns 379 to 700.
- **Method:** the sentence was drawn in small letters with another drawing method than in the first test, and compared with the line by its likeness (0 is unrelated, 1 identical). Ten ordinary English sentences of 131 characters served for comparison. The last part of the line was then compared separately, with several kinds of punctuation and with 500 endings of other words.
- **Run:** `analysis/fresh-reader/harvest_sentence_by_hand.py` and `analysis/fresh-reader/harvest_sentence_end.py`.
- **Result:** the sentence reaches 0.408, the ten others at most 0.106. The words after "artifacts" fit only when they are moved 2 or 3 columns to the right, about the width of one character. Their [[words#term-match-correlation-or-likeness|likeness]] then rises from about 0 to 0.48 in one typeface and 0.44 in another; the 500 other endings reach at most 0.18 and 0.23. Several combinations of dash, comma and space fit equally well. Columns 426 to 436, where the letters "ge o" of "range of" should stand, contain no mark.
- **Control:** ten other sentences and 500 other endings, as above.
- **Could not see:** which punctuation is right, and why the columns are empty. The end of the line was examined separately only after the whole line had been compared, so no criterion had been set for it beforehand.
- **Correction, December 25, 2026:** the shift of 2 or 3 columns came from the typefaces used here and says nothing about the punctuation. [[test-log-pictures#which-version-of-wikipedias-article-is-written-in-harvest|Drawn directly in DejaVu Sans]], the usual reading fits in place.
- **Raw results:** `analysis/fresh-reader/harvest_sentence_by_hand.txt`, `analysis/fresh-reader/harvest_sentence_end.txt`.

### Do GOLDEN's marks alone show the words THERE IS ALWAYS MORE?
"THERE IS ALWAYS MORE", repeated without a space between the rounds. The video alone shows it: 0.867, against 0.533 for the best of 1,200 other phrases. The test as first set did not meet its criteria. It succeeded after the way of drawing had been settled on HARVEST and the typeface changed to an imitation of Verdana.

**Question:** which words stand in [[golden#the-text|GOLDEN's line of tiny text]], as far as the video itself shows, and is it the sentence of the 2022 picture?

- **Date:** December 25, 2026. **Status:** run once. Criteria written first; four additions and one later test are dated in `CHECKS.txt` in the order they were made.
- **Inputs:** the frame colors of GOLDEN and HARVEST. The 2022 copy only for the question of how it was filled in. Other phrases are made from 2,698 words of this wiki's pages (`words.txt`).
- **Method:** the line repeats every 51 columns, so its rounds were averaged. A pixel counts as a mark if it is gray and at least 16 of 255; stripes and colored dots count as missing. Each phrase was drawn at its natural width and outlined, and its likeness to the marks was measured with row averages removed (0 is unrelated, 1 identical). The proposed phrase and all others had the same choices.
- **Run:** `sh analysis/golden-line/run.sh PY PICTURE_2022.png LISTFILE`. Written afterward; not run from start to finish.

| Attempt | Phrase | Best other, same width | Best other, same word lengths | Best other, letters mixed | As good or better |
| --- | --- | --- | --- | --- | --- |
| 1. 19 typefaces, letters over 60, 110 or 160 of 255 | 0.303 | 0.414 | 0.470 | 0.435 | 125 of 500, 189 of 500, 65 of 200 |
| 2. Also over 0, 10 and 30 | 0.493 | 0.527 | 0.520 | 0.533 | 2, 5, 1 |
| 3. DejaVu Sans, drawn in the way that fits HARVEST | 0.562 | 0.428 | 0.461 | 0.488 | 0, 0, 0 |
| 4. The same with Verdana's widths and I | **0.867** | 0.471 | 0.533 | 0.469 | 0, 0, 0 |

- **Criteria:** the phrase had to lead all of the first group by 0.10, and all of the other two by any margin. Attempts 1 and 2 missed. Attempts 3 and 4 meet them, but came after the marks had been missed twice.
- **The way of drawing** was chosen on HARVEST alone, whose sentence is known: letters are not fitted to the pixels, each letter's width is rounded to whole pixels, and every pixel touched by more than 2 of 255 is letter. HARVEST's sentence then reaches 0.909 instead of 0.668, and the best of 200 others 0.200.
- **The typeface:** in the marks the I is 2 columns wide, and the phrase takes up 51 columns without a space at its end. With Verdana's published widths, rounded at 4 pixels, both follow. Of the 234 installed typeface files, 17 drawings have the right width; all have an I of 1 column, and none exceeds 0.599. Verdana itself was not at hand. It was imitated with the letters of DejaVu Sans, Verdana's widths from memory, and an I with cross strokes made for this test.
- **Marks not used before:** the marks of rounds 2 and 3 are green and had been counted as missing. With nothing left free, the phrase reaches 0.724 on 182 of these marks, the best of 1,000 others 0.478. The mark, a lead of 0.10, was set beforehand. The two rounds repeat the same line, so this excludes chance in the marks, not an error in the choice of the drawing.
- **Halves of the weave:** 0.836 in the first and 0.580 in the second. The best others reach 0.500 and 0.360.
- **Single words:** one word at a time was exchanged for all listed words of the same width, 613 in all. None fits better. THREE and THEME leave exactly the marks of THERE, and NONE those of MORE, because only outlines are present. These letters are settled by [[dual#the-sentence-in-the-sound|DUAL's sound]], not by the picture.
- **Extent:** the line begins at column 388 and is cut off by the edge of the picture after 7.5 rounds. There is no period. It is in capitals: small letters would be 39 columns wide.
- **The 2022 copy:** 994 pixels are filled in, all inside the outlines. A simple rule, "dark between the outlines is letter", agrees with it at 97.4% of the places, so their places can be worked out from the video. Their strengths cannot. They agree with the gray levels of this drawing at 0.933 (best of 200 others 0.439), and prefer THERE to THREE (0.902) and THEME (0.875), and MORE to NONE (0.903). Whoever filled them in had the older picture, or drew the phrase again in the same typeface, size and manner. This test cannot tell which.
- **Known cases:** 20 phrases of ours were drawn into rows 372 to 380, under GOLDEN's own stripes. With 1 of 8 marks kept all 20 were found, with 1 of 16 17. In a single round all 20 were found with all marks, 15 with half. The ground there is at most 2 of 255, and marks under 16 were not counted.
- **Other places in GOLDEN:** the phrase stands nowhere else. The best likeness outside the line is 0.159. Other texts were not looked for there.
- **Failed checks:** a reading letter by letter without a word list recognized 31% of the letters of known phrases and none whole, so it is no evidence. With capitals only it gave "THIWW IIG ALWAYG BOIIW", which led to the width of the I. Java's drawing does not fit HARVEST.
- **HARVEST's typeface and wording:** in the new drawing DejaVu Sans reaches 0.909 and Liberation Sans 0.484, or 0.903 and 0.841 if the foot of the letters may lie between two pixels. Verdana's widths give the same line as DejaVu Sans, so both pictures may use Verdana. Comma and semicolon still cannot be told apart (0.909 and 0.903); parentheses reach 0.649.
- **Changed on the way:** the word list was saved only before attempt 4, after a page of this wiki had changed. Attempt 3 repeated with the saved list gives 0.414, 0.485 and 0.439 for the best others, and the same outcome. The second way of fitting letters to pixels (FreeType's interpreter 35) was run on HARVEST only.
- **Could not see:** Verdana's true letters; other typefaces that are not installed; which program drew the line.
- **Later result, December 25, 2026:** with the real typeface [[test-log-pictures#are-the-tiny-texts-of-golden-and-harvest-drawn-in-verdana|the phrase reaches 0.921]], the best of the same 1,200 others 0.571. The widths taken from memory were right.
- **Raw results:** `CHECKS.txt` and the `.txt` and `.tsv` files in `analysis/golden-line/`

::image analysis/golden-line/golden-line-video-and-drawing.png | The video, the phrase drawn, its letters, and the best other phrase
::evidence analysis/golden-line/verdana.txt | the fourth attempt, with the exchanged words
::evidence analysis/golden-line/heldout.txt | the marks that no fit had used

### Are the tiny texts of GOLDEN and HARVEST drawn in Verdana?
GOLDEN's line is drawn in Verdana at 4 pixels: 0.921, against 0.562 for the next typeface and 0.571 for the best of 1,200 other phrases. HARVEST's line is probably Verdana too, at 5 pixels (0.937), but DejaVu Sans comes close (0.909). The missing letters "ge o" were drawn and then covered or cut away.

**Question:** are the tiny lines of [[golden#the-text|GOLDEN]] and [[harvest#the-sentence-about-art|HARVEST]] drawn in the typeface Verdana, which program draws in this way, and why are four letters of HARVEST's sentence missing?

- **Date:** December 25, 2026. **Status:** run once. Criteria written before the typefaces were opened; later additions are dated in `CHECKS.txt` in the order they were made.
- **Inputs:** the frame colors of both videos; Microsoft's core fonts for the web, unpacked from the project corefonts on SourceForge and not run (Verdana, Arial, Tahoma, Trebuchet MS, Georgia, Times New Roman, Courier New, Andale Mono, Arial Black, Comic Sans, Impact; plain and bold where supplied); DejaVu Sans and Liberation Sans.
- **Method:** the drawing of [[test-log-pictures#do-goldens-marks-alone-show-the-words-there-is-always-more|the earlier test]], unchanged: letters not fitted to the pixels, widths rounded to whole pixels, every pixel over 2 of 255 is letter, outlined, row averages removed. The letters and widths now come from the real files. The 1,200 other phrases are the same.
- **Run:** `python -B analysis/tiny-typeface/real.py FOLDER_WITH_TTF`, then `gap.py`, `words.py`, `programs.py` and `figure.py` in the same folder. `programs.py` also needs an empty folder.

| Typeface | GOLDEN's phrase, 4 pixels | Best of 1,200 others | HARVEST's sentence, best size |
| --- | --- | --- | --- |
| **Verdana** | **0.921** | 0.571 | **0.937** (5 pixels) |
| DejaVu Sans | 0.562 | 0.483 | 0.909 (5) |
| Arial | 0.432 | 0.519 | 0.489 (6) |
| Liberation Sans | 0.432 | 0.519 | 0.484 (6) |
| Tahoma | 41 columns wide, not 51 | – | 0.421 (6) |
| Times New Roman Bold | 0.435 | 0.443 | 0.048 (6) |
| All others | 0.378 at most, or a wrong width | – | 0.183 at most |

- **Criteria met:** the phrase had to lead all others by 0.10 in the whole and in the first half (0.350 and 0.341). Verdana had to lead every other typeface for GOLDEN by 0.05 (0.359). In rounds 2 and 3, which no fit had used, the phrase had to lead 1,000 others by 0.10 (0.786 against 0.449). HARVEST had to reach 0.85 with Verdana first.
- **Criterion not met:** for HARVEST, Verdana leads DejaVu Sans by 0.028, where 0.05 was asked. From HARVEST alone the typeface is therefore not named.
- **The imitation was right:** all 57 widths taken from memory agree with the file.
- **Single words:** of 613 exchanged words none fits better. THREE and THEME still equal THERE, and NONE equals MORE.
- **The gap:** none of 204 drawings (all typefaces listed, 4 to 8 pixels, three ways of placing) leaves the place empty. The parts before and after the gap lie in the same row and at the right distance, so the line is one piece. If a black box is laid over columns 426 to 436 of the finished drawing, all pixels in columns 421 to 442 agree with the video. If the four letters are left out instead, 9 differ: the last mark beside n is cut off, and one edge of the o is left. The box was the best of about 150 places and widths; the next best leaves 2 differences. This comparison was added after the pixels had been seen and had no mark. Who or what removed the letters, and how far the box reaches up and down, is unknown.
- **Punctuation:** the comma (0.937), the semicolon (0.932) and a question mark for the dash (0.922) cannot be told apart. Parentheses (0.676), a hyphen, a long dash and no comma are excluded by the margin of 0.074.
- **Programs:** both lines are drawn in this way by Java 2D, cairo and Pango (widths in whole pixels), Firefox and Pillow, each 0.921 and 0.936. ImageMagick, FFmpeg, librsvg and Ghostscript are not above 0.595 as they were called here. LibreOffice gave no usable picture. Five programs agree, so none is identified. Verdana comes out the same with fitting to the pixels switched on or off at these sizes, so "not fitted" is a property of the typeface here and no trace of a program.
- **Ideas, not tested:** Verdana's file asks Windows to smooth letters of up to 8 pixels without fitting them, and Windows' older text drawing (GDI) uses widths of whole pixels, so it may give the same line. GDI+, Paint.NET and GIMP could not be run. Which program made the outlines was not examined.
- **Could not see:** Segoe UI, Calibri and Microsoft Sans Serif, which are not free. Newer versions of Verdana. Verdana is supplied with Windows and macOS and can be installed elsewhere, so it does not show the system.
- **Raw results:** `CHECKS.txt` and the `.txt` and `.tsv` files in `analysis/tiny-typeface/`

::image analysis/tiny-typeface/tiny-typeface.png | Both lines: the video, real Verdana, and the second-best typeface
::evidence analysis/tiny-typeface/real.txt | all typefaces and sizes
::evidence analysis/tiny-typeface/gap.txt | the held-out rounds and the missing letters
::evidence analysis/tiny-typeface/programs.txt | the programs

### Does any other picture hold tiny writing drawn like GOLDEN's and HARVEST's?
None was found. A program that is told no words finds and reads the known lines of GOLDEN and HARVEST, and nothing else in 111 versions of the pictures. In most of them a white line of 20 characters would have been found from 4 or 6 pixels up. Six are blind, and faint writing could be missed.

**Question:** [[golden#the-text|GOLDEN]] and [[harvest#the-sentence-about-art|HARVEST]] hold tiny lines, [[test-log-pictures#are-the-tiny-texts-of-golden-and-harvest-drawn-in-verdana|drawn in Verdana and reduced to their outlines]]. Does any other picture hold writing made in this way?

- **Date:** December 25, 2026. **Status:** run once. The criteria were written first; nine later changes are dated in `CHECKS.txt`. Changes 1 to 5 were made while the controls were being run, before the other pictures were searched, and 6 to 9 after it.
- **Inputs:** 111 versions of the pictures at their true sizes: panels and woven halves apart, [[brother|BROTHER]] and [[clean|CLEAN]] in the corrected layout, [[depth|DEPTH]], the ⊕ pictures, nine from the disputed channels, and ten 3D series laid out flat. Verdana from Microsoft's core fonts for the web.
- **Method, search:** Verdana at 3 to 12 pixels, as outlines and (from 5 pixels) as filled letters. Every column of pixels is compared with the columns that such text has. At the best places a line is then laid letter by letter with Verdana's true widths and a model of English. The program covers four directions, each also mirrored, light and dark writing, each color channel, the highest and lowest channel, and the gray pixels alone.
- **Method, limit:** each picture is compared with 4 to 12 copies of itself that keep its texture and lose its shapes. Each size and style has its own limit, set so that about 1 picture in 20 passes by chance.
- **Method, reading:** a place above the limit is read, and 1,000 shuffled copies of its surroundings are read in the same way. A reading counts if its score and its number of letters in English words are above all of them.
- **Run:** `pictures.py`, `controls.py`, `scan.py`, `candidates.py`, `second.py`, `limits.py`, `edges.py`, `edges_read.py`, `cuts.py`, `table.py` and `figure.py` in `analysis/verdana-search/`; the first lines of `lib.py` name the two settings they need.
- **Control, known lines:** both are the best place of their picture. HARVEST scores 5.2 times its limit and is read as "Art is a diverse rently of humen actividep in creating visual, suditery or performing artifects": 83% of its characters are right. GOLDEN scores 4.3 times its limit. The program finds that the line repeats every 51 columns and reads "NOWITHERE IS ALWAYS": 85% right, with MORE read as NOWI.
- **Control, lines drawn by this project:** of 20 phrases in each picture 20 were found in BROAD, RAPID and BROTHER, 19 in CLEAN and 15 in BRILL. The reader alone, on black, has 72% of the characters right at 4 pixels, 93% at 5 and at least 98% from 6 on.
- **Result:** 12 versions without a known line passed their criterion, where 5 or 6 are expected by chance. No words can be read in them.

| Picture | Best score, in limits | Likeness of picture and drawing | Reading |
| --- | --- | --- | --- |
| HARVEST | 5.16 | 0.90 | the known sentence |
| GOLDEN | 4.30 | 0.67 | the known line |
| RAPID, its rows of rings | 3.40 | 0.54 | none |
| BROAD, rows 871 to 879 | 2.00 | 0.47 | none |
| BREADTH, contrast raised | 1.23 | 0.39 | none |
| HARVEST, bottom panel | 1.16 | 0.27 | none |
| UPRIGHT, average | 1.13 | 0.25 | none |
| BRILL 49999 | 1.12 | 0.42 | none |
| JALVINSACH, MOTH and four parts of GOLDEN | 1.01 to 1.07 | 0.26 to 0.37 | none |
| The other 94 versions | under 1 | – | not read |

- **BROAD:** a second place, rows 385 to 393, narrowly passed both marks of the reading with 15 letters in words. Other places of BROAD, read in the same way, give 16, and the drawing fits at 0.39. In 18 of 20 lines drawn by this project it fits at 0.90 or more. This place is therefore not counted as writing.
- **The two highest places, enlarged:** RAPID's is a chain of equal rings, and BROAD's consists of separate dashed rows. Both share long level lines with small outlined writing, which explains their scores.
- **First and last rows:** the first and last 16 rows of 106 versions were also judged alone. Eight passed, one of them with GOLDEN's known line, where 5.3 are expected by chance. None could be read.
- **Other covered places:** open. The missing letters of HARVEST are found again as a gap of 11 columns in an unbroken band of marks. Gaps of this kind also stand in 26 other versions, but the test cannot tell a covered place from an empty part of a drawing.
- **Failed marks:** BRILL, 15 of 20 lines, where 16 were asked. The first rule for a reading, the share of letters in English words, rejected HARVEST's own sentence and was replaced by their number. The new rule accepts 15 of 20 lines drawn by this project, where 16 were asked; it can reject lines of fewer than about 20 letters. In GOLDEN's woven half alone the known line is found but not read. A first test for covered places did not find HARVEST's.
- **Could not see:** NIL, BRING, LEE, EL, RIA and one of the three charts of DUAL's colors, where lines drawn by this project were not found at any size. At a quarter of the full strength they were not found in 34 versions. CULLET, LOYAL, CAB and nine other versions show them only at 12 pixels. The limits were measured for outlined, upright lines of 20 characters; shorter or filled ones may be harder to find. Other typefaces were not searched. For DIAGONAL, STEM, LOCUS, SLIM, POINT and ROOT the length of the rows is assumed, and a wrong length would hide writing. Of MOTH one video was searched, of LOCUS two. The seasons of the first channel were left out.
- **Raw results:** `table.tsv` (every version with its score and its smallest line) and the `.txt` and `.tsv` files in `analysis/verdana-search/`

::image analysis/verdana-search/verdana-search.png | The two known lines as the program found them, each above the drawing of the text it read, and the place in BROAD that is not counted as writing
::image analysis/verdana-search/highest-without-text.png | The two highest places without a known line, six times enlarged. Top: RAPID, rows 204 to 227. Middle and bottom: BROAD, rows 862 to 885, columns 187 to 586, brightened
::evidence analysis/verdana-search/table.tsv | every version: score, limit, smallest line found
::evidence analysis/verdana-search/candidates.txt | the readings, beside shuffled texture and lines drawn by this project
::evidence analysis/verdana-search/planted.txt | the control with 100 phrases

### Which typeface is HARVEST's sentence drawn in?
Likely Verdana, by a later test. In this one DejaVu Sans at 5 pixels and Liberation Sans at 6 pixels fitted almost equally well.

**Question:** in which typeface is the sentence in [[harvest|HARVEST]]'s picture drawn?

- **Date:** December 25, 2026. **Status:** run once, no criterion set beforehand.
- **Inputs:** HARVEST's frame colors, rows 289 to 300, columns 379 to 700.
- **Method:** the sentence was drawn in ten installed typefaces at 4 to 8 pixels, outlined, with row averages removed, and compared with the picture by its likeness (0 is unrelated, 1 identical).
- **Run:** `python -B analysis/fresh-reader/harvest_picture_typeface.py HARVEST.rgb FONT...`
- **Result:** DejaVu Sans 0.668, Liberation Sans 0.654, Adwaita Sans 0.445, the others at most 0.129. In the 126 places where the two best drawings differ, the missing letters left out, the picture follows DejaVu Sans at 69.
- **Result, wording:** with both typefaces the form with parentheses is clearly worse (0.489 and 0.464), and comma and semicolon cannot be told apart. The version of the article does not depend on the typeface.
- **Could not see:** Arial, Verdana and other typefaces that are not installed. The letters of Liberation Sans have the widths of Arial's. Noto Sans and DejaVu Serif Condensed had no size of the right length.
- **Later result, December 25, 2026:** [[test-log-pictures#are-the-tiny-texts-of-golden-and-harvest-drawn-in-verdana|real Verdana fits best]] (0.937), DejaVu Sans reaches 0.909 and Arial 0.489. The near tie of 0.668 and 0.654 came from the older way of drawing.
- **Raw results:** `analysis/fresh-reader/harvest_picture_typeface.txt`

### Which rows of HARVEST are the colored lines around the bottom panel? <span id="which-rows-of-harvest-are-the-coloured-lines-round-the-bottom-panel"></span>
Rows 325 and 326 above the panel, and rows 627 to 629 below it.

**Question:** where do the colored lines around the bottom panel of [[harvest|HARVEST]] begin and end?

- **Date:** December 25, 2026. **Status:** run once; noticed by eye, then counted.
- **Inputs:** HARVEST, read again from the WebM file.
- **Method:** in the columns that are black near the panel's edge, the share of lit pixels was counted row by row.
- **Run:** `analysis/fresh-reader/harvest_picture_frames.py`, then `analysis/fresh-reader/harvest_picture_settings.py`
- **Result:** of the 164 columns that are black in rows 618 to 624, 86%, 96% and 83% are lit in rows 627, 628 and 629, against 4% in row 626. In 97 to 100% of the lit pixels each color is under 60 or over 200. Rows 325 and 326 are black from column 374 to 386. In rows 327 to 629 the first column is gray in 99% of the rows, and the second in 31%.
- **Could not see:** the purpose of the lines.
- **Raw results:** `analysis/fresh-reader/harvest_picture_settings.txt`

### Which version of Wikipedia's article is written in HARVEST?
The version that stood on Wikipedia from December 25, 2015, to June 21, 2016. No other version has the dash and the comma, and the line in the picture fits them in place.


- **Question:** which version of Wikipedia's article "Art" has the sentence written in HARVEST, and what is its punctuation?
- **Date:** December 25, 2026. **Status:** version identified by the picture and the history of the article together.
- **Inputs:** the list of the 127 versions of the article from January 1, 2014, to October 10, 2016, and the texts of all of them, from Wikipedia's public interface; the line in rows 291 to 297, columns 379 to 700 of HARVEST's picture.
- **Method:** the first sentence was read in every version. Then 37 forms of the line, with different dashes, parentheses, footnote marks, empty boxes and wrongly encoded characters, were drawn and compared with the picture by their likeness (0 is unrelated, 1 identical). They were first drawn large and reduced, with a free letter width. After that failed its control they were drawn directly at 5 to 7 pixels, with no free width.
- **Run:** `analysis/art-versions/fetch.py`, `analysis/art-versions/table.py`, `analysis/art-versions/forms.py`, `analysis/art-versions/shift.py`, `analysis/art-versions/direct.py`, `analysis/art-versions/direct_look.py`.
- **Result, history:** the article had five opening sentences in this time. Up to December 25, 2015, 15:55 UTC, the sentence goes on "and the products of those activities", in three forms. From then until June 21, 2016, 02:43 UTC, it reads "artifacts – artworks, expressing the author's imaginative or technical skill". After that, and still when HARVEST was posted, it reads "artifacts (artworks), expressing". Ten of the 127 versions were not fetched, because their checksum is that of a text already held. The first of the two dates had been published by mnat, the second by the community's page; both are confirmed.
- **Result, line:** drawn directly in DejaVu Sans at 5 pixels, the usual reading reaches 0.668, the highest of all forms. Liberation Sans at 6 pixels reaches 0.654, and a later test [[test-log-pictures#are-the-tiny-texts-of-golden-and-harvest-drawn-in-verdana|found Verdana to fit best]]. No reduced drawing exceeds 0.522. The form with parentheses reaches 0.489, so the line was not copied from the version of September 11, 2016. Four forms are within the margin of 0.074: a semicolon for the comma (0.665), a question mark (0.654) or the letter "â" (0.647) for the dash, and a long dash without a comma (0.633).
- **Correction:** [[test-log-pictures#is-the-sentence-in-harvest-certain-to-its-last-character|the earlier test]] found the words after "artifacts" 2 or 3 columns too far right, and took this for a sign of other punctuation. The same shift appears when the usual reading is drawn in one typeface and judged with another. It comes from the typeface.
- **Empty columns:** no other wording fits the opening better than "diverse range of". Every version has these words, and the letters on both sides stand in their places, so "ge o" is missing from the picture and not from the text.
- **Control:** four lines of known punctuation, with 10% of their pixels changed. The reduced drawings recognized none of them, the direct drawings all four.
- **Missed marks:** by the picture alone, a form was to count as identified only if it led all others by 0.074. The usual reading leads the semicolon by 0.003. The four forms within the margin occur in no version of the article, and the only other form that does, with parentheses, is 0.179 lower. The direct drawing was added after the first results had been seen, with its criteria written before it was run.
- **Could not see:** copies of the article on other sites, which may have another punctuation, and when the text was copied. An old version can be used at any later time, so only the earlier limit is firm. The controls were drawn in Liberation Sans, not in DejaVu Sans. "Diverse group of" fits the opening almost as well as "diverse range of" (0.598 against 0.632).
- **Raw results:** `analysis/art-versions/CHECKS.txt`, `analysis/art-versions/versions.tsv`, `analysis/art-versions/openings.txt`, `analysis/art-versions/forms.txt`, `analysis/art-versions/shift.txt`, `analysis/art-versions/direct.txt`, `analysis/art-versions/direct_look.txt`.

### Is HARVEST's striped rectangle a list of 3D points?
It is not shown to be one. Its colors follow a rule that lays them on a folded sheet, and they do not change every six pixels as those of the dark bands do.

**Question:** the dark bands of [[harvest|HARVEST]] turned out to be a list of small squares in 3D. Is the striped rectangle, rows 39 to 138 and columns 35 to 152, another?

- **Date:** December 25, 2026. **Status:** run once.
- **Inputs:** HARVEST's frame colors at 700 to a row.
- **Method:** in a list of faces the color jumps every 3, 4 or 6 pixels. The strength of these periods in the changes along the rows was compared with 1,000 random orders, and with the dark bands in the same columns.
- **Run:** `python3 -B analysis/harvest-rectangle/period.py`, then `texture.py OUT.png`
- **Result:** at a period of six the rectangle has 1.65 times the middle strength, the random orders at most 1.33. The strongest period, however, is 8.3 in the upper half and 6.9 in the lower, a broad rise that slow drift along the rows gives as well. The dark bands have a sharp peak at 6.0, of 3.0 in the same columns and 10.6 over the whole rows. The criterion was met, but the result does not count as evidence for a list.
- **Result, colors:** the lowest of red, green and blue is about 0.19 of the highest in most pixels. As positions in space such colors always lie on a folded sheet, whatever they came from.
- **Known before:** the rows are sorted by color (27 falls, 200 random orders at least 34), and the test for the order of Remesh inside the rows was missed (4.1, random trials up to 4.6).
- **Corrected on the way:** neighboring rows at first seemed to vary alike (0.90). The cause was the picture that touches the last 18 columns; without them the value is 0.30, and 0.08 for rows two apart.
- **Could not see:** a list whose colors were smoothed before the video was made.
- **Raw results:** `CHECKS.txt`, `period.txt` and `texture.txt` in `analysis/harvest-rectangle/`

### Do other flat pictures join up with copies of themselves at the edges?
Only BROTHER was confirmed, together with the top and bottom of ⊕BROTHER, a picture of another channel. No verdict is given on the others, because the test failed its own control: REDLOC and CFO, which count as joining, did not pass. In REDLOC the reason is that two level bars cross the whole picture and make any two columns alike.

**Question:** the edges of [[brother|BROTHER]] continue on the opposite side. Is this so in other flat pictures, among them [[delock|DELOCK]], [[sqen|SQEN]], [[rapid|RAPID]] and the part of [[form|FORM]] that [a first pass](/wiki/file/analysis/brother-texture/seams.txt) had named?

::image analysis/edges-join/seams.png | Four pictures moved by half, so that opposite edges meet at the orange marks. Below, the likeness of the two edges (orange) beside that of neighboring lines and of lines at least a quarter of the picture apart. Thin marks: middle value; bars: 95% of the pairs

- **Date:** December 25, 2026. **Status:** two versions, each run once, the second written after the first had failed. Criteria were written before each.
- **Inputs:** 58 pictures and parts at their known sizes (`pictures.txt`), with 98 pairs of opposite edges judged in the first version and 97 in the second. Lists of 3D points, the numbered seasons and STRAND were left out, because their edges are unknown or have no meaning.
- **Method:** the likeness of the two edge lines is compared with that of neighboring lines and with that of all pairs of lines at least a quarter of the picture apart. A join has to be at least half as strong as inside, stronger than one row further on, and pass a correction for the number of tests (Holm, 5%). The second version removes slow shading and chooses scale and depth by the lines inside, without the edges.
- **Run:** `pictures.py FOLDER`, `join.py FOLDER`, `join2.py FOLDER`, `after.py FOLDER` and `figure.py FOLDER` in `analysis/edges-join/`
- **Result, passed in both versions:** BROTHER left to right (0.20, neighbors 0.25) and top to bottom (0.26, neighbors 0.27), and [[sn-brother|⊕BROTHER]] top to bottom. In the bar heights of ⊕BROTHER alone the edges are alike by 0.43 (neighbors 0.24), more than at any of the 99 other shifts and in any of 2,550 distant pairs. Its left and right edges do not pass (0.01).
- **Result, named by the first pass:** RAPID top to bottom reaches 0.54, but so do half of all distant rows. The first 416 columns of FORM reach 0.18 from top to bottom, less than 94% of distant rows. Neither passes on any side.
- **Result, DELOCK:** in the opening frame, which does not move, the edges are alike by −0.05 on both sides, where neighbors reach 0.85. Of the pairs of neighbors inside, 95% or more would have passed. This is a statement on the frame with its white grid, and not on the picture under it.
- **Result, SQEN and RESQEN:** they cannot be judged. With 32 lines there are too few distant pairs to pass the correction.
- **Result, REDLOC:** left and right are alike by 0.31. Distant columns reach 0.35 in the middle, and 60% are as alike as the edges. Rows 69 and 80 are lit over 100% and 94% of the width. The earlier comparison with shifted edges broke these bars apart and so made the edges stand out.
- **Result, CFO:** left and right reach 0.11 to 0.12, with 2 to 17% of distant columns as alike, depending on the scale. This neither confirms nor excludes [[cfo#joining-copies|the join described on its page]].
- **Control:** of 17,797 windows cut out of the pictures, whose edges cannot join, 0.20% passed. No strip of a larger picture passed (BRINE, BRILL 49999, DEPTH; NIL has an empty edge). Neighboring lines inside pass in 80% or more of cases for only 20 of the 97 pairs, so most pictures are too fine for this test.
- **Failed checks:** both versions had to find BROTHER and REDLOC or CFO, and found BROTHER only. In the first version HARVEST, its lowest panel and one panel of GOLDEN also passed. With shading removed they do not; in HARVEST borders and gaps between panels lie at equal heights on both sides.
- **Added after the runs:** the plain-gray figures of REDLOC and CFO, and the bar heights of ⊕BROTHER. They explain the failure and decide nothing.
- **Could not see:** joins of a part of an edge, joins with a shift, and joins that show only as broad bands, as in CFO.
- **Raw results:** `CHECKS.txt`, `result.txt`, `result2.txt`, `after.txt`, `join.tsv` and `join2.tsv` in `analysis/edges-join/`

### Do HARVEST's top left panel and BROTHER hold a part of themselves twice?
Yes, both. HARVEST's second picture very likely is the first with a copy of itself, turned by about 20 degrees. In BROTHER one square stands twice, which is why its edges join.

**Question:** mnat published both on December 25, 2026. Are they confirmed by separate code?

- **Date:** December 25, 2026. **Status:** criteria written before each run; later additions are marked in `CHECKS.txt`. BROTHER was confirmed by a second program.
- **Inputs:** the frame colors of [[harvest|HARVEST]] at 700 to a row, and [[brother|BROTHER]] at 512 × 512.
- **Method, HARVEST:** the first picture at every angle and shift over the second, only where the first is black.
- **Method, BROTHER:** the picture on itself at all 262,143 moves; then opposite edges, inside and outside the square.
- **Run:** `python3 -B analysis/mnat-repo/pictures/turned2.py`, then `turned3.py FOLDER`, `turned_fig.py FOLDER`, `square.py`, `square2.py` and `coordinator_check.py`
- **Result, HARVEST:** 0.77 at 19 degrees; at most 0.63 more than 5 degrees away; 0.51 mirrored.
- **Result, BROTHER:** the move by 256 rows and 256 columns is third of all moves, after two by a single pixel. Edges join within the copy (0.40 and 0.39) and not between (0.09 and −0.04). In the second program the surroundings of 20.5% of all places are alike at this move, and of at most 0.3% at 60 others.
- **Failed checks:** over the whole panel the second picture fits the first best without a turn (0.72), because it contains it. The right half of HARVEST's panel alone does not find the place. The second program at first used a drawing at double size and found nothing.
- **Corrects:** [[test-log-pictures#what-rule-turns-one-woven-picture-into-the-other|the entry on woven pictures]] found no rule for HARVEST. It had tried quarter turns only.
- **Could not see:** what either picture shows, and which program was used.
- **Raw results:** the `.txt` files in `analysis/mnat-repo/pictures/`

### Are the dark bands of HARVEST a surface in 3D?
Yes. They form two sheets, listed box by box. They very likely consist of small squares, in the order in which Blender's tool Remesh lists the points of a surface. Whether they show ground cannot be told, because any relief is as small as the error of the video.

**Question:** the 2022 answers call "3D composite bands" of DEPTH and [[harvest|HARVEST]] "terrain details as 3D (I believe)." Do the dark rows 630 to 699, with red, green and blue as three directions, draw a surface, and does it match real ground?

- **Date:** December 24, 2026. **Status:** surface and order confirmed by two programs; ground undecided.
- **Correction:** a first test on the same day found "no surface". This was wrong. It mixed the two sheets, which lie 2 levels of blue apart, used single pixels, whose blue moves in steps of 2, and did not test the order of the rows.
- **Inputs:** HARVEST's frame colors at 700 to a row; the saved video; this project's copy of the order of Blender's Remesh; the height model Copernicus GLO-30.
- **Method:** a cube is halved again and again, and each place gets a number from the halves it lies in. In a list made by Remesh these numbers rise. This was tested between the rows and inside them. The places where the color jumps show how many pixels belong to a square.
- **Run:** `sh analysis/harvest-bands/run.sh WORK`, put together afterward and not yet run as a whole; the first test is `sh analysis/harvest-ground/run.sh`
- **Result, order of the rows:** 2 falls in 67 neighboring pairs. In 500 random orders, each with its own best cube, there are at least 23.
- **Result, order inside the rows:** 0.719 of the pairs rise, against at most 0.672 for seven other orders of the directions and 0.684 for 500 wrong cubes.
- **Result, squares:** six pixels each, which is two triangles of three corners. 47% of the jumps fall at one place in six, against at most 29% in 2,000 trials.
- **Result, rows:** each begins one point further inside its square than the last. On a flat, full square the rows would lie about 5,900 to 6,400 points apart, of which 700 are shown. **Corrected on December 26, 2026:** [[test-log-pictures#how-large-is-the-list-behind-harvests-dark-bands|a flat rectangle with one fixed step does not give the rows]], so this distance is not established.
- **Result, two sheets:** the second is higher at all 42 places where rows of both meet, by 1.95 levels in the middle. A separate program gives 1.79 levels, and 88% of 798 places.
- **Result, relief:** not shown. The means of the rows spread by 0.42 and 0.38 levels in the two sheets. Twenty flat slabs sent through the same kind of video reach 0.35 and 0.43.
- **Result, ground:** no search was made. In a trial with a relief of 0.3 level the true place was found in 3 of 20 cases, although its scale and position were given.
- **Missed marks:** jumps in the first group of rows 39.2%, where 40% was required. Remesh's own rule for the squares on the cuts is nearer in 18 of 31 pieces, where two thirds were required, and over whole rows it fits no better than the plain order of the boxes. The squares, and Remesh as the program, are therefore very likely and not proven.
- **Could not see:** a relief under about one level of blue. The imitation of the video is not exact.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/harvest-bands/`; the first test in `analysis/harvest-ground/`; the separate program is `analysis/mnat-repo/pictures/coordinator_check.py`

### How large is the list behind HARVEST's dark bands?
Not known. A flat rectangle and one fixed step do not give the rows of the bands, although the method found the step in all 20 made rectangles. A flat sheet of another outline is unlikely and not excluded. The rows probably hold more squares than a flat sheet has, as small steps in height would add.

**Question:** rows 630 to 699 of [[harvest#in-3d|HARVEST]] show 700 points each of a longer list. Do all rows follow from one flat sheet and one whole number, the distance in the list from one row to the next?

- **Date:** December 26, 2026. **Status:** the flat rectangle is excluded; the extra squares are supported and not proven. The criteria of the first two tests were written before HARVEST was measured. The third test and the control with larger errors were added after their result.
- **Corrects:** [[test-log-pictures#are-the-dark-bands-of-harvest-a-surface-in-3d|the entry on the dark bands]] gives 5,900 to 6,400 points from row to row, and a ninth of the list as visible. The figures are copied correctly from the results, but hold only for a flat, full square. An earlier estimate in the same folder, 6,300 to 8,400, also assumes a flat sheet.
- **Inputs:** HARVEST's frame colors at 700 to a row; the order of the squares calculated from the source of Blender's tool Remesh, with a cube halved eight times.
- **Method, rectangle:** the step, start, four borders, height of the sides and cube were fitted on every second row. The colors of the other rows were then predicted. All 418 steps from 5,899 to 8,401 points were tried.
- **Method, any outline:** each row was laid on the full plane by itself. Where no border lies between two rows, their distance must be the same each time.
- **Run:** `sh analysis/harvest-list/run.sh WORK`, put together afterward and not yet run as a whole
- **Control:** in 20 made flat rectangles, sent through an imitation of the video, the step and all borders were found exactly from either half of the rows. The hidden rows were missed by 1.2 squared levels. Without an outline the step was found in these 20 and in 10 sheets of uneven outline, where 17 to 25 of 44 distances are equal. Ten lists with a changing step were refused by both tests.
- **Result, rectangle:** the two halves of HARVEST's rows give different steps, and the hidden rows are missed by 226 and 159 squared levels. The second sheet gives two further steps. Made rectangles with errors as large as HARVEST's are still solved in four of four cases, with 4.4 to 9.1 squared levels.
- **Result, any outline:** at most 2 of 44 distances are equal. In ten made sheets with errors as large as HARVEST's 7 to 12 are.
- **Result, extra squares:** on a flat sheet, squares 86 places apart in a row are 86 apart in the list. In HARVEST the typical distance is 51 in the first sheet and 52 in the second. The place falls behind in 33 of 35 rows that can be counted in the first sheet and in 15 of 18 in the second, which was examined only after the criterion was written. In 30 made flat sheets 39 of 1,877 counted rows fall behind (2.1%), and in ten of them with errors as large as HARVEST's the criterion was met in none.
- **Failed checks:** the third test had to notice five of six made sheets with a small relief, and noticed four: all three with a spread of 0.6 level, and one of three with 0.3. It is therefore not a proof. With errors as large as HARVEST's, the test without an outline met its full criterion in 3 of 10 made sheets, where 8 were required, although it named the right step in all ten, to within one square. It therefore speaks against a flat sheet of another outline and does not exclude it.
- **Could not see:** the distance between the rows, the size of the list and the share that is visible. A constant step on an uneven sheet is not excluded. The imitation of the video is not exact. The result does not show what the relief would be.
- **Raw results:** `CHECKS.txt`, `planted-list.txt`, `rect-planted.txt`, `rect-harvest.txt`, `inside-planted.txt`, `inside-harvest.txt`, `noisy.txt` and the two `extra` files in `analysis/harvest-list/`

::image analysis/harvest-list/flat-or-not.png | Place of each row on a flat sheet, compared with the number of squares sent since its start. On a flat sheet (left, a made one) the lines stay level, except where a row crosses the edge of the sheet. In HARVEST (right) nearly all sink. Rows that depart by more than 60 squares are left out: 7 of 69 on the left and 21 of 69 on the right

### Does HARVEST's bottom panel show the La Grande 4 reservoir?
Yes. mnat published on December 24, 2026, that the panel is a satellite picture of the La Grande 4 reservoir in northern Quebec. A search with other data and another method found the same place, within about two pixels.

**Question:** does the bottom panel of [[harvest|HARVEST]] fit this reservoir far better than other places?

- **Date:** December 24, 2026. **Status:** confirmed, by two programs. The finer search was stopped after 64 of 133 areas, because of memory.
- **Inputs:** HARVEST's frame colors at 700 to a row, rows 331 to 626, columns 1 to 631; the water map JRC Global Surface Water, 1984 to 2021; the satellite mosaic Sentinel-2 cloudless 2020 by EOX; 903 Landsat and Sentinel-2 scenes up to October 10, 2016.
- **Method:** the directions of the edges in the panel were compared with those of water outlines, without regard to color. The place was fitted on one half of the panel and scored on the other, with every turn in steps of 6 degrees, mirrored and not. mnat's exact position was read only after the search had ended.
- **Run:** `sh analysis/harvest-place/run.sh`, put together afterward and not yet run as a whole
- **Comparisons:** 133 areas of 100 × 100 km at 18 to 250 m to a pixel, where nothing fitted, and 64 at 9 to 18 m.
- **Result:** the best place is 54.134° N, 73.128° W, with north at the top and 15.7 m to a pixel. It scores 0.272; 41 other areas reach at most 0.152, and 21 areas around the reservoir 0.139. mnat gives 54.1340° N, 73.1199° W for the middle of the picture, and this fit 54.1339° N, 73.1196° W for the same point.
- **Each half alone** (added afterward): both put this place first, the left half with 0.344 against 0.195 for the next place, the right half with 0.262 against 0.235.
- **Dry land alone** (added after mnat's figures were read, with the criterion written first): with all water and a border of 91 m left out, the likeness to the satellite picture is 0.503, against at most 0.135 at 400 wrong shifts.
- **Second check:** `coordinator_check.py`, separate code, gives 0.611 for the whole panel and 0.554 for dry land alone. The highest of 1,330 wrong shifts are 0.155 and 0.150, and mirrored or turned by 180 degrees 0.133 at most. Its rules for land and for the smallest overlap were changed after two runs in which the second comparison came out empty.
- **Check of the method:** 6 of 6 real satellite pictures of other places were found, at 0.337 to 0.689.
- **Missed mark:** the first plan required the fits of both halves to agree within the first search. They did not, and the search with each half alone was added for this reason.
- **Could not see:** which picture was used. Its date is unknown: the white areas were compared with 757 usable scenes, the best at 0.428, and wrong positions reach 0.508. What the white-specked areas and the slanted line are is also unknown.
- **Raw results:** `CHECKS.txt`, `summary-18.txt`, `summary-9.txt`, `halves.txt`, `land.txt`, `dates.txt` and `coordinator_check.txt` in `analysis/harvest-place/`

### Which years and season does HARVEST's satellite picture show?
Not known. The method failed its controls: with held scenes damaged as the panel is, it named the right three years in 15 of 40 cases, where 30 were required. HARVEST's panel was therefore not compared with the dated scenes.

**Question:** does the dry land in the bottom panel of [[harvest#the-reservoir|HARVEST]] resemble satellite scenes of certain years, or of a certain season, more than others?

- **Date:** December 26, 2026. **Status:** stopped at the controls.
- **Inputs:** the 903 Landsat and Sentinel-2 scenes already held, red band, 1999 to October 10, 2016. In 77 of them the land is clear. HARVEST itself served only for the mask of its white-specked areas, its share of black, and its likeness to the undated 2020 mosaic (0.359 on this land).
- **Land used:** 19,212 pixels, 10.3% of the panel, at least 16 pixels from the white-specked areas and over 91 m from any place that was water at any time from 1984 to 2021. The water level therefore cannot decide.
- **Method:** the criteria were written first. The picture common to all scenes is subtracted, and what remains is compared, summed over six groups of three years and over three seasons. Two smoothing widths and the rule for the sum were chosen on 37 other scenes. For the controls, scenes were cut to two levels with the panel's 93.1% of black, and noise was added until they resembled the 2020 mosaic as little as the panel does. The scene itself and those within one day of it were left out.
- **Run:** `sh analysis/harvest-year/run.sh PYTHON SCRATCH`, put together afterward; each program was run singly.
- **Failed check, years:** 15 of 40 right, 30 required. Chance gives about 7.
- **Failed check, season:** 24 of 40 right, 34 required. Chance gives about 13.
- **Failed check, other satellites:** with the scenes of the same satellite left out, 14 of 40, 24 required. With the border at the water widened to 182 m, 15 of 40, 26 required.
- **Failed check, mosaics:** 5 of 20 averages or medians of three to five dates from one group of years were dated rightly, 15 required.
- **Checks passed:** season and satellite alone gave the right years in 16.3%, 35% allowed. The years of a partly cloudy scene mixed into the picture came first in 6 of 20 cases, 7 allowed.
- **Added afterward:** without any damage the same 40 scenes gave 19 right for years and 27 for season, and with narrower smoothing and the other rule 28 and 28. The criteria would have been missed even with an undamaged picture. Cut to two levels, without noise, the scenes gave 14 to 17 for years.
- **Could not see:** the years and the season of HARVEST's picture. Nothing is said for or against any date, or for a mosaic of several dates. A web map is often such a mosaic, and even a passed test would then give only the years of its largest part. Other colors, pictures before 1999 and detail finer than about 30 m were not held.
- **Raw results:** `CHECKS.txt`, `calib.txt`, `dev.txt`, `gate.txt`, `gate-cases.tsv`, `why.txt` and `scenes.tsv` in `analysis/harvest-year/`

### Can BRING's place be found on a map, and does another picture show the country around La Grande 4? <span id="can-brings-place-be-found-on-a-map-and-does-another-picture-show-the-country-round-la-grande-4"></span>
No. No place was found for BRING, although terrain that holds a tenth of its variance would have been seen at most scales. GOLDEN, HARVEST's top left panel and JALVINSACH do not show the country around La Grande 4 either, as far as this test can see.

**Question:** the 2022 answers say that [[bring|BRING]] "started from image of aerial terrain (Canadian)." Can the place be found, as it was for [[harvest#the-reservoir|HARVEST's bottom panel]], and does another picture show the same region?

- **Date:** December 24 and 25, 2026. **Status:** run once. Criteria written before each step; the later ones are dated in `CHECKS.txt`.
- **Inputs:** BRING at 147 × 147 with every second pixel empty; [[golden|GOLDEN]]'s bottom right and top left panels, both woven pictures of HARVEST's top left panel, and [[jalvinsach|JALVINSACH]] with its rows moved back; the satellite mosaics Sentinel-2 cloudless 2020 and 2016 by EOX; the water map JRC Global Surface Water.
- **Method:** the brightness of the picture, without its broad shades, was laid on the map at every place, in turns of 3 degrees, mirrored and not, at scales 4% apart. The left half was also fitted alone and the right half scored at the same place, and the reverse. Likeness runs from 0 to 1.
- **Areas:** 300 × 300 km around La Grande 4, by brightness at 7 to 250 m to a pixel for BRING and 10 to 250 m for the others, and by water at 10 to 250 m for BRING. Then, for BRING, 60 to 120° W: 50 to 65° N by brightness at 120 to 250 m, and 50 to 70° N by water at 90 to 250 m.
- **Run:** `python tiles.py s2cloudless-2020_3857 12 54.0 -73.2 170`, `python fetch_wide.py`, then `sh made_and_leads.sh`, in `analysis/bring-place/`. The water files come from the test of HARVEST's panel. The two scripts were put together afterward and not yet run as a whole.
- **Check with made pictures:** terrain of another year was mixed with BRING's own noise and patterns. By brightness 8 to 10 of 10 are found when terrain holds 10% of the variance, at each of six scales from 8 to 225 m. By water this holds from 32 m; at 16 m it takes 35%. At least 65% of BRING's variance is noise that changes from pixel to pixel, so terrain can hold at most 35%.
- **Check with a real place:** HARVEST's bottom panel is found at 54.1336° N, 73.1284° W and 15.70 m, with 0.390 against 0.198 for the best other place. Three pieces of it, cut to BRING's size and with every second pixel removed, are found by brightness; by water one of three.
- **Result, BRING round La Grande 4:** nothing stands out. The best of 144 areas is 7.5 spreads above the middle by brightness, where BRING with its parts moved round, which has no place, reaches 9.5. Held out, the best is 0.211 and the second 0.202. By water the best likeness is 0.261, and one of eight moved copies reaches 0.264.
- **Result, BRING in the wider north:** nothing stands out: held out 0.230 against 0.225 by brightness, 0.262 against 0.257 by water.
- **Result, the other pictures:** two passed one criterion each, JALVINSACH and HARVEST's second picture, and a place of HARVEST's first picture with north at the top was added by choice. All were fitted again in finer steps together with the best fits of every area. None came out ahead by more than 6%, where 20% was asked. HARVEST's bottom panel led by 97%.
- **Could not see:** terrain blended as a difference (at most 5 of 10 found); terrain blurred by four pixels, unless it holds about 20% at 64 m or 35% at 16 m; bent or stretched pictures; finer scales in the wider north, where no made pictures were tried; places south of 50° N, north of 70° N, or west of 120° W. How weak a picture could be found in GOLDEN, HARVEST's top left panel and JALVINSACH was not measured.
- **Not done:** the marks for wrong shifts and for dry land, because no place came so far. To save time the moved copy was not run in the wider north.
- **Raw results:** `CHECKS.txt`, `made-limits.txt`, `made-soft.txt`, `control.txt`, `marks.txt`, `leads.txt` and `water_lead.txt` in `analysis/bring-place/`

The four searches below used about 2,200 images from Wikipedia, Wikimedia Commons, NASA and test-image sites. **The images are not kept** (about 600 MB). `analysis/sources-study/image-lists/` says where they came from, and `all-files.tsv` there gives each one's size and fingerprint. Four test sets (`t-kodak`, `t-wat`, `t-gonz`, `t-ugr`) and two sets of labels (`d-labels`, `d-coins`) have no list of their own, only the site in `NOTES.txt`, or nothing.

Run these from the folder that holds the image folders. They need numpy and OpenCV (5.1.0 was used), here as `PY`. `A` is `PROJECT/analysis/sources-study`.

### What are the dots at FORM's right edge?
They are two layers. The colored dots are a regular pattern whose color depends only on the column. Over the first 66 rows some dots are black instead, and twelve of these form an unbroken slanting line. The black dots are cut off by the picture's upper and right edges. What they show or say is unknown.

**Question:** what are the colored dots at the right edge of [[form|FORM]]? mnat reports that they are no complete DotCode, a printed code made of dots.

- **Date:** December 25, 2026. **Status:** run once. The criteria were written first. The test of the slanting line was added after the line had been seen.
- **Inputs:** the frame colors of FORM 0 to 2, 205 rows of 1,664 pixels.
- **Method:** a lattice of dots, 4 rows apart and 8 columns apart, with each second row moved by 4 columns, was fitted to each video. The shape and the kind of every dot were read. For the black dots it was asked whether the nearest places foretell them, and how long the longest slanting run is in 100,000 random orders.
- **Run:** `form_dots.py`, `form_line.py` and `figures.py` in `analysis/mnat-round17/`
- **Result, shape:** all 48 pink dots of FORM 1 and all 48 of FORM 2 have the same 12 pixels, 4 × 4 without the corners. In FORM 0, 49 of 52 pink or black ones have. They are therefore not a halftone, in which the size of the dots makes the shade.
- **Result, colored dots:** green, dark or pink is foretold by the column alone in 96 of 96 and 104 of 104 cases. No message was seen in them.
- **Result, black dots:** they stand in rows 0 to 65 only, all on the lattice. Two rows at the bottom are complete. Above these, 36 of 84 whole places are black (43%), and the four nearest places do not foretell which (right in 40%).
- **Result, slanting line:** 12 black dots follow one another without a gap, down to the right; the first begins in row 10 and the last in row 50. A run as long came up in 4 of 100,000 random orders. The arrangement is therefore very likely not random.
- **Corrects:** [[test-log-files#do-mnats-remaining-findings-on-sounds-and-signs-hold|an earlier test]] counted black and colored dots together (97% of the places filled) and compared this with the 56% of a DotCode. Only the black ones can carry an on-or-off pattern. Their share, 50% with the two full rows and 43% without, does not exclude such a code by itself.
- **Control:** of 100 made patterns of equal dots and 100 of on-or-off dots, all were named rightly.
- **Failed checks:** halftones were named rightly in 55 of 100 cases and ordered dithers in 79; 90 were asked. None of these 200 was taken for equal dots.
- **Could not see:** what lay beyond the upper and right edges. Since the pattern is incomplete, no sign was read. FORM is on the [[third-channel|third channel]], very probably another maker's.
- **Raw results:** `CHECKS.txt`, `form_dots.txt` and `form_line.txt` in the same folder

::image analysis/mnat-round17/form-black-dots.png | The upper right corner of FORM 0 and the first rows of FORM 1. Left: as posted. Right: the black dots alone, drawn light by this project

### Is BROTHER an edge-filtered copy of a published texture?
BROTHER joins with copies of itself, as textures for games do, and it looks like a picture reduced to its outlines. It was compared with 1,901 textures and other pictures, 111 of them from Unreal's starter content. No copy was found.

**Question:** is [[brother|BROTHER]] the outline of a texture from Unreal's starter content or another freely published set?

- **Date:** December 24, 2026. **Status:** Repeatable. Run three times, the last on the exact layout. The criteria were written first, in `CHECKS.txt`.
- **Inputs:** BROTHER 0 to 31. 111 starter textures, 1,353 pictures from seven official archives (`archives.tsv`), and 437 from public Unreal projects.
- **Method:** each color channel, plain and through six edge filters, is compared with BROTHER at every cyclic shift and 8 turns, whole or repeated 2 to 4 times. A second pass tries sizes from 1/4 to 4. A match must beat every score reached with cut-up copies of BROTHER, and hold in the left, right, top and bottom halves.
- **Run:** steps 1 to 10 in `analysis/brother-texture/README.txt`
- **Result:** no match. The best score is 16.35, where cut-up copies reach 15.96, and it fails in two of the four halves. Over all sizes the best is 14.39, against 14.58. Starter content reaches 11.8 and 13.7.
- **Controls:** textures outlined by this project and passed through video were recovered in 19 of 24 cases, 20 of 24 with a second texture on top, and 15 of 24 at a random size. The five plain ones that were missed had come out blank. The plain copies with lines scored 159 to 379.
- **Rival:** the source may be a texture that was not held, or no texture at all. This result does not separate the two.
- **Changed after looking:** the first run leaned 16 pixels from top to bottom, and the second was up to 8 pixels out in the middle. Each was corrected and everything was run again with the same marks.
- **Could not see:** textures not held, among them about 99 starter names; other than quarter turns; bent or partial copies; many copies at sizes far from 1.
- **Raw results:** `result.txt`, `textures.tsv` and `results/` in `analysis/brother-texture/`

### Five picture tests at the true sizes, with the woven pictures apart
Five older tests used pictures at wrong sizes, or two woven pictures as one. Run again with present inputs, they find nothing new. Their controls show where they cannot see, and two of the old answers claimed too much.

**Question:** do the answers on dithering, weaving, shared shapes, sources and color blends hold with the true sizes and the separated pictures?

- **Date:** December 24, 2026. **Status:** run once, after the known results of each old run had been repeated. Marks were kept where possible. New ones, and tests added after looking, are dated in `CHECKS.txt`.
- **Inputs:** `analysis/shared-sources/set.npz` and the frame colors of [[harvest|HARVEST]], [[jalvinsach|JALVINSACH]], [[fond|FOND]] and [[cullet|CULLET]]. [[fmi|FMI]] is 78 × 92, [[revi|REVI]] 32 × 32, [[bring|BRING]] 147 × 147 with half its pixels lost, [[strand|STRAND]] 599 wide, CULLET 960 wide without its repeats. GOLDEN's bottom right was left out, except in the old gallery used for shapes.
- **Method:** the scripts of the five older entries with new inputs. Added: dithering with the other picture's places hidden; a measure of weaving for small pictures; as luck, pictures of equal roughness without shapes; a search for small sources.
- **Run:** `run_0.sh`, then `run_a.sh`, `run_c.sh`, `run_b.sh`, `run_d.sh`, `run_e.sh` and `run_f.sh` in `analysis/rerun-pictures/`

| Test | Result | Controls |
| --- | --- | --- |
| Dithering, 20 methods | None named for either half of JALVINSACH or FOND, or for the first pictures of GOLDEN and HARVEST. JALVINSACH's halves differ from the nearest method, random dots, by 0.232 and 0.270 (0 is identical). Pictures made with random dots differ from their own family by 0.07 to 0.10 | The right family in 9 to 11 of 11 made pictures. FOND's wide columns: 8, too few to judge |
| Two pictures woven together | None in FMI, REVI, STRAND, BRING or CULLET. CULLET repeats every four columns, because its faces come in fours | 48 of 48 weaves made for BRING, STRAND and CULLET, and no unwoven one |
| Shared shapes | None. The pairs that passed the first mark, which was too weak, did not pass a second test on the unused half of the overlap and on fine detail | BRINE is found in BRILL |
| Sources of woven pictures | FMI, REVI, STRAND and BRING are in none | 11 of 12 cuts of DUAL at STRAND's size are found. None of the cuts as small as the others is found, and half of those of DEPTH at the size of FMI and REVI |
| Color blends | None seen. Highest score 1.28, where MUL has 2.24 to 2.70 and shuffled colors reach 1.39 | Only 7 of 90 measurements of planted blends pass |

- **Corrects:** the entry on [[test-log-pictures#undoing-a-colour-blend|color blends]]. It gave JALVINSACH and GOLDEN a score of 0 for every curve, because most of their pixels are black. They had not been tested.
- **Could not see:** dithering in FOND's wide columns; a second picture in BRING's lost pixels; shapes in pictures as small as RIA; sources of the size of REVI, FMI and BRING; blends over colored pictures. A blend such as a difference would have turned the pure black of GOLDEN, HARVEST and JALVINSACH into a color, so it is unlikely there. For FOND nothing is known.
- **Correction, December 25, 2026, layout:** BROTHER, and very likely CLEAN, leaned in the set used here. Repeated with [[test-log-pictures#were-pictures-laid-out-wrongly-in-the-set-that-many-tests-used-and-which-answers-change|the corrected layout]], the answer is the same. Only the comparison of shapes was repeated, without its rounds of random copies.
- **Raw results:** the `.txt` and `.tsv` files in `analysis/rerun-pictures/`

### Is GOLDEN's bottom right panel Europe seen at a slant?
A slanted view does not improve the likeness to Europe: the best view found is flat. True slanted maps, drawn as similar dots, all score far higher than the panel.

**Question:** do the red areas in the bottom right of [[golden|GOLDEN]] show Europe in perspective, as on a globe or a tilted map in a game?

- **Date:** December 24, 2026. **Status:** Run once. The criteria were written first, in the dated follow-up part of `CHECKS.txt`.
- **Inputs:** `june_22_GOLDEN_version.png`, and the coasts and lakes of Natural Earth (public domain).
- **Method:** a camera looks at a point within 1,200 km of 47 N 5 E, from any direction, at a tilt of 0 to 70 degrees and a distance of 0.7 to 8 panel widths. The surface is a globe or a flat Mercator map. This gives 7 free numbers, against 4 for a flat map. One target, the red areas, and one score were fixed beforehand: the correlation with land over the whole panel, together with the correlation on halves left out of the fit.
- **Run:** `sh analysis/golden-map/run_tilt.sh PYTHON GPUPYTHON FOLDER`. This script was assembled from the commands used and has not been run as a whole.
- **Comparisons:** 1.8 million coarse placings of Europe, and the same search at 150 invented and 80 real places elsewhere.
- **Result:** correlation 0.800 on the whole panel and 0.314 on the halves left out, at a tilt of 1 degree. Of 230 other places, 14 do as well (p = 0.065; the limit was 0.05). Against the 80 real places alone p is 0.025, and against the 150 invented ones 0.093; the criterion was set for both together.
- **Controls:** ten of ten slanted maps drawn as dots by this project were found, with 0.946 to 0.975 on the whole panel and at least 0.647 on the halves.
- **Second check:** `second_route.py`, a separately written program with its own land mask and formulas, gives 0.791 for this placing, and 0.790 and 0.834 for the two flat ones, within 0.01 of the first. It checks the scores and not the search. The count of 14 was made again from `tilt-windows.txt`.
- **Not done:** the green clumps, blue dots and pale lines were not compared with mountains, borders or cities, because no placing passed.
- **Rival:** a loose or stylized drawing of Europe, or a map that fills only part of the panel, could give such a score. So could no map at all, as the 14 other places show.
- **Could not see:** those two kinds of map, and slanted views of other parts of the world. The idea of Europe came from looking at this panel, so the test is not independent of that impression.
- **Raw results:** `CHECKS.txt`, `placings.json` and the files that begin with `tilt` in `analysis/golden-map/`

### Is GOLDEN's bottom right panel a map?

It is not shown to be one. Western Europe fits better than 17 of 18 comparable places, which narrowly does not meet the criterion set, and a real map drawn in the same way fits clearly better.

**Question:** do the red areas and lines in the bottom right of [[golden|GOLDEN]] show Europe, or any other place, with paths across it?

- **Date:** December 23 and 24, 2026. **Status:** Run once. Criteria were written first; every change is dated in `CHECKS.txt`. The stricter Europe test was added after the first Europe mark was passed, and before it was run.
- **Inputs:** `june_22_GOLDEN_version.png`, HARVEST's frame colors, and Natural Earth coasts, lakes, borders and rivers (public domain; not kept).
- **Method:** red areas are cut from the density of dots. They are compared with land and sea at widths of 500 to 20,000 km, every 5 degrees, mirrored or not, in up to seven projections. The best placings are refined, with and without slight bending. Fits on one half are scored on the other.
- **Run:** `sh analysis/golden-map/run.sh CPUPYTHON GPUPYTHON FOLDER`
- **Comparisons:** 449 million placings on Earth, and a similar number on each of 20 invented worlds.
- **Result, world:** best correlation 0.833 (southern Mexico, 811 km wide); invented worlds reach 0.850. Held out, 0.184 against 0.278. No half agrees with the whole.
- **Result, Europe:** best 0.842, with western Europe 1,831 km wide, turned 18 degrees and bent. This passed the first mark (20 invented worlds, highest 0.833). Against 230 windows elsewhere the corrected chance is 0.056; the limit was 0.05.
- **Result, lines:** the four longest depart from the best single arc by 1.8 to 2.7 times the scatter about a free curve; drawn arcs reach 1.14. In the Europe placing they do not follow coasts, borders or rivers (0.018).
- **Controls:** 19 of 20 real maps drawn as similar dots were found from the whole panel. Ten bent maps of the Europe placing score 0.918 to 0.987.
- **Failed checks:** drawn missile arcs did not pass the mark for common end points, so that mark says nothing. Maps of lines alone were found in 6 of 10 cases.
- **Two groups of rivals:** 8.6% of 150 invented windows and 1.2% of 80 real places elsewhere fit as well as Europe. The criterion was set for both together. The idea of Europe came from a person who had looked at the panel, before any map was compared with it.
- **Later result:** the panel [[test-log-dots#what-are-the-white-streaks-in-goldens-bottom-strip-made-from|very likely runs on to the last row]]. The 93 rows of the strip, 676 to 768, were not used here.
- **Could not see:** strongly redrawn maps, and maps filling only part of the panel. Slanted views were tested later, [[test-log-pictures#is-goldens-bottom-right-panel-europe-seen-at-a-slant|for Europe only]].
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/golden-map/`

### Can AI viewers name the subject of a damaged picture?

Three AI viewers named 65% of 40 known pictures that this project had damaged to resemble the composites. They also agreed on wrong subjects in 10 of 38 pictures, so the test did not pass its own gate and no composite was shown to them.

**Question:** can the subject of a flat composite be named reliably by viewers, judged by how often they are right on pictures whose subject is known?

- **Date:** December 23 and 24, 2026. **Status:** Run once, stopped at the gate. Criteria were written first, and the one change (two more figures for the level of damage) was made before any viewer started.
- **Inputs:** 40 free pictures from Wikimedia Commons, listed in `sources.tsv`, and four pictures without a subject made by this project.
- **Method:** four kinds of damage, ten pictures each: sharpened, few colors, sparse dots, very small. The middle of each kind lies within the range of the composites in four figures: likeness of pixels two apart, share of lit pixels, grain, and share of values cut to black or white. Each of three viewers (AI agents of one model) saw every picture as it stands, mirrored or turned, and gave up to three subjects with a confidence.
- **Run:** `sh analysis/blind-subjects/run.sh PY WORK`, with the viewers started by hand between the steps
- **Criterion:** at least 15 of 30 first guesses right in a kind, and agreement between viewers clearly linked to being right.
- **Result, first guesses:** 78 of 120 right. Sharpened 25 of 30, few colors 21, very small 19, sparse dots 13. Dark dots with every second row lost: 0 of 15.
- **Result, agreement:** two or three viewers agreed on 38 of 40 pictures, and the agreed subject was right in 28. The link did not reach the mark (Fisher's test, p = 0.085, under 0.05 required). The gate was not passed.
- **Shared mistakes:** all three viewers saw a person in an owl, clouds in sea waves, and a building in a chair and in a castle. Two saw a cell nucleus in the Moon.
- **Seen afterward, not a result:** first guesses with a confidence of 60 or more were right in 72 of 78 cases, the others in 6 of 42.
- **Badly chosen mark:** with only two pictures without agreement, Fisher's test could hardly be passed.
- **Viewers not blind:** they had received the project's folder name and remarks by its owner about one composite. None of the known pictures was firmly recognized; all three viewers perhaps knew the town plan.
- **Could not see:** whether the composites are harder than the test pictures. By eye they are, so the shares are probably too high for them.
- **Raw results:** `CHECKS.txt`, `stage1.txt`, `judged.tsv` and `answers/` in `analysis/blind-subjects/`

### What rule turns one woven picture into the other?

In two panels of GOLDEN the second picture is the first without its half-bright level: 128 becomes 0 and 255 stays. A third panel turned out to be one picture, and in HARVEST no rule was found.

**Question:** in the four panels where both woven pictures show the same thing, what turns one into the other?

- **Date:** December 23, 2026. **Status:** Run once. Criteria were written first. The rule was seen in counts of colors, then refitted on half of the blocks and scored on the other half.
- **Inputs:** `june_22_GOLDEN_version.png`, and the frame colors of [[harvest|HARVEST]] at 700 wide.
- **Method:** the second picture and one pixel in four of the first have the same kind of neighbors, so predicting the first from itself shows the best possible score. Tested: shift, size and bend; the same picture at another phase; 256 rules for four levels and 162 for three levels with exchanged channels; any table of colors; filters up to 7 x 7 by boosted trees; the smoothed pictures.
- **Run:** `sh analysis/woven-rule/run.sh PY`
- **Result, place:** no shift, resizing or bend of a whole panel.
- **Result, [[golden|GOLDEN]] bottom left:** no difference between the two. It is very probably one picture, not two.
- **Result, GOLDEN top left and bottom right:** "128 becomes 0, everything else stays" is the best of 256 rules in the top left. In the bottom right it holds only above row 560 of the picture, a straight step across the whole width. The distance between the pictures falls from 0.101 to 0.067 and from 0.097 to 0.018, as low as inside the first picture (0.078 and 0.021).
- **Result, HARVEST top left:** no rule. The striped rectangle is the same in both. In 12.0% of the places outside it the second is lit and the first is black; the reverse never occurs.
- **Second check, by counting only:** `lead_check.py` counts exact values at each of the four pixel positions. In the bottom right panel, rows 400 to 555, red is 128 in 8.3 to 8.9% of the pixels at three positions and in 0.11% at the fourth. The value 255 has 0.9 to 1.1% at all four. In the top left the figures for 128 are 2.0 to 2.2% and 0.19%. Below row 565 of the bottom right, all four positions have 6.7 to 7.9%. The bottom left shows no difference of this kind between second and first picture.
- **Rivals:** dithering again with two levels would make 255 more common, and it is not. A cut by brightness would remove other grays in the top left, and they stay.
- **Controls:** three ordinary pictures split in the same way pass as one picture (0.96 to 1.02). The second picture of another weave fails in six of six. Moves of 1.3 pixels and sizes of 1.02 were found in pictures made for the test.
- **Failed checks:** in the bottom right the rule scores almost as well with the second picture moved by 16 pixels (0.90 of the gap, against 1.04). It is shown there for the colors, not for the places.
- **Corrects:** [[test-log-pictures#which-pictures-share-a-source-at-their-true-sizes|the entry on shared sources]] counted GOLDEN's bottom left among the woven panels.
- **Could not see:** whether one program did this through a fine mask or two pictures were woven; whether the top left lost its half-bright dots by a rule or never had that layer; small local shifts; sharpening followed by a strong cut. Some drawn lines in the upper part of the top left may differ.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/woven-rule/`

### Were pictures laid out wrongly in the set that many tests used, and which answers change?
No. BROTHER and very likely CLEAN were laid out wrongly in the shared set of pictures, but every older test repeated without the fault gave the same answer. No word was read in the bars of BROTHER.

**Question:** many tests read the pictures from one file, `analysis/shared-sources/set.npz`. In it [[brother|BROTHER]] still held 16 surplus colors, so that its lower half slid by up to 16 columns. Are other pictures in it laid out wrongly, and which older answers change?

- **Date:** December 25, 2026. **Status:** criteria written before calculating; later additions are marked in `CHECKS.txt`. The older tests were run again with their own scripts and marks.
- **Inputs:** `set.npz`; the best other layout held for 37 of its 60 pictures and parts; BROTHER in [[test-log-sizes#where-do-brothers-16-surplus-colours-lie|its exact layout]].
- **Method, layouts:** blocks of 8 rows or fewer are compared with the other layout at shifts of up to 40 places.
- **Method, older tests:** `run_on_exact.py` runs an old script unchanged and gives it the corrected BROTHER and CLEAN. Searches of all pairs were repeated only for pairs with one of the two.
- **Run:** `fix.py`, `layouts.py`, `clean2.py`, `band.py` and `run.sh` in `analysis/leaning/`; each names its command.
- **Result, BROTHER:** rows 0 to 255 are right. From row 256 on the shift grows by one column every 16 rows, from 1 to 16.
- **Result, CLEAN:** laid out with 32,771 colors a video in place of 32,768. From row 64 on it slides by 3 columns more at every video, to 21 at the end. The joins themselves show 2.75 surplus colors a video (90% range 1.50 to 3.25). The picture on [[clean|CLEAN's page]] does not have this fault.
- **Result, others:** [[rapid|RAPID]] and [[loyal|LOYAL]] are one column late from the first row to the last, because their first frame is shown twice. This changes no comparison inside the picture. The other 33 pictures and parts with a second layout agree with it wherever they could be compared.
- **Result, bars of BROTHER:** the complete bars in the middle were read at both 45-degree directions. The best real word scores 4.22 against 4.01 for shuffled words, and 4.08 against 6.00. A lead of 0.5 and the same word in both halves were asked, so no reading passes. Only 2 of 6 planted words were read rightly, where 4 were asked.
- **Result, older tests:** the table gives BROTHER's figures.

| Test | Before | Corrected | Answer |
| --- | --- | --- | --- |
| Drawn letters: place that looks most like text, above its copies | 1.35 | 1.01 | No word, both times |
| Drawn letters: real word against shuffled | 5.37 against 4.47 | 4.79 against 5.38 | No word |
| Known words above all others (3.7 expected) | 3 | 4 | Chance |
| Rows moved: found shifts against a smooth path (5.0 asked) | −9.5 | −10.0 | Not moved |
| JALVINSACH's marks against shuffled ones (a lead of a tenth asked) | 5.06, 4.89 | 5.09, 5.05 | Not found |
| JALVINSACH, share of dim dots (best control 59.9) | 41.6 | 42.2 | Not found |
| Shared source, fine detail, highest raw score | 21.95 | 22.59 | Not above the controls |
| Similar shapes, highest score (99% of all pairs: 31.4) | 22.5 | 22.5 | None |
| LOCK among 66 pictures laid on BROTHER | 31st | 28th | No link |
| BREADTH's hidden picture (0.10 asked) | 0.039 | 0.039 | Not found |
| DELOCK's picture (0.3 asked) | 0.115 | 0.118 | Not found |

- **Steps that changed without changing an answer:** BROTHER is no longer a candidate for a turned copy of one of its parts, which had failed the second check before. The one sign of JALVINSACH's list of shifts in CLEAN, already refuted by its own second check, no longer passes the first mark (5.5 against 4.8, a lead of a fifth asked).
- **Control:** `fix.py` makes the faulty BROTHER again exactly, and the corrected one equals the exact picture at every pixel, once brightened in the same way. The comparison of joins finds the surplus color at 16 of 16 known places.
- **Failed checks:** a test for slipped rows without a second layout called 34 slips in the corrected BROTHER and was not used. A first test of CLEAN's joins said nothing. The second met its control at the limit, 80 of 100.
- **Against the correction of CLEAN:** its neighboring rows fit slightly less well after it (0.164, before 0.173). The correction is therefore likely, not proven.
- **Could not see:** the layout of 23 pictures and parts without a second one, among them FORM, FMI, REVI, STRAND, SECOND, LEE, EL and RIA. Only 22 of 88 blocks of HARVEST and 7 of 125 of BRILL could be compared.
- **Not repeated:** the test of repeated sharpening, whose photographs are no longer held and which compares neighboring pixels only, and the comparison with standard test images.
- **Raw results:** `layouts.tsv`, `band.txt` and the folder `exact` in `analysis/leaning/`

### Which pictures share a source, at their true sizes?

This test compared every pair of flat pictures again, at their true sizes and with the woven pictures separated. It found the families already known and no new pair, but in four woven panels the two pictures show the same thing. One of the four, GOLDEN's bottom left, [[test-log-pictures#what-rule-turns-one-woven-picture-into-the-other|was later found to be a single picture]].

**Question:** do any two pictures share a source, now that their sizes are known?

- **Date:** December 23, 2026. **Status:** Run once; search B was run again after a fault. Criteria were written first, and every later change is dated in `CHECKS.txt`.
- **Inputs:** `set.npz`, 60 pictures and parts of pictures from 44 videos or series, listed in `set.tsv`. Lists of 3D points or faces, text videos and MOTH are left out.
- **Method:** A, shapes: each picture and five windows of it on every other, 1/4 to 4 times the size, squeezed by up to 10%, in eight directions, in brightness, three colors and edges. B, detail: full size at simple ratios. C, scattered pixels: `analysis/speckle/pairs.py`. Leads are cut in two; one half finds the place and the other confirms it.
- **Run:** `sh analysis/shared-sources/run.sh PY PHOTOS1 PHOTOS2 WORK`
- **Comparisons:** 1,691 unknown pairs, 12 known, 53 inside one video. A: 225 million maps. B: 2.4 million. C: 10,702 tests.
- **Result:** no new pair. LOCK with RELOCK, BRILL with BRINE, and HARVEST with DEPTH score 22.7, 14.4 and 13.3 in A, where the best control has 8.6. Five unknown pairs score 9.3 to 10.2. All five involve small windows on GOLDEN's top right panel, and none holds across the whole overlap.
- **Inside one video:** the second picture fits the first best in its own place in GOLDEN's top left, bottom left and bottom right (4 of 4 quarters) and HARVEST's top left (3 of 4). None of 56 wrong combinations does. GOLDEN's top right and strip, FOND and JALVINSACH do not pass.
- **Did not work:** the second test passed 18 of 30 control pairs in A, so a pass counts for nothing there. A third test, added afterward, removed the remaining leads in A.
- **Could not see:** a random part of a picture covering a quarter of another is found in about a third of tries, and exact copies of 100 × 100 pixels in a tenth. Bends and turns other than quarter turns were not tried.
- **Correction, December 25, 2026, layout:** BROTHER, and very likely CLEAN, leaned in the set used here. Repeated with [[test-log-pictures#were-pictures-laid-out-wrongly-in-the-set-that-many-tests-used-and-which-answers-change|the corrected layout]], the answer is the same.
- **Raw results:** the `.txt` and `.tsv` files in `analysis/shared-sources/`

::evidence analysis/shared-sources/same.py | the test of the woven pairs

### Which other pictures were sharpened several times?

One quarter of [[loyal|LOYAL]] was likely sharpened several times, and a second quarter is just under the limit. No other picture shows it, and undoing the filter gave no clearer picture.

**Question:** which pictures carry the traces of repeated 3 x 3 sharpening or another small filter, and does undoing it bring back a clearer picture?

- **Date:** December 23, 2026. **Status:** Likely for the top right quarter of LOYAL. Many passes of the filter found for BREADTH are excluded for 52 of 55 entries. A single early pass is open for most. Run once.
- **Inputs:** 60 pictures and parts of pictures at their true size from `analysis/shared-sources/set.npz`, and GOLDEN as posted in 2022. Test pictures made by this project from 17 free photographs.
- **Method:** the criteria were written first. 16 statistics of neighboring pixels were compared with 1,088 test pictures from 32 processes, with the same size, lost pixels and video colors. Then the exact inverse of 190 filters, a fit of each picture from its relatives, and for black and white pictures a random forest that learned the patterns of 3 x 3 pixels.
- **Run:** the commands in `analysis/sharpened/run.sh`. The file was put together afterward and has not been run from start to end.
- **Result, all pictures:** 4 to 10 passes of the filter with 9 in the middle and -1 around are excluded for 52 of 55 entries. LOYAL, one panel of GOLDEN and CAB remain. CAB is too small for a verdict.
- **Result, LOYAL:** the top right quarter is called sharpened with 0.93, 0.92 and 0.91 in red, green and blue (0.9 asked), the bottom right with 0.88, 0.90 and 0.92, the bottom left with 0.71 to 0.73, the top left with 0.22 to 0.38. The filter named is a repeated unsharp mask (0.88), not the one of BREADTH (0.04).
- **Result, one last pass:** none found in the 14 pictures with enough uncut pixels, LOCK, PORT, RUN and CFO among them (highest 0.109, 0.3 asked).
- **Result, relatives:** no picture is a filtered copy of another. RELOCK, DEPTH and the copies of GOLDEN are plain copies.
- **Result, undoing:** with a known filter the likeness of test pictures with their source rises from 0.785 to 0.977 after one pass and from 0.415 to 0.866 after two. For LOYAL the settings are unknown, and a blur shows no definite shape.
- **Controls:** 93.4% of the sharpened and 96.0% of the other test pictures were recognized, with 0.1% false at the limit used. LOYAL's quarter with its rows or columns in random order gives 0.19 to 0.21.
- **Changed after looking:** LOYAL was looked at after the first statistics had singled it out. The tests of its quarters were written after that. The rule of the exact inverse was changed three times, on test pictures only.
- **Failed checks:** the exact inverse gives 4 false finds in 34 untouched pictures (5% allowed). A first test of 3 x 3 patterns did not meet its criteria and could not decide on LOYAL. One half of FOND passed the first rule, but one pass of the filter reproduces it worse than any test picture.
- **Could not see:** sharpening followed by a blur or an enlargement, a single early pass, and BRINE, NIL, BRING, EL and RIA, which have lost too many pixels. The JPEG copy of BRILL could not be tested for a last pass.
- **Correction, December 25, 2026, layout:** BROTHER's lower half slid by up to 16 columns in this test. It was not repeated with [[test-log-pictures#were-pictures-laid-out-wrongly-in-the-set-that-many-tests-used-and-which-answers-change|the corrected layout]], because the comparison photographs are no longer held.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/sharpened/`

### BRILL among public pictures of the sun

The BRILL picture looks like a photograph of the sun, so this test searched 1,171 public sun and sky pictures for its original. None matched: the best scored little higher than the best unrelated picture. The original remains unknown.

**Question:** does any public picture of the sun or sky match the [[shared-brill-picture|BRILL picture]]?

- **Date:** December 23, 2026. **Status:** Repeated in part. The 120 images of `c-view` scored the same.
- **Inputs:** `A/kept/brill_clean.png`, made by `brill_grid.py` from `june_22_brill_composite.jpg`. 1,171 sun, eclipse and sky images, and 630 others.
- **Method:** slide a crop over each image, 35% to 100% of its short side, in 8 directions, plain and negative. Compare brightness ranks, overall and after removing broad shading. The two are added, so 2 is perfect.
- **Run:** `PY -I A/match.py A/kept/brill_clean.png OUT.tsv FOLDERS...`
- **Result:** no match. Best sun picture 1.514, best other 1.41.
- **Could not see:** a source that was cropped below 35%, bent or painted over. The Commons sets include pictures newer than the video, and many Commons searches failed.
- **Raw results:** `analysis/sources-study/out/brill-scores.tsv`

::evidence analysis/sources-study/match.py | the comparison

### BRILL and the "black sun"

Cameras in orbit sometimes show the sun with a black center, as the BRILL picture seems to. This test compared BRILL with 5,925 stills and video frames, 2,582 of them unrelated to the idea. The best unrelated image did as well as the best candidate, so the idea has no support from these images.

**Question:** is the BRILL picture a camera frame of the sun with a black center, perhaps from the space station?

- **Date:** December 23, 2026. **Status:** Repeatable. The layout scores of the 1,801 older pictures were run twice and came out identical; the rest ran once.
- **Inputs:** `june_22_brill_composite.jpg`; 3,744 frames from 156 public videos (1,992 candidate, 1,752 unrelated); 380 new stills (180 candidate, 200 unrelated); the 1,801 stills of the first search. Addresses, sizes and hashes in `analysis/sources-study/orbit/lists/`.
- **Method:** two scores, in 8 orientations, positive and negative. *Layout*: disc and dot at the right sizes and places, 14 crop sizes, every position, on all 5,925 images. *Whole picture*: `match.py`, 7 crop sizes and 3 stretches, on 6 frames per video plus the new stills (1,316 images).
- **Run:** `bash analysis/sources-study/orbit/run_all.sh PYTHON WORKFOLDER`. Full steps in `analysis/sources-study/orbit/NOTES.txt`.
- **Result:** no match. Layout: best candidate 0.672, best unrelated 0.734, BRILL itself 0.727. Whole picture: best candidate 1.498, best unrelated 1.358. The best ones were viewed; only the rough layout agrees.
- **Could not see:** videos were scored at 360 lines, 24 moments each. Many stills and some videos are dated after February 2016. The blue bottom edge was not scored. The downloaded files are not kept in the project.
- **Raw results:** `analysis/sources-study/orbit/raw/lm-frames.tsv`, `lm-first-images.tsv`, `match-frames.tsv`; summary in `analysis/sources-study/orbit/summary.txt`

### The Golden Record bent into LOCK

Some viewers see the cover of the Voyager Golden Record in LOCK. This test bent the cover smoothly to fit LOCK, then did the same with 328 unrelated pictures. The cover fits, but 38 unrelated pictures fit better, so this kind of test cannot show whether the idea is right. It would also not have found a source that was changed in any other way than by smooth bending.

**Question:** can the cover of the Voyager Golden Record be bent into [[lock|LOCK]] better than other pictures can?

- **Date:** December 23, 2026. **Status:** Repeated in part. The 4 Golden Record images and 90 Jupiter images scored the same.
- **Inputs:** `june_22_LOCK_version.png`, 4 Golden Record images (`wp-golden`) and 328 unrelated ones.
- **Method:** start from 24 turns, 2 mirrorings, 3 sizes and 9 places, plain and negative. Then bend smoothly (20 numbers) for the best fit.
- **Run:** `PY -I A/warp.py PROJECT/sources/community-wiki/docs/june_22_LOCK_version.png OUT.tsv FOLDERS...`
- **Result:** the cover fits at 0.881. 38 of the 328 fit better, up to 0.923. The test settles nothing.
- **Could not see:** a source changed by anything but a smooth bend.
- **Raw results:** `analysis/sources-study/out/lock-warp-scores.tsv`

::evidence analysis/sources-study/warp.py | the test

### LOCK and paint-program filters

This test asked whether LOCK is a Golden Record picture passed through one ordinary filter of a paint program. After about 12 million settings, 40 unrelated pictures did as well as the best Golden Record picture or better. No single filter that was tried explains LOCK.

**Question:** does one ordinary filter turn a Golden Record picture into LOCK?

- **Date:** December 23, 2026. **Status:** Repeatable. Run once.
- **Inputs:** `june_22_LOCK_version.png`; 4 Golden Record pictures; 348 others (40 records, 39 CDs, 90 Jupiter, 89 Saturn, 90 galaxies)
- **Method:** 250 x 250, squeezed or center square, 59 filters (none, swirl, polar, ripple, sphere), 24 turns, 2 mirrorings, 3 sizes, positive and negative. 33,984 settings per picture, about 12 million in all.
- **Run:** `PYTHON -I analysis/sources-study/orbit/lock_filters.py LOCK.png OUT FOLDERS`
- **Result:** no match. Best Golden Record picture 1.288; 40 of the 348 others did as well or better, up to 1.499.
- **Could not see:** two filters in a row, other filter strengths, other photos of the record.
- **Raw results:** `analysis/sources-study/orbit/raw/lock-golden.tsv`, `lock-discs.tsv`

### BROTHER among standard test images

Picture software is often tried out on a few well-known test images. This test compared the outlines in BROTHER with 262 of them. None matched better than an unrelated photograph did.

**Question:** is [[brother|BROTHER]] the outline of a well-known test image?

- **Date:** December 23, 2026. **Status:** Repeated in part. 74 images scored the same.
- **Inputs:** `A/kept/brother.rgb` (512 × 512). **262** standard test images, and 358 unrelated photos.
- **Method:** find the edges in each image and compare in 8 directions at every shift, stretched to a square and cropped to one, with rows of 512 and 511.
- **Run:** `PY -I A/edges.py A/kept/brother.rgb OUT.tsv FOLDERS...`
- **Result:** no match. Best test image 0.274, best unrelated photo 0.288.
- **Could not see:** a crop of a larger picture, or one at another size.
- **Correction, December 25, 2026, layout:** BROTHER's lower half slid by up to 16 columns in this test. It was not repeated with [[test-log-pictures#were-pictures-laid-out-wrongly-in-the-set-that-many-tests-used-and-which-answers-change|the corrected layout]], because the comparison photographs are no longer held.
- **Raw results:** `analysis/sources-study/out/brother-edge-scores.tsv`

::evidence analysis/sources-study/edges.py | the test

### FEND's shape among real islands

FEND draws a shape like an island on a map. This test laid it over 13,044 real islands. None matched, and none has its long arm; part of a coast, a lake or an invented shape remains possible.

**Question:** is [[fend|FEND]]'s shape a real island?

- **Date:** December 23, 2026. **Status:** Repeated. The best 200 came out identical.
- **Inputs:** `A/kept/fendmask.png`, made by `fend_mask.py`. The file `gshhs_f.b` of GSHHG 2.3.7, from soest.hawaii.edu/pwessel/gshhg. Its SHA-256 starts `af9215d5`.
- **Method:** turn each island in steps of 5 degrees, both ways around, at the same area, and measure the overlap.
- **Run:** `PY -I A/islands.py A/kept/fendmask.png gshhs_f.b OUT.tsv OUT.png`
- **Comparisons:** 13,044 islands.
- **Result:** best overlap 0.628, middle 0.408. None has the long arm.
- **Could not see:** part of a coast, a lake, or a country.
- **Raw results:** `analysis/sources-study/out/fend-islands.tsv`, first 200

::evidence analysis/sources-study/islands.py | the test

### Do the lines of BROAD run along a spiral?
This cannot be decided. No spiral was established, but the criterion also rejected almost every spiral that was planted as a control.

**Question:** the [[answers|2022 answers]] say that [[broad|BROAD]] "started from spiral shape looking a bit like the Golden Record". Do the lines of its picture run along a spiral?

- **Date:** December 25 and 26, 2026. **Status:** run once. The criteria were written first. Two additions to them are dated in `CHECKS.txt`; the second, the test of planted halves, was made after BROAD had been scored.
- **Inputs:** the 1,000 × 1,000 pixels of BROAD 0 to 9, the brightest color channel. 441 empty rows and 31 empty columns were filled from the nearest row or column, and gaps of up to 4 pixels were closed.
- **Method:** the main direction of the lines was taken in 50 × 50 cells, then in 100 × 100. It was compared with circles, straight rays, evenly spaced spirals (30 to 1,500 pixels gained in a turn) and logarithmic spirals (4 to 80 degrees), in both senses, with one stretch between width and height from 0.5 to 2. Centers lay inside the picture and up to half a width outside. The score is a correlation, where 1 is full agreement.
- **Criterion:** the best spiral above 500 controls and clearly above the best circle, and the same center (within 20 pixels) and pitch (within 5%) in two separate halves.

| Curve | BROAD | Highest of 500 controls |
| --- | --- | --- |
| Spiral | 0.181 | 0.135 |
| Circle | 0.157 | 0.122 |
| Straight rays | 0.158 | 0.128 |

- **Result, whole picture:** the best spiral is above all controls, but so are the best circle and the best rays. The controls are BROAD with blocks of 100 × 100 pixels exchanged, which removes every large arrangement of lines and not only a spiral. The best spiral lies at the limit of the allowed stretch (0.50).
- **Result, halves:** they disagree. The best centers are 288 pixels apart for left and right, and 260 for top and bottom, and the pitches differ. The criterion is missed.
- **Other pictures:** in 17 of 27 other flat pictures and panels the best spiral is above all of 100 exchanged copies. A score above the controls therefore does not show a spiral. LOCK, a distorted disc, gives a spiral and a circle of the same score, 0.183.
- **Control, planted spirals:** 40 were drawn over exchanged blocks of BROAD, with its empty rows and columns. The last column counts those that also met the criterion for the halves.

| Brightness of the lines, of 255 | Center found and above the controls, of 40 | Halves agree as well |
| --- | --- | --- |
| 255 | 35 | 0 |
| 160 | 33 | 0 |
| 80 | 29 | 1 |
| 40 | 26 | 0 |
| 20 | 6 | not run |
| 10 | 0 | not run |

- **Control, planted circles:** at a brightness of 40 or more, the best spiral exceeds the best circle by at most 0.008 in 95% of cases. BROAD's lead is 0.024. At 20 and 10 the limits are 0.046 and 0.063, so faint circles are not excluded.
- **Failed checks:** the criterion for the halves was too strict. Of the 123 planted spirals that were found in the whole picture, one met it.
- **Could not see:** in the whole picture, 80% of planted spirals are found only from a brightness of 160; evenly spaced ones from 80, logarithmic ones at none. A groove as narrow as a record's has nearly the directions of circles. The number of arms cannot be read from directions and was not counted. A spiral changed beyond recognition by later layers would be missed.
- **Run:** `spiral.py SCRATCH broad`, then `controls`, `halves` and `others`; `planted.py SCRATCH spiral 255` and the other values, also with `circle`; `planted_halves.py SCRATCH spiral 255` and so on, all in `analysis/stated-shapes/`
- **Raw results:** `broad.txt`, `controls.txt`, `halves.txt`, `others.txt`, `planted.txt` and `planted-halves.txt` in the same folder

## Comparing the pictures with each other

### Is BROTHER's band of bars part of a level drawing, and does it stand there twice?
It stands there twice. The band at the left edge is a cut-off copy of longer bars in the middle of the picture. Its lines run at 45 degrees to within about one degree. The outlines could not be turned back into filled areas.

**Question:** which angle do the lines of [[brother|BROTHER]] have, which outline filter made them, and does another part of the picture hold the same bars?

- **Date:** December 25, 2026. **Status:** criteria written before calculating; six later additions are marked in `CHECKS.txt`. Rerun as a whole with the same result.
- **Correction:** the first run used an array that still held the 16 surplus colors and slid by up to 16 columns in the lower half. [[test-log-pictures#does-any-other-flat-picture-hold-drawn-letters|The search for drawn letters]] used the same array. All figures here are from the exact layout.
- **Inputs:** `analysis/brother-texture/brother-exact.png`, every second pixel, 512 × 512.
- **Method, angle:** straight runs of at least 20 pixels at every quarter degree; then the angle at which the brightness falls into the fewest parallel strips.
- **Method, filter:** the brightness across each line, compared with 13 filters on a plain step and with drawn bars outlined before and after a turn. Then areas between outlines were given two shades.
- **Method, copy:** the band laid on the picture at all moves, also mirrored and in quarter turns.
- **Run:** `PY=python3 sh analysis/brother-band/run.sh WORK`, with numpy, scipy and Pillow
- **Result, angle:** band 44.2 ± 1.0 degrees; rectangles 134.4 ± 0.8 and 134.0 ± 1.0, at right angles to it. Exactly level lines of up to 83 pixels stand beside them.
- **Result, filter:** the outlines are sharp: 64% of the pixels of rising lines lie at the three main levels, against 16% and 33% for outlines turned afterward with smoothing. No filter was identified.
- **Result, copy:** likeness 0.748 at the move by 256 rows and 256 columns, first of 261,707 moves. Just beyond the edge of the square the band has 37 lit pixels and the middle 335.
- **Control:** 200 of 200 drawn lines were found, 97.5% within three times the stated error. The best of 1,000 random places for the copy is 0.246.
- **Failed checks:** the angle is not shown to be exactly 45 (band's lines 44.55 ± 0.19, 0.3 asked), nor one common turn within 0.5 degrees. False lines on empty ground were 11 to 95, where 10% was the limit. Brightness beside the lines did not tell sharp from smoothed outlines in the controls. Filling failed twice, and so did its controls (overlap 0.668 and 0.495, 0.9 asked). Whether the outline was made after the copy is undecided (1 of 4 sides, 3 asked).
- **Rival explanation:** a drawing made with 45-degree lines and never turned gives the same angles.
- **Could not see:** what the bars show; whether an outlined picture was turned by nearest pixel; which side of an outline was lighter.
- **Raw results:** the `.txt` files in `analysis/brother-band/`; the void first run is in `leaning-input/`

### Can the level picture behind BROTHER be put together again?
In part. Without the copied corners a level picture in the form of an octagon remains, which covers 83% of BROTHER. No further cut in it is proven. Its four corners are missing, and no way was found to recover them. The octagon has the size of a level 512 × 512 picture turned by 45 degrees, but this origin is not proven.

**Question:** which straight cuts does [[brother|BROTHER]] have when it is turned level, which pieces do they bound, and does an ordinary image operation explain them?

- **Date:** December 25, 2026. **Status:** criteria written before calculating; two later additions are marked in `CHECKS.txt`.
- **Inputs:** `analysis/brother-texture/brother-exact.png`, every second pixel, 512 × 512.
- **Method, cuts:** at every slanted line of pixels, how well the brightness continues across it, compared with one strip further on both sides. Then the exact line at which the two copies of the repeated square stop being equal.
- **Method, pieces:** 343 blocks of 48 × 48 pixels were laid on the whole picture in eight positions, turned and mirrored.
- **Method, joins:** the eight sides of the octagon against each other, turned and mirrored, at 161 shifts, against 1,000 random lines. Then opposite sides without a shift.
- **Method, turn:** turning a picture made of pixels takes some of its columns twice. This leaves a rhythm of 0.2929 per line in the likeness of neighboring lines, if the scale is kept.
- **Run:** `PY=python3 sh analysis/brother-level/run.sh`, with numpy, scipy and Pillow
- **Result, cuts:** the four sides of the square at the corners are cuts. Counted from the middle of the square, its last lines are 150 and 151 in one direction and 150 and 149 in the other. No other cut is proven. A cut through the middle, as an offset by half the size would leave before the turn, was not found: 99% and 83% of the other lines continue less well.
- **Result, pieces:** two, the octagon and the square laid over its corners. The square stands complete in the middle of the octagon. No other part of 48 × 96 pixels or more was found twice.
- **Result, size:** the octagon measures 510.5 × 511.9 pixels between its cut sides. A 512 × 512 picture turned by 45 degrees on a canvas of its own size gives 512 × 512 and leaves four empty corners with sides of 150.0 pixels. The idea was formed from the known size of about 150, so the agreement is weak evidence.
- **Result, turn:** across level lines the rhythm is strongest at 0.2925, the first of 961 frequencies. Across upright lines 10% of the other frequencies are as strong as 0.2929, where 1% was allowed. The criterion was therefore missed.
- **Result, operations:** gradual blending is excluded by the hard edge, an offset by half before the turn by the missing middle cut, and a picture repeated in its own grid by the content of the corners. The turned picture with its corners filled from a copy moved by half its size fits best, but is not identified.
- **Control:** 49 of 58 blocks inside the square were found at the known move. The rhythm passed in none of 27 outlined pictures that were not turned, and in 10 to 15 of 27 that were turned and then outlined.
- **Failed checks:** the measure of continuation cannot tell cuts from the ends of dense areas: it finds about 23 other lines in any picture, and only two of the four known sides, in part. One of the four sides lies 1.54 lines from the predicted place, where 1.5 was allowed. The search for joins found only 2 and 1 of 40 cuts made for comparison. Without shifts it found 76 and 63 of 100, where 80 were asked. A second measure of the rhythm, and the sum of both, did not meet their criteria.
- **Rival explanation:** a square of about this size, cut out by hand or by a program, gives the same four sides. It does not predict the rhythm.
- **Not explained:** the two copies show the same shapes, but only 31.6% of their lit places are equal. Copying as the last step would make them identical.
- **Could not see:** what lay under the four corners; further cuts in dense areas; joins at an unknown shift.
- **Raw results:** the `.txt` files in `analysis/brother-level/`

::image analysis/brother-level/level-proven-turned-90.png | The level picture without the copied corners, at four times its size, in raw colors. Gray: missing
::image analysis/brother-level/map-parts.png | BROTHER at three times its size. Orange: the corners, which are a copy. Blue: the complete square in the middle

### Are the pixels of LOCK that only the 2022 copy shows genuine?
Yes, very likely. The pixels that the video lacks carry the same exact quarter turn as the rest. Pixels filled in from their neighbors do not, and neither does this project's own imitation.

**Question:** the video of [[lock|LOCK]] lacks 13,158 pixels, which the copy posted by [[had-the-originals|the 2022 account]] contains. Are they genuine or filled in?

- **Date:** December 25, 2026. **Status:** criteria written before calculating.
- **Idea:** LOCK's colors return faintly after a quarter turn about the middle, at one exact place only. No report of this before December 25, 2026, is known to this project. Somebody who invented the pixels in 2022 had no reason to include it.
- **Inputs:** the colors of LOCK's 49,342 frames, the posted copy, and the best imitation of LOCK made by this project, which passes the earlier checks.
- **Method:** the difference between red and green, less its surroundings, was compared with its own quarter turn over the 23,560 pairs in which at least one pixel is missing from the video. The same was done with green minus blue.
- **Run:** `python3 -B analysis/turned-cause/lost.py` and `fake.py`, after `frames.py`.
- **Result:** the posted copy agrees at 0.105 ± 0.010 and 0.107 ± 0.009. The highest of 3,720 other moves reaches 0.027. Pairs in which both pixels are missing give 0.106 ± 0.029 and 0.118 ± 0.027.
- **Control:** the missing pixels were filled from the video in four ways: the average of both neighbors, the left one, one of the eight nearest, and the surroundings with borrowed grain. They reach 0.003 to 0.017 in red minus green and −0.002 to 0.027 in green minus blue.
- **Control, the imitation:** −0.019 ± 0.008 and 0.007 ± 0.008.
- **Second program:** `lead_check.py`, written separately, compares ranks and uses the posted copy alone. Where both pixels of a pair are missing from the video, it gives 0.090 and 0.079 in the two color differences, against 0.084 and 0.089 where neither is missing. The spread at 400 other moves is 0.02. The imitation gives 0.003 and 0.008 for the missing pixels, and 0.073 and 0.082 for the others. As the likeness is as strong among the missing pixels as elsewhere, no large part of them can be invented.
- **Date of the copy:** the community wiki stored the file [on June 2, 2022](https://github.com/ufscwiki/Unfavorable-Semicircle-Wiki/commit/7933382), at 05:36 UTC.
- **Rival, other public videos:** [[relock|RELOCK]] lacks the same pixels. A copy at another frame rate could have shown some of them, but [none of the usual slower rates shows all](/wiki/raw/analysis/forgery-test/drops.txt), and no such copy is known.
- **Rival:** a forger who knew of the quarter turn could have included it. That is possible, but needs the knowledge in June 2022.
- **What it shows:** whoever made the copy had LOCK's picture with all its pixels. It does not show who that was, and somebody who was given the file is not excluded.
- **Not a mark, but to be known:** a first run of the imitation was void, because the label in its picture had not been cut off.
- **Raw results:** `lost.txt`, `fake.txt` and `CHECKS.txt` in `analysis/turned-cause/`

::image analysis/turned-cause/lost-pixels.png | Likeness of LOCK's colors with their own quarter turn, for moves of up to 15 pixels. Left: the video. Middle: the copy of 2022, only pairs with a pixel that the video lacks. Right: this project's imitation, the same pairs. A genuine picture has one red point in the middle

### Are the 840 rows of BRILL that only the 2022 copy shows genuine?
Very likely enlarged together with the public rows, or in the same way; that they existed in 2016 is likely. A picture assembled before the enlargement is not excluded. The public rows carry a rhythm of 4.4 pixels that nobody is known to have reported. It continues below row 160 at the same place in every part of the copy. Two imitations fail.

**Question:** the videos show parts of the top 160 rows of [[brill|BRILL]]'s picture. Does the rest of [[june-2022#the-other-two-pictures|the copy posted in June 2022]] belong to the same picture, or was it invented?

- **Date:** December 25, 2026. **Status:** criteria written before the test. The test of the rows (1e) was added after a first one had failed. **Correction, the same day:** the rhythm of 4.41 pixels was not first found in the public rows. This project's notes of December 23 (`analysis/sources-study/orbit/NOTES.txt`) already name it, measured on the whole copy. Its existence below row 160 was thus no prediction. The comparison with the videos, the agreement of the places and the rows' own period were new.
- **Inputs:** the colors of BRILL 0 to 29273, of the long BRILL 49999 and of BRINE, laid out at their places in rows of 1,000; the copy posted in 2022 (JPEG); this project's own imitation.
- **Known before:** the colored lines have a period of 17.65 pixels above and below row 160. The copy had been looked at, and its grays had been counted. These are therefore not counted as new evidence.
- **Measured in the public rows alone:** the brightest of the three colors changes more often at some columns than at others, in a rhythm of 4.411 columns. The strength is 10.2, where a list in random order gives about 1. The BRILL videos and the long [[brill-49999|BRILL 49999]] show it separately (8.8 and 9.0). The rows have it too (5.2). Changes also fall more often after odd places than after even ones.
- **Method:** in the copy, the share of places where brightness changes by more than 12 of 255 levels was taken for each step between columns and between rows. The rhythm was compared in strength and place (phase, 360 degrees to a period).
- **Run:** `PY=python3 sh analysis/brill-genuine/run.sh`
- **Result, columns:** below row 160 the strength is 11.2, and the place is 2 degrees from that in the public rows. All six bands of 140 rows lie within 10 degrees.
- **Result, rows:** the period of the rows is slightly longer, 4.419. Measured in rows 160 to 999 alone and continued upward, it meets the public rows, as the videos show them, within 7 degrees.
- **Result, parts:** in 24 tiles of 140 × 250 pixels the rhythm is in place 24 times in the columns and 24 times in the rows. No tile of this size looks painted.
- **Result, odd and even:** columns +6.1, with the right sign in six bands of six; rows +1.4.
- **Result, grays:** the picture has few grays, and some of them never touch. The shares of contacts above and below row 160 agree at 0.90; with the grays exchanged at random the highest of 1,000 is 0.63. All four pairs that never touch above do not touch below.
- **Control, patchwork:** 20 pictures were joined from patches of the public rows. None has the rhythm (columns at most 1.1).
- **Control, the imitation:** [[our-fakes#brill|this project's own forgery]] was built on the 17.65 grid and has a rhythm (6.6), but 48 degrees out of place in the columns and with odd and even exchanged.
- **Control, displacement:** the copy moved by one pixel is out of place by 83 degrees in the columns and by 144 in the rows.
- **Control, rows copied straight down:** a forger who had laid public rows below row 160 without moving them sideways would keep the rhythm of the columns. That of the rows is then lost: in blocks of 20, 53 and 160 rows it is up to 176 degrees out of place, and never in place in all four parts of 210 rows. In the copy it is within 25 degrees in all four (`straight_down.py`).
- **Second program:** `lead_check.py`, written separately and without a threshold, gives 0.22674 ± 0.00001 changes a column below row 160 and 0.22670 ± 0.00002 in the videos, both at 172 degrees. The rows are at 70 degrees, continued, and at 68 in the videos.
- **Failed checks:** the first test of the rows assumed the period of the columns and missed by 64 degrees. Odd and even in the rows reached 1.4 where 4 was asked. The lists of all 999 column steps agree best without displacement (0.448, first of 801), but only in one band of six where four were asked, and not once the rhythm is removed (second of 801). So the two rhythms are shared, and nothing beyond them is shown. Which borders carry a colored line agrees at 0.55 where 0.7 was asked.
- **Failed check, copied blocks:** no block of 10 rows below row 160 was to resemble one above, in the same columns, at more than 0.5. The highest reached 0.642, the middle value is 0.10. A copied block would give more than 0.9.
- **No power:** the joint at row 160 looks normal, but that of the forgery does too. The tests of grays and lines are also passed, or nearly, by pictures copied from the public rows. They speak only against a painter.
- **Rival:** a forger who had found both periods in the videos and built 840 rows on them. In June 2022 only the top 31 rows are known to have been published at their true width (BRILL and NIL); the community's wiki shows the others at widths of 789.5 and 540.5.
- **Rival:** somebody who was given the file, or the maker finishing the picture only in 2022. No test here can exclude either.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/brill-genuine/`

::image analysis/brill-genuine/two-rhythms.png | How much more or less often than on average BRILL's picture changes at each place within one period. Above: from column to column. Below: from row to row. The copy of 2022 repeats the pattern of the public videos, weakened by the JPEG format. The two imitations do not

### Was BRILL's picture enlarged from a smaller one?
Yes. It was very likely a cutting of 907 × 905 pixels, stretched to 1,000 × 1,000. That explains why the two rhythms differ. What made cells of 4 pixels in it, and the smaller picture itself, could not be recovered.

**Question:** in [[brill|BRILL]]'s picture [[test-log-pictures#are-the-840-rows-of-brill-that-only-the-2022-copy-shows-genuine|brightness changes more often every 4.411 columns and every 4.419 rows]]. Was the picture enlarged from a smaller one, from which size and how?

- **Date:** December 25, 2026. **Status:** criteria written before each run. The rule of the table for other pictures was changed after a first one had failed.
- **Inputs:** the copy posted in 2022 (JPEG); the public pixels of BRILL 0 to 29273, the long BRILL 49999 and BRINE; 30 pictures made for this test; 36 other flat pictures or panels at their true sizes.
- **Known before:** both periods, and the colored lines' period of 17.65, measured on all rows. The bands kept apart below protect the choice of the size, not the existence of the rhythm.
- **Method:** a source of W pixels with cells of 4 changes most often W / 4 times in 1,000 columns. The size was fitted freely, with errors from 40 strips drawn again.

| Part | Width | Height |
| --- | --- | --- |
| Rows 0 to 159 and three bands, used for the choice | 906.88 ± 0.06 | 905.18 ± 0.07 |
| The three other bands | 906.96 ± 0.07 | 905.06 ± 0.11 |
| The whole copy | 906.90 ± 0.05 | 905.14 ± 0.06 |
| The public videos | 906.86 ± 0.10 | Not measured |

- **Control, known sizes:** in 24 pictures enlarged from 403 to 926 pixels, the same fit names the true size on 45 of 48 sides. The usual distance is 0.04 pixels, the largest 0.83.
- **Sizes excluded:** 906 × 906, 453 × 452 and 227 × 226, if enlarged in one step. Their rhythms would be out of place by about a quarter of a period at the far edge.
- **Cells:** the picture was cut into flat cells of every width from 4.20 to 4.62. The error dips at 4.410 in columns and 4.420 in rows, on bands not used for the offset, and at 4.405 in the videos.
- **Method of enlargement:** not by repeating pixels, at least not as the last step. That would leave 93 columns equal to their neighbors. Changes there are 0.93 as frequent as elsewhere; in four controls they were 0.05 to 0.09. Smooth methods could not be told apart.
- **The cells, first candidate:** a video codec. Random pictures were stored in five formats at 907 × 905 and enlarged. BRILL's pattern is brightness in fours, color in sixteens, and the changes away from the color borders. VP8, a format of WebM videos, gave it in 9 to 16 of 16 pictures at four settings. JPEG gave it in 0 of 240, H.264 in 0 of 288, WebP in 0 of 192 and MPEG-4 in 0 of 48.
- **The cells, second candidate:** a picture about 227 pixels wide, enlarged four times before it was cut. It gives everything except the place of the changes, which lie on the color borders there (2 degrees, BRILL 142 to 162). A test whether BRILL's lines mark those borders was missed, so this candidate stays open.
- **Other pictures:** the same rule finds nothing on 69 sides of 35 others, among them the panels of GOLDEN and HARVEST, LOCK, RAPID and BROTHER. BRING and UPRIGHT have too few pixels.
- **Failed checks, the first program:** it compared 223,324 predictions. It named the right grid on all 48 sides, but the size with its block on only 35 (80% asked), the method on 17 and the block on 16. Three pictures never enlarged got a false size, just over the bar. For BRILL's rows it named 227 pixels.
- **Failed check, the smaller picture:** the enlargement was solved backward for 56 sizes. In the controls 907 stands out; in BRILL it has rank 39 and 53 of 54. So the picture was changed again after the enlargement, and sizes from 453 to 950 repeat the public rows about equally well (0.050 to 0.056). The files named "view" and "cells" are views and not the recovered source.
- **Failed check, VP8:** its color keeps a rhythm of 4 pixels that BRILL lacks. The stricter mark was met in 0 of 480.
- **Failed check, other pictures:** the first rule for the table missed BRILL itself, because it sorted out long periods wrongly.
- **Undecided:** whether the picture of 907 × 905 had been enlarged before. Only 5% of the periods in columns and 25% in rows are free of the last enlargement's own beats.
- **Unexplained:** color alone gives a height of 906.4 ± 0.3, not 905.
- **Run:** `PY=python3 sh analysis/brill-small/run.sh WORKFOLDER`. The steps were run one by one, not yet by this script as a whole
- **Raw results:** `CHECKS.txt` and the `.txt` and `.tsv` files in `analysis/brill-small/`

::image analysis/brill-small/lattice.png | How much more or less often than on average BRILL's brightness changes at each place within 4 pixels of the source. Left: the public videos and the rows of the copy that no video shows agree. Right: the sizes that fit best, 907 for columns and 905 for rows

### What makes LOCK's grain return after a quarter turn, and is it the cause in BRING?
In LOCK the return is proven, and it lies in the video itself. It is no symmetrical mask or filter and no effect of compression. The turned copy was not laid over the finished picture; mixing it into the grain before the brightness was laid on would fit. No single picture operation was found that explains BRING, and no common cause is shown.

**Question:** what makes the grain of [[lock|LOCK]] return after a quarter turn, and does one operation explain it together with the turned copy in [[bring|BRING]]?

- **Date:** December 25, 2026. **Status:** criteria written before calculating. In both pictures the pixels were divided at random into two halves, keeping each pixel and its three turned partners together. The first half was explored, the second used for the tests.
- **Inputs:** the mean color of every frame of LOCK's and [[relock|RELOCK]]'s video at its exact pixel, the 250 × 250 copy of LOCK posted in 2022, and BRING's WebM.
- **Run:** `PY=python3 sh analysis/turned-cause/run.sh`. The steps were run one by one; the script puts them together and was not run as a whole.
- **Corrects:** the earlier figure of 0.089 was measured on the copy of 2022, not on the video. In the video the difference between red and green agrees with its quarter turn at 0.079 ± 0.007, in RELOCK at 0.076.
- **Result, LOCK:** the highest of 3,720 other moves reaches 0.027. Each of four separate sectors shows the return, by at least 4 errors. Each color channel returns to itself (0.074) and hardly to the others (0.011).
- **Rival, a symmetrical mask, dither pattern or filter:** excluded. Two quarter turns make a half turn, so such a symmetry would return after the half turn as strongly. The half turn gives 0.012 ± 0.008. The one other picture of about this height that was tested, [[jalvinsach|JALVINSACH]], shares no grain with LOCK.
- **Rival, compression:** excluded. The two pixels of a pair lie far apart in time, and two files compressed separately agree.
- **Result, what returns:** the brightness of a pixel divided by that of its surroundings. In the second half this agrees at 0.135 ± 0.009, equally in dark and bright places. It returns in the disc and its rings, and not in the black margin, where there is next to no light.
- **Control:** the copy of 2022 moved sideways by 20 columns, without the pixels that the video lacks, which has no quarter turn (−0.004), was given a turned copy in four ways. A copy averaged into the finished picture would light up dark places 10 to 11 times as much as is seen (11 and 30 errors). A copy averaged into the grain before the brightness is laid on agrees with LOCK (within 1 error), on all pixels or on 38% of them.
- **Result, BRING:** the shares of the copy are 0.183 ± 0.001 in black and white pixels and 0.576 ± 0.002 in colored ones. Colored pixels are mixed at the same share everywhere, 34% in the white block and 38% outside, and nothing held predicts which. Black and white ones are mixed in zones: 45% outside the block, 8% inside. From the places in one half the zones of the other were foretold with a score of 0.78, where 0.5 is chance; colored pixels gave 0.52.
- **Result, operations:** white on black gives 0.82 and red on black 0.42. No operation that treats the three channels separately, with one opacity and any curve after it, can give both. All 68 usable blend modes of ImageMagick in eight color spaces, and averages in five others, were tried at 19 or more opacities, 62,470 settings. The best explains 54% of the second half, below the criterion of 60%. Two separate shares explain 75%.
- **Not found, one formula for the steps:** 1/5 and 3/5 are excluded. Repeated mixing by a quarter (3/16 and 37/64) misses by 3.4 errors. A layer of 30% followed by one of 40% fits (0.18 and 0.58), but was thought of after the steps were known and is no evidence.
- **Not explained:** black pixels whose turned place is white are often mixed in one or two channels only (216, against 249 in all three). White pixels show the reverse 7 times against 262. That the copy came from an older state of the picture was tested and rejected: 70 light tints would be expected, and 1 is seen.
- **Result, what is older:** not decided. The block has no mixed black and white pixels, so it was very likely laid on after these were mixed. No order follows for the colored ones.
- **Result, more of BRING:** 2,246 pixels can be read as mixed, 630 more than before, 293 of them dark tints whose own color is black. The quarter turn then falls to 0.034, and the half turn is 0.031.
- **Missed marks:** the pixels newly set back fit their neighbors slightly worse than before (0.131 instead of 0.142), so apart from the dark tints they are uncertain. In the block 8% of the black and white pixels are mixed, where under 5% was asked. In RELOCK pairs near in time agree better than distant ones by 2.1 errors, where 2 were allowed, and in the copy of 2022 by 2.5. The direction of LOCK's turn could not be named. In a comparison of ten made operations BRING itself met only four of six marks, which were too narrow; none of the ten fits. The first control picture for LOCK was a mirror image, which keeps the quarter turn, and was replaced.
- **Could not see:** operations of other programs, among them GIMP and Photoshop, which are not installed here; masks that follow a picture not held. That LOCK and BRING have the same cause is possible and not shown.
- **Raw results:** `CHECKS.txt`, `lock1.txt`, `lockmodel.txt`, `stages.txt`, `older.txt`, `ops.txt`, `steps.txt`, `tools.txt` and `setback.txt` in `analysis/turned-cause/`

### How is BRING mixed with its quarter turn, and what is left without the copy?
By averaging. Where a pixel is mixed, BRING shows 0.81 of a black or white pixel and 0.19 of the pixel that a quarter turn to the left puts on it. Where the pixel is colored, the shares are about 0.41 and 0.59. The picture was very likely saturated before it was mixed. About 1,600 of the 10,804 pixels held can be put back. Why only some pixels are mixed is unknown. [[lock|LOCK]]'s grain was found to return after a quarter turn as well.

**Question:** how were [[bring|BRING]] and its turned copy mixed, and what is left without the copy? Do other whole pictures hold such a copy?

- **Date:** December 25, 2026. **Status:** criteria written before calculating. The pixels were divided at random into two halves, keeping each pixel and its three turned partners together. The mix was looked for in the first half and tested once on the second.
- **Inputs:** the mean color of every frame of BRING's WebM, laid out at 147 × 147 without the first three pixels. For the last part, 16 pictures not tested before, and then all flat pictures.
- **Method, steps:** BRING's color values are not spread evenly. Each channel has six steps, about 0, 48, 107, 148, 207 and 255. A mix of a saturated picture with a copy makes such steps, and which of them stand on a bright or a dark turned pixel shows the kind of mix.
- **Run:** `PY=python3 sh analysis/bring-unmixed/run.sh`, with numpy, scipy, Pillow and ffmpeg. The steps were run one by one; the script puts them together and was not run as a whole.
- **Control:** 140 pictures made by this project were mixed in seven ways, reduced to every second pixel and saved like BRING. The mix and the direction of the turn were named correctly for averaging in 20 of 20, lighter 19, darker 20, difference 20 and subtraction 20. A mix made before the contrast was raised was told in 16 of 20, and pixels taken over whole in 20 of 20.
- **Result, kind of mix:** in the second half, a dark pixel stands at step 48 in 26 to 28% of cases if the turned pixel is bright, and in 1 to 2% if it is dark. A bright pixel stands at 207 in 17 to 18% if the turned one is dark, and in 2% if it is bright. This is averaging, in each of the three channels. The copy is turned to the left, not to the right.
- **Result, weights:** the two pairs of weights explain 73% of the pixels with a middle step. With the half turn or the turn to the right they explain 22 and 23%, and with the turned copy moved by up to 3 pixels at most 37%.
- **Rival, structures that happen to lie at both turns:** excluded. The likeness holds at one place only and is gone one step beside it, apart from what the picture's own smoothness explains.
- **Result, copy taken away:** 1,631 pixels, 15% of those held, were set back to their own color. The likeness with the quarter turn falls from 0.115 to 0.048, near that of the half turn (0.030). The pixels set back then resemble their neighbors more than before (0.19 instead of 0.10; 0.15 if the half turn is taken away instead). The grain of the whole picture stays as it was (0.29).
- **Not explained:** outside the large white block 42% of the black pixels on a white turned one are mixed, and 30% of the white pixels on a black one. In the block and the band left of it there are nearly none, so these areas were very likely laid on later. Colored pixels are mixed everywhere, about a third of them. 271 dark pixels on a bright turned one have step 48 in some channels and 0 in the others. No rule was found for these three facts.
- **Result, LOCK:** the difference between red and green agrees with its own quarter turn at 0.089, and at most 0.013 one pixel beside it. The half turn gives 0.005. [[relock|RELOCK]], which has the same picture, gives 0.076. The turn has its middle in the middle of 250 × 250 pixels, which supports this size. In dark surroundings no trace of the turned picture is seen, so the copy is not averaged in as in BRING. What returns is the grain, in proportion to the brightness.
- **Corrects:** [[test-log-pictures#which-other-flat-pictures-hold-a-copied-part-of-themselves|the entry on copied parts]] found no faint copy in LOCK. In dark pictures it had compared only lit and unlit pixels, where the likeness is 0.032 and stayed under its mark.
- **Other pictures:** nothing in LEE, GEN, COEF, FORM, MUL and three pictures of the Stabilitory Newing channel, nor in the brightness and color of the flat pictures tested before. SQEN, RESQEN and CAB passed the criterion by the letter. CAB is a drawing with bars on all four sides. SQEN's likeness is higher one pixel off and grows with smoothing, which is the opposite of a copy. RESQEN is nearly all black.
- **Missed marks:** after the copy was taken away, red differed from the half turn by 0.023, where 0.02 was allowed. One mark on the fit of the model was replaced before the second half was opened. LOCK missed three: its brightness alone reaches 1.16 times the next move, where 1.25 was asked; the slope test for averaging failed; and in the test of the grain the halves were too small (3 to 4.7 errors, 5 asked), and the likeness did not vanish in the dark. BROTHER, a control of the wide test, was found at its known place but failed the criterion on four quarters, because its copy covers one.
- **Could not see:** on a saturated picture averaging, lighter and darker can be told apart, but lighter, screen and addition cannot, nor darker and multiplication, nor difference and exclusive or. Mixed pixels whose turned partner has the same color show nothing. FOLD, DIAGONAL and SLIM have no known layout. FMI, REVI, EL and RIA are too small or too empty. In the pictures tested before, only LOCK, BRING and BROTHER served as controls of the wide test.
- **Correction, the same day:** the 0.089 for LOCK was measured on the copy of 2022. The video gives 0.079 ([[test-log-pictures#what-makes-locks-grain-return-after-a-quarter-turn-and-is-it-the-cause-in-bring|later test]]).
- **Raw results:** `CHECKS.txt`, `halfB.txt`, `unmix.txt`, `controls.txt`, `all.tsv`, `others.tsv` and `locknoise.txt` in `analysis/bring-unmixed/`

::image analysis/bring-unmixed/bring-unmixed.png | Left: BRING as it is. Right: the same with 1,631 mixed pixels set back to their own color. Missing pixels are filled with the average of their neighbors in both

### Which other flat pictures hold a copied part of themselves?
Two more were found, and both copies cover the whole picture. [[bring|BRING]] is mixed with itself, turned by a quarter about its own middle. [[loyal|LOYAL]] holds one strip of 64 rows four times, as mnat had published. In GOLDEN's panels and the other pictures no copied part was found, within the limits below.

**Question:** which flat pictures hold a part of themselves twice, moved, turned, mirrored or at another strength, as [[brother|BROTHER]] and [[harvest|HARVEST]] do? Does a part of one picture stand in another?

- **Date:** December 25, 2026. **Status:** criteria written before calculating; four tests were added during the work and are marked in `CHECKS.txt`.
- **Inputs:** 35 pictures, panels and woven parts at their true size: BROTHER, GOLDEN, LOYAL, RAPID, CLEAN, BROAD, LOCK, BRILL, BRING, HARVEST, the third chart of FEND, FOND, DELOCK, CFO, JALVINSACH with its rows moved back, SECOND made four times smaller, seasons 4, 5, 7b, 16 and 17 as single layouts, and NODE, PORT and RUN. Woven pictures were taken apart first.
- **Method, blocks:** each square of 48 and of 32 pixels was compared with all places in 16 positions (eight turns by 45 degrees, plain and mirrored). A copy needs at least five touching blocks that name one move within a pixel, and more than in 60 altered versions of the picture.
- **Method, whole:** each picture was laid over itself pixel by pixel at every move, in eight positions. This finds faint copies that cover a large area.
- **Run:** `PY=python3 sh analysis/copied-parts/run.sh`, with numpy, scipy, Pillow, torch and ffmpeg. The steps were run one by one; the script puts them together and was not run as a whole.
- **Control:** BROTHER's known move (256, 256) was found by 68 blocks, against at most 6 in altered versions. HARVEST's turned copy was found at 20 degrees with 21 blocks, against at most 17.
- **Result, BRING:** the picture resembles itself after a quarter turn (0.115 in brightness, 0.185 when only lit and dark are compared). The next best of 169 layouts reaches 0.033, a half turn 0.007 (lit and dark). The turn fits only if the picture is 147 × 147 pixels and the first three pixels are left out. These are the 1.5 frames that the video has too many. The likeness holds in each of four separate quarters, and in the inner 87 × 87 pixels alone. At 72% of all places the surroundings are alike by more than 0.1.
- **Result, LOYAL:** the four strips of 64 rows resemble each other at the same place in all 12 comparisons (0.06 to 0.13, at most 0.05 at 200 other moves). The left and right halves of the strip are unrelated.
- **Result, GOLDEN:** nothing passes in any panel, also when the second woven picture is searched only where the first is black, at every fifth degree. In the top left panel a chain of bright patches repeats 20 rows down and 32 columns across (9.5, where altered versions reach 8.5). It narrowly failed to meet the criterion, and its surroundings do not repeat.
- **Passed, but no copy:** RAPID, CLEAN, BROAD and JALVINSACH. Slanted strips, level streaks, two columns of short lines and upright lines slide along themselves. The details inside them differ. HARVEST's top left panel matches itself in the striped rectangle, whose rows are nearly one color.
- **Result, across pictures:** no part of one picture was found in another. Of about 1,400 pairs, five that are not known relatives rise above the limit of their own picture, where chance alone would give at least as many. All stay at or below the highest value of the altered versions (10). DEPTH was found in HARVEST at its known place, as a control.
- **Limits:** a copied square at full strength was found in at least 6 of 8 trials from a side of 64 to 96 pixels in most pictures, and from 128 to 160 in GOLDEN's bottom panels and HARVEST's top panels. A whole copy in 12% of the pixels was found in 10 of the pictures, and in 25% in most others. GOLDEN's top right panel and strip, FEND's chart, DELOCK and the seasons are too small or too even to be judged.
- **Failed checks:** a search of whole pictures at every second degree did not find HARVEST's copy and was given up. Angles other than multiples of 45 degrees were therefore searched only in GOLDEN's woven pairs. LOYAL and BROTHER each missed one of the added marks, because their next best move was a relative of the first. In BRING one of two color differences did not meet its criterion.
- **Could not see:** which of BRING's two layers was the original, how they were mixed, and what they show. Copies that were made larger or smaller.
- **Correction, the same day:** LOCK's grain does return after a quarter turn (0.079 in red minus green), [[test-log-pictures#how-is-bring-mixed-with-its-quarter-turn-and-what-is-left-without-the-copy|as a later test found]]. This test had compared only lit and unlit pixels there.
- **Raw results:** `table.tsv` (one line for each picture), `CHECKS.txt` and the `.txt` files in `analysis/copied-parts/`

::image analysis/copied-parts/bring-turned.png | BRING without its first three pixels, softened by this project; the same turned by a quarter; and where the two are alike (white). By eye the copy cannot be seen

### Does any other flat picture hold a turned picture?
None was proven besides BROTHER. The top left panel of GOLDEN has the same two directions, 45 and 135 degrees, but only in its thin lines, and did not meet the criterion. The method is weak: it recognized only 4 of 20 pictures turned for comparison.

**Question:** the lines of [[brother|BROTHER]] run at 45 degrees, and turned level it is an orderly picture. Which other flat pictures have two main directions at right angles to each other that are neither level nor upright?

- **Date:** December 25, 2026. **Status:** criteria written before calculating. The method was changed once, after its first run had missed BROTHER; the change is marked in `CHECKS.txt`.
- **Inputs:** 71 entries, which are pictures at their true size, some in several versions or frames. BROTHER and CLEAN without surplus colors, RAPID and LOYAL without the repeated first frame, JALVINSACH with its rows moved back, and seasons 4, 5, 7b, 16 and 17 with room for missing videos. Parts of a larger picture, such as BRINE, were left out.
- **Method:** each picture was cut into overlapping tiles of 64, 32 or 16 pixels. For each tile the strength of the detail along each of 180 directions was measured. Finer detail than 4 pixels was left out (3 in the smallest pictures), because patterns of single dots have directions of 45 degrees by themselves.
- **Copies:** 1,000 for each picture. Neighboring tiles were turned together by random angles, which keeps the texture and loses the common direction.
- **Criterion:** two directions above 99% of the copies, at right angles within 2 degrees, more than 5 degrees from level and upright, and present in coarse detail (8 pixels and more) as well.
- **Run:** `PY=python3 sh analysis/turned/run.sh`, with numpy, scipy, Pillow and ffmpeg
- **Result, BROTHER:** 44.7 ± 0.1 and 135.3 ± 0.6 degrees. It passes.
- **Result, GOLDEN, top left:** 135.0 ± 0.6 and 45.3 ± 0.5 degrees, in detail up to about 8 pixels. In coarse detail nothing passes, so the criterion was not met. Of its 27 tiles with one clear direction, 21 lie at 45 or 135 degrees and three at 0 or 90. This count was made afterward.
- **Result, RAPID:** one slant of 45.7 ± 0.1 degrees beside level lines, and none at 135. A turn would give both. The slant is the known lean of its background, 0.9765 pixels a row, which is 45.68 degrees.
- **Result, one slant only:** the average pictures of [[lanyard|LANYARD]] (147.4 ± 1.2) and [[recover|RECOVER]] (135.2 ± 0.1). The slant of the Stabilitory Newing BROTHER (99.4 ± 5.6) cannot be told from upright.
- **Result, level or upright:** BRILL, CLEAN, both parts of FOND, HARVEST's panels, BROAD, BRING, JALVINSACH, LOYAL, SECOND, STRAND 0 to 99, DELOCK, REDLOC, RUN, GEN, FORM, FMI, LEE, EL, Stabilitory Newing's RATE, UPRIGHT, and seasons 4, 5, 7b, 16 and 17. In the seasons the averaging of layouts itself draws level streaks: as single layouts, seasons 5 and 17 have no main direction. HARVEST's panels are probably terrain, for which this says nothing about the right way up.
- **Result, no main direction:** LOCK, RELOCK, PORT, NODE, CFO, COEF, MUL, CRIMP, Stabilitory Newing's BELT and the other panels of GOLDEN, except the woven-in part at the top right and the strip, which are level.
- **Control:** of 60 dotted pictures without lines, 60 with lines in one direction, and 72 layouts with a wrong row width, none passed. A width wrong by one pixel tilts upright lines to about 45 or 135 degrees, but leaves level lines level and gives no second slant.
- **Failed checks:** the first run did not find BROTHER's second direction, because its strong first direction had also raised the limit for the second. Of 20 pictures with two directions, turned by this project, only 4 passed, where 12 were asked; at least one direction was right in 12. Of 52 with one direction, that direction was found in 41. A search for blocks that stand twice did not find BROTHER's known square, so it was not used.
- **Rival explanation:** a drawing made with slanted lines at 45 degrees has the same directions as a turned one. The measurement does not separate the two, in GOLDEN or in BROTHER. Dots placed by passing on the rounding error gave slants in 20 of 20 made pictures, but never a pair in coarse detail.
- **Could not see:** pictures of 32 × 32 pixels or less (SQEN, RESQEN, LOVE, CAB, REVI, RIA, WINGSET), and a turned picture without straight lines.
- **Raw results:** `measure.txt`, `extra.txt`, `controls.txt`, `golden.txt` and `explore.txt` in `analysis/turned/`

::image analysis/turned/golden-top-left-turned-45-soft.png | The top left panel of GOLDEN, turned by 45 degrees, softened and brightened by this project. Gray: outside the panel. [The other way up](/wiki/file/analysis/turned/golden-top-left-turned-225-soft.png), and [in raw colors](/wiki/file/analysis/turned/golden-top-left-turned-45.png)

### Does any other flat picture hold drawn letters?
None was found. This search missed [[golden#the-text|GOLDEN's line]], so its answer says little about writing under 5 pixels. [[test-log-pictures#does-any-other-picture-hold-tiny-writing-drawn-like-goldens-and-harvests|A later search]], which finds and reads both known lines, found no other.

**Question:** [[harvest|HARVEST]] holds a drawn sentence with letters 2.5 pixels wide. Does any other picture hold drawn letters or words, in any direction, size, color channel or woven half?

- **Date:** December 25, 2026. **Status:** run once. The criteria were written first; eleven later changes are dated in `CHECKS.txt`.
- **Inputs:** 88 versions of the pictures at their true sizes, with panels and woven halves apart. Six straightened seasons, for large shapes only.
- **Method, unknown words:** a small network trained on text drawn by this project, never on the picture it judges, and a second detector that looks for narrow bands of upright strokes with quiet above and below. Each picture is compared with copies that keep its texture and lose its shapes.
- **Method, known words:** 112 titles and words found earlier, against 60 others of each length, in 55 pictures.
- **Run:** `pictures.py`, `net.py`, `scan.py`, `line.py`, `candidates.py`, `read.py`, `words.py`, `tilt.py`, `plant.py`, `plant2.py`, `broad_dog.py`, `broad_dog2.py`, `broad_dog3.py`, `broad_luna.py` and `brother_band.py` in `analysis/drawn-letters/`; each names its command. The trained networks are in the subfolder `weights`; `net.py` holds only the second stage of their training, and the first is described in `CHECKS.txt`.
- **Result, unknown words:** 33 places were followed up. Three are HARVEST's sentence. No word could be read at the other 30.
- **Result, known words:** 156 of 12,320 tries beat all 60 others (154 before the layout of BROTHER and CLEAN was corrected); chance gives 202.
- **Result, BROAD:** with up to two wrong pixels, words of three letters appear in 19 places of [[broad|BROAD]], and in 15 to 20 of the mirrored or turned picture. LUNA fits at 0.681, WILL elsewhere at 0.756.
- **BROTHER's bars:** no word was read. In [[test-log-pictures#were-pictures-laid-out-wrongly-in-the-set-that-many-tests-used-and-which-answers-change|the corrected layout]] the complete bars in the middle gave 4.22 for the best real word against 4.01 for shuffled ones, and 4.08 against 6.00 in the other direction. A lead of 0.5 was asked. Only 2 of 6 planted words were read rightly, where 4 were asked, so this is weak evidence.
- **Correction, December 25, 2026, BROTHER:** the array used here still held 16 surplus colors, and its lower half slid by up to 16 columns. The band is moreover [[test-log-pictures#is-brothers-band-of-bars-part-of-a-level-drawing-and-does-it-stand-there-twice|a cut-off copy]] of longer bars in the middle.
- **Control:** the band detector finds HARVEST's sentence (0.161, copies at most 0.048). Planted words are found from 5 pixels in RAPID, 6 in BROAD, 11 in CLEAN and LOYAL, 24 in BRILL and 40 in SECOND.
- **Failed checks:** the network missed HARVEST's sentence at first and was then trained further on small outlined text. GOLDEN's line, 3 pixels high, was not found. The later search finds it. The reading test does not read HARVEST's sentence either, so its answer "no word" is weak evidence.
- **Could not see:** letters in NIL, BRING, FMI, REVI, CAB, LEE, EL, RIA, MUL, UPRIGHT and DELOCK, where planted words were not found reliably; smaller or fainter letters elsewhere.
- **Raw results:** the `.txt` and `.tsv` files in the same folder

### Was JALVINSACH's first row written over the picture or added above it?
Likely written over it. The grid of 12 pixels starts at the corner of the picture only if this row is counted.

**Question:** the first row of [[jalvinsach|JALVINSACH]] is [[test-log-pictures#does-the-first-row-of-jalvinsach-belong-to-the-picture|foreign to the picture]]. Did it replace a row, or was it added?

- **Date:** December 25, 2026. **Status:** run once. Marks for the first two checks were written first, but the grid's positions were already known. The third check was not planned.
- **Inputs:** JALVINSACH's 250,000 frame colors, HARVEST's 700 marks, and the community's composite of 995 × 252.
- **Method:** gray and white dots were counted by row number modulo 12, and lit pixels by column number modulo 12. The last 100 pixels of row 1 were compared with HARVEST's marks and with the colors of the rows below. The community's picture was laid on the video in pieces of 200 pixels.
- **Run:** `PYTHON -B analysis/jalvinsach-page/check.py`
- **Result, grid:** remainder 7 is highest for rows (13.5 dots a row, 8.6 times the middle of the others) in each third of the picture, and for columns (67.2 against 24.7 to 27.6).
- **Result, end of the row:** not shown to be left over from the picture. Its ten lit pixels can be laid free of white marks, but so can 9.3% of random places. All ten are white, against 19 of 216 below.
- **Result, community's picture:** one frame in 225.0 is missing, evenly, 1,110 by the end. This explains the width of 995.
- **Rival:** the two remainders agree by chance in 1 of 12 cases, or the grid was placed freely.
- **Failed first:** the first program for the community's picture lost its place and was replaced.
- **Raw results:** `CHECKS.txt` and `check.txt` in `analysis/jalvinsach-page/`

### Does a long video hold a piece of another one's colors? <span id="does-a-long-video-hold-a-piece-of-another-ones-colours"></span>
No new case was found. Passages of 400 frames would very likely have been seen, shorter ones often not.

**Question:** [[test-log-pictures#does-one-posted-clip-hold-rows-of-another-video|an earlier test]] sought short clips in longer videos and took only samples of the long ones. Does any long video repeat a stretch of colors from another? mnat compared 80 million frames and found nothing new, but by their own account their test found only 15 to 29 of 60 planted cases.

- **Date:** December 25, 2026. **Status:** run once. The criteria were written first; the check of the strongest pairs was added.
- **Inputs:** the frame colors of 314 files in `viewer/composites`, 5.3 million groups of colors. MOTH was left out, because [[test-log-colours#does-every-frame-of-moth-follow-the-formula|a formula gives every frame]]. DEPTH is not among these files.
- **Method:** repeated frames were joined. Four different colors in a row, twelve numbers, had to agree within 8 levels of 255 between two videos, and at least six such groups had to follow each other in the same order. This was done forward, backward, as a negative, and with red and blue exchanged.
- **Run:** `long_colours.py`, `long_colours.py plant` and `long_check.py` in `analysis/mnat-round16/`
- **Result:** the known relations appear: LOCK with RELOCK, BRILL with its later copies in BRILL 49999, N* BRILL, BRINE and NIL, the numbered copies of BRINE, and JALVINSACH with 574016.
- **Strongest other pairs:** ⊕BROTHER 28 and LEE (28 groups), LOCUS 0 and BROAD 2 (27), BROAD 3 and GOLDEN (26). With every three colors turned around, which would destroy a real passage, the same pairs reach 24, 24 and 26. They are colors that alternate with black or white.
- **Control:** of 40 planted stretches of 400 frames, with a fifth of the frames lost or doubled, 36 were found; of 200 frames 29, of 100 frames 19.
- **Failed checks:** 36 of 40 were asked for 200 frames as well. DUAL's rows in GOLDEN, a known relation, were not found, because they had been cut into steps there. The first control did not cover negatives and exchanged colors, and let these pairs through; the added check does.
- **Could not see:** passages under 200 frames, videos whose colors change by less than 12 levels from frame to frame, such as the lists of 3D points, and pictures used again at another width.
- **Raw results:** `CHECKS.txt`, `long_colours.txt`, `long_plants.txt` and `long_check.txt` in the same folder

### Does one posted clip hold rows of another video?
No case was found beyond those already known.

**Question:** is any other short clip a row or a run of a longer video, as [[574016]] is of [[jalvinsach|JALVINSACH]]?

- **Date:** December 25, 2026. **Status:** run once, with a control added after the first run.
- **Inputs:** the frame colors of the files in `viewer/composites`, without the copies in form, and without SECOND.
- **Method:** the criteria were written first: five colors in a row that agree, five times in one stretch. Added later: an unbroken run of 12 colors, at least twice the longest run with the target reversed.
- **Run:** `rows.py` and `runs.py` in `analysis/mnat-round3/`
- **Result:** all known cases are found. Of about 25,000 other pairs only ⊕BROTHER 37 with ⊕BELT 15 passes (13 against 5), as chance would give.
- **Controls:** the first mark also let 40 pairs of dotted pictures through, forward, backward and as negatives alike. That is the effect of their dots.
- **Could not see:** videos with few varied colors. A loss of one frame in seven leaves runs of only about 13.
- **Raw results:** `rows.txt` and `runs.txt` in the same folder

### Do half-pixel steps improve UPRIGHT's fit with DELOCK?
No. The fit is as good as before.

**Question:** mnat lines up the frames of [[upright|UPRIGHT]] in steps of half a pixel. Does [[delock|DELOCK]] fit better then, and does its opening stand between the bars?

- **Date:** December 25, 2026. **Status:** run once.
- **Inputs:** all 362 frames of UPRIGHT and all 5,189 of DELOCK, from the copies in `one-offs/`, brightness only.
- **Run:** `upright_half.py` in `analysis/mnat-round4/`
- **Result:** a likeness of 0.734 with half-pixel steps, 0.731 with quarter steps and 0.633 with whole pixels; this project's earlier figure is 0.726. An improvement of 0.02 was required.
- **Control:** turned or mirrored copies of DELOCK reach 0.449 at most.
- **Result, between the bars:** undecided. On 157 pixels, second 0 of DELOCK fits best in frames 1 to 180, and is 7th of 172 in the rest. In the rest second 38 fits best, and is 8th in the first half.
- **Correction, December 25, 2026:** the part between the bars is decided. [[test-log-pictures#which-part-of-delock-is-in-upright-and-what-is-left-without-it|A test with fixed places and 643 pixels]] finds seconds 0 to 2 of DELOCK in both halves.
- **Raw results:** `upright_half.txt`

### Which part of DELOCK is in UPRIGHT, and what is left without it?
Three seconds of it, a still picture at the beginning of DELOCK. mnat was right, and two earlier answers of this project were wrong. DELOCK explains 75 to 79% of UPRIGHT's average picture. The rest is no compression noise, and its origin is unknown.

**Question:** which moment of [[delock|DELOCK]] stands between the bars of [[upright|UPRIGHT]], how much of UPRIGHT does DELOCK explain, and what is left? mnat named DELOCK's first three seconds ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl), `upright_speckle_is_delocks_opening`, published on December 25, 2026). This project had found seconds 53 to 55, and later second 0 in one half of the frames and second 38 in the other.

- **Date:** December 25, 2026. **Status:** run once.
- **Inputs:** UPRIGHT as WebM and as MP4, DELOCK as MP4. The gray stretch was left out.
- **Method:** UPRIGHT's frames were lined up with their own average. DELOCK was laid under it as a tile, with size, turn, place, a free filter of 7 × 7 pixels and a free curve of brightness. Each pixel was predicted from other parts of the tile. For the moment, place and filter were fixed from the bars, so that no second could choose its own place, and all 170 windows of three seconds were compared on 643 pixels away from the bars.
- **Run:** see `commands.txt` in `analysis/mnat-round12/`
- **Result, moment:** seconds 0 to 2 are first of 170 in both halves of the frames and in both copies (0.49 to 0.61, where 1 is identical). The best window that does not overlap them has 0.17 to 0.19, and seconds 53 to 55 have 0.05 to 0.13. The opening was ahead in all of 2,000 random draws.
- **Result, still:** frames 0 to 90 of DELOCK are one unmoving picture. All of them fit equally, and frame 120 no longer does (0.07).
- **Why the earlier answers failed:** in the first test each second was allowed its own place, up to 3 pixels away, and the best place lay at the limit of that range. Both used only 157 to 165 pixels.
- **Result, share:** 78.7% of UPRIGHT's average is explained in the WebM and 75.1% in the MP4, with DELOCK's average instead of the still 74.6% and 71.7%. The size is 0.390 down and 0.391 across, with no turn.
- **Result, rest:** it is 16 times as large as in a film made from DELOCK alone and compressed in the same way (21.3% against 1.3%). It repeats after 39 pixels at 0.83 down and 0.68 across, so it was in the tile before the tile was repeated. It changes with time: the two halves of the frames agree at 0.37 and 0.42, and at 0.15 at most when slid.
- **Control:** 60 of 60 planted windows were named. Hidden pictures were found in the rest at full, half and a quarter of its strength.
- **Failed checks:** agreement of the halves at 0.5 was asked and missed. Four explanations of the rest failed: three ways of making the picture smaller, the place inside the pixel, a second copy of DELOCK, and sharpening cut off at black and white. With the last, 69 to 77% of what repeats in a single frame is explained; 90% was asked.
- **Could not see:** changes of shape that differ from bar to bar.
- **Later test:** [[test-log-pictures#is-the-rest-of-upright-delocks-sliding-layer|DELOCK's sliding layer]] is not the main part of the rest.
- **Raw results:** `CHECKS.txt`, `moments.txt`, `opening.txt`, `left.txt`, `rest.txt`, `cut.txt` and the other `.txt` files in `analysis/mnat-round12/`

::image analysis/mnat-round12/upright-moments.png | How well each three seconds of DELOCK fit UPRIGHT between the bars
::image analysis/mnat-round12/upright-remainder.png | UPRIGHT, DELOCK's opening fitted to it, and what is left. Below right: what is left when a film is made from DELOCK alone and compressed in the same way

### Is the rest of UPRIGHT DELOCK's sliding layer?
No, not for three quarters of it or more. DELOCK's sliding layer, alone or multiplied with the still layer, explains nothing measurable of what DELOCK's opening leaves over in UPRIGHT. A share of half or less could have been missed.

**Question:** [[delock|DELOCK]]'s opening explains 75 to 79% of [[upright|UPRIGHT]]'s average picture, and [[test-log-pictures#which-part-of-delock-is-in-upright-and-what-is-left-without-it|the origin of the rest is unknown]]. In DELOCK [[test-log-single-videos#what-moves-under-delocks-grid|a sliding copy of the picture is multiplied into the still one]]. Is the rest of UPRIGHT this sliding layer, alone or multiplied with the still layer?

- **Date:** December 26, 2026. **Status:** the search of UPRIGHT was run once. The criteria were written first, and films made for the purpose were measured before UPRIGHT.
- **Known beforehand:** the earlier test had looked for a second copy of DELOCK's still picture in the rest and found a likeness of 0.195, against 0.187 at most by chance. It was counted as not found.
- **Inputs:** UPRIGHT as WebM and as MP4, DELOCK as MP4. The gray stretch was left out.
- **Method:** UPRIGHT's frames were lined up and averaged in two halves, frames 0 to 127 and 169 to 361, and the fitted opening was subtracted. The two layers were calculated from DELOCK's 87 states, reduced to UPRIGHT's size and passed through the same filter as the opening. There were 344 candidates: each layer form at each of the 86 later displacements, standing still or moving on at about DELOCK's speed. The best candidate and its strength were chosen on the first half, and the share it explains was measured on the second. Only the 670 pixels away from the bars were used.
- **Mark:** the share had to exceed that of 100 searches with wrong layers in both copies, and both copies had to name the same displacement within one step. The wrong layers were displaced off DELOCK's path (36), turned or mirrored (7), or had their cells shuffled (57).
- **Run:** see `commands.txt` in `analysis/upright-remainder/`

| UPRIGHT | Best on the first half | Explained on the second half | Highest of 100 wrong searches | Wrong searches at least as high |
| --- | --- | --- | --- | --- |
| WebM | multiplied, from displacement 51 | 0.8% | 4.2% | 29 |
| MP4 | multiplied, from displacement 23 | −3.3% (worse than nothing) | 7.2% | 90 |

- **Result:** both parts of the mark are missed.
- **Control:** films were made from DELOCK's opening, a planted layer and UPRIGHT's own rest moved to a wrong place. They were compressed as VP8 to the size of UPRIGHT's WebM, and as H.264. In every film counted as found, the displacement and the form were right.

| Share of the rest that was planted | Layer alone, found | Multiplied, found |
| --- | --- | --- |
| All | 19 of 20 | 20 of 20 |
| 75% | 18 of 20 | 20 of 20 |
| 50% | 17 of 20 | 14 of 20 |
| 25% | 11 of 20 | 11 of 20 |
| 10% | 4 of 20 | 0 of 20 |
| None | 0 of 20 | |

- **Upper limit:** the rest in one copy explains 90% of the rest in the other in the first half and 71% in the second. Only this part can come from the picture and not from compression. The first half explains 19% (WebM) and 26% (MP4) of the second, so most of the rest changes between the halves.
- **Failed checks:** 18 of 20 were asked and missed at 50% and below, so nothing is claimed there. The first four films were discarded because of two faults in the program that made them, a wrong direction of the slides and exchanged phases of the cells. The size of the MP4 could not be reached in H.264; the films were compressed until their two copies differed as much as UPRIGHT's do. The films with 75% were added before UPRIGHT was searched.
- **Could not see:** a share under three quarters; a layer that moves at another speed or along another path, or has another size, place or filter than the opening; anything under the bars.
- **Raw results:** `CHECKS.txt`, `real.txt`, `summary.txt`, `ceiling.txt`, `setup.txt` and `films.tsv` in `analysis/upright-remainder/`

### Which of BROTHER's two equal squares is the original?
Neither, as they stand. The square at the corners has kept the few exact colors of an older state. The middle square and all the rest of the picture were changed after that.

**Question:** one square stands in [[brother|BROTHER]] twice, in the middle and at the four corners. Which is the original? mnat asked this and held the middle one to be the likely original, because it fits its surroundings, but left open that both come from a near copy.

- **Date:** December 25, 2026. **Status:** run once.
- **Inputs:** BROTHER 0 to 31 as WebM and, compressed separately, as MP4 from the archive of 2023. The 512 × 512 colors of the two agree at 0.999.
- **Method:** criteria were written first for the place, for lines that one square lacks, and for the direction of the copying. The numbers of colors were noticed in that run. Their test was written afterward, before it was run. The levels were chosen in the corner square of the MP4 and tested in the WebM.
- **Run:** `brother_data.py`, `brother.py`, `levels.py` and `jpeg.py` in `analysis/mnat-round12/`
- **Result, colors:** 83.2% of the lit values of the corner square lie within 2 of eight brightnesses: 61, 66, 67, 121, 126, 216, 217 and 221. In the middle square it is 28.3%, and in the rest of the picture 32.7%. The same levels moved by 10, 20 or 30 catch 2.2% at most.
- **Result, border:** the share falls from 85% to 44% within one step of 5 pixels, exactly where the square ends. Of the windows inside the corner square 99.8% lie above the halfway value, of those outside 98.0% below.
- **What follows:** resizing, blurring, noise and layers turn few brightnesses into many, not the reverse. The corner square is not the middle one reduced to a few levels: where it has one level, the middle runs from 0 to 205. So both very likely come from an older picture with few colors. The corner square was laid over the picture, as its broken edge shows, but was taken from the older state.
- **Result, place:** the two lie exactly 256 rows and columns apart, without resizing or turning between them (0.57 in place, 0.21 one pixel off).
- **Result, lines:** two level lines of the corner square, at rows 241 and 309 of the middle, are absent in the middle square. None is absent the other way around. Five were asked, so this mark failed.
- **Control:** 20 treated copies. The rule for the direction of the copying named the original in 14, where 18 were asked, so it was not used.
- **Could not see:** what changed the middle and the rest. The grid of JPEG was not found, but the test recognized JPEG in only one of three controls. A reduction to few levels after some further change of the copy is not strictly excluded.
- **Raw results:** `CHECKS.txt`, `brother.txt`, `levels.txt` and `jpeg.txt` in the same folder

::image analysis/mnat-round12/brother-levels.png | Left and middle: the same place in both squares, enlarged. At the corners the lines are whole and of even brightness. Right: the share of exact levels over the whole picture; the four corners stand out. White: too few lit pixels

### What does BROTHER's corner square hold that the middle lacks?
Five long level lines. They run across most of the corner square. In the middle square their parts outside the noise are nearly gone. No other line or area is lacking.

**Question:** the square at the corners of [[brother|BROTHER]] [[test-log-pictures#which-of-brothers-two-equal-squares-is-the-original|keeps an older state of the picture]]. Which lines and shapes does it hold that the same square in the middle lacks?

- **Date:** December 25, 2026. **Status:** run once. The count by rows was written after the pictures had been seen.
- **Inputs:** BROTHER 0 to 31 as WebM and as MP4. A pixel counts only if both agree.
- **Method:** the four corners were put together and laid beside the middle square. A pixel is lacking if it is lit in one square and nothing within one pixel is lit in the other. Lacking pixels were counted along every row, column and slant.
- **Run:** `corner.py` and `corner_rows.py` in `analysis/mnat-round13/`, after `brother_data.py` in `analysis/mnat-round12/`
- **Result, lines:** they lie at rows 222 to 223, 241 to 242, 284 to 286, 300 and 309 to 311 of the picture, counted as in the middle square. One row holds up to 44 lacking pixels. In the opposite direction no row, column or slant holds more than 12.
- **Result, direction:** the five are level in the picture as posted. The other straight lines run at 45 degrees and are level or upright only after a turn. No column or slant stands out.
- **Result, shapes:** no area of 40 pixels or more is lit in one square and dark in the other.
- **Result, amount:** 507 pixels are lit only in the corners and 317 only in the middle, where they are scattered.
- **Failed checks:** none by the letter, but thinly: of the unbroken lines of ten pixels or more, for which the criterion was written, two are lacking in the middle and none in the corners.
- **Could not see:** what the lines are, and whether they run on outside the square, where the older state is not preserved.
- **Raw results:** `corner.txt`, `corner_rows.txt` and `CHECKS.txt` in the same folder

::image analysis/mnat-round13/corner-as-posted.png | The square as posted, three times its size. Left: the four corners, put together. Right: the middle

::image analysis/mnat-round13/corner-level.png | The same two squares turned by 45 degrees, four times their size

::image analysis/mnat-round13/corner-lacking.png | Turned as before. Blue: lit in one square and dark in the other. The long blue lines on the left are level in the picture as posted

### Can the change to BROTHER outside its corners be learned and undone?
No. A rule learned on half of the repeated square gives only 29.9% of the lit pixels in the other half their older brightness, where 75% was asked. The changed picture taken as it stands gives 27.9%. The older state is therefore not restored elsewhere.

**Question:** [[brother|BROTHER]] holds one square twice, and [[test-log-pictures#which-of-brothers-two-equal-squares-is-the-original|only the copy at the corners keeps the few exact brightnesses]] of an older state. Can the change made to the rest be learned from the two squares and undone where no second copy exists?

- **Date:** December 26, 2026. **Status:** run once, after a calibration on made pictures. Two further kinds of rule were added after the result.
- **Inputs:** the 512 × 512 picture of BROTHER from its 32 WebM videos, with the median of red, green and blue as the brightness. 39,480 pairs of pixels lie at least 10 steps inside the edge of the square. 36,180 were used, because those within 3 pixels of a cut between quarters were left out.
- **Method, undoing:** the eight brightnesses were joined into three groups, near 64, 124 and 218, beside black. A small network (1,924 weights) learned the older state of a pixel from the 5 × 5 changed pixels around it. It learned on two opposite quarters of the square and was tested on the other two, and then the reverse. It had to call as many pixels lit as are lit in the learning quarters.
- **Method, the change:** blur, sharpening, and resizing down and up again were fitted from the older state to the changed one. If none explained half of the difference, the change was named noise or an added layer, depending on whether neighboring differences are related.
- **Run:** `plant.py`, `brother.py` and `later.py` in `analysis/brother-undo/`, which share `undo.py`
- **Result:**

| Older state of the hidden lit pixels | Right |
| --- | --- |
| Rule from 5 × 5 pixels | 29.9% (27.1% and 32.7% in the two halves) |
| Rule from the pixel's own brightness alone | 23.1% |
| Changed picture taken as it stands | 27.9% |
| Rule from 9 × 9 pixels | 28.4% |
| Rule learned from a quarter of the pairs | 28.2% |
| Pairs moved by 3 columns; by 40 rows and 40 columns | 16.3%; 12.3% |

- **Result, the change:** not found. The best of the fitted kinds, a blur, leaves 64% of the spread unexplained, where at most 20% was allowed. By the rule the change is named an added layer, because neighboring differences are related (0.23). That name covers any uneven change and is no evidence of a layer.
- **What follows:** wider surroundings and more pairs do not help. Of the hidden lit pixels 25.6% are nearly black in the changed square, and the rule gives 4.2% of these their state. Elsewhere it is 39.2%.
- **Control:** 20 made pictures with BROTHER's eight brightnesses, changed in five known ways and sent through H.264 and VP8. The kind of change was named in 18 (16 asked). At least 85% of the lit pixels were restored in 13 of the 16 pictures without an added layer (13 asked). With two drawings laid over, 46% to 53% were restored, below 75% as asked.
- **Failed checks:** two of three for BROTHER: the 75%, and a lead of 15 points over the pixel's own brightness (6.8 found). The third, that wrong pairs fail, held.
- **Added after the result:** 500 decision trees and a plain weighted sum, learned on the same pairs, give 29.5% and 28.6%. The trees restore 89% to 97% in four made pictures without a layer. Each of 29 blocks of 24 × 24 pixels fits best without a move, so small uneven moves are not the cause.
- **Changed in the calibration, before BROTHER was read:** the size of the network, the strengths of the changes, and the planted layer. A sum of two drawings with exact brightnesses can be undone, so a covering layer took its place.
- **Not run:** the test planned for the rest of the picture. It depended on the 75%.
- **Could not see:** a change that needs a lost second picture or lost random numbers, one that depends on the place in the picture, and several changes in a row.
- **Raw results:** `CHECKS.txt`, `gate.txt`, `brother.txt` and `later.txt` in the same folder

::image analysis/brother-undo/undone.png | The same rule on a blurred made picture and on BROTHER, in pixels that it had not learned from. Left: the changed picture. Middle: the older state by the rule. Right: the true older state. The percentages are for all hidden lit pixels

### Could Paint Shop Pro's Corner method have made BROTHER's tile?
Not by itself. The method can give the shape of the tile, if it is read as a copy with straight borders and no softening. It does not give the two different states of the square, so a further step would be needed.

**Question:** [[brother|BROTHER]] holds one square twice, in the middle and over the corners. mnat named the method "Corner" of Paint Shop Pro's Seamless Tiling as untested. Does it give the measured marks of that tile?

- **Date:** December 25, 2026. **Status:** run once, after a calibration on other pictures.
- **Inputs:** the published 512 × 512 picture of BROTHER; twelve line pictures and four textures drawn by the program. Paint Shop Pro was not run.
- **What is published:** the [help](https://help.corel.com/paintshop-pro/v21/en/official-help/Corel_PaintShop_Pro/Applying_Image_effects.html) says that Corner "blends the image at the corners", with a "linear" or "curved" corner. The [scripting reference](https://help.corel.com/paintshop-pro/v22/en/api/S/SeamlessTiling.html) gives Width and Transition from 0 to 100, both 50 by default. A [tutorial](http://psp.anotherjo.com/seamless_tiles.htm) uses Corner with Transition 0. No source found gives a formula, a size in pixels, or the part that is copied.
- **Method:** the reading tested is that the picture, moved by half its size, is laid over the corners up to a straight or round border. Sizes and softening are free: 264 settings were tried. Edge blending, mirroring, moving by half, a diamond mask by hand, and a turned picture with filled corners were compared. Seven marks were measured by the same code on BROTHER and on every tile.
- **Result, shape:** 5 of the 264 settings give the place, the size, the hard edge, the copy on top and the partly joined edges in at least 9 of 12 pictures. All five have straight borders, no softening, and a half diagonal of 148 to 154 pixels (150 in BROTHER). Every softening of 5% or more fails, and so do round borders, edge blending, mirroring and moving by half.
- **Result, two states:** in those five, at least 99% of the lit places in the two squares are equal, against 31.6% in BROTHER. The eight brightnesses then stand in both squares, or in neither if the picture was changed before or after. No setting passes all seven marks in any picture.
- **What follows:** a command that reads one picture copies its present state. The corners of BROTHER must have come from an older state, or have been spared by a later change. The sources describe neither for Corner.
- **Rivals:** a diamond mask by hand gives the same marks as Corner and cannot be told from it. The turned picture gives the place, size, hard edge and copy on top in 12 of 12, but the partly joined edges in 7.
- **Control:** a diamond taken from an unchanged picture and laid over a changed one passes all seven marks in 10 of 12, where 9 were asked. The change was tuned to BROTHER's 31.6%, so that mark is no evidence for this way of making it.
- **Compression:** H.264 and then VP8 changed no mark, in one picture made in two ways.
- **Changed after the calibration:** the drawings, the rule for the size of the square, the smallest move counted, and the number of pictures (twelve instead of six, 9 of 12 instead of 5 of 6). The control had been too weak before.
- **Could not see:** what the program really does. Its default Width of 50 gives half diagonals of 128, 181 or 256 pixels in the three units tried, not 150. A Width of 59 gives 151 in one unit, but in that unit some Width comes as near to any size.
- **Run:** `measure.py`, `run.py` and `compress.py` in `analysis/brother-corner/`
- **Raw results:** `CHECKS.txt`, `brother.txt`, `run.txt` and `compress.txt` in the same folder

### Do LOVE's pictures come from one source?
From 2.4 to 14.5 seconds, very likely: this is one running scene. For the first picture and one single frame it is undecided.

**Question:** do the pictures of [[love|LOVE]] come from one source? mnat lists this as an open question.

- **Date:** December 25, 2026. **Status:** run once.
- **Inputs:** both copies of LOVE; HULL, LANYARD, UPRIGHT, DELOCK, CREM, RECOVER, WINGSET and RETIO for comparison.
- **Method:** criteria were written first. Nine pictures of LOVE were compared by treatment (shares of black and white, edges, grain) and by scene (likeness at every slide up to 8 pixels and at five sizes). The limit was the 99th percentile of 432 pairs with other videos, 0.836. Every different frame was then compared with the next; this second part was written after the first.
- **Run:** `love.py` and `love_steps.py` in `analysis/mnat-round12/`
- **Result, scene:** from frame 73 to frame 435 every step lies above the limit (0.907 or more), in both copies.
- **Result, before that:** in frames 43 to 72 four steps lie just under the limit (0.72 to 0.83). Known cuts give 0.23 to 0.53. These frames likely belong to the same scene.
- **Criterion not met:** every step from frame 43 to 435 had to lie above the limit. The range from frame 73 was chosen after this result, so the scene is graded very likely.
- **Result, others:** the first picture (frames 0 to 37) and the single frame 436 agree with all others at 0.44 at most. A film may cut, so this does not show another source.
- **Result, treatment:** no answer. Only 33 and 42% of the pairs within LOVE are as alike as pairs from one video usually are; 80% was asked.
- **Control:** the treatment told pairs of one video from pairs of two in 87.5% of cases. The scene was recognized in 100% of LANYARD's pairs, 83% of HULL's and 75% of CREM's, where 80% was asked.
- **Could not see:** what the pictures show, and whether separate scenes come from one film.
- **Raw results:** `CHECKS.txt`, `love.txt` and `love_steps.txt` in the same folder

### Is LANYARD's picture a loop of 80 frames, and does its sound have groups of five beats?
No loop of 80 frames: the picture has a cycle of about 1.9 seconds with five faster swings in it. The sound has groups of five beats up to 0:32.

**Question:** [mnat](https://github.com/MaheshNat/unfavorable-semicircle) published a loop of 80 frames for the picture of [[lanyard|LANYARD]] and a period of 3.333 seconds for its sound. Do they hold, and does LANYARD share a period, sound or shape with other videos?

- **Date:** December 25, 2026. **Status:** run once. Criteria were written before each run, except for two listings. The groups of five were first seen in a list; the test of the bass and the second program were written afterward, before they were run.
- **Inputs:** both MP4 copies of LANYARD; SLIM 0, WINGSET, HULL, LOVE, UPRIGHT, RETIO and DELOCK.
- **Method:** every frame against every other at distances of 5 to 300 frames. The slow and the fast period were fitted separately, with 300 repeats on blocks drawn at random. The wave under 150 Hz was compared with itself 1 to 12 beats later. Pieces of SLIM and WINGSET were laid over LANYARD at 1,008 speeds, and average pictures in 8 positions and at sizes 0.5 to 2.
- **Run:** `loop.py`, `phases.py`, `fives.py`, `second.py`, `half.py` and `shared.py` in `analysis/lanyard-page/`
- **Result, 80 frames:** contradicted. Frames 160 and 240 apart are less alike than average; the nearest peak is at 81.
- **Result, cycle:** 1.925 seconds (1.916 to 1.940) from 0:10.7 to 0:26.6, with 5.01 (4.99 to 5.04) swings of 0.384 seconds.
- **Result, same pictures:** undecided. Pictures 7.7 seconds apart differ by 13.6 levels, and compression alone gives 10.5 to 13.6.
- **Result, five beats:** 99.8% of the rests at full height fall on two of every five beats up to 0:32; none of 10,000 random orders does as well. The bass is most like itself after 5 and 10 beats (0.44 and 0.50, others at most 0.39). From 0:45 on this is gone.
- **Result, heights:** 0 is silence, ±0.48 the beat at its limit. The wave last exceeds 0.9 at 0:40.5.
- **Result, others:** no shared recording (0.37; reversed pieces 0.38) and no shared shape. One frame of HULL (0.80, unrelated pictures up to 0.75) is undecided.
- **Second check:** separate code puts 1 of 48 beats on the wrong side.
- **Control:** a piece of LANYARD under WINGSET's noise was found (0.82), and so was a turned and reduced part of its picture (0.90).
- **Failed checks:** 5 of the first 8 multiples of 1.925 seconds were lowest places, where 6 were required.
- **Changed on the way:** the search for shared sound was narrowed to 60 to 500 Hz before it was run.
- **Could not see:** shared sound outside 60 to 500 Hz; whether 2.6 swings a second are really 7.4.
- **Raw results:** `CHECKS.txt` and the `.txt` files in the same folder

### Does a second copy of any other video show more pictures?
No. LANYARD is the only video for which a copy already held shows clearly more pictures than the one that the player used at the time.

**Question:** the 2019 copy of [[lanyard|LANYARD]], then used by the player, holds old pictures. Is this so for other videos whose frames are pictures?

- **Date:** December 25, 2026. **Status:** run once. Criteria were written first; thirteen later changes are dated in `CHECKS.txt`.
- **Inputs:** all videos with two or more copies whose frames hold detail, and others named beforehand: 115 pairs of copies, and three reuploads of 128 × 128. RECOVER was left out.
- **Method:** every frame of both copies was decoded. A frame counts as new when one copy changes by 4 of 255 levels or more, the other by less than 1, and no frame within 5 of it is alike. "Better" required 10% of the frames.
- **Run:** `bash analysis/held-pictures/run.sh WORK PYTHON`, put together afterward and not yet run as a whole
- **Result:** LANYARD 18.1%. UPRIGHT follows with 7.7%, but its MP4 only completes each change one frame late and has less detail. All others stay under 2.1%.
- **Result, LANYARD cleaned:** pictures at the same tenth of the 1.9-second rhythm were averaged. Odd and even cycles agree at 0.736, random groups at 0.131 at most, wrong rhythms at 0.253. Such an average predicts a picture of another cycle with a difference of 14.3 levels, the average of all with 15.3, one picture with 17.8.
- **Control:** LANYARD's known case was found, and not in the reverse direction (5.5%).
- **Failed checks:** RETIO did not meet the criterion for a fixed distance (0.3% and 1.1%, where under 1% was required).
- **Could not see:** pictures missing from both copies, and changes under one level.
- **Raw results:** `steps.tsv`, `steps-cut.tsv`, `order.txt`, `clean.txt`, `phase.txt` and `harmonic.txt` in `analysis/held-pictures/`

### Does the first row of JALVINSACH belong to the picture?
By its length, yes; by its content, no. Without it the rest of the picture is unchanged.

**Question:** the first 900 pixels of [[jalvinsach|JALVINSACH]] were posted alone as [[574016]]. What becomes of the picture if they are taken out?

- **Date:** December 25, 2026. **Status:** run once.
- **Inputs:** JALVINSACH's 250,000 frames as WebM; the 700 marks of HARVEST's top row.
- **Method:** the picture is laid out as posted, without 900 pixels and without 1,000. In each case the share of dots under HARVEST's white marks and the column of the grid are measured.
- **Run:** `python3 -B analysis/jalvinsach-first-row/check.py`
- **Result, 900 taken out:** 249.1 rows are left. The marks and the grid stand 100 columns further right and still agree from row to row.
- **Result, 1,000 taken out:** 249 whole rows, and nothing moves.
- **Result, content:** 91% of the first row is lit, against 12% in rows 2 to 29. Its 900 colored pixels lie under the marks as often as chance gives (0.50, where 0.53 of the row is white marks); in rows 2 to 29 it is 0.03.
- **Could not see:** whether the row was written over an earlier first row or added above the picture. Later result: [[test-log-pictures#was-jalvinsachs-first-row-written-over-the-picture-or-added-above-it|the place of the grid makes the first likely]].
- **Raw results:** `analysis/jalvinsach-first-row/check.txt`

### Do LANYARD's pictures change at a fixed distance, return, or follow the sound?
They change ten times a second and pass through similar states about every 1.9 seconds. No link with the sound was found.

**Question:** the picture of [[lanyard|LANYARD]] trembles for 29 seconds. Is there an order in its changes, and does it follow the pulse of the sound?

- **Date:** December 24, 2026. **Status:** run once. The criteria were written before each run. The return of the pictures was first noticed in a list; its test was written afterward, before it was run.
- **Inputs:** two MP4 copies of LANYARD, from the [[archives|archives]] of 2019 and 2023. The raw results call the 2019 copy the player's, which then used it. HULL, UPRIGHT and LOVE from the same archive for comparison.
- **Method:** the average difference between neighboring frames, by remainder of the frame number. Then each picture against every other, and each pixel against itself later. Then the strength of the changes against six measures of the sound, moved along it.
- **Run:** `measure.py`, `more.py`, `thirds.py`, `tens.py`, `course.py`, `sway.py` and `pixels.py` in `analysis/lanyard-page/`
- **Result, copies:** single frames of the two copies differ by 17.8 of 255 levels on average. The 2019 copy holds old pictures, so the 2023 copy is the better one for the picture.
- **Result, distance:** two new pictures are followed by one repeat. All 290 steps that should be new change by at least 11.2 levels, the other 145 by at most 6.1. The 436 frames hold 291 pictures.
- **Result, return:** similar pictures come back after 19, 38, 58, 77, 96 and 115 pictures, or about every 1.9 seconds. The period grows from 1.78 to 1.97 seconds. The clearest passage has 83 pictures.
- **Result, sound:** 81% of the wrong positions fit as well as the right one.
- **Second check:** `coordinator_check.py`, separate code, finds a median change of 0.1 on every third frame and 16 on the others, and peaks of likeness at 19, 38, 54, 77, 96 and 115 pictures. The highest is 0.205, where 200 random orders reach at most 0.034.
- **Control:** HULL gives four frames and UPRIGHT two, as known, and LOVE no distance. With 5% of the changes moved to rises of the bass, the test for the sound found the link in 20 of 20 trials.
- **Failed checks:** the 2019 copy did not meet the criterion for a fixed distance: its best distance, 20 frames, disappeared when the whole pictures that the compression stores at fixed places were left out. A new picture every three frames would have required 80% of the change at one remainder, and it fell on two. The displacement of the whole frame did not show the slow rhythm. One constant period had been expected, and it grows.
- **Could not see:** whether the passages that return are the same pictures, what causes the rhythm, and a link between the sound and the content of a picture.
- **Raw results:** `CHECKS.txt`, `coordinator_check.txt` and the `.txt` file beside each program

### Does HULL's picture change at a fixed number of frames?
The picture changes on every fourth frame. The film was very likely made of about 152 pictures, each shown for four frames.

**Question:** at which frames does the picture of [[hull|HULL]] change?

- **Date:** December 24, 2026. **Status:** run once. The pattern was noticed in the measurements, not predicted.
- **Inputs:** the 609 frames of HULL's WebM file, 30 a second.
- **Method:** the average change of brightness from each frame to the next is measured, and the largest changes are sorted by the number of the frame, divided by 4.
- **Run:** `python3 -B analysis/hull-page/measure.py`
- **Result:** of the 33 changes above 4 of 255 levels, 30 fall on frames 1, 5, 9 and so on, counted from 0. Chance would give about 8.
- **Second check:** `coordinator_check.py`, separate code, finds the same 30 of 33, and 43 of the 50 largest changes. Sorted by 3 or by 5 frames, no place stands out in this way. The average change is 4.3 levels at these frames and at most 0.29 at the others.
- **Could not see:** whether pictures that look alike were different before compression. 99 of the 152 steps show any change.
- **Raw results:** `measure.txt` and `coordinator_check.txt` in `analysis/hull-page/`

### Were rows moved in other pictures, as in JALVINSACH?
No other picture was found in which each row was moved by its own amount. In about twenty pictures shifts of that size are excluded; in the others the test cannot see them. In the strip at the bottom of GOLDEN, the even and the odd rows hold two versions of the same white streaks.

**Question:** the rows of [[jalvinsach|JALVINSACH]] were each moved sideways by up to about 25 pixels. Was this done to other pictures, and do they become clearer when the rows are moved back?

- **Date:** December 24, 2026. **Status:** run once. Criteria were written first; nine later changes are dated in `CHECKS.txt`. The finding in GOLDEN was not foreseen.
- **Inputs:** `analysis/shared-sources/set.npz` without the seasons, JALVINSACH, FOLD, and MOTH's chart. Woven pictures were taken apart.
- **Method:** the shift of each row is found on three quarters of the columns and judged on the fourth. It must beat no shift, 100 other orders of the shifts, and a smooth path, which is what lost frames, a wrong width or slanted lines would give. Columns were tested in the same way.
- **Run:** `sh analysis/moved-rows/run.sh PY WORK`
- **Result, JALVINSACH:** moved (score 9.0, mark 5.0). Without being told the marks of HARVEST, the test finds the known shifts of rows 2 to 44 within 4 pixels in 91 to 95% of the rows. Other orders reach 51% at most. The method was adjusted on this picture, so it is no blind test of the method.
- **Result, others:** none passes all checks. HARVEST's bottom panel passed the first marks (9.6). Its shapes, however, become worse with the shifts found, and its colors are alike 2 pixels to the left and to the right equally, as in a dither.
- **Excluded:** random shifts of up to 25 pixels in BRILL, BRILL 49999, BRINE, LOCK, RELOCK, BROTHER, RAPID, HARVEST, DEPTH, FMI, STRAND, CLEAN, FORM, LOYAL, the lines of FOND, the still picture in DELOCK, Stabilitory Newing's BROTHER and BELT, and three of GOLDEN's panels. MOTH was excluded by a direct calculation.
- **Result, GOLDEN's strip:** the density of bright dots in the even rows and in the odd rows has a likeness of 0.37 to 0.40; the controls give 0.95 and 0.94. The white streaks differ by about 25 pixels in columns 64 to 383 and by 0 to 2 from column 384 on. This is not one shift.
- **Second check of the strip:** `coordinator_check.py`, separate code, takes only the white dots in columns 0 to 399. Even against odd rows gives 0.12. Rows of the same kind give 0.90 (even) and 0.82 (odd). With the odd rows moved by 24 columns the likeness is 0.74.
- **Result, the list:** the 43 known shifts of JALVINSACH are in none of 43 other pictures, forward, backward or with the sign changed. Planted, they were found in all 43.
- **Result, seeds:** 26 thousand million seeds or states of 13 random generators were tried. At most 8 of the 43 shifts agree in a row, as chance gives.
- **Controls:** shifts of up to 5, 10, 25 and 60 pixels were planted in every picture. Made pictures with lost frames, a wrong width or noise were never called moved. Made pictures of slanted lines were called moved when they were.
- **Could not see:** random shifts in BROAD, BRING, FOLD, REVI, MUL, LEE, EL, NIL, CAB, RIA, FOND's bands, Stabilitory Newing's RATE, and GOLDEN's bottom right and second pictures. In dots, shifts under about 25 pixels are often missed. Seeds of more than 32 bits were not searched, except Java's clock times from July 6 to 12, 2016.
- **Correction, December 25, 2026, layout:** BROTHER, and very likely CLEAN, leaned in the set used here. Repeated with [[test-log-pictures#were-pictures-laid-out-wrongly-in-the-set-that-many-tests-used-and-which-answers-change|the corrected layout]], the answer is the same.
- **Raw results:** the `.txt` files in `analysis/moved-rows/`

### What is JALVINSACH's picture made of?
A field of random dots whose density combines three things: a bent bright streak with dark sides, the marks of HARVEST, and a square grid of 12 pixels. The rows of the first two were each moved sideways by up to about 25 pixels. No source was found.

**Question:** can [[jalvinsach|JALVINSACH]] be taken apart into layers, and does one come from a picture held here?

- **Date:** December 24, 2026. **Status:** the moved rows and the grid are proven. The shift of each single row below 44 is an estimate. Criteria were written first; later changes are dated in `CHECKS.txt`.
- **Inputs:** the frame colors of JALVINSACH and HARVEST, and `analysis/shared-sources/set.npz`.
- **Method:** the shift of rows 2 to 44 is read from HARVEST's marks. Lower rows are placed where the rows around them predict them best, with rows 2 to 44 as an anchor. The maps are compared with 41 pictures in 8 turns and 99 sizes.
- **Run:** `sh analysis/jalvinsach-whole/run.sh PY PHOTOS SAMPLES WORK`. The file was put together afterward; its lines were run one by one.
- **Result, rows:** shifts from one half of the dots predict the other half 325 to 338 log units better than no shift. 200 orders of the shifts are at least 212 worse than no shift. The shifts follow no rule in 12 tests, and an even spread from −25 to 25 fits.
- **Second check, rows:** `coordinator_check.py` finds the left and the right border of the streak in each row, from dots that do not overlap. If whole rows were moved, both borders move together. Their correlation is 0.696 in rows 45 to 250; 2,000 shuffles reach 0.285 at most. Made pictures with unmoved rows give 0.007 (0.206 at most), and with moved rows 0.386. The mark, 0.3, was set beforehand.
- **Result, streak:** on dots not used for the shifts, putting back raises the streak from about 22 to 30 dots per 100 pixels and empties the dark bands from about 3 to 1.
- **Result, grid:** the stripes stand at columns 7, 19, 31 and so on. Rows 7, 19, 31 and so on have 13.5 gray dots each, other rows 0.9 to 3.6. The grid was not moved with the rows.
- **Result, levels:** the value 100 marks an area where all dots are dim, not a second set of dots.
- **Result, row 1:** it consists of clean grays, white, dark blue and violet for 900 pixels, and then of black with five white pieces. No line of a picture held matches it.
- **Result, sources:** none. The best is PORT, 50.0; a photograph reaches 50.6 and bent lines drawn by this project 80.3. LOCK has 35.1.
- **Controls:** LOCK planted as dots was put in the right place in 16 of 16 cases, down to a quarter of its strength (40 to 104).
- **Marks elsewhere:** HARVEST's marks, with a free shift in each row, are in no other picture held.
- **Older tests repeated at 1,000 wide:** the weave of rows is gone. None of 20 dithering methods fits. No source of a woven picture was found. About half of the dots on the line from black to white lie in the grid's rows or in ten upright lines of gray dots.
- **Failed checks:** hidden rows of known shift were found in 0.55 and 0.29 of cases (of 22 and 17 rows), where 0.50 was asked. Only 2 of the 16 planted pictures pass the strict mark, because the drawn bent lines score so high.
- **Could not see:** bent copies, small crops, turns other than quarter turns. Without the streak the maps are too weak to show a picture (two halves of the dots agree at 0.36 and 0.37).
- **Correction, December 25, 2026, layout:** BROTHER, and very likely CLEAN, leaned in the set used here. Repeated with [[test-log-pictures#were-pictures-laid-out-wrongly-in-the-set-that-many-tests-used-and-which-answers-change|the corrected layout]], the answer is the same.
- **Raw results:** the `.txt` files in `analysis/jalvinsach-whole/`

### Which composites on the wiki differ from the videos?
Five community pictures besides [[fond|FOND]]'s have red and blue exchanged: [[jalvinsach|JALVINSACH]], [[root|ROOT]], [[574016]], [[fend|FEND]] and the [[numbered-second-channel|numbered videos]]. None is mirrored, turned or inverted.

**Question:** do the flat pictures shown on the wiki have the colors, direction and number of pixels of the videos?

- **Date:** December 24, 2026. **Status:** answered for most pictures; those left open are listed below.
- **Inputs:** the flat pictures of `wiki/gallery.yaml` and of the pages; the colors of 338 videos, decoded again.
- **Method:** each picture was laid on the video by brightness alone, in eight directions, also inverted. The six orders of red, green and blue were then compared at the places found. An exchange counts if another order leads by 0.10 in color likeness, has the smaller difference, and does so in nine of ten strips.
- **Run:** `check.py`, `straight.py`, `numbered.py`, `panels.py`, `others.py`, `rest.py` and `correct.py` in `analysis/composite-check/`

| Picture | Likeness as posted | With red and blue exchanged |
| --- | --- | --- |
| JALVINSACH | 0.010 | 0.978 |
| ROOT, by N25_CT13 | 0.234 | 1.000 |
| 574016 | 0.232 | 1.000 |
| FEND, chart 3 | 0.240 | 0.999 |
| FEND, whole | 0.175 | 0.941 |
| Numbered videos, July 12, 2016 | −0.457 | 0.990 |

- **Incomplete pictures:** BRINE's shows the first 47% of its frames, N* BRILL's 80%, DUAL's 90%, MOTH's the videos 0 to 43. In LOCK, GOLDEN, FOLD and one picture of HARVEST, 6 to 12% of the pixels show a neighboring frame.
- **Label of the colors:** five videos are labeled with the color rule BT.709: NODE, DIFF, GEN, ROOT and AZO 0. For NODE, DIFF and GEN that rule gives impossible colors in 0.9 to 20.4% of the pixels, the older BT.601 in at most 0.1%. ROOT agrees with [[locus|LOCUS]] 12 to 0.98 levels by BT.601 and 6.16 by the label. AZO 0 gives clean text by BT.601 only. This project's files for all five were made again by BT.601; they had been wrong by 2.4 to 7.6 levels on average.
- **DIFF's text:** a wrong color rule was tested as the cause of the [[diff|47 damaged letters]] in DIFF. It is not: the earlier reading had already used BT.601. By that rule the green channel runs from 0 to 255 and still shows no link to the text (`analysis/diff-colours/read.txt`).
- **Controls:** clips of pure color came back right. FOND's known fault and five planted faults were recognized at full size. At 500 pixels wide one of the five was missed, so pictures checked in a reduced size are less certain.
- **Second check:** `lead_check.py`, written separately, compares pictures without fitting. 574016: 0.218 as posted, 0.983 exchanged; ROOT: 0.171 and 0.998. JALVINSACH's first 400 pixels differ from the video by 5.74 levels as posted and by 0.89 exchanged. SLIM and BREADTH, the controls, are right as posted.
- **Rival:** a picture made from another upload could truly have other colors. ROOT also fits LOCUS 12, and the numbered videos hold the same stream as BRINE, whose picture is right. For JALVINSACH, 574016 and FEND only one copy was measured. The originals of FOND, FEND, 574016 and the numbered videos on Tomas F's site have the same fault, so it did not arise on the community's wiki.
- **Changed after looking:** the program that follows the rows was rewritten after 20 pictures, and a rule for neighboring frames was added. Neither changed a verdict on exchanged colors.
- **Consequence for earlier tests:** three programs read one of these pictures. One uses the brightest color, which an exchange does not alter, one tries each color separately, and one only collects pictures. The rest was not traced.
- **Could not see:** exchanges in nearly gray pictures (RAPID, BROAD, COEF, EL, CAB); SECOND, whose video is not held; NIL's combined picture, FORM's joined one and several cut-outs and smoothed pictures.
- **Raw results:** `check.txt`, `straight.txt`, `panels.txt`, `matrix.tsv`; the rules in `CHECKS.txt`

### Pictures that share a source

This test compared every pair of known pictures, 903 in all, to find any that show the same thing. It found the family already known (BRILL, BRINE and the numbered videos) and nothing else that stood out. It missed one true pair, DEPTH and HARVEST, because one of the two is squeezed sideways.

**Question:** do any two pictures show the same thing?

- **Date:** December 23, 2026. **Status:** Repeated at other sizes: all 900 scores identical. **At the same size the numbers did not match**, though the best four pairs are the same.
- **Inputs:** frame colors, pictures, and `analysis/layout/tab.npz`. `gallery.py` and `gallery2.py` turn them into one file of 54 pictures (13.7 MB, not kept). Made again, it is identical.
- **Method:** compare every pair with fine detail counted equally, at every shift, 8 directions, positive and negative. Once at the same pixel size and at 2 to 1, once at 128 pixels in 25 sizes.
- **Run:** `python3 -I analysis/pictures-study/gallery.py viewer/composites viewer/composites/series sources/community-wiki/docs analysis/layout/tab.npz OUT`. Make `brother23.rgb` as in "True sizes", then `python3 -I analysis/log-checks/gallery2.py OUT/gallery.npz brother23.rgb OUT/gallery2.npz`, then `python3 -I analysis/pictures-study/share2.py OUT/gallery2.npz OUT/native.tsv native`, then the same with `scales`, then `sharetable.py` on each
- **Comparisons:** 903 pairs (48,048 maps) at the same size, 900 pairs (614,208 maps) at other sizes.
- **Result:** the known family stands far above the rest: BRILL, BRINE and the numbered videos, and two versions of HARVEST's top left. At the same size, after correction, those score 19 to 53. The next is 5.0 (DEPTH with HARVEST), where luck should reach about 2.0. The weak ones were taken as chance, because they fit at odd sizes and places.
- **Since then:** DEPTH with HARVEST turned out to be real. DEPTH is squeezed sideways, which this test does not allow for. See "Is DEPTH part of HARVEST's picture?" below.
- **Fault in the saved file:** in `sharing-native.tsv`, 9 of the 903 pairs have no score, and 588 others differ from the new run, by up to 4.9. The script as saved now gives all 903. The old file probably came from an earlier version of it. Use the new file.
- **Sizes used:** PORT, RUN, NODE, GEN, CFO, FMI, REVI and STRAND were compared at widths that count repeated frames, HARVEST at 750, and JALVINSACH as one picture, although it is two. FOND, STEM, CULLET, DUAL and BRING were not in the set. [[test-log-pictures#which-pictures-share-a-source-at-their-true-sizes|It was run again since]], with no new pair.
- **Could not see:** turns other than quarter turns, tight crops, bends, or pictures squeezed in one direction.
- **Raw results:** `analysis/pictures-study/sharing-scales.tsv`, and `analysis/log-checks/outputs/sharing-native-again.tsv` for the same size

::evidence analysis/pictures-study/share2.py | the test

### What outlines do LEE's gray areas form?
No verdict. The method accepted 3 of 10 masks made of ellipses as rectangles, one more than its criterion allows, so it was not applied to LEE's own gray areas. The community's fuller picture was confirmed on the way: it agrees with the saved clips and fills 1,862 missing places.

**Question:** what outlines do the areas without color in [[lee|LEE]] form, and are they rectangles on a grid?

- **Date:** December 26, 2026. **Status:** stopped at the controls. LEE's own outlines were not fitted or scored.
- **Inputs:** the 7,653 clips held and two older pictures of 128 × 128 pixels, `LEE_composite.png` by Tomas F and `Lee_combined.png` by the community.
- **Method:** the criteria were written first. Each pixel is gray, colored or undecidable (black, white, pale, missing). The fewest rectangles are fitted to a random half of the decidable pixels and scored on the other half. Made masks at LEE's own 5,115 decidable places, with 1% of the classes exchanged, had to be told apart first.
- **Run:** `analysis/lee-gray/lee_gray.py` with `older`, `select`, `rect`, `ellipse`, `noise`, `outline` and `grid`
- **Result, older picture:** where a clip is held, Tomas F's picture has the same class in 4,076 of 4,076 decidable pixels, with a median difference of 1 level of 255. Moved by one row or column it agrees in 96.3 to 97.2%. The community's picture adds 1,862 places to the clips, 979 of them also in Tomas F's. 6,869 of the 16,384 places remain empty.
- **Control, rectangles:** all 20 made masks of rectangles scored 98.0 to 99.0%, where 97% was required.
- **Failed checks:** at least 18 of 20 free masks had to stay below 97%, and 17 did. Ten masks of smoothed noise scored 92.4 to 93.9%, but ten of ellipses 94.3 to 97.9%, three of them above the criterion. A grid was recognized in 15 of 20 made masks (18 required), and in none of 20 without one. The test whether an outline follows the picture's own brightness recognized 17 of 20 (18 required), with no false alarm in 20.
- **Could not see:** whether the gray areas are rectangles, whether their sides share a spacing, and whether they follow the picture. That they look like tall rectangles rests on the eye. [[test-log-pictures#are-lees-gray-areas-made-of-rectangles-or-of-ellipses|A second test]], which compared rectangles and ellipses directly, also failed its controls. Outlines in white, black or missing areas cannot be seen by any such test.
- **Raw results:** `CHECKS.txt`, `older.txt` and `gate.txt` in `analysis/lee-gray/`

### Are LEE's gray areas made of rectangles or of ellipses?
No verdict. The second method named 17 of 20 made masks of ellipses rightly, where 18 were required, so it was not applied to LEE's own gray areas. It called no made mask by the wrong name: the five it missed came out as undecided.

**Question:** are the areas without color in [[lee|LEE]] put together from upright rectangles or from upright ellipses?

- **Date:** December 26, 2026. **Status:** stopped at the controls, as [[test-log-pictures#what-outlines-do-lees-gray-areas-form|the first test]] was. LEE's own areas were not fitted or scored.
- **Inputs:** the 5,115 places of LEE's picture that can be called gray or colored, from the 7,653 clips held and the community's `Lee_combined.png`. Only the places were used, not their classes.
- **Method:** the criteria were written first. Rectangles and ellipses are fitted to the same mask by the same search, with four sides and a class for each shape, and compared at the same number of shapes. Five times, four fifths of the places are fitted and the last fifth is scored. A kind is named if its score is higher by more than 0.3 points and at least 97.3%, with at most 12 shapes, and if its errors are not gathered: at most 3 times as many pairs of errors within 3 pixels as chance gives. These limits were set on 54 building masks and then left unchanged.
- **Run:** `analysis/lee-gray-2/head_to_head.py` with `build` and `gate`, then `verdict.py`
- **Control, rectangles:** 18 of 20 new masks were named rightly, as required. Two were undecided, because their errors were gathered (3.5 and 5.1 times chance).
- **Failed check, ellipses:** 17 of 20 new masks were named rightly, and 18 were required. Three were undecided: their scores were 96.9 to 97.2%, below the 97.3% required, and in one the errors were also gathered (3.9 times chance).
- **Control, other outlines:** 20 of 20 came out as undecided, where 16 were required: ten masks of rectangles turned by 15 to 75 degrees and ten of smoothed noise.
- **Beside the criteria:** the difference of the two scores alone had the right sign in all 40 masks, +0.7 to +4.7 points for rectangles and -5.7 to -0.4 for ellipses. This was seen after the result and is not a criterion. By that sign alone, turned rectangles and noise would pass for ellipses.
- **Could not see:** whether LEE's gray areas are rectangles or ellipses. That they look like tall rectangles still rests on the eye. The masks hold 1% of exchanged classes, and LEE's own share of errors is not known.
- **Raw results:** `CHECKS.txt`, `building.txt` and `gate.txt` in `analysis/lee-gray-2/`

### Shapes shared by the numbered pictures

Seven series of short clips, named below, each draw a picture. This test compared the shapes in them with one another, with BRILL's picture and with the long videos, and found none in common. The same method does find BRINE inside BRILL, so it can recognize a shared shape.

**Question:** do seasons 16 and 17, CAB, MUL, LEE, EL or RIA share a shape with each other or with the long videos?

- **Date:** December 23, 2026. **Status:** Repeated. All 595 scores identical.
- **Inputs:** the gallery above, `findings/season16-straightened.png` and `season17-straightened.png`, and the clip colors in `analysis/blends/data/` and `analysis/cab-mul/data/` (from list `twitter-clips`).
- **Method:** each picture at most 48 cells wide, lightness only, missing cells ignored, 8 directions, 4 sizes, every shift with 40% overlap.
- **Run:** make the clip pictures with `python3 -I analysis/blends/7_clip_pictures.py analysis/blends/data/clips-EL.npz 70 el.png EL.npz` (RIA at 25, LEE at 128). Add the seasons with `python3 -I analysis/blends/6_gallery.py OUT/gallery.npz findings/season16-straightened.png findings/season17-straightened.png analysis/cab-mul g2.npz`. Then `python3 -I analysis/blends/12_similarity.py g2.npz EL.npz RIA.npz LEE.npz analysis/cab-mul/data/cab_bw.npy analysis/cab-mul/data/meta.npz OUT.tsv`
- **Comparisons:** 595 pairs.
- **Result:** none alike. BRINE inside BRILL comes second of all (0.99), so the method works. First is a chance fit of two unrelated pictures.
- **Could not see:** small details, or shapes in the badly damaged early part of season 16.
- **Raw results:** `analysis/blends/similarity.tsv`

::evidence analysis/blends/12_similarity.py | the test

### Is DUAL GOLDEN's pixels, sorted?

DUAL's colors change smoothly, as if the pixels of another picture had been sorted by color. This test asked whether that picture is GOLDEN, and found that it is not: most of GOLDEN is nearly black, and DUAL has no black at all.

**Question:** are [[dual|DUAL]]'s colors the pixels of [[golden|GOLDEN]] in sorted order?

- **Date:** December 23, 2026. **Status:** Repeated.
- **Inputs:** frame colors of GOLDEN and DUAL 0 to 9.
- **Method:** compare the share of black pixels, and count how often each color is visited. In sorted data, each is visited about once.
- **Run:** `python3 -I analysis/pictures-study/sorted.py viewer/composites/one-offs/golden.rgb viewer/composites/series/dual-*.rgb`
- **Result:** no. 81% of GOLDEN is nearly black (no channel above 15). DUAL's darkest color reaches 42. DUAL returns to each color dozens of times, so it is not sorted either.
- **Could not see:** a sort of GOLDEN after a change of colors.
- **Raw results:** `sorted.txt`, saved again

::evidence analysis/pictures-study/sorted.py | the test

### Do pictures appear when sliding frames are lined up?
No sliding picture was found in eleven other videos. UPRIGHT passes, as it should. The test misses about half of the pictures it was made to find, so its "no" is weak.

**Question:** when frames that slide by a few pixels are averaged, the picture is blurred. For [[upright|UPRIGHT]], mnat's program (`upright.rs`) lines the frames up by half pixels first. [[test-log-pictures#do-other-videos-show-a-standing-picture-when-their-frames-are-stacked-as-redloc-does|The earlier test of stacked frames]] did not. Does a picture appear in other videos of moving patterns once their frames are lined up?

- **Date:** December 25, 2026. **Status:** run once. The criteria were written first.
- **Inputs:** UPRIGHT, LOVE, HULL, RECOVER, LANYARD, CREM, RETIO, WINGSET, REDLOC, PER, DELOCK and CRIMP, up to 600 different frames each. LONE has only 27 different frames and was left out.
- **Method:** each half of a video was lined up by itself, up to 4 pixels each way in half pixels. The two averages were compared. For luck, every frame was first moved by a random multiple of 8 pixels (4 in the smallest frames), ten times. A sliding picture needs a likeness of 0.3, a gain of 0.1 by lining up, and more than luck.
- **Run:** `align18.py` in `analysis/mnat-round18/`
- **Result:** UPRIGHT rises from 0.65 to 0.75, against 0.68 by chance, and passes. No other video does. RECOVER comes nearest, from 0.72 to 0.81 against 0.73, and misses the gain by 0.01. In LANYARD, CREM, WINGSET, PER, DELOCK and CRIMP the halves are alike at 0.91 to 1.00 without lining up: what stands there stands still.
- **Failed checks:** a known picture was hidden 20 times in the 53 different frames of LOVE, sliding at random. It was found 10 times at 0.32 of the strength of the frames and 8 times at 0.10; 18 were asked.
- **Stopped:** the same with the 600 frames of CRIMP. The hidden picture shows there in the plain average already, so lining up gains nothing that the mark could measure.
- **Could not see:** sliding pictures in videos of few different frames, such as LOVE and HULL, slides of more than 4 pixels, and turns.
- **Raw results:** `CHECKS.txt`, `align18.txt`, `align18_plants.txt`, `align18_plants2.txt` and `align18_plants3.txt` in the same folder

### Do other videos show a standing picture when their frames are stacked, as REDLOC does?
None was found that the pages do not already show. The videos of flat colors hold only faint blocks from compression.

**Question:** [[redloc|REDLOC]] shows a drawing of lines when every pixel keeps the brightest value it ever had. Does the same step, tested by halves of the video, show a standing picture in other videos?

- **Date:** December 25, 2026. **Status:** run once.
- **Inputs:** 70 video files: the single videos of all channels and the first parts of the series. Of videos over 40 minutes, 20 minutes from the start and 20 from the middle.
- **Method:** the criteria were written first. The middle color of each frame is taken away. The highest value, the lowest and the mean of each pixel are compared between the two halves. For luck, every stretch of 100 frames is moved by a random multiple of 16 pixels. All pictures were also looked at.
- **Run:** in the project folder: `stack.py OUTDIR`, `stack.py OUTDIR plants`, `sheet.py OUTDIR PNG` and `speckle.py OUTDIR` in `analysis/mnat-round9/`
- **Result:** the clear pictures are those that the frames themselves show, or that are known, as in [[crimp|CRIMP]] and [[delock|DELOCK]]. In videos of flat colors the mean picture consists of blocks of 16 pixels, mostly under 0.1 of 255 levels strong.
- **Result, dots:** in 16 videos of flat colors the places of the light dots were counted. They are slightly uneven in the same way in both halves (likeness up to 0.29, in LOYAL). Once the blocks of the compression are taken off, at most 0.08 is left. No drawing made of dots was found.
- **Control:** REDLOC passes, with 0.38 for the highest value (luck 0.11) and 0.51 for the mean (luck 0.13).
- **Smallest thing:** a word of five letters, laid by this project on flat frames and compressed again, stands at 0.97 in the mean picture if it is 2 levels strong in every frame, and at 0.78 if it is 10 levels strong in one frame of a hundred. At 5 levels in one frame of a hundred it does not stand out.
- **Failed check:** the mark alone was too weak, because flat frames with nothing laid on pass it too. The strength of the picture and a look were therefore added.
- **Later test:** [[test-log-pictures#do-pictures-appear-when-sliding-frames-are-lined-up|the frames of twelve videos were lined up first]], so that a sliding picture is not blurred. None appeared but UPRIGHT's.
- **Could not see:** the parts of long videos that were not read, the later parts of the series, and pictures that are shown for a moment only. ZUFCHO, LIMIT and the nameless video have too few different frames.
- **Raw results:** `CHECKS.txt`, `stack.txt`, `stack-plants.txt` and `speckle.txt` in `analysis/mnat-round9/`

### Is the flicker of CRIMP and RECOVER in any other video?
In none. The 19 frames were found only in CRIMP and RECOVER, among 340 long videos and 22,732 clips from Twitter. The quiet sound under them in CRIMP is also RECOVER's.

**Question:** does the flicker that [[crimp|CRIMP]] and [[recover|RECOVER]] share stand in any other video, as [[handshake|the sound handshake]] does?

- **Date:** December 26, 2026. **Status:** run once. Not found, forward or backward, at the speeds tried and down to a quarter of its brightness. The shared sound: proven.
- **Inputs:** every long video held, 338 and the two joined films of [[depth|DEPTH]], 83,478,072 frames, and the clips of nine Twitter series, 2,273,079 frames. All were decoded again. The stored tables of one color for each frame could not be used, because the flicker changes the average of a frame by 2 levels of 255 at most.
- **The 19 frames:** five pictures, here named A to E, in the order A B C A D C A C C D C C A C B E C D D, at 30 a second. They are frames 0 to 18 of CRIMP and 120 to 138 of RECOVER, equal up to compression (likeness 0.899). They are gray, and at most 18 of 2,500 pixels are clearly lit.
- **Method:** two tests at every frame. The first asks whether the frames that should be equal are equal and the others differ, whatever they show. It also finds the flicker moved, enlarged, turned, inverted or recolored. The second compares the pictures themselves, in their own place. Variants: backward; the first or last ten frames; one frame missing or repeated; every second frame; changes between 20, 24, 25 and 30 frames a second; each frame held 2 to 30 times.
- **Run:** `flicker.py`, `clips.py`, `plant.py`, `summary.py` and `hits.py` in `analysis/flicker/`. Their first lines give the arguments.
- **Pass marks:** the best of 40 false orders of the same frames and of shuffled frames, over all videos.

| Search for the 19 frames | RECOVER | CRIMP | Pass mark | Best other video |
| --- | --- | --- | --- | --- |
| Order | 0.994 | 0.946 | 0.923 | 0.845, FEND 1 |
| Pictures | 0.902 | 0.995 (the pattern itself) | 0.500 | 0.219, CREM |

- **Result:** no other video passes with the pictures, in any variant. By order alone one place passes, in [[azo|AZO]] 2 at frame 132390, with ten frames held 30 times. There frames that should be equal differ more than frames that should differ, so it is not the flicker. The best places in PORT, RUN and NODE, by another maker, are below the marks too.
- **Control:** the flicker of CRIMP or RECOVER was put into pieces of ten other videos, which were compressed again to between 95% and 124% of their own size. 197 of 210 copies were found:

| Planted copies | Found |
| --- | --- |
| Plain, backward, slower, at other frame rates, one frame missing or repeated, first or last ten frames, inverted, at half or a quarter of the brightness, over a still picture | 170 of 170 |
| Moved, turned and enlarged | 10 of 10 |
| At a tenth of the brightness | 9 of 10 |
| Over a moving picture | 6 of 10 |
| Faint, in one color channel | 2 of 10 |

- **Result, sound:** the left channel of CRIMP rises in small unequal steps under the flicker, and so does RECOVER's. From 0.10 to 0.63 seconds the two agree at 0.915 after the common slope is removed, and at 0.958 in the MP4 copies of the 2023 archive, at the same volume (0.998). Backward and upside down reach 0.47 at most. RECOVER plays this sound four times. CRIMP's piece fits best with the third time, which runs under the flicker, but 0.085 seconds earlier than the picture would have it.
- **Result, sound elsewhere:** the same 0.53 seconds were sought in the quiet parts of 149 of the 151 different soundtracks; the other two hold no sound. The best is 0.533, in LIMIT. Backward and upside down reach 0.598.
- **Sound handshake:** neither video holds it (0.29 at most, on a part). CRIMP has the flicker at its start and RECOVER in the middle.
- **Rival:** one film used twice and one program run twice both predict shared pictures. The same irregular steps under them, at the same volume, favor a piece of one finished film or project, but do not prove it.
- **Failed on the way:** a first search for the sound used the whole round of 1.729 seconds. It was stopped after 126 soundtracks, because the round played backward reached 0.93, more than CRIMP itself.
- **Changed after looking:** the comparison of the sound, and the number that rejects the place in AZO 2, were added after the first results.
- **Could not see:** ten frames or every second frame, or a flicker at 20, 24 or 25 frames a second, and each frame held three times, unless they stand in their own place with their own pictures, because chance reaches 0.95 or more in the test of the order. For the same reason, a moved flicker over moving pictures. The short videos of the original series and of BRILL were not searched. A louder copy of the sound, or one at another speed, was not sought.
- **Raw results:** `CHECKS.txt`, `describe.txt`, `marks.tsv`, `hits.tsv`, `strict.tsv`, `planted.tsv`, `videos.tsv`, `steps.txt` and `sounds.tsv` in `analysis/flicker/`

::image analysis/flicker/nearest.png | The 19 frames in CRIMP and RECOVER, and the places in other videos that came nearest by order and by picture. The letters name equal pictures

::image analysis/flicker/left-channel.png | The left channel under the flicker in both videos. The steps come at the same moments

### Is anything laid into single frames of the videos?
Nothing was found. In 84 million frames no single frame holds a word, a drawing or another laid-in shape that could be told from the marks of compression. In 23 videos and series the test could not have shown it.

**Question:** A picture shown for one frame passes unseen and disappears when frames are averaged. Is anything laid into a single frame of any video?

- **Date:** December 25, 2026. **Status:** run once.
- **Inputs:** 445 long videos of all channels and Twitter (84,042,493 frames, second copies included) and all 100,349 short clips held. One recording of 1280 by 720 pixels was left out.
- **Method:** the criteria were written first. Each pixel was compared with the middle color of its frame, with the frame before and with the frame after. The differences were added up over squares of 8 and 16 pixels, over the whole frame, and along thin lines. Each value was measured against the usual spread of the same video, with the full frames of the compression counted apart. Of each video or series at most the 40 frames that stand out most were looked at, 4,391 in all. In videos of flat colors a frame of another color is a pixel of the composite and no find.
- **Run:** `sweep.py`, `clips.py`, `sheets.py`, `plantall.py` and `plantclips.py` in `analysis/mnat-round10/`. Each explains itself in its first lines; `commands.txt` holds the full lines.
- **Result:** the frames show streaks that start at a stray dot, squares and outlines of 4, 8 and 16 pixels, speckled squares, and soft blocks left over from the frame before. All lie on the grid of the compression.
- **Result, rough frames:** some frames of [[locus|LOCUS]], [[clean|CLEAN]] and [[harvest|HARVEST]] are covered with a faint rough pattern. In LOCUS 4 and LOCUS 12 all 40 frames looked at are the ones that close a group with a hidden picture. This is a mean of several frames that the compression stores and never shows. Only 4 of 100 frames near them are of that kind.
- **Control:** 20 words and rings laid in by this project were mixed among the pictures. By their shape 16 were recognized, all 8 rings and 8 of 12 words.
- **Smallest thing:** a word of five letters in one frame is found in 90% of cases from 20 levels of 255 in most parts of LOCUS, in BREADTH and in STEM, from 40 in HARVEST and MOTH, and from 80 in BROAD and GOLDEN. In the short clips of the spoken series 3 to 10 levels are enough in most seasons, 40 in season 12 and BRILL. `sensitivity.tsv` lists each video.
- **Failed checks:** the criterion was 18 of 20 recognized. Stretches of six videos were made anew from flat colors and dots and compressed. Five gave no frame that stands out and one gave 2 against 19 in the video, so the cause of the rough frames is shown by their place, not by making them. In [[broad|BROAD]] 9 and [[node|NODE]] the squares were to be old squares beside one new color in 80% of the frames; this holds in 53% and 59%.
- **Could not see:** weaker or smaller pictures, pictures that stay for more than two frames, and what the compression has erased. Not judged: seasons 19 to 25, the 15 videos that an older list called [[test-log-original#was-there-a-season-26|season 26]], the nameless video, The April 10 series, NIL, OR, ZUFCHO, LIMIT, LOVE, MAX TEND, RECOVER, CRIMP, LANYARD, ⊕RATE, HOLDOUT, RESQEN, NODE and DIFF.
- **Raw results:** `CHECKS.txt`, `sensitivity.tsv`, `frames.tsv` (every frame looked at), `long-videos.tsv`, `hidden-pictures.txt` and the folder `sheets` in `analysis/mnat-round10/`

::image analysis/mnat-round10/frames.png | Above: a word and a ring laid into single frames by this project, then compressed again. The last word was lost in compression. Below: the kinds of frames that stand out most in the videos, with their contrast raised

### Subtracting one long video from another

Two pictures that differ only slightly can hide a third in the difference. This test subtracted 253 pairs of long videos, in six ways each, and no hidden picture appeared.

**Question:** does the difference between two long videos hide a picture?

- **Date:** December 23, 2026. **Status:** Repeatable, and it ran again with one more video.
- **Inputs:** frame colors in `viewer/composites/one-offs/` with over 1,000 frames and more than 5 colors, and BRINE.
- **Method:** six ways of combining each pair: XOR, difference, product, XOR with one reversed, and each reordered by the other's brightness. Then look for a row width the originals do not have.
- **Run:** in WORK/hunt/creator: `python3 -I pairs.py`
- **Comparisons:** 1,518 combinations, which is **253 pairs** × 6. The second run has 276 pairs, 1,656 combinations, because NEO has been added since.
- **Result:** a few weak widths, none a picture.
- **Could not see:** videos over 300,000 frames past that point, and series other than BRINE.
- **Raw results:** the first output was not saved. `pairs.txt`, saved again

::evidence analysis/hunt/creator/pairs.py | the test

### Other pixel orders

A video becomes a picture when its frames are laid out in rows, one pixel each. This test tried 52,909 other orders, such as back-and-forth rows. None gave a new picture, so plain rows remain the only order known to work.

**Question:** do the long videos or the seasons make a picture when filled in another order?

- **Date:** December 23, 2026. **Status:** Repeated. The count is the same. The first output was not saved.
- **Inputs:** frame colors of the one-off videos, and the colors of the seasons.
- **Method:** rows, columns, back-and-forth rows, zigzag, spirals and curves at many widths. Score how alike neighbors are that were far apart in time.
- **Run:** in WORK/hunt/creator: `python3 -I orders.py`
- **Comparisons:** 52,909. Luck alone should reach about 4.7.
- **Result:** no new picture. A few pass 4.7: LONE at 8.2 with back-and-forth rows of 423, and season 16 at 7.2 with rows of 100, which is its known width.
- **Could not see:** orders not on that list.
- **Later result, December 25, 2026:** in [[test-log-original#which-results-rest-on-the-order-of-the-original-series|a better order]] season 16 has 7.5 with rows of 100. Season 4 reaches 5.2 with back-and-forth rows of 990, as shuffled copies do (5.9 at most).
- **Raw results:** `orders.txt`, saved again

::evidence analysis/hunt/creator/orders.py | the test

### Undoing a color blend <span id="undoing-a-colour-blend"></span>

The picture in MUL had a flat color mixed into them. This test looked for the same treatment in every other picture, and only MUL shows it. [[test-log-pictures#five-picture-tests-at-the-true-sizes-with-the-woven-pictures-apart|A later check]] showed that the test recognizes a flat color over gray noise and hardly any other blend, and that it could not measure JALVINSACH and GOLDEN.

**Question:** was a flat color mixed into any picture, as in [[mul|MUL]]?

- **Date:** December 23, 2026. **Status:** Repeated in part. The seasons and MUL gave the same answer with slightly different scores, because the test picks random samples.
- **Inputs:** frame colors, the gallery above, `analysis/layout/tab.npz`, and the clip colors of the Twitter series.
- **Method:** see whether the colors lie on the curve that a blend would give: difference, exclusion, multiply, screen or XOR. Compare with a straight line.
- **Run:** `python3 -I analysis/blends/2_blend_signs.py OUT.tsv NAME=FILE...`, then `python3 -I analysis/blends/3_rank.py OUT.tsv`. How to name files is at the top of the script.
- **Comparisons:** 167 sets of colors × 5 blends.
- **Result:** MUL scores 2.56 (2.52 the second time). Next is season 13 at 1.37, which is just bright primary colors.
- **Could not see:** a blend with a picture instead of a flat color, or one that was compressed heavily afterward.
- **Raw results:** `analysis/blends/blend-signs.tsv`

::evidence analysis/blends/2_blend_signs.py | the test

### Was HARVEST made from DEPTH's public clips, or DEPTH from HARVEST?

DEPTH was posted on Twitter and HARVEST on YouTube, and they show the same picture. This test asked whether one was copied from the public version of the other. The evidence is against both, so the two accounts probably shared a picture that was never published.

**Question:** [[depth|DEPTH]] on Twitter and [[harvest|HARVEST]] on YouTube show the same picture. Could one have been copied from the other?

- **Date:** December 23, 2026. **Status:** The second half was run again with a corrected border.
- **Inputs:** HARVEST's colors, the composite of DEPTH's clips, and the numbers and times of DEPTH's tweets.
- **Method:** the criteria were written first. If HARVEST was made from the clips, its pixels at posts that failed must have been guessed from their neighbors. If the second part of DEPTH, posted in November 2016, was made from HARVEST, it should share HARVEST's rounding better than the first part, posted before HARVEST.
- **Run:** `unposted.py` and `later_half.py`, by the commands in `analysis/reuse-source/run.sh`
- **Result:** neither. Where the neighbors differ (73 pixels), the failed places are no easier to guess than others: 62% are close to a neighbor, against 63%. The two parts of DEPTH agree with HARVEST about equally, before and after the border.
- **Correction:** the first run put the border at DEPTH 13976, where the saved tweet times end. The summer run in fact reached 28512, and only what followed is from November. With the right border, 77% of the summer values and 74% of the November values are within 3 levels of HARVEST, where copies give 88% or 100%. Only 1,610 lit pixels are from November, so this part is weak. Within 1 level the test cannot decide: 56% and 57%, where copies give 10% or 67%.
- **Second run:** `python3 -B analysis/twitter-pages/later_half_again.py WORK`, with the result in `analysis/twitter-pages/later_half_again.txt`
- **Weak spot:** most of the picture there is black. Over all the failed places neighbors guess 93% of pixels, a little more than the 83 to 92% at places that were posted.
- **Could not see:** a private copy passed between two people.
- **Raw results:** `unposted.txt` and `later_half.txt` in `analysis/reuse-source/`

### Is DUAL scattered through GOLDEN?

The 2022 answers said that GOLDEN has pieces of DUAL in it. This test counted pixels of GOLDEN with the color that DUAL has at the same place, and found 345 of them in 218 rows, against 9 pixels in 2 rows on average at wrong positions. The claim is therefore right.

- **Date:** December 23, 2026. **Status:** Repeated. One script used the picture posted in 2022, the other only the videos.
- **Inputs:** `golden.rgb` and `dual-0.rgb` to `dual-9.rgb` in `viewer/composites/`.
- **Method:** take the pixels of [[golden|GOLDEN]] that are colorful and unlike both neighbors. Count those within 6 levels of [[dual|DUAL]]'s point with the same number. Then slide DUAL by 3,000 random amounts.
- **Run:** `python3 -I analysis/dual-lock/check/golden_dual_slides.py`
- **Result:** 345 pixels, in 218 rows and 232 different colors. Slid: 9 pixels in 2 rows on average, and at most 31 rows and 48 colors.
- **Changed after looking:** counting pixels alone was misleading. One slide had 471, all in 28 rows of similar color. So rows and colors were counted too.
- **Raw results:** `golden_dual.txt` and `golden_dual_slides.txt` in `analysis/dual-lock/check/`

### Do other pictures share scattered pixels, and what is the grain?

After DUAL was found scattered through GOLDEN, this test looked for the same between all other pictures, and for the origin of their fine speckle. No other pair was found. The speckle is the same in separate copies of a picture, so it was there before the videos were made.

**Question:** is any picture scattered through another, as [[dual|DUAL]] is through [[golden|GOLDEN]]? What is the speckle, and was it there before the video?

- **Date:** December 23, 2026. **Status:** The pair test was run twice in full, the second time with two pictures corrected. Same answer.
- **Inputs:** 23 pictures at their true size and 21 whose size is not certain, from `viewer/composites/`, the 2022 versions of LOCK, GOLDEN and BRILL, and tomasf's DEPTH. No list of files was made.
- **Method:** the criteria were written first. Take each picture's odd pixels and compare them with every other picture: same number, same row and column, same number from the end. Compare fine detail too. Slide each pair to 1,000 wrong places, and the best ones to up to 100,000. Then measure the speckle, and compare it between copies.
- **Run:** `build.py`, `pairs.py`, `copies.py`, `kinds.py` and `closer.py` in `analysis/speckle/`, with `python3 -I`. How to run each is at its top.
- **Comparisons:** 3,621.
- **Result:** only GOLDEN with DUAL (218, against 33 for the best wrong place), and known copies. The grain is the same in both copies of LOCK, HARVEST and GOLDEN (0.996 to 0.9999), so it was in the pictures before the videos were made. It is of several kinds: LOCK and CFO look like random noise, GOLDEN like dithering, and DUAL has almost none.
- **Changed after looking:** FORM and BRINE were rebuilt. The JPEG test failed its own check and was dropped. The counts of GOLDEN's exact colors and the noise fit for LOCK were added.
- **Could not see:** scattered gray pixels, or pictures with no known size. Small known copies cannot formally pass, because they have too few places to slide to.
- **Raw results:** the `.txt` and `.tsv` files in `analysis/speckle/`

### Are the ten numbered videos really BRINE?

Ten videos of July 2016 have only numbers for titles. This test compared their files with those of BRINE. They are BRINE 0 to 10 without 5, posted again, with 16 bytes different in each file.

**Question:** are the [[numbered-second-channel|numbered videos]] of July 2016 new?

- **Date:** December 23, 2026. **Status:** Repeated. Identical.
- **Inputs:** list `numbered-brine`, 28 files.
- **Method:** compare the picture and sound inside each file with [[brine|BRINE]]. Then compare the community's picture of them with the videos.
- **Run:** in the project folder, `python3 -I analysis/numbered-brine/streams.py`, then `compare.py` and `community_colours.py`
- **Result:** no. All ten are exactly the same as BRINE 0 to 10 without 5. Only 16 bytes differ in each file. The two uploads of BROTHER 2 are the same too. Swapping red and blue explains the community's odd colors.
- **Could not see:** the files as they were uploaded, before YouTube converted them.
- **Raw results:** `analysis/numbered-brine/`

### Is DEPTH part of HARVEST's picture?

Community members had seen in 2016 that DEPTH looks like the top of HARVEST. This test measured the likeness, and found 0.845 at the top of HARVEST against 0.431 at the best wrong place. DEPTH is part of HARVEST's picture.

- **Date:** December 23, 2026. **Status:** Repeated. Identical, the last time during the audit.
- **Inputs:** the community's composite of [[depth|DEPTH]], and the frame colors of [[harvest|HARVEST]].
- **Method:** stretch one to fit the other and compare the brightness. Then do the same mirrored, turned, and slid out of place 40 times.
- **Run:** `python3 -I analysis/families/depth_harvest.py`
- **Result:** 0.845, over HARVEST's first 162 rows. The best wrong position gives 0.431.
- **Since then:** the overlap is exact. DEPTH is [[depth|the top 172 rows of HARVEST less every 15th column]]; 162 rows was the best fit of a stretched picture.
- **Could not see:** the part of DEPTH that nobody saved.
- **Raw results:** `analysis/families/depth_harvest.txt`

### Does CRIMP fit the middle of DELOCK?

This test asked whether CRIMP's picture is the middle part of DELOCK's. CRIMP fits no better than chance: 23 of 70 other pictures fit as well.

- **Date:** December 23, 2026. **Status:** Repeated, same script.
- **Inputs:** CRIMP, DELOCK, Lukidot's overlay of the two, and 70 other pictures.
- **Method:** the criteria were written first. Read the place and size from Lukidot's overlay, then compare with every other place, sizes 0.5 to 2, turned and mirrored copies, and 70 other pictures.
- **Run:** `python3 -I analysis/families/lock-links/crimp.py`
- **Result:** no. Likeness at that place is 0.105, against 0.329 elsewhere at the same size. 23 of the 70 other pictures fit as well as CRIMP's best, or better.
- **Could not see:** a match of only a few chosen lines.
- **Raw results:** `analysis/families/lock-links/crimp.txt`

### Is DELOCK in UPRIGHT?

Kai45 and tukkek had noticed that UPRIGHT seems to repeat DELOCK's grid like a tile. This test measured the fit, and DELOCK fits far better than any other picture. One planned check failed, so the decision rests partly on stripes that can be seen to match.

- **Date:** December 23, 2026. **Status:** Rounds one and three repeated, same scripts.
- **Inputs:** UPRIGHT, DELOCK and 70 other pictures.
- **Method:** the criteria were written first. Line up UPRIGHT's frames, average them, and compare with DELOCK repeated as a tile. Controls: slid, turned and mirrored copies, and 70 other pictures.
- **Run:** `upright.py`, `upright2.py` and `upright3.py` in `analysis/families/lock-links/`, with `python3 -I`
- **Result:** a strong fit, 0.726, against 0.474 for the best turned or mirrored copy and 0.301 for the best other picture. It took three rounds: the first assumed the wrong size, the second stopped too short.
- **Failed check:** 12 of DELOCK's 14 loose line ends are right, but 69 of 9,879 wrong places did as well.
- **Decided by eye:** it is called proven because the stripes can be seen to match, not because every mark was met.
- **Raw results:** `upright.txt`, `upright2.txt` and `upright3.txt` in the same folder

### Can DUAL's solid be written as two height pictures?
Not exactly. In two small areas, 95 square levels or 0.3% of DUAL's outline, a line from front to back meets two separate pieces, 24 and 35 levels apart. Ten made solids of two height pictures gave no such area. Elsewhere no second piece was found at all three cube sizes; gaps thinner than about 10 levels cannot be judged.

**Question:** can [[dual|DUAL]]'s solid be written as two height pictures, one seen from the front and one from the back?

- **Date:** December 26, 2026. **Status:** run once; the last step was run twice with the same numbers. The criteria were written before anything new was measured on DUAL.
- **Inputs:** `analysis/dual-layers/dual-raw-769x769.png`, DUAL's 591,361 points.
- **Method:** between two height pictures, every line along blue meets the solid once. The solid was rebuilt from cubes of 3, 4 and 5 levels, as in [[test-log-colours#are-duals-points-dithered-between-layers|the test for dithering]], and the pieces met by each line were counted. An area counts if two or more pieces are met at all three sizes, more than 6 levels from the outline, over at least 36 joined square levels.
- **Made solids:** ten stacks of about 17 separate pieces in DUAL's four layers, with thicknesses taken from DUAL's own pieces, and ten two-relief solids, which are the same stacks with every line filled from front to back. All were cut into triangles of DUAL's density, listed in DUAL's order and given the errors of a video.
- **Run:** `sh analysis/dual-two-reliefs/run.sh SCRATCH PYTHON`
- **Result:** DUAL has 95 square levels, in areas of 38 and 57. The largest of the ten two-relief solids has 0. By the criterion the two-picture form is refused. The outline of DUAL covers 34,348 square levels, of which 27,621 lie far enough inside to be judged.
- **The two places:** at red 89 to 99, green 215 to 219, one part lies at blue 80 to 88 and the next at 112 to 120. At red 115 to 127, green 96 to 104, the back of the solid lies at blue 65 to 77 and a further part at 112 to 120. The rear parts reach beyond these areas and hold 3,864 and 952 different points.
- **Control:** nine of the ten stacks were refused as well, where eight were asked, with 169 to 4,469 square levels. One stack gave 0. A solid made from DUAL's own first and last surface gave 0. Along red and green, the wrong directions, all ten two-relief solids have 1,698 to 5,286 square levels, and DUAL has 3,565 and 6,241.
- **Added after the result:** with the cubes begun at 12 other places DUAL has 95 to 255 square levels, and the ten two-relief solids have 0 each time. At single cube sizes of 3, 4 and 5 levels, away from the outline, DUAL has 1,931, 1,212 and 552 square levels with two or more pieces. The two-relief solids have at most 791, 436 and 418, so thinner gaps than those counted are probably present in DUAL too.
- **What it does not decide:** DUAL has less double area than any of the nine refused stacks, and one stack had none. The test therefore excludes two height pictures as an exact and complete form, and does not show that DUAL was made of separate shapes. Two height pictures with a few small parts added behind them would agree with it.
- **Changes to the plan:** a fit on five videos and a score on the other five was planned and left out, because the list is sorted by boxes and each video holds a different part of the object. A fit on every second triangle was used instead. It tells little: 8.0% of DUAL's other points lie more than 6 levels inside the two pictures, against 8.4 to 11.7% in the two-relief solids and 14.9 to 19.7% in the stacks.
- **Short cut:** the video errors of 20 lists were calculated from stretches that were really sent through a video. One pair was sent whole as a check. The stack gave 587 square levels instead of 442, a difference of 145 where 147 was allowed, and the two-relief solid 0 both times. The made video has larger errors than YouTube's; with errors 0.55 times as large the same nine stacks are refused.
- **Could not see:** gaps under about 10 levels, gaps within 6 levels of the outline, and hollows closed on all sides. Two height pictures seen along a direction slightly different from blue were not tested.
- **Raw results:** `CHECKS.txt`, `planted.tsv`, `whole.txt`, `dual.txt` and `look.txt` in `analysis/dual-two-reliefs/`

::image analysis/dual-two-reliefs/double-places.png | Left: DUAL's near side, nearer parts brighter, with the two double places in orange. Right: cuts through both, seen from above, with the near side at the top. In the shaded stretches a separate part lies behind the first, with nothing between them

::evidence analysis/dual-two-reliefs/dual.py | the gate, the measure on DUAL and the answer
::evidence analysis/dual-two-reliefs/common.py | the made solids, the sampling, the video errors and the measure

### Is DUAL the LOCK picture in 3D?

DUAL is a three-dimensional shape in layers, and by eye its walls resembled LOCK. This test asked whether DUAL is LOCK's picture turned into height. LOCK did no better than a scrambled LOCK, so there is no sign of it.

- **Date:** December 23, 2026. **Status:** Repeated in part. LOCK on DUAL and one shape made on purpose were run twice in the first test, with the same scores.
- **Inputs:** list `dual-lock`, 53 files. LOCK as posted in 2022, DUAL 0 to 9, up to 26 other pictures, and five other videos as shapes.
- **Method:** (1) compare LOCK's brightness, colors and edges with DUAL's depth and relief from 400 directions, at 36 turns, 8 sizes, both mirror images and every shift. (2) Compare LOCK's edges with DUAL's upright walls. (3) The same, allowing stretch and slant. (4) Fit LOCK to DUAL as a height surface. Compare with other pictures, LOCK with its rings turned at random, and shapes made from LOCK on purpose.
- **Run:** `sh analysis/dual-lock/run.sh OUT`. It takes several hours.
- **Result:** no match. Best score 0.781, against 0.782 for a scrambled LOCK and 0.928 for an unrelated picture. On the walls, 0.483 against 0.578 and 0.636. Shapes made from LOCK scored 0.79 to 0.98 and 0.65 to 0.78, even with 70% random blades.
- **Changed after looking:** tests 2 and 3 were added after DUAL's walls looked like LOCK by eye. The criterion for a pass set beforehand was too strict: a copy made on purpose would have missed it too.
- **Could not see:** LOCK bent, cut up, tightly cropped, more than about 70% hidden, or used as anything but height.
- **Raw results:** `analysis/dual-lock/results/`, and `plan.txt` for the plan and its changes

### Does BROTHER share anything with LOCK?

Beb-0, a community member, suggested that BROTHER and LOCK overlap. This test compared BROTHER with LOCK and with every other picture. About half of the other pictures fit BROTHER better than LOCK does, so there is no sign of a link.

- **Date:** December 23, 2026. **Status:** Repeatable. Run once. The criterion for a pass was written first, in `CHECKS.txt`.
- **Inputs:** BROTHER at 512 × 512, LOCK from the video, the 2022 version of LOCK, and 65 control pictures from `viewer/composites/` (16 are quarters of four large ones).
- **Method:** compare brightness and edges, whole and in half-size pieces, at every place, 38 sizes, 8 turns and mirrors. Every control gets the same search. The real pair must beat them all.
- **Run:** `prep.py`, `search.py main 0 2` and `main 1 2`, then `judge.py`, all with `python3 -I` in `analysis/families/brother-lock/`. For all pairs, `search.py all 0 2` and `all 1 2`, then `allpairs.py`.
- **Result:** no. BROTHER with LOCK comes 31st of 66 in BROTHER's row and 36th in LOCK's. Known copies came first: RELOCK for LOCK, and a BRINE piece for the large BRILL picture.
- **All pairs:** 1,275, at a coarser size. None stands out.
- **Could not see:** Beb-0's own overlay, faint layers, bent copies, turns other than quarter turns, or shared pieces much smaller than half a picture.
- **Correction, December 25, 2026, layout:** BROTHER leaned in this test. With [[test-log-pictures#were-pictures-laid-out-wrongly-in-the-set-that-many-tests-used-and-which-answers-change|the corrected layout]], LOCK comes 28th of 66 instead of 31st, and BROTHER stays 36th in LOCK's row.
- **Raw results:** `result.txt` and `allpairs.txt` in `analysis/families/brother-lock/`

## Moved to other pages

This page formerly held these entries as well, and old links to them lead here.

<span id="sizes-and-shapes"></span><span id="pictures-with-videos-missing"></span>[[test-log-sizes|Sizes and missing videos]]:

- <span id="true-sizes"></span>[[test-log-sizes#true-sizes|True sizes]]
- <span id="the-tiny-text-in-harvest-and-golden"></span>[[test-log-sizes#the-tiny-text-in-harvest-and-golden|The tiny text in HARVEST and GOLDEN]]
- <span id="el-is-70-wide"></span>[[test-log-sizes#el-is-70-wide|EL is 70 wide]]
- <span id="how-wide-are-the-third-channels-pictures"></span>[[test-log-sizes#how-wide-are-the-third-channels-pictures|How wide are the third channel's pictures?]]
- <span id="true-sizes-on-the-third-channel"></span>[[test-log-sizes#true-sizes-on-the-third-channel|True sizes on the third channel]]
- <span id="which-other-videos-have-a-round-size"></span>[[test-log-sizes#which-other-videos-have-a-round-size|Which other videos have a round size?]]
- <span id="checking-the-sizes-against-the-2022-pictures"></span>[[test-log-sizes#checking-the-sizes-against-the-2022-pictures|Checking the sizes against the 2022 pictures]]
- <span id="how-wide-is-stem"></span>[[test-log-sizes#how-wide-is-stem|How wide is STEM?]]
- <span id="are-stems-groups-of-frames-squares"></span>[[test-log-sizes#are-stems-groups-of-frames-squares|Are STEM's groups of frames squares?]]

<span id="dots-weaves-and-copied-columns"></span>[[test-log-dots|Dots and woven pictures]]:

- <span id="are-the-dots-in-golden-harvest-and-jalvinsach-dithering"></span>[[test-log-dots#are-the-dots-in-golden-harvest-and-jalvinsach-dithering|Are the dots in GOLDEN, HARVEST and JALVINSACH dithering?]]
- <span id="which-videos-have-dots-and-were-they-there-to-make-files-differ"></span>[[test-log-dots#which-videos-have-dots-and-were-they-there-to-make-files-differ|Which videos have dots, and were they there to make files differ?]]
- <span id="what-are-the-dots-in-brill-videos"></span>[[test-log-dots#what-are-the-dots-in-brill-videos|What are the dots in BRILL videos?]]
- <span id="the-dots-in-mwires-picture-of-lost-brill-videos"></span>[[test-log-dots#the-dots-in-mwires-picture-of-lost-brill-videos|The dots in MWire's picture of lost BRILL videos]]
- <span id="which-other-pictures-are-two-woven-together"></span>[[test-log-dots#which-other-pictures-are-two-woven-together|Which other pictures are two woven together?]]
- <span id="how-were-duals-rows-turned-into-goldens-stripes"></span>[[test-log-dots#how-were-duals-rows-turned-into-goldens-stripes|How were DUAL's rows turned into GOLDEN's stripes?]]
- <span id="are-the-other-woven-in-pictures-made-from-pictures-we-hold"></span>[[test-log-dots#are-the-other-woven-in-pictures-made-from-pictures-we-hold|Are the other woven-in pictures made from pictures we hold?]]
- <span id="what-do-the-halves-of-fond-and-jalvinsach-look-like-in-3d"></span>[[test-log-dots#what-do-the-halves-of-fond-and-jalvinsach-look-like-in-3d|What do the halves of FOND and JALVINSACH look like in 3D?]]
- <span id="is-each-row-of-fond-worked-out-from-the-row-above"></span>[[test-log-dots#is-each-row-of-fond-worked-out-from-the-row-above|Is each row of FOND worked out from the row above?]]
- <span id="are-the-dots-in-stabilitory-newings-hidden-pictures-dithering"></span>[[test-log-dots#are-the-dots-in-stabilitory-newings-hidden-pictures-dithering|Are the dots in Stabilitory Newing's hidden pictures dithering?]]

<span id="lock-frame-by-frame"></span><span id="single-videos"></span>[[test-log-single-videos|LOCK and other single videos]]:

- <span id="do-locks-dark-and-bright-runs-come-from-the-picture"></span>[[test-log-single-videos#do-locks-dark-and-bright-runs-come-from-the-picture|Do LOCK's dark and bright runs come from the picture?]]
- <span id="is-anything-left-in-locks-frames-besides-the-picture"></span>[[test-log-single-videos#is-anything-left-in-locks-frames-besides-the-picture|Is anything left in LOCK's frames besides the picture?]]
- <span id="which-picture-pixel-does-each-lock-frame-show"></span>[[test-log-single-videos#which-picture-pixel-does-each-lock-frame-show|Which picture pixel does each LOCK frame show?]]
- <span id="the-june-2022-lock-holds-unseen-pixels"></span>[[test-log-single-videos#the-june-2022-lock-holds-unseen-pixels|The June 2022 LOCK holds unseen pixels]]
- <span id="could-the-2022-pictures-have-been-forged"></span>[[test-log-single-videos#could-the-2022-pictures-have-been-forged|Could the 2022 pictures have been forged?]]
- <span id="do-brothers-edges-join-when-it-is-tiled"></span>[[test-log-single-videos#do-brothers-edges-join-when-it-is-tiled|Do BROTHER's edges join when it is tiled?]]
- <span id="delocks-still-picture"></span>[[test-log-single-videos#delocks-still-picture|DELOCK's still picture]]
- <span id="is-there-a-message-in-the-xor-of-fond"></span>[[test-log-single-videos#is-there-a-message-in-the-xor-of-fond|Is there a message in the XOR of FOND?]]
- <span id="is-sqens-picture-cut-in-half"></span>[[test-log-single-videos#is-sqens-picture-cut-in-half|Is SQEN's picture cut in half?]]
- <span id="is-a-picture-hidden-in-blacker-than-black"></span>[[test-log-single-videos#is-a-picture-hidden-in-blacker-than-black|Is a picture hidden in "blacker than black"?]]
- <span id="bering"></span>[[test-log-single-videos#bering|BERING]]
