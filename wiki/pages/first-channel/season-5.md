---
title: "Season 5: letters and digits, and rows that likely form a picture"
family: The numbered videos
tags: [short clips, speech, voice says letters or numbers, chosen at random, lost videos]
summary: "A run of 5,301 one-color videos that the channel Unfavorable Semicircle posted on YouTube on April 9 and 10, 2015. Most have one spoken letter or digit, and the colors are likely the pixels of a picture with an unknown number of pixels missing."
date: 2015-04-09
until: 2015-04-10
channel: "[[first-channel|First channel]]"
count: "5,301"
held: "5,301"
group: first
state: partly solved
shows: "Likely a picture, not recovered whole"
order: 5
sources: [Original_unnamed_series, "https://www.reddit.com/r/UnfavorableSemicircle/comments/4740ra/ | Reddit thread on the database of the videos, February 23, 2016", "https://www.reddit.com/r/UnfavorableSemicircle/comments/4ge9r7/ | tomasfra's composite of the videos by date, April 25, 2016"]
evidence:
  - analysis/videos.csv | every video with its number, character, color and file time
  - analysis/straighten4/report.txt | the strict test at a width of 100
  - analysis/straighten4/five-fifths/report.txt | the strict test with every fifth of the videos hidden in turn
  - analysis/free-width/report.txt | the free choice of eight widths, the lists without rows and the known pictures
  - analysis/order-and-copies/t-order/new-5/out.txt | the public program in the combined order
  - analysis/order-and-copies/t-order/old-5/out.txt | the public program in the order of the file times
  - analysis/straighten/coordinator_check.txt | the whole season placed by a separately written program
  - analysis/video-order/rows.txt | the distance at which colors repeat
  - analysis/straighten2/season-5-layout.txt | the layout of the whole season
---

Season 5 is one of the 26 runs in which the YouTube channel Unfavorable Semicircle posted its [[original-series|original series]] of numbered videos. Its 5,301 known videos were posted on April 9 and 10, 2015, within 26 hours. Each shows one color while [[unknown-voice|the usual voice]] says one letter or digit or, in 132 of the videos, reads all 36 of them.

The colors likely form a picture when they are laid out in rows as a [[composites|composite]]. When the order of posting is taken from both records of the upload times, programs that leave room for missing videos bring the rows into better agreement than those of every scrambled copy. With the times of the saved files alone, `season_gaps.py`, a program that readers can run, does not achieve this: the rows of 24 of 40 scrambled copies agree at least as well as those of the season[@19]. The agreement is weak, and the picture has not been recovered whole, because an unknown number of videos is missing at unknown places.

<span id="season-5-wrapped"></span>

::image analysis/season-17-width/frame-slide/season-5-framed.png | Season 5 in three stages, with 100 videos to a row. The left panel shows it as posted. The middle panel shows it with room for missing videos, smoothed over the empty places and moved sideways so that the columns with the most grayish videos lie at the edges. The right panel shows it after the part below a break had also been moved sideways, which was not shown to improve the picture. The width and the edges are not established

::image analysis/straighten2/season-5-two.png | Season 5 with 100 videos to a row, as posted (left) and as placed by the trained program described below, which leaves room for missing videos (right). Brown marks the 2,168 places left empty. The width is not established

| Statement | Certainty |
| --- | --- |
| The colors repeat at a distance of about 70 videos, as rows would | **Very likely** |
| The videos are the pixels of a picture | **Likely** |
| The colors are a slowly changing cycle and not a picture | **Possible** |
| The width of a row, and the number and places of the missing videos | **Unknown** |
| What the picture shows | **Unknown** |
| How the letters and digits were selected | **Unknown** |

