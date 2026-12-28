---
title: Imitations of the 2022 pictures
names: [our fake proofs, fake proofs]
order: 6
tags: [LOCK picture, BRILL picture, copies and fakes]
date: 2026-12-23
summary: "This project tried to forge the pictures that the 2022 account posted, using only public videos. The imitation of LOCK passes nearly every check that was known when it was made, but fails one found later: its invented pixels lack the picture's faint quarter turn. GOLDEN made from its own video is exposed by its colors, and BRILL fails by eye and by a hidden rhythm."
sources: [June_2022_twitter_posts, LOCK, GOLDEN, BRILL, CLEAN]
evidence:
  - analysis/forgery-test/CHECKS.txt | the marks, and what was changed later
  - analysis/forgery-test/better.py | makes the best imitation of LOCK
  - analysis/forgery-test/better.txt | its measurements, beside the account's
  - analysis/forgery-test/golden2.txt | the ink in GOLDEN
  - analysis/forgery-test/brill.txt | what public videos show of BRILL
  - analysis/forgery-test/clean.txt | the attempts at CLEAN
  - analysis/forgery-test/lead_check.txt | the color check by a separate script, run again for this page with the same result
---
In June 2022 [[june-2022|the account @unfavorablesem]] posted three pictures, of LOCK, GOLDEN and BRILL. Each showed more than the public videos do, and they were taken as proof that the poster was the creator. This page reports an attempt to make the same pictures without the originals.

Every imitation on this page was made by this project. None is the creator's work, and none is evidence about it.

