---
title: "Season 7: one sequence of colors, started twice"
family: The numbered videos
tags: [short clips, speech, voice says letters or numbers, chosen at random, lost videos, found by this project]
summary: "A run of 7,383 one-color videos that the channel Unfavorable Semicircle posted on YouTube from April 17 to 20, 2015. It stopped after 270 videos and began the same sequence of colors again a day later with other spoken characters. The colors are likely the pixels of a picture."
date: 2015-04-17
until: 2015-04-20
channel: "[[first-channel|First channel]]"
count: "7,383"
held: "7,382"
group: first
state: partly solved
shows: "Likely a picture, begun twice and not recovered whole"
order: 7
sources: [Original_unnamed_series, "https://www.reddit.com/r/UnfavorableSemicircle/comments/46zwat/ | McSweepyPants on the seasons, February 22, 2016", "https://www.reddit.com/r/UnfavorableSemicircle/comments/4740ra/ | Reddit thread on the database of the videos, February 23, 2016", "https://www.reddit.com/r/UnfavorableSemicircle/comments/4ge9r7/ | tomasfra's composite of the videos by date, April 25, 2016"]
evidence:
  - analysis/videos.csv | every video with its number, character, color and file time
  - analysis/original-series/parts/restart.txt | the uncommon colors that return in the same order, and all pairs of runs
  - analysis/video-order/more.txt | the same comparison in both orders of the videos
  - analysis/video-order/results.txt | the two openings matched, and the width tests, in both orders
  - analysis/video-order/rows.txt | the distance at which colors repeat
  - analysis/straighten3/seven.txt | the empty places compared with the losses inferred from season 7a
  - analysis/straighten4/report.txt | the strict test at a width of 100
  - analysis/straighten4/five-fifths/report.txt | the strict test with every fifth of the videos hidden in turn
  - analysis/free-width/report.txt | the free choice of eight widths, the lists without rows and the known pictures
  - analysis/order-and-copies/t-order/new-7b/out.txt | the public program in the combined order
  - analysis/order-and-copies/t-order/old-7b/out.txt | the public program in the order of the file times
  - analysis/straighten2/season-7b-layout.txt | the layout of the whole of season 7b
  - analysis/straighten/season-7b-old-program-before-after.png | the layout of season 7b by the untrained program align.c
---

Season 7 consists of two of the 26 runs in which the YouTube channel Unfavorable Semicircle posted its [[original-series|original series]] of numbered videos. Its 7,383 known videos were posted from April 17 to 20, 2015. Each shows one color while [[unknown-voice|the usual voice]] says one letter or digit or, in 183 of the videos, reads all 36 of them.

The first run, season 7a, stopped after 270 videos. About 22 hours later season 7b began the same sequence of colors again, with other characters, and continued to 7,113 videos. Its colors likely form a picture when they are laid out in rows as a [[composites|composite]]. The picture has not been recovered whole, because an unknown number of videos is missing.

::image analysis/video-order/season-7-restart.png | The colors of the first 30 videos of season 7a (top) and season 7b (bottom), in the order of posting. White lines join equal colors that are uncommon in the original series. Both rows begin with bright red, pass through pink and mauve to grays, and reach a very dark blue

| Statement | Certainty |
| --- | --- |
| Season 7b begins the sequence of colors of season 7a again, with other characters | **Proven** |
| Each of the two openings lacks videos that the other contains | **Proven** |
| The colors of season 7b repeat at a distance of about 77 videos, as rows would | **Very likely** |
| The videos are the pixels of a picture | **Likely** |
| The colors are a slowly changing cycle and not a picture | **Possible** |
| The width of a row, and the number and places of the missing videos | **Unknown** |
| What the picture shows | **Unknown** |
| Why the first run stopped, and how the characters were selected | **Unknown** |

