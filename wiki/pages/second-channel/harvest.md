---
title: HARVEST
finds: [quebec, la grande 4, reservoir, satellite, satellite picture]
family: Pictures
families: [harvest-family]
tags: [HARVEST picture, one pixel per frame, two pictures in one, text in a picture, speech, voice says letters or numbers, known song, computer file as sound, handshake, sound used again, Blender, found by the community, first published by mnat, in the 2022 answers]
summary: A video of 9 hours 43 minutes whose frames are the pixels of one picture, 700 × 700. The picture holds a sentence from Wikipedia's article on art, a reservoir in northern Quebec seen from above, and a row of marks also used in JALVINSACH. The subjects of the other panels are unknown. The soundtrack replays two recordings, one of them with the sound of the video REDLOC, slowed down.
date: 2016-10-10
group: second
state: solved
subject: subject of most panels unknown
shows: "Several panels, among them a line about art and a reservoir from above, 700 × 700"
channel: "[[second-channel|Second channel]]"
length: "9:43:20"
sources: [HARVEST]
was: [harvest-pattern]
evidence:
  - analysis/harvest-page/v2/claims.tsv | each statement of this page and how it was checked, December 25, 2026
  - analysis/harvest-page/v2/figures.py | draws the sentence, the panel beside the satellite picture, the marks and the colored rows
  - analysis/fresh-reader/harvest_picture_frames.py | reads the video again: one color for each frame, and the stray dots
  - analysis/fresh-reader/harvest_picture_by_hand.py | the main results, repeated from the words of the page alone
  - analysis/fresh-reader/harvest_picture_by_hand.txt | its results
  - analysis/fresh-reader/harvest_picture_settings.py | the same with the settings now given on the page
  - analysis/fresh-reader/harvest_picture_settings.txt | its results
  - analysis/fresh-reader/harvest_picture_typeface.py | the sentence in ten typefaces
  - analysis/fresh-reader/harvest_picture_typeface.txt | its results
  - analysis/harvest-place/CHECKS.txt | the search for the place of the bottom panel: marks, additions, results
  - analysis/harvest-place/land.txt | the comparison on dry land only
  - analysis/harvest-place/coordinator_check.txt | the place checked by separate code
  - analysis/harvest-sound-page/drawings.py | draws the plan of the soundtrack
  - analysis/harvest-page/CHECKS.txt | the tests repeated for this page, with their marks set beforehand
  - analysis/harvest-page/frames.py | reads the video again, and tests the repeated frames
  - analysis/harvest-page/frames.txt | its results
  - analysis/harvest-page/width.txt | the row length, before and after the repeats are removed
  - analysis/colour-text/tiny_text.txt | the sentence against 60 others, at the true width
  - analysis/harvest-page/textfit.txt | an earlier run, with the repeated columns
  - analysis/fresh-reader/harvest_sentence_by_hand.txt | the sentence against ten others, by separate code
  - analysis/art-versions/direct.txt | 37 forms of the sentence, drawn directly at 5 to 7 pixels
  - analysis/art-versions/versions.tsv | all versions of Wikipedia's article from 2014 to the posting
  - analysis/fresh-reader/harvest_sentence_end.txt | the end of the line, and its punctuation
  - analysis/fresh-reader/golden_harvest_by_hand.txt | the picture and its row length, measured again
  - analysis/harvest-page/top_row.txt | the marks of row 1, tested as text without the repeats
  - analysis/mnat-repo/pictures/CHECKS.txt | the turned copy in the top left panel: marks, outcomes
  - analysis/mnat-repo/pictures/turned2.txt | the search over every angle
  - analysis/mnat-repo/pictures/turned3.txt | the exact fit
  - analysis/mnat-repo/pictures/turned_fig.txt | the control and the seam
  - analysis/harvest-page/figures.py | draws the numbered picture, the frames and the plan of the soundtrack
  - analysis/turnable/models.py | makes the views that can be turned
  - analysis/harvest-stripes/CHECKS.txt | the search for the striped rectangle by brightness alone: marks, faults, outcome
  - analysis/harvest-stripes/stripes.py | the search, with its known case and planted pieces
  - analysis/harvest-stripes/harvest.txt | its results for HARVEST
---
HARVEST is a video of 9 hours, 43 minutes and 20 seconds, posted on the [[second-channel|second channel]] on October 10, 2016. It shows one nearly plain color after another. Each color is one pixel, and written in rows from left to right the pixels form a [[composites|composite]], a picture of 700 × 700, which is divided into panels. The soundtrack has [[harvest-sound|a page of its own]].

::image analysis/harvest-page/numbered.png | The whole picture of 700 × 700 pixels, enlarged twice, with numbers and blue outlines added by this project. The first pixel is at the top left, and the video fills one row every 50 seconds

Three parts of the picture have been read or named, and the subjects of the others are unknown:

