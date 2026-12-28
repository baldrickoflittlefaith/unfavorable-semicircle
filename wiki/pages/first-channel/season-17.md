---
title: "Season 17: digits, and rows that likely form a picture"
family: The numbered videos
tags: [one pixel per clip, short clips, speech, voice says letters or numbers, chosen at random, lost videos]
summary: "A run of 5,367 one-color videos that the channel Unfavorable Semicircle posted on YouTube on August 12, 2015. Each has one spoken digit, and the colors are likely the pixels of a picture with an unknown number of pixels missing."
date: 2015-08-12
channel: "[[first-channel|First channel]]"
count: "5,367"
held: "5,367"
group: first
state: partly solved
shows: "Likely a picture, not recovered whole"
order: 17
sources: [Original_unnamed_series, "https://www.reddit.com/r/UnfavorableSemicircle/comments/4740ra/ | Reddit thread on the database of the videos, February 23, 2016"]
evidence:
  - analysis/videos.csv | every video with its number, digit, color and file time
  - analysis/season-17-width/report-final.txt | the test at 26 row widths
  - analysis/season-17-width/starts.txt | the repeated runs and the known pictures
  - analysis/straighten4/report.txt | the strict test
  - analysis/free-width/season-17/report.txt | the free choice of eight widths
  - analysis/straighten4/five-fifths/report.txt | the strict test with every fifth of the videos hidden in turn
  - analysis/video-order/rows.txt | the distance at which colors repeat
  - analysis/order-and-copies/t-order/new-17/out.txt | the public program in the combined order
---

Season 17 is one of the 26 runs in which the YouTube channel Unfavorable Semicircle posted its [[original-series|original series]] of numbered videos. Its 5,367 known videos were posted on August 12, 2015, within eight hours. Each shows one color while [[unknown-voice|the usual voice]] says one digit.

The colors likely form a picture when they are laid out in rows as a [[composites|composite]]. Two different programs, one applied to the whole season and the other to its middle third, find that the rows agree better than those of every scrambled copy. The picture has not been recovered whole, because an unknown number of videos is missing at unknown places.

::image analysis/season-17-width/season-17-placed.png | Season 17 with 116 videos to a row, as posted (left) and as placed by a program that leaves room for missing videos (right). Slate marks the 1,411 places left empty, and red bars the 8 of 59 rows whose position is uncertain. The width is not established

| Statement | Certainty |
| --- | --- |
| The colors form rows, and the videos are the pixels of a picture | **Likely** |
| The colors are a slowly changing cycle and not a picture | **Possible** |
| The width of a row, and the number and places of the missing videos | **Unknown** |
| What the picture shows | **Unknown** |
| How the digits were selected, and why this season uses only digits | **Unknown** |