| Picture | What had to be invented | Result |
|---|---|---|
| [LOCK](#lock) | 13,158 pixels of 62,500 | Passes the checks known when it was made, apart from 61 pixels that narrowly miss one limit [@1]. [[test-log-pictures#are-the-pixels-of-lock-that-only-the-2022-copy-shows-genuine|A later test]] exposes it |
| [GOLDEN](#golden) | The ink of one line of tiny text | Ink in the right places, in the wrong shades. Its colors expose it |
| [BRILL](#brill) | At least 840,000 pixels of 1,000,000 | Fails by eye, and by [[test-log-pictures#are-the-840-rows-of-brill-that-only-the-2022-copy-shows-genuine|a later test]] |
| [CLEAN](#clean), which the account never posted | 8,456 pixels of 262,144 | Convincing by eye. Simple checks expose it |

## LOCK

::image analysis/forgery-test/account-and-our-fake-close-up.png | The middle of LOCK, in the account's picture (left) and in **this project's imitation** (right)

The video of [[lock|LOCK]] has 49,342 frames, one pixel each. The picture was made at 38 pixels a second and saved at 30, so [[true-sizes|about one pixel in five was lost]].

The size of the picture and the places of its gaps can be worked out from public videos:

1. The picture stands straight at 197.36 frames to a row, the width the community had found. If the picture is square, 49,342 ÷ 197.36² = 1.267 is the share by which each row was shortened, which is 38 ÷ 30. Then 197.36 × 1.267 gives 250.0 pixels to a row.
2. Numbering 62,500 pixels at 38 a second and saving them at 30 leaves 49,342, but there are 15 possible starting offsets.
3. The right offset is the one at which neighboring rows of LOCK agree best (0.7195, against 0.7187 for the next). [[brill-49999|BRILL 49999]], saved in the same way, gives the same offset, because the [[brill|BRILL]] videos show its first rows complete.

This gives the places of all 13,158 missing pixels.

At first the gaps were filled in six ways, from copying a neighbor to drawing colors from a statistical model. Each left traces, because each broke a rule that a real picture follows. At the suggestion of this project's owner the rules were then followed on purpose:

| Trace | Correction |
|---|---|
| Only colors that a video can store | Every color shifted a little, within the video's rounding |
| Dark pixels with random tints | Made pure gray wherever the rounding allows |
| Invented pixels that copy a color from elsewhere | Shifted as well |
| Invented pixels too close in color to their neighbors | Tied to them less closely |

Six versions were made. The one kept did best on the forger's own checks, before any comparison with the account's picture.

| Check | The account's | This project's |
|---|---|---|
| Share of unseen pixels that are lit | 18.5% | 17.8% |
| [[words#term-match-correlation-or-likeness|Likeness]] of the unseen pixels to the shown ones around them (1 is perfect) | 0.843 | 0.845 |
| Shown pixels that give the video's brightness, to within rounding | All 49,342 | All but 61, whose largest miss is 0.510 of a step where 0.508 is allowed |
| Lit colors that a video could store | 22% | 17% |
| Dark pixels that are pure gray | 64% | 64% |
| A program trained to tell unseen pixels from shown ones (0.5 is a guess) | 0.500 | 0.522, within the 0.507 to 0.530 it gives on pixels that are all real |
| A second program, held back until the end | 0.490 | 0.497, within its 0.492 to 0.502 on real pixels |

One further check, of links between unseen pixels, fails both pictures and is therefore not used.

<details class="data" markdown="1"><summary>Why other programs and pages give slightly different figures</summary>

- **The words "OUR FAKE".** The table describes the imitation before these words were written across it. The file shown here has them, and gives 16.5% lit and 52 misses among the 45,552 pixels that can still be compared.
- **The account's picture.** [[had-the-originals|The page about the account's pictures]] has 0.842 and 28%. The 0.843 is the average of 19 correlations, one for each place in the rhythm of the lost pixels, and the 0.842 is one correlation over all unseen pixels. The 22% is counted by a stricter rule than the 28%.

</details>

The errors of the imitation are not visible. When pixels that the video does show were hidden and filled in the same ways, about one lit pixel in 1,000 came out within 8 levels of its true color. The creator's own file would expose the imitation at once. In public evidence only one difference is known: LOCK faintly resembles itself [[had-the-originals#quarter-turn|after a quarter turn]], and the imitation does not.

::image analysis/forgery-test/OUR-FAKE-lock-better-not-original.png | **This project's imitation** of LOCK, shown whole

## GOLDEN

The account's [[golden|GOLDEN]] has clear text in rows 364 to 366, where the video is almost black. The imitation fills what the outline of the letters encloses, in the commonest color of the marks around. It puts ink in 1,001 places, and 980 of them are among the account's 1,014. (The account's text has ink at 980 places where the video is black and at 34 where the video already has a mark.) The shades are unrelated (likeness −0.04, and 10% within 8 levels). The text could therefore have been added by anyone. The rest of the picture could not be made from this video alone: in the pieces of DUAL the account's colors differ from DUAL's video by 0.43 levels, and the imitation's by 1.53 ([[june-2022#golden-colours-from-dual|the test]]).

::image analysis/forgery-test/OUR-RECONSTRUCTION-golden-not-original.png | **This project's imitation** of GOLDEN

## BRILL

Public videos show 107,427 of the picture's 1,000,000 pixels, all in the top 160 rows. Small gaps there can be filled: the blend of the shown pixels has a likeness of 0.93 to the true ones. Below row 160 there is no information, and the imitation repeats strips of the top. A skilled painter could do better, but would have to invent a whole picture. This indicates that the account's BRILL was not calculated from public videos. A later test supports it: in the public rows changes in brightness crowd together in steps of 4.411 columns, and [[test-log-pictures#are-the-840-rows-of-brill-that-only-the-2022-copy-shows-genuine|in the account's lower part at the same places]]. The imitation, built on the picture's visible grid of 17.65 pixels, is 0.59 columns out of place.

::image analysis/forgery-test/OUR-RECONSTRUCTION-brill-not-original.png | **This project's imitation** of BRILL, in which everything below row 160 is invented

## CLEAN

[[clean|CLEAN]] also lost pixels, so a complete version would look like inside knowledge. The account never posted one. The imitation appears convincing on brief inspection, because 97% of it is real. In the shown pixels 22% to 25% of the lit ones nearly copy a neighbor. Among the invented ones 6% to 12% do, or all of them if they are simply copied [@1].

::image analysis/forgery-test/OUR-RECONSTRUCTION-clean-not-original.png | **This project's imitation** of CLEAN

## What can and cannot be counterfeited <span id="what-it-means"></span>

The same question arises for every claimed link to the creator, namely whether it could have been made by somebody who had only the public videos.

| Claimed proof | Possible to counterfeit | How this is known |
| --- | --- | --- |
| LOCK with its hidden pixels | Not in 2022, as far as is known. The hidden pixels of the account's copy [[test-log-pictures#are-the-pixels-of-lock-that-only-the-2022-copy-shows-genuine|carry a faint quarter turn]] first noticed in December 2026 | The imitation above lacks it |
| LOCK's colors, finer than a video can store | Yes, by somebody who thinks of it | The imitation above |
| GOLDEN's clear text | Yes | The imitation above |
| GOLDEN's exact colors in the pieces of DUAL | Not from GOLDEN's video. Possible for somebody who knew of DUAL and shifted its colors | [[june-2022#golden-colours-from-dual|The test]] |
| A picture in the style of the originals, one pixel per frame | Yes | [[bering|BERING]], by a member of the community |
| The [[handshake|handshake]] | Yes | [[run|RUN]] has it from a YouTube copy, and the imitator [[copycats|biomass]] used one |
| An older work in a new form | Yes | [[root|ROOT]]'s sound comes from a YouTube copy of LOCUS 12 |
| The [[unknown-voice|unknown voice]] | Yes | Its characters are in public videos |
| BRILL below row 160 | Not from public videos. A painter would have had to know two rhythms that nobody is known to have reported | The attempt above, and [[test-log-pictures#are-the-840-rows-of-brill-that-only-the-2022-copy-shows-genuine|the later test]] |
| Being named by the original Google+ page | No, without access to that account | [[google-plus|The post of March 2019]] |

The 13,158 hidden pixels of the 2022 account's LOCK [[had-the-originals#quarter-turn|carry a pattern]] that the imitation above lacks and that nobody is known to have noticed before December 2026 [@lock-6]. The account therefore very likely had the full picture. Now that the pattern is known, a new forgery could include it, so the test is worth something only for copies published earlier. The Google+ post remains the strongest link to the creator.

The same rule applies to the [[third-channel|third channel]]: a reproduction of details of the original videos shows only that somebody studied them. The two sounds on that channel that could be traced to older videos came from public copies, one of them very likely.

Three things would be hard to counterfeit: the file first uploaded to YouTube, a program that rebuilds a video exactly, and the source picture with the steps that turn it into LOCK. Each could be checked frame by frame.

The full record is in the test log under [[test-log-single-videos#could-the-2022-pictures-have-been-forged|the test of the 2022 pictures]].
