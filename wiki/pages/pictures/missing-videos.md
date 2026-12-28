---
title: Missing videos and the gaps they leave
names: [lost videos, missing video, deleted videos, lost media]
also: {pictures: }
section: series
sources: [Original_unnamed_series, BRILL]
finds: [lost videos, missing videos, deleted videos]
tags: [lost videos, method, one pixel per clip, found by the community]
summary: "Which videos of Unfavorable Semicircle's first YouTube channel are lost or were never posted, how the gaps they leave in the pictures are found, and how far each method can be trusted."
order: 9
evidence:
  - analysis/missing-page/brill.txt | the method on BRILL, whose missing numbers are known
  - analysis/straighten4/report.txt | the trained program against scrambled copies
  - analysis/straighten4/five-fifths/report.txt | the same with every fifth of the videos hidden in turn
  - analysis/free-width/season-4/report.txt | season 4 with a free choice of row width
  - analysis/order-and-copies/t-s4/report.txt | two programs on each other's copies of season 4
  - analysis/order-and-copies/t-more/counts.txt | empty places in seasons and in scrambled copies
  - analysis/clock-gaps/clocktest.txt | upload times at known losses
---

Several pictures of the YouTube channel Unfavorable Semicircle were posted as series of short videos, one pixel to a video. If a video is missing, every later pixel moves by one place, and the picture is torn. In numbered series the gaps are known from the numbers. In the [[original-series|original series]] of 2015 and 2016, whose titles are random numbers, they can only be estimated from the colors. This estimate can show that rows of pixels belong together, but not how many videos are missing or which ones.

<span id="effect-on-the-picture"></span><span id="the-idea"></span>

::image analysis/diagrams-sound/one-missing.png | Part of the picture of the numbered series BRILL, in which pink marks videos that are not held. The top panel has every pixel in its place. In the middle panel one place was removed, so that all pixels after the orange line move one place to the left. In the bottom panel all 75 empty places of these rows were removed

<span id="kinds-of-missing-video"></span><span id="three-kinds-of-missing-video"></span>Three groups have to be distinguished on the [[first-channel|first channel]]:

- **Lost videos** were public, and no copy is known. There are 10,851 of them in the series [[brill|BRILL]] and three in the original series.
- **Skipped numbers** were not among the public videos of a numbered series. BRILL lacks 116 numbers between 0 and 29273.
- **Unnumbered gaps** are places in the original series where a video is missing without a trace in the titles. Their number is unknown.

## Effect of one missing video

The next picture is complete, and each of its pixels is treated as one video. The buttons remove videos at random places, and every later pixel then moves by one place. "Make room for them" leaves the right places empty again.

::image analysis/missing-page/complete.png | Part of the picture of BRILL published in June 2022, reduced to 100 × 60 pixels

<div class="tear"><noscript>The buttons need JavaScript.</noscript></div>

## Reliability of each method <span id="certainty"></span><span id="method"></span>

| Method | What it shows | What it does not show | Certainty of the result |
| --- | --- | --- | --- |
| Numbers in the titles | The exact place of every gap in BRILL up to number 29273, and in the first 6,424 numbers of NIL on Twitter | Whether a video was lost or never posted | **Proven** |
| Long videos that repeat a series | That the pictures of 94 of the 116 skipped videos of BRILL had been made | Why they were not public | **Proven** |
| Second copy of a sequence | That each of the two copies of season 7's opening lacks videos of the other | Exactly which videos are missing, and anything after the first copy ends | **Proven** |
| Absent repeats | That exact copies are missing in seasons 9 and 11 | Their places in the order | **Likely** |
| Colors, compared with copies of the season in scrambled order | That rows belong together in seasons 5, 7b and 17 | Single gaps, their number, the width | **Likely** |
| Number of places that a program leaves empty | Nothing reliable | The number of missing videos | **Unknown** |
| Upload times | Most gaps of NIL and POINT, two series on Twitter | The gaps of BRILL and of the original series | Not usable for these |

