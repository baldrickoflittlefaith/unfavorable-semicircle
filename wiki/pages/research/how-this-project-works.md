---
title: How this project works
tags: [method]
order: 1
was: [how-we-work]
summary: Who did the work, who has checked it, how an idea is tested, what each word of certainty requires, and which errors have been corrected.
evidence:
  - wiki/STYLE.md | the rules by which the pages of this wiki are written
---
This project began in December 2026 and builds on what the [[credits|community]] has found and saved since 2015. It is run by jeevesthefourth, the owner of this wiki, with Claude, an AI model made by the company Anthropic. Findings by others carry the finder's name where it is known. Results without a name were measured for this wiki.

- **The owner** decides what is examined, proposes ideas, listens and looks, and rejects weak arguments. A page that reports a judgment by ear or eye says so.
- **Claude** wrote the programs and the pages and made every measurement that is given as this project's own.

## Outside verification <span id="who-has-checked"></span><span id="editing"></span>

The results of this project have not been verified by anybody outside it unless a page says so. The "second check" described below is a separate program, but it was written by the same AI model. It finds errors of calculation but is not an independent review, and an error in reasoning could pass both. The scripts, input files and raw results are therefore kept with each page, so that others can repeat them. The published copy of the project leaves out some working files, test records and parts of data files. [[repeat|Repeating the work]] gives commands that repeat {count:repeat|words} main results from the public files alone, and {count:repeat-more|words} more that need a further file or program, in 1 second to 3 minutes each, apart from the download, on the computer described there, and explains how to run them.

The results of the community were obtained earlier, by other people with their own programs. In the following cases this project reached the same result from the saved files, so that each has two independent sources:

| Result | Found by | Confirmed by this project |
| --- | --- | --- |
| LOCK's frames form a picture, about 197 to a row | Tomas F, April 2016 | Row of 197.4 to 197.6 frames [@true-sizes-3] |
| [[harvest-family|DEPTH is the top of HARVEST]] | A deleted account and Yam0048, October 2016 | All 118,988 pixels that can be compared agree [@harvest-3] |
| [[original-series#season-20-is-delock-in-pieces|Season 20 is DELOCK cut in pieces]] (a [[words#term-season|season]] is one burst of uploads in the original series) | McSweepyPants, 2016 | 26 of its 27 sounds are cut from DELOCK. The other begins 1.1 seconds before DELOCK does and runs on into it |
| [[redloc|REDLOC and DELOCK]] use one recording | piecat and Lamdba, 2016 | The same recording, 1.52 times slower [@redloc-3] |
| [[nil|NIL's]] letters | tomasfra | Of 4,282 clips held 4,276 agree, one differs and five were blank. For the one that differs, NIL 1, [[posting-machine#random-numbers|the generator]] gives tomasfra's character |
| [[point|POINT's]] letters | tomasfra, 2017 | All 3,250 clips held agree |
| [[stabilitory-newing#the-hidden-pictures|Pictures in Stabilitory Newing's bars]] | N25_CT13, 2025 | The same pictures, and one rule for all 50 bars [@stabilitory-newing-6] |
| [[node|NODE]] says "help song" | NKC1982, 2018 | The same words [@hidden-text-4] |

mnat, a member of the community who works independently of this project, published 283 findings on December 25, 2026, and [[investigation#mnat-repository|82 of them are also results of this project]]. The results that both had by December 24, among them the poem, were reached separately, which supports them. Both used AI programs, and the agreement is no review of this project's work.

The [[findings]] name earlier work beside each result. Community members are also credited on each page and in [[credits]].

## How a test is made <span id="what-counts-as-a-finding"></span>

There are 100,581 [[channels#totals|videos saved as files of their own]], beside about 6,600 that survive only inside other files, and very many ways to arrange them, so some striking coincidences are bound to appear. Each result is therefore compared with what chance gives in its own test, with every setting tried in that test counted. The log holds {count:log} entries, and no figure allows for all of them together.

1. **Question and criterion.** The result that would count as success, called the [[words#term-criterion|criterion]], is usually written down before the test is run, in many tests in a file named `CHECKS.txt` or `plan.txt`. Entries say where it was not. Anything changed after the data was seen is listed in the entry. This order cannot be verified from outside: up to December 25, 2026, these files were committed to the project's record together with their results or after them. The published copy leaves out times of day in such notes, and `[time]` marks some of these places.
2. **Controls.** The same test is run on data where the answer is known, such as a message planted on purpose, and on data where there is nothing to find, such as shuffled letters or unrelated pictures.
3. **Second check.** A main result is measured again with a separate program, usually named `lead_check.py`.
4. **Record.** The [[test-log]] gives the input files, method, command, number of comparisons and raw results of each test, and says what it could not see. Attempts that failed are listed on [[failed-attempts|a page of their own]].
5. **Older tests.** A new result can make an older test outdated, for example by changing the size of a picture. Every test is then checked again, and those affected are listed in [[reconcile|Older tests affected by newer results]].

[[ledger#not-pursued|Three questions remain unfinished]], and none of them is a negative result:

- **Which tool placed the characters around the poem.** Two tests of these characters are finished: they [[test-log-sound#what-are-the-characters-scattered-around-the-poem|behave like random filling]], and they are [[test-log-sound#are-the-symbols-on-the-poems-page-in-the-cipher-of-the-google-post|in the cipher of the Google+ post]]. Further tests had been run for this question, but the AI model's automatic safety check stopped the report on them, so no result is stated.
- **Whether .NET's random number generator also selected the letters of BRILL and the original series.** At first only [[test-log-letters#did-one-running-generator-pick-brills-letters-or-the-original-series|the simple forms]] were tested, because the same check stopped the work. For the original series [[test-log-letters#did-a-common-generator-from-any-seed-pick-the-letters-or-titles-of-the-original-series|a later search of every seed]] found none in the forms it covers.
- **Whether a hidden text appears with guessed keys.** This project itself set the search aside.

The reason for the two stops is not known, and they say nothing about the videos.

A result is also checked against its alternative explanations. If another explanation predicts the same observation, the observation does not count for either. That the letters have no link to the pictures, for example, does not show that they are random, because an ordinary message would have no link either.

## Degrees of certainty

Every page uses these five words, in the sense defined here only.

| Word | What it requires |
| --- | --- |
| **Proven** | The result was measured in the saved files, or anyone can check it by looking, listening or repeating the steps. Chance is excluded by comparison with cases in which nothing is there. Every other explanation that was considered fails. If a criterion was not met at first, a later test with a new criterion, on data not used before, has been passed |
| **Very likely** | One explanation is far better than every other considered, but one step cannot be checked, or a criterion set beforehand was not met |
| **Likely** | The evidence points one way, and at least one other explanation remains open |
| **Possible** | The explanation fits, and nothing more supports it. It was not tested, or the test could not decide |
| **Unknown** | No explanation has support |

- The adverbs correspond to these words: "very probably" means very likely, and "probably" means likely. "Measured" means that the figure is proven, whatever it is taken to show.
- When only part of a result is proven, the page says which part. The subject of a picture, for example, can be unknown while its size is proven.
- **Reported** is not a degree of certainty. It marks something that a member of the community described and this project has not checked.
- **Accepted** and **disputed** are used of accounts, and are defined under [[channels|Channels and accounts]].
- Statements of the 2022 account have [[answers-tested#what-we-checked|a scale of their own]] (true, consistent, no support found, undecided), because it grades the agreement of a claim with the videos.

Three verdicts are used on many pages:

| Subject | Verdict | Reason |
| --- | --- | --- |
| The account of the 2022 answers | Likely the creator's | [[google-plus|The list of 2019]] names it, and it [[had-the-originals|very likely had the full pictures]] of LOCK and BRILL. It could have been taken over or handed on, and [[answers-tested#how-much-does-that-prove|no confirmed statement needed inside knowledge]] |
| The third channel and the second Twitter account | Disputed. The evidence suggests that they were not made by the creator, but it does not settle the question. On the scale above: likely somebody else's | [[third-channel#is-it-genuine|They are not on the list]], and their dots differ |
| The size of LOCK, 250 × 250 | 249.7 to 250.0 rows: proven. Exactly 250 × 250: very likely | [[lock#from-frames-to-picture|The length of a row is measured]]. The exact size assumes that the picture is square |

## Whoever made the videos <span id="privacy"></span>

This wiki does not name the person or persons who made these videos and does not guess at who they are.

<details class="data" markdown="1"><summary>Corrected errors: ten statements that stood on this wiki<span id="corrected-errors"></span><span id="mistakes-we-have-corrected"></span></summary>

The following statements were later found to be wrong or without support. The seasons in them are [[words#term-season|bursts of uploads]] of the first channel.

- **Lost videos of season 11.** This wiki first said that about 18 videos of season 11 were lost. The [[missing-repeats|black videos]] suggested many more, and the figure became 70 to 100, but the working for that figure cannot be found either. Tests have been entered in the [[test-log]] since.
- **Lost videos of other seasons.** The losses outside seasons 9 and 11 were called tiny. The rows of seasons 5, 7b and 17 line up [[missing-videos|once gaps are left between its videos]], which suggests otherwise but does not settle the question.
- **A season 26.** The community's list of the original series ends with a season 26, which this wiki copied. [[original-series#there-was-no-season-26|There was no such season]], because its 15 videos, dated February 2016 in that list, were posted in 2015.
- **The time of the first channel's suspension.** The time was copied from the community's wiki and was [[history#when-was-the-ban|wrong by hours]].
- **A spoken "3".** One short video was said to contain the spoken digit 3, as an old transcript has it, but contains only noise.
- **The width of HARVEST.** The picture was said to have been widened from 700 to 750 pixels. In fact every 15th frame of the video [[test-log-dots#which-other-pictures-are-two-woven-together|is a repeat]], caused by a change of speed.
- **The walls in DUAL.** Measurements on a copy with stretched contrast gave the shape straight walls, whereas [[test-log-colours#is-dual-a-drawing-pushed-out-into-3d|the unchanged colors]] show layers without them.
- **Videos made at 25 frames a second.** LOCUS, STEM, MOTH and CULLET were at first thought to have been made at this speed, because one color in six is repeated. It was then argued, wrongly, that a change of speed would repeat the right corner of each square only in one case of five. The question is decided by [[test-log-files#which-repeats-are-a-change-of-speed|the stray dots]], which are new on the repeated color, so that the color was sent twice.
- **The shape of SLIM.** The cloud of points that the colors of [[slim|SLIM]] form was called its shape under noise. The list of colors is in fact [[slim#the-surface|a closed surface]] that the colors do not show, and the cloud is not that surface.
- **The file in BRINE.** A part of the sound of BRINE 0 was called a part of the file `Qt5WebKit.dll`, although the same data [[brine#a-part-of-qt5webkitdll|would stand in any program]] with that engine built in. The file was [[test-log-files#which-file-holds-the-rows-of-brine-12|found on December 24, 2026,]] by repeated rows in another video, and is the library's copy in the video editor Shotcut.

</details>
