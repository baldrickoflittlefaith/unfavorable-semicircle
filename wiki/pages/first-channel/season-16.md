---
title: "Season 16: letters and digits, and rows that possibly form a picture"
family: The numbered videos
tags: [short clips, speech, voice says letters or numbers, chosen at random, lost videos]
summary: "A run of 7,507 one-color videos that the channel Unfavorable Semicircle posted on YouTube on August 11, 2015. Most have one spoken letter or digit, and the colors are possibly the pixels of a picture with an unknown number of pixels missing."
date: 2015-08-11
channel: "[[first-channel|First channel]]"
count: "7,507"
held: "7,507"
group: first
state: open
shows: "Possibly a picture, not recovered whole"
order: 16
sources: [Original_unnamed_series, "https://www.reddit.com/r/UnfavorableSemicircle/comments/4740ra/ | Reddit thread on the database of the videos, February 23, 2016", "https://www.reddit.com/r/UnfavorableSemicircle/comments/4ge9r7/ | tomasfra's composite of the videos by date, April 25, 2016", "https://www.reddit.com/r/UnfavorableSemicircle/comments/nkm58f/ | mdw on the dots and the frame rate, May 25, 2021"]
evidence:
  - analysis/videos.csv | every video with its number, character, color and file time
  - analysis/video-order/rows.txt | the distance at which colors repeat
  - analysis/straighten4/report.txt | the strict test at a width of 100
  - analysis/straighten4/five-fifths/report.txt | the strict test with every fifth of the videos hidden in turn
  - analysis/free-width/report.txt | the free choice of eight widths, and the known pictures
  - analysis/order-and-copies/t-order/new-16/out.txt | the public program in the combined order
  - analysis/straighten2/season-16-layout.txt | the trained program on the whole season, part by part
---

Season 16 is the largest of the 26 runs in which the YouTube channel Unfavorable Semicircle posted its [[original-series|original series]] of numbered videos. Its 7,507 known videos were posted on August 11, 2015, within 22 hours. Each shows one color, and in most of them [[unknown-voice|the usual voice]] says one letter or digit.

The colors possibly form a picture when they are laid out in rows as a [[composites|composite]]. They repeat after about 100 videos, more clearly than in any of 2,000 scrambled copies. In the middle of the season, the part tested most strictly, the rows also agree better than those of every scrambled copy, whereas in the first third they hardly agree. Whether large shapes continue from row to row is less certain, because the tests of this disagree. No subject has been recognized.

::image analysis/straighten2/season-16-three.png | Season 16 with 100 videos to a row. The left panel shows the videos as posted. The middle and right panels show them as placed by two programs that leave room for missing videos. `st.py` (middle) uses only the colors of the season, and the trained program (right) has learned from other pictures which color is probable at a place. Slate marks the 1,980 and 689 places left empty. The width is not established

| Statement | Certainty |
| --- | --- |
| The colors repeat after about 100 videos, as the rows of a picture would | **Very likely** |
| If they form rows of one width, a row has at least 100 places | **Likely** |
| The colors are the pixels of a picture | **Possible** |
| The colors are a slowly changing cycle and not a picture | **Possible** |
| A row has exactly 100 places | **Possible** |
| The number and places of the missing videos | **Unknown** |
| What a picture would show | **Unknown** |
| How the characters were selected | **Unknown** |