The seasons are [[original-series-seasons|the 26 runs]] in which the original series was posted. Season 7 was begun twice, and its two parts are called 7a and 7b. The words of certainty are [[words#term-proven-very-likely-likely-possible-unknown|defined in the glossary]].

## Lost videos

BRILL was still being posted when YouTube closed the channel in February 2016, and its last known number is 40220. By this project's count 40,010 of its videos had been public, of which 29,158 are held. One more, ♐BRILL 37067, [[test-log-letters#the-lost-brill-37067|survives in a re-recording]], so that 10,851 are lost. All of them have numbers above 29273.

Their pictures are largely known from other sources. Each BRILL video shows one color with ten small dots on it. The long video [[brill-49999|BRILL 49999]] repeats most of the series, with one frame for each video that it includes. Of the 10,947 numbers from 29274 to 40220 it [[test-log-dots#can-the-frames-of-the-lost-brill-videos-be-put-together-again|shows the color and the brighter dots]] of 8,643, and leaves out 2,304. The colors of all are very likely those of a picture [[june-2022|published in June 2022]], which agrees with [[test-log-original#did-the-lost-brill-videos-have-the-colors-of-the-2022-picture|what a viewer wrote about two lost batches in February 2016]]. The spoken characters of the 10,851 videos have not been recovered.

The original series is preserved almost completely as far as it was public in February 2016. A list made by its_safer_indoors, a member of the community, on February 23, 2016, names 48,262 videos[@10]. Only ♐337276 (season 4), ♐819728 (season 7) and ♐450261 (season 22) are not held. If the list was complete, all other gaps in the series are older than the list.

Far more videos are lost from the [[twitter|Twitter account]]. The table compares the accounts, as counted in the article on [[channels|channels and accounts]].

| Account | <!--table-->Never seen online | Lost |
| --- | --- | --- |
| First YouTube channel | 211 | 10,854 |
| Second YouTube channel | 0 | 1 |
| First Twitter account | 1,050 | at most 64,054 |

## Skipped numbers <span id="gaps-from-the-numbers"></span>

A number states the place of a video exactly, so that no estimate is needed. BRILL has 108 single gaps up to number 29273 and four of two numbers each. Two public collections on archive.org [[test-log-files#brills-116-gaps|lack the same 116 videos]], so the gaps are not a fault of one copy. The 211 numbers never seen online on the whole channel include these 116. The other 95 are therefore likely numbers of BRILL after 29273.

The pictures of most skipped videos had been made. Of the 116, [[test-log-dots#which-lost-clips-survive-inside-longer-videos-by-their-dots|94 appear in two long videos]] of the second channel with dots of their own[@11]. For 18 of these, [[n-brill|N* BRILL]] also gives the spoken character. These 94 videos had therefore been made, and their uploads likely failed or were undone. For 10 more, only the color is known, from the video [[brine|BRINE]], whose dots are different.

[[nil|NIL]], a series on Twitter, skips 102 of its first 6,424 numbers. [[posting-machine#why-videos-are-missing|These are very likely failed posts]], because the pause at a skipped number is twice the usual one, as if the posting program had spent its normal time on the video.

## Evidence of missing videos in the original series <span id="causes-of-the-older-gaps"></span>

It is unknown why videos are missing from the original series. An upload may have failed, YouTube may have refused it, or a video may have been deleted before the list of February 2016 was made. That videos are missing is proven by the two copies of one sequence in season 7, and the absence of exact repeats makes further losses likely.

### Two copies of one sequence <span id="season-7"></span>

[[season-7|Season 7a]] was posted on April 17, 2015, and stopped after 270 videos. Season 7b began the same sequence of colors again a day later. Each lacks videos that the other has, but how many depends on how the two are matched:

| Videos matched | <!--table-->In both | Only in 7a | Only in 7b |
| --- | --- | --- | --- |
| Identical colors only[@1] | 166 | 104 | 58 |
| Unequal colors also allowed[@21] | 206 | 64 | 25 |

Which single videos are missing is therefore less certain than the repetition itself. No other place in the series is known where two copies of a long sequence can be compared.

### Absent repeats

Most videos of the original series show one dark dot, a single pixel whose place changes from video to video. Two videos are exact copies if color, dot and sound are all the same. In seasons 9 and 11 such copies are almost absent. Season 9 has 124 pairs of videos with the same color and dot, and in only one pair is the sound also the same, where chance gives 62[@2]. Season 11 has 35 pure black videos, all with different sounds, where random picks give 23 different sounds on average. [[missing-repeats|Exact repeats were therefore likely removed]], probably by YouTube. tomasfra, a member of the community, [suggested on May 5, 2016](https://www.reddit.com/r/UnfavorableSemicircle/comments/4hyvgu/), that YouTube did not accept identical videos. If this was the only cause, season 9 lost [[test-log-letters#same-picture-different-letters|about 158 of its white videos]], with a range of 131 to 185.

Exact copies do occur elsewhere in the series. [[test-log-letters#exact-copies-in-the-whole-channel|Season 12 has 20 identical pairs]], about half of the 39 that chance would give. Seasons 7 and 17 have thousands of pairs, on colors so dark that no dot can be seen[@22].

## Gaps from the colors <span id="does-it-work"></span><span id="new-alignment"></span><span id="check-on-brill"></span><span id="check-on-a-known-case"></span><span id="fold-the-same-effect-in-real-brill-videos"></span><span id="results-for-each-series"></span><span id="check-with-heavier-losses"></span><span id="heavier-losses"></span>

A program compares every row with those above it and leaves a place empty wherever this brings similar colors under one another. Only the order and the colors of the videos are used.

::image analysis/missing-page/worked.png | The first 42 of the 60 rows of a known picture, 100 pixels wide, taken from the picture of BRILL published in June 2022. In the top panel 30 of the 6,000 pixels were removed and the rest closed up. In the bottom panel room is left at the right places, marked in pink. The program has to find these places without knowing them

BRILL serves as a test, because its true gaps are known. The first program used by this project places 117 gaps where 116 numbers are missing, and [[test-log-sizes#finding-gaps-from-colors-alone-the-check-on-brill|puts 99.5% of the videos within one pixel]] of their right place. If no gaps are placed, 4.3% stand there. The single gaps are less exact: 24% are found to within 5 places, where the same gaps moved along the series find about 3%[@3].

This result cannot be carried over to the seasons. The settings were chosen with knowledge of the answer, the rows of BRILL are 1,000 videos long, and only 0.4% of the numbers are missing. The seasons have shorter rows and probably far greater losses. In smaller known pictures the results are worse.

Two further programs were tested on such pictures. `st.py`, the second program of this project, also uses only the colors of the series itself. The **trained program** has learned from 1,215 public-domain pictures and 500 drawings [[test-log-sizes#does-a-trained-model-of-pictures-place-the-videos-better|which color is probable at a place]], and adds no colors of its own. The table gives the share of neighboring pixels, one above the other, that were placed correctly to within one column[@12].

| Program and test | <!--table-->10% removed | 20% removed | 35% removed |
| --- | --- | --- | --- |
| Trained, 24 pictures | 71% | 59% | 41% |
| Trained, 10 stretches of BRILL | 80% | 71% | 49% |
| Trained, 12 pictures in a less certain order | – | – | 34% |
| `st.py`, 24 pictures | 42% | 37% | 31% |

On average the first program places fewer pixels correctly than `st.py` in the 24 pictures. In the third row the order of the videos was made as uncertain as that of season 4, so that this case is the closest to the seasons.

### Scrambled copies as the control <span id="rival"></span><span id="alternative-explanation-the-effect-of-the-program"></span><span id="the-rival-explanation"></span><span id="results-for-the-original-series"></span><span id="seasons-4-5-7b-16-and-17"></span><span id="season-16"></span><span id="later-control"></span>

A program that may leave gaps finds some agreement in any list of colors. Rows that such a program has brought into line are therefore no evidence until the same program has treated scrambled copies of the season. The strictest copies keep the slow change of color and only turn each row around by a random amount.

Some of the videos are hidden while the gaps are placed, and only these are scored. The **row score** states how much closer a hidden color is to the video above it than to the videos beside it, and is 0 where rows do not agree. The **shape score** states whether large shapes continue over 2 to 8 rows. A season passes if its row score is above that of every copy, and its shape score above that of every copy with turned rows. With 36 copies, a season without rows would meet the first criterion in about 1 of 37 tests.

Five seasons had passed an earlier test and were examined further. Their middle 1,800 videos were treated by the trained program in three tests and by `season_gaps.py`, a simpler public program that readers can run. The table gives the row scores, with the highest score of any copy in parentheses[@13, 14, 15, 4, 16, 5].

| Season | <!--table-->One fifth hidden | Each fifth in turn | Free width | Public program |
| --- | --- | --- | --- | --- |
| 4 | 0.494 (0.541) | 0.525 (0.437) | 0.534 (0.539) | 0.449 (0.337) |
| 5 | 0.252 (0.160) | 0.239 (0.136) | 0.303 (0.194) | 0.191 (0.146) |
| 7b | 0.488 (0.347) | 0.494 (0.315) | 0.546 (0.404) | 0.336 (0.269) |
| 16 | 0.455 (0.331) | 0.453 (0.220) | 0.500 (0.392) | 0.434 (0.260) |
| 17 | 0.547 (0.529) | 0.550 (0.406) | 0.725 (0.537) | 0.593 (0.466) |

The results differ in strength:

- **Seasons 5, 7b and 17** meet the criteria for rows and shapes in all four tests. In [[season-17|season 17]] the lead in the first test is small. A picture is likely in these seasons.
- **Season 16** is above all copies in its rows, but its shape score is low in every test. It fails that criterion twice, with 0.045 against 0.053 and 0.047 against 0.095. This counts against a picture, because all four known pictures with the colors of season 16 met the criterion at a free width[@4]. A picture remains possible.
- **Season 4** meets the shape criterion every time, but fails two of the four row tests by small amounts. A picture is possible.

The test in which [[test-log-sizes#do-seasons-4-and-16-pass-when-every-fifth-of-the-videos-is-hidden-in-turn|each fifth is hidden in turn]] was designed after the first results were known, and does not replace them. It shows how much depends on the choice of the hidden videos: with one fifth chosen at random, season 4 meets both criteria in 48% of cases, season 16 in 76%, season 17 in 93%, and seasons 5 and 7b in all[@14].

A cycle of colors that changes slightly with every round is not excluded, and the tests share their videos, so that they do not confirm one another independently. Eight other seasons, 1, 3, 6, 9, 10, 11, 13 and 14, did not pass the earlier test, and [[test-log-sizes#do-seasons-3-9-and-10-carry-a-picture|3, 9 and 10 also failed a later one]]. [[original-series-seasons#straightened|The comparison of the seasons]] shows the seasons as the programs placed them.

Failing does not show that there is no picture. Of 16 known pictures with the colors and assumed losses of seasons 5, 7b, 16 and 17, only 9 had a row score above all copies at a free width[@4, 16].

### Disagreement between two programs

The trained program and `season_gaps.py` at first disagreed on seasons 4, 5 and 7b. [[test-log-sizes#why-do-two-programs-disagree-on-seasons-4-5-and-7b|Two possible causes were tested]] on December 26, 2026: the order of the videos and the kind of scrambled copy.

The order explains the difference in seasons 5 and 7b. The public program had used the file times alone, and the rows of both seasons failed. In the [[words#term-combined-order|combined order]] of two time records, which all four tests above use, they pass[@5]. This order had been chosen because it makes neighboring colors most alike, which may favor a season over its scrambled copies.

Neither cause explains season 4, which passes with the public program in both orders. When each program was given the other's copies, the season still led by 0.167 in the public program and still trailed by 0.078 in the trained one[@6]. The disagreement is therefore not resolved.

### Number of missing videos <span id="seasons-4-5-6-and-10"></span><span id="effect-on-the-letters"></span>

The number of empty places is no measure of the number of missing videos. A true picture was expected to need fewer gaps than its scrambled copies, in which gaps have no meaning. The public program was tested on the middle 1,800 videos in the combined order, at 100 to a row, with five copies of each season made of pieces in random order[@7]:

| Season | <!--table-->Empty places | In five scrambled copies | Copies with fewer |
| --- | --- | --- | --- |
| 4 | 965 | 390 to 972 | 4 |
| 5 | 854 | 588 to 641 | 5 |
| 6 | 464 | 245 to 431 | 5 |
| 10 | 710 | 216 to 500 | 5 |
| 17 | 391 | 356 to 793 | 2 |

The expectation was not met in any of the five. Season 17 served as the control because it likely has a picture, and even there two copies need fewer gaps than the season.

The number also depends on the program and its settings. Three programs were applied to the whole of season 16 at 100 videos to a row:

| Program | <!--table-->Empty places |
| --- | --- |
| First program[@18] | 1,138 |
| `st.py`[@18] | 1,980 |
| `coordinator_check.py`, a simpler one [[test-log-sizes#can-the-pictures-of-the-original-series-be-straightened|written as a check]] | 7,849 |

In the part from video 2,450 on, the first program left 199 places empty when every fifth video was hidden from it, and 487 when it was given this part alone with none hidden[@19, 20]. Even in a complete known picture it left 48[@9].

The places are as uncertain as the number. For a check, a third matching of seasons 7a and 7b paired 140 videos in one sequence. At 45 of the 139 steps from one pair to the next, season 7b appears to lack videos, 89 in all. The trained program has a gap within three steps of 76% of these places, but the same gaps moved along the season reach 72%. At the exact step it finds 20%, and the moved gaps 28%[@17].

### Width of the rows

The gaps and the row width cannot be found separately, because a wider row with more gaps fits almost as well. The 16 known pictures of the test with a free width were all 100 pixels wide, but only two scored highest at 100[@4, 16]. Four others, 84 to 120 wide, were tested at 26 widths, and [[season-17#row-width|one was found to within four columns]].

::image analysis/free-width/widths.png | The middle 1,800 videos of seasons 5, 16 and 7b as placed by the trained program, 100 wide (left) and at the width with the highest score (right). Black places were left empty, and neither width is established

## Gaps from the upload times <span id="upload-times"></span><span id="using-the-clock-as-well"></span>

A missing video might leave a longer pause. On Twitter it does, whereas on YouTube the pauses vary too much to be of use. Six rules that turn pauses into gaps were tried on three series whose missing numbers are known: BRILL up to number 29273, the first 6,424 numbers of NIL, and [[point|POINT]], a later series on Twitter, from number 2562 on. The table gives for each series the rule that found the most missing videos with the fewest wrong gaps[@8].

| Series | <!--table-->Usual pause | Pause at one missing number | Missing videos found | Wrong gaps |
| --- | --- | --- | --- | --- |
| NIL | 40 s | 80 s | 96 of 102 | 0 |
| POINT | 122 s | 310 s | 7 of 7 | 3 |
| BRILL | 21 s | 32 s | 87 of 116 | over 8,000 |

In the original series [[test-log-original#do-the-upload-times-place-the-lost-videos-of-the-eight-large-seasons|the six rules were applied to the eight largest seasons]], 4, 5, 6, 7b, 9, 10, 16 and 17. A rule passed if at most 1 of 1,000 lists with the same gaps at other times brought the rows into equally good agreement. None passed. The nearest was one rule in season 4, which 26 of 1,000 lists moved along the season matched or surpassed[@23]. All rules left the rows less alike than they were as posted.

It is therefore excluded that the pauses show most gaps correctly. They may still be as unreliable a sign as in BRILL, because known pictures with such pauses passed the test in only 22 of 80 trials.

A direct comparison is possible in the opening of season 7b, where the matching with season 7a indicates the 89 missing videos named above. None of the six rules found them clearly more often than the same gaps at other places did[@24]. An earlier test on seasons 16 and 17 [[test-log-sizes#do-upload-times-show-the-gaps-in-seasons-16-and-17|had also failed]].

One weak sign remains. In season 4 the pauses are slightly longer where the layout of the earlier color test has gaps, 12.97 seconds against 11.89 on average, and no list of the same gaps moved along the season reaches this. In season 5 about 2 of 100 such lists do, and seasons 16 and 17 show no effect[@25]. The comparison was planned only after the averages had been seen.

## What cannot be recovered <span id="not-recoverable"></span>

Some things cannot be recovered by any of these methods:

- **The missing colors.** A method can find the place of a pixel, but not its color.
- **What was said.** The letter or digit of a missing video is lost, and [[letters#characters-and-pictures|the picture does not indicate it]].
- **The exact place of most gaps.** In an area of one color, a gap fits equally well at many places.
- **Videos missing at the beginning.** The first row has nothing above it, so the picture may be cut at the wrong column.

There are two exceptions. Season 7a supplies part of what is missing from the opening of season 7b, and the picture published in June 2022 supplies nearly all of the missing colors of BRILL.

## Earlier work <span id="earlier-proposals"></span><span id="fold-the-proposals-of-2016-with-links"></span>

The distortion was recognized as soon as the original series was drawn. On April 25, 2016, tomasfra [published a picture of all its videos in the order of posting](https://www.reddit.com/r/UnfavorableSemicircle/comments/4ge9r7/) and suggested that videos were missing. In the same discussion piecat proposed a program that fills the gaps with black or white. On May 6, 2016, Yam0048 [pointed out](https://www.reddit.com/r/UnfavorableSemicircle/comments/4i5kjq/) that the places are unknown because the titles have no order. piecat proposed to calculate them from the differences between the numbers. tomasfra answered that the numbers seem random, and that filling the gaps by the upload times "wasn't consistent enough to do much good."

Dom listed the missing videos of BRILL up to number 29273 [on May 5, 2021](https://discord.com/channels/193619269794267137/201593678899314688/839406558131257376), and [drew the picture](https://discord.com/channels/193619269794267137/201593678899314688/839407361696858142) with an empty pixel for each. Afraid_Success_4836 asked whether missing videos cause the banding in a picture [on May 1, 2022](https://discord.com/channels/193619269794267137/193619269794267137/970223789159874590).

On May 28, 2026, tukkek [proposed a program for moving each row by hand](https://discord.com/channels/193619269794267137/201593678899314688/1509507691695833228), which Lukidot was already planning. Lukidot published [the tool](https://discord.com/channels/193619269794267137/266676732122103831/1510341730288013372) and an alignment of season 17 on May 30, 2026.

<details class="data" markdown="1"><summary>Shape scores of the five seasons in the four tests</summary>

The number in parentheses is the highest score of the 20 copies with turned rows. The free width was the best of eight, from 76 to 132 videos to a row. For season 4 it rests on four of the five fifths, because the time limit set beforehand was reached, and for the other seasons on one[@13, 14, 15, 4, 16, 5].

| Season | <!--table-->One fifth hidden | Each fifth in turn | Free width | Public program |
| --- | --- | --- | --- | --- |
| 4 | 0.478 (0.276) | 0.527 (0.140) | 0.529 (0.162) | 0.578 (0.428) |
| 5 | 0.271 (0.129) | 0.280 (0.081) | 0.243 (0.194) | 0.340 (0.238) |
| 7b | 0.552 (0.293) | 0.541 (0.191) | 0.539 (0.247) | 0.543 (0.411) |
| 16 | 0.045 (0.053) | 0.066 (0.032) | 0.047 (0.095) | 0.089 (0.077) |
| 17 | 0.386 (0.179) | 0.429 (0.128) | 0.357 (0.239) | 0.561 (0.382) |

The trained program was compared with 36 copies of each season, of which 20 have turned rows, 10 are cut into pieces of 20 to 60 videos in random order, and in 6 each video is moved by up to half a row. The public program had 40 copies. At fixed widths season 4 was placed at 92 videos to a row, and the others at 100.

At a free width, all four known pictures with the colors of season 16 had a shape score above every turned copy. With the colors of season 5 only one of four did, and likewise with those of season 7b[@4].

</details>

<details class="data" markdown="1"><summary>Failed checks and changed criteria <span id="fold-exact-settings-for-repeating-the-method"></span></summary>

- **First criterion.** The criterion fixed first for [[test-log-sizes#can-the-pictures-of-the-original-series-be-straightened|the earlier test]] was met by seasons 4, 5 and 16, and not by 7b and 17. It was replaced after season 17 had failed it. All five seasons met the new one.
- **Second program on BRILL.** `st.py` puts at most 0.1% of the videos of BRILL within one pixel of their right place. It finds 14 to 17% of the gaps to within 5 places.
- **Complete picture.** `st.py` gave a complete known picture 81 gaps, where at most 10 were allowed.
- **Gaps in the opening of season 7b.** The layout chosen in the earlier test has a gap within three steps of 56% of the 45 places compared with season 7a, and the same gaps moved along the season reach 56% as well.
- **Matching of seasons 7a and 7b.** With season 7a in random order, 76 to 99 videos can still be paired in one sequence, where the true order gives 140[@17]. The match score separates the two clearly, with 158 against at most −71. The 89 missing videos of this matching count how many more videos season 7a holds than season 7b between two pairs, whereas the 104 and 64 of the other two count every video of season 7a without a partner. Among colors that occur once in each opening, 23% of the nearby pairs stand in the opposite order[@21], so that a video counted as missing may stand elsewhere.
- **Upload times in the opening of season 7b.** A rule passed if it found more of the 89 missing videos than the same gaps did in over 95% of 60 moved positions. The best rule reached exactly 95%[@24].
- **Season 4 at a free width.** [[test-log-sizes#does-the-lead-of-season-4-survive-a-free-choice-of-row-width|The result]] rests on one copy, which scores 0.539 against 0.534, and the fifth that was not completed could change it.

</details>

<details class="data" markdown="1"><summary>The number of empty places in the order of the file times</summary>

The counts in the main table were made in the combined order. As published, the program `gap_counts.py` uses the file times instead, and its counts differ. It leaves 868, 874, 523 and 331 places empty in seasons 4, 5, 10 and 6. All five copies of seasons 4, 5 and 10 have fewer, while those of season 6 range from 288 to 493. Season 17 has 430 empty places, and two of its copies have fewer.

</details>

<details class="data" markdown="1"><summary>Season 4: both programs on both sets of copies</summary>

The row scores are for the middle 1,800 videos at 92 to a row, in the combined order. The strict set has 36 copies and the public set 40[@6].

| Program and copies | <!--table-->Season 4 | Highest copy | Lead |
| --- | --- | --- | --- |
| Public, public set | 0.449 | 0.337 | +0.112 |
| Public, strict set | 0.449 | 0.282 | +0.167 |
| Trained, public set | 0.494 | 0.572 | −0.078 |
| Trained, strict set | 0.494 | 0.541 | −0.047 |

In all four the large shapes of the season continue better than those of every turned copy.

</details>

<details class="data" markdown="1"><summary>One known picture with 10% and 30% of its pixels removed</summary>

The first program was given a picture of 100 × 60 pixels, part of which is shown above, with pixels removed at random. Each row of the table stands for five trials. The error is the median distance of a pixel from its right place, in the best and the worst trial[@9].

| Removed | <!--table-->Gaps placed | Median error |
| --- | --- | --- |
| About 600 | 547 to 574 | 6 to 34 places |
| About 1,800 | 1,332 to 1,705 | 6 to 226 places |
| About 1,800, second settings | 1,675 to 1,801 | 5 to 105 places |

</details>