| Result | Certainty |
| --- | --- |
| A line of tiny letters contains [a sentence from Wikipedia's article on art](#the-sentence-about-art) | Proven, apart from single letters |
| The bottom panel shows [the shore of the reservoir La Grande 4](#the-reservoir) in northern Quebec, from above | Proven. The satellite picture used is unknown |
| The 700 black and white marks of the top row [return in the last row, and as a mask in the video JALVINSACH](#marks-in-the-top-row) | Proven. Their meaning is unknown |

::video one-offs/harvest | HARVEST, a video of quickly flashing colors with a harsh sound ([original link](https://youtu.be/Zi0Xvn2AeFc))

## The picture

Rows and columns are counted from 1. The terms for the degrees of certainty are [[how-this-project-works#degrees-of-certainty|defined on a page of their own]].

| Part | Place | What is known | Certainty |
| --- | --- | --- | --- |
| Whole picture | 700 × 700 | [Every 15th frame repeats the one before](#from-video-to-picture) and is left out | Proven |
| 1. Top row | Row 1 | 370 white pixels and 330 black. [The same marks are a mask in JALVINSACH](#marks-in-the-top-row). Not read | The reuse is proven. Meaning unknown |
| 2. Striped rectangle | Rows 39 to 138, columns 35 to 152 | [100 rows, each nearly one color](#the-striped-rectangle). Members of the community call it the "flag" | Visible in the picture. Purpose and source unknown |
| 3. Top left panel | Rows 2 to 321, columns 1 to 373 | [Two pictures](#the-two-pictures-at-the-top-left), interleaved. The second is the first with a copy of itself, turned by about 20 degrees | Two pictures: proven. The turned copy: very likely. The subject is unknown |
| 4. Top right panel | Rows 2 to 324, columns 374 to 700 | Groups of red and white dots on black | Visible in the picture. Called invented islands in the 2022 answers |
| 5. Line of text | Rows 291 to 297, columns 379 to 700 | [A sentence of 131 characters](#the-sentence-about-art) from Wikipedia | Proven, apart from single letters |
| 6. Colored rows | Rows 325 and 326, and 627 to 629 | [Pixels of pure bright colors](#further-details-of-the-picture), above and below the bottom panel | Visible in the picture. Purpose unknown |
| 7. Bottom panel | Rows 327 to 626, all columns | [The shore of the reservoir La Grande 4](#the-reservoir), from above | Proven. The picture used is unknown |
| 8. Slanted line | Lower right, across the bottom panel and the right-hand strip | A pale band, partly covered by the specks | Visible in the picture. Purpose unknown |
| 9. Right-hand strip | Rows 327 to 626, columns 633 to 700 | The specks continue without the black areas. The strip lies over the same landscape | Visible in the picture. The cause of the difference is unknown |
| 10. Dark bands | Rows 630 to 699 | Rows of nearly one color, green to brown. [Two sheets of small squares in 3D](#in-3d) | Proven for the sheets. The squares, and Blender's Remesh as the program: very likely. What they show is unknown |
| 11. Last row | Row 700 | [Row 1 turned by 180 degrees](#marks-in-the-top-row), with the colors swapped and in dark yellow | Proven. Purpose unknown |

It is proven that rows 1 to 172 had been posted before. They are also the picture of [[depth|DEPTH]], a series of about 30,000 two-second videos on Twitter, each showing four pixels, which began in June 2016 ([both on the timeline](/wiki/timeline-viewer#2016-06-10/2016-12-01&only=depth,harvest)). All 118,988 pixels that can be compared agree within 13 of 255 levels[@3]. Of the 35,339 that are not black, at most 8.7% do so in 200 wrong positions. [[harvest-family|The two are compared on their own page]].

A pixel is called **lit** if red, green or blue is above 50 of 255 levels, unless another limit is given.

## From video to picture

The saved video has 525,000 frames, or single images, of 50 × 50 pixels, at 15 a second. Each frame is one color, apart from a few stray dots (5 in a typical frame) and small errors of compression, and stands for one pixel of the picture. Its color is taken as the median, or middle value, of its 2,500 pixels, for red, green and blue separately.

Before the repeated frames are removed, a row has 750 frames. This was [[composites#finding-the-width|measured from the colors]], because at the right length each pixel stands above one that resembles it. For every length from 100 to 1,600, the brightness of each frame was compared with that of the frame one row later. The [[words#term-match-correlation-or-likeness|likeness]] is highest at 750, with 0.645. At 749 it is 0.629, at 751 it is 0.611, and away from 750 and its multiples 0.555 at most[@1].

One column in 15 repeats the column before it, namely the 50 columns 9, 24, 39 and so on. Their colors differ from the column before by 0.2 levels or less on average, whereas the next most similar column differs by 15. Without them the picture is 700 wide and 700 high, and the best row length is 700.

The frame at 2:05:24.5 may serve as an example. Counted from 1, it is number 112,869. Since 112,869 is 150 × 750 + 369, it belongs to row 151, column 369, and since 369 is 9 plus 24 × 15, it is a repeat. The frame before it, in column 368, is a true pixel. After 24 repeats before it in the row are left out, it stands in column 344.

::image analysis/harvest-page/frames.png | Six frames from row 151. The third is the frame of the example, number 112,869, and has the same stray dots as the second

The repeats were very likely caused by a change of speed. The picture was sent at 14 pixels a second and saved at 15 frames a second, so that one frame in 15 had to be shown twice. At 14 a second, 490,000 pixels last 35,000 seconds, the exact length of the video. The alternative, a picture stretched from 700 to 750 columns, gives the same columns and the same length, but in that case each frame would have its own stray dots, provided that the dots were added frame by frame. In fact the repeats share practically all their dots with the frame before, and other neighbors 0.4%[@2]. [[true-sizes|Other pictures with repeated frames]] were corrected in the same way.

<details class="data" markdown="1"><summary>How the dots were compared, a repetition with a second program, and the picture before the repeats are removed</summary>

- **Dots.** A dot is a pixel more than 60 levels from the middle value of its frame. Only pairs of neighboring frames that both have at least three dots were used. The dots common to both were divided by the smaller of the two numbers. The share is 1.000 in 28,468 repeats and 0.004 in 331,868 other pairs.
- **Repetition.** [A program](/wiki/file/analysis/fresh-reader/harvest_picture_by_hand.py) written only from the words of an earlier version of this page, which reads the video again, gives 0.647, 0.630, 0.612 and 0.556 for the likeness, the same 50 columns and the same shares ([output](/wiki/file/analysis/fresh-reader/harvest_picture_by_hand.txt)).

::composite one-offs/harvest@750 | The picture as saved, 750 to a row, with the repeats. Other row lengths can be tried in the viewer

</details>

The first composites were made by hellajt and Tomas F. hellajt's was [posted by Fiddlerblue](https://www.reddit.com/r/UnfavorableSemicircle/comments/56s10e/harvest/) on October 11, 2016[@4]. The saved file of Tomas F's is dated October 13, so hellajt's is the first known. On October 12 Yam0048 [noted](https://www.reddit.com/r/UnfavorableSemicircle/comments/571uqs/) that DEPTH is included in HARVEST. On Discord this had been noticed on October 11, while the first composite was being posted: "[top half is DEPTH](https://discord.com/channels/193619269794267137/193619269794267137/235257014610165762)," wrote a user whose account has since been deleted, and yam00 added that "[there's actually more of the image](https://discord.com/channels/193619269794267137/193619269794267137/235267896920637441)." On October 13 yam00 saw that some columns of the picture [are duplicated at regular distances](https://discord.com/channels/193619269794267137/193619269794267137/236244734224367622).

## The sentence about art

<span id="art-is-a-diverse-range-of-human-activities"></span>Tomas F found and read a line of tiny writing at the bottom of the top right panel (part 5) by October 16, 2016. A user named tomasf had [pointed it out on Discord](https://discord.com/channels/193619269794267137/193619269794267137/235932770940092419) on October 13 and [named Wikipedia's article on art](https://discord.com/channels/193619269794267137/193619269794267137/235935820383518721) twelve minutes later. The letters are black, and only their outline is drawn, in gray or green. The line is 7 pixels high and holds:

> Art is a diverse range of human activities in creating visual, auditory or performing artifacts – artworks, expressing the author's

At 2.5 pixels to a letter, most letters cannot be recognized singly. The reading was therefore tested as a whole, by comparing the line with the sentence drawn at the same size:

::image analysis/harvest-page/v2/sentence.png | The line in HARVEST, brightened, in gray and green, and below it the sentence as drawn by this project, in orange. Both are enlarged and divided into four pieces, with words beneath to show where each one stands

For the test, the sentence is drawn in the typeface DejaVu Sans at a size of 5 pixels, where it is 323 pixels long. Pixels with more than 60 of 255 levels count as letters, and those that touch a letter above, below, left or right form its outline. In the picture, every pixel above 25 levels in rows 289 to 300 and columns 379 to 700 counts as a mark. The average of each row is subtracted from both, because all writing has more marks in some rows than in others. The drawing is then tried at every position a few pixels around, and the best likeness is kept.

| Text drawn | Likeness |
| --- | --- |
| The sentence as given above | 0.668[@5] |
| With a semicolon in place of the comma | 0.665 |
| "artifacts (artworks), expressing", Wikipedia's wording from June 21, 2016, on | 0.489 |
| 200 sentences of random words with the same lengths, punctuation and spaces | 0.145 at most[@6] |

The words are proven as a whole, although an error of a letter or two is not excluded.

The letters "ge o" of "range of" are missing. Columns 426 to 436 contain no mark, and the letters after the gap are in their expected places. The letters were very likely drawn and then covered or cut away. If the whole sentence is drawn and those 11 columns are blackened, [[test-log-pictures#are-the-tiny-texts-of-golden-and-harvest-drawn-in-verdana|every pixel around the gap agrees with the video]], whereas 9 pixels differ if the four letters are left out instead. The cause is unknown.

The typeface is likely Verdana, whose letters resemble those of DejaVu Sans, at a size of 5 pixels. [[golden#the-text|GOLDEN's line]] is in Verdana, drawn in the same way.

### Date of the wording

It is proven that the sentence stood on Wikipedia in this form from December 25, 2015, 15:55 UTC, to June 21, 2016, 02:43 UTC[@8]. It is the opening of [the article on art](https://en.wikipedia.org/wiki/Art), broken off in the middle. This project [[test-log-pictures#which-version-of-wikipedias-article-is-written-in-harvest|compared all 127 versions]] from 2014 to the day of posting. Before that time the sentence continued "and the products of those activities", and afterward the artworks stood in parentheses. The dash and the comma are very likely right: the picture alone cannot tell the comma from a semicolon, and three further forms come close, but none of these four stands in any version of the article.

The line is therefore not older than December 25, 2015, about nine and a half months before HARVEST was posted. A later limit does not follow, because an old version, or another site that repeats Wikipedia, can be used at any time. The community's page had already given the later date, and the earlier one was given by [mnat](https://github.com/MaheshNat/unfavorable-semicircle), who confirmed the sentence by drawing candidates in several typefaces.

Members of the community have read the line as a statement that the videos are art, or as a demonstration that a video can carry text. The [[answers|2022 answers]], likely from the creator, count it among "a few inclusions of hidden details." [[golden|GOLDEN]] also has a line of small text. [[test-log-pictures#does-any-other-flat-picture-hold-drawn-letters|A search of the other flat pictures]] for drawn letters found no further one.

<details class="data" markdown="1"><summary>How the typeface and the wording were tested <span id="fold-all-37-forms-and-ten-typefaces-a-shift-that-was-misleading-a"></span></summary>

- **Forms.** The three further forms within the margin have a question mark in place of the dash (0.654), the letter "â" in its place (0.647), or a long dash without a comma (0.633). The margin is 0.074, set before the test. The wording before December 25, 2015, reaches 0.259 at most. Four test lines with 10% of their pixels changed were all recognized.
- **Another way of counting.** The averages in the table above are taken row by row. The program `art_line.py` in the box "Check this page" counts over the whole line and gives 0.77 for the first text and 0.66 for the third, in the same order.
- **Two earlier tests** drew the letters in other ways. The sentence reached 0.224 against at most 0.119 for 60 sentences of random words, and [[test-log-pictures#is-the-sentence-in-harvest-certain-to-its-last-character|0.408 against 0.106]] for ten ordinary English sentences.
- **Typefaces.** With Liberation Sans the order is the same: 0.654 with the comma or the semicolon, 0.464 with parentheses. Verdana and Arial were tested later, with every touched pixel counted as letter, which raises all figures. The sentence then [[test-log-pictures#are-the-tiny-texts-of-golden-and-harvest-drawn-in-verdana|reaches 0.937 in Verdana]], 0.909 in DejaVu Sans and 0.489 in Arial[@7]. The lead over DejaVu Sans is smaller than the 0.05 required beforehand. In Verdana a semicolon gives 0.932 and parentheses 0.676 ([program](/wiki/file/analysis/fresh-reader/harvest_picture_typeface.py), [output](/wiki/file/analysis/fresh-reader/harvest_picture_typeface.txt)).
- **The shift.** An earlier test found the words after "artifacts" 2 or 3 columns too far right. The shift came from the typefaces used for the comparison and says nothing about the punctuation.

::image HARVEST_text.png | The writing, enlarged from Tomas F's composite, which still contains the repeated columns
::image HARVEST_text2.png | The part from "human activities" onward, with the words added by Tomas F

</details>

## The reservoir at the bottom <span id="the-reservoir"></span>

Part 7 is proven to show the northern arm of the reservoir [La Grande 4](https://en.wikipedia.org/wiki/La_Grande-4_generating_station) and the land east of it, with north at the top. The middle of the panel lies at 54.134° N, 73.120° W, one pixel covers 15.7 m, and the panel 11 by 4.7 km.

[[words#term-mnat|mnat]], a community member who works separately, published this on December 24, 2026[@9]. This project then [[test-log-pictures#does-harvests-bottom-panel-show-the-la-grande-4-reservoir|searched 64 areas of 100 × 100 km]] on a map of water, two of them chosen to cover the reservoir that mnat had named. It arrived within about 20 m of mnat's exact position, which it had not yet read[@10]. In [[test-log-files#do-seven-main-results-survive-an-attempt-to-refute-them|a later test]], which compared about 2.3 billion positions in two tiles of the map, the same place gave the highest likeness, 0.297, and the next best gave 0.169[@11]. In October 2024 tukkek had written that the panel looked like Google Maps.

::image analysis/harvest-page/v2/panel.png | The bottom panel of HARVEST (top) and a satellite picture of the place, brightened (bottom). The colored specks cover the water at the left and a part of the land. Satellite picture: [Sentinel-2 cloudless](https://s2maps.eu) 2020 by EOX IT Services GmbH, contains modified Copernicus Sentinel data, CC BY-NC-SA 4.0

The black areas of the panel illustrate the comparison. Black in the panel is mostly bright dry land in the satellite picture. A pixel of the panel counts as black if red, green and blue are all under 30. The specks and the right-hand strip are left out. This map is compared with the green of the satellite picture, pixel by pixel, after slow changes have been removed from both.

::image analysis/harvest-page/v2/panel-maps.png | The black areas of the panel, averaged and drawn light (top), and the brightness of the satellite picture, treated in the same way (bottom). The specks and the strip, which were not compared, are dark blue

| Test | At this place | Highest elsewhere |
| --- | --- | --- |
| Black areas against the brightness of the satellite picture | 0.611 | 0.155, at 1,330 wrong positions |
| The same on dry land only, without any water or shore | 0.554 | 0.150 |
| Directions of the shorelines, fitted on one half of the panel and scored on the other | 0.272 | 0.152, in 41 other areas of 100 × 100 km |

The figures in all three rows are likenesses[@12, 10]. The second is a separate confirmation, because the place was found from water, and the brightness of the dry land had not been used. As a control for the third, six real satellite pictures of other places were found by the same method, with 0.337 to 0.689.

The grade "proven" rests on two later tests, whose criteria were written before each was run, and were met:

- **Dry land.** At the place found from the water, the land alone had to agree better than at all of 400 wrong positions, and best within 3 pixels of the place. It reached 0.503, against 0.135 at most, and the best position was 1 pixel away. The 0.554 in the table was measured afterward by a second program.
- **All positions.** Of about 2.3 billion positions in the two tiles, the highest likeness had to lie within 200 m of the stated place, with a margin over the next. This is the test that gave 0.297 and 0.169.

Two criteria of the first search were not met. The left and the right half of the panel were to lead to the same place within that search, and did not, and 41 areas were compared as controls where at least 100 had been planned. A search with each half alone, added afterward, put this place first both times.

The satellite picture that was used has not been found. Its date is unknown: the white-specked areas were compared with 757 dated satellite pictures, and none stands out. [[test-log-pictures#which-years-and-season-does-harvests-satellite-picture-show|A test by the dry land]] was stopped at its controls. It named the right three years for 15 of 40 satellite pictures damaged as the panel is, where 30 were required. The size of a pixel matches no standard step of web maps, so the picture was likely resized. The white specks do not follow the water. Their nature and that of the slanted line (part 8) are unknown.

<details class="data" markdown="1"><summary>How the comparison with the reservoir was made and repeated <span id="fold-the-settings-of-the-example-a-repetition-and-the-panel-with"></span></summary>

- **Left out.** Every pixel around which more than 30% of 11 × 11 pixels have blue above 127, columns 633 to 700, and rows 327 to 330. For the comparison on dry land, also every pixel within 6 pixels of a place where the satellite picture has more blue than red.
- **Slow changes.** From each map, averaged by a bell curve with a standard deviation of 1.5 pixels, the same map averaged over 25 pixels is subtracted. In the figure the first width is 3 pixels.
- **Repetition.** [A second program](/wiki/file/analysis/fresh-reader/harvest_picture_settings.py) with these settings gives 0.611 and 0.554, and at most 0.140 and 0.156 in 846 wrong positions ([output](/wiki/file/analysis/fresh-reader/harvest_picture_settings.txt)). A first one, written without them, gave 0.498, against 0.150.
- **Rows.** The rows of this panel were [[test-log-pictures#were-rows-moved-in-other-pictures-as-in-jalvinsach|not moved sideways]] one by one, as those of JALVINSACH were. A first sign of it did not withstand further checks.

::image analysis/harvest-place/place-labels.png | From top to bottom, the panel, the place found, the water there in blue, and the panel with the shorelines of that water in red. Satellite picture as above. Water: JRC Global Surface Water

The complete series of search programs was put together afterward and [[test-log-pictures#does-harvests-bottom-panel-show-the-la-grande-4-reservoir|has not been run as a whole]]; each program was run singly.

</details>

## Marks in the top row

<span id="the-top-row"></span>Row 1 consists of 700 pure white and pure black pixels, in 183 groups of irregular length. [[depth|DEPTH]] has the same row: 696 of its marks are known, and all agree.

Row 700 is proven to be the same row turned by 180 degrees, with the colors swapped. Read backward, with dark yellow for black and black for white, it agrees with row 1 in all 700 pixels. In 10,000 random orders of the marks at most 63.1% agree[@13].

::image analysis/harvest-page/v2/marks-rows.png | Both rows of HARVEST, 50 marks to a line, and the comparison of the first 50 marks with the last 50. The yellow was lightened by this project

The 700 marks are proven to have been used in [[jalvinsach#the-marks-of-harvest-as-a-mask|JALVINSACH]] too, as a mask, a pattern laid over a picture that hides the parts beneath it. JALVINSACH, posted on July 12, 2016, is a picture of 1,000 × 250 pixels made of scattered dots, and in its rows 2 to 44 dots occur almost only where HARVEST's row is black. Each of these rows was moved sideways by its own amount, from 20 pixels to the left to 24 to the right.

Row 2 of JALVINSACH may serve as an example. It is frames 1,001 to 2,000 of the video, and a dot is a pixel in which red, green or blue reaches 50. HARVEST's row is laid over it at each of 81 places, from 40 pixels to the left to 40 to the right. In place, 53 of 109 dots lie under white marks. At 18 to the right, 2 of 109 do, and one pixel away from there at least 28[@15]. [[jalvinsach#the-marks-of-harvest-as-a-mask|JALVINSACH's page]] shows the result for all 81 places as a drawing.

In rows 2 to 29 together, each at its best place, 106 of 2,436 dots lie under white marks, or 4.4%, where chance gives about 53%[@14]. An accidental match would not give one clear place in 28 rows running. After the 700th mark the pattern begins again. The marks were not found in any other picture held.

The meaning of the marks is unknown. Under a [Reddit post of June 2016](https://www.reddit.com/r/UnfavorableSemicircle/comments/4oyeb4/) kissingforcompany likened the row in DEPTH to Morse code, and Fiddlerblue turned it into binary and other number systems. [[test-log-colours#what-are-the-marks-in-harvests-first-and-last-rows|No published code tested]] gives text, and the row cannot be calculated from any other row or column of HARVEST. Its use as a repeating mask suggests a graphic pattern, but does not exclude data.

<details class="data" markdown="1"><summary>The random orders of the marks, and the count of a second program</summary>

The 10,000 random orders of row 1 keep the lengths of the runs. Each was tested at every shift, in both directions and with both meanings of black and white.

The program `marks_of_harvest.py`, in the box "Check this page", shuffles single pixels without a move and reaches 57.4%. In JALVINSACH it finds the moves by itself, from the average color of each frame instead of the median. Of the 3,280 dots that it counts in rows 2 to 29, 113, or 3.4%, lie under white marks.

</details>

<details class="data" markdown="1"><summary>The test of the 700 marks as text, and the writing on the third channel</summary>

The marks were read in groups of 7 or 8, with gaps of 0 to 2 between groups, from every starting point, in both directions, and with both meanings of black and white. In the best case 27% of the groups are small letters or spaces. Plain text would give nearly 100%. The same marks shuffled in 300 random orders give up to 38% in their best cases, so the 27% is no sign of text[@16].

Marks of this kind are words in three videos of [[third-channel|a third channel]], [[port|PORT]], [[run|RUN]] and [[node|NODE]]. There a gray pixel follows each letter, which is not the case here. The channel was opened a year after HARVEST, and [[third-channel#authorship|its authorship is disputed]]. The difference therefore does not show whether HARVEST's marks are text.

::image analysis/harvest-page/v2/marks-writing.png | The writing in PORT, RUN and NODE, at the same scale as HARVEST's rows above

::evidence analysis/harvest-page/top_row.txt | the result for the 700 marks
::evidence analysis/widths-and-delock/harvest_top_row.txt | an earlier run, with the 50 repeats still in the row

</details>

## The two pictures at the top left <span id="taking-the-picture-apart"></span>

In part 3, one pixel of every 2 × 2, that in an even row and an even column, is proven to belong to a second picture. Where the first picture is black, only the second one is visible, as a regular grid of dots:

::image analysis/diagrams-sound/two-in-one.png | Separation of the two pictures. The upper part shows a place where the first picture is black, with orange outlines added by this project around the pixels of the second picture. The lower part shows the second picture alone, on the left, and the first, on the right

The second picture is lit wherever the first is, and in a further 12% of the places.

The second picture very likely consists of the first and, on top of it, a copy of the first that was turned clockwise by about 20 degrees and moved. mnat [published the turned copy](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl) on December 25, 2026, with 19.5 degrees[@17], and this project confirmed it with separate code:

::image analysis/mnat-repo/pictures/harvest-turned-copy.png | Panel 1 shows the first picture. Panel 2 shows the second, in which the large shape appears twice. Panel 3 shows what remains of the second where the first is black, with the edge of the turned copy of the panel in blue. Panel 4 shows the first picture above the orange line, and below it what the copy adds after it was turned back. Unknown pixels are gray

Only the places where the first picture is black were used, which are half of the panel. The first picture was laid over them at every angle, in steps of one degree, and at every shift. The best angle is 19 degrees, with a likeness of 0.77. More than five degrees away the best is 0.63, and for the mirrored picture 0.51[@18].

A part of the test failed. The left half of the panel alone leads to the same place (20 degrees), but the right half alone, where little of the copy is uncovered, leads to another.

The copy shows more of the picture than the panel does. It extends beyond the lower edge of the first picture, and the large shape at the left ends there in a tip. The original was therefore larger than the panel. The subject of both pictures is unknown.

<details class="data" markdown="1"><summary>How the turned copy was measured, and the comparison with DEPTH <span id="fold-how-the-match-with-depth-was-measured"></span><span id="fold-the-exact-fit-a-repetition-the-search-for-a-source-and-earli"></span></summary>

- **The dots.** Where the turned copy is black, 1.3% of the places used are lit in the second picture, and where it is full, 55%. With the copy moved by 10 to 30 places in 42 ways, the first figure is at least 3.0% and the second at most 51%.
- **Exact fit.** The best fit is 19.9 degrees, 1.03 times as high and 1.01 times as wide. It is less certain than the turn itself. The rows on both sides of the seam in panel 4 have a likeness of 0.79, but 7 of 121 sideways moves do as well, so the seam alone is weak evidence.
- **Repetition.** The program named under [From video to picture](#from-video-to-picture), written from the words of this page, used the share of lit pixels in each 2 × 2, averaged over 2 places, without the striped rectangle, and shifts that leave at least 4,000 places to compare. It gives 0.81 at 19 degrees clockwise, 0.65 more than five degrees away, and 0.63 for the mirrored picture. The program `turned_copy.py` in the box "Check this page" prepares the picture differently and gives 0.77 at the same angle.
- **Source.** The second picture was [[test-log-dots#are-the-other-woven-in-pictures-made-from-pictures-we-hold|compared with 39 pictures from the videos held]], in every quarter turn and reflection. Only DEPTH matched, which contains the same panel. A bent or unevenly resized copy, one turned by another angle, or one made of slowly changing stripes could have been missed.
- **Rule.** [[test-log-pictures#what-rule-turns-one-woven-picture-into-the-other|No change of color or small filter]] applied to the first picture alone gives the second.
- **DEPTH.** tomasfra [had taken every other pixel](https://www.reddit.com/r/UnfavorableSemicircle/comments/4oyeb4/) of DEPTH as a picture of its own in June 2016, and Yam0048 [posted a separation into four](https://www.reddit.com/r/UnfavorableSemicircle/comments/4se0ki/) in July.
- **Other videos.** In [[golden|GOLDEN]] a second picture was added in the same way. [[composites#woven-pictures|Woven pictures]] compares the three known cases.

::image analysis/dithering/fig-harvest-tl-two-pictures.png | The two pictures of the whole panel, the second (left) and the first (right)

</details>

## The dark bands as a surface in 3D <span id="in-3d"></span><span id="the-colours-as-positions-in-space"></span>

The three numbers of a color, red, green and blue, can also be used as a position in space, and rows 630 to 699 (part 10) are a list of such positions. They are [[test-log-pictures#are-the-dark-bands-of-harvest-a-surface-in-3d|proven]] to form two flat sheets, one above the other, which very likely consist of small squares of six pixels each. Rows 630 to 674 belong to the first sheet and rows 676 to 699 to the second, about 2 levels of blue higher. The end is cut off by the end of the picture. mnat had published on December 24, 2026, that a 3D scene lies along the bottom, and on December 25 that the list runs in sixes; the two sheets were found by this project.

::cloud models/harvest-bands@-0.62,0.42,1.4 | The squares of both sheets as points in space, with blue stretched four times against red and green | From above @0,0,1.4 | Edge-on @0,1.571,1.2

A square consists of two triangles of three corners, so that the color can jump only at every sixth pixel. Of the 399 jumps, 47% fall at one place in six, where chance gives 17% on average, and 29% at most in 2,000 trials[@19].

The list is proven to run box by box. The order is very likely the one in which the 3D program Blender lists the points of a surface made with its [[fend#the-program|Remesh]] tool. When the rows are followed by their middle color, this order is broken at 2 of 67 steps, whereas in 500 random orders of the rows it is broken at 23 or more[@20]. The same order is found in [[fend|FEND]], [[slim|SLIM]] and [[locus|LOCUS]], so the tool is very likely the same.

::image analysis/harvest-bands/order.png | Order of the rows of the bands. Each dot is one row, placed by its middle values of red and green. The upper panels show the two groups of rows in the order sent, and the lower panel the rows of the first group in a random order. The order sent proceeds from box to box, and the random order does not. The gray lines are the halvings of the cube

Each row shows 700 points of the list and leaves out the points before the next row. [[test-log-pictures#how-large-is-the-list-behind-harvests-dark-bands|How many are left out is unknown]]. A step of 5,900 to 6,400 points from row to row would follow from a flat, full square, but a flat rectangle with one fixed step does not give the rows. The rows probably hold more squares than a flat sheet has, as small steps in height would add. The 2022 answers call these bands "terrain details as 3D (I believe)." They are right about 3D. Whether the sheets are terrain cannot be tested, because any relief is smaller than about one level of blue, which is the error of the video.

<details class="data" markdown="1"><summary>How the bands were tested <span id="fold-settings-a-repetition-and-a-second-test-of-the-bands-and-the"></span></summary>

- **A search without the shape.** A test that knows neither the shape nor its order [[test-log-colours#do-other-videos-hold-a-list-of-corners-that-was-not-noticed|finds the same period of six]], with a phase that moves by 59.1 degrees from row to row, as squares of six pixels require. The period of six rows in the striped rectangle is a drawing of horizontal stripes and not a list: all its columns have nearly the same phase.
- **Jumps.** A jump is a step of at least 3 levels in red or green between two pixels, if the averages of the four pixels on each side differ by 3 as well. If rows are counted from 0 at row 630 and columns from 0, the fullest place is where row plus column is divisible by six.
- **Criteria met.** The cube of the boxes was fitted on every second row and tested on the others. There the number of the box rises in 0.719 of the pairs inside a row, where 0.65 was required, and in 0.684 at most with 500 wrong cubes. The second sheet had to be higher at over 90% of the places where rows of both meet, and is so at all 42.
- **Criteria not met.** Three were missed, and the squares and the program are therefore graded very likely. In the first group, 39.2% of the jumps fell at one place, where 40% was required. Remesh's order had to lie nearer to the rows than a plain order box by box, but its typical distance is 2.28 against 2.07. For the squares on the cuts Remesh's own rule was the nearer one in 18 of 31 pieces, where two thirds were required.
- **Repetition.** With these settings, a second program that read the video again finds 500 jumps, 45% of them at one place in six, against 28% at most in 2,000 trials. The number likely differs because the two readings of the video round the colors differently.
- **Other panels.** inkfish cut the picture into its panels and plotted each alone in 2022, with [a program in the language Julia](https://cdn.discordapp.com/attachments/266676732122103831/984961694352674846/3DExtractor.jl), and shared [all the videos](https://www.unfavorablesemicircle.com/harvest3d.inkfish.zip).

::cloud one-offs/harvest | All colors of HARVEST as points in space

::cloud models/harvest-corner@-0.62,0.42 | The top right corner alone, after inkfish, with rows 2 to 284 and, counting the repeats, columns 402 to 750. It has only black, red, white and the shades between red and white, and these fall on one straight line. The last button adds the rest of the picture, thinned. The colors were lightened by this project so that dark points can be seen

</details>

## Further details of the picture <span id="descriptions-of-the-shapes"></span>

<span id="the-striped-rectangle"></span>The colors of the striped rectangle have one saturation, and its source was not found. The lowest of red, green and blue is 0.14 times the highest plus 7.8, to within 1.6 levels; only hue and brightness vary[@21]. [[test-log-dots#are-the-striped-rectangles-in-harvest-and-node-pieces-of-other-videos|None of the lists of 3D points held]] has this property. The rectangle is therefore very likely not an unaltered piece of one of them, unlike the one in [[golden|GOLDEN]], which is a piece of [[dual|DUAL]]. [[test-log-dots#does-harvests-striped-rectangle-follow-the-brightness-of-another-video|A second search by brightness alone]], which a change of hue does not affect, found no source among 165 lists of colors either, although it found 20 of 24 pieces planted with altered colors. A source that is not held, a negative or an unevenly resized piece is not excluded. [[node|NODE]] has a similar rectangle in other colors and another size.

::image analysis/flags/fig-flags.png | Comparison of the striped rectangles. The upper part shows each rectangle, on the left, and the nearest place found in 119 videos, on the right; those of HARVEST and NODE have no match. The lower part shows the highest and lowest of red, green and blue for every pixel, which lie on one line for HARVEST

Two colored rows lie above the bottom panel and three below it. In nearly every lit pixel of rows 325, 326 and 627 to 629, red, green and blue are each either almost off or almost full. The upper two rows are black from column 374 to 386.

::image analysis/harvest-page/v2/rows.png | Three places at the edges of the bottom panel, enlarged, with blue bars added by this project

The slanted line resembles a line in [[recover|RECOVER]], posted 17 days earlier, as the community noted by October 16, 2016. No measurement connects them.

<details class="data" markdown="1"><summary>What others saw in the panels, and how the rectangle was checked <span id="fold-descriptions-of-the-shapes-by-members-of-the-community-tukke"></span></summary>

The following descriptions record impressions only:

- KaiserHa [wrote under the first thread](https://www.reddit.com/r/UnfavorableSemicircle/comments/56s10e/) in October 2016 that the first picture looks like a leaf, the second somewhat like a world map, and the third like an abandoned place. Which panels were meant is not stated.
- Ryallin [saw three images of trees](https://www.reddit.com/r/UnfavorableSemicircle/comments/6rwp2u/) in 2017, with cherry blossom at top right and hanging leaves at top left.
- Critikal could not "[imagine HARVEST to be anything else than a map](https://discord.com/channels/193619269794267137/193619269794267137/235459013372936193)" on October 11, 2016. tukkek wrote on October 2, 2018, that it "[looks a lot like satellite pictures](https://discord.com/channels/193619269794267137/201624422187139072/496749935908225035)."
- In October 2024 tukkek published pictures of the composite divided into layers; the method is not recorded. The bottom panel looked to them like Google Maps with the location markers switched on and off, perhaps with the side bar mirrored, and the top left like a person taking pictures from behind leaves. noxxy saw leaves with liquid running down them. tukkek also noted a mark like a watermark in a corner. The community's page compares it with a droplet-shaped mark in the [[answers|2022 answers]].

<div class="tiles big" markdown="1">

::image harvest_decompose.webp | The whole picture split into layers by tukkek, so that each shape can be seen without the specks over it
::image harvest_decompose_south.webp | One layer of the bottom panel, white dots on black. Separated by tukkek
::image harvest_decompose_north_west.png | One layer of the top left panel: a bright rounded area with dark streaks, and a striped rectangle beside it. Separated by tukkek

</div>

- **The rectangle's rule** was measured in rows 42 to 136 and columns 40 to 107, where the second picture of the top left panel does not touch it. As positions in space, colors of one saturation lie on a folded sheet. [[test-log-pictures#is-harvests-striped-rectangle-a-list-of-3d-points|It is not shown]] that they are a list of 3D points, as the dark bands are.
- **The edge of the bottom panel.** In rows 327 to 629 the first column is gray in 99% of the rows, whereas the pixels beside it have mixed colors. The reason is unknown.

::image Node_+_harvest_flags.png | The striped rectangle in NODE, left, and in HARVEST, right

</details>

## The soundtrack <span id="sound"></span>

<span id="it-repeats-itself"></span><span id="the-long-recording"></span><span id="the-two-tone-recordings"></span><span id="the-tones"></span><span id="the-slowest-layer"></span><span id="the-four-pointed-shapes"></span><span id="a-pattern-that-draws-itself"></span><span id="the-voice-and-other-sounds"></span>The sound is a loud mixture of two recordings, played many times in excerpts. One contains the sound of [[redloc|REDLOC]], an earlier video of the same channel, slowed 2.05 times. The other holds long low tones of unknown origin. This second recording also runs underneath, 70.56 times slower, very likely as a sound file opened in the wrong format. The usual voice says "G" once, "C" at 12 places and once its whole reading. The end of the [[handshake|handshake]], a signal of one second found in 14 videos and series, opens the video, and [[harvest-sound#the-voice-and-other-sounds|parts of it return]] at four places. The last 19 minutes are silent. [[harvest-sound|HARVEST's soundtrack]] shows how each layer was recognized, with sounds to play.

::image analysis/harvest-sound-page/walk/timeline.png | Plan of the soundtrack, in which a colored block means that the recording is playing, a white mark is a single sound, and hatching is silence

## The 2022 answers

In June 2022 an account that likely belongs to the creator [[answers|answered questions about the videos]]. It described DEPTH and HARVEST together as an attempt to show "multiple separate ideas in one image"[@22]:

| Place named | Description | Finding |
| --- | --- | --- |
| Bottom middle | "terrain details (Canadian north I believe)" | [True](#the-reservoir): the panel shows northern Quebec. [[answers-tested|The region alone could have been guessed]] |
| Top right | "Wikipedia text from "Art" page & island-looking shapes (not actual)" | The text is there. The islands cannot be checked, because no source is known |
| Top left | "processed image" | [Two pictures, one with a turned copy](#the-two-pictures-at-the-top-left). The image is unknown |
| "3D composite bands" | "terrain details as 3D (I believe)" | [In 3D, but terrain is not shown](#in-3d) |

## The name and date <span id="the-name"></span>

HARVEST was posted five days after [[brother|BROTHER]] 15 and one day before [[slim|SLIM]]. The first Reddit thread about it is from 13:47 UTC. The day was Thanksgiving in Canada, a harvest festival. Amazing Doctor suggested that it announced SLIM. Harvest goddesses are also associated with [[astrology|Virgo]]. No statement by the creator explains the name.

## Open questions <span id="what-is-unexplained"></span>

The subjects of the two pictures at the top left and of the dots at the top right are unknown. No purpose is known for the colored rows, the slanted line and the right-hand strip. [[harvest-sound#what-is-unexplained|The soundtrack]] has open questions of its own.

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **Colored rows, December 25, 2026.** The page gave rows 628 and 629 below the bottom panel. There are three, 627 to 629. Of 164 columns that are black in rows 618 to 624, 86% are lit in row 627 and 4% in row 626.
- **Top left panel, December 25, 2026.** The page gave columns 1 to 374. The last lit column is 373.
- **Dark bands, December 26, 2026.** The small squares were graded proven, although one criterion for them had not been met. They are now graded very likely.
- **Typeface, December 25, 2026.** The page named DejaVu Sans alone, and then called the typeface not settled. Real Verdana, tested later the same day, fits best.

</details>