The words of certainty are [[words#term-proven-very-likely-likely-possible-unknown|defined in the glossary]].

## Visible shapes

Most of the season is white and strong blue. As posted, it falls into three parts from top to bottom:

- about 25 rows of thin horizontal streaks, with a yellow-green band among them
- about 30 rows of stripes that rise toward the right
- about 17 rows in which upright bars of blue and white stand below one another

Where room is left for missing videos, the rising stripes become upright shapes too. Both programs show the same ones in the lower half:

- a small red patch in the left third, with bright green and yellow below it
- a dark blue horizontal band that begins to the right of the patch, slightly higher, and ends near a bright green spot
- a narrow dark blue line that runs downward below that spot

The programs differ in the bars at the bottom, which are nearly upright in the layout of `st.py` and clearly slanted in that of the trained program. The slant is therefore not established. The upper part remains streaks and fragments in both layouts.

## Posting

By the listed upload times, the first video, ♐319346, was posted at 01:59 UTC and the last, ♐150145, at 23:46[@10]. The season began 6 hours 35 minutes after the last video of [[season-15-files|season 15]], which has noises in place of the voice. [[season-17|Season 17]] followed after 13 hours 41 minutes[@17].

The season averaged 5.7 videos per minute[@1]. The usual interval between two videos was 5 seconds for the first 6,000 videos and between 7 and 17 seconds after them[@18]. Between 16:31 and 22:07 there were also 18 pauses of 8 to 11 minutes, whereas no other season has more than two of this length[@10]. Their cause is unknown.

Two records give a time for each video: the time stored with the saved file, here called the file time, and the upload time listed in a database of February 2016. The [[words#term-combined-order|combined order]] of the videos [[original-series#order-of-the-videos|is made from both]]. The order of this season is less uncertain than that of most. The combined order gives 13% of its videos another successor than the file times do, against 41 to 57% in seasons 3 to 14[@22].

## Colors

The season has 5,872 different colors, more than any other. On the scale of 0 to 255, 41% of the videos have a brightness above 192, and 9% one below 64[@2]. The commonest color is pure white, in 730 videos. In 2,080 videos, or 28%, blue is at least 100 while red and green are both below 100[@23].

::composite clips/season-16@100 | The colors of season 16 in the order of the file times, 100 to a row, without room for missing videos

### Exact copies

One pair of videos is identical in picture and sound: ♐311461 and ♐505219, both a very dark blue with the character 4[@11]. The black dot that most videos of the series contain cannot be seen on this color, so the two may have differed when they were sent.

In seasons 9 and 11 [[missing-repeats|exact repeats were likely removed]], and it is possible that this happened in season 16 as well. Where the dot is visible, 109 pairs share color and dot, and none of them shares the sound. Chance gives 2.9 pairs that also share the sound, and none in 6% of trials[@24], so that the season alone does not decide the matter. Season 16 and nine other seasons together, however, have [[missing-repeats#videos-with-a-visible-dot|only one such repeat where about ten are expected]], which chance would give in fewer than 1 of 1,000 cases.

## Letters and digits

In 7,314 videos the voice says a single character, and all 26 letters and ten digits occur. The other 193 contain the whole reading from A to 9, from which the single characters were cut[@2]. They are 2.6% of the season, close to the 2.7% expected if the reading were one of 37 equally likely sounds.

An even use would give 203 videos for each character. The commonest is 7, with 238, and the rarest X, with 168. Differences of this size arise by chance: their [[words#term-chi-square|chi-square]] is 43.9, where 35 is expected[@2].

No message has been found in the characters. The article on [[letters|the spoken letters]] describes the searches, of which these include season 16:

- **Ciphers and words.** [[test-log-letters#ciphers-and-reading-orders-in-the-original-letters|A search with simple ciphers and other reading orders]] and [[test-log-letters#dictionary-words-in-the-original-letters|a count of English words]] gave what chance gives. Both used the order of the file times. Only the words read straight on were counted again in the combined order, with the same result.
- **Color, dot and title.** [[test-log-letters#letters-against-color-dot-and-title|A test of all seasons]] found a link with the characters only in season 9.
- **Rows.** [[test-log-letters#letters-in-the-straightened-layouts|Characters read along, down and across]] the rows of several seasons, with room left for missing videos, also gave what chance gives[@33].
- **Repeated sequences.** No sequence of six or more characters occurs twice in the season[@14].
- **Neighbors.** The pairs of neighboring sounds, with the whole reading counted as a sound, are at least as uneven in 14% of random orders[@29].

No random number generator has been identified. [[test-log-letters#did-a-common-generator-from-any-seed-pick-the-letters-or-titles-of-the-original-series|A search]] through every starting number of one common generator, and through seven simpler ones, included these characters and titles. The longest match in any season had 15 characters, a length that chance gives, and 25 were required[@15]. The search covers only certain ways of using a generator.

## Repetition of the colors <span id="how-wide-and-how-much-is-missing"></span>

If a picture is posted row by row, each video resembles the one posted a full row earlier. The colors of season 16 repeat in this way after 99 or 100 videos. The strength states how far the repetition stands out from that at other distances, and is typically 2.8 in a shuffled copy:

| Order of the videos | <!--table-->Clearest distance | Strength | Second distance | Strength |
| --- | --- | --- | --- | --- |
| Combined | 99 | 7.0 | 100 | 6.5 |
| File times | 99 | 7.0 | 100 | 6.4 |

None of 1,000 shuffled copies was as strong in either order, and none of 1,000 copies made of pieces of six videos in random order[@3]. By this measure the highest strength of another season is also 7.0, in the second part of [[season-7|season 7]] in the combined order. By two other measures season 17 repeats more clearly than season 16, and by one of these so do five further seasons[@37].

The distance is not the width of a row. A missing video moves all that follow by one place, so that the row is longer than the distance wherever videos are missing. In fourteen successive parts of the season, the clearest distance changes as follows[@13]:

| Part | <!--table-->1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Distance | 81 | 98 | 112 | 114 | 83 | 93 | 94 | 95 | 96 | 97 | 98 | 99 | 100 | 100 |

From the sixth part on, the distance rises steadily to 100, as it would if fewer and fewer videos were missing. The last 2,100 videos were also measured in groups of 200 successive videos, in the order of the file times. Where one distance stands out clearly, it is 100 in 64% of the groups, 99 in 29%, and never more than 100[@16]. This part contains the upright bars at the bottom of the composite.

The first five values are irregular. Two of them, 112 and 114, are larger than 100, which missing videos cannot cause in rows of 100. Either the rows are wider, or these two values are accidental. The second is plausible, because the rows [hardly agree in this part of the season](#places-of-the-missing-videos), and because the value 114 becomes 92 in the order of the file times[@13].

A fixed list of colors that is posted again and again is excluded. It would contain only about as many colors as a row has places, whereas the season has 5,872.

## Rows with room for missing videos <span id="better-order"></span>

A program can leave places empty where the colors suggest that a video is missing, and so bring the rows into line. [[missing-videos#gaps-from-the-colors|It does this to some extent with any list of colors.]] The result therefore counts only in comparison with scrambled copies that the same program has treated.

The trained program has learned from public-domain pictures and drawings which color is probable at a place, whereas `st.py` has no training. The public program, `season_gaps.py`, is a simpler one that readers can run. The trained and the public program were applied to the middle 1,800 videos and to scrambled copies of them. The copies keep parts of the true order:

- **Turned:** each row is turned around by a random amount.
- **Pieces:** the videos are cut into pieces of 20 to 60, which are put in random order.
- **Moved:** every video is moved by a limited number of places. These copies were used with the trained program only.

One fifth of the videos is hidden from the program, and only these are scored:

- **The row score** states how much closer a hidden color is to the video above it than to those beside it. It is 0 when rows do not agree. The criterion is a score above that of every copy.
- **The shape score** states whether large shapes continue over 2 to 8 rows. The criterion is a score above that of every turned copy.

| Test | <!--table-->Row score | Highest copy | Copies | Shape score | Highest turned copy |
| --- | --- | --- | --- | --- | --- |
| Trained, 100 wide | 0.455 | 0.331 | 36 | 0.045 | 0.053 |
| The same, average of five hidden fifths | 0.453 | 0.220 | 36 | 0.066 | 0.032 |
| Trained, best of 8 widths | 0.500 | 0.392 | 36 | 0.047 | 0.095 |
| Public, 100 wide | 0.434 | 0.260 | 40 | 0.089 | 0.077 |

The criterion for rows is met in all four tests[@4, 5, 6, 7]. They cover only videos 2,854 to 4,653, where the rows agree well, and say nothing about [the first 2,500](#places-of-the-missing-videos).

The criterion for shapes is met in two tests only, and neither decides the matter. The average of five fifths was added after the averages of the season were known. With the public program the season leads by only 0.012, and in the order of the file times it does not meet the criterion[@31]. In the first test, one of the 20 turned copies scores at least as high as the season. In the third test, four of them do.

### Strength of the evidence

The rows are the stronger part of the evidence. Their criterion is hard to meet with the season's colors. Of four known pictures that were given these colors and a similar loss, only one met it[@6]. A slow change of color without rows or cycles does not explain the result. Four lists with the season's colors and such a change reached a row score of at most 0.104[@6].

A picture is nevertheless only possible, and not likely, for three reasons:

- **Shapes.** The shape score is close to 0 in every test. In the test of eight widths the season does not meet the criterion for shapes, whereas all four known pictures did, in a comparison added after the runs[@6]. The likeness of the rows also ends early. In the layout of `st.py`, colors one row apart differ 0.46 times as much as those of random videos, and colors five rows apart already 0.92 times as much[@9].
- **Shared data.** The tests are not independent, because they use the same videos, and three of them the same program. Without a picture, the row score of a season would exceed all 36 copies by chance in about 1 of 37 tests.
- **A changing cycle.** Colors that recur in a cycle and change slightly with each round could also give rows that agree. This was not tested.

## Width of a row

The width is not established. If the colors form rows of one width, a row likely has at least 100 places, because missing videos can only shorten the distance at which colors repeat, and this distance is mostly 99 or 100 at the end of the season.

The trained program supports this limit. It gives these row scores for the middle 1,800 videos, beside the highest score of the 36 copies at the same width[@35]:

| Width | <!--table-->76 | 84 | 92 | 100 | 108 | 116 | 124 | 132 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Season 16 | 0.091 | 0.106 | 0.018 | 0.455 | 0.476 | 0.494 | 0.500 | 0.487 |
| Highest copy | 0.190 | 0.271 | 0.275 | 0.331 | 0.320 | 0.360 | 0.345 | 0.392 |

Below 100 the season scores lower than some of its copies, and from 100 on higher than all of them. In the second half of the season the fit also rises steeply up to a width of 100, both with the trained program and with `st.py`. The first half shows no step at 100 and fits best at narrower widths, 92 with the trained program and 96 with `st.py`[@25, 26]. The limit of 100 therefore rests on the later part of the season, and holds for the beginning only if the rows there are equally wide.

Above 100 the scores hardly differ, because a wider row with more empty places fits almost as well as a narrower one. The highest score is therefore a poor guide to the true width. Of 12 known pictures 100 wide, only two scored highest at 100[@6]. One argument favors exactly 100: in a wider row, the same number of videos would have to be missing from nearly every row at the end of the season to give so constant a distance.

::image analysis/free-width/widths.png | The middle 1,800 videos of seasons 5, 16 and 7b as placed by the trained program, 100 wide (left) and at the width with the highest score (right). In season 16, the middle row, the same dark blue band and red patch appear at both widths, but the band lies to the right of the patch at 100 and to its left at 124. Black places were left empty. None of the widths is established

mnat, a member of the community, proposed a width of 100 for the eight largest seasons. [[test-log-sizes#are-the-eight-large-seasons-100-videos-wide|This project's test]] of December 25, 2026, places 100 second among 81 distances for season 16, just behind 99.

## Places of the missing videos

The number of empty places is [[missing-videos#number-of-missing-videos|no count of missing videos]], because it depends on the program. At 100 wide, the trained program leaves 689 places empty in the whole season[@8] and `st.py` 1,980[@9], whereas two other programs leave 1,138 and 7,849[@38, 30].

In the layouts of the trained program and of `st.py` the rows hardly agree in the first 2,500 videos or so, and agree much better after them. The table gives the row scores[@8, 27]:

| Program | <!--table-->Before video 2,503 | From it on | Whole season |
| --- | --- | --- | --- |
| Trained | 0.122 | 0.464 | 0.355 |
| `st.py` | 0.128 | 0.467 | 0.392 |

The training thus brings no gain in this season, whereas in seasons 4, 5, 7b and 17 [[test-log-sizes#does-a-trained-model-of-pictures-place-the-videos-better|the trained program scores higher than `st.py`]].

The later part is also placed steadily. In five runs of the trained program, each without another fifth of the videos, 98% of neighboring videos from about video 2,190 to the end stayed together within one column[@19]. This shows that the program is steady there, and not that it is right.

More videos are possibly missing at the beginning, but the programs do not agree on this. In each of the first five groups of 500 videos, `st.py` leaves 26 to 48% of the places empty, and in each later group at most 13%[@18]. The trained program leaves 24% empty among the first 750 videos and only 3% among the next 750[@8]. The rows there may also disagree for another reason, in which case a program places gaps where no video is missing.

The upload times do not show the gaps. [[test-log-original#do-the-upload-times-place-the-lost-videos-of-the-eight-large-seasons|Six rules that place gaps by the pauses]] all made the colors repeat less clearly than they do as posted[@20]. The test always recognized a known picture when three quarters of the gaps were right, but it [often missed a weaker trace](#reach-of-the-upload-times). Such a trace therefore remains possible.

## Earlier work

On February 23, 2016, its_safer_indoors announced a complete database of the videos. [A comment in that thread](https://www.reddit.com/r/UnfavorableSemicircle/comments/4740ra/) describes an "uploading spree" from August 10 to 12, 2015, and estimates 7,360 videos for August 11.

On April 25, 2016, tomasfra [drew the videos by date](https://www.reddit.com/r/UnfavorableSemicircle/comments/4ge9r7/), found no width that looked right, and suggested that videos were missing, as told in the article on [[missing-videos#earlier-work|missing videos]].

On May 25, 2021, mdw [reported](https://www.reddit.com/r/UnfavorableSemicircle/comments/nkm58f/) that one video of the original series, which they did not identify, has 15 frames per second instead of 30. [[test-log-files#do-four-statements-about-lengths-frame-rates-and-upload-times-hold|This project found four]], of which ♐552115 and ♐479658 belong to season 16.

The community's wiki lists the season with its 7,507 videos and draws it with 95 videos to a row. It also shows a view of the colors as points in space, made by Lukidot. On May 30, 2026, Lukidot published [a tool for moving each row by hand](https://discord.com/channels/193619269794267137/266676732122103831/1510341730288013372). No alignment of season 16 made with it is known to this project.

<details class="data" markdown="1"><summary>Best width in each test of the whole season or its parts</summary>

All tests were made in December 2026.

| Test | Videos | <!--table-->Best width |
| --- | --- | --- |
| [[test-log-sizes#row-widths-of-seasons-16-17-and-others|Lowest misfit between rows]], December 23 | All | 114 |
| The same | Last 2,100 | 107 to 111 |
| [[test-log-sizes#do-upload-times-show-the-gaps-in-seasons-16-and-17|Colors alone]], December 23[@36] | From 2,451 | 109 |
| The same, colors and upload times[@36] | From 2,451 | 111 |
| [[test-log-sizes#can-the-pictures-of-the-original-series-be-straightened|Untrained program `st.py`]], December 24[@26] | All | 104 |
| The same | First half; second half | 96; 102 |
| The same | First 2,450 | 58 |
| [[test-log-sizes#does-a-trained-model-of-pictures-place-the-videos-better|Trained program]], December 24[@25] | All | 120 |
| The same | First half; second half | 92; 132 |
| [[test-log-sizes#does-the-lead-of-seasons-5-7b-and-16-survive-a-free-choice-of-row-width|Trained program, 8 widths]], December 25[@6] | Middle 1,800 | 124 |
| [[test-log-pictures#other-pixel-orders|Rows, spirals and other orders, without gaps]], December 25[@13] | All | 100 |

In the last test, season 16 was the only season to meet the criterion. Rows of 100 scored 7.5, and the best of all shuffled copies 6.8[@13]. The criterion also required more than 3 in each half of the season, which scored 6.7 and 3.8. In the order of the file times it was not met: the whole season scored 7.2 and the best shuffled copy 7.0, but the second half only 2.9.

</details>

<details class="data" markdown="1"><summary>The trained layout in ten parts</summary>

The program was run at 100 wide[@8].

| Videos | <!--table-->Places left empty | Row score |
| --- | --- | --- |
| 1 to 750 | 24% | 0.096 |
| 751 to 1,501 | 3% | 0.080 |
| 1,502 to 2,252 | 18% | 0.077 |
| 2,253 to 3,002 | 11% | 0.461 |
| 3,003 to 3,753 | 6% | 0.450 |
| 3,754 to 4,504 | 5% | 0.484 |
| 4,505 to 5,254 | 4% | 0.518 |
| 5,255 to 6,005 | 2% | 0.526 |
| 6,006 to 6,756 | 1% | 0.410 |
| 6,757 to 7,507 | 3% | 0.377 |

</details>

<details class="data" markdown="1"><summary>Known pictures damaged like the season</summary>

Each of four pictures 100 pixels wide was given the season's colors, and 21% of its pixels were removed. The highest copy of the season scored 0.392[@6].

| Picture | <!--table-->Best width | Row score |
| --- | --- | --- |
| 1 | 116 | 0.364 |
| 2 | 116 | 0.174 |
| 3 | 132 | 0.598 |
| 4 | 100 | 0.373 |

</details>

<span id="reach-of-the-upload-times"></span>

<details class="data" markdown="1"><summary>Upload times: the test of the gaps, and the pause before each character</summary>

- **Result.** The score states how clearly the colors repeat at one distance. It is 0.138 for the season as posted, and between 0.064 and 0.114 with the gaps of the six rules. With one gap for every 12 seconds of extra pause it is 0.112. At least as high a score was reached by 489 of 1,000 lists with the same gaps moved along the season, and by 50 of 1,000 with the gaps exchanged among nearby places. The best result of any rule in either comparison was 9 of 1,000, where at most 1 was allowed[@20].
- **Reach.** The table gives the number of known pictures, of ten, that the test recognized[@21]. A rough clock is one as inexact as the upload times of the later series [[brill|BRILL]].

| Gaps placed correctly | <!--table-->All | Three quarters | Half | A quarter | None | Rough clock |
| --- | --- | --- | --- | --- | --- | --- |
| Pictures recognized | 10 | 10 | 7 | 4 | 0 | 1 |

- **Pauses at the gaps.** If a missing video left a longer pause, the pauses at the empty places of `st.py` would be longer than elsewhere. They are shorter instead, with an average of 5.56 seconds against 6.71 elsewhere[@32].
- **Pause before each character.** The pause is longer before characters whose recording is longer, with a [[words#term-match-correlation-or-likeness|correlation]] of 0.64, where 1 is a perfect relation[@34]. In season 17 it is 0.89.

</details>

<details class="data" markdown="1"><summary>History and limits of the tests</summary>

- **First comparisons.** On December 24, 2026, the whole season was placed at a width of 100 and compared with ten copies, which were easier to surpass than the later ones. With `st.py` [[test-log-sizes#can-the-pictures-of-the-original-series-be-straightened|it scored 0.367]], against 0.021 for the best copy. When each list was placed by the better of two programs, the best copy reached 0.092. The season also passed by the rule fixed first. The trained program gave 0.369 against 0.049[@28].
- **Separate program.** `coordinator_check.py`, which shares no code with the others, gave 0.326 against 0.134 for the best of six copies[@30].
- **Strict test.** The first test of the main table is called the strict test in the log. Its result for season 16 was "undecided", because only the criterion for rows was met.
- **Average of five fifths.** This test was made on December 27, 2026, and does not replace the strict test. Averaging also lowers the highest copy. If only one fifth, chosen at random, were hidden for the season and for each copy, the season would meet both criteria in 76% of cases[@5].
- **Choices that may favor the season.** The combined order [[test-log-original#which-results-rest-on-the-order-of-the-original-series|was selected because it makes neighboring colors alike]], and the width of 100 [[test-log-sizes#do-seasons-4-5-7b-16-and-17-stand-above-copies-with-turned-rows|was first chosen on the true order]]. The test of eight widths removes the second advantage, and the rows meet their criterion there as well.
- **Order of the file times.** In this order, which the public program uses as published, the rows also meet their criterion, with a score of 0.387 against 0.225 for the best copy. The shape score is 0.073 against 0.091 for the best turned copy[@31].

</details>