The words of certainty are [[words#term-proven-very-likely-likely-possible-unknown|defined in the glossary]].

## Posting

The first video, ♐177952, was posted on April 9 at 17:28 UTC, 2 hours 36 minutes after the last of [[original-series-seasons|season 4]][@1]. The voice stayed the same, but the colors changed at once, and [[test-log-original#how-many-series-is-the-original-series|the test that divides the series into seasons]] finds a sure break there. The season ended on April 10 at 18:58. Season 6, with other colors and only the characters 0 and 1, followed on April 13 at 02:46[@3]. One video, ♐960855, is listed on April 11, a date that is [likely wrong by one day](#video-960855).

The season averaged 3.5 videos per minute, or one every 17 seconds[@2]. The median interval is shorter, 10 seconds, because long pauses raise the average. The longest is 6 minutes[@6].

Two records give a time for each video: the time stored with the saved file, here called the file time, and the upload time listed in a database of February 2016. The [[words#term-combined-order|combined order]] of the videos [[original-series#order|is made from both]]. It gives 47% of the videos in season 5 another successor than the file times do[@5].

## Colors

Most of the colors are blues of medium brightness. On the scale of 0 to 255 the average brightness is 106, with 9% of the videos below 64 and almost none above 192. There are 3,335 different colors. The commonest, (70, 132, 223), occurs only 41 times[@6]. The season becomes darker toward its end: the average brightness is between 107 and 116 in each of the first seven tenths, and falls to 87 in the last[@14].

::composite clips/season-5@70 | The colors of season 5 in the order of the file times, 70 to a row, without room for missing videos

### Exact copies

[[test-log-letters#exact-copies-in-the-whole-channel|No two videos of the season]] are identical in picture and sound. In seasons 9 and 11 [[missing-repeats|exact repeats were likely removed]]. Whether this also happened in season 5 is unknown. The black dot that most videos of the series contain is visible in every video here, and only one pair shares both color and dot, too few for a test[@7].

## Letters and digits

In 5,169 videos the voice says a single character, and all 26 letters and ten digits occur. The other 132 videos contain the whole reading from A to 9, from which the single characters were cut[@3]. They are 2.5% of the season, close to the 2.7% expected if the reading were one of 37 equally likely sounds.

An even use would give 144 videos for each character. The counts range from 118 for the digit 6 to 158 for 5 and 9. Their [[words#term-chi-square|chi-square]] is 21.9, where 35 is expected[@6], so that chance alone would usually produce larger differences.

No message has been found in the characters. The article on [[letters|the spoken letters]] describes the searches, of which these include season 5:

- **Ciphers and words.** [[test-log-letters#ciphers-and-reading-orders-in-the-original-letters|A search with simple ciphers and other reading orders]] and [[test-log-letters#dictionary-words-in-the-original-letters|a count of English words]] gave what chance gives. Both used the order of the file times. In the combined order the cipher search was not repeated, and words were sought only in the characters read straight on.
- **Color.** Videos of the same color say the same character in 152 pairs, where chance gives 163[@8].
- **Color, dot and title together.** [[test-log-letters#letters-against-color-dot-and-title|A test of all seasons]] found no link between them and the characters.
- **Repeated sequences.** No sequence of six or more characters occurs twice in the season, or in this season and another with the full set of characters[@9].
- **Neighbors.** The pairs of neighboring characters are slightly uneven in the combined order, to a degree that chance reaches in 5 to 9% of cases. In the order of the file times they show nothing unusual[@10].

No random number generator has been identified. [[test-log-letters#did-a-common-generator-from-any-seed-pick-the-letters-or-titles-of-the-original-series|A search]] through every starting number of the generator that selected the sounds of eight Twitter series, and through seven simpler generators, included these characters and titles. The longest match in any season had 15 characters, a length that chance gives, and 25 were required[@11]. The search covers only certain ways of using a generator.

## Repetition of the colors

If a picture is posted row by row, each video resembles the one posted a full row earlier. The colors of season 5 repeat in this way after 70 to 72 videos. The repetition was compared with 1,000 shuffled copies, and with 1,000 copies made of pieces of six videos in random order. The criterion was that fewer than 10 of each 1,000 be as strong. It was met in both orders[@12]:

| Order of the videos | <!--table-->Clearest distance | Shuffled copies as strong | Copies in pieces as strong |
| --- | --- | --- | --- |
| Combined | 70 | 0 | 0 |
| File times | 72 | 3 | 4 |

A second measurement gave a distance of 71 videos in the combined order, and found the repetition in each half of the season. It also found weaker repetitions at 138 and 205 videos, about two and three times the first distance[@32]. Rows of a picture would cause these, and so would a cycle of colors.

The distance is not the width of the picture. A missing video moves all that follow by one place, so that the true row is longer than the distance wherever videos are missing. In ten successive parts of the season the clearest distance varies between 62 and 89[@13], as it would if more videos were missing in some parts than in others.

A fixed list of colors that is posted again and again is excluded. It would contain only about as many colors as a row has places. The season has 3,335, and 176 groups remain if similar colors are counted as one[@14].

## Rows with room for missing videos

A program can leave places empty where the colors suggest that a video is missing, and so bring the rows into line. [[missing-videos#does-it-work|It does this to some extent with any list of colors.]] The result therefore counts only in comparison with scrambled copies of the season that the same program has treated.

In all tests some of the videos, about one fifth, are hidden from the program, and only these are scored:

- **The row score** states how much closer a hidden color is to the video above it than to those beside it. It is 0 when rows do not agree.
- **The shape score** states whether large shapes continue over 2 to 8 rows.

### Tests of the middle part

The strictest tests use the middle 1,800 videos. Their scrambled copies keep parts of the true order, which makes them hard to surpass. In turned copies each row is shifted sideways by a random amount, and the videos that leave it at one end enter it again at the other. In copies in pieces the season is cut into pieces of 20 to 60 videos, which are put in random order. The shape score is compared with the turned copies only. [[original-series-seasons#straightened|The comparison of all seasons]], which calls the turned copies "shifted rows", describes the tests in full.

Two programs were used. The trained program has learned from public-domain pictures and drawings which color is probable at a place, and adds no colors of its own. It was also given copies in which every video is moved by up to half a row. The public program, `season_gaps.py`, is a simpler one that readers can run. The combined order was used unless the file times are named:

| Test | <!--table-->Row score | Highest copy | Copies | Shape score | Highest turned copy |
| --- | --- | --- | --- | --- | --- |
| Trained, 100 wide | 0.252 | 0.160 | 36 | 0.271 | 0.129 |
| The same, average of five hidden fifths | 0.239 | 0.136 | 36 | 0.280 | 0.081 |
| Trained, best of 8 widths | 0.303 | 0.194 | 36 | 0.243 | 0.194 |
| Public, 100 wide | 0.191 | 0.146 | 40 | 0.340 | 0.238 |
| Public, 100 wide, order of the file times | 0.026 | 0.162 | 40 | 0.209 | 0.166 |

The season is above every copy in the first four tests[@15, 16, 17, 18]. The result does not depend on which videos were hidden, because the season scores above all copies with each of the five fifths alone[@16].

The season keeps its lead at 100 even if only the copies may choose their width, because its score there is above the best that any copy reaches at [[test-log-sizes#does-the-lead-of-seasons-5-7b-and-16-survive-a-free-choice-of-row-width|any of eight widths]][@17]. When all are compared at the same width, the season scores above every copy at six of the eight. At 124 videos to a row 15 of the 36 copies score at least as high, and at 132 one does[@38].

In the fifth test the rows fail. In the order of the file times, 24 of the 40 copies have a row score at least as high as the season, although its shape score is above that of every turned copy[@19]. The fourth and fifth tests differ only in the order of the videos. The combined order was [[test-log-original#which-results-rest-on-the-order-of-the-original-series|chosen because it makes neighboring colors alike]], which may favor the season over its copies.

::image analysis/straighten2/season-5-averaged.png | Season 5 at 100 wide, as the average of 36 layouts by the trained program. Many of the colors are mixtures that occur in no video. The width is not established

### Tests of the whole season

The whole season was placed at a width of 100 in the combined order. It was compared only with copies in pieces and fully shuffled copies, which are easier to surpass than turned ones. It scored above all of them with each of these programs:

| Program | <!--table-->Row score | Highest copy | Copies |
| --- | --- | --- | --- |
| `align.c` or `st.py`, the better of the two | 0.238 | 0.051 | 10 |
| Trained | 0.256 | 0.109 | 10 |
| `coordinator_check.py` | 0.287 | 0.195 | 6 |

The two programs in the first line are not trained[@30]. The trained program is the one used for the middle part[@28]. The program `coordinator_check.py` is a simple one that was written separately as a check and shares no code with the others[@33]. The scores of different programs cannot be compared with one another, only with the copies in the same line.

### Strength of the evidence

A picture is likely, and not proven, for three reasons:

- The agreement is weak. In the first test of the middle part the row score is the lowest of the [[test-log-sizes#do-seasons-4-5-7b-16-and-17-stand-above-copies-with-turned-rows|five seasons tested in this way]], and the next lowest is 0.455[@15].
- The tests are not independent. All use videos of the same season and nearly all use the same order, so that a fault in the order would affect them together. Without a picture, the row score of a season would exceed all 36 copies by chance in about 1 of 37 tests. Five seasons were given the first test, so that the chance of at least one such result among them is about 1 in 8[@39].
- A changing cycle of colors is not excluded. A cycle that changes only slightly with each round would bring the rows into agreement as a picture does, and was not tested.

A slow change of color without rows or cycles does not explain the scores. Four lists that have the season's colors and change as slowly reached a row score of at most 0.066[@17].

## Width of a row <span id="row-width"></span>

The width is unknown. Four tests gave four different answers, all of them larger than the 70 to 72 videos after which the colors repeat:

| Test, all in December 2026 | <!--table-->Videos | Best width |
| --- | --- | --- |
| [[test-log-sizes#row-widths-of-seasons-16-17-and-others|Lowest misfit between rows]], December 23 | All | 94; 100 nearly as good |
| [[test-log-sizes#can-the-pictures-of-the-original-series-be-straightened|Untrained program `st.py`]], December 24 | All | 100; 98 nearly as good |
| [[test-log-sizes#does-a-trained-model-of-pictures-place-the-videos-better|Trained program]], December 25 | All | 104; 96 to 124 nearly as good |
| [[test-log-sizes#does-the-lead-of-seasons-5-7b-and-16-survive-a-free-choice-of-row-width|Trained program, 8 widths]], December 25 | Middle 1,800 | 84; 92 nearly as good |

The program `st.py` also prefers 100 in each half of the season[@20], whereas the trained program gives 116 for the first half and 96 for the second[@21].

The best width is a poor guide to the true one. The test of eight widths included 12 known pictures 100 wide, four for each of seasons 5, 7b and 16. Only two of them scored highest at 100, and five at 92 to 108[@17]. In the test of December 24, known pictures with 35% of their pixels removed [[test-log-sizes#can-the-pictures-of-the-original-series-be-straightened|appeared too narrow in all ten cases]], by 8 to 35 columns. If season 5 lost a similar share, it may be wider than it is drawn here.

::image analysis/free-width/widths.png | The middle 1,800 videos of seasons 5, 16 and 7b as placed by the trained program, 100 wide (left) and at the width with the highest score (right). Black places were left empty. None of the widths is established

mnat, a member of the community, proposed a width of 100 for the eight largest seasons. [[test-log-sizes#are-the-eight-large-seasons-100-videos-wide|Season 5 does not repeat at 100 as posted]], but this does not exclude the width, since missing videos could shorten the distance to about 70.

## Places of the missing videos <span id="missing-videos"></span>

The number of empty places is [[missing-videos#seasons-4-5-6-and-10|no count of missing videos]], because it depends on the program. At 100 wide, four programs left between 2,100 and 2,589 places empty in the whole season[@22, 23, 33]:

| Program | <!--table-->Empty places |
| --- | --- |
| `align.c` | 2,100 |
| Trained | 2,168 |
| `coordinator_check.py` | 2,504 |
| `st.py` | 2,589 |

Whether the season has more or fewer empty places than its scrambled copies also depends on the program, and for the trained program on the kind of copy. The next table counts the empty places in runs with one fifth of the videos hidden, for which reason the trained program has 2,071 here and 2,168 above[@28, 33, 24]:

| Program | <!--table-->Videos | Season | Copies in pieces | Shuffled copies |
| --- | --- | --- | --- | --- |
| Trained | All | 2,071 | 6,815 to 10,932 | 500 to 631 |
| `coordinator_check.py` | All | 2,504 | 6,246 to 6,807 | 5,877 to 6,620 |
| Public | Middle 1,800 | 854 | 588 to 641 | Not run |

The places themselves are uncertain. In five runs of the trained program, each without another fifth of the videos, 68% of neighboring videos stayed together within one column. In the middle 1,800 videos it was 61%. In videos 61 to 2,132, the longest stretch in which at least half stayed together in every row, it was 76%[@25]. This shows how steady the program is, and not whether it is right. In the layout by `align.c`, 57 of 75 rows are [[test-log-sizes#can-the-pictures-of-the-original-series-be-straightened|uncertain by more than three columns]].

The upload times do not show the gaps. [[test-log-original#do-the-upload-times-place-the-lost-videos-of-the-eight-large-seasons|Six rules that place gaps by the pauses]] were tested by a score that states how clearly the colors then repeat at one distance. All six lowered it. With one gap for every 12 seconds of extra pause it fell from 0.193 to 0.106, and 160 of 1,000 lists with the same gaps at other places scored at least as high[@26].

It is therefore excluded that the pauses show most gaps correctly. They may still be as unreliable a sign as in [[brill|BRILL]], a later series whose missing numbers are known. With pauses of that kind, the test recognized known pictures of the length of season 5 in only 5 of 10 trials[@40]. One weak sign remains: the pauses are slightly longer at the empty places of the layout by `align.c`, [a difference that 19 of 1,000 lists with moved gaps equal](#pauses-at-empty-places)[@29].

## Earlier work

When McSweepyPants, a member of the community, [first divided the channel's videos into seasons](https://www.reddit.com/r/UnfavorableSemicircle/comments/46zwat/) on February 22, 2016, all runs of April 2015 were still one season, called GENESIS. The next day [a comment on the database](https://www.reddit.com/r/UnfavorableSemicircle/comments/4740ra/) of its_safer_indoors remarked on the single video listed on April 11, 2015, which is ♐960855.

On April 25, 2016, tomasfra [arranged the videos of the series by date](https://www.reddit.com/r/UnfavorableSemicircle/comments/4ge9r7/), found no width at which any part looked right, and suspected that videos were missing, as told in the article on [[missing-videos#earlier-work|missing videos]]. Dom published [a list of the colors, times and characters](https://discord.com/channels/193619269794267137/266676732122103831/843733490339938334) on May 17, 2021. On January 22, 2022, crackedMagnet stated that seasons 1 to 8 [use only 37 sound files](https://discord.com/channels/193619269794267137/193619269794267137/934300548646182922), which holds for season 5: they are the 36 characters and the whole reading.

The community's wiki lists the season with its 5,301 videos and draws it with 68 videos to a row. It also shows a view of the colors as points in space, made by Lukidot. On May 30, 2026, Lukidot published [a tool for moving each row by hand](https://discord.com/channels/193619269794267137/266676732122103831/1510341730288013372). No alignment of season 5 made with it is known to this project.

<details class="data" markdown="1"><summary>Scores of the middle part at eight widths, and four known pictures</summary>

The trained program placed the middle 1,800 videos and their 36 scrambled copies at eight widths. The last line counts the copies that score at least as high as the season at the same width[@17, 38].

| Width | <!--table-->76 | 84 | 92 | 100 | 108 | 116 | 124 | 132 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Row score | 0.243 | 0.303 | 0.295 | 0.252 | 0.258 | 0.153 | 0.078 | 0.176 |
| Copies as high | 0 | 0 | 0 | 0 | 0 | 0 | 15 | 1 |

Four known pictures, all 100 wide, were given the season's length and colors, and [[test-log-sizes#does-the-lead-of-seasons-5-7b-and-16-survive-a-free-choice-of-row-width|28% of their pixels were removed]], the share assumed to be missing from the season. Three of the four scored above the highest of the 36 copies of the season, 0.194, and one of the four met the criterion for shapes[@17]. A picture can therefore fail this test, which season 5 passed.

| Known picture | <!--table-->Best width | Row score |
| --- | --- | --- |
| 1 | 124 | 0.278 |
| 2 | 76 | 0.166 |
| 3 | 100 | 0.404 |
| 4 | 92 | 0.213 |

</details>

<details class="data" markdown="1"><summary>Row score and empty places in ten parts of the season</summary>

The trained program placed the whole season at 100 wide. The scores are those of the hidden videos, with every fifth hidden in turn. They are 0.290 for the whole season, 0.359 for its first half and 0.231 for its second[@22]. No scrambled copies were scored part by part.

| Videos | <!--table-->Empty places | Row score |
| --- | --- | --- |
| 1 to 530 | 12% | 0.334 |
| 531 to 1,060 | 30% | 0.419 |
| 1,061 to 1,590 | 36% | 0.493 |
| 1,591 to 2,120 | 33% | 0.359 |
| 2,121 to 2,650 | 33% | 0.189 |
| 2,651 to 3,180 | 38% | 0.244 |
| 3,181 to 3,710 | 33% | 0.417 |
| 3,711 to 4,240 | 26% | 0.221 |
| 4,241 to 4,770 | 14% | 0.080 |
| 4,771 to 5,301 | 27% | 0.240 |

</details>

<span id="video-960855"></span>

<details class="data" markdown="1"><summary>The video listed on April 11, 2015, and the pause before season 6</summary>

The listed time of ♐960855 is April 11 at 13:12, and its file time April 10 at 13:10[@4]. The listed date is likely wrong by one day, for two reasons:

- By the listed date the video would stand alone, 18 hours after the rest of the season.
- By the file time it falls among similar colors. Its own is (68, 69, 57). The videos written 9 seconds before it and 10 seconds after it have (65, 66, 56) and (71, 72, 62), although a blue one, (53, 115, 185), was written between the first of these and ♐960855[@31].

In the combined order it is number 3,956 of the season. [[original-series-seasons|The comparison of all seasons]] gives the pause before season 6 as 1 day 13 hours, counted from the listed time of this video. Counted from the last of the other videos, on April 10 at 18:58, it is about 2 days 8 hours.

</details>

<details class="data" markdown="1"><summary>The order of the videos and its effect on the scores</summary>

The average difference in color between neighboring videos is a measure of the order, because the colors of a picture change gradually. It is smallest in the combined order. In 200 copies, the moves that turn the order of the file times into the combined order were given to other videos of the season, and the difference was larger in all of them[@35].

| Order of the videos | <!--table-->Average difference |
| --- | --- |
| Combined | 21.43 |
| File times | 25.55 |
| Listed times | 27.27 |
| Same moves given to other videos | 29.33 to 30.72 |

The better order also raises the row score of an untrained program. With `align.c` at 100 wide it is 0.139 in the order of the file times and 0.212 in the combined order[@36]. No scrambled copies were scored in that comparison.

Reading orders other than rows, such as rows that run back and forth, were also tried without room for missing videos. The best of them scored 4.6 in the combined order, and the highest shuffled copy 5.1[@34]. Plain rows did no better in this test. The method is described [[test-log-pictures#other-pixel-orders|in the test log]].

</details>

<details class="data" markdown="1"><summary>Two further steps that were not shown to improve the layout</summary>

One step looked for the left and right edges of the picture, but the edge that it found was as clear in 24 of 36 scrambled copies. The other moved the part below a break to the side, but 9 of 36 scrambled copies gained as much from this as the season did[@27]. In [the first picture of this article](#season-5-wrapped), a video counts as grayish if its red, green and blue values differ by less than 45.

</details>

<details class="data" markdown="1"><summary>History and limits of the tests</summary>

- **First control.** On December 24, 2026, an early test compared the season with five copies in pieces. Its row score was 0.08, and that of the copies at most 0.01. The season needed 2,196 empty places and the copies 1,262 to 1,812[@37]. The condition that it need fewer than the copies [[test-log-sizes#does-the-program-that-leaves-gaps-line-up-scrambled-seasons-too|was not met]].
- **First layouts.** The whole season was placed on December 24, 2026, at a width of 100. By `align.c`, the better of two untrained programs, the row score rose from −0.021 as posted to 0.212, as the average of five hidden fifths[@23]. The season met both the rule set beforehand and [[test-log-sizes#can-the-pictures-of-the-original-series-be-straightened|the rule that later replaced it]].
- **Copies of the whole season.** For `align.c` and `st.py`, the best copy in pieces scored 0.051 and the best shuffled copy 0.042[@30]. For the trained program they scored 0.109 and 0.029[@28], and for `coordinator_check.py` 0.195 and 0.046[@33]. The whole season has not been compared with copies whose rows were turned.
- **Width of 100.** This width had been chosen on the true order, which favors the season. The free choice of eight widths was made to remove this advantage.
- **Average of five fifths.** This test was made on December 27, 2026, after the results of the first were known. Averaging also lowers the highest copy.
- **Lists without rows.** The four lists that only change slowly are an easy control, because the turned copies score higher than they do.
- **Shapes in known pictures.** The comparison of their shapes with the turned copies was added after the runs.
- **Order of the file times.** The public program uses this order as published, so that a reader who runs it obtains the fifth result of the table and not the fourth.
- **Rows farther apart.** In rows of 70 videos, the difference in color is 0.73 of that between random videos for rows one apart, 0.89 for five and 1.00 for twenty[@14]. A repeated list would stay equally alike if it were complete, but missing videos would make its rows less alike too.
- <span id="pauses-at-empty-places"></span>**Pauses at the empty places.** In the layout by `align.c` the pauses at the empty places averaged 12.06 seconds, and those elsewhere 11.30. With the gaps moved to other places, 19 of 1,000 copies showed as large a difference[@29]. The test was planned after the averages had been seen.

</details>