The words of certainty are [[words#term-proven-very-likely-likely-possible-unknown|defined in the glossary]].

## Two beginnings of one sequence <span id="the-same-picture-begun-again"></span>

The repetition shows in the uncommon colors, those used at most 12 times in the whole series. Season 7a has 139 videos with such a color. Of these, 44 return in the same order among the first 330 videos of season 7b, far more than in any control[@6]:

| Compared with season 7a | <!--table-->Uncommon colors in the same order |
| --- | --- |
| Opening of season 7b | 44 |
| 130 later places in season 7b | at most 8 |
| Opening of season 7b, shuffled 20 times | at most 22 |
| Opening of season 7b, backward | 10 |

The characters do not return with the colors. In season 7a the voice says only "0" and "1", whereas season 7b uses all letters and digits. These five pairs come from the first 12 videos of each part[@47]:

| Color (red, green, blue) | Season 7a | Season 7b |
| --- | --- | --- |
| 224, 8, 51 | ♐275504, "0" | ♐453643, "8" |
| 203, 73, 101 | ♐387327, "1" | ♐260763, "O" |
| 169, 121, 135 | ♐397280, "0" | ♐999034, "N" |
| 112, 115, 126 | ♐716461, "0" | ♐803218, "Z" |
| 128, 128, 138 | ♐906049, "0" | ♐756126, "R" |

The same pixel could therefore be posted with different characters. No other two of the larger runs share a sequence in this way[@7], but two very short seasons also [[original-series-seasons#the-same-colors-with-other-characters|repeat colors with other characters]].

### Differences between the two openings

The 270 videos of season 7a correspond to about the first 224 of season 7b. If only identical colors are matched, 104 videos occur only in season 7a and 58 only in season 7b[@8]. If unequal colors may also be matched, [[missing-videos#two-copies-of-one-sequence|the numbers fall]] to 64 and 25[@9].

Both openings are thus incomplete, but the individual missing videos cannot be named with certainty. Whether they were never uploaded, were refused by YouTube or were deleted is unknown.

## Visible shapes

As posted, the colors of season 7b form thin streaks of gray, red and dark blue. A program can bring the rows into line by leaving places empty where the colors suggest that a video is missing. The trained program, which made the layout on the right, has learned from public-domain pictures and drawings which color is probable at a place.

::image analysis/straighten2/season-7b-two.png | Season 7b with 100 videos to a row, as posted (left) and as placed by the trained program, which leaves room for missing videos (right). Brown marks the 2,527 places left empty. The width is not established

In this layout the streaks gather into large areas:

- a broken red band that runs down near the center
- a light gray patch to the left of its upper part
- a light gray area along its right side, which joins another across the bottom
- dark blue over most of the left half and much of the right edge

`align.c`, a program without training, [shows the same four areas](/wiki/file/analysis/straighten/season-7b-old-program-before-after.png). The two programs disagree about the top. The trained program places red in both upper corners, and `align.c` in one block right of the center[@51]. The position of the top is therefore not established.

## Posting

The table gives the upload times listed in a database of February 2016. A second record is the time stored with the saved file, here called the file time. The [[words#term-combined-order|combined order]] of the videos [[original-series#order-of-the-videos|is made from both]].

| Part | First video | Last video | Videos held | Sound |
| --- | --- | --- | --- | --- |
| 7a | ♐533938, April 17, 04:34 UTC | ♐669896, April 17, 05:31 | 270 | 0 and 1 |
| 7b | ♐453643, April 18, 03:26 | ♐725033, April 20, 08:28 | 7,112 | All characters |

Season 7a began 3 days 14 hours after [[original-series-seasons|season 6]], which also uses only "0" and "1". Season 8 followed on April 22 at 02:48[@1, 2]. One known video of season 7b, ♐819728, listed on April 19 at 21:14, is not held[@4].

Without pauses of 20 minutes or more, the season averaged 3.3 videos per minute[@3]. Season 7b ran for almost 31 hours without such a pause, and then had nine, of 23 to 143 minutes[@1]. Their cause is unknown.

## Colors

Season 7b has 1,378 different colors[@13]. Light grays, very dark blues and bright reds are the most frequent, and the commonest is a light gray, (172, 171, 176), with 448 videos[@14]. In seasons 7a and 7b together, 56% of the videos have a brightness below 64 on a scale of 0 to 255[@12].

::composite clips/season-7b@78 | The colors of season 7b in the order of the file times, 78 to a row, without room for missing videos

### Exact copies

Among the videos of season 7 are [[test-log-letters#exact-copies-in-the-whole-channel|2,910 pairs]] that are identical in picture and sound as saved. All have very dark colors, on which the black dot that most videos of the series contain cannot be seen[@15]. They may have differed when they were sent.

In seasons 6, 9 and 11, exact repeats are [[missing-repeats|almost absent where they can be recognized]], likely because YouTube refused them. Season 7 has too few suitable pairs to show whether this happened there as well[@16].

## Letters and digits

In season 7a the voice says "0" 137 times and "1" 133 times. It changes from one digit to the other about as often as in a random sequence[@17].

In season 7b, 6,929 videos have a single character, and 183 contain the whole reading from which the characters were cut[@2]. The characters are used about evenly. Their counts range from 153 for G to 222 for E, where an even use would give about 192. Differences of this size arise by chance[@12].

No message has been found in the characters. The article on [[letters|the spoken letters]] describes the searches. [[test-log-letters#ciphers-and-reading-orders-in-the-original-letters|Simple ciphers and other reading orders]] and [[test-log-letters#dictionary-words-in-the-original-letters|a count of English words]] gave what chance gives. Both used the order of the file times, so that a message in the true order [could have been missed](#order-of-the-letter-searches).

The characters do not depend on the colors: videos of the same color say the same character in 11,311 pairs, where chance gives 11,279[@14]. How the characters were selected is unknown.

## Repetition of the colors

If a picture is posted row by row, each video resembles the one posted a full row earlier. The repetition in season 7b was compared with 1,000 shuffled copies, and with 1,000 copies made of pieces of six videos in random order. The criterion was that fewer than 10 of each 1,000 be as strong. It was met in the combined order only[@21]:

| Order of the videos | <!--table-->Clearest distance | Shuffled copies as strong | Copies in pieces as strong |
| --- | --- | --- | --- |
| Combined | 77 | 0 | 0 |
| File times | 78 | 26 | 71 |

The distance is not the width of the picture, because each missing video shortens the row in which it stood. In 14 successive parts of season 7 the clearest distance varies between 63 and 87, and is shortest near the beginning[@22]. This would result if more videos were missing there than later.

A fixed list of colors that is posted again and again is excluded. It would contain only about as many colors as a row has places, whereas season 7b has 1,378.

## Tests of the rows <span id="newest"></span>

A program that may leave places empty [[missing-videos#gaps-from-the-colors|brings any list of colors into line to some extent]]. A layout therefore counts as evidence only if it is better than those of scrambled copies that the same program has treated.

The strictest tests use the middle 1,800 videos of season 7b. About one fifth of them is hidden from the program, and only the hidden videos are scored. The row score states how much closer a hidden color is to the video above it than to those beside it, and is 0 when rows do not agree. The shape score states whether large shapes continue over 2 to 8 rows.

The scrambled copies keep parts of the true order. They are of [three kinds](#kinds-of-copies):

- turned copies, 20 in each test, in which each row is shifted sideways by a random amount
- copies in pieces of 20 to 60 videos, which stand in random order
- for the trained program only, copies in which every video is moved by up to half a row

The shape score is compared with the turned copies alone. The public program, `season_gaps.py`, is a simpler one that readers can run. All tests but the last use the combined order:

| Test | <!--table-->Row score | Highest copy | Copies | Shape score | Highest turned copy |
| --- | --- | --- | --- | --- | --- |
| Trained, 100 wide | 0.488 | 0.347 | 36 | 0.552 | 0.293 |
| The same, average of five hidden fifths | 0.494 | 0.315 | 36 | 0.541 | 0.191 |
| Trained, best of 8 widths | 0.546 | 0.404 | 36 | 0.539 | 0.247 |
| Public, 100 wide | 0.336 | 0.269 | 40 | 0.543 | 0.411 |
| Public, 100 wide, order of the file times | 0.117 | 0.138 | 40 | 0.464 | 0.347 |

Season 7b is above every copy in the first four tests[@23, 24, 25, 26]. The result of the trained program does not depend on which videos were hidden, because the season exceeds all copies with each of the five fifths alone[@24]. In the last test the rows fail: two of the 40 copies score at least as high as the season[@27].

The whole of season 7b also scored above [its scrambled copies](#whole-season), which were easier to surpass because none had turned rows[@28, 29, 30].

### Strength of the evidence

A picture is likely. It is not proven, for three reasons:

- **Order.** With the public program the rows pass only in the combined order, and the trained program was not tested against copies in any other. The combined order was [[test-log-original#which-results-rest-on-the-order-of-the-original-series|chosen because it makes neighboring colors alike]], which may favor the season over its copies.
- **Shared data.** The tests use the same videos and are not independent. Five seasons were given the first of them. If none contained a picture, the chance that at least one would still pass the criterion for rows is about 1 in 8[@31].
- **A changing cycle.** Colors that recur in a cycle and change slightly with each round would bring the rows into agreement as a picture does. This was not tested.

A slow change of color without rows or cycles does not explain the scores. Four lists with the colors of the season and such a change reached a row score of at most 0.140[@25].

## Width of a row <span id="row-width"></span>

The width is unknown. [Five tests](#calculation-of-the-width) gave five different answers, from 92 to about 110, all larger than the 77 videos after which the colors repeat.

One of these tests is possible only in this season, because season 7a shows how much of the opening is missing from season 7b. From the opening alone it gives about 110, with a range of 94 to 133[@34]. The estimate is weak. Another matching of the two openings gives about 82, and the distance measured in the whole of season 7b [gives 135](#calculation-of-the-width)[@9, 55]. Two of the three criteria set for an exact width were also not met[@34].

The best width is a poor guide in the other tests. Four known pictures 100 wide were given the colors and length of the season, and the program preferred 108 to 132 for them[@25]. The areas described above appear at more than one width:

::image analysis/free-width/widths.png | The middle 1,800 videos of seasons 5, 16 and 7b as placed by the trained program, 100 wide (left) and at the width with the highest score (right). In season 7b, the bottom row, the gray patch, the red band and the gray area beside it stand in the same arrangement at both widths. Black places were left empty. None of the widths is established

mnat, a member of the community, proposed a width of 100 for the eight largest seasons. [[test-log-sizes#are-the-eight-large-seasons-100-videos-wide|Season 7 does not repeat at 100 as posted]], but this does not exclude the width, since missing videos could shorten the distance to 77.

## Places of the missing videos <span id="missing-videos"></span>

The number of empty places is [[missing-videos#number-of-missing-videos|no count of missing videos]], because it depends on the program. At 100 wide, `align.c` left 2,451 places empty in season 7b, and `st.py`, another program without training, 3,066[@37].

The places are uncertain as well. In five runs of the trained program, each with a different fifth of the videos left out, 71% of neighboring videos stayed together within one column. The runs agree least between about videos 530 and 1,320, near the top of the layout[@38].

Season 7a allows a direct check, which the layout does not pass. By a third matching of the two openings, season 7b appears to lack videos at 45 places. The trained program has a gap within three steps of 76% of these places, but the same gaps moved along the season reach 72%[@10].

The upload times do not show the gaps either. [[test-log-original#do-the-upload-times-place-the-lost-videos-of-the-eight-large-seasons|Six rules that place gaps by the pauses]] all made the repetition of the colors less clear[@39]. The pauses therefore do not show most gaps correctly, but [a weaker trace](#gaps-from-the-upload-times) is not excluded[@54].

## Earlier work

When McSweepyPants, a member of the community, [first divided the channel's videos into seasons](https://www.reddit.com/r/UnfavorableSemicircle/comments/46zwat/) on February 22, 2016, all runs of April 2015 were still one season, called GENESIS. They noted in it "a very long string of 1's and 0's," which joins season 6 and season 7a. According to the same discussion, bruccoli and yohan12 had begun to transcribe the digits.

The next day its_safer_indoors announced a database of the videos, and [a comment in that thread](https://www.reddit.com/r/UnfavorableSemicircle/comments/4740ra/) gave the number of videos for each day. The four numbers for April 17 to 20 add up to 7,383, as many as are known today. On April 25, 2016, tomasfra [arranged the series by date](https://www.reddit.com/r/UnfavorableSemicircle/comments/4ge9r7/) and suspected that videos were missing, as told in the article on [[missing-videos#earlier-work|missing videos]].

Dom published [a list of the colors, times and characters](https://discord.com/channels/193619269794267137/266676732122103831/843733490339938334) on May 17, 2021. On January 22, 2022, crackedMagnet stated that seasons 1 to 8 [use only 37 sound files](https://discord.com/channels/193619269794267137/193619269794267137/934300548646182922), which holds for season 7.

The community's wiki notes that the first 270 videos of season 7 contain only "0" and "1", and draws the season with 78 videos to a row. It also shows the colors as points in space, in a view made by Lukidot. No statement that the colors begin again was found from before this project's test of December 23, 2026.

<details class="data" markdown="1"><summary>The two beginnings: the order of the file times, and all other pairs of runs</summary>

The program `restart.py`, which readers can run, uses the file times alone. It finds 43 uncommon colors in the same order, at most 7 at later places, at most 19 after shuffling and 10 backward. Of the 43 pairs, one has the same character, as chance would give[@5].

All 325 pairs of runs were compared, with season 7 counted as two. The order was tested where a pair shares at least five colors that each run uses at most three times. In seasons 7a and 7b it agrees by 5.7 standard errors, and in no other pair by more than 2.0[@7].

[[test-log-original#how-many-series-is-the-original-series|The test that divides the series into seasons]] finds a break between the two parts because of the pause of 21 hours 55 minutes and the change of sound, although the colors stay largely the same. None of the nine pauses inside season 7b marks a new season[@1].

</details>

<span id="calculation-of-the-width"></span>

<details class="data" markdown="1"><summary>Tests of the width, and the calculation of about 110 from the two openings</summary>

All tests were made in December 2026.

| Test | <!--table-->Videos | Best width |
| --- | --- | --- |
| [[test-log-sizes#row-widths-of-seasons-16-17-and-others|Lowest misfit between rows]], December 23 | All | 100, no clear winner |
| [[test-log-original#season-7s-two-copies-merged|Opening compared with season 7a]], December 23 | Opening | About 110; 94 to 133 |
| [[test-log-sizes#can-the-pictures-of-the-original-series-be-straightened|Untrained program `st.py`]], December 24[@32] | All | 98; 94 nearly as good |
| [[test-log-sizes#does-a-trained-model-of-pictures-place-the-videos-better|Trained program]], December 25[@33] | All | 104; 88 to 132 nearly as good |
| [[test-log-sizes#does-the-lead-of-seasons-5-7b-and-16-survive-a-free-choice-of-row-width|Trained program, 8 widths]], December 25[@25] | Middle 1,800 | 92; 100 next |

`st.py` prefers a width of 84 in the first half of season 7b and 100 in the second[@32]. The trained program prefers 104 and 144[@33]. In the test of December 24, known pictures with 35% of their pixels removed [[test-log-sizes#can-the-pictures-of-the-original-series-be-straightened|appeared too narrow in all ten cases]], by 8 to 35 columns.

The second test rests on two figures. Near the opening the colors repeat after 62 videos[@35]. If only identical colors are matched, season 7b holds 56% of the opening, with a range of 47 to 66%[@34]. The distance divided by the share gives the width. The shares are rounded here, so that the last line differs by one from the division:

| Share held | <!--table-->Width |
| --- | --- |
| 66% | 94 |
| 56% | About 110 |
| 47% | 133 |

Other figures give other widths. If unequal colors are paired as well, season 7b holds 76% of the opening[@9], and the same calculation gives about 82. The distance is also longer in the whole of season 7b than near the opening. This program measures it as 76, which gives a width of 135, with a range of 115 to 162, if the share of 56% holds throughout[@55]. The share is known for the opening only.

Of three criteria set beforehand for an exact width, only one was met: the repetition is stronger than in 99% of shuffled copies. The best width changed with the assumed share, and the two halves of the season gave different distances. The calculation itself was chosen after the results had been seen[@34]. With losses like those of season 7b, the test [[test-log-original#season-7s-two-copies-merged|found the true width]] in 48 of 108 trials, made with nine known pictures at twelve widths each[@56].

</details>

<details class="data" markdown="1"><summary>Scores of the middle part at eight widths, and four known pictures</summary>

The trained program placed the middle 1,800 videos and their 36 scrambled copies at eight widths. The last line counts the copies that score at least as high as the season at the same width[@25, 42].

| Width | <!--table-->76 | 84 | 92 | 100 | 108 | 116 | 124 | 132 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Row score | 0.333 | 0.403 | 0.546 | 0.488 | 0.397 | 0.397 | 0.468 | 0.437 |
| Copies as high | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |

Four known pictures, all 100 wide, were given the season's length and colors, and [[test-log-sizes#does-the-lead-of-seasons-5-7b-and-16-survive-a-free-choice-of-row-width|26% of their pixels were removed]], the share assumed to be missing from the season. Three of the four scored above the highest copy of the season, 0.404, and one of the four met the criterion for shapes[@25]. A picture can therefore fail this test, which season 7b passed.

| Known picture | <!--table-->Best width | Row score |
| --- | --- | --- |
| 1 | 132 | 0.430 |
| 2 | 108 | 0.282 |
| 3 | 116 | 0.683 |
| 4 | 108 | 0.447 |

</details>

<span id="whole-season"></span>

<details class="data" markdown="1"><summary>Scores and empty places of the whole of season 7b, compared with scrambled copies</summary>

Each program placed season 7b at 100 wide with one fifth of the videos hidden. Half of the copies are in pieces of 20 to 60 videos in random order, and half are fully shuffled. The scores of different programs cannot be compared with one another, only with the copies in the same line[@28, 29, 30]. The season is above all copies in each line. The test in the first line had begun with another rule, which the season failed and which [was replaced](#rule-that-was-replaced).

| Program | <!--table-->Row score | Best in pieces | Best shuffled | Copies |
| --- | --- | --- | --- | --- |
| `align.c` or `st.py`, the better of the two | 0.305 | 0.131 | 0.031 | 10 |
| Trained | 0.403 | 0.230 | 0.022 | 10 |
| `coordinator_check.py` | 0.467 | 0.238 | 0.024 | 6 |

`align.c` and `st.py` are not trained. `coordinator_check.py` is a simple program that was written separately as a check.

Whether the season has more or fewer empty places than its copies depends on the program and the kind of copy[@29, 30]:

| Program | <!--table-->Season | Copies in pieces | Shuffled copies |
| --- | --- | --- | --- |
| Trained | 2,470 | 5,663 to 6,571 | 634 to 787 |
| `coordinator_check.py` | 3,239 | 7,517 to 8,183 | 6,828 to 7,786 |

With no videos hidden, `align.c` left 2,451 places empty, the trained program 2,527 and `st.py` 3,066[@36, 37].

</details>

<details class="data" markdown="1"><summary>Row score and empty places in ten parts of season 7b, and an average of 36 layouts</summary>

The trained program placed the whole of season 7b at 100 wide. The scores are those of the hidden videos, with every fifth hidden in turn. They are 0.408 for the whole, 0.384 for the first half and 0.431 for the second[@36]. No scrambled copies were scored part by part.

| Videos | <!--table-->Empty places | Row score |
| --- | --- | --- |
| 1 to 711 | 36% | 0.378 |
| 712 to 1,422 | 38% | 0.371 |
| 1,423 to 2,133 | 31% | 0.442 |
| 2,134 to 2,844 | 23% | 0.239 |
| 2,845 to 3,556 | 24% | 0.500 |
| 3,557 to 4,267 | 24% | 0.486 |
| 4,268 to 4,978 | 19% | 0.439 |
| 4,979 to 5,689 | 19% | 0.505 |
| 5,690 to 6,400 | 15% | 0.391 |
| 6,401 to 7,112 | 26% | 0.346 |

The longest stretch in which at least half of the neighbors stayed together in every row runs from video 2,609 to 6,251, with 79% kept. In the middle 1,800 videos the share is 80%[@38]. This shows where the program is steady, and not where it is right.

::image analysis/straighten2/season-7b-averaged.png | Season 7b at 100 wide, as the average of 36 layouts by the trained program. Many of the colors are mixtures that occur in no video. The width is not established

</details>

<details class="data" markdown="1"><summary>Further tests of the letters and digits</summary>

- <span id="order-of-the-letter-searches"></span>**Order of the searches.** The combined order gives 49% of the videos in season 7b another successor than the file times do[@11]. The search for ciphers [[test-log-original#which-results-rest-on-the-order-of-the-original-series|was not repeated in it]], and words were sought again only in the characters read straight on.
- **Even use.** The [[words#term-chi-square|chi-square]] of the 36 characters in season 7b is about 43, where 35 is expected[@12].
- **Repeated sequences.** No sequence of six or more characters occurs twice in the season, or in this season and another with the full set of characters[@19].
- **Neighbors.** The pairs of neighboring characters are as uneven as in 19% of random orders[@18].
- **Whole readings.** They are 2.6% of the videos, close to the 2.7% expected if they were one of 37 equally likely sounds. A whole reading follows another 12 times, where 5 are expected, which chance reaches in 0.4% of cases[@18]. This is one of many comparisons and has no known meaning.
- **Random number generators.** [[test-log-letters#did-a-common-generator-from-any-seed-pick-the-letters-or-titles-of-the-original-series|A search]] through every starting number of a common generator, and through seven simpler ones, found no match of more than 15 characters in any season, where 25 were required[@20]. It covers only certain ways of using a generator.

</details>

<details class="data" markdown="1"><summary>The order of the videos and its effect on the results</summary>

The combined order gives 49% of the videos in season 7b another successor than the file times do[@11]. The average difference in color between neighboring videos is a measure of the order, because the colors of a picture change gradually. The table gives it for the whole of season 7. In the last line, the moves that turn the order of the file times into the combined order were given to other videos of the season, in 200 copies[@44].

| Order of the videos | <!--table-->Average difference |
| --- | --- |
| Combined | 23.66 |
| File times | 31.24 |
| Listed times | 33.20 |
| Same moves given to other videos | 38.17 to 40.55 |

The combined order also raises the row score of an untrained program. With `align.c` at 100 wide it is 0.152 in the order of the file times and 0.291 in the combined order[@45].

Even the combined order is not exact. There are 48 colors that occur once in each of the two openings. Half of these pairs lie within about 3 places of where the matching puts them, and 23% of the nearby pairs stand in the opposite order[@48].

Reading orders other than rows, such as rows that run back and forth, were also tried on the whole of season 7, without room for missing videos. The best score in the combined order was 4.0, and the highest shuffled copy reached 5.4[@43]. Plain rows did no better in this test. The method is described [[test-log-pictures#other-pixel-orders|in the test log]].

</details>

<span id="kinds-of-copies"></span>

<details class="data" markdown="1"><summary>Kinds of scrambled copies, history and limits of the tests</summary>

- **Number of copies.** The 36 copies of the trained program are 20 turned ones, 10 in pieces and 6 with moved videos[@52]. The 40 of the public program are 20 turned ones and 20 in pieces[@53].
- <span id="rule-that-was-replaced"></span>**Rule that was replaced.** Season 7b failed the rule fixed first for the layouts of December 24, 2026. [[test-log-sizes#can-the-pictures-of-the-original-series-be-straightened|The rule was replaced]] after season 17 had failed it and before the results of the other seasons had been looked at. Season 7b met the new one.
- **Width of 100.** This width had been chosen on the true order, which favors the season. The free choice of eight widths was made to remove this advantage. Even at 100, the season scores above the best that any copy reaches at any of the eight[@25].
- **Average of five fifths.** This test was made on December 27, 2026, after the results of the first were known. Averaging also lowers the highest copy.
- **Order of the file times.** The public program uses this order as published, so that a reader who runs it obtains the fifth result of the table and not the fourth. Its shape score is above that of every turned copy in both orders[@26, 27].
- **Repetition in season 7a.** The first part is too short to show rows of its own. Its clearest distance is 77, but 28 of 200 shuffled copies are as strong[@49].
- **Merged opening.** The two openings joined into one list of 328 pixels repeat most clearly at 97 in the combined order, and no scrambled copy repeats as strongly. In the order of the file times the distance is 95, and 8.8% of the copies are as strong[@50]. The list is only about three rows long, and an estimated 79% of the pixels of the opening are in it. A full row would therefore be longer than 97, at about 123.
- **Check against season 7a.** The third matching joins 140 videos of the two openings in one sequence. Some of these pairs are chance, because 76 to 99 are joined even when season 7a is shuffled. At the exact step, the trained program finds 20% of the 45 places, and the moved gaps 28%[@10]. The layout by `align.c` has a gap within three steps of 56% of them, and moved gaps reach 56% as well. For `st.py` the figures are 98% and 95%[@46].
- <span id="gaps-from-the-upload-times"></span>**Gaps from the upload times.** A score states how clearly the colors repeat at one distance. It is 0.192 as posted, and lower with each of the six rules. With one gap for every 12 seconds of extra pause it is 0.100, and 237 of 1,000 lists with the same gaps moved along the season score at least as high. By this count the closest rule is the one that leaves a gap for each further usual pause that fits into a long one. Its score is 0.109, at a distance of 100, and 48 of 1,000 lists score at least as high. It fails as well, because at most 1 was allowed[@39]. In the opening, none of the six rules met the criterion for finding the losses inferred from season 7a[@40].
- **Reach of the test of upload times.** Known pictures of the length of season 7b passed in 10 of 10 trials when three quarters of the gaps were placed correctly, and in 5 of 10 when half were. They also passed in only 5 of 10 with pauses as inexact as those of [[brill|BRILL]], a later series whose missing numbers are known[@54].
- **Pauses at the empty places.** In the layout by `align.c` the pauses at the empty places averaged 12.53 seconds, and those elsewhere 12.01. With the gaps moved, 67 of 1,000 copies showed as large a difference[@41].
- **Exact repeats.** Where the dot is visible, 121 pairs share color and dot. None has the same sound, where chance would give between three and four. Among the videos without a visible dot, 4,929 pairs agree in average color and character, about as many as the 5,025 that chance gives. If their dots stood at different places when they were sent, only about two exact repeats would be expected, and their removal would not be noticed[@16].
- **Rows farther apart.** In rows of 78 videos, the difference in color is 0.64 of that between random videos for rows one apart, 0.83 for five and 0.97 for twenty[@13]. A repeated list would stay equally alike if it were complete, but missing videos would make its rows less alike too.

</details>
