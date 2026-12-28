---
title: "Test log: the original series"
tags: [one pixel per clip, method]
order: 3
section: test-log
summary: How to repeat every test on where the 48,259 numbered videos split, what order they go in, and how wide their pictures are.
filter: Filter the tests on this page
---
Part of the [[test-log]], which explains the status words. Commands run from the project folder ([[downloading#local-paths|the public files that stand for its paths]]). Tests on what the voice says are in [[test-log-letters]], and tests on the noises in [[test-log-files]].

## Dates and order

### Does a second clock in the video files give a better order?
For season 23 it does. Seven of its 100 clips change place.

**Question:** some saved MP4 files carry a second time in their header. mnat [ordered season 23 by it](https://github.com/MaheshNat/unfavorable-semicircle). Is this order better, and does it help in other series?

- **Date:** December 25, 2026. **Status:** run once.
- **Inputs:** the headers of all held clips of the first channel. The time is present in 393 of 48,250 clips of the original series, all but one from seasons 19 to 25, and in 20,920 of 29,159 of BRILL (all files up to 21001, and none after).
- **Method:** the clips are ordered by the header time, and the average step of color between neighbors is compared with the order used until now.
- **Run:** `clock_read.py`, `clock.py`, `season23.py` and `clock_brill.py` in `analysis/mnat-round2/links/`
- **Result:** the average difference in color over distances of one to nine videos falls in season 23 from 61.78 to 59.90. One in 20,000 random moves of the same kind does as well. Between direct neighbors the step falls from 63.57 to 61.46, and 1,642 of the 20,000 moves (8%) do as well.
- **Result, width:** the order does not show a width of 10, which ranks 12th of 26.
- **Failed checks:** in BRILL, where the true order is known from the numbers, the header time leaves 896 neighbors in the wrong order and the file time 1,076. The required improvement was larger.
- **Raw results:** `clock.txt`, `season23.txt`, `clock_brill.txt` and `season23-order.tsv` in the same folder

### Which time zone does the community's old database use?

The community's database of 2016 prints upload times marked EST or EDT, which would be New York time. This test compared them with the times on the saved files. They are UTC, so every time quoted from that database has to be read as UTC.

**Question:** are the times it prints as "EST" and "EDT" New York time?

- **Date:** December 23, 2026. **Status:** Repeated. Identical.
- **Inputs:** saved pages in `sources/web-finds/unfavorablesemicircle.com/`, and `analysis/videos.csv`
- **Method:** compare the printed times with the times on the files held here.
- **Run:** `python3 -I analysis/original-series/database_zone.py`
- **Result:** no, they are UTC. 519 of 520 agree to within 15 minutes, and the other is 18 minutes out.
- **Could not see:** BRILL 40202 to 40220, because those files are not held.
- **Raw results:** `analysis/original-series/database_zone.txt`

### Was there a season 26?

The community's list has a last season of 15 videos, dated February 2016. This test looked up each one. All were posted between May and August 2015 and belong to earlier seasons, so season 26 never existed.

**Question:** were the 15 videos listed as [[original-series|season 26]] really posted on February 20 to 25, 2016?

- **Date:** December 23, 2026. **Status:** Repeated. Identical, and checked again by looking up each video directly.
- **Inputs:** `analysis/videos.csv`, and the community's list saved on February 23, 2016, `sources/web-finds/google-sheets/nonbrill_database_2016-02-23.tsv`
- **Method:** match videos by their YouTube ID, then compare each file's time with the listed upload time.
- **Run:** `python3 -I analysis/original-series/upload_times.py`
- **Result:** no. All 15 were posted between May 29 and August 10, 2015: three in season 10, one each in 12 and 14, and ten in 15.
- **Could not see:** why those files were written again in 2016.
- **Raw results:** `analysis/original-series/upload_times.txt`

### Which order is right within a season?

A season's picture depends on the order of its videos, and two records of time disagree. This test drew the pictures with each. The time on the file gives the smoother picture in 18 of 20 seasons, so that order is used.

**Question:** does the time on the file, or the listed upload time, give the smoother picture?

- **Date:** December 23, 2026. **Status:** Repeatable.
- **Inputs:** as for season 26 above.
- **Method:** the average change of color between neighbors, in each order and shuffled, for 20 seasons.
- **Run:** `python3 -I analysis/original-series/which_order.py`
- **Result:** the file time is smoother in 18 of 20, all but seasons 11 and 14.
- **Could not see:** the true order of videos posted seconds apart. It used the old season labels.
- **Later result, December 25, 2026:** an order made from both times [[test-log-original#which-results-rest-on-the-order-of-the-original-series|is smoother than the file time]] in 18 of 20 seasons. Tests of the order now use it.
- **Raw results:** `analysis/original-series/which_order.txt`

### Which results rest on the order of the original series?
Some figures do, and no conclusion about a message. In a better order the row widths of seasons 5 and 7b become clear, and season 17 misses one criterion by a little. The pairs of neighboring sounds are slightly more uneven than chance usually gives, for an unknown reason.

**Question:** the tests of the [[original-series|original series]] took the order of its videos from the time stored with each file. Do their results hold in [[original-series#order|a better order]], made from this time and the listed upload time?

- **Date:** December 25, 2026. **Status:** run once in full. The quick programs were run again on the same day by a second worker, with the same figures.
- **Inputs:** `analysis/videos.csv`, `analysis/layout/tab.npz`, the older list `analysis/hunt/kept/videos-first-version.csv.gz`, and the community's list saved on February 23, 2016, `sources/web-finds/google-sheets/nonbrill_database_2016-02-23.tsv`.
- **Method:** each video is placed by the earlier of the file time and the listed time less 6 seconds (less 4 in seasons 15 to 17), by `season()` in `analysis/straighten/st.py`. Two copies of the project folder are made that differ in this order only, and the older programs run in both without a change.
- **Criteria:** a statement stands if the criterion of its own entry gives the same answer in both orders. They were written before the runs, 20 at first (T1 to T20) and T21, F5, F6, F7 and F8 later, each before its own run. The rule F4 for the neighboring sounds was written after their unevenness of 1,451 was known.
- **Run:** `python -B analysis/video-order/copies.py FOLDER`, `bash analysis/work-folder.sh FOLDER/hunt-NEW` with the reordered list and table put into it, then `bash analysis/video-order/run.sh python FOLDER`. The other programs in the folder are run one by one, as the first lines of each say.
- **How much changes:** in seasons 3 to 14, 41 to 57% of the videos are followed by another video than before, in seasons 15 to 17, 11 to 13%.

| Result | File times | Better order |
| --- | --- | --- |
| Row widths, clear | 4 (68), 16 (99), 17 (95) | 4 (68, 69), 5 (70), 7b (77), 16 (99) |
| Season 17, copies in pieces of six as deep | 2 of 1,000 | 13 of 1,000, at 93 to 95 |
| Row widths, weak | 5 (70 to 72), 7b (76 to 78), 9 (64), 15 (14 or 15) | 9 (66), 15 (15) |
| Season 7 begun twice: uncommon colors in the same order, and the most at a later place | 43, 7 | 44, 8 |
| Season 7 merged: pixels, only in 7a, only in 7b | 327, 110, 57 | 328, 104, 58 |
| Openings of 7a and 7b: half of the pairs lie within | 6 places | 3 places |
| Merged opening alone: best distance, copies as good | 95, 8.8% | 97, 0.0% |
| One picture through all seasons: swaps as good | 34% | 22% |
| Season 20: the same sound twice in a row (6.7 expected) | 6 | 7 |
| Season 23: rank of the distance 10 among 48 | 47 | 22 |
| Unevenness of neighboring sounds (1,296 expected) | 1,342, P 0.18 | 1,451, P 0.002 |
| A sound follows itself (779 expected) | 834 | 786 |
| The whole reading follows itself (19 expected) | 40 | 32, P 0.0045 |
| Links at distances up to 3,000: strongest expected by chance | 1.6 times | 0.35 times |
| Anagrams of seven and eight letters | 9 and 1 | 10 and 0 (10.6 and 1.9 expected) |
| Season 11 in rows of 58 and 90, above shuffled copies | 96.2%, 37.1% | 55.9%, 90.7% |

- **Unchanged conclusions:** the division into 26 series; seasons 6, 9 and 10 as bits; letters against color, dot and title; the places of the dots; other pixel orders; no exact width for season 7; no width and no shapes in season 11.
- **Criteria not met:** the better order was to be smoother than 200 copies with the same moves in all seasons, and is in 15 of 20. It is smoother than both clocks in 18 of 20, as required. Neighboring sounds were to count as unrelated down to P 0.01, and have 0.002. Season 4 reaches 5.2 in back-and-forth rows of 990, where 4.7 was allowed, and seasons 1 and 22 resemble each other at 0.56, where 0.5 was allowed. Shuffled copies reach both values: 5.9 for season 4, and 0.56 in 89 of 500.
- **The neighboring sounds:** a link was to be pursued only with P below 0.001 for the 36 characters and distance 1 as the highest of 200. P is 0.0019 and the distance second, so by this rule it is no lead. Without season 16 the unevenness is 1,457, which none of 2,000 shuffles reached; season 16 alone, whose order is the surest of the ten, has 1,350 (P 0.14). If the listed time is reduced by one number of seconds in all ten seasons, the 36 characters give 1,289 to 1,337 at 0 to 5 seconds and 1,388 at 6, although the colors are most alike at 4 (1,225 expected). Long sounds do not come after short ones more often than before them.
- **Limits:** the better order was chosen because it makes neighboring colors alike, so tests of color are slightly favored in it. The letters, titles and dots had no part in the choice. The true order remains unknown.
- **Not repeated:** the searches with ciphers, keys and dictionary words, and those for a random number generator. They used the order of the file times. In seasons 4, 5, 6, 7 and 10 about half of the neighbors are then probably wrong, so a message in the true order could have been missed.
- **Raw results:** `CHECKS.txt`, `copies.txt`, `rows.txt`, `small.txt`, `neighbors.txt`, `seconds.txt`, `figures.txt`, `twice.txt`, `results.txt`, `more.txt` and `pictures.txt` in `analysis/video-order/`

::evidence analysis/video-order/CHECKS.txt | the criteria and results

### How fast was each season posted?

The 2022 answers say that the first plan was a million videos in 25 days, which needs 27.8 videos a minute. The first season was faster than that, and no long season after it came near.

**Question:** which seasons kept the pace that the [[answers-tested#the-course-of-the-project|first plan]] needs?

- **Date:** December 23, 2026. **Status:** Run once. The figures for seasons 1 and 2 agree with `analysis/answers_check.py`.
- **Inputs:** `analysis/videos.csv`
- **Method:** videos in a season, divided by the minutes from its first to its last. The busiest hour is counted as well. Seasons of fewer than 20 videos are left out.
- **Run:** `python3 -B analysis/history-pages/claims.py`
- **Result:** season 1 put up 1,247 videos at 31.3 a minute. Later seasons lie between 1.0 and 11.2, the highest being season 17, with 5,367 videos. Two short ones were as fast as the first: season 22, 75 videos at 32.6, and season 23, 100 videos at 31.7. BRILL ran at 2.3.
- **Correction:** the page on the answers had said that later runs reached 2 to 6 a minute.
- **Could not see:** the pace of season 10, because three of its dates are wrong. A long pause inside a season lowers its figure.
- **Raw results:** `analysis/history-pages/claims.txt`

### Why are the pairs of neighboring sounds uneven?
No cause was found. Sorting, repeats, reading errors and unequal use are excluded, and delays in uploading are too small. An accident is the most likely reading, because BRILL does not show the same pairs.

**Question:** in [[original-series#order|the better order]] the pairs of neighboring sounds of the [[original-series|original series]] have an unevenness of 1,451, where 1,296 is expected. Is this chance, an effect of the order, or a property of the sounds?

- **Date:** December 25, 2026. **Status:** run once.
- **Inputs:** `analysis/videos.csv`, the community's list of February 23, 2016, and the sizes of the video files.
- **Method:** the ten seasons that draw on every sound, 28,834 pairs, are compared with copies in which the sounds are shuffled within each season. Each possible cause has its own test, and series were made with each cause at the size seen.
- **Criteria:** written before the runs in `CHECKS.txt`. Four later additions are marked there.
- **Run:** from the project folder, `python -B analysis/neighbor-sounds/halves.py`, then `given.py`, `causes.py`, `later.py`, `made.py` and `extra.py` in the same way.
- **Size:** 9.07% of the pairs lie outside an even table, against 8.46% in shuffled copies, about one pair in 170 more than expected. P is 0.0016 in 40,000 shuffles.

| Possible cause | Result | Conclusion |
| --- | --- | --- |
| Ties and sorting | Ties broken at random give 1,395 to 1,472. Near ties are not in the order of the alphabet or the titles | Excluded |
| Upload times | The gap before a video depends on its sound, but delays of the true size give only 1,300 to 1,305 | Too small |
| Repeated videos | 1,456 without 560 possible repeats | Excluded |
| Reading errors | Each soundtrack has one character in all seasons | Excluded |
| Unequal use | P 0.001 when shuffled within 200 videos, 0.0016 within 50 | Excluded |
| A link between consecutive picks | Only at distance 1; distances 2 to 10 give 1,236 to 1,335 | Possible in this series only |

- **BRILL:** its pairs have 1,258 (1,294 expected), and their pattern is not that of the original series (correlation 0.014, P 0.29). A shared pattern would have been found in 96% of made series. Season 17 also shows nothing, but would reveal the effect in only 55%.
- **Criterion withdrawn:** two halves of the seasons agree at 0.051 (P 0.036), which met the criterion for a replication. Shuffled copies with as high a total agree at 0.052 on average, so the agreement adds nothing to the total. No pair is high in both halves.
- **Limits:** an error of the order remains possible. The excess is larger than predicted in the pairs that are neighbors in the better order only (110, 31 predicted), but not significantly. About 75 probabilities were calculated.
- **Raw results:** `CHECKS.txt`, `halves.txt`, `given.txt`, `causes.txt`, `later.txt`, `made.txt` and `extra.txt` in `analysis/neighbor-sounds/`

::evidence analysis/neighbor-sounds/CHECKS.txt | the criteria and results

## Series and pictures

### How many series is the original series?

The 48,259 numbered videos were thought to be about 25 series, called seasons. This test looked for breaks in posting time, color and sound. There are 26 series, because season 7 was started, stopped and started again.

**Question:** are the [[original-series#seasons|seasons]] separate series, and are there breaks inside them?

- **Date:** December 23, 2026. **Status:** Repeatable. The season 7 result was checked again with a separate script and gave the same numbers.
- **Inputs:** `analysis/videos.csv` and `sources/web-finds/google-sheets/nonbrill_database_2016-02-23.tsv`.
- **Method:** a break needs two of three signs: a long pause in both sets of times, a change in the kind of sound, or colors not used before. Uncommon colors were then sought that come back in the same order in another run.
- **Run:** `sh analysis/original-series/parts/run.sh`
- **Comparisons:** 65 places, 325 pairs of runs, and 679 places in season 7.
- **Result:** 25 breaks, so 26 series. Season 7 starts again after 270 videos: 43 uncommon colors return in the same order, against at most 7 further on, and 22 when the order is shuffled. No other pair does this.
- **Changed after looking:** the first version of the rule left 13 places undecided, so it was changed. Both outputs are kept.
- **Could not see:** whether pieces of 1 to 6 videos after a pause belong. Pauses under 20 minutes were tested only between seasons.
- **Later result, December 25, 2026:** in [[test-log-original#which-results-rest-on-the-order-of-the-original-series|a better order]] the breaks are the same, and 44 uncommon colors of season 7 return, against at most 8 further on. With one opening shuffled a second program finds 18 as a rule and 22 at most.
- **Raw results:** `breaks.txt`, `breaks-first-pass.txt` and `restart.txt` in `analysis/original-series/parts/`

### How wide are the rows of each season?

Each season draws a picture, and its row width has to be found from the videos alone. This test measured it for every season. The answer is clear for four seasons and weak for three; too many videos are missing from the rest.

**Question:** which row widths can be measured, and does one long composite show more?

- **Date:** December 23, 2026. **Status:** Repeatable.
- **Inputs and run:** as above.
- **Method:** color likeness at every distance from 12 to 250, against 60 or 200 shuffles. Then likeness across 18 breaks at 239 distances, against 200 random swaps.
- **Result:** clear for seasons 4, 15, 16 and 17 by this program. Season 15 is [[test-log-original#which-results-rest-on-the-order-of-the-original-series|weak by a second one]]. Weak for 5, 7b and 9, and with 22 runs tried one weak result could be chance. A long composite shows nothing more: 34% of the swaps do as well or better.
- **Could not see:** true widths where many videos are missing.
- **Later result, December 25, 2026:** in [[test-log-original#which-results-rest-on-the-order-of-the-original-series|a better order]] seasons 4, 5, 7b and 16 are clear, 17 misses one criterion by a little, and 9 and 15 are weak. For the long composite 22% of the swaps do as well.
- **Raw results:** `widths.txt` and `together.txt` in `analysis/original-series/parts/`

### Do the small seasons reuse pictures?

Some seasons have only a handful of videos. This test looked for their exact colors elsewhere. Season 24's are all in season 25, and season 19's are all in season 2 in the same order, so these small seasons repeat parts of larger ones.

**Question:** do the exact colors of the small seasons turn up in other seasons?

- **Date:** December 23, 2026. **Status:** Repeated. Identical.
- **Inputs:** `analysis/videos.csv`
- **Method:** count the exact colors each small season shares with every other season.
- **Run:** `python3 -I analysis/original-series/small_seasons.py`
- **Result:** all 6 of season 24's colors are in season 25. All 5 of season 19's are in season 2, in the same order.
- **Since then:** a third run, during the audit, gave the same matches. One background count went from 361 to 371 colors, because ten videos have been moved into season 15.
- **Could not see:** near matches. The odds of this happening by chance were not worked out.
- **Raw results:** `analysis/original-series/small_seasons.txt`

### Season 7's two copies merged

Season 7 posts the start of one picture twice, with different videos missing each time. This test merged the two to recover the row width. It is about 110, but too much is lost to give an exact figure.

- **Date:** December 23, 2026. **Status:** Repeated in part. The line-up and clock tests came out the same. The width tests ran once, with fixed seeds.
- **Inputs:** list `season-7-merge`, with nine known pictures as controls.
- **Method:** match exact colors between 7a and the start of 7b. Test whether pauses show lost videos. Then look for the distance at which videos look alike, allowing for losses and disorder, against shuffles.
- **Pass marks:** set first, in `plan.txt`. Beat 99% of shuffles, the same width in 80% of gap draws, and both halves within 2. Only the first was met.
- **Run:** `sh analysis/original-series/merge/run.sh`, about 40 minutes
- **Result:** no exact width. Rows repeat every 76 or 77 of the videos held, which none of 200 shuffles matched. Near the opening the distance is 62. 7b holds 56% of the opening (47 to 66%), so the true row is about 110, probably 94 to 133.
- **Decided after looking:** the test in pieces, which gives the 110 and the 97 rows.
- **Other seasons:** season 5 repeats every 71 held videos, clearly. Season 9 every 67 or 68, but its halves differ. Seasons 13 and 14 show no steady distance.
- **Could not see:** the loss after the first 217 videos of 7b. With the same losses, the test found 48 of 108 known pictures.
- **Later result, December 25, 2026:** in [[test-log-original#which-results-rest-on-the-order-of-the-original-series|a better order]] the merged opening has 328 pixels, and half of the pairs lie within 3 places in place of 6. The same criteria are met and missed.
- **Raw results:** the `.txt` files in `analysis/original-series/merge/`

### Did the lost BRILL videos have the colors of the 2022 picture? <span id="did-the-lost-brill-videos-have-the-colours-of-the-2022-picture"></span>
Yes. A viewer wrote in February 2016 that two batches of BRILL videos, all since lost, were white, orange and bright yellow. In the picture of 2022 these numbers are among the brightest and yellowest of the whole gap.

**Question:** did the lost [[brill|BRILL]] videos have the colors that the picture of 2022 gives them?

- **Date:** December 25, 2026. **Status:** run once; both marks passed.
- **Inputs:** `june_22_brill_composite.jpg`, 1,000 × 1,000 pixels; [the thread of February 26, 2016](https://www.reddit.com/r/UnfavorableSemicircle/comments/47musf/), in which Delix72 names BRILL 39517 to 39600, uploaded from 11:27:29 to 11:57:42, and a second batch only by its times, 05:04:07 to 05:43:51.
- **Method:** the criteria were written first. A pixel counts as vivid if its strongest channel is at least 150 and it is either nearly white or between orange and yellow. The share of vivid pixels in the named numbers was compared with all stretches of the same length between 29274 and 40220. The numbers of the second batch were calculated from the times: 38481 to 38588.
- **Run:** `lost_colours.py` in `analysis/reddit-reading/`
- **Result:** in the first batch 74% of the pixels are vivid, in the 40 numbers before it 2%. Only 0.6% of all stretches reach as much. In the second batch it is 59%, and 0.8% of all stretches. The middle stretch has none.
- **Result, the clock:** the known upload times from 39000 to 40218 give 21.8 to 22.5 seconds for each number, without a jump. The viewer's times and those of the community's database are therefore one clock. Both are labeled GMT-0500 but are UTC, as another thread shows.
- **What follows:** the picture of 2022 shows the lost videos correctly at two more places, far from the [[brill#what-survives-of-the-lost-ones|six videos]] checked before.
- **Control:** all other stretches of the same length.
- **Failed checks:** none.
- **Could not see:** single colors. The witness gives three names of colors for 84 videos.
- **Raw results:** `CHECKS.txt` (T2) and `lost_colours.txt` in `analysis/reddit-reading/`

::image analysis/reddit-reading/lost-colours.png | Rows 29 to 40 of the picture of 2022, columns 300 to 799. The two stretches between violet lines are the videos that the viewer called white, orange and bright yellow

### Do the upload times place the lost videos of the eight large seasons?
No. With gaps placed by the upload times alone, none of the eight seasons lines up better than with the same gaps at other times. In every case the rows agree less than as posted.

**Question:** a lost video may leave a longer pause. Do the upload times state how many videos of seasons 4, 5, 6, 7b, 9, 10, 16 and 17 are missing at each place, and does the picture straighten when exactly those gaps are left?

- **Date:** December 25, 2026. **Status:** run twice with the same result. The criteria were written before any season was scored. The last three measurements were added after the main result.
- **Inputs:** the colors and both upload times of 42,848 videos; the times of [[brill|BRILL]], of [[nil|NIL]] 0 to 6423 and of [[point|POINT]] from 2562 on, whose lost numbers are known; five known pictures.
- **Method:** six fixed rules turn pauses into gaps, for example one gap for each 12 seconds above the usual pause, as in BRILL. The titles are random numbers and state nothing. The score is the height of the clearest peak in the likeness of videos 40 to 200 places apart. Each case has 3,000 copies: the same gaps slid along the season, the same gaps exchanged within 300 videos, and the videos shuffled within 25 places.
- **Criterion:** at most 1 of 1,000 copies of each kind as high, and a score above the season as posted.

| Season | Usual pause, middle half (s) | Gaps by the six rules | Score as posted, at distance | Score with one gap per 12 s, at distance | Slid copies as high, of 1,000: this rule; best of six |
| --- | --- | --- | --- | --- | --- |
| 4 | 10, 7 to 15 | 942 to 4,229 | 0.206 at 69 | 0.136 at 83 | 107; 26 |
| 5 | 10, 6 to 15 | 854 to 4,165 | 0.193 at 68 | 0.106 at 85 | 160; 136 |
| 6 | 9, 5 to 12 | 632 to 2,569 | 0.165 at 70 | 0.093 at 83 | 863; 524 |
| 7b | 10, 6 to 16 | 1,110 to 5,213 | 0.192 at 77 | 0.100 at 96 | 237; 48 |
| 9 | 13, 8 to 18 | 232 to 889 | 0.139 at 70 | 0.089 at 187 | 633; 498 |
| 10 | 9, 5 to 14 | 1,132 to 4,517 | 0.073 at 62 | 0.045 at 74 | 705; 364 |
| 16 | 6, 4 to 8 | 238 to 2,682 | 0.138 at 98 | 0.112 at 98 | 489; 93 |
| 17 | 5, 3 to 7 | 115 to 1,899 | 0.358 at 94 | 0.287 at 95 | 747; 481 |

- **Result:** no season passes with any of the six rules, and none meets the weaker mark for a lead. The score as posted is always higher.
- **Check on known losses:** in NIL and POINT the pause is doubled, and whole pauses give 96 of 102 and 7 of 7 lost numbers with 0 and 3 false gaps. In BRILL a loss adds 11 seconds to a usual 21. The rules find up to 87 of its 116, among 8,227 gaps. The number of gaps is therefore no count of lost videos.
- **Control:** known pictures 100 wide, with each season's length, noise and gaps by the rule of 12 seconds. If every gap is right, 79 of 80 pass, and 75 name 98 to 102. At three quarters right 74 of 80 pass, at half 47, at a quarter 17, and at none 1.
- **A clock as poor as BRILL's:** 22 of 80 pass. The result excludes a clock that is right in most places, and not one as rough as BRILL's.
- **Season 7b's opening:** 7a proves 89 losses there. No rule finds more of them than 95% of its slid lists. The criterion is missed.
- **Failed check:** a loss proved by 7a appears to cost 1.2 seconds (95%: 0.3 to 2.7), where 11 were expected. In 11 of 200 made pairs with a cost of about 10 seconds the same method gave as little; 5 were allowed. What a loss costs is undecided.
- **Room in the clock:** if a loss took 12 seconds, the times would hold 0.17 losses for each video held in season 4 and 0.01 in season 17. A width of 100 needs 0.45 and 0.06. Either a loss takes less time, or the usual pause already holds losses, or the rows are narrower.
- **Could not see:** the width, the number of lost videos, and weak hints in the times that would help only together with the colors. Pauses over ten times the usual were left without a gap: 4, 27 and 169 to 229 in seasons 10, 9 and four others, and 1 and 3 in seasons 17 and 6.
- **Not done:** the adjustment of gaps within the errors of the clock, and new pictures. Both depended on a pass.
- **Run:** `PY=python3 sh analysis/clock-gaps/run.sh EMPTYFOLDER`, with numpy, scipy, Pillow and gcc. About two minutes
- **Raw results:** `CHECKS.txt`, `clocktest.txt`, `control.txt`, `main.tsv`, `main.txt`, `why.txt` and `why2.txt` in `analysis/clock-gaps/`

### Do the orange pixels of season 2 form shapes at some row width?
This cannot be decided. With the uncertain order of the videos, the method recovers only 3 of 40 known drawings of the same size, so season 2 was not scored.

**Question:** the [[answers|2022 answers]] call season 2 an "Arecibo-looking image of orange/blue pixels". Is there a row width at which its orange pixels form connected shapes?

- **Date:** December 25, 2026. **Status:** run once. The criteria were written first, with the rule to stop if fewer than 20 of 40 drawings were found.
- **Inputs:** the two upload times of the 150 videos of season 2, for the delays and pauses. The colors were to be used only if the control passed.
- **Method:** for widths of 5 to 50, count the orange pixels that touch in neighboring rows, by a side or a corner, with up to three places left empty for missing videos. Compare with 2,000 orders that keep the lengths of the orange and blue runs. The chance is corrected for the search over all widths.
- **Criterion:** a corrected chance under 1% and the same best width in two orders, by the file's clock and by both clocks.
- **Control:** 40 drawings of 150 pixels, 35 of them lit, 6 to 30 wide, made of discs, rings, frames, crosses, bars and steps, with 0 to 3 pixels missing. Their order was disturbed with the delays seen in season 2. The two clocks differ by 37 seconds in the middle case, and the usual pause between videos is 9 seconds.

| Order of the drawings | Found, of 40 |
| --- | --- |
| Disturbed as in season 2, both orders | 3 |
| The true order | 15 |

- **Result:** the control fails, and the test ended there.
- **Could not see:** the width and the shapes of season 2. Even a perfect order would not be enough for most drawings of this size.
- **Limit of the control:** the drawings are this project's own. A picture with larger or more regular shapes might be found more often.
- **Run:** `ST_TMP=SCRATCH python3 -B analysis/stated-shapes/width2.py`, with numpy and gcc. About four minutes
- **Raw results:** `width2.txt` in the same folder
