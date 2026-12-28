---
title: The original series
finds: [numbers and dots, black dot, black dots]
names: [original unnamed series, unnamed series, numbered videos]
was: [season-20]
length: Mostly 4 seconds
family: The numbered videos
tags: [one pixel per clip, short clips, speech, voice says letters or numbers, chosen at random, lost videos, found by the community, known song, computer file as sound, sound used again, in the 2022 answers]
summary: "About 48,000 numbered videos posted on the YouTube channel Unfavorable Semicircle from April 2015 to February 2016. Each shows one color, and most play one spoken letter or digit. Some of the 26 runs in which they were posted are likely pictures with pixels missing."
date: 2015-04-05
until: 2016-02-05
count: "48,262"
held: "48,259"
group: first
state: partly solved
shows: "26 separate runs of colors, of which four are likely pictures"
channel: "[[first-channel|First channel]]"
order: 1
sources: [Original_unnamed_series, DELOCK, "https://www.reddit.com/r/UnfavorableSemicircle/comments/46zwat/ | McSweepyPants on the seasons, February 22, 2016", "https://www.reddit.com/r/UnfavorableSemicircle/comments/4ge9r7/ | tomasfra's composite by date, April 25, 2016"]
evidence:
  - analysis/videos.csv | every video with its number, color, character and file time
  - analysis/original-series/parts.tsv | the 26 parts with their times and sounds
  - analysis/letters-pages/facts.txt | counts of videos, characters and titles
  - analysis/original-series-page/measure.txt | sizes, lengths, dots and small seasons, measured from the files
  - analysis/video-order/rows.txt | the distance at which colors repeat, in both orders
---

The original series consists of 48,262 known videos that the YouTube channel Unfavorable Semicircle posted between April 5, 2015, and February 5, 2016. Each shows a single color, usually for four seconds, under a title such as ♐565612, and in most of them [[unknown-voice|the usual voice]] says one letter or digit. The videos were posted in 26 separate runs, called seasons. All but 391 of those held were online by August 14, 2015[@1].

::image analysis/original-series-bands/bands.png | All 48,259 videos held, drawn by this project as one pixel each in the order of their file times, from top to bottom in columns of 100, with the numbers of the larger seasons above

In some seasons each video is likely one pixel of a picture, so that the colors laid out in rows form a [[composites|composite]]. No large picture has been recovered whole, because an unknown number of videos is missing and the length of a row is not known. No message has been found in the spoken characters.

<span id="open-questions"></span><span id="what-is-unknown"></span><span id="fold-corrections-to-this-page"></span>

| Statement | Certainty |
| --- | --- |
| The sequence of colors of season 7a was begun again in season 7b with other characters, so that a character is not a property of its pixel | **Proven** |
| 26 of the 27 sounds of season 20 are cut from the video [[delock|DELOCK]] | **Proven** |
| The colors of seasons 4, 5, 7b and 16 repeat at a fixed distance, as the rows of a picture would | **Very likely** |
| Seasons 5, 7b and 17 are each a picture | **Likely** |
| Season 23 is a picture of 10 × 10 pixels | **Likely** |
| Among the videos with a visible dot, and the black ones of season 11, exact copies of earlier videos were removed, probably by YouTube | **Likely** |
| Seasons 4 and 16 are each a picture, and season 25 is one of 3 × 3 pixels | **Possible** |
| The subjects and widths of the larger pictures, and the number of missing videos | **Unknown** |
| The way in which the characters, titles and dots were selected | **Unknown** |

