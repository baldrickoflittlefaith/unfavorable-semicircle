---
title: Testing the creator's answers
tags: [creator's words, who made it]
order: 4
date: 2022-06-09
summary: "Every statement of the 2022 answers that can be compared with the videos, with the test, the result, and whether it could have been worked out from the public videos. Thirteen are true in whole or in part, and for three the tests found no support."
sources: [ANSWERS, June_2022_twitter_posts, unfavorablesem_AMA]
evidence:
  - analysis/answers_check.py | the checks on seasons 1, 2 and 25
  - analysis/history-pages/claims.py | the pace of every season and series
  - analysis/history-pages/claims.txt | its results
  - analysis/dual-lock/check/golden_dual_slides.txt | DUAL's points in GOLDEN, repeated for this page with the same result
  - analysis/golden-stripes/rule.txt | the stripes of GOLDEN made from DUAL
  - sources/web-finds/tomasf.se/20201111205059_index.html | Tomas F's file list, which dates the first 3D composites to February 2017
  - analysis/tweets/accounts.txt | when each Twitter account was made
---
In June 2022 the account @unfavorablesem, which is likely the creator's, [[answers|answered questions about the videos]]. The author gave no proof of identity. The statements are compared with the videos. For each it is examined whether a stranger could have known it, because a true statement supports the author only if it could not easily have been learned elsewhere.

## Terms <span id="what-we-checked"></span>

| Result | Meaning |
| --- | --- |
| **True** | Measured in the saved files, and not explained by chance |
| **Consistent** | In agreement with the videos, which would also agree with other statements |
| **No support found** | Tested without a result. The test names what it could have missed |
| **Undecided** | Not settled by the test that was made or considered |

The last column of the tables below states what was public in June 2022. **Known** means that somebody had published it. **Could be worked out** means that this was possible from public videos or lists, but no earlier publication was found. The Discord was only partly searched, so a statement marked "could be worked out" may prove to be "known".

## Claims tested

### The course of events <span id="the-course-of-the-project"></span>

| Statement | Test | Result | From public material |
| --- | --- | --- | --- |
| The first plan was a million videos in 25 days | That needs 27.8 a minute. The first run, on April 5, 2015, put up 1,247 videos in 40 minutes, or 31.3 a minute[@5] | Consistent | Could be worked out. The upload times were in a public sheet from February 2016 |
| This goal was soon "dashed" | The next run, two days later, reached 3.7 a minute. Later runs lie between 1.0 and 11.2, apart from two of 75 and 100 videos, on December 28, 2015, and January 6, 2016, which went up at about 32 a minute[@5]. One run cannot be judged, because three dates in it are wrong | Consistent | Could be worked out |
| At least a million videos | The 48,259 number titles lie between 22 and 999,997 and are [[test-log-letters#are-the-titles-even-draws|evenly spread]], as in a list of a million names[@1] | Consistent | Could be worked out |
| Each frame was a pixel of a larger image | [[lock#how-we-know-it-is-a-picture|LOCK and many others]] | True | Known since April 2016 |
| LOCK was the first video made in response to attention | The first known public post about the channel dates from June 2015. LOCK, the first video with a name, followed on July 18 | Consistent | Known |
| RELOCK was the first video on the second channel, and is the same as LOCK | The channel's old database puts it first, at 01:46 UTC on February 26, 2016. Frame by frame the two agree at 0.998[@relock-1], where 1 is identical | True | Known |
| REDLOC has the same song as DELOCK | [[redloc|The same recording]], 1.52 times slower[@redloc-3] | True | Known since March 2016 |
| "A bit of datamoshing/encoding errors thrown in" | Some videos lose their picture early: [[limit|LIMIT]] after 3.3 seconds of an hour[@limit-1], [[love|LOVE]] after 22 seconds[@love-1] | Consistent. Intention cannot be tested | Known |

### Pictures and shapes

| Statement | Test | Result | From public material |
| --- | --- | --- | --- |
| Season 1 is "stars in space" | 89% of its 1,247 colors are darker than 64 of 255[@6], and four are brighter than 128, up to 187 | Consistent, but weak: many pictures are dark | Could be worked out |
| Season 2 has "orange/blue pixels" | Of 150 colors, 35 are orange, 114 dark blue and 1 is neither[@6]. Whether they form an "Arecibo-looking" image [[test-log-original#do-the-orange-pixels-of-season-2-form-shapes-at-some-row-width|cannot be decided]], because the order of the videos is too uncertain | Colors: consistent. Shape: undecided | Could be worked out |
| Season 25 is a "small square of multicolored pixels" | Nine videos, enough for 3 × 3. All nine colors differ, and seven are bright[@6] | Consistent | Could be worked out |
| BRILL, BRINE and NIL share one picture | [[brill-family|Measured]]: BRILL and NIL agree at 0.998[@letters-5] | True | Known |
| That picture was the sun | Compared with [[test-log-pictures#brill-among-public-pictures-of-the-sun|1,171 pictures of the sun and sky]]. The best scores 1.51 of 2, and the best of 630 unrelated pictures 1.41[@2] | Undecided. No match | No |
| LOCK was the Golden Record | The record's cover can be [[test-log-pictures#the-golden-record-bent-into-lock|bent into LOCK]] with a [[words#term-match-correlation-or-likeness|likeness]] of 0.88 of 1. But 38 of 328 unrelated pictures fit better[@3] | Undecided | The idea was: Sparkswont mentioned it in [a thread of January 2017](https://www.reddit.com/r/UnfavorableSemicircle/comments/5pu5l5/), and Vinator wrote in [May 2021](https://www.reddit.com/r/UnfavorableSemicircle/comments/n352ku/) that the disc "almost fits perfectly" |
| DEPTH and HARVEST are one image | [[harvest#the-picture|DEPTH is HARVEST's top 172 rows]]. All 118,988 pixels that can be compared agree[@harvest-3] | True | Known since October 2016 |
| HARVEST has text from Wikipedia's page on art, at top right | [[harvest#the-sentence-about-art|The sentence]] is there. It fits at 0.67[@harvest-5, harvest-6], and the best of 200 sentences of random words at 0.145 | True | The text known since October 2016, its source by October 16, 2016 at the latest |
| HARVEST shows terrain at bottom middle, "Canadian north I believe" | [[harvest#the-reservoir|The bottom panel]] is the shore of the reservoir La Grande 4 in northern Quebec[@harvest-12] | True | Could be worked out. It was first published by mnat in December 2026. A stranger could also have guessed, because few regions have so many lakes |
| HARVEST shows invented islands at top right and a processed image at top left | The panels are where the statement puts them. No source picture is known for either | Undecided | Places known, subjects not |
| SLIM is a "3D scene of eyeball shaped object/half sphere within a sphere" | The four videos send [[slim#the-surface|one closed 3D surface]], which the colors do not show[@slim-1] | "3D scene": true. Eyeball and half sphere: [[test-log-colours#is-slims-surface-a-known-3d-model-and-does-it-hold-a-sphere-in-a-sphere|cannot be told from the surface]] | Tomas F published a 3D composite on February 4, 2017 |
| MOTH is a "flat diagonal shape" | [[moth|All its colors]] lie on one sheet about 1 level thick (standard deviation, MOTH 0), slanting through the color cube[@moth-9] | True | Known. A 3D composite dates from February 14, 2017 |
| DIAGONAL is "moth-shaped I think" | [[diagonal|A hollow body with two lobes]]. A folded leaf fits as well | Undecided | Its shape was known |
| CULLET is "various built up shapes, distorted with displacement noise" | [[cullet#the-object|A 3D object, likely of 36 parts]], built from simple shapes. The roughening is mostly at right angles to the surface: 71%[@cullet-5], where chance gives 33% | True | Could be worked out. A 3D view was known, but no description of the faces, parts or roughening |
| Parts of DUAL are "speckled across" GOLDEN | [[golden#dual-is-scattered-through-it|345 pixels]] in 218 rows have the color of DUAL's point with the same number. In 3,000 wrong positions, at most 31 rows do[@golden-9] | True | Could be worked out |
| DUAL is "partial in top right corner" of GOLDEN | The stripes in the top right panel are [[golden#dual-is-scattered-through-it|DUAL, flipped left for right]]. A rule that states which pixels of DUAL become bright was tried on the panel. It gives 95% of the bright pixels correctly, 80% if DUAL is not flipped, and 74% if DUAL is moved by one row[@golden-10]. The panel also holds [[test-log-dots#is-the-rectangle-in-goldens-top-right-panel-a-piece-of-dual|an unaltered rectangle of DUAL]], 52 by 63 pixels[@golden-11] | True | Could be worked out |
| DUAL is the LOCK image in 3D depth | [[dual#is-it-lock-in-3d|Compared from 400 directions]]. LOCK scores 0.781, a scrambled LOCK 0.782 and an unrelated picture 0.928[@dual-13] | No support found. LOCK heavily changed or cut up could be missed | – |
| JALVINSACH includes a modified Golden Record | Compared [[jalvinsach#the-2022-answers|with LOCK's picture]] at its true width of 1,000, in 8 turns and at sizes from half to twice | No support found. A bent copy could be missed | – |
| FOND is a "3D scene of terrain/valley" | [[fond#the-surface|Half of its pixels are a 3D surface]], a body with several flat arms. Whether it is a valley cannot be told | 3D: true. Valley: no support found | A 3D composite dates from February 2017 |
| ⊕RATE and ⊕BELT hide pictures | [[stabilitory-newing#the-hidden-pictures|Found by N25_CT13]] in June 2025, in the heights of the bars | True | Could be worked out |

In total, thirteen statements are true, one of them (SLIM) only in part. No support was found for three: DUAL as LOCK in depth, the Golden Record in JALVINSACH, and the valley in FOND, which does hold a 3D surface. DUAL was tested most fully. None of the three is disproved, because the author says that images were "heavily modified," and a source changed beyond recognition cannot be found by comparison.

Two of the results can be checked by eye. The first is the origin of the stripes in GOLDEN's top right panel:

::image analysis/golden-stripes/fig-golden-stripes-rule.png | Stripes in GOLDEN's top right panel (left), the same part of DUAL flipped left for right (middle), and the stripes calculated from DUAL by a rule (right). The calculated panel repeats 95% of the lit pixels of the left one. Drawn by this project

::cloud models/cullet-parts-smooth@turn | CULLET's "built up shapes," smoothed by this project. The buttons show each kind of part

::cloud models/slim-surface@turn | The surface of SLIM, recovered from the connections of its corners in December 2026, with colors added by this project

### Text

| Statement | Test | Result | From public material |
| --- | --- | --- | --- |
| There is a "meaningless poem unfound" | [[poem|A poem of 19 lines]] was read in December 2026 from the sound of FEND, FOND, MAX TEND, HOLDOUT and RESET STRANGE YD[@poem-3, poem-4] | Very likely true. No line was quoted, so it is not certain that this is the same poem | Could be worked out. In 2016 23Daves had said that [[crem|CREM]] sounded like someone reading a poem |
| GOLDEN's text is "THERE IS ALWAYS MORE", repeated | The marks in the video [[test-log-pictures#are-the-tiny-texts-of-golden-and-harvest-drawn-in-verdana|fit the phrase]] at 0.921, and the best of 1,200 others at 0.571[@4]. [[dual#the-sentence-in-the-sound|DUAL's sound]] has the same words[@dual-10] | The reading is right. As a test of the account it is undecided: a person could have worked the words out from the outlines in the public video | No |

### Not testable

No saved file bears on the following statements: that one person made everything; the reasons for the videos and the characters; the desert behind BROTHER, the boat behind FOLD, the aerial view behind BRING, whose picture is now known at [[bring|its probable size]], the spiral behind BROAD, for which [[test-log-pictures#do-the-lines-of-broad-run-along-a-spiral|a search]] could not decide, the lettering behind ⊕RATE and Saturn's belt behind ⊕BELT, none of which is recognizable; that LOYAL was made from nothing; CULLET's first title, "Allen"; and that nobody else was ever contacted in private. Two streams were reported at the time: [an offline one](https://www.reddit.com/r/UnfavorableSemicircle/comments/46u2uv/) of about February 15, 2016, on the first channel, and [another](https://www.reddit.com/r/UnfavorableSemicircle/comments/51daxo/) shortly before September 6, 2016, which stood in the category Gaming. Neither was recorded.

## The three small pictures

The colors of seasons 1, 2 and 25 can be seen as the statements describe them. The row lengths of seasons 1 and 2 are guesses, so their shapes mean little:

<div class="tiles big" markdown="1">

::composite clips/season-1@43 | Season 1, 1,247 videos, described in the answers as "stars in space"

::composite clips/season-2@30 | Season 2, 150 videos, described in the answers as "orange/blue pixels"

::composite clips/season-25@3 | Season 25, nine videos, described in the answers as a "small square of multicolored pixels"

</div>

## Weight of the evidence <span id="how-much-does-that-prove"></span>

None of the confirmed statements required inside knowledge. Each was either known by June 2022 or can be worked out from the public videos, because that is how it was confirmed. The statements that would need inside knowledge, such as the sun, the desert and the boat, are the ones that cannot be checked. The nearest to it is the statement about [[harvest#the-reservoir|HARVEST's terrain]], a place that nobody is known to have recognized before December 2026. It names only the region, however, and with "I believe".

The strongest evidence therefore lies outside the statements:

| Evidence | Possible for a stranger | Weight |
| --- | --- | --- |
| [[google-plus#4-real-28-march-2019|The first channel's Google+ page listed the account]] on March 27 or 28, 2019 | Only by controlling that page. The account was [[twitter#exactly-when-each-account-was-made|made on March 27]], very likely less than 30 hours before the list, and has the same number in pages saved in 2021 and 2022 | Strong |
| Five hidden things named before anybody is known to have shown them: the poem, the Stabilitory Newing pictures, the two places where pieces of the video DUAL lie in the picture of GOLDEN, and the way in which the 3D object of the video CULLET was built | Yes, but each took much work, and the author published none of that work | Fairly strong together |
| [[harvest#the-reservoir|HARVEST's terrain]], placed in the right region before anybody is known to have recognized it | Yes, by a guess: the panel resembles land and lakes from above, and few regions have so many lakes | Weak |
| [[had-the-originals|The LOCK picture]], with 13,158 pixels that are in no video | Very unlikely. They carry [[test-log-pictures#are-the-pixels-of-lock-that-only-the-2022-copy-shows-genuine|a faint pattern]] first noticed in December 2026[@had-the-originals-1] | Strong |
| [[had-the-originals#the-other-pictures|The BRILL picture]], with 840 rows that are in no video | Very unlikely. They continue [[test-log-pictures#are-the-840-rows-of-brill-that-only-the-2022-copy-shows-genuine|a rhythm of the public rows]] first noticed in December 2026[@had-the-originals-2] | Strong, but not independent of LOCK, because whoever had one file may have had both. That the rows [[brill#the-version-of-2022|existed before 2022]] is only likely, since rows that the maker added in 2022 by the same method would look the same |
| [[june-2022#golden-colours-from-dual|The GOLDEN picture]], with colors closer to DUAL than the public video has[@june-2022-1] | Only by knowing DUAL's place in GOLDEN and shifting its colors | Fairly strong, but not independent of the statements about DUAL |
| The first plan fits the pace of the first day | Yes, from the public sheet of upload times | Weak |

One alternative explanation is a well-informed follower who took over the account or was given it. The hidden things do not exclude it, but such a person would have had to find all five and keep silent about how. The other alternative, a guess, is possible for the Stabilitory Newing pictures, since the main channel was known to be full of pictures. It is much less likely for DUAL in one corner of GOLDEN. On March 24, 2017, Freezepond compared the two pictures on the community's Discord. The comparison concerned an outline that resembles a hammer, white lines in GOLDEN's top left panel beside DUAL's 3D shape, flipped left for right. It did not say that points of DUAL lie in GOLDEN, and it was not about the top right corner. A link between the two videos had therefore been suggested in public, but not the one that the account described.

The evidence indicates that the account is the creator's. This is graded **[[how-this-project-works#degrees-of-certainty|likely]]**. That its user had the full pictures of LOCK and BRILL is very likely. [[had-the-originals#rivals|Three alternative explanations remain]]: somebody to whom the creator gave them, the creator finishing BRILL only in 2022, and a forger who already knew the hidden patterns. turnsphere [had argued from the Google+ list](https://www.reddit.com/r/UnfavorableSemicircle/comments/1wd9ger/) in September 2026. A source file, or the script that made one video, would settle it.

## Consequences <span id="what-it-changes"></span>

If the answers are genuine:

- The spoken letters may carry no message. This agrees with [[letters|the search for one]], which found none, and is proven for five series on Twitter. The answers do not mention the letters, although the community had [[answers#questions-that-got-no-answer|asked about them]]. They name "a number station operator" among the characters played.
- The pictures were a means and not the purpose. The first goal was a record number of uploads, each frame of which was to be a pixel of a larger picture. The later one was to see whether people would watch something "truly weird and unknowable"[@answers-5]. Many of the pictures began as real images that can be looked for.
- Little of what was hidden may remain. The author thought that 30% of it was unfound and that 2 to 3% could ever be found, and named two examples. One has been found, and very likely both. [[theories|Theories]] sets the answers beside the other explanations.
