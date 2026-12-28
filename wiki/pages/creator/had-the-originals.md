---
title: The 2022 account and the original pictures
order: 5
tags: [LOCK picture, BRILL picture, accounts, creator's words, copies and fakes]
date: 2022-06-02
summary: "The account @unfavorablesem, which posted copies of LOCK and BRILL in June 2022, very likely had the original pictures. The copies contain pixels that no known video shows. In both, these pixels continue a faint pattern of the public part that nobody is known to have reported before December 2026, and this project's own forgeries do not reproduce it. Who posted the pictures is not shown by this."
sources: [June_2022_twitter_posts, LOCK, BRILL]
evidence:
  - analysis/originals-page/fresh.py | repeats the main figures for LOCK and BRILL from the public files, written for this page
  - analysis/originals-page/fresh.txt | its output
  - analysis/turned-cause/lost.txt | LOCK's quarter turn in the unseen pixels, and four ways of filling them
  - analysis/turned-cause/fake.txt | the same test on this project's imitation
  - analysis/brill-genuine/CHECKS.txt | BRILL's marks, set beforehand, and every result, the missed ones included
  - analysis/brill-genuine/tiles.txt | BRILL's rhythms in 24 parts
  - analysis/june-2022/lock_missing.txt | which pixels of LOCK the video lacks
  - analysis/forgery-test/precision.txt | colors that a video can store
  - analysis/originals-page/draw.py | the drawings
  - analysis/originals-page/claims.tsv | every statement on this page, with its source
---
In June 2022 the Twitter account @unfavorablesem [[june-2022|posted copies of three pictures]] known from the videos: LOCK, BRILL and GOLDEN. Each copy holds more than the public videos do. A week later the account [[answers|answered questions about the videos]] as their author. The question is whether the copies were made from the original pictures or calculated from the videos.

The account very likely had the full pictures of LOCK and BRILL. Both copies contain pixels that no known video shows, and these pixels carry faint patterns that the public pixels carry too. No report of either pattern before December 2026 is known, so a forger of 2022 had no known reason to include them.

| Statement | Evidence | Certainty |
| --- | --- | --- |
| [LOCK](#the-test) was copied from the full picture | 13,158 pixels that the video lacks carry the picture's faint [quarter turn](#quarter-turn) | Very likely |
| The lower 840 rows of [BRILL](#brill) were enlarged together with the upper ones, or in the same way | No video shows them, and they continue [two rhythms](#brill-rhythm) of the public rows | Very likely. That they existed in 2016: likely |
| [GOLDEN](#golden) was not made from its own public video alone | Its colors are closer to a second video, DUAL, than those of GOLDEN's video are | Proven. That it came from an older file: likely |
| [The account belongs to the creator](#why-it-matters) | Mainly [[google-plus#4-real-28-march-2019|the Google+ list of 2019]], which names it. The pictures support this | Likely |

The words of certainty are [[how-this-project-works#degrees-of-certainty|defined here]]. lobhater [argued on September 11, 2026](https://www.reddit.com/r/UnfavorableSemicircle/comments/1wd9ger/), that the poster was "able to provide the original unedited source for brill, lock and golden." No earlier statement of this argument was found. The tests are this project's.

## LOCK <span id="the-test"></span><span id="pixels-that-are-in-no-video"></span>

### Pixels that the video lacks

[[lock|LOCK]] is a video of 2015 in which each frame is one pixel of a picture. The picture was made at 38 pixels a second, but the video keeps only 30 frames a second. About one pixel in five was therefore [[true-sizes|dropped]], [[test-log-files#who-changed-the-speed-of-the-videos-the-creator-or-youtube|likely by YouTube]]:

::image analysis/diagrams-sound/lock-strip.png | Nineteen pixels in a row, from the picture posted in 2022, and the frames of the video for the same half second

The posted picture has 250 × 250 pixels, 62,500 in all. The video has 49,342 frames. Where both have a pixel, the two agree at 0.9999, where 1 is identical. The other 13,158 pixels are in no known video. [[relock|RELOCK]], the second posting of LOCK, lacks exactly the same ones.

::image analysis/june-2022/lock-seen-and-unseen.png | The posted picture, split in two. Left: the 49,342 pixels that are in the video. Right: the 13,158 that are not

The unseen pixels continue the same picture in the same grain. This alone is weak evidence, because [[our-fakes#lock|this project invented such pixels]] and they passed nearly every check known at the time.

### The quarter turn <span id="quarter-turn"></span><span id="the-quarter-turn-in-the-missing-pixels"></span>

If a picture is turned by 90 degrees about its middle, a different pixel lands on each place. Normally the colors of the two are unrelated, but in LOCK they resemble each other slightly. This property is called the **quarter turn** here.

::image analysis/originals-page/turn-explained.png | What a quarter turn is. **A made-up example by this project, strongly exaggerated.** Half of its pixels have exactly the color of the pixel that lands on them; in LOCK the likeness is far weaker

In LOCK's video the [[words#term-match-correlation-or-likeness|likeness]] is 0.079. It is invisible to the eye and exists at one exact place only. If the turned picture is moved by a single pixel, or turned by 180 degrees instead, almost nothing is left. What caused it [[test-log-pictures#what-makes-locks-grain-return-after-a-quarter-turn-and-is-it-the-cause-in-bring|is not known]].

### Test and controls

If the unseen pixels are genuine, they must carry the quarter turn as well. If they were invented from their neighbors, they cannot. The test takes the difference between red and green at each pixel, subtracts the average of its surroundings, and compares the result with the turned picture. Only the 23,560 pairs with at least one unseen pixel are counted. The difference between green and blue is treated in the same way.

| Unseen pixels | Red minus green | Green minus blue |
| --- | --- | --- |
| **The copy of 2022** | **0.105** | **0.107** |
| Filled from the neighbors, in four ways | 0.003 to 0.017 | −0.002 to 0.027 |
| This project's best imitation, without the places covered by its label | 0.001 | 0.012 |

The uncertainty of each figure is about 0.01. The highest of 3,720 other moves of the copy reaches 0.027[@1].

::image analysis/originals-page/turn-map.png | Likeness of LOCK's colors with their own quarter turn. A genuine picture has one bright square in the middle, and the imitation has none

<details class="data" markdown="1"><summary>The results of other programs for the same test</summary>

[[test-log-pictures#are-the-pixels-of-lock-that-only-the-2022-copy-shows-genuine|The test log]] has a second program with the same result. A third, [written for this page](/wiki/file/analysis/originals-page/fresh.py), gives 0.102 and 0.106 for the copy and −0.017 and 0.012 for the imitation[@repeat-5]. These two figures for the imitation, like the −0.019 and 0.007 of an earlier program, include the words "OUR FAKE" written across it, which the table leaves out.

</details>

### Alternative explanations for LOCK <span id="remaining-rivals"></span><span id="could-it-be-anything-else"></span><span id="rival-explanations"></span>

| Explanation | Result |
| --- | --- |
| Taken from RELOCK | Excluded. It lacks the same pixels |
| Taken from an unknown copy of the video with more frames a second | Excluded for a plain copy, [by its colors](#the-better-evidence-colours-too-fine-for-a-video). No such copy is known |
| Filled in from the neighboring pixels | Excluded for the four ways tried and for the imitation |
| Invented by a forger who knew of the quarter turn | [Not excluded, but unlikely](#rivals) |
| Posted by somebody who was given the picture | [Not excluded](#rivals) |

## BRILL <span id="brill"></span><span id="the-other-pictures"></span><span id="the-other-two-pictures"></span>

### Rows that the videos lack

[[brill|BRILL]] is a picture of 1,000 × 1,000 pixels, of which the videos show [[brill-family|only the beginning]]. Together they contain 107,427 pixels, all in the top 160 rows. The [[shared-brill-picture|copy posted in 2022]] is complete. Its 840 lower rows are in no known video.

::image analysis/originals-page/brill-parts.png | The copy of BRILL posted in 2022. Orange: the part that the videos show with gaps

### The two rhythms <span id="brill-rhythm"></span>

BRILL consists of small gray patches. Where one ends and the next begins, the brightness changes. In the public rows these changes are not spread evenly, but crowd together in steps of 4.411 columns, and from top to bottom in steps of 4.419 rows. Such a regular return is called a **rhythm** here. It has a period, the distance from one crowded place to the next, and a position, which states where the crowded places lie.

::image analysis/originals-page/rhythm-explained.png | What a rhythm is, and how an invented part can miss it. **A made-up example by this project, strongly exaggerated**

In the public rows, the most crowded places have up to 39% more changes than the average. A picture as varied as BRILL hides this from the eye. The two periods very likely come from [[test-log-pictures#was-brills-picture-enlarged-from-a-smaller-one|a picture of 907 × 905 pixels, stretched to 1,000 × 1,000]], in which brightness changes mostly at every fourth pixel. What made these cells of four pixels is not known.

### Test and controls <span id="brill-test"></span>

The period and the position were measured in the public rows. In rows that belong to the same picture, both must continue. In the copy, every place where the brightness changes by more than 12 of 255 levels was counted.

- The rhythm of the columns has a strength of 11.2 below row 160, where a random order gives about 1. Its position is 0.02 columns from that in the public rows[@2].
- The rhythm of the rows, measured in the lower rows alone and continued upward, meets that of the videos within 0.09 rows.
- Both rhythms are in place in all of 24 parts of 140 × 250 pixels, into which the lower 840 rows were cut. In a patchwork of public pixels, that of the columns is in place in 6 and that of the rows in 11, where chance gives 8.

::image analysis/originals-page/rhythm-bars.png | How many more or fewer changes than average BRILL has at nine places within one period. The copy of 2022 repeats the shape of the public videos, weakened by the JPEG format. The two forgeries by this project (orange) do not

| Forgery by this project | Rhythm of the columns | Rhythm of the rows |
| --- | --- | --- |
| [[our-fakes#brill|Strips of the public rows]], laid on the picture's visible grid of 17.65 pixels | Present, 0.59 columns out of place | Present, with a different shape |
| 20 patchworks of public pixels | Absent | Absent |
| Public rows copied straight down | In place | Lost, or in the wrong place in at least three of four parts |

This project had noticed a rhythm of 4.41 pixels in the whole copy on December 23, 2026, two days before the test. That the lower rows have a rhythm was therefore known. That it stands in the videos too, and in the same place, was not.

The first test of the rows failed, because it assumed the same period as in the columns. The test above, with the rows' own period, was added after that and is therefore weaker evidence than that of the columns. [[test-log-pictures#are-the-840-rows-of-brill-that-only-the-2022-copy-shows-genuine|The test log]] lists this and the other criteria that were not met. Apart from the two rhythms, no further agreement is shown.

### Alternative explanations for BRILL <span id="remaining-rivals_1"></span><span id="brill-rivals"></span>

Copying, patching and this project's forgery are excluded, and the three explanations [weighed below](#rivals) remain. The rhythms show one enlargement, or the same one twice, but do not show one origin, since the picture may have been assembled or altered before it was enlarged. This does not affect the question of who had it.

## GOLDEN <span id="golden"></span>

GOLDEN's video shows every pixel of its picture, so the test is a different one. [[golden|GOLDEN]] contains pieces of another video, [[dual|DUAL]]. In these pieces the posted copy differs from DUAL's video by 0.43 color levels, and GOLDEN's own video by 1.47[@june-2022-1]. A copy made from GOLDEN's video alone would not be the closer one. [[june-2022#golden-colours-from-dual|The page on the tweets]] gives the measurement and the alternative explanations. The clear line of text in the copy is no evidence, because [[our-fakes#golden|it can be filled in]] from the video.

## Alternative explanations <span id="the-three-rivals-that-remain"></span><span id="rivals"></span>

Three explanations other than possession of the originals by the creator remain:

| Explanation | For | Against |
| --- | --- | --- |
| Somebody to whom the maker gave the files | It explains every measurement, and no test of a picture can exclude it | Nothing known points to such a person |
| The maker, who completed BRILL only in 2022 | The videos show no more than 160 rows. It explains both rhythms if the same method was used | Nothing known points to it. It cannot apply to LOCK, whose unseen pixels lie between those shown in 2015 |
| An unknown forger who knew the patterns | Once known, the quarter turn can be added to invented pixels | See below |

In the first case the poster still had the full pictures, and in the second the poster was the maker. These two therefore do not affect the conclusion that the account had the pictures.

The forger would have needed all of the following by June 2, 2022, when [the community wiki stored LOCK's copy](https://github.com/ufscwiki/Unfavorable-Semicircle-Wiki/commit/7933382):

- the discovery of a likeness of 0.079 in LOCK, and of two rhythms in BRILL whose periods differ by 0.2%;
- 840,000 invented pixels for BRILL that keep both rhythms in every part;
- a reason to build in patterns for which nobody was known to test, and silence about them afterward.

No report of either pattern before December 2026 was found in the community's wiki or in the Reddit comments that were read. The Discord was searched only in part. No measurement excludes such a forger, which is why the result is very likely and not proven. Copies published from now on cannot be tested in this way, because the patterns are now known.

## Significance for the account <span id="what-this-says-about-the-account"></span><span id="why-it-matters"></span><span id="conclusion"></span>

The tests do not show who used the account in June 2022, that this person made the videos, or that the answers are true. Files can be handed on, and so can an account. LOCK and BRILL are also not two independent signs, because a person who had one file may have had both.

The link to the creator rests on a separate fact. On March 27 or 28, 2019, [[google-plus#4-real-28-march-2019|the first channel's Google+ page]] listed the account, very likely within 30 hours of its creation. turnsphere argued from this link on September 18, 2026. One owner throughout explains the list and the pictures most simply, but account and files could have been handed on together. The account is therefore only [[answers-tested#how-much-does-that-prove|likely the creator's]]. A source file, or the program that made one video, would settle it.

## Further tests

<details class="data" markdown="1"><summary><span id="the-better-evidence-colours-too-fine-for-a-video"></span><span id="colours-finer-than-a-video-stores"></span>LOCK's colors are finer than a video stores: a test that a careful forger can pass <span id="fold-lock-s-colours-are-finer-than-a-video-stores-a-test-that-a-c"></span></summary>

A video rounds its colors, so a picture copied from one can hold only colors that a video can store.

- In a copy read from the video, 100% of the lit pixels have such a color. In the account's picture 28% do, among the shown and the unseen pixels alike. This also excludes a plain copy from an unknown video with more frames a second. At 60 frames a second, for example, every pixel would have been shown.
- When the account's colors are rounded as a video rounds them, all 49,342 give the brightness stored in the video, to within rounding. If its colors are changed by up to one level at random, more than a third of the lit pixels no longer do.

An original picture would give both results. A forger could also produce them, by shifting each color a little without leaving the range that rounds to the same value. [[our-fakes#lock|This project's imitation]] does so, with 61 pixels just over the limit.

</details>

<details class="data" markdown="1"><summary>LOCK's unseen pixels compared with the shown ones: three checks that the imitation also passes</summary>

| | In the video | In no video |
| --- | --- | --- |
| Pixels | 49,342 | 13,158 |
| Share that are lit | 18.0% | 18.5% |
| Fit with the video's pixels around them (1 is perfect) | 0.834 | 0.842 |
| Lit pixels copied from a neighbor | 0.2% | 0.4% |

Shuffled in 1,000 random orders, the unseen pixels fit at 0.030 at most. [[our-fakes#lock|The page on the imitation]] gives 0.843 for the fit, because it averages 19 groups of pixels.

</details>

<details class="data" markdown="1"><summary>How to repeat the two main tests: input, steps and expected output</summary>

The program `analysis/originals-page/fresh.py` requires Python with numpy and Pillow, and ffmpeg. It uses LOCK's video, the two copies of 2022 and this project's two imitations, and runs in a folder that holds these five files or in the project folder. [[repeat#pictures-of-2022|Repeating the work]] says where each is found.

**LOCK**

1. Take the mean color of each of the 49,342 frames.
2. Number the pixels of the posted picture from 0, in the order of reading. Frame k shows pixel (38k + 11) ÷ 30, rounded down. The start of 11 is the one at which frames and pixels agree best; 10 gives the same pixels. The 13,158 numbers that never occur are the unseen pixels.
3. Subtract green from red at each pixel, and then the mean of the 24 pixels around it. (The stored test uses a wider, weighted average. Without this step the result is almost the same, 0.103.)
4. Turn the result by 90 degrees. Correlate it with the unturned one over all places where either pixel is unseen. The direction of the turn makes no difference.
5. Repeat with the turned picture moved by up to 10 pixels each way.

Expected: 0.102 in place, and at most 0.024 at the 440 other moves.

**BRILL**

1. Take the brightness of the JPEG file. For each pair of neighboring columns, count the share of rows from 160 downward in which it changes by more than 12 levels.
2. Subtract the running mean of 31 values, and divide by the standard deviation.
3. Multiply value number n by a wave with the period 4.411, add up, and divide by the square root of the number of values. The size of the sum is the strength, and its angle the position. An angle of 360 degrees is one period.
4. Do the same with rows 0 to 159, and compare the angles.
5. Repeat for pairs of rows with the period 4.419, numbering from the top of the picture.

Expected: columns 11.2, 2 degrees from the public part; rows 7.2, 2 or 3 degrees, depending on the version of numpy, because some changes lie exactly on the threshold. When all periods from 3 to 8 are tried, the strongest are 4.410 and 4.419. This program takes the public part from the top 160 rows of the copy. The stored test takes it from the videos, with 7 degrees for the rows.

</details>