The words of certainty are [[words#term-proven-very-likely-likely-possible-unknown|defined in the glossary]].

## One video <span id="one-video"></span><span id="contents-of-one-video"></span><span id="fold-which-sounds-lengths-and-titles-occur"></span><span id="fold-all-kinds-of-sound-the-other-lengths-and-repeated-titles"></span><span id="fold-the-nine-videos-saved-as-sound-only"></span>

::video original-series@565612 | The first video of season 25, in which the voice says "8"

Every video whose picture is held measures 50 × 50 pixels. About 98% last four seconds. The exceptions are 749 videos of about 67 seconds, in which the voice reads the whole alphabet and the ten digits, and 322 videos of seasons 12 and 15[@15]. Nine videos are held as sound only, so that their colors were not measured.

The color does not change during a video. One dark dot, a single pixel, stands at a place that differs from video to video. It was found in 91% of the videos. All but one of the others are so dark that a dot could not be seen, so every video likely has one[@15].

The titles are numbers from 22 to 999997 without a visible order. They repeat as often as random numbers below one million would: 1,181 pairs of videos share a number, where [[test-log-letters#are-the-titles-even-draws|1,164 are expected by chance]][@1]. A title therefore states neither the place of a video in its season nor whether another video is missing.

## Course of the posting <span id="seasons"></span><span id="every-season"></span><span id="all-seasons"></span><span id="links-to-other-videos"></span>

The seasons last from less than a minute to more than two days. [[original-series-seasons|The comparison of all seasons]] gives the dates, size, sounds and test results of each.

| Period | <!--table-->Seasons | Videos held | Sound |
| --- | --- | --- | --- |
| April 5 to 22, 2015 | 1 to 8 | 25,143 | Silence in season 1, then the voice |
| May 27 to 29, 2015 | 9 and 10 | 7,324 | The voice, only "0" and "1" |
| June 12 to 18, 2015 | 11 to 14 | 2,118 | The voice; knocks and scrapes in season 12 |
| August 10 to 14, 2015 | 15 to 18 | 13,283 | [[season-15-files|Harsh noise]] in season 15, then the voice |
| December 25 to 28, 2015 | 19 to 22 | 276 | The voice, music, tones and silence |
| January 6 to February 5, 2016 | 23 to 25 | 115 | Silence in season 23, then the voice |

By the file times, and leaving out pauses of 20 minutes or more, season 1 was posted at 31.3 videos per minute. Two short silent seasons, 22 and 23, were about as fast. The other seasons of 20 videos or more had between 1.0 and 11.8 per minute[@30]. The fastest of these is season 17, which [[test-log-original#how-fast-was-each-season-posted|has 11.2 per minute]] if its one pause of 24 minutes is counted[@3].

### Division into seasons <span id="how-we-split-them"></span><span id="division-into-26-series"></span>

McSweepyPants, a member of the community, [described the separate runs](https://www.reddit.com/r/UnfavorableSemicircle/comments/46zwat/) on February 22, 2016, and named them seasons. The present division rests on a test of 65 points in the sequence at which a new season might begin. A break requires two of three signs: a long pause, another kind of sound, or colors not used before. [[test-log-original#how-many-series-is-the-original-series|The test gives 25 breaks]], of which 24 are sure and the one between seasons 13 and 14 is likely[@2].

The 26 parts are numbered 1 to 25, because the community had counted [[season-7|season 7]], which was begun twice, as one. Its two parts are called 7a and 7b.

<span id="the-supposed-season-26"></span><span id="there-was-no-season-26"></span>The community's wiki also lists a season 26 of 15 videos from February 20 to 25, 2016. Those are the times at which saved files were written again. The upload times show that [[test-log-original#was-there-a-season-26|all 15 were posted between May 29 and August 10, 2015]], in seasons 10, 12, 14 and 15[@4].

### Order of the videos <span id="order"></span><span id="order-of-posting"></span><span id="fold-the-order-within-a-few-seconds-is-uncertain"></span><span id="fold-how-the-combined-order-is-calculated-why-it-is-likely-better"></span><span id="fold-further-details-of-the-order-and-where-each-one-is-used"></span>

The exact order within a season is not known, although most tests for a picture or a text depend on it. Two records give a time for each video. One is the time stored with the saved file. The other is the upload time in [a database](https://www.reddit.com/r/UnfavorableSemicircle/comments/4740ra/) that its_safer_indoors, a member of the community, published on February 23, 2016. The two often disagree by some seconds, and many videos were posted within the same seconds.

This project combines them by taking the earlier of the file time and the listed time less 6 seconds, or less 4 in seasons 15 to 17. In this [[words#term-combined-order|combined order]] neighboring colors are more alike than in either record in 18 of 20 seasons tested. A second criterion, that the order be smoother than 200 random rearrangements of the same size, [[test-log-original#which-results-rest-on-the-order-of-the-original-series|was met in 15 of the 20]][@5]. Because the order was chosen for this likeness, tests of color are slightly favored in it. The combined order is used below unless the file times are named.

## Colors <span id="pictures-from-the-colours"></span><span id="pictures-from-the-colors"></span><span id="in-3d"></span><span id="the-colours-as-positions-in-space"></span>

The first composite of the series in the order of posting was [published by tomasfra](https://www.reddit.com/r/UnfavorableSemicircle/comments/4ge9r7/), a member of the community, on April 25, 2016. An earlier one, arranged by the numbers in the titles, had shown nothing. tomasfra saw parts with different colors divided by long pauses, but found no width at which any part looked right, and suspected that videos were missing.

tomasfra had already compared the sounds by program when they [published a partial transcript](https://www.reddit.com/r/UnfavorableSemicircle/comments/48slsm/) of this series and the later series [[brill|BRILL]] on March 3, 2016. A checksum, a short code calculated from a file, had shown about 275 different soundtracks, which they were writing down by ear. The first list of all videos with their colors, times and characters was made by Dom, another member, [on May 17, 2021](https://discord.com/channels/193619269794267137/266676732122103831/843733490339938334), also with a program that compared all the sounds. This project continues it.

Two facts from outside the series support the view that each video stands for a pixel. In [[brill|BRILL]], the next numbered series of short videos on the channel, the colors in the order of the numbers form a picture that is [[brill#the-colours-make-a-picture|known from a separate copy]]. In June 2022 an account that is [[answers-tested|likely the creator's]] published [[answers|answers to questions of the community]]. They say that "each frame was a pixel from a bigger image."

### Repetition at a fixed distance <span id="row-width"></span><span id="how-wide-is-a-row"></span><span id="fold-how-the-row-lengths-were-tested"></span>

If a picture is posted pixel by pixel, a video resembles the one posted a full row earlier. To find this distance, every video was compared with those 12 to 250 places later.

::image analysis/video-order/row-distance.png | Average difference in color between two videos of season 17, against the number of videos between them. The difference is smallest at 93 and again at twice that distance, whereas the same videos in random order (gray) show no such place

Each season was compared with two kinds of scrambled copies: 1,000 with single videos in random order, and 1,000 with pieces of six videos in random order. The criterion is that fewer than 10 of each 1,000 repeat as strongly as the season[@6].

| Season | <!--table-->Repeats at | Random copies as strong | Copies in pieces as strong | Criterion |
| --- | --- | --- | --- | --- |
| 4 | 69 | 0 | 0 | Met |
| 5 | 70 | 0 | 0 | Met |
| 7b | 77 | 0 | 0 | Met |
| 16 | 99 | 0 | 0 | Met |
| 17 | 93 | 0 | 13 | Narrowly not met |

The order matters for two of the five: by the file times, season 7b does not meet the criterion and season 17 does. Seasons 9 and 15 give weak signs at 66 and 15, and no other season repeats clearly.

These distances are not the widths of the pictures. Each missing video shortens the row in which it stood, so that the true rows are longer wherever videos are missing.

### Tests for a picture <span id="straightened"></span><span id="straightened-pictures"></span>

[[missing-videos|Programs that leave places empty]] for missing videos were applied to 13 of the larger seasons. Such a program also brings scrambled videos into line to some degree. A season therefore counts only if it scores above scrambled copies of itself in two respects: its rows agree better, and its large shapes continue better from row to row.

Five seasons passed a first test and were examined further in four tests, which use only the 1,800 videos in the middle of each season. In the strict test, a program trained on other pictures hides one fifth of the videos and is scored only on these. Two later tests change one thing each: every fifth is hidden in turn, or the season and its copies may each take the best of eight row widths. The fourth test uses `season_gaps.py`, a simpler program that readers can run[@7, 8, 9, 16, 17, 18].

| Season | <!--table-->Strict test | Every fifth in turn | Free width | `season_gaps.py` |
| --- | --- | --- | --- | --- |
| 4 | Rows not met | Met | Rows narrowly not met | Met |
| 5 | Met | Met | Met | Met |
| 7b | Met | Met | Met | Met |
| 16 | Shapes narrowly not met | Met | Shapes not met | Narrowly met |
| 17 | Narrowly met | Met | Met | Met |

"Met" means that the rows score above those of every copy, and the shapes above those of every copy whose rows were each turned around by a random amount. "Narrowly" marks a difference of less than 0.02.

- **Seasons 5, 7b and 17** meet every test, season 17 the strict one only narrowly, and are likely pictures. The tests share their videos, so they do not confirm one another independently.
- **Seasons 4 and 16** each fail two of the four and are possible pictures. The test that hides [[test-log-sizes#do-seasons-4-and-16-pass-when-every-fifth-of-the-videos-is-hidden-in-turn|every fifth in turn]], which both pass, was designed after the strict test had been seen.
- **Seasons 1, 3, 6, 9, 10, 11, 13 and 14** did not pass the first test. In [[test-log-sizes#do-seasons-3-9-and-10-carry-a-picture|a second test]] of seasons 3, 9 and 10, one or two copies of each scored as high as the season[@19, 20].

Failure does not show that a season contains no picture. With a free width, only 9 of 16 known pictures with pixels removed scored above all copies[@8, 18]. The failure of season 10 in the second test weighs more, because all four known pictures with its colors scored above its copies there[@20]. The other 13 seasons, none of which has more than 406 videos, were not tested in this way.

::image analysis/original-series-page/seasons-7b-5-pairs.png | Seasons 7b (top) and 5 (bottom), as posted at 78 and 70 videos to a row (left) and as estimated at 100 to a row by a program that leaves room for missing videos (right). The estimates are smoothed, and the width of 100 is not established

For two of the smallest seasons a layout follows from a statement or a count. [[nameless|A video without a name]], posted less than six hours before season 23, says "1 0 X 1 0", and that season has exactly 100 videos, although its colors do not confirm the width. The nine videos of season 25 fit 3 × 3.

::composite clips/season-23@10 | The 100 videos of season 23, ten to a row, in the order of the file times. A second time stored in the files [[test-log-original#does-a-second-clock-in-the-video-files-give-a-better-order|likely gives a better order]], in which seven videos change place

::image analysis/video-order/nine.png | The nine videos of season 25 with the characters spoken in them, and the square of 3 × 3 colors that they form in the combined order

### Repeated colors with different letters <span id="repeated-pictures-with-different-letters"></span><span id="the-same-pictures-with-different-letters"></span><span id="pictures-posted-twice"></span>

Three times the same colors were posted again with other characters. [[season-7|Season 7a stopped after 270 videos]], and season 7b began the same sequence again a day later. Of the colors used at most 12 times in the series, 44 return in the same sequence at the start of season 7b. The same comparison with later parts of season 7b, made as a control, gives at most 8[@10]. The two openings are not complete copies: 166 of the 270 videos of season 7a have a partner in season 7b, and 104 have none[@31]. The characters agree no more often than chance would give. The five colors of season 19 are all found in season 2 in the same order, and the six of season 24 are all in season 25[@11].

### Dots <span id="places-of-the-dots"></span><span id="fold-the-count-of-dots-at-each-place-beside-random-places"></span>

The places of the dots are [[test-log-letters#dot-positions-as-data|spread as evenly as random places]], and no message was found in them[@15]. melezov, a member of the community, [laid all the dots in one picture](https://www.reddit.com/r/UnfavorableSemicircle/comments/4951kc/) on March 6, 2016. mdw, another member, [measured their places](https://www.reddit.com/r/UnfavorableSemicircle/comments/nkm58f/) on May 25, 2021, and found no pattern either.

::image analysis/original-series-page/dots.png | How often the dot stands at each place of the frame, for the videos of the series (left) and for random places (right)

In May 2016 tomasfra [proposed a purpose](https://www.reddit.com/r/UnfavorableSemicircle/comments/4hyvgu/): two videos with the same color and sound would be identical without the dot, and YouTube would refuse the second. [[test-log-dots#which-videos-have-dots-and-were-they-there-to-make-files-differ|The absence of exact copies]] fits this explanation, but long videos, which needed no such protection, have dots too. The explanation remains possible.

## Sounds

### Spoken characters <span id="the-letters"></span><span id="fold-the-first-100-sounds-of-the-voice-from-7-april-2015"></span><span id="fold-the-first-100-sounds-of-the-voice-from-april-7-2015"></span>

In 45,182 videos the voice says one character, and 749 play [[unknown-voice|the whole reading]] from which the single characters are cut. The other 2,328 are silent or play other sounds[@1]. crackedMagnet, a member of the community, stated [on January 22, 2022](https://discord.com/channels/193619269794267137/193619269794267137/934300548646182922), that seasons 1 to 8 use only 37 sound files, which are the 36 characters and the whole reading. Season 1 is silent, however. In seasons 2 to 8 the statement holds for all but two of the 23,896 videos: ♐314972 has a second file for "B", and the saved copy of ♐400074 has no sound track[@29].

Nine seasons use all 36 characters, and season 2 all but E. Seasons 6, 7a, 9 and 10 contain only "0" and "1", and season 17 only digits. In season 2 and the nine others the 37 sounds are used about equally[@12]:

| Text | <!--table-->Length | If used evenly | Commonest | Rarest |
| --- | --- | --- | --- | --- |
| Ten seasons, 37 sounds | 28,845 | 780 each | "7", 854 | "1", 724 |
| *Pride and Prejudice*, 26 letters | 20,174 | 776 each | "E", 2,547 | "Z", 26 |

Random selection gives a less even count in 12% of cases, so that the sounds are used as evenly as chance would make them.

### Searches for a message

About 2.3 million combinations of reading order and simple cipher were scored for English, and [[test-log-letters#ciphers-and-reading-orders-in-the-original-letters|the best result is what chance gives]][@21]. Dictionary words, anagrams, repeating keys, the seasons of "0" and "1" read as bits, and links between character, color, dot and title gave nothing beyond chance. The cipher search can find a short text: of passages of 30 letters hidden in 7,500 random ones, [[test-log-letters#how-short-a-message-would-we-notice|it found 85%]][@22]. [[letters|The article on the spoken letters]] describes these searches.

The searches are limited in two ways. The cipher search used only the order of the file times, which in seasons 3 to 14 gives 41 to 57% of the videos another successor than the combined order does[@5]. The other searches were repeated in the combined order with the same result, although dictionary words were then sought only in the characters read straight on[@33]. No search could detect proper encryption or text with missing characters.

One irregularity has no known cause. Pairs of neighboring characters are [[test-log-original#why-are-the-pairs-of-neighboring-sounds-uneven|slightly more uneven than expected]] in the combined order, to a degree that about 2 of 1,000 random orders reach[@23]. [[brill|BRILL]], a later series of the channel, does not show it, and an accident is the most likely explanation.

### Selection by a generator

Eight later series on [[twitter|Twitter]] had their sounds selected by [[posting-machine|a random number generator]] of Microsoft's .NET. [[test-log-letters#did-a-common-generator-from-any-seed-pick-the-letters-or-titles-of-the-original-series|A search of all 2,147,483,648 starting numbers]] of that generator, and of seven simpler ones, found none that gives the characters or titles of the original series[@24]. The longest agreement was 15 videos, where 25 were required, and is no longer than chance gives among so many attempts. The search covers only certain ways of using a generator and does not exclude one.

### Seasons 20 and 21 <span id="season-20-is-delock-in-pieces"></span><span id="season-20-and-delock"></span>

The 173 videos of season 20 play 27 different sounds. [[test-log-soundtracks#season-20-against-delock|Twenty-six are proven to be cut from the soundtrack of DELOCK]], a longer video posted two days later. The music of DELOCK is [[delock#the-music-is-homesick|the record "Homesick" of 1922]], lowered in pitch. The remaining one begins [[test-log-soundtracks#where-season-20s-27th-sound-comes-from|1.1 seconds before that soundtrack does]][@13], so that the season was cut from a slightly longer recording. McSweepyPants [noticed the connection](https://www.reddit.com/r/UnfavorableSemicircle/comments/46ypm7/) on February 22, 2016, and unfavorablist, another member, drew sounds of the season in their places in DELOCK.

::sound analysis/season20-odd-clip/clip-left-delock-right.mp3 | The 27th sound of season 20 in the left ear and the opening of DELOCK, which enters 1.1 seconds later, in the right

<span id="season-21-and-delock"></span><span id="season-21"></span>Season 21 plays three loud tones. They are proven to come from a fifth of a second of DELOCK and [[test-log-soundtracks#are-season-21s-three-tones-a-stretched-piece-of-delock|have very likely been stretched about 40 to 50 times]], as mnat, a member of the community, published on December 24, 2026[@14]. A second program confirms the place in DELOCK for two of the three tones.

::sound analysis/mnat-sounds/season21-then-ours.mp3 | A sound of season 21, followed by the same place of DELOCK as stretched by this project

### Season 15 and LOCK

Forty videos of season 15 play computer files as if they were [[season-15-files#played-as-phone-sound|the sound of an old mobile telephone]]. This is proven for the 26 with the noise of ♐621998, and very likely for the 14 with that of ♐781246. The right channel of [[lock|LOCK]], a long video of July 2015, very likely plays a file in the same way. [[test-log-files#are-forty-season-15-videos-locks-right-channel-at-full-speed|No shared content was found]].

## Missing videos <span id="what-is-missing"></span>

Nearly everything that was public in February 2016 is preserved. The database of February 23, 2016, names 48,262 videos, and only ♐337276, ♐450261 and ♐819728 are not held[@25]. If it was complete, the gaps in the pictures come from videos that were never posted, were refused by YouTube, or were gone before that date. Their number is unknown, since the titles do not count and [[test-log-original#do-the-upload-times-place-the-lost-videos-of-the-eight-large-seasons|the upload times do not show the gaps]].

One group of missing videos can be recognized. Where two videos have the same color and a visible dot in the same place, they [[test-log-letters#same-picture-different-letters|almost never have the same sound]], although chance would often give this[@26]:

| Videos compared | <!--table-->Pairs with the same picture | Same sound | Expected by chance |
| --- | --- | --- | --- |
| Season 9 | 124 | 1 | 62 |
| All other seasons | 306 | 1 | 15.3 |

The 35 pure black videos of season 11 likewise have 35 different sounds, where random picks would give about 23. [[missing-repeats|Exact copies were therefore likely removed]], probably by YouTube. Season 12 also has fewer copies than expected, but some remain: 20 pairs of its black videos are [[test-log-letters#exact-copies-in-the-whole-channel|identical in picture and sound]], where chance would give 39. None of 50,000 random trials gave so few[@27].

In seasons 6, 7 and 17 no removal is apparent on dark colors, where a dot cannot be seen. As saved, 2,910 pairs in season 7, 2,754 in season 17 and 41 in season 6 are identical[@27]. Whether they differed when they were sent is unknown. A wider count includes all pairs without a visible dot that agree in average color and character. Season 17 has 3,848 of these, where chance gives 3,877[@32].

<details class="data" markdown="1"><summary>Results of the row tests in both orders of the videos <span id="fold-the-row-test-in-figures-and-widths-given-by-others"></span></summary>

The distance is that at which colors are most alike. The strength is the depth of this dip in units of the usual variation. The copies are 1,000 shuffled lists and 1,000 lists made of pieces of six videos; the last column gives how many of each are as strong[@6].

| Season | <!--table-->Order | Distance | Strength | Copies as strong |
| --- | --- | --- | --- | --- |
| 4 | File times | 68 | 5.6 | 0; 1 |
| 4 | Combined | 69 | 6.8 | 0; 0 |
| 5 | File times | 72 | 4.5 | 3; 4 |
| 5 | Combined | 70 | 6.0 | 0; 0 |
| 7b | File times | 78 | 3.8 | 26; 71 |
| 7b | Combined | 77 | 7.0 | 0; 0 |
| 9 | File times | 64 | 3.3 | 262; 273 |
| 9 | Combined | 66 | 4.1 | 31; 27 |
| 15 | File times | 15 | 3.8 | 43; 48 |
| 15 | Combined | 15 | 3.6 | 91; 71 |
| 16 | File times | 99 | 7.0 | 0; 0 |
| 16 | Combined | 99 | 7.0 | 0; 0 |
| 17 | File times | 95 | 6.2 | 0; 2 |
| 17 | Combined | 93 | 5.7 | 0; 13 |

A second program, `widths.py`, compares the seasons with shuffled lists only. In the combined order it finds seasons 4, 5, 7b, 16 and 17 clear. It also gives weak signs, which 2 to 5% of the shuffled lists equal, in seasons 3 (at 22), 8 (at 31), 13 (at 24) and 15 (at 15). About 20 seasons were tried, so that one such result is expected by chance, and four were found. None of the four is confirmed by `season_rows.py`, in which at least 8% of the shuffled lists are as strong[@28].

A further test asked whether all seasons together form one picture, and gave no sign of this. The colors before and after each of 18 breaks were compared for a common row width. When the parts before the breaks were exchanged at random, 22% of the trials gave as strong a sign in the combined order, and 34% in the order of the file times[@28].

</details>

<details class="data" markdown="1"><summary>Scores of seasons 4, 5, 7b, 16 and 17, and rules that were changed <span id="fold-how-the-straightened-pictures-were-compared-with-scrambled-c"></span></summary>

The first test required a season to score above ten copies, with a lead of 0.10 over the best copy made of pieces. [[test-log-sizes#can-the-pictures-of-the-original-series-be-straightened|This rule replaced an earlier one]] after season 17 had failed that. The earlier rule passed seasons 4, 5 and 16, and failed 7b and 17[@19].

The table gives the test in which every fifth of the videos is hidden in turn. The row score states how much closer the color of a hidden video is to the video above it than to those beside it, and is 0 where rows do not agree. The shape score compares it with the blurred colors of several rows above. The rows are 92 videos long in season 4 and 100 in the others. There are 36 scrambled copies, 20 of which have turned rows[@16].

| Season | <!--table-->Rows | Highest copy | Shapes | Highest turned copy |
| --- | --- | --- | --- | --- |
| 4 | 0.525 | 0.437 | 0.527 | 0.140 |
| 5 | 0.239 | 0.136 | 0.280 | 0.081 |
| 7b | 0.494 | 0.315 | 0.541 | 0.191 |
| 16 | 0.453 | 0.220 | 0.066 | 0.032 |
| 17 | 0.550 | 0.406 | 0.429 | 0.128 |

In the strict test only one fifth was hidden for the copies. Season 17 scored 0.547 for its rows there, and its highest copy 0.529. With another fifth hidden, the season scores as little as 0.516[@7]. If the fifth is drawn at random for the season and its copies, season 4 meets both criteria in 48% of cases, season 16 in 76%, season 17 in 93%, and seasons 5 and 7b in all[@16].

With a free choice of eight widths, the rows of season 4 [[test-log-sizes#does-the-lead-of-season-4-survive-a-free-choice-of-row-width|score 0.534, and one copy scores 0.539]][@17]. Both scores are averages over four hidden fifths, because the runs with the last fifth were not finished within the time set beforehand.

[[original-series-seasons#straightened|The comparison of all seasons]] gives the scores of the strict test and of `season_gaps.py`. In the order of the file times, `season_gaps.py` fails for the rows of seasons 5 and 7b and for the shapes of season 16.

</details>

<details class="data" markdown="1"><summary>The 18 videos whose file times lie outside their season <span id="fold-the-18-videos-whose-saved-files-carry-a-wrong-time"></span></summary>

Of the 15 videos listed as season 26, three belong to season 10, one each to seasons 12 and 14, and ten to season 15. Three other videos of season 10 carry file times of June 10, 2015, but were posted on May 29. The last video of the series is therefore ♐570992, posted on February 5, 2016.

In two further videos, ♐533421 of season 4 and one of season 5, the file time and the listed time differ by more than 10 hours[@34]. In 322 videos altogether, the difference departs from the usual one by more than 10 minutes[@35]. Apart from the 18 videos above, it was not established which of the two times is wrong.

</details>