The words of certainty are [[words#term-proven-very-likely-likely-possible-unknown|defined in the glossary]].

## Posting <span id="the-last-video"></span><span id="the-late-last-video"></span>

The first video, ♐133512, was posted at 13:28 UTC, 13 hours 41 minutes after the last of [[season-16|season 16]]. From its first video to its last, the season averaged 11.2 videos per minute[@1]. Without its one long pause the figure is 11.8, as given in [[original-series-seasons|the comparison of all seasons]][@22]. By either count it was the fastest long season after the first.

Two records give a time for each video: the time stored with the saved file, here called the file time, and the upload time listed in a database of February 2016. The [[words#term-combined-order|combined order]] of the videos [[original-series#order|is made from both]]. By the listed upload times, the median interval between two videos is 4 seconds[@10].

The last video, ♐828804, followed at 21:25, after a pause of 24 minutes. No other pause in the season reaches five minutes[@10]. The video likely belongs to the season, because it also says a digit and its color is like those used before. [[test-log-original#how-many-series-is-the-original-series|The test that divides the series into seasons]] finds no break there.

## Colors <span id="videos-and-digits"></span>

Most of the colors are either light or very dark. On the scale of 0 to 255, 71% of the videos have a brightness above 192, and 25% one below 64. There are 1,735 different colors. The commonest is a near black, (9, 9, 19), which occurs 153 times[@2]. Eight videos are held as sound only, so that their colors are unknown.

::composite clips/season-17@95 | The colors of season 17 in the order of the file times, 95 to a row, without room for missing videos

### Exact copies

Among the videos are 2,754 pairs that are identical in picture and sound[@11]. All of them have very dark colors, on which the black dot that most videos of the series contain cannot be seen. Because the season uses few dark colors and only ten sounds, many such pairs are expected.

In seasons 9 and 11 [[missing-repeats|exact repeats were likely removed]]. Whether this also happened in season 17 is unknown. Among the videos without a visible dot, 3,848 pairs agree in both average color and digit, about as many as the 3,877 that chance gives. Not all of these pairs are identical in every pixel, so that fewer of them are exact copies. The dark videos may, however, have had dots at different places when they were sent. Fewer than two exact repeats would then be expected, and their removal would not be noticed. Where the dot is visible, only six pairs share color and dot, too few for a test[@12].

## Digits

This is the only season in which the voice says all ten digits and nothing else. The second line of figures gives the average pause before a video with that digit, in seconds, likely without the longest pauses:

| Digit | <!--table-->0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Videos | 517 | 582 | 538 | 520 | 493 | 539 | 555 | 528 | 544 | 551 |
| Pause | 4.80 | 4.63 | 4.68 | 4.67 | 4.50 | 4.84 | 4.64 | 5.24 | 3.91 | 4.46 |

An even use would give 537 videos for each digit. With random selection, the commonest digit stays below 599 in 95% of cases, and the rarest above 476[@21]. The differences are therefore of the size that chance produces. Their [[words#term-chi-square|chi-square]] is 9.9, where 9 is expected[@2].

The pause is longer before digits whose recording is longer, with a [[words#term-match-correlation-or-likeness|correlation]] of 0.89, where 1 is a perfect relation[@13]. mnat, a member of the community, published in December 2026 that the characters 1, 4, 8, 9, F, V and X form a group of their own in the upload times of several series, this season among them. These seven have the shortest recordings, so that the pause might change by a step between them and the other characters. [[test-log-files#do-seven-short-recordings-change-the-pause-before-nils-tweets|This project confirmed such a step]] for the Twitter series [[nil|NIL]]. In season 17 the pause changes smoothly with the length, and a step makes the prediction 3 to 9% worse.

No message has been found in the digits. [[test-log-letters#letters-against-color-dot-and-title|A test of the characters]] against the color, dot and title of each video found no link, and no sequence of nine or more digits occurs twice[@14]. The pairs of neighboring digits [[test-log-original#why-are-the-pairs-of-neighboring-sounds-uneven|show nothing unusual]], although that test would have noticed the small unevenness of other seasons in only 55% of cases.

No random number generator has been identified. [[test-log-letters#did-a-common-generator-from-any-seed-pick-the-letters-or-titles-of-the-original-series|A search]] through every starting number of the generator that selected the sounds of eight Twitter series included these digits and found no match[@15]. In trials it recognized every series of digits made with that generator, even with 25% of the videos removed[@23]. It covers only certain ways of using the generator. A search through seven simpler generators did not test a choice among ten digits[@26].

## Repetition of the colors <span id="how-wide"></span>

If a picture is posted row by row, each video resembles the one posted a full row earlier. The colors of season 17 repeat in this way after 93 to 95 videos. In the combined order, two videos 93 places apart differ by 42 of 255 levels on average, and shuffled videos by about 89[@16].

::image analysis/video-order/row-distance.png | Average difference in color between two videos of season 17, by the number of videos between them, for the season in the combined order (orange) and shuffled (gray). The dip at 93 returns at twice the distance

The repetition was compared with 1,000 shuffled copies, and with 1,000 copies made of pieces of six videos in random order. The criterion was that fewer than 10 of each 1,000 be as strong. It was narrowly not met in the combined order[@3]:

| Order of the videos | <!--table-->Clearest distance | Shuffled copies as strong | Copies in pieces as strong |
| --- | --- | --- | --- |
| Combined | 93 | 0 | 13 |
| File times | 95 | 0 | 2 |

The distance is not the width of the picture. A missing video moves all that follow by one place, so that the true row is longer than the distance wherever videos are missing. In eleven successive parts of the season the clearest distance varies between 89 and 111[@17], as it would if more videos were missing in some parts than in others.

A fixed list of colors that is posted again and again is excluded. It would contain only about as many colors as a row has places, whereas the season has 1,735. Its average brightness would also stay the same throughout, whereas that of the season rises from 58 in the first tenth of the videos to 199 in the seventh[@18].

## Rows with room for missing videos <span id="with-room-made-for-missing-videos"></span><span id="lined-up"></span>

A program can leave places empty where the colors suggest that a video is missing, and so bring the rows into line. [[missing-videos#does-it-work|It does this to some extent with any list of colors.]] The result therefore counts only in comparison with scrambled copies of the season that the same program has treated.

The tests below use two programs. The trained program has learned from public-domain pictures and drawings which color is probable at a place, and adds no colors of its own. The public program, `season_gaps.py`, is a simpler one that readers can run.

The scrambled copies keep parts of the true order, which makes them hard to surpass:

- **Turned:** each row is turned around by a random amount.
- **Pieces:** the season is cut into pieces of 20 to 60 videos, which are put in random order.
- **Moved:** every video is moved by a limited number of places. These copies were used with the trained program only.

One fifth of the videos is hidden from the program, and only these are scored:

- **The row score** states how much closer a hidden color is to the video above it than to those beside it. It is 0 when rows do not agree.
- **The shape score** states whether large shapes continue over 2 to 8 rows. It is compared with the turned copies only.

| Test | <!--table-->Row score | Highest copy | Copies | Shape score | Highest turned copy |
| --- | --- | --- | --- | --- | --- |
| Trained, middle 1,800 videos, 100 wide | 0.547 | 0.529 | 36 | 0.386 | 0.179 |
| The same, average of five hidden fifths | 0.550 | 0.406 | 36 | 0.429 | 0.128 |
| Trained, middle 1,800, best of 8 widths | 0.725 | 0.537 | 36 | 0.357 | 0.239 |
| Trained, all videos, best of 26 widths | 0.685 | 0.663 | 36 | 0.582 | 0.417 |
| Public, middle 1,800, 100 wide | 0.593 | 0.466 | 40 | 0.561 | 0.382 |

The season is above every copy in all five tests[@4, 5, 6, 9, 24]. In the first and the fourth the lead in the row score is small, and each was followed by a test with more runs.

In [[test-log-sizes#do-seasons-4-5-7b-16-and-17-stand-above-copies-with-turned-rows|the first test]] only one fifth of the videos was hidden, and the lead depends on which one: with another fifth hidden, the season scores 0.516, below the 0.529 of the best copy[@24]. In the second test every fifth was hidden in turn, for the season and for all copies, and the lead over the best copy rose from 0.018 to 0.144[@9].

[[test-log-sizes#do-the-rows-of-season-17-line-up-and-at-what-width|The test of all videos]] was repeated eight times, with other random starts, for the season and its three closest copies. The season averaged 0.653 and the best of these copies 0.547. This lead is about 12 times its standard error, the uncertainty that results from the differences between the runs. The copy that had reached 0.663 averaged only 0.267[@7].

### Strength of the evidence

A picture is likely, and not proven, for three reasons:

- The tests are not independent. All five use the same videos, and four of them the same program. Without a picture, the row score of a season would exceed all 36 copies by chance in about 1 of 37 tests.
- A changing cycle of colors is not excluded. Eight lists were made with the season's colors but without rows, four of them with a cycle of about 95 videos that changes over time. Their row scores reach at most 0.285. Their large shapes come closer to those of the season: the highest shape score, 0.432, is above that of every turned copy, though below the season's 0.582[@5]. A cycle that changes only slightly with each round was not tested and remains possible.
- The test does not recognize pictures reliably. Eight known pictures were given the season's colors and length and a loss of 10, 25 or 40%. At their true widths the highest of these 24 trials scored 0.601, below the 0.663 of the best copy. That limit is a single, unusually high run, which the season's own average of 0.653 does not reach either[@7]. In the middle part, two of four known pictures were above all copies[@4].

## Width of a row <span id="row-width"></span>

The width is unknown. Seven tests gave seven different answers. Six are larger than the 93 to 95 videos after which the colors repeat, and one is slightly smaller:

| Test, all in December 2026 | <!--table-->Videos | Best width |
| --- | --- | --- |
| [[test-log-sizes#row-widths-of-seasons-16-17-and-others|Lowest misfit between rows]], December 23 | All | 104 |
| [[test-log-sizes#do-upload-times-show-the-gaps-in-seasons-16-and-17|Colors and upload times]], December 23 | All | 120; 111 nearly as good |
| [[test-log-sizes#does-a-better-order-of-the-videos-straighten-season-17|Untrained program `align.c`, combined order]], December 24 | All | 108 |
| [[test-log-sizes#does-a-trained-model-of-pictures-place-the-videos-better|Trained program]], December 24 | All | 99 to 102 |
| [[test-log-sizes#do-the-rows-of-season-17-line-up-and-at-what-width|Trained program, 26 widths]], December 25 and 26 | All | 116 |
| [[test-log-sizes#do-seasons-4-5-7b-16-and-17-stand-above-copies-with-turned-rows|Trained program, 8 widths, best estimated fit]], December 25 | Middle 1,800 | 92 |
| Trained program, 8 widths, highest row score, December 26 | Middle 1,800 | 132, the widest tried |

The last two tests used the same program, videos and widths, and differ only in the rule of choice. The estimated fit is calculated by the program without the hidden videos, and the row score is measured on them[@24, 4].

Even within one test the widths are hardly distinguished. Among the 26 widths, 116 scores 0.685 and 156 still 0.680[@5], a difference smaller than that between two runs at one width.

The highest score is also a poor guide to the true width. Four of the known pictures were placed at all 26 widths, and [[season-17#known-pictures|the best width]] was within four columns of the true one in only one of them[@7].

## Places of the missing videos <span id="missing-videos"></span><span id="framed"></span><span id="drawn-with-the-background-at-the-edge"></span>

The number of empty places is [[missing-videos#seasons-4-5-6-and-10|no count of missing videos]], because it depends on the program. At 116 wide, nine runs of the trained program left between 1,242 and 1,506 places empty[@7]. At 100 wide, [[test-log-sizes#can-the-pictures-of-the-original-series-be-straightened|the programs `align.c` and `st.py`]] left 826 and 6,087.

The lower part of the layout is the more reliable one. In [[test-log-sizes#do-seasons-4-5-7b-16-and-17-stand-above-copies-with-turned-rows|five runs at 100 wide]], each without another fifth of the videos, 80% of neighboring videos stayed together within one column. From about video 2,100 to the end it was 93%[@19]. This shows that the program is steady there, and not that it is right.

At 116 wide the beginning of this part is less certain. Between videos 2,100 and 2,330, eight runs left 96 to 250 places empty, and [[test-log-sizes#do-the-rows-of-season-17-line-up-and-at-what-width|disagreed on how far the rows below]] are shifted to the side. Over the whole season, two such runs place the same video above a given one in 62% of cases, against 42% in the closest scrambled copy[@7].

The upload times do not show the gaps. [[test-log-original#do-the-upload-times-place-the-lost-videos-of-the-eight-large-seasons|Six rules that place gaps by the pauses]] all lowered the agreement of the rows. The score of this test states how clearly the colors repeat at one distance. With one gap for every 12 seconds of extra pause it fell from 0.358 to 0.287. In 747 of 1,000 lists with the same gaps at other places, the score was at least as high[@20]. The test reliably recognizes upload times that are right at three quarters of the gaps, so that only a weaker trace of the gaps remains possible[@25].

Two further steps were not shown to improve the layout. One looked for the left and right edges of the picture, but the edge that it found was as clear in 6 of 36 scrambled copies. The other moved the part below a break to the side, but 27 of 36 scrambled copies gained as much from this as the season did[@8].

::image analysis/season-17-width/frame-slide/season-17-framed.png | Season 17 as posted (left), as placed 116 wide, with the empty places smoothed over and the layout moved sideways so that its darkest columns lie at the edges (middle), and after parts had been moved sideways (right). The last step was not shown to improve the picture

## Earlier work

The end of the season was noted on February 23, 2016, the day on which its_safer_indoors announced a complete database of the videos. [A comment in that thread](https://www.reddit.com/r/UnfavorableSemicircle/comments/4740ra/) describes an "uploading spree" from August 10 to 12, 2015, and names ♐828804 with its exact time as the last video.

The community's wiki lists the season with its 5,367 videos and digits, and draws it with 93 videos to a row. It also shows a view of the colors as points in space, made by Lukidot. On April 25, 2016, tomasfra [suggested that videos of the original series were missing](https://www.reddit.com/r/UnfavorableSemicircle/comments/4ge9r7/), as told in the article on [[missing-videos#earlier-work|missing videos]].

On May 28, 2026, tukkek [proposed a program](https://discord.com/channels/193619269794267137/201593678899314688/1509507691695833228) for moving each row by hand, which Lukidot was already planning. On May 30 Lukidot published [such a tool](https://discord.com/channels/193619269794267137/266676732122103831/1510341730288013372) and [an alignment of this season](https://discord.com/channels/193619269794267137/201593678899314688/1510334397583458496) made with it.

On December 25, 2026, mnat published [signs that seasons 16 and 17 are pictures sent row by row](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl): in season 17, hidden colors are predicted better from the rows above and below than in any shuffled copy. mnat also proposed a width of 100 for the eight largest seasons. [[test-log-sizes#are-the-eight-large-seasons-100-videos-wide|As posted, season 17 repeats most clearly at 95]], which does not exclude 100, because missing videos shorten the distance.

<details class="data" markdown="1"><summary>Known pictures placed at all 26 widths</summary>

<span id="known-pictures"></span>Each picture was given the season's colors and length, and the stated share of its pixels was removed[@7].

| True width | <!--table-->Removed | Best width | Score |
| --- | --- | --- | --- |
| 84 | 25% | 88 | 0.547 |
| 95 | 25% | 136 | 0.674 |
| 108 | 25% | 132 | 0.272 |
| 120 | 10% | 148 | 0.476 |

Only the picture 95 wide exceeds the 0.663 of the best scrambled copy, and it does so at a wrong width.

</details>

<details class="data" markdown="1"><summary>Scores of the whole season at 32 widths</summary>

The test plan had 26 widths, from 60 to 160 in steps of 4. The six marked with an asterisk were tried afterward and were not judged[@5].

| Width | <!--table-->Score | Width | Score | Width | Score | Width | Score |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 60 | 0.379 | 92 | 0.566 | 115* | 0.636 | 132 | 0.628 |
| 64 | 0.414 | 96 | 0.650 | 116 | 0.685 | 136 | 0.642 |
| 68 | 0.425 | 100 | 0.661 | 117* | 0.691 | 140 | 0.668 |
| 72 | 0.463 | 104 | 0.619 | 118* | 0.613 | 144 | 0.610 |
| 76 | 0.534 | 108 | 0.628 | 119* | 0.673 | 148 | 0.631 |
| 80 | 0.177 | 112 | 0.681 | 120 | 0.614 | 152 | 0.607 |
| 84 | 0.269 | 113* | 0.647 | 124 | 0.678 | 156 | 0.680 |
| 88 | 0.368 | 114* | 0.666 | 128 | 0.624 | 160 | 0.605 |

</details>

<details class="data" markdown="1"><summary>Repeated runs of the season and its three closest copies</summary>

Each was placed eight more times with other random starts, at the width that had scored highest for it[@7].

| List | <!--table-->Width | First score | Average of eight | Lowest to highest |
| --- | --- | --- | --- | --- |
| Season 17 | 116 | 0.685 | 0.653 | 0.636 to 0.673 |
| Turned copy 20 | 120 | 0.605 | 0.547 | 0.518 to 0.582 |
| Copy in pieces 1 | 116 | 0.631 | 0.391 | 0.206 to 0.542 |
| Copy in pieces 2 | 128 | 0.663 | 0.267 | 0.159 to 0.349 |

</details>

<details class="data" markdown="1"><summary>History and limits of the tests</summary>

- **First layouts.** The season was placed on December 23, 2026, at a width of 100, in [[test-log-sizes#do-upload-times-show-the-gaps-in-seasons-16-and-17|a test of the upload times]]. On December 24 it was compared with ten copies at the same width. It failed the rule set beforehand, which was then replaced by another, and [[test-log-sizes#can-the-pictures-of-the-original-series-be-straightened|passed the new one]] with 0.556 against 0.360.
- **Trained program.** Its first comparison, also on December 24 and with ten copies, gave 0.709 against 0.539.
- **Free width for turned copies.** In the first test of the table, the 20 turned copies were also placed at the best of eight widths by estimated fit. The highest then reached 0.537, against 0.547 for the season at 100[@24].
- **Average of five fifths.** This test was made on December 27, 2026, after the results of the first were known. Averaging also lowers the highest copy. If every order draws one of its fifths at random, the season meets both criteria in 93% of cases.
- **Whole season.** The widths, copies and criteria were written before the first run. The repeated runs were decided after provisional scores at 13 of the 26 widths had been seen, but their criteria were written before they began. The same fifth of the videos was hidden in every run, and only three of the 36 copies were repeated.
- **Discarded runs.** The test of the whole season was begun with a slower program and started again after 60 runs. In the discarded runs the season scored 0.703 at 100 and 0.662 at 116.
- **Unknown colors.** The trained program took the eight unknown colors as black. The public program left these videos out.
- **Best of eight widths.** This test was made on December 26, 2026, after the result on the whole season was known.
- **Order of the file times.** In this order, which the public program uses as published, the season scores 0.561 against 0.449 for the best copy, and 0.578 against 0.409 for large shapes.
- **Reach of the test of upload times.** Known pictures were given the season's length and number of gaps. The test recognized 10 of 10 when three quarters of the gaps were right, 7 when half were, and 2 when a quarter were. With upload times as rough as those of [[brill|BRILL]] it recognized 1 of 10[@25].
- **Rows farther apart.** In rows of 95 videos, the difference in color is 0.49 of that between random videos for rows one apart, 0.78 for five and 0.95 for twenty[@18]. A repeated list would stay equally alike if it were complete, but missing videos would make its rows less alike too.
- **Pause before each digit.** Over all digits the pauses in the table average 4.6 seconds. The length of the season gives 5.3 seconds for each video, or 5.1 without the pause of 24 minutes. Further pauses were therefore likely left out, but the saved output does not state which[@13].

</details>
