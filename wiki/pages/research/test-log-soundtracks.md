---
title: "Test log: soundtracks compared"
tags: [handshake, sound used again, method]
order: 11
section: test-log
summary: How to repeat every test on sounds that repeat, turn up in another video, or show how they were made.
filter: Filter the tests on this page
---
Part of the [[test-log]], which explains the status words. Commands run from the project folder ([[downloading#local-paths|the public files that stand for its paths]]).

Tests on speech, on LOCK's sound and on text played as sound are in [[test-log-sound]].

## Searches of all soundtracks <span id="repeats-and-sounds-used-twice"></span><span id="how-the-sounds-were-made"></span>

### Are the shifts of the offset in BRILL 49999 joins, and is the voice copied with its background?
In part, and very likely. Half of the largest shifts on the right side are joins of the blocks, and the voice was copied together with the sound behind it.

**Question:** the middle of the wave in the long [[brill-49999|BRILL 49999]] shifts suddenly at many places. Are these the joins of its blocks, and was the voice copied with its background or laid in three times?

- **Date:** December 25, 2026. **Status:** run once. The rule for the shifts was fixed before the run, but after four of them had been looked at. The comparison with the times logged in 2016 came after both were known.
- **Inputs:** the WebM copy of the video; the map of [[test-log-soundtracks#can-the-sound-of-brill-49999-be-put-back-in-order|the test before]].
- **Method:** the 40 largest jumps of the level of each side, in averages of 0.4 seconds, were compared with the grid of blocks of 0.78331644 seconds and with the joins of the map. The delays between the three places of the voice were measured for each character and for the loud layer beneath.
- **Run:** `offset.py` and `measure.py` in `analysis/brill49999-page/`
- **Result, right side:** 20 of the 40 jumps lie within 25 milliseconds of the grid, where about 2.5 are expected. 12 lie within 0.1 seconds of a join of the right map and 6 of the left map; times moved at random give at most 2.
- **Result, left side:** its jumps do not follow the grid (1 of 40).
- **Result, places logged in 2016:** four times given by unfavorablist on June 12, 2016, are such jumps: 2:48, 3:02, 5:30 ("looks like an edit") and 6:18. There the loud layer of the left side pauses or changes its place, while the main sound runs on.
- **Result, voice:** the delays of the 0, the 4 and the 9s differ from 675 and 1,143 whole blocks by 0.008 to 0.052 milliseconds, and those of the loud layer by 0.003 and 0.035. The loud layer plays the same place of the library under the 4 each time. A voice laid in three times would not have the same layer beneath it.
- **Could not see:** why the level differs between passages.
- **Raw results:** `offset.txt` and `measure.txt` in the same folder

### Can the sound of BRILL 49999 be put back in order?
In large part. The right side's main sound, eight minutes and two seconds long, is whole again. It is the JavaFX library and the two Unreal files, played at the same time. The left side adds the same library, played backward, filtered and very loud.

**Question:** the long [[brill-49999|BRILL 49999]] [[test-log-soundtracks#do-the-steps-at-equal-distances-in-brother-brill-49999-and-harvest-come-from-the-sound|was joined from blocks of 0.78332 seconds]]. In which order do they belong, and what is the sound when they are put back?

- **Date:** December 25, 2026. **Status:** run once, step by step. The full script has not been run from start to finish.
- **Inputs:** the WebM copy; `jfxwebkit.dll` of Java 8 update 66; `libcef.dll` and `Qt5WebKit.dll`, which [[brine|BRINE]] plays; the known clips of [[unknown-voice|the usual voice]].
- **Method:** the library plays at 5,000 bytes a second, so the bytes heard in a block tell its place in the uncut sound. The most likely path through all places was calculated, and each stretch was compared with the best other place. Blocks that are equal were not used for this, and served as a check. The left side was tested as left minus right.
- **Run:** `bash analysis/brill-blocks/run.sh WORK PYTHON SPEECHPYTHON`

| Layer | Where | What it is |
| --- | --- | --- |
| Main sound, 616 blocks, 482.5 s | Both sides alike | The library and the Unreal files; played forward, then backward, with other passages set in |
| Library alone | Right side, 239 different places (187 s) | At 83% of the blocks where both could be placed, the same moment as the left side's layer |
| Loud layer | Left side only | The library backward, from 21:42 of the file downward, through a strong filter and overloaded |
| The voice | Right side and left | Spoken once; the second and third time are copies, 675 and 1,143 blocks later |

- **Result, order:** 1,647 of 1,690 blocks of the right side (97.5%) are placed, in 30 stretches: 1,504 proven, 143 likely. After 20:00 it is 135 of 158 (39 proven, 96 likely). The passages there are the main sound and the library again.
- **Check:** of 464 pairs of blocks that are alike at 0.9 or more, the map puts 452 (97.4%) on one place in the right direction; at 0.8 it is 648 of 776 (83.5%).
- **Restored sound:** no block of the 616 is missing. Where a block and its follower come from different stretches, the step in the wave is 0.036; in 1,000 random pairings it was never below 0.079. A rate of 1,200 a second, half that of the Unreal files, keeps one phase through the whole.
- **Rule:** long stretches, copied or turned whole. There is no shuffle of single blocks and no regular pattern. The joins are hard: at the two that could be measured, the new sound takes over within a millisecond. No unturned sound lies under the turned one.
- **Rival, a pedal or sampler with reversed grains:** it would fade or overlap at the joins and would be fed by the passing sound. Neither fits. A turned stretch of 198 blocks would also need a memory of nearly 20 minutes. A program that jumps about in a stored sound by itself is not excluded.
- **Left side:** the loud layer has 876 blocks on such lines, where places a third of a block off give 72. It is silent in 44 blocks. Its copies always run in its own direction.
- **Speech:** none found in the restored sound. The detector responds in 1.4% of the time, against 3.1% as posted and up to 4.9% in random orders.
- **The voice:** with the main sound taken off, the place at 1:42 is much clearer. The three 9s lead the next character by 0.09, where 0.12 was asked, so they stay very likely.
- **Length of a block:** none of 380 simple candidates fits (samples, frames, beats a minute, lengths divided). By chance 0.06 would. The whole is 1,691 blocks and 16 milliseconds.
- **Failed checks:** counting single blocks (505 against 102, five times asked). The first map was no better than its control, because the library is full of tables with equal rows; it was made again twice, with stricter rules, after this was seen. Of the odd blocks, 52% have their best place where the even ones foretell it (90% asked). The line at 2,400 a second does not keep one phase. The speech detector heard 23.8% of a voice laid in, where 30% was asked. The first search for the loud layer found nothing, and the second 6 pieces where 20 were asked.
- **Unchanged by the order:** the library is heard in 542 of the 616 places, both in the restored sound and in a single copy.
- **Could not see:** 43 blocks of the right side; what else sounds in 153 blocks of it; the loud layer without its overload; the program used; the name of the second Unreal file. Between 12:51 and 13:28 of the library's time the sound shifts by 0.07 seconds, for an unknown reason.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/brill-blocks/`

::image analysis/brill-blocks/map.png | Which place of the files plays when. Blue: the main sound. Green: the library alone, right side. Yellow: the loud layer of the left side
::sound analysis/brill-blocks/restored-main-8m02.mp3 | The main sound put back in order, made by this project
::evidence analysis/brill-blocks/judge2.txt | every stretch of the right side, with the best other place
::evidence analysis/brill-blocks/smap.txt | the stretches of the left side's loud layer, and the control
::evidence analysis/brill-blocks/restore.txt | the restored sound

### Do the steps at equal distances in BROTHER, BRILL 49999 and HARVEST come from the sound?
All three are in the sound and not in the method, but the distances published for HARVEST were only two of many. BROTHER 9 and 3 are one recording cut in two, with a pulse every 5.5786 seconds. The long BRILL 49999 was put together from blocks of 0.78332 seconds, some of them turned around. HARVEST's steps are waves of its known tone of 200 Hz, slowed 70.56 times.

**Question:** [[test-log-soundtracks#were-other-soundtracks-or-pictures-joined-from-numbered-files-in-the-wrong-order|an earlier search]] found steps at equal distances in [[brother|BROTHER]] 3 and 9, the long [[brill-49999|BRILL 49999]] and [[harvest-sound|HARVEST]]. Do they come from the sound, or from the pieces of 10 milliseconds in which the search measured?

- **Date:** December 25, 2026. **Status:** run once, step by step. The full script has not been run from start to finish. The first criteria were written first; later ones are dated in `CHECKS.txt`.
- **Inputs:** the WebM copies; the MP4 copies of the same videos in the archive of 2023, which YouTube compressed separately; all ten recordings of BROTHER; five stretches of HARVEST.
- **Method:** the search was repeated with pieces of 9.7, 10.0 and 10.3 milliseconds, and with clicks and steps of loudness timed to the sample. The results were compared with 200 sets in which every event was moved by up to one second.
- **Run:** `bash analysis/regular-steps/run.sh WORK PYTHON`

| Sound | Distance | Returns | From, to | What it is |
| --- | --- | --- | --- | --- |
| BROTHER 9 | 5.5782 ± 0.0001 s | 24 | 3:53.0 to the end | the same pulse as in BROTHER 3 |
| BROTHER 3 | 5.578579 ± 0.000008 s | 38 | 0:02.5 to 3:28.9 | a recorded pulse of unknown origin |
| BRILL 49999, both sides | 0.78331644 ± 0.00000001 s | joins heard at 59 of 1,691 places | the whole sound | joins of blocks |
| HARVEST, steps of loudness | 0.1764 s | continuous | found in all three stretches tested from 3:45:00 to 6:15:00 | half waves of 200 Hz, slowed |

- **Result, BROTHER:** the pulse stays at the lowest height for 0.09 seconds, jumps to the highest, and falls back in about half a second. It is nearly the same each time ([[words#term-match-correlation-or-likeness|likeness]] 0.989), and what lies between is not (0.02). The MP4 copy has the same pulses.
- **Result, one recording:** when BROTHER 3 is laid behind the end of BROTHER 9, the pulses run on with an error of 5 milliseconds in 5.58 seconds. The sound at the join is also alike: 1.4 decibels of difference, where the next best beginning has 11.4. In the same way BROTHER 1 likely follows 3 (0.7 against 4.4). The other recordings are too uniform to be put in order.
- **Why the other BROTHERs lack it:** the pulse begins and ends within 9 and 3. In the other eight recordings it is absent. Laid into them at a quarter of its height, it was found in all eight.
- **Result, BRILL 49999:** the published 3.917 seconds are five blocks. A grid fitted on the first half of the sound foretells 48 of the 132 strongest clicks of the second half to the millisecond; at 200 other positions at most 3 fit. At these places the wave of both sides breaks off and goes on at another height. Passages that return turned around begin on this grid in 420 of 425 cases. The [[test-log-files#do-mnats-claims-on-text-and-mirrored-passages-in-brill-49999-hold|five known mirror points]] lie at whole or half places of it, as do four new ones: 577.63, 658.31, 928.16 and 1,299.85 seconds.
- **Result, HARVEST:** 1.9404 seconds are 11 half waves of 200 Hz at this slowness, and 1.0531 seconds are three waves of 201 Hz. The tone changes in the same way every second before the slowing, which gives rates at 199, 201 and other whole numbers. In a stretch not used before, 20 of the 20 strongest rates are whole numbers, where 4 are expected by chance. The step of 0.1764 seconds is absent at 0:50:00, 6:44:40 and 7:46:40, where the tone does not play.
- **Rivals excluded:** joins by Audacity's Change Tempo in HARVEST (1.05306 seconds, 1.05314 measured). HARVEST's recording of low tones, whose double thumps return every 5.57 seconds, was not found in BROTHER (0.07 at most, no better than at other speeds). The blocks of BRILL 49999 are not a whole number of bytes of its two known files (1,879.96 at 2,400 a second, 3,916.58 at 5,000).
- **Failed checks:** with pieces of 9.7 milliseconds BRILL 49999 gave 1.567 seconds, two blocks, and BROTHER 9 stayed under the mark at the same distance. The clicks of BROTHER 3 did not meet two criteria; its steps of loudness met all. HARVEST's two distances missed all three marks for a single distance, because many multiples of the wave fit nearly equally well. In BRILL 49999, passages that return in the same direction begin on the grid in 122 of 171 cases, where 80% was asked; with the turned ones it is 91%.
- **Changed on the way:** the comb of the second measurement was made faster after two sounds. The grid in BRILL 49999 was found by looking at the strongest 0.1% of clicks after 3% had shown nothing. The whole numbers in HARVEST were noticed first and then tested on a new stretch.
- **Could not see:** what made the pulse; why the blocks have this length; joins at which the wave happens to run on; the left side's returning passages.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/regular-steps/`

::evidence analysis/regular-steps/pulses.txt | every pulse of BROTHER 3 and 9, and the join of the two
::evidence analysis/regular-steps/turned.txt | the blocks of BRILL 49999 that return, and the mirror points
::evidence analysis/regular-steps/seconds.txt | HARVEST's rates as whole numbers

### Were other soundtracks or pictures joined from numbered files in the wrong order?
HOLDOUT was joined from 23 numbered files in the order of their names as text. This test looked for the same in the other long soundtracks and in the pictures. It found no second case.

**Question:** do other sounds or pictures consist of equal blocks that fit together better when an order sorted as text is undone?

- **Date:** December 25, 2026. **Status:** run once, step by step, with repairs. The full script has not been run from start to finish.
- **Inputs:** 116 soundtracks of 20 seconds or more, without LOCUS and ROOT; 60 pictures or parts of pictures with a known row length; 195 lists of colors.
- **Method:** the first criteria were written first; later ones are dated. Joins: clicks, steps and gaps at equal distances, for blocks of 1 to 600 seconds. Breaks: the ends of returning passages at nearly equal distances. Order: block ends against the beginnings that the undone order gives them. Pictures: the difference between neighboring rows, as posted and undone. Files are counted from 0 and from 1.
- **Run:** `bash analysis/numbered-files/run.sh WORK PYTHON`
- **Comparisons:** events moved at random, shuffled gaps, random orders, and sounds and pictures put into text order by this project.
- **Result, controls:** N* BRILL's clips (5.0001 s), HOLDOUT's pieces (1.0001 s), DEPTH's files (2.302 s) and HOLDOUT's blocks (239 s, p 0.001) were found.
- **Result, joins:** 36 other soundtracks have steps at equal distances. None fits the undone order (highest 1.6, needed 4.5). Most are loops or rhythms.
- **Result, breaks:** none in 16 other soundtracks, nor in HARVEST by its map of replays.
- **Result, order without joins:** DUAL met the first mark, but at 14 different block lengths, as a loop does.
- **Result, pictures:** four small ones met the first mark. Random orders of the same runs of blocks did as well (p 0.28 to 1.00).
- **Unexplained:** steps every 5.578 seconds in BROTHER 3 and 9, every 1.6 and 3.2 seconds on the right side of LOCK, mostly between 800 and 1,050 seconds, every 3.917 seconds in the long BRILL 49999, and every 1.053 and 1.940 seconds in HARVEST. **Later on the same day:** the returns in LOCK [[test-log-files#do-the-silences-of-locks-right-channel-identify-the-file|do not come from the file played there]]. Three of the four signs come from this search's own pieces of 10 milliseconds, and the click is unexplained. The steps in the other three soundtracks [[test-log-soundtracks#do-the-steps-at-equal-distances-in-brother-brill-49999-and-harvest-come-from-the-sound|are in the sound]].
- **Failed checks:** DEPTH's files, put into text order by this project, were not undone. RESET STRANGE YD was compared with 200 shuffled sets only, too few for the mark.
- **Changed on the way:** two comparisons were unfair and were replaced. The program's own 30-second pieces left false joins, and the sounds were measured again. The follow-up marks for the order and the pictures were set after the first hits had been seen.
- **Could not see:** the order of 150 files or fewer, unless passages return; files of two minutes in most sounds (12 of 33 found); ten files or fewer; names with leading zeros; 49 lists of MOTH.
- **Raw results:** `CHECKS.txt`, `joins.tsv`, `followup.txt`, `planted.tsv`, `breaks.tsv`, `order.tsv`, `peaks.txt`, `pictures.txt`, `pictures_second.txt` and `brother_steps.txt` in `analysis/numbered-files/`

### Do RUN, PORT and NODE hold an inverted echo?
RUN does, and its delay follows a clock that changes from part to part. PORT very likely has a very faint one between its sides. None was shown in NODE. Undoing it uncovers nothing new.

**Question:** is each sound added to itself upside down after a delay, as mnat stated on December 24, 2026, and is music heard once this is undone?

- **Date:** December 24, 2026. **Status:** run once. The tests of PORT's two sides and of the listed chords were added after the first tests had failed.
- **Inputs:** [[run|RUN]], 0:10 to 2:25; [[port|PORT]], the first 715.35 seconds; [[node|NODE]]'s five sounds.
- **Method:** the level of a sound plus its copy, for every delay from 5 milliseconds to 1 second. Unrelated sounds give +3 decibels. The rate of the steps in the wave is read from the jumps between samples.
- **Run:** `echo.py`, `steps.py`, `ticks.py`, `chords_after.py`, `after_repo.py` and `port_size.py` in `analysis/mnat-sounds/`, from the project folder
- **Result, RUN:** −7.5 decibels at 377.4 milliseconds until 0:24, and −1.1 from 0:48. The likeness changes sign at each further delay, as in an inverted echo that feeds itself.
- **Result, clock:** in nine parts the delay is a whole number of steps within 0.01. One base delay of 375.79 to 375.93 milliseconds, rounded up, fits all nine. Rounding down or to the nearest fits none.
- **Result, chords:** they stand out by 3.1 decibels before and 2.5 after. 38 of 40 wrong delays do as well or better.
- **Result, PORT:** nothing in the plain sound. Left against right, whitened, has its lowest value at 68.75 milliseconds in both halves, 6.7 to 8.4 spreads. Undoing it removes less than 0.001 decibels.
- **Not reproduced:** mnat's −4.16 decibels for RUN; −6.0 to −7.8 were measured.
- **Failed checks:** PORT at 68.84 milliseconds in the plain sound and in single channels; NODE; a first measure of held notes, which counted lines of the noise.
- **Could not see:** the rates of two parts between 0:32 and 0:41.
- **Second program:** `coordinator_check.py` in the same folder, written without the first. In RUN from 0:10 to 0:24 the level is lowest, −7.1 decibels, at 377.39 milliseconds. The next best delay gives +1.7.
- **Raw results:** `CHECKS.txt` and the other `.txt` files in `analysis/mnat-sounds/`

### Do GEN, COEF and DIFF hold an inverted echo, as RUN does?
None was found. The test that finds RUN's echo passes in none of 245 windows of GEN, COEF and DIFF with both sides together. Between 69 milliseconds and 0.8 seconds an echo with 5 to 15% of the sound's height would have been seen. At 20 milliseconds the limit is 10 to 30%, and shorter echoes cannot be excluded.

**Question:** is the sound of [[gen|GEN]], [[coef|COEF]] or [[diff|DIFF]] added to itself upside down after a delay, as [[test-log-soundtracks#do-run-port-and-node-hold-an-inverted-echo|the noise of RUN is]]? All four stand on the disputed [[third-channel|third channel]].

::image analysis/third-echo/curves.png | Likeness of a sound with itself, with all pitches made equally strong, at every delay from 5 milliseconds to 1 second. An inverted echo is a single line downward, as in RUN at 377.4 milliseconds. The dashed line is the limit. COEF and DIFF reach it at delays that change from one half of the window to the other. In the lowest curve this project added an echo to GEN

- **Date:** December 25, 2026. **Status:** run once. Criteria written before the run; a form for short delays was added later and failed.
- **Inputs:** GEN (38:07, MP4), COEF (4:12, MP4, one channel), DIFF (0:41, WebM). Control: [[run|RUN]]. Comparison: 33 other soundtracks, among them RETIO, LIMIT, DELOCK and NEO, at up to six places each.
- **Method:** the functions of the test on RUN, read from its programs without change: the level of the sound plus its copy, and the likeness after all pitches are made equally strong, for every delay from 5 milliseconds to 1 second. Windows of 13.5 and 46 seconds (DIFF 41), the lengths used for RUN, through the whole of each sound. A window passes if its lowest value lies 8 spreads under zero and at the same delay in both halves, or if the sum is quieter than the sound at that delay. An echo needs over 5% of the windows and three in a row with one delay.
- **Run:** `python -B analysis/third-echo/echo3.py null`, and the same with `sounds`, `planted`, `sides` and `short`; then `figure.py`
- **Control, RUN:** passes, with −7.53 decibels at 377.38 milliseconds from 0:10 and −1.11 at 376.56 from 0:48.
- **Control, other sounds:** 3.5% of 115 windows of 13.5 seconds pass. Of the long windows 11.4% did, so their limit was raised to 14 spreads by the rule set beforehand (4.5%).
- **Result, both sides together:** 0 of 169 short and 0 of 49 long windows of GEN, 0 of 18 and 0 of 5 of COEF, 0 of 3 and 0 of 1 of DIFF.
- **Result, single sides:** GEN's left side passes in 6 of 169 short windows and 1 of 49 long ones, its right side in 1 and 0, and DIFF's sides in none. The delays differ, from 22 to 64 milliseconds, and never stay for three windows.
- **Result, one side in the other**, the kind found in [[port|PORT]]: none in GEN or DIFF. A planted one of 0.5% was found in GEN and one of 2% in DIFF.
- **Rival:** in GEN the sum falls below the level of the sound in most windows, −1.25 decibels in the middle, although unrelated sounds give +3. Its wave repeats about every 14 milliseconds, so that a shift by half a period turns it over. No echo is needed for this.
- **Smallest echo that would have been found** in at least 90% of the windows, as a share of the sound's height, for the better of the two window lengths:

| Delay | GEN | COEF | DIFF |
| --- | --- | --- | --- |
| 8 ms | not found at 70% | 50% | 70% |
| 20 ms | 30% | 10% | 15% |
| 68.8 ms | 15% | 5% | 10% |
| 150 ms | 15% | 10% | 10% |
| 376.4 ms | 15% | 5% | 10% |
| 800 ms | 15% | 10% | 10% |

- **Failed checks:** the added form for delays under 60 milliseconds. It found planted echoes less often than the unchanged test, and decides nothing.
- **Could not see:** echoes of about 8 milliseconds or less, unless they are nearly as strong as the sound. A listener's idea that COEF was made with [[coef#the-sound|a comb filter of very short echoes]] is therefore not tested. Also unseen are an echo whose delay changes within 13.5 seconds, and one lasting much less than that. The echoes were planted in the finished sounds, not before YouTube's compression.
- **Raw results:** `CHECKS.txt`, `null.txt`, `sounds.txt`, `planted.txt`, `sides.txt` and `short.txt` in `analysis/third-echo/`

::evidence analysis/third-echo/echo3.py | the test, its comparison and the planted echoes

### Which recording does mnat compare with LIMIT at 13:04.5, and is NODE's squeal in LIMIT at another speed?
LIMIT itself: it is sound 1 and its known return. NODE's squeal was not found.

**Question:** does a likeness of 0.928 between spectra contradict the finding that [[node|NODE]]'s squeal is not in [[limit|LIMIT]]?

- **Date:** December 24, 2026. **Status:** run once, after a first run was stopped because silent stretches gave impossible scores.
- **Inputs:** LIMIT (WebM, all 24 sounds), NODE's squeal at 8:04, and seven other soundtracks, up to nine minutes each.
- **Method:** waves and spectra at both moments; then spectrograms at speeds 1/4 to 4, and stretched in time only, forward and backward.
- **Run:** `python -B analysis/mnat-sounds/limit_node.py`
- **Result, pair:** the moments are 2,317.215 seconds apart, the distance of LIMIT's return. The wave likeness over one second is 0.041, as mnat states. mnat's 0.928 was not reproduced: 0.64 to 0.94, depending on the window.
- **Result, meaning:** 0.04% of unrelated pairs in LIMIT also reach 0.928.
- **Result, NODE:** 0.506, backward 0.479, against 0.538 in BRING. LIMIT's own return gives 0.837.
- **Could not see:** a copy mixed with another sound. A planted one scored 0.482, below the best chance score.
- **Raw results:** `analysis/mnat-sounds/limit_node.txt`

### Are season 21's three tones a stretched piece of DELOCK?
Proven for the recording and the place: 10.7 to 10.9 seconds into DELOCK, stretched about 40 to 50 times. The program is not known.

**Question:** do the three sounds of [[original-series|season 21]] come from [[delock|DELOCK]], as mnat stated on December 24, 2026, or do they only share its scale?

- **Date:** December 24, 2026. **Status:** run once. mnat's place was known beforehand; all places were searched.
- **Inputs:** ♐201540, ♐382728, ♐480501; DELOCK, REDLOC, RETIO, LOYAL; 13 dance records of 1921 to 1924 and four records of "Homesick" from archive.org (`rivals.txt`).
- **Method:** the criteria were written first. Each window of 0.25, 0.5 or 1 second is given random phases, overloaded to the clips' level and compared by spectrum, 150 to 2,200 Hz. Rivals are tried at nine tunings and two speeds.
- **Run:** the steps in `analysis/mnat-sounds/run.sh`. Written afterward; not run from start to finish.
- **Result:** 0.973, 0.980 and 0.979 at 10.68, 10.78 and 10.88 seconds. Elsewhere in DELOCK at most 0.90; rivals at most 0.84 in 298,283 windows.
- **Shared scale:** one peak at 0 cents, lower by 0.06 to 0.09 at 20 cents. At 150 to 600 cents, at most 0.74.
- **Stretch:** the place moves 0.020 seconds per second of clip. Planted stretches of 5 to 80 were read within a factor of 1.5. The clips lie 0.10 seconds apart, as three pieces of one drone would at 40 times.
- **Control:** 10 of 10 planted drones found.
- **Failed checks:** the record itself, from archive.org, did not give the place, nor did REDLOC at 1.52 times its speed. The record's speed in DELOCK was not found in two tries.
- **Could not see:** the program; whether the three clips join. The two main tones alone fit 16 places in DELOCK and prove nothing.
- **Second program:** `coordinator_check.py` in the same folder, written without the first. It compares half-tone bands without the overload. It gives 10.75 seconds for ♐382728 (0.975) and 10.90 for ♐480501 (0.974). For ♐201540 it gives 28.05 seconds (0.941), so this clip's place rests on the first program.
- **Raw results:** `CHECKS.txt` and the other `.txt` and `.out` files in `analysis/mnat-sounds/`

### What is RETIO's falling layer when its fall is undone?
Unknown. The layer falls on one smooth course to the end of the video, from 0:32 at the latest. No speech was shown in it, but the test could not have shown speech.

**Question:** if the fall in [[retio|RETIO]] is undone over the whole video, does the second layer become speech, music or a steady recording?

- **Date:** December 24, 2026. **Status:** run once. The criteria were written first; later changes are dated. The course of the notes, and the likeness of the band of noise to it, were known beforehand.
- **Inputs:** RETIO (WebM) and the public video of the record of 1922. As a control, a person reading aloud, made to fall by this project.
- **Method:** the record is subtracted and its remains are masked. The spectrogram is described as a steady filter plus a layer that moves, and each course is scored on blocks of 4 seconds that were not used for the fit.
- **Run:** `rest.py`, `course.py`, `curves.py`, `undo.py`, `wrong.py`, `voice.py` in `analysis/retio-fall/`
- **Result, start (mark met):** from 2 to 94 seconds the course carried back from the notes is the best of 41 multiples. Its gain over no fall is 0.132, where 200 shuffled orders reach at most 0.031.
- **Result, course:** it is known in 42 of 51 blocks, among them 15 of the 16 from 0:32 to 1:36. From 0:14 to 3:22 it falls by 33.8 semitones, and its speed grows from about 0.05 to 0.25 semitones a second. A fall that is straight in semitones or in Hz does not fit, nor do the other sliding shapes of Audacity that were tried. A cubic curve does.
- **Control:** the record alone gives 4 known blocks of 51, and the blocks in another order 2.
- **Failed checks:** the notes were not shown to be level in the corrected sound (7 of 13 blocks, against 6 without correction), also after one repair of the measure. Whether the time was stretched together with the pitch is undecided: 2.1 spreads, where 3 are needed.
- **Speech:** the layer passed at none of seven speeds. This decides nothing, because the control reading, as loud as the noise, did not pass either. Speech recognition was therefore not run.
- **Second check, inconclusive:** `coordinator_check.py`, separate code that leaves the record in place, finds 0.17 to 0.21 semitones a second after 1:40, close to this course, but does not exceed its shuffled controls. Before 1:40 it finds no fall of this kind.
- **Could not see:** the first 14 seconds, the layer's own pitch and speed, anything outside 100 to 700 Hz, and sounds that coincide with the record. The lowered copy of the record was thinned, not removed.
- **Raw results:** `CHECKS.txt` and the other `.txt` files in the same folder

### Does RETIO's falling layer begin at the start of the video?
Likely. A band of noise sinks from 0:05 to 1:15 on the course that the falling notes foretell when it is carried back. The likeness was noticed before it was calculated, and a stricter test could not decide.

**Question:** the notes in [[retio|RETIO]] that fall by two octaves can be followed from 1:36 on. Does the layer to which they belong fall from the beginning?

- **Date:** December 24, 2026. **Status:** run once. The comparison was made after the band had been seen in a picture. Only the second test had a criterion written beforehand.
- **Inputs:** RETIO, with the record of 1922 subtracted as in [[test-log-soundtracks#what-is-left-of-retios-sound-without-the-record-of-1922|the test of the remainder]], and the record alone.
- **Method:** the strongest pitch of the noise is measured every 10 seconds. The course of the notes, fitted after 1:38 only, is carried back to the start and compared with it.
- **Run:** `python3 -B analysis/retio-page/band.py RECORD`
- **Result:** from 0:05 to 1:15 the band sinks from 570 to 406 Hz, or 5.9 semitones, where the course foretells 6.0. None of the eight points is more than 0.3 semitones off. A second band sinks by 8.4 semitones from 1:25 to 2:15, where 9.7 are foretold.
- **Control:** the strongest pitch of the record alone does not sink.
- **Failed check:** the second test undid the fall over the first 84 seconds and asked whether the noise gathers better. It chose no fall for RETIO and for the record alike, because the steady filter of 100 to 700 Hz outweighs what moves. The criterion was not met. [[test-log-soundtracks#what-is-retios-falling-layer-when-its-fall-is-undone|A later test]] allows for the filter, and its criterion was met.
- **Could not see:** whether the band and the notes are one sound.
- **Raw results:** `analysis/retio-page/band.txt`

### Which programs lay pieces of exactly these lengths?
SoundTouch 1.4 to 1.9.2, the method in Audacity 2.0.6 to 3.2.0, gives the lengths in NEO, FORM and GOLDEN. NEO and GOLDEN were processed at 48,000 samples a second, FORM at 44,100.

**Question:** a sound is made longer, or its pitch is changed, by laying short pieces after one another. Which programs, at which settings, give the lengths of the pieces in [[neo|NEO]], [[form|FORM]], [[golden|GOLDEN]], [[retio|RETIO]] and [[sqen|SQEN]]?

- **Date:** December 24, 2026. **Status:** run step by step. The lengths in NEO and FORM were measured again by the lead with separate code.
- **Inputs:** the five soundtracks; the public source code of SoundTouch (14 versions), Audacity, SoX, ffmpeg, mpv, MPlayer, VLC, Paulstretch and SuperCollider, read as text and not run.
- **Method:** the criteria were written first. Each program's rule for the length was calculated at 44,100 and at 48,000 samples a second, and compared with the lengths at speeds measured separately.
- **The rule that fits:** a piece of 125 milliseconds less an overlap of 8. At 48,000 samples a second this is 6,000 − 384 = 5,616 samples, and at 44,100 it is 5,512 − 352 = 5,160.
- **Run:** `bash analysis/piece-lengths/run.sh PYTHON UNSTRETCHED GOLDEN EMPTYFOLDER`. Written afterward; not run from start to finish.

| Sound | Measured, joins a second | Rule at 48,000 | Rule at 44,100 | Setting |
| --- | --- | --- | --- | --- |
| NEO | 8.54701 | 8.54701 | 8.54651 | Tempo −93.29%, or 14.903 times slower |
| FORM 0 | 8.54649 | 8.54701 | 8.54651 | 4.230 times slower, no round figure |
| GOLDEN | 27.292254 ± 0.000004 | 27.292253 | 27.290666 | Pitch raised by 20.10 semitones |

- **Luck:** 17 rules at two rates are 34 cases. One of them comes within a sample of a given length by chance in 1.2% of cases. NEO and FORM count as one test, because the rule gives the same length for everything slowed to half speed or less.
- **Round settings:** NEO's lies on a whole hundredth of a percent (chance about 1 in 80), GOLDEN's on a whole hundredth of a semitone (about 1 in 300). Both were noticed afterward.
- **Other programs:** SoundTouch 2 gives 3,617 samples, Audacity up to 2.0.5 and SoX 3,088, ffmpeg's `atempo` 1,024.
- **Rivals:** any program that contains SoundTouch 1.4 to 1.9.2 gives the same lengths. The method is therefore very likely, and the program is not shown.
- **RETIO:** 1,853 samples fit every tempo from about twice as fast upward, so the change cannot be read from the length.
- **SQEN:** the dips come every 3,839.36 ± 0.07 samples. No rule was confirmed.
- **Checked apart:** `lead_check.py` finds the joins as the moments at which the sound jumps in repeating itself. The strongest beat is 8.54701 a second in NEO and 8.54649 in FORM. The strengths are 0.67 and 0.69, and moments scattered at random give at most 0.04.
- **Failed checks:** the rule also says which place in the sound each piece should be taken from. It names 39% of the places in NEO and 6 to 7% in FORM, where the criterion was 70%. FORM's fade between two pieces is wider than 352 samples, for an unknown reason.
- **Corrected:** an earlier rate for GOLDEN, 27.292180, had a sign turned around. The event log was read with that rate.
- **Could not see:** which program contained SoundTouch. Audacity and closed programs were not run.
- **Raw results:** `CHECKS.txt` and the other `.txt` files in `analysis/piece-lengths/`

### What is left of RETIO's sound without the record of 1922?
The record is about a tenth of the sound. A lowered copy of it, a layer that falls in pitch, and something with joins every 1,853 samples remain. The last two have no known source.

**Question:** what else is in the sound of [[retio|RETIO]], and which part has [[test-log-soundtracks#which-soundtracks-were-changed-in-pitch-or-tempo-by-laying-short-pieces|the joins]]?

- **Date:** December 24, 2026. **Status:** run once, step by step. The record, the lowered copy and the fall were found again by separate code (`analysis/retio-page/check.py`).
- **Inputs:** RETIO (WebM), the public video of the record, two other bands' records of the tune, ten other soundtracks. Controls: mixes made by this project from the record.
- **Method:** the first criteria were written first; later ones are dated. The record was lined up, one filter was fitted on part of the time, judged on the rest, and the result subtracted. The remainder was searched for copies at every pitch, for sliding lines and for joins. A **spread** is the ordinary variation of a score between unrelated sounds.
- **Run:** the steps in `analysis/retio-rest/run.sh`. Written afterward; not run from start to finish.
- **Record:** no drift. 343 of 396 pieces of one second match at one constant distance, and in a third program (`analysis/retio-page/coordinator_check.py`) 39 of 40 pieces of three seconds do, against 1 of 40 for another band's record. It explains 11% of the power at 100 to 700 Hz, more in the first half than in the second. The same record clipped by this project is explained to 94%.
- **Lowered copy:** at 0.7995 of the pitch, 20.3 spreads (another band's record: at most 4.6). It is 1.0018 times as long, which gives an end at 202.06 seconds, where RETIO ends. The earlier test took it for the same length.
- **Falling layer:** from about 96 seconds, 23.4 semitones down in 104 seconds. With the fall undone, it holds two pitches a whole tone apart, in several octaves. The clipped record alone shows no fall.
- **Joins:** in both halves of the sound. The record and the falling layer run through unbroken. No pieces of 1,853 or 3,528 samples were found in the lowered copy.
- **Clipping:** at 0.29 of full scale, after a filter of about 100 to 700 Hz and before the last compression.
- **Failed:** the falling layer was not matched to the record at 0.4 to 4 times its length, nor to the 12 other sounds. The planned test of the joins, before and after the subtraction, could not decide.
- **Could not see:** falling copies weaker than the record, a second copy at 0.40 of the pitch, whether the falling layer began before 96 seconds ([[test-log-soundtracks#does-retios-falling-layer-begin-at-the-start-of-the-video|a later test]] makes this likely).
- **Raw results:** `CHECKS.txt` and the other `.txt` files in the same folder

### Was WINGSET laid from short pieces, as RETIO was?
This was not shown. Joins through the whole sound would very likely have been found. A regular change of loudness at exactly RETIO's piece length remains in the low tones, and its cause is not known.

**Question:** [[retio|RETIO]] was partly laid from pieces of 1,853 samples. [[wingset|WINGSET]] shows a repetition at the same length. Was it treated in the same way?

- **Date:** December 27, 2026. **Status:** two tests, each run once, with criteria written first. The earlier results on both sounds were known.
- **Inputs:** the soundtracks of WINGSET, RETIO and 39 other videos, and sounds made for comparison.
- **First test, joins:** two of its four measures were met and two were not. RETIO met all four.

| Sound | Measures met, of four |
| --- | --- |
| WINGSET | 2 |
| RETIO | 4 |
| WINGSET, lowered and laid from such pieces by this project | 4 |
| Ten sounds treated in this way | 9 of the 10 met the two that WINGSET missed |
| The same ten, lowered only | none |

- **Mixtures:** if one treated sound was mixed with an untreated one, the two measures that WINGSET missed found the joins in 2 of 10 cases. A treated layer in WINGSET can therefore not be excluded.
- **What remains:** between 100 and 400 Hz the loudness rises and falls every 1,852.97 samples (uncertainty 0.03), 23.8 times a second, in all eight parts of the sound.
- **Second test, joins or an added tone:** undecided. The sounds made for comparison were not separated as the criteria asked. The wave itself holds no clear tone at this rate. Added hums strong enough to change the loudness in this way left a far stronger trace.
- **Seen afterward:** a change of this kind between 100 and 400 Hz also appeared, more weakly, in four of six mixtures that were laid from pieces after mixing. It appeared in 1 of 42 in which only one part had been laid from pieces.
- **Limits:** only pieces of about 1,853 samples were tested closely. An effect that varies the loudness would give the same pattern.
- **Raw results:** `CHECKS.txt` and the outputs in `analysis/hidden-pieces/wingset/` and `analysis/hidden-pieces/wingset-rate/`

### Which soundtracks were changed in pitch or tempo by laying short pieces?
GOLDEN, NEO and FORM were changed in this way, as was already known. RETIO very likely was as well, since it has joins every 1,853 samples, and WINGSET may have been. Nothing could be undone in either.

**Question:** which soundtracks were changed by a method that plays short pieces more than once or leaves some out, and what do they hold when that is undone?

- **Date:** December 24, 2026. **Status:** run once, step by step. The joins in RETIO and WINGSET were checked with two programs written apart, which confirm RETIO only.
- **Inputs:** 150 sound files, 252 sides. For RETIO, the public video of the record of 1922 and three other bands' records from archive.org.
- **Method:** the first criteria were written first; later ones are dated. A sound changed in this way has repeats, or small breaks, at a steady rate. The whole sound is folded at each length of piece, and its four quarters are compared.
- **Run:** the steps in `analysis/hidden-pieces/run.sh`. Written afterward; not run from start to finish.
- **Known cases, found blind:** [[golden|GOLDEN]] 1,615.83 samples; [[neo|NEO]] and [[form|FORM]] 0 to 2, 5,160.
- **RETIO:** joins every 1,853.0 samples, with an agreement of 0.66 between the quarters. SoundTouch, the method in Audacity, lays pieces of this length when a sound is made at least twice as fast or lowered by an octave or more. It then leaves parts out, which cannot be restored.
- **WINGSET:** the same length, with an agreement of 0.84 in the first program.
- **Second and third program:** `lead_check.py` looked for the rate alone. RETIO's best was 1,853.00 samples, but only just (2.02 against 1.95), and WINGSET's was the block of an MP3. `lead_check2.py` compared the two halves of the sound at 2,623 lengths. In RETIO 1,853.0 was the best of all; in WINGSET it was the 366th; in seven other sounds the 555th or lower. The mark, best of all in both, was therefore met by RETIO alone.
- **RETIO's song:** the likeness to the record is 0.152 at the record's own speed and pitch, and 0.018 to 0.019 to the three others. 279 of 401 windows of 0.4 seconds lie at one constant distance, where chance gives fewer than one. A weaker copy lies at 0.80 of the pitch. The record runs through unbroken, so the joins belong to something else in the sound. They were not found where the lowered copy should have them.
- **BERING**, a tribute by a member of the community: joins every 2,690.3 samples. The program is unknown.
- **SQEN and RESQEN:** the loudness dips by 3 to 4.5 decibels every 87.06 milliseconds. SoundTouch has no such length. The cause is unknown.
- **All others:** none. In 189 sides the test would have seen both kinds of change.
- **Controls:** changed copies of 134 soundtracks, made by this project. Slowing 1.5 times was seen in 126, lowering by an octave in 127. In strictly regular computer music only 4 of 18 were right.
- **Rivals:** loops, rhythms, tones and the blocks of sound coders. Each flagged length was tested against them.
- **Failed:** a length of 3,264 in nine sounds was a fault of the method. WINGSET was compared with RETIO's record, another band's, DELOCK and LOVE at many pitches and speeds, without a match.
- **Could not see:** short changed sections in long sounds, programs that do not lay pieces, joins of 1,764 samples. Repeats could be missed in CRIMP, MAX TEND, NAMELESS, QUOT and FEND 5, joins in FOLD, HULL, LOVE and PER.
- **Raw results:** the `.txt` and `.tsv` files in `analysis/hidden-pieces/`

### Which soundtracks are others at a different speed?

A slowed copy of a sound can be hard to recognize. This test compared soundtracks across a range of speeds. It found only REDLOC with DELOCK, and CLEAN, whose left channel is one loop slowed again and again.

- **Date:** December 23, 2026. **Status:** Run once. The scripts were mended on the way and have not been run from start to finish. The CLEAN result was checked with a separate script.
- **Inputs:** the different soundtracks in `analysis/sound-files/items.tsv`, without single letters and re-uploads: 139 of 15 seconds or more, and 106 short clips. [[clean|CLEAN]] 0, 1 and 2 for the first part.
- **Method:** the criteria were written first. In CLEAN, slow one stretch, cut it in eight, and see where each piece fits the next stretch. For the rest, slow pieces of every sound 1 to 8 times and lay them over all the others at any pitch. Then cut the best 60 leads into eight pieces, which must fall on one straight line.
- **Run:** in `analysis/speed-matches/`: `clean.py`, then `stage1.py`, `leads.py`, `stage2.py` and `summary.py`. About 2.5 hours.
- **Result:** CLEAN's left channel is one loop, slowed about 4 times at each step, and 7.81 times for the last. The pieces score 0.88 to 1.00. Elsewhere only [[redloc|REDLOC]] and [[delock|DELOCK]] pass, with 8 of 8 pieces. None of 60 random pairs had even two pieces in agreement.
- **Second check:** `lead_check.py`, on CLEAN 0, gives 0.993 at 4.0013 times slower and 0.999 at 7.81. At 3.95 and 4.05 times it is 0.16 or less.
- **Failed checks:** CLEAN's pieces played backward reach 0.80, where under 0.5 was asked. A first fingerprint, made of loud points, could not find REDLOC and DELOCK and was dropped.
- **Changed on the way:** the rule for leaving out nearly empty pieces got its number after the first leads were seen, before the leads were checked.
- **Could not see:** 13 of the 60 leads, which had too few usable pieces. Steady or looping sounds such as FEND 12, MAX TEND, LIMIT and CULLET. Most of the very long videos: about 3% of each LOCUS, MOTH and HARVEST was used. Speeds beyond 8 times.
- **Raw results:** `CHECKS.txt`, `clean.txt`, `leads.txt`, `stage1.tsv.gz`, `stage2.tsv`, `stage2_not1.tsv` and `stage2_summary.txt` in `analysis/speed-matches/`

### Is ZUFCHO's phrase in any other soundtrack, at any speed?
No. The phrase in the left channel of ZUFCHO was found in none of the other soundtracks held, at 1/8 to 8 times the speed, forward or backward. The search found 92 of 100 copies planted 6 decibels under other sounds. Whether the same speaker says something else elsewhere could not be decided. The phrase does not repeat within ZUFCHO either, but its cut-off waves could be restored in part.

**Question:** does the recording in [[zufcho|ZUFCHO]]'s left channel, or another sentence by the same speaker, occur elsewhere, at any speed? Can the phrase be made clearer?

- **Date:** December 25, 2026. **Status:** run once in its final form. Criteria were written before the search; eleven changes and additions are listed in `CHECKS.txt`.
- **Inputs:** ZUFCHO's WebM file, left, 0.40 to 2.66 s, 150 to 8,000 Hz. The 581 soundtracks of `analysis/side-difference/list.tsv`, 237.4 hours, of which 158.3 have sound on the left. With right side and difference this makes 201.6 hours. Also 53,453 short clips outside the list: all 22,641 of Twitter and 30,812 of the first channel, chosen at random. Only 325 of them differ in sound.
- **Method, search:** first the shapes in the spectrogram are compared, at speeds in steps of 4%, and at normal speed also with only the pitch or only the tempo changed by up to 1.5 times. Places above 0.17 are then compared as waves, at speeds in steps of 0.015%.
- **Bounds:** 0.304 for shapes and 0.058 for waves. They are 1.05 times the best value of two false phrases, a computer voice distorted in the same way and the phrase cut into eight parts in another order, in a random half of the soundtracks.
- **Run:** in `analysis/zufcho-phrase/`: `scan.py FOLDER`, `control.py FOLDER`, `parts.py FOLDER`, `judge.py FOLDER`, `check.py`, `clips.py FOLDER SECONDS`, `within.py FOLDER`, `clear.py FOLDER`, `speaker.py FOLDER MODEL`, `figure.py FOLDER`. The scan takes 40 minutes on a graphics card.
- **Result, search:** ZUFCHO itself is found (shape 0.69, wave 0.80), and so are both cleaned copies by the community. Eight other places, in [[dual|DUAL]], [[limit|LIMIT]] and ⊕BELT 15, lie above a bound by 0.011 at most. At none of them do both parts of the phrase agree as waves. In the short clips nothing lies above a bound.
- **Controls:** the phrase was changed in speed (forward and backward), tempo or pitch, laid under ten soundtracks and compressed as MP3, AAC or Vorbis. Found: 97 of 100 at equal loudness, 92 at 6 decibels under, 81 at 12. A distorted computer sentence found its undistorted original in 93 of 100 cases, so a clean original would probably be found too. In [[form|FORM]] 1 only 6 of 10 were found at 6 decibels under.
- **Smallest part found** in 8 of 10 cases at 6 decibels under: 0.8 seconds at normal speed (1.1 seconds gave 7 of 10) and 1.5 seconds at other speeds. Single words can therefore be missed.
- **Result, repeats:** none within ZUFCHO, at half to double speed, so nothing could be averaged. The best wave likeness of a quarter of a second is 0.26. In eight sentences with a planted repeat it is 0.54 to 0.70.
- **Result, clearer version:** the waves were cut off at the limit of the format. Filling in the missing tops and removing the hiss raised four known sentences, distorted in the same way, from 0.6 to 4.9 decibels of sound against everything else. The gain for ZUFCHO itself cannot be measured.
- **Result, same speaker:** not decided. A speaker-recognition model tells the [[unknown-voice|usual voice]] from others with 7% errors after such distortion, but all test voices together only with 18%. ZUFCHO's values (0.20 at most) lie at the bound for wrong pairs (0.18), which a computer voice also passes. True pairs reach 0.26 to 0.46 in the middle.
- **Failed checks:** the false phrases should have stayed under the bounds in the unused half of the soundtracks. One place in DUAL, held in two files, reached 0.306. The first control of the check on the eight places planted copies in silence and found 10 of 18; laid beside the place, 16 of 18. The criterion of 0.8 for repeats cannot be reached after such distortion. Pieces of a quarter of a second reach a shape of 0.55, above the 0.54 that follows from the false phrases, but an undistorted sentence without repeats reaches 0.60. The weakened band of 800 to 1,600 Hz should have become fainter by the restoration; it did in the middle of all steps (by 2.6 decibels), but not on average, because of one thump at 1.1 s.
- **Could not see:** the same words spoken again, single words, copies much more than 12 decibels under another sound, copies changed in both pitch and tempo by different amounts, and soundtracks that are not held. In the short clips the difference of the sides was not searched, and 46,549 were not read. In 951 stretches with more than 40 places above 0.17, only the best 40 were compared as waves.
- **Not done:** no reading of the words was made or written down, and no speech program was run.
- **Raw results:** `CHECKS.txt`, `judge.txt`, `control.tsv`, `parts.tsv`, `finds.tsv`, `check.txt`, `check-first.txt`, `within.txt`, `within-control.txt`, `clear.txt`, `speaker.txt`, `clips-places.tsv` and `clips-done.tsv` in the same folder

::image analysis/zufcho-phrase/restored.png | Above: the wave as uploaded, cut off at 1 and -1, and restored. The low rumble and the hiss were removed as well. Below: the spectrogram before and after, with the pitches evened out

::sound analysis/zufcho-phrase/clips/2-restored.mp3 | The left channel of ZUFCHO, restored by this project, three times in a row

::sound analysis/zufcho-phrase/clips/3-restored-half-speed.mp3 | The same at half speed, an octave lower

### Is the music of ⊕BROTHER one score?
In part. Seven of the 11 soundtracks of ⊕BROTHER continue in another one exactly where they are cut at 180 seconds, so that ten of them form three longer pieces (two joins proven, four very likely, one likely). The notes of ⊕BROTHER 16 also stand in ⊕RATE, played again at another tempo (proven). No single score for the whole series was found: the two groups of soundtracks share neither samples nor a melody.

**Question:** is the music of [[sn-brother|⊕BROTHER]] one written score, and do its notes repeat or follow a rule from video to video?

- **Date:** December 25, 2026. **Status:** run once. The criteria were written before each step. Several steps were added after results had been seen; `CHECKS.txt` names them in order.
- **Inputs:** both sides of the 11 different soundtracks (WebM), [[rate|⊕RATE]], and 11 soundtracks of [[belt|⊕BELT]] (MP4) as the known case for the joins.
- **Method, notes:** as in [[test-log-soundtracks#are-rates-second-and-third-parts-one-melody-and-do-they-stand-in-another-video|the test of ⊕RATE]], but without a fixed beat. Up to 24 samples of 0.40 seconds were learned from each soundtrack, laid on it at whole semitones, and subtracted one by one. The spectrum was evened, which removes the series' filter. Samples that are pieces of one longer sound were joined.
- **Method, scores:** windows of 20 seconds of one soundtrack were laid on another at any start, tempo and step of pitch. In the control the starts and the number of notes stay, and only the pitches are exchanged.
- **Method, joins:** the last and first seconds of two soundtracks must stand one behind the other somewhere in the series, exactly as far apart as a cut at 180.000 seconds asks (within 1.5 thousandths of a second). Each pair was compared with 30 to 200 wrong distances.
- **Run:** in `analysis/brother-notes/`, in the order of `commands.txt`. About 3 hours with a graphics card.
- **Result, reader:** in all 11 soundtracks at least 99 of 100 notes planted by this project at equal loudness were read. In ten the notes cover 56 to 97% of the time with sound. In ⊕BROTHER 1 they cover 36%, so it counts as not read.
- **Result, 16 and ⊕RATE:** up to 1:28, 70 to 89% of the notes of ⊕BROTHER 16 stand in the first part of ⊕RATE in the same order. With the pitches exchanged 5 to 15% do. From one note to the next ⊕RATE is 1.144 times slower, but inside single sounds 1.1322 ± 0.0009 times. A slowed or stretched copy would give one factor for both. The first 38 distances between main notes are the same in both.
- **Result, rule:** the main sample falls on beats 4, 4, 5, 4, 4, 4, 5 and 5 apart, a round of 35 beats, which returns to the end of ⊕RATE's first part. The beat of ⊕BROTHER 16 is 0.440 seconds to 1:28, about 0.46 to 1:48, and 0.400 from 1:51. From 2:00 to 2:45, 24 to 42% of its notes stand in the same part of ⊕RATE, 1.258 times slower.
- **Result, 13:** it holds the main sample 20 times in its first 29 seconds, at four pitches. Neither the 39-beat phrase of ⊕RATE (sum 8 of 13, reached by chance in 33% of orders) nor the rhythm 4, 4, 4, 5 passed its criterion there.

| Join | Votes of 15 in the second test | Second program | Certainty |
| --- | --- | --- | --- |
| 5 to 4 | 15 | confirmed | proven |
| 15 to 45 | 15 | confirmed | proven |
| 48 to 2 | 15 | not confirmed | very likely |
| 0 to 48 | 7 | not confirmed | very likely |
| 16 to 13 | 7 | not confirmed | very likely |
| 2 to 5 | 4 | not confirmed | likely |
| 32 to 16 | 4 | confirmed | very likely |
| Best of the other 103 pairs | 3 | – | – |

- **Result, joins:** the three stretches are 32, 16, 13, then 0, 48, 2, 5, 4, and 15, 45. The last main notes of 16 and the first of 13 also keep the gaps of 1.6 and 2.0 seconds across the cut.
- **Result, scores between soundtracks:** patterns of 15 return in 45 (8 of 9 windows), 2 (7) and 4 (5), and patterns of 0 in 45 (3), at the same tempo and pitch. Every control with one side reversed gives 0. They are no copies: 20 seconds laid on each other as waves reach only 0.09 to 0.31. In 22 other pairs at most 2 windows agree.
- **Result, between the two groups:** of 1,353 windows, 38 beat 50 exchanged orders, where chance gives 27. With one side reversed it is 30. One window passes the full mark (⊕BROTHER 16 from 2:00 in 0), and none when reversed. All its 16 common notes have one pitch, so this is a shared rhythm at most, not a melody.
- **Rivals:** the agreements of 15 with 45, 2 and 4 are explained as well by a program that repeats a stored pattern as by a written score. The joins are explained by one long recording cut every 180 seconds.
- **Known cases:** the three known joins of ⊕BELT were the three best of 110 pairs, at the known overlap of 55.2 thousandths of a second. A new pair has the same overlap: 19 to 2 (0.70, where the bound is 0.62).
- **Failed checks:** (1) the reader was to add at most 5 false notes; 8 to 29 appeared in nine soundtracks. Against 1% of the notes, a criterion set after the first reading, 0 and 4 still fail. (2) ⊕BROTHER 16 itself misses the rhythm 4, 4, 4, 5, because its round is longer. (3) The first two tests of the joins missed their known case or their mark, and a test by clicks at the cut said nothing. (4) 32 to 16 passed the first join test at one length of piece out of three. (5) The second program confirmed three of seven joins; steady buzzes mislead it. (6) Single rows of 16 also pass against ⊕RATE played backward in 3 of 108 windows, because a round is much alike in both directions; whole windows with all samples do not. (7) At least eight of ten joins were asked for "one piece".
- **Could not see:** where ⊕BROTHER 1 belongs; joins at places whose music never returns; copies half a semitone off; what the samples are. Whether the notes were written by a person or made by a program cannot be told from them.
- **Raw results:** `scores.tsv` (all notes), `cut180.txt`, `cut180b.txt`, `check_join.txt`, `align-16-RATE-part1.txt`, `inside.txt`, `round35.txt`, `same.txt`, `copies.txt`, `beats.txt`, `lead.txt` and `CHECKS.txt` in the same folder

::image analysis/brother-notes/same-score.png | Notes of one round of 35 beats in ⊕BROTHER 16 and in ⊕RATE, read by this project, with those found in both in blue

::image analysis/brother-notes/votes.png | Result of 15 tests for each pair of soundtracks, which ask whether the second begins where the first ends. Seven pairs pass

::sound analysis/brother-notes/same-round-brother-16-then-rate.mp3 | The same round of 35 beats, first in ⊕BROTHER 16 and then in ⊕RATE

::sound analysis/brother-notes/brother-5-then-4-and-15-then-45.mp3 | The last 7 seconds of ⊕BROTHER 5 and the first 7 of 4, then the same for 15 and 45, set together by this project at exactly 180 seconds

### Are RATE's second and third parts one melody, and do they stand in another video?
In part. One phrase of 39 beats stands in both parts of ⊕RATE, at the same pitch and at two tempos (very likely). That the whole parts are one melody was not shown. The sounds that play it are also in ⊕BROTHER 16 and ⊕BROTHER 13. The two passages themselves were found in no other soundtrack, but the search would have missed badly distorted copies.

**Question:** after the sound of [[sn-brother|⊕BROTHER]] 16, [[rate|⊕RATE]] plays two more parts, with beats of 1.00267 and 0.8102 seconds. Do they stand in another soundtrack at some speed, and are they one melody at two tempos?

- **Date:** December 25, 2026. **Status:** run once in its final form. The criteria were written first. All changes, and two additions made after results, are dated in `CHECKS.txt`.
- **Inputs:** the WebM copy of ⊕RATE; the 581 soundtracks of `analysis/side-difference/list.tsv`. Part 1 is 0:00 to 3:24, part 2 is taken from 3:26 to 6:36, part 3 from 7:00 to 9:05.
- **Method, notes:** the parts consist of short recordings (samples), each begun on a beat and played at a chosen speed. A sample was cut out and laid as a wave over the whole sound at every semitone from 24 below to 24 above. In each beat the best note was subtracted before the next was sought. 32 samples were learned in this way.
- **Method, other soundtracks:** eight pieces of 4 seconds were compared by the shape of their spectrograms, at 1/4 to 4 times the speed, forward and backward. Six samples were compared as waves with the 23 different soundtracks of ⊕BROTHER and [[belt|⊕BELT]], and the main one with 125 soundtracks of 10 seconds to 20 minutes.
- **Run:** in `analysis/rate-parts/`, in the order of `commands.txt`. About 1.5 hours with a graphics card.
- **Result, notes:** 136 of 173 beats of part 2 and 141 of 153 of part 3 hold a recognized note. One sample carries all three parts. It can be heard alone at 3:40.5, where it lasts 1.02 seconds. Its notes lie within 0.02 semitone of whole semitones. In all three parts it falls on beats 4, 4, 4 and 5 apart, 17 in all. This also gives the beat of part 1, 0.503 seconds.
- **Result, common phrase:** from beat 67 of part 2 (4:47.7) and beat 35 of part 3 (8:23.4), 17 notes agree within 39 beats and 4 do not, a sum of 13. The best sum of 20,000 orders with the beats mixed is 6. A stricter control (`rhythm_control.py`) exchanges notes only between the same beats of different bars, so that the rhythm stays complete. 20,000 such orders reach at most 7. The pitches in the table are semitones from the note at 3:40.5. The sample is a noisy sound without one clear pitch, so no names of notes can be given.

| Beat of the phrase | Part 2 | Part 3 | Certainty of the notes |
| --- | --- | --- | --- |
| 0, 1 | −1, then 2 | −1, then 2 | certain |
| 4, 5 | −1, then 2 | −1, then 2 | certain |
| 9, 10 | −1 with 2, then −3 | −1 with 2, then −3 | certain |
| 12 | – | −3 | very likely |
| 13, 14 | −1 with −3, then 2 with −3 | −1, then 2 with −3 | certain |
| 16 | – | −3 | very likely |
| 17, 18 | −1 with −3, then 2 | −1, then 2 | certain |
| 21, 26, 30, 34, 38 | −1 | −1 | certain |

- **Result, other soundtracks, passages:** in 179.7 hours of sound nothing outside ⊕RATE reaches the bound of 0.353, which is 1.05 times the best value of four false pieces. The highest value is 0.312.
- **Result, other soundtracks, samples:** ⊕BROTHER 16 and ⊕BROTHER 13 hold them (best likeness 0.78 and 0.74). In both, the notes of the main sample lie 0.14 to 0.16 semitone above whole semitones of ⊕RATE. The factor 1.132, by which ⊕RATE plays ⊕BROTHER 16 slower, is 2.147 semitones and explains this. The other 21 soundtracks reach 0.33, samples played backward 0.34, and ten soundtracks of other channels 0.36. In the 125 soundtracks of 10 seconds to 20 minutes (14.9 hours of sound) the main sample is in these two and in ⊕RATE only: 0.56 to 0.89, where the criterion is 0.30 and the best of the others 0.26.
- **Controls:** 100 of 100 notes laid into the parts by this project were read with the right sample and pitch, both at equal loudness and 6 decibels under, and none was invented.
- **Failed checks:** (1) Of ten pieces of known slowed pairs 4 were found, where 9 were asked: two of [[clean|CLEAN]] and two of ⊕BROTHER 16 in ⊕RATE, but none of [[delock|DELOCK]], [[redloc|REDLOC]] and [[harvest|HARVEST]]. Pieces of 16 seconds did not help (2 of 8). (2) Of 80 planted pieces 47 were found at equal loudness, where 64 were asked, and 26 at 6 decibels under. (3) All samples together agree in 42% of the notes between parts 2 and 3. Mixed orders do as well in 0.35% of cases at most, but 50% was asked. The two halves of part 2 agree in only 45%, so the criterion was not fair. (4) A first look at the main sample alone, by its share of agreeing notes, did not meet its criterion too. The sum given above is the second addition. It was chosen after the phrase had been seen, and is therefore exploratory.
- **Could not see:** the origin of the samples and of the music; copies as distorted as REDLOC; the parts in videos that are not held.
- **Raw results:** `melody.tsv` (every note of the main sample with its certainty), `notes.tsv`, `notes-part1.tsv`, `compare.txt`, `phrase.txt`, `passages.txt`, `elsewhere.txt`, `main.txt` and `CHECKS.txt` in the same folder

::image analysis/rate-parts/phrase.png | The notes of the main sample in both parts of ⊕RATE, laid on each other at the common phrase

::sound analysis/rate-parts/part2-as-posted-then-main-sample.mp3 | Part 2 of ⊕RATE from 4:47.7 to 5:09.7, with even loudness, then the notes of the main sample alone, put together again by this project

::sound analysis/rate-parts/part3-as-posted-then-main-sample.mp3 | The same phrase in part 3, from 8:23.4 to 8:41.2, then the main sample alone

::image analysis/rate-parts/brothers.png | The samples of ⊕RATE in the other soundtracks of its channel. Only ⊕BROTHER 16 and 13 pass the mark

### What does RATE play after the sound of BROTHER 16?
Two further passages. ⊕BROTHER 16's sound ends after about 3 minutes and 24 seconds. A second part follows to about 6:40, and a third from between 6:40 and 7:00 to the end. Their beats last 1.00267 and very likely 0.8102 seconds.

**Question:** [[rate|⊕RATE]] was known to play the sound of ⊕BROTHER 16, 1.132 times slower. ⊕BROTHER 16 lasts 180 seconds, ⊕RATE 546. mnat reports another sound from 202 to 252 seconds, with a bar of 1.00267 seconds. What does the rest hold?

- **Date:** December 25, 2026. **Status:** run once; the criteria were written first, and the later steps are marked in `CHECKS.txt`.
- **Inputs:** the WebM copy of ⊕RATE (the MP4 held here has no sound) and ⊕BROTHER 16.
- **Method:** pieces of 0.45 seconds were looked for in the slowed ⊕BROTHER 16. The sound was then compared with itself at every distance from 0.9 to 25 seconds, in windows of 40 seconds.
- **Run:** `rate16.py`, `rate16b.py`, `rate16c.py` and `rate16d.py` in `analysis/mnat-round16/`
- **Result, first part:** 80 to 100% of the pieces are found up to 2:55, 20% from 3:20 to 4:35, and 0 to 30% later. The slowed ⊕BROTHER 16 is 203.8 seconds long.
- **Result, second part:** the sound returns after 4.0107, 9.024, 13.0347 and 17.0454 seconds. These are 4, 9, 13 and 17 times 1.00267, the bar that mnat published. It lasts to about 6:40. From 3:30 to 4:10 the wave of the left side is one-sided: 97 to 99% of its energy lies above or below the middle value, as mnat states.
- **Result, third part:** the sound returns after 3.2408, 7.2918, 10.5326, 13.7734 and 24.306 seconds, which are 4, 9, 13, 17 and 30 times 0.8102.
- **Shared sounds:** 97 of 700 pieces of the third part, and 33 of 280 of the first, stand in the second at the same pitch (likeness 0.7 or more). Played backward, none of 281 does.
- **Rival, one sound at two speeds:** excluded for the second and third parts. Slowed by the ratio of the beats, 1.2376, none of 116 pieces is found.
- **Failed checks:** both first marks. The share of pieces fell to 20% and not below, and from 202 to 252 seconds the strongest repeat was that of single notes. A test whether the second and third parts are one tune at two tempos did not meet its criterion: 23% of the pieces agree within the beat, where 25% and three times the best random order were asked, and twice was reached.
- **Could not see:** the source of the sounds, and whether the second and third parts stand in a video that is not held. [[test-log-soundtracks#are-rates-second-and-third-parts-one-melody-and-do-they-stand-in-another-video|A later test]] read the notes of both parts and found a phrase that they share.
- **Raw results:** `CHECKS.txt` and the four `rate16` text files in the same folder

::image analysis/mnat-round16/rate-parts.png | How much the left side of ⊕RATE resembles itself a fixed time later. Each distance fits one part only

### Which soundtracks share a recording at another speed?

This test laid every soundtrack over every other at speeds up to 20 times. It found that ⊕BROTHER 16 and the beginning of ⊕RATE are the same sound at two speeds. [[test-log-soundtracks#what-does-rate-play-after-the-sound-of-brother-16|A later test]] shows that this holds for ⊕RATE's first 3 minutes and 24 seconds.

**Question:** which soundtracks contain a recording that another video also contains, played at another speed?

- **Date:** December 23 and 24, 2026. **Status:** Run once, step by step. The full script has not been run from start to finish. It replaces [[test-log-soundtracks#which-soundtracks-are-others-at-a-different-speed|an earlier test]], which used about 3% of the longest videos and speeds up to 8.
- **Inputs:** 588 soundtracks, 21 of them silent: left, right and their difference. Three copies of MOTH were left out. Controls: known soundtracks slowed 2 to 20 times by this project, alone and under other sounds.
- **Method:** the criteria were written first. Turn each sound into loudness by pitch, cut all of it into pieces of 60 and 5 seconds, speed them up 1 to 20 times and lay them over all the others. Pieces that follow each other on one line make a lead. Each lead is then cut into 24 pieces, and the best are compared by wave. A separate pass compares single sounds of 0.2 seconds.
- **Run:** `bash analysis/speed-matches/all_run.sh WORK PY_TORCH PY_PLOT`, about 5 hours with a graphics card
- **Comparisons:** 277,729 ordered pairs of soundtracks with short pieces, about 38,700 with long ones, and as many backward. 85,492 pairs of single sounds by wave, then 62,892 more for ⊕BELT, ⊕BROTHER and ⊕RATE.
- **Result:** [[rate|⊕RATE]] holds the sound of [[sn-brother|⊕BROTHER]] 16, 1.132 times slower. ([[test-log-soundtracks#is-the-music-of-brother-one-score|A later test]] shows that the samples are slowed by this factor, and the notes played again at another tempo. This also explains the slipping loops below.) Of 400 pieces from its first 200 seconds, 396 were found (highest backward score 0.17, needed 0.25). [[redloc|REDLOC]] in [[harvest|HARVEST]] (2.050 times), REDLOC with [[delock|DELOCK]] (1.523), [[clean|CLEAN]]'s loop (4.00 and 7.81) and the samples inside [[belt|⊕BELT]] were found without a hint.
- **Weaker:** ⊕RATE and ⊕BELT 12 share a sample one semitone apart (0.89, backward 0.40). ⊕BELT 12 and ⊕BROTHER 16 share one at 1.076 times (0.73, backward 0.35). Each had 2 hits where 3 were asked, and was confirmed only by a later look.
- **Controls:** all 21 usable ones were found, also at a quarter of the other sound's loudness. Six more were void, because the stretch chosen was silent.
- **Second check:** `lead_rate.py`, written apart, takes 40 pieces of 0.5 seconds from the first 195 seconds of ⊕RATE and lays them over ⊕BROTHER 16. At 1.132 times, 36 of 40 fit (likeness over 0.5; middle 0.69). At eight other factors, among them 1.128 and 1.136, none fits, nor backward, nor in ⊕BROTHER 1, 15 and 17.
- **Failed checks:** ⊕BROTHER 32 in ⊕BELT, known from [[test-log-soundtracks#do-belt-and-brother-use-the-same-samples-at-different-speeds|another test]], was missed, even after a repair. ⊕RATE failed three marks of the line test, because its loops slip by about a hundredth of a second each second. REDLOC and DELOCK did not meet one criterion by one piece.
- **Changed on the way:** the ranking of leads, the speeds near normal, three controls, and the free wave test that decides ⊕RATE. All are dated in `CHECKS.txt`.
- **Could not see:** speeds beyond 20 times, single sounds in videos over 20 minutes, copies with only the pitch or only the tempo changed. JALVINSACH was searched, but not laid over the others.
- **Raw results:** `CHECKS.txt`, `controls.txt`, `hits.txt`, `hits_group.txt`, `second.txt`, `hits.tsv`, `hits_group.tsv` and `all_*.txt.gz` in `analysis/speed-matches/`

### Which soundtracks play a passage again, and is FOND's passage in any of them?

Some soundtracks play the same stretch of sound more than once. This test found the clear cases and measured them, and it did not find FOND's repeated passage in any other soundtrack.

- **Date:** December 23, 2026. **Status:** Run once, step by step. The full script has not been run from start to finish.
- **Inputs:** 180 soundtracks of 20 seconds or more, 236.9 hours. FOND's passage was compared as a wave with 164 of them, and with 396 of the 401 shorter ones.
- **Method:** the criteria were written first. Each piece of 8.2 or 41 seconds is compared as a wave with everything after it. Two neighboring pieces must return at one distance, at 1.5 times the best score of pieces played backward. FOND's passage is then compared as a wave at normal speed and six fixed speeds and their inverses, and by loudness and pitch from 1/8 to 8 times.
- **Run:** `bash analysis/loops/run.sh WORK PYTHON TORCHPYTHON`; the script's comments say what WORK must hold
- **Comparisons:** a loop, a chord with a beat and plain noise made by this project; HARVEST's known plays; FOND played at each speed; REDLOC in HARVEST; DELOCK overloaded by this project.
- **Result, loops:** a passage returns in 96 soundtracks and in 84 none does. PORT repeats 715.354 seconds, HOLDOUT 705.098, LOCUS 2 660.133 and SLIM 0 1.9. JALVINSACH starts about an hour of sound three times. The distances in PORT (4 of 4) and HOLDOUT (15 of 16) are whole numbers of samples at 44,100 a second.
- **Result, FOND:** no match. The highest score as a wave is 0.066, against 0.064 for pieces played backward.
- **Second check:** `length.py` measures the main loops again from the original files at full rate: likeness 0.98 in PORT, 0.99 in HOLDOUT, 0.50 in JALVINSACH.
- **Third check:** `lead_loops.py`, written apart from the others, cuts out pieces of 20 seconds and lays them on the same soundtrack one distance later. In PORT, HOLDOUT and GOLDEN they agree there at 0.97 to 1.00, and at most at 0.29 in another place.
- **Failed checks:** the search by loudness is weak at 4.41 and 70.56 times. 86 of HARVEST's 630 known plays were not listed.
- **Changed on the way:** a second mark for tonal sounds, two repairs to the length program, and a search at 8 to 32 times slower, which also found nothing.
- **Could not see:** soundtracks not held, sound above 3,800 Hz, a passage under louder sound, and other speeds as a wave.
- **Raw results:** `CHECKS.txt`, `returns.txt`, `segments.txt`, `layout.txt`, `lengths.txt`, `delays-holdout.txt`, `ratios.txt` and `step3.txt` in `analysis/loops/`

<details class="data" markdown="1"><summary>All clear loops, with their lengths</summary>

| Soundtrack | Length or distance | Samples | Turns, cuts | Likeness |
|---|---|---|---|---|
| FOND, left | 258.1957930 s | 11,386,434.473 ± 0.002; not whole at any rate tested | 6.45; begins with the file, cut at the end | 0.994 |
| PORT | 715.3536508 s | 31,547,095.9994, whole | Starts at 0:00, 11:55, 22:52, 34:48, 52:28, 1:04:23. The second is cut after 656.9056 s (28,969,538.0003), the last by the end. Two excerpts come between the fourth and fifth, from about 46:43 | 0.98 |
| HOLDOUT, RESET STRANGE YD | 705.0979820 s, and 15 other distances of 907 to 4,312 s | 31,094,821.0002; 15 of 16 distances whole | About 3.3 turns, 8:11 to 47:31; again from 1:03:54 to the end of the sound. 95% and 92% of pieces return | 0.99 |
| JALVINSACH | 3,609.5226 s, then 3,654.7447 s | 159,179,948.370 and 161,174,242.122; not whole | Three starts; the third [[test-log-soundtracks#what-lies-under-jalvinsachs-grinding-noise|stops at 2:15:40]], before the end; not shown to be gapless | 0.50 |
| GOLDEN | 6,361.3612 s and 4,273.5296 s | not whole | 2:01:14–2:56:40 and 0:49:50–1:30:47 are heard again; 81–84% returns. Also a loop of about 15.50 s | 0.999, 1.000 |
| LOCUS 2 | 660.133333 s | 29,111,879.985; whole at several rates | Three runs: 0:02–1:07, 1:18–2:01, 2:11–2:55 | 0.85–0.89 |
| LOCUS 2 | 187.955557 s | 8,288,840.07 | About 16, 2:58–3:48 | 0.85–0.89 |
| SLIM 0 and 2, left | 1.9000000 s, inside 121.6 s | 83,790.0000; whole at several rates | About 379 | 0.998 |
| SLIM 1 and 3, left | 3.8000000 s, also 30.4 s | 167,579.9996 | Passes only the added mark (see "What failed") | |
| RATE, left | 17.6048485 s | 776,373.819; not whole | About 10, 0:25–3:04 | 0.95 |
| BELT 14 and 15 | 4.5452529 s | 200,445.652; not whole | Other BELTs: 0.490979, 3.3063, 33.0651, 121.8398 s and more | |
| DUAL | 1.1935553 s; 544.08 and 970.29 s | not whole | Built from repeated pieces; 63% returns | |
| BERING | 177.991 s, then 178.058 s | not whole | Three turns | 0.994 (first to third) |
| CLEAN, left | 0.49088, 4.91037, 11.8, 30.68 s | – | The known loop at falling speeds | |
| HARVEST | 4.2259720 s | 186,365.364 | A short loop, 6:44:41–6:48, besides the known recordings | |

</details>

::image analysis/loops/loops.png | Place in the passage against time in the video. Each rising line is one playing: gray the first, blue the same sound again. From the top: FOND's left channel, PORT, the first three hours of LOCUS 2, and JALVINSACH. Short marks away from the lines in PORT are a stretch of about 33 seconds that also returns inside the passage

### Do other soundtracks spell a text, as HOLDOUT does?
No other such soundtrack was found. HOLDOUT and RESET STRANGE YD remain the only soundtracks known to be a row of a few dozen noises whose order is a text.

**Question:** [[holdout|HOLDOUT]] spells the poem with 34 kinds of noise, one for each character. Which other soundtracks are built from a small set of repeated pieces, and does the order of the pieces spell a text?

- **Date:** December 24, 2026. **Status:** run once, step by step. No second program has checked it.
- **Inputs:** 581 soundtrack files, 557 of them with enough sound to measure; the samples of [[belt|⊕BELT]] and [[sn-brother|⊕BROTHER]]; the 6,563 clips of [[depth|DEPTH]] with sound.
- **Method:** up to 48 short stretches of each channel are laid as waves on the whole soundtrack, forward and, as a control, backward. A text needs pieces that return often in changing company. A second program looks for a steady beat. About 30 of the candidate channels were cut into pieces, and the pieces grouped by likeness.
- **Run:** `bash analysis/spelled-sounds/run.sh WORK PYTHON TORCHPYTHON DEPTHWORK`. The list of steps was written afterward and has not been run from start to finish.
- **Known cases:** HOLDOUT is found with 34 kinds and pieces of 1.000139 seconds, without being told either. RESET STRANGE YD, N_ BRILL and DEPTH are found too.
- **Controls:** the poem, spelled by this project in noises of 1 second, of 0.2 seconds and of unequal length, and stored as an MP3, is found. Under noise of its own loudness it is found at two of three settings. Plain noise and [[love|LOVE]] give nothing.
- **Result:** no new text. [[port|PORT]] has no repeated pieces inside its passage of 715 seconds. [[dual|DUAL]]'s machine noise is one loop of 1.1936 seconds, which is 5,968 of its [[test-log-files#which-soundtracks-play-values-at-a-steady-rate|5,000 values a second]]. SLIM's left channel is a loop. ⊕BROTHER 15 and 45 repeat in bars. The other ⊕BROTHER and ⊕BELT soundtracks use 40 to 305 kinds of sound a side, mostly in short repeated patterns.
- **Result, DEPTH:** neighboring clips are no more alike than chance (−1.5 spreads). English written by this project with 100 numbers used about equally often stands at 63.5. Such a code in the order of the clips is excluded for the clips held. Of 3,280 other distances the best, 1,499 clips, has a probability of 0.004, where 0.001 was asked, and a further check did not support it.
- **Failed checks:** the first program for the beat missed HOLDOUT and was rebuilt. A measure of "free pieces" failed on N_ BRILL and was not used for sounds with pauses.
- **Could not see:** pieces under 0.025 seconds, sound below 60 or above 3,000 Hz, pieces under much louder sound, returns more than 2 hours apart, a text in a small part of a long soundtrack, and a message in the pitch of ⊕BELT's samples.
- **Raw results:** `CHECKS.txt`, `recur.tsv`, `recur2.tsv`, `beat.tsv`, `pieces.txt`, `order.txt`, `newing.txt` and the `depth_*.txt` files in `analysis/spelled-sounds/`

### Do other soundtracks hide something under the hiss, as BRINE does?

BRINE hides a recording under a hiss that is the same on both sides, so subtracting one side from the other uncovers it. This test did that to 197 soundtracks. Only six BRINE soundtracks hide anything.

**Question:** does taking one side from the other uncover a hidden sound anywhere else?

- **Date:** December 23, 2026. **Status:** Run once. The part after the scan was run from start to finish, apart from two small scripts added later.
- **Inputs:** all 197 different two-sided soundtracks held, 95.6 hours, of which 21.6 have sound. List: `analysis/side-difference/list.tsv`.
- **Method:** in every 5 and 30 seconds, and at each pitch, find the mix of left and right that cancels most. Look for moments of 0.35 seconds or more when what is left rises at least 6 dB more than either side does, and more than compression noise reaches in soundtracks whose sides are the same. Fit again in three windows around each. Known cases: the six [[brine|BRINE]] videos with [[depth|DEPTH]]'s recording.
- **Run:** `bash analysis/side-difference/run.sh WORK PYTHON`, about an hour
- **Result:** only those six. The nine other different BRINE soundtracks give nothing. In [[stabilitory-newing|Stabilitory Newing]], [[gen|GEN]] and [[brill-49999|BRILL 49999]] it only makes some sounds clearer that can be heard anyway.
- **BRINE 0's best copy:** in Tomas F's WAV the hiss is 1.6817 times louder on the left in 166 of 180 seconds. `exact.py` subtracts it, and the recording stands 62 to 64 dB above the rest, at 33.85 to 35.40, 105.20 to 106.75 and 134.65 to 137.25 s. `lead_check.py` compares it with the YouTube copy held here, where the same place stands about 23 dB clear. Correction, December 24, 2026: the WAV has [[test-log-soundtracks#do-brines-mp4-copies-change-the-order-of-depths-pieces-or-the-pauses|the same sound as YouTube's MP4 copy]]. The silence after subtraction is made by that format, so 62 to 64 dB does not measure how clean the recording is.
- **Undecided:** a swell of noise in [[neo|NEO]] at 3:42.
- **Failed checks:** the first two ways of setting the level did not work, and the criteria were changed knowing that BRINE had to pass. A test for "sounds like a voice" also passed a machine noise, so it was not used.
- **Could not see:** anything in soundtracks with one channel or unrelated sides, such as [[lock|LOCK]] and [[brother|BROTHER]], a sound much fainter than BRINE's, or one under a third of a second.
- **Raw results:** `CHECKS.txt`, `leads.tsv`, `refit.tsv` and the `.txt` files in `analysis/side-difference/`

### Does one playing of a passage hold a sound that the other lacks?
Nothing was found. In GOLDEN, SLIM and ROOT a spoken character at the loudness of the sound would have been seen; in the others the test is weaker or proves nothing.

**Question:** mnat subtracted [[fond|FOND]] 0's right side from [[max-tend|MAX TEND]], which holds the same recording, and nine spoken characters came free. Does the same step uncover anything in other passages that are played twice?

- **Date:** December 25, 2026. **Status:** run once; three faults in the list of pairs were mended and those pairs run again.
- **Inputs:** 21 pairs of playings, besides the known one: within FOND 0 (left), HOLDOUT, PORT (both sides), GOLDEN, JALVINSACH, LOCUS 2, SLIM 0 and 1 (left), RATE, BELT 1 and 16, and DUAL 0; and HOLDOUT with RESET STRANGE YD, SLIM 3 with HARVEST, and ROOT with LOCUS 12. Distances are those of [[test-log-soundtracks#which-soundtracks-play-a-passage-again-and-is-fonds-passage-in-any-of-them|the test of loops]].
- **Method:** the criteria were written first. Pieces of 10 seconds are lined up. For each pitch one factor is fitted, on the two thirds of the moments that differ least, and one playing is subtracted from the other. An event is 0.2 seconds or more in which the rest, from 300 to 3,400 Hz, stands 8 dB over its usual level.
- **Run:** in the project folder: `minus.py OUTDIR`, then `golden.py`, `dual_events.py` and `dual_look.py`, each with `OUTDIR`, in `analysis/mnat-round9/`
- **Result:** no sound was laid on one playing only.
- **Events that were explained:** in HOLDOUT seven, all within 10 seconds of the joints that come about every 239 seconds. In GOLDEN six: at 58:41 and 2:09:55 they vanish when the sound is divided into pieces at other moments, and at 2:56:42 the repeated passage ends. In DUAL 329: both playings are about equally loud there, and what is left has the pitches of DUAL's own noise, so the same noise is laid at other moments. One in BELT 16 is 16 dB under louder music, and one in RATE lies in the first second of the passage.
- **Not followed up:** three events in BELT 1, of which only 3 of 10 pieces could be compared.
- **Control:** MAX TEND minus FOND 0 gives nine events from 0:01 to 0:20 and none in the 26 minutes after.
- **Smallest thing:** a spoken character laid on one playing by this project was seen in at least 18 of 20 places at 10 dB under the sound in ROOT, SLIM 0 and GOLDEN (4,274 seconds), and at equal loudness in SLIM 1 and GOLDEN (6,361 seconds). In SLIM 3 with HARVEST it was 17, in FOND 16, in HOLDOUT 8, in PORT 6 or 7. These characters were laid on the saved sound and did not pass through compression.
- **Failed checks:** the first three forms of the program did not find the known case and were changed on that case alone. "18 of 20" was not reached at any loudness in FOND, HOLDOUT, PORT, RATE, BELT, DUAL and JALVINSACH.
- **Could not see:** a sound laid on before the passage was copied, which stands in both playings. In LOCUS 2 no piece could be compared, in JALVINSACH 6 of 350, in PORT about half.
- **Raw results:** `CHECKS.txt`, `minus.txt`, `minus2.txt`, `golden.txt`, `dual_events.txt` and `dual_look.txt` in `analysis/mnat-round9/`

### Which soundtracks were once MP3s?

Saving a sound as an MP3 leaves traces even after it is converted again. This test looked for them in 537 soundtracks. At least 25 were MP3s before they were uploaded; for most the traces are too weak to tell.

- **Date:** December 23, 2026. **Status:** Run once, step by step. The full script has not been run from start to finish. Six soundtracks were checked with a different method.
- **Inputs:** all 537 different soundtracks held, from every channel and Twitter. Comparisons: three public-domain tunes, a computer voice and a recorded test voice, none ever an MP3.
- **Method:** the criteria were written first. Look for MP3's 576-sample blocks at every starting place, at 44.1 and 48 kHz, left, right and both. Set the mark for each format from comparison sounds that were never MP3s: Vorbis 6, AAC 10.3, Opus 7.1.
- **Run:** `bash analysis/mp3-survey/run.sh WORK PYTHON`, about two hours
- **Result:** 20 yes, 6 once only, 13 no, 498 cannot tell. The yes answers run from season 15 (August 2015) to [[form|FORM]] (December 2019).
- **Grouping:** too few to say. 21 names are yes and 3 are no, and the rule needed 5 of each. Five of six third-channel names were MP3s, but that was noticed afterward.
- **Extra test:** averaging 12 stretches of each long sound, added after seeing [[gen|GEN]]. [[port|PORT]], [[run|RUN]], [[coef|COEF]], GEN and FORM 2 pass.
- **Second check:** `lead_check.py` encodes 10 seconds as an MP3 again from each of 576 starting samples, and looks for one that loses less than the rest. One stands out in REDLOC, LONE, HARVEST and HOLDOUT, by 19 to 29 times the usual spread. In [[rate|RATE]], a "no", the best is 3 times. [[retio|RETIO]], a "yes", also gives only 3, so this method did not confirm it.
- **Failed checks:** two [[locus|LOCUS]] soundtracks and [[clean|CLEAN]] 1 passed once, but at a different place each time, so they are not counted. LOCUS 6 passed the extra test, but few of its stretches agree. [[fond|FOND]] passes with three equal places, which could not be explained. The planned check on the voice clips as a set was not run.
- **Could not see:** MP3s of 192 kbit/s or more, most clips under 8 seconds, Twitter's sound, and anything with little treble.
- **Raw results:** `CHECKS.txt`, `table.txt`, `table.tsv` and `whole.tsv` in `analysis/mp3-survey/`

### Do any of the unexplained soundtracks hold played notes?
Not decided. The method failed its test on known music, so no unexplained soundtrack was measured. It recognized 30 of 40 made pieces of music, where 32 were required, and one of five known pieces in the videos, where three were required. It took none of 157 other sounds for music.

**Question:** do the pitches of an [[soundtracks#unidentified-sounds|unexplained soundtrack]] lie on the 12 even steps of the musical scale, and do they come and go as played notes do? A change of speed moves all notes alike, so the steps survive it.

- **Date:** December 26, 2026. **Status:** the test on known sounds was run once, with the criteria and settings written down before it. It stopped once at an empty made sound and was continued after a repair; no sound was measured twice.
- **Inputs:** for building the method: [[delock|DELOCK]], [[redloc|REDLOC]], [[retio|RETIO]], BRINE 347862, [[holdout|HOLDOUT]], [[golden|GOLDEN]], [[hull|HULL]], BROAD 0 and made sounds. For the test: 160 further made sounds and 42 sounds of the videos, listed in `inputs.tsv`. The sounds of all 30 unexplained entries are held (`unexplained-held.tsv`) and were left unmeasured, except [[node|NODE]]'s melody, whose scale was already known.
- **Method:** steady tones are found with windows of 45, 60 and 80 cycles, and the 40 pitches to which they return most clearly are kept. Rows of multiples of one tone, as computer files give, are removed. L states how much better 12 steps to the octave explain the pitches than no steps do, on a logarithmic scale. Pairs of pitches an octave, a fifth or a fourth apart are added with a small weight.
- **Chance:** every pitch is moved at random 20,000 times. Overtones are moved together with their note, because they are not separate notes.
- **Criterion for played notes:** a chance of at most 0.001, or 0.0003 for a third of a sound; L of at least 3 and no smaller than for 8 to 16 other steps; at least four steps in use; the same tuning in both halves within a quarter of a semitone; and pitches that sound for at most half of the time.
- **Weaknesses removed while building:** a simple measure of the steps had accepted BRINE and HOLDOUT, which are data, and a stricter one had missed DELOCK. The final settings accept DELOCK (chance 0.00045), REDLOC (0.0003) and RETIO (0.00005), and refuse BRINE, HOLDOUT, GOLDEN, HULL and BROAD (0.048 or more).
- **Run:** `bash analysis/played-notes/run.sh WORK PYTHON SOUNDFONT TALK`, about an hour with two processes. The file was written afterward and has not been run from start to finish.

| Known sounds | Recognized as played notes | Required |
| --- | --- | --- |
| Made music, slowed 0.7 to 32 times, overloaded, with noise or as MP3 | **30 of 40** | at least 32 |
| Known music in videos not used for building | **1 of 5:** [[loyal|LOYAL]] | at least 3 |
| Made sounds without a scale of 12 steps: files, text, talk, hum, noise, glides, tones at free pitches, music in 10 and 14 steps | 0 of 120 | 0 |
| Sounds of the videos that are files, text or the voice | 0 of 37 | 0 |

- **Result, known music:** LOYAL is recognized whole and in each third (L 29.2, chance 0.00005). [[love|LOVE]] has L 5.4 and a chance of 0.019, and NODE's melody 25.8 and 0.00195. [[rate|⊕RATE]] and ⊕BROTHER 16 show no steps (0.096 or more), although their samples are played at steps of the scale.
- **Reason for the failure, found afterward:** seven of the ten missed made pieces, and NODE's melody, fit 12 steps with L from 19 to 26, where no whole sound without such a scale exceeds 13.2. They are refused by the calculation of chance. In clear music with chords it takes notes that sound together for overtones, so that too few separate notes remain. No criterion was changed.
- **Limit of the control:** 101 of the 157 other sounds have enough separate pitches to be compared with the steps. The rest were refused at once.
- **Failed checks:** the first two rows of the table.
- **Could not see:** nothing is known from this test about any unexplained sound. The method would also miss drums, singing, gliding notes, other scales, fewer than six returning pitches and music under a louder sound.
- **Raw results:** `CHECKS.txt`, `gate-made.tsv`, `gate-real.tsv`, `building-real.tsv` and `building-compare.txt` in `analysis/played-notes/`

::image analysis/played-notes/gate.png | The known sounds of the test, each measured whole. Music lies far to the right, where 12 steps fit well, but part of it stays below the dashed line because its chance was calculated too high

## The handshake

### The handshake's five tones

The handshake is a short burst of tones found in many videos. This test measured its five main tones. Each is 1.627 times the pitch of the one below, to within 0.21%, so they form one even series.

**Question:** what tones make up the [[handshake|handshake]], and are they evenly spaced?

- **Date:** December 23, 2026. **Status:** Repeatable. It was run again, but the first output was not saved.
- **Inputs:** `♐DDR_DONE.mp4` from list `twitter-clips`, and ZUFCHO.
- **Method:** fit each steady tone, then fit all five to one ratio.
- **Run:** `python3 -I analysis/signals/hs_ladder.py OUT.png "♐DDR_DONE.mp4|0|0.2" "ZUFCHO.webm|1|2.78"`
- **Result:** 70.1, 114.0, 186.1, 302.3 and 491.6 Hz. Each is 1.627 times the one below, within 0.21%.
- **Could not see:** what made them.
- **Raw results:** `ladder.txt`, saved again

::evidence analysis/signals/hs_ladder.py | the test

### Copies of the handshake

This first search compared the two halves of the handshake with other videos. ZUFCHO holds both. [[test-log-soundtracks#every-copy-of-the-handshake-and-which-part-it-holds|A wider search]] has replaced it.

**Question:** which videos hold a copy of either half?

- **Date:** December 23, 2026. **Status:** Repeated in part. DDR DONE, ZUFCHO, SQEN and RESQEN gave the same answer.
- **Inputs:** the files in list `standard-signals`.
- **Method:** compare each half of DDR DONE's clean copy with every moment, at normal speed, 100 to 1,900 Hz. A score of 1 is identical.
- **Run:** `: > none.tsv`, then `python3 -I analysis/signals/hs_all.py "♐DDR_DONE.mp4" 0.5 none.tsv FILE...`
- **Result:** both halves in ZUFCHO at 0.96 and 0.97. SQEN and RESQEN have none (0.41 at most). The rest are on the [[handshake|handshake page]].
- **Could not see:** copies at another speed.
- **Raw results:** `hs_all.txt` and `hs_all_series.txt` in `analysis/signals/`

::evidence analysis/signals/hs_all.py | the test

### Handshake, SQEN and HARVEST, second round

This entry gathers five smaller tests on the handshake, SQEN and HARVEST. The handshake has about ten tones and matches no symbol, RESQEN is SQEN put through a filter, SQEN is not the song that had been suggested, and HARVEST repeats itself.

One script holds every command: `zsh analysis/signals/part2/run.sh WORKDIR`, run in the project folder. It needs about 1 GB of space. It has not been run from start to finish.

**Inputs:** the lists in the table below, saved in `analysis/inputs/`, and the 29 tracks in `analysis/signals/part2/songs.tsv`.

| Question | Inputs | What was compared | Result | Status |
| --- | --- | --- | --- | --- |
| What is under the [[handshake|handshake]]'s distortion? | list `handshake-picture`, 3 files | four copies, 29 widths, 5,144 characters | Ten tones. Three other copies agree at 0.95. The fourth did not line up. No symbol fits | The copy check was repeated, identical. The rest is repeatable |
| How was [[sqen|RESQEN]] made? | list `sqen-pair`, 3 files | a filter learned on the first half, tested on the second | 0.91, against 0.13 with the sound shifted by 3 seconds | Repeated. Identical |
| Is SQEN "The Most Beautiful Day"? | `songs.tsv`, 29 tracks | 3.8 billion placements, speeds 1/8 to 8 | No. 0.25 to 0.27, other tracks 0.23 to 0.34, the real pair 0.62 | Repeatable |
| Does [[harvest|HARVEST]] repeat itself? | list `harvest-passage`, 9 files | one second in every 30 against the whole file | 273 of 1,129 samples come back. The passage is in none of 8 other videos | Repeatable |
| Where else is the handshake? | list `handshake-more`, 96 files | about 150 hours with sound | None in LOCUS, NEO or ROOT. BREADTH is silent. MOTH has only the opening, slowed | Repeatable |

**Could not see:** other speeds in most files, reversed copies, and the AZO and FORM videos.

**Raw results:** `analysis/signals/part2/`

### Every copy of the handshake, and which part it holds

This test searched all soundtracks for the handshake, whole or in part. It is in 13 videos and series, and nearly all are copies of one recording. Some hold only a piece of it. A fourteenth, JALVINSACH, was [[test-log-soundtracks#what-lies-under-jalvinsachs-grinding-noise|found later]], slowed 51.4 times.

**Question:** which soundtracks hold any part of the [[handshake|handshake]], and is any copy slowed, cut, bent or backward? This replaces the two earlier rounds below.

- **Date:** December 23, 2026. **Status:** Run once. The line-up (`spans.py`) was run three times while its edges were being fixed.
- **Inputs:** one file for each different sound in `analysis/sound-files/items.tsv` over 0.6 s, and DEPTH's two joined files: 386 names, 233 hours, silent ones included.
- **Method:** the template is ZUFCHO's right side, 2.81 to 3.79 s. Search: first part, second part and the end of the first part, at 4 kHz, 100 to 1,900 Hz, forward and backward. Line-up: known copies placed to one sample, then compared in 40 ms windows, 60 to 3,500 Hz. Shape: pictures of the sound, with length and pitch free to change separately. No criteria were written beforehand.
- **Run:** in `analysis/handshake-page/`: `search.py 0 2` and `search.py 1 2` (about an hour), then `spans.py`, `shape.py`, `phone.py` and `draw.py`
- **Comparisons:** luck for the line-up is the best match in 60 unrelated sounds (0.22 hours). For shape it is 30 random places.
- **Result:** 13 videos and series. Eight besides ZUFCHO have a piece at 0.98 or more. The best unrelated score in the long search is 0.44. HARVEST is cut at 0.41 s, RAPID and FOLD within about 0.02 s of that, DUAL at 0.50 s. MOTH plays at 0.919 speed. DDR DONE's end scores 0.80 when bent (luck 0.52 at most). UPRIGHT scores 0.54 (luck 0.66). No backward copy. None of 32 telephone, modem, fax and teletype tone pairs has the ratio 1.627; the nearest is V.23 at 1.615.
- **Second check:** `lead_check.py` slides two quarter-second pieces along all 100 of DEPTH's sounds. Sound 37 scores 0.97 for the first piece and sound 36 scores 0.99 for the second. The next best sounds score 0.30 and 0.31, and backward pieces 0.65 at most.
- **Could not see:** slowed or bent copies outside the few places tried, pieces much under a quarter of a second, copies under loud noise, and the lost BRILL videos.
- **Later check, December 25, 2026:** 60 other stretches give a higher chance, 0.32 for the whole sound and up to 0.68 for a quarter of a second. FOLD's end fits almost as well backward (`check.txt`).
- **Raw results:** `search.tsv`, `spans.txt`, `spans.npz`, `shape.txt`, `phone.txt` and `lead_check.txt` in `analysis/handshake-page/`

### Were RUN's handshake, DDR DONE's and Twitter's voice clips made from YouTube copies?

Three later uploads reuse older sounds. This test asked whether each was made from YouTube's copy or from the creator's own file. RUN's handshake came from YouTube's copy of ZUFCHO. The other two could not be decided.

**Question:** each of these reuses an older sound. Did the maker have the creator's own file, or a copy that YouTube had compressed?

- **Date:** December 23, 2026. **Status:** Run once. `run.sh` holds every command and has not been run from start to finish.
- **Inputs:** the [[handshake|handshake]] in [[run|RUN]], [[ddr-done|DDR DONE]], [[zufcho|ZUFCHO]] (WebM), [[harvest|HARVEST]], [[dual|DUAL]] and one [[cab|CAB]] clip. The clips of all 36 characters from EL, RIA, LEE, NIL and POINT on Twitter, and from the original series and [[brill|BRILL]] on YouTube.
- **Method:** the criteria were written first. YouTube's compression rounds a sound to steps that are stated in its file. A sound made from that file lies on the steps (score 1), and any other spreads evenly between them (0). A second test asks whose compression errors a sound shares: 1 means ZUFCHO's, 0 another copy's.
- **Run:** `bash analysis/reuse-source/run.sh PYTHON WORK`, about 20 minutes
- **Result, RUN:** made from ZUFCHO's WebM version. Its two halves score 0.29 and 0.19 on the steps. A copy made from that file by this project, and damaged as much, gives 0.34, and 0.09 to 0.18. Nothing that was not made from it passes 0.12. The share of errors is 0.87 to 0.98.
- **Failed mark:** by the first mark, set against an undamaged copy (0.83), RUN was "can't tell". The damaged copies and the second test were added after that, with their criteria written before they were run.
- **Second check:** `lead_check.py`, written separately, puts RUN 0.94 of the way from HARVEST's copy to ZUFCHO's, and DUAL at 0.57.
- **Result, DDR DONE:** cannot tell. It has been changed too much.
- **Result, voice clips:** cannot tell. They were not made from BRILL's clips or from the smaller of the two versions of the original series. For the larger version a control failed.
- **Could not see:** RUN's maker, or a public copy of ZUFCHO that is not held here.
- **Raw results:** `CHECKS.txt` and the other `.txt` files in `analysis/reuse-source/`

## HARVEST

### Do MOTH's sloping lines come from one setting of a phaser?
Yes, very likely. The lines of MOTH's second stretch are those of a phaser with 24 stages and feedback, as mnat proposed. One setting for the whole stretch gives the two highest lines at eight moments within 1.5%. At 361.8 seconds the course of the lines turns back, while the noise itself does not run backward.

**Question:** this project had found the phaser likely, but could not tell 24 stages from 8 to 12. Does one setting explain all the lines, and why do they turn?

A phaser sends a sound through a row of stages, each of which delays every pitch by a different part of a wave, and adds the result to the original. With feedback, a part of the result is sent through the row again. The pitches that arrive back in step grow louder, which gives narrow bright lines. A slow wave moves them up and down.

- **Date:** December 25, 2026. **Status:** run once, in several steps. The marks for each step were written before it. The model with feedback was thought of after the bright lines had been read.
- **Inputs:** [[moth|MOTH]] 0 (WebM), the 679 seconds from 1:55:00, two channels
- **Run:** `moth_loop.py`, `moth_loop2.py`, `moth_top.py`, `moth_mirror.py` and `moth_mirror_plant.py` in `analysis/mnat-round14/`; the steps before them are `moth_turn.py`, `moth_turn2.py`, `moth_turn3.py`, `moth_half.py`, `moth_texture.py`, `moth_rate.py`, `moth_stages.py` and `moth_lines.py`
- **Method:** 24 stages, whose feedback comes back one sample (1/44,100 second) late, put a line wherever the phase turned in the loop is a whole number of turns. One number sets all lines of a moment. Its course over time was compared with the slow wave of the program Audacity, as remembered; its source was not consulted.
- **Result, number of stages:** of 312 models (2 to 40 stages, 0 to 3 samples late, both signs of the feedback) this one agrees best with the spectrum, with a likeness of 0.569. Without the delay it is 0.560, with 22 stages 0.512. Three planted phasers of 10, 12 and 24 stages were each read correctly.
- **Result, course:** 0.997 rounds in 1,000 seconds, beginning at the highest point, with a depth of 97 on a scale to 255. The middle error is 0.6% in each half.
- **Result, prediction:** this course, taken unchanged, gives the two highest lines at eight moments. All 16 were heard within 2%, the worst at 1.4%. Without the delay 9 are missed, with two samples 14. At 362 seconds the lines are calculated at 4,115 and 390 Hz and heard at 4,067 and 388.
- **Result, turn:** a wave of this speed would turn at 500 seconds by itself. The lines turn at 361.83 seconds, in a sharp corner, and retrace their course.
- **Result, the sound at the turn:** the noise after the turn is not the earlier noise played backward. The likeness is at most 0.06. In a control, the first half followed by itself reversed, it was 0.92 to 0.97.
- **Failed checks:** the first model, a slow wave that turns by itself, was fitted wrongly, because moments near the turn had been left out. A comparison by the mean height of the lines put 24 stages in 51st place, because models with one or two lines win it. In the comparison that replaced it, 24 stages were best or nearly best at 13 of 37 moments, where 25 were asked. At a third of the moments the single number was read wrongly.
- **Could not see:** why the course turns at 361.8 seconds, what the noise was before the effect ([[test-log-soundtracks#what-was-moths-noise-before-the-phaser|tested later on the same day]]: very likely plain noise), and whether the program was Audacity. As remembered, its phaser moves the two channels against each other; here they move together.
- **Raw results:** `CHECKS.txt` and the `.txt` files of the same names

::image analysis/mnat-round14/moth-course.png | Top: the pitches that are louder than their surroundings. Bottom: the 14 highest lines calculated from one setting of the phaser, laid over them

### What was MOTH's noise before the phaser?
Very likely plain noise, and what it was exactly cannot be recovered. The wave was cut off at its limit after the phaser, and at most about 1.5% of the source (in strength) survived that. Noise of one kind, sent through the same chain, gives a wave like MOTH's by all four marks. A recording of speech, music, a computer file or text, played straight into the phaser, does not.

**Question:** the setting of the phaser in [[moth|MOTH]]'s second stretch of sound is known. Can the effect be reversed, and was the sound before it noise, a recording, or data?

- **Date:** December 25, 2026. **Status:** run once, in steps. The marks for each step were written before it. Several steps were added after earlier results.
- **Inputs:** [[moth|MOTH]] 0 (WebM), the 678 seconds from 1:55:00.5, two channels; as controls two public speeches, the music of [[delock|DELOCK]], [[redloc|REDLOC]], [[retio|RETIO]] and [[love|LOVE]], a program file and program texts; for the phaser elsewhere also [[harvest|HARVEST]], [[fend|FEND]], [[broad|BROAD]], [[recover|RECOVER]], [[wingset|WINGSET]] and [[limit|LIMIT]]
- **Run:** `step1.py` to `step7` in `analysis/moth-unphased/`, in the order of `commands.txt`
- **Method:** a phaser of 24 stages was written with the known course, together with its exact inverse. Sounds of known kind were sent through the phaser, the limit and a sound coder, and compared with MOTH before and after the reversal.
- **Result, the inverse:** without the limit it returns the source completely (likeness 1.00). MOTH's wave, however, stands at one of its two limits for about 96% of the time. After the limit the likeness of the reversed sound with a known source is 0.12 below 500 Hz and 0.04 to 0.05 above. A search for the most likely source, with everything else known, reaches 0.07 to 0.22.
- **Result, the lines:** the reversal lowers them from 8.4 to 2.3 decibels (left) and from 8.3 to 2.5 (right), on stretches not used for the fit. In noise sent through the same chain they fall from 8.4 to 2.9.
- **Result, the source:** noise that is level up to about 23 Hz and falls by 6 decibels an octave above, with feedback of 0.99, meets all four marks on stretches not used for the fit. The strength of the pitches from 1.25 Hz to 16 kHz agrees within 0.7 decibels (middle difference). A corner of 35 Hz meets them too. White and pink noise, speech, music, a program file read as 8-bit, A-law or 16-bit, and text each miss at least three of the four, at every loudness from −20 to 40 decibels.
- **Result, data played slowly:** values held at 150 or 300 a second have the same color and also meet the four marks. Their changes from one limit to the other keep a clock, with a height of 76 to 370. MOTH shows 8.2 and 8.1, six runs of noise 8.0 to 8.3.
- **Result, the turn at 361.83 seconds:** the source is not mirrored there. In three controls with a mirrored source the likeness was 0.13 to 0.14, in MOTH 0.015 and 0.017, as in plain noise. The sound before and after the turn does not differ in eight measures.
- **Failed checks:** noises of an even slope did not fit, and the first way of finding the color ran away. After the reversal, speech, pink noise and the file read as 8-bit or A-law were not recognized; music, white noise, the 16-bit file and text were. Two tools of this project, for tables and for steady rates, reported the sound coder's own blocks, in noise as well. The test for a join at the turn found 2 of 12 made joins. The test for phasers in other sounds failed in both versions, since it did not recognize MOTH.
- **Left over:** after the reversal MOTH is slightly less peaked than the noise controls (9.0 to 9.2, noise 9.5 at least), and its loudness changes slightly less. The cause was not found.
- **Could not see:** a faint sound under the noise; a natural recording of noise with the same color; data with smoothed steps or without a steady rate; whether two pieces were joined at the turn; whether HARVEST, FEND, BROAD, RECOVER, WINGSET or LIMIT went through a phaser. As this project remembers it, Audacity's "Brownian" noise has its corner at 22.9 Hz. The source of the program was not consulted.
- **Raw results:** `CHECKS.txt` and the `.txt` files of the same names

::image analysis/moth-unphased/reversed.png | Top and middle: MOTH and plain noise sent through the same chain, before and after the reversal. Bottom: how much of a known source the reversal returns

### HARVEST's repeating pattern

HARVEST's soundtrack has a buzz that draws a repeating pattern when it is laid out in rows. This test found where it occurs. The repeats run from 3:26:14 to 6:06:29 of the video.

**Question:** where does HARVEST's buzz draw its repeating pattern?

- **Date:** December 23, 2026. **Status:** Repeated. The list of places is identical.
- **Inputs:** HARVEST.
- **Method:** one value per beat of the 625 Hz buzz, then search windows of 6,000 values, each half over the last, for a repeat.
- **Run:** in WORK/hunt/audio: `python3 -I h4.py HARVEST.webm 70.56 harv_px.npy`, `python3 -I h5.py`, `python3 -I h6.py`
- **Comparisons:** 7,291 windows.
- **Result:** 439 repeat, 430 of them at 220, 221 or 441, from 3:26:14 to 6:06:29. These windows overlap, so they are **not 430 separate stretches**.
- **Since then:** each beat of the buzz was found to hold [[test-log-soundtracks#what-is-the-middle-of-harvests-slowed-sound|eight values, not one]].
- **Could not see:** patterns under 30 or over 1,500 values long.
- **Raw results:** `analysis/hunt/audio/harv_hits.json`

::evidence analysis/hunt/audio/h5.py | the search

### Are HARVEST's three recordings used anywhere else?

**Later result:** the second and the third are parts of [[harvest-sound|one recording of tones]], so HARVEST replays two recordings, not three.

HARVEST plays three recordings again and again. This test looked for them in the other videos. The longest contains REDLOC's sound, slowed 2.05 times. The other two are found only in HARVEST, where they also occur 70.56 times slower. They were later recognized as [[harvest-sound#the-two-tone-recordings|parts of one recording]], so HARVEST has two recordings and not three.

**Question:** do the recordings that [[harvest|HARVEST]] plays over and over turn up in other videos, and do their plays line up with its picture?

- **Date:** December 23, 2026. **Status:** Run once, step by step. The two main finds were confirmed with separate scripts. The full script has not been run from start to finish.
- **Inputs:** the three averaged recordings from `analysis/harvest-map/`, against 585 soundtracks, 238.2 hours, of which 21 are silent.
- **Method:** the criteria were written first. Pieces of 10 seconds were laid over every soundtrack as waves, at normal speed and six fixed ones. Loudness by pitch was then compared at every speed from 1/20 to 20. A match needs 5 of 8 pieces on one straight line. For the picture, 58 comparisons were fixed beforehand.
- **Run:** `bash analysis/harvest-elsewhere/run.sh WORK HARVESTMAP PYTHON UNSTRETCHED`, about 3 hours and 17 GB
- **Result:** the 549-second recording has [[redloc|REDLOC]]'s sound in it, slowed 2.0503 times: 8 of 8 pieces on one line, and by wave 27 of 27. [[delock|DELOCK]] fits at 3.12 times by loudness only, 5 of 8. The two tone recordings are in no other video.
- **Slowed inside HARVEST:** both tone recordings are there again, 70.56 times slower, from the start to about 3:23:50 and from about 6:00:47 to the end of the sound at 9:24:14. (This entry first gave 9:26:14, which was the recording's length carried on past the end of the sound.)
- **Times:** the plays fall on no row, panel edge or grid of seconds (smallest p 0.007, mark 0.0009). Their lengths follow no constant step or ratio.
- **The hiss:** not plain noise. It is a sound so overloaded that its wave flips between two levels.
- **Second check:** `second_check.py`, on one raw play, puts 26 of 27 pieces at one place in REDLOC, and 1 to 3 of 27 at 2.00, 2.04 and 2.06 times. `slow_check.py`, on raw plays, puts 16 of 17 in line at 70.56 times, and 1 of each at 70.2 and 72.
- **Controls:** HARVEST's own plays at 13 speeds, ROOT in LOCUS 12, DEPTH under BRINE's hiss, and REDLOC from DELOCK were all found. The handshake in ZUFCHO was not, because it is too short.
- **Failed checks:** REDLOC's wave scores (0.07 to 0.27) are too low for the mark first set, and pass only because the places agree. Only about 2% of the recording can be got from REDLOC with a fixed filter.
- **Changed on the way:** the wave search at 2.0503 and the test at 70.56 times were added after leads appeared.
- **Could not see:** shared pieces under 2 seconds, anything only above 950 Hz, clips under 4 seconds at other speeds, and whether HARVEST was made from REDLOC or both from one source.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/harvest-elsewhere/`

### Which notes are buried in HARVEST, and are they a tune?

A noisy passage with long tones comes back several times in HARVEST. This test combined seven copies to hear the tones better. There are eleven, but they fit no scale or beat and no melody held here, so they could not be shown to be a tune.

**Question:** what are the long tones in [[harvest|HARVEST]]'s repeated passage?

- **Date:** December 23, 2026. **Status:** Run once. The full script has not been run from start to finish.
- **Inputs:** [[harvest|HARVEST]]. For comparison, [[node|NODE]]'s melody, [[run|RUN]], [[love|LOVE]], [[delock|DELOCK]] and [[redloc|REDLOC]].
- **Method:** the criteria were written first, knowing the earlier three-copy average. Look for the 29-second section everywhere, line the copies up and average them. List tones that stand 10 dB over the noise in two separate halves. Then test the pitches against a semitone grid, the starts against a beat, and the order against the four recordings.
- **Run:** `zsh analysis/harvest-notes/run.sh WORK PYTHON`, about 1.5 hours and 1 GB
- **Comparisons:** pieces played backward, 200 averages with the copies out of step, 100,000 random sets of pitches, 3,000 random sets of starts, and 200 shuffled orders for each recording.
- **Result:** seven copies, four of them new. Eleven tones in a row, 34 to 311 Hz, 1.4 to 4.4 s each: eight clear, three weaker. No semitone tuning (98% of random sets fit as well), no key, no beat (30% do as well), no match. Pitches and times are in `pitch.txt` and `times.txt`.
- **Failed check:** the notes hardly rise over the noise as copies are added (power 0.04, needed 0.35 to 0.65), because 91% of the noise is in the copies too. Over the noise that differs it is 0.49, a test added afterward.
- **Second check:** the same method found 5 of 6 REDLOC pieces in DELOCK. `lead_check.py`, written separately, slides one single copy along the whole video. All seven score 0.34 or more. The next best place scores 0.09, and the same section played backward 0.08 at most.
- **Could not see:** what made the tones, or any song that is not held here. NODE's melody is too short for a strong comparison. A second repeated piece with similar tones was only looked at.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/harvest-notes/`

### How do HARVEST's tones go on, and what makes them?

This test followed the repeated tones in HARVEST to see what surrounds them. They belong to three recordings laid over one another, two of them [[harvest-sound#the-two-tone-recordings|later recognized as parts of one]], and the longest is played from its start 15 times, further each time. What produced the tones could not be determined.

**Question:** what surrounds the eleven tones in [[harvest|HARVEST]], and what kind of thing makes them?

- **Date:** December 23, 2026. **Status:** Run once, step by step. The full script has not been run from start to finish.
- **Inputs:** [[harvest|HARVEST]]. For comparison, the 67-second [[unknown-voice|voice]] reading and a public speech, both slowed.
- **Method:** the criteria were written first, and some were changed on the way. Compare every 8 seconds of the soundtrack with every other 8 seconds, follow each match, and chain the matches into recordings. Average the plays of each recording, list the tones, and test four explanations.
- **Run:** `zsh analysis/harvest-map/run.sh WORK PYTHON SPEECH.wav`, about 1.5 hours and 4 GB
- **Comparisons:** blocks played backward, the same distances 11.3 s out of step, 100 slid halves, 100,000 random sets of pitches, 20,000 random sets of starts, 5,000 shuffles of the hiss.
- **Result:** 30.4% of the sound has a copy. Most of it is three recordings, of 549, 175 and 175 s, laid over each other. The eleven tones end the first 175 s recording. 66 main tones, 50 to 473 Hz, 54 of them sure. Some pitches come back often (8 pitches hold 70%, random ones 40%). No piano scale (5.2% of random sets fit as well). A double thump every 5.568 s, only in these two recordings, not in step with the tones. In the first 52 s of the first recording it comes about every 2.5 s instead.
- **Second check:** `lead_check.py`, written separately, looks for the first 20 seconds of the long recording and follows each place. It finds every play in the table and a few shorter ones. In both series the plays last 8, 14, 23, 39, 78, 106, 176, 228, 242, 290, 349, 394, 440, 509 and about 549 seconds. The best place left over scores 0.11, and the plays 0.53 to 1.
- **What makes them:** cannot tell. Slowed recording, slowed speech, data signal and synthesizer all did not meet their criteria for "fits", and none was ruled out.
- **Failed checks:** 5 s copies joined separate recordings through the thumps, so 20 s was used. The thump played backward looks like itself and was no control.
- **Could not see:** most tones under 45 Hz, one of two overlapping tones, and which recording came first. The speech controls had no hiss.
- **Raw results:** `CHECKS.txt`, `map.tsv`, `table.txt`, `maintones.txt`, `what.txt`, `thumps3.txt` and `lead_check.txt` in `analysis/harvest-map/`

### What is the middle of HARVEST's slowed sound?

HARVEST has a layer of sound slowed about 70 times, and this test asked what its middle part is and why it draws four-pointed shapes. The whole layer is one recording, a sound file played as if it were sound, and the shapes come from a tone whose numbers start again at regular steps. The format and the size of these steps were corrected on December 23, 2026, see "The shapes" below.

**Question:** what lies between the two slowed tone recordings in [[harvest|HARVEST]], is it used anywhere else, and what draws the four-pointed shapes?

- **Date:** December 23, 2026. **Status:** Run once, step by step. The reader was trained twice (0.957 agreement). The full script has not been run from start to finish.
- **Inputs:** [[harvest|HARVEST]], and 585 soundtracks, 238.2 hours, of which 21 are silent.
- **Method:** the criteria were written first, and several were added on the way. The slowed layer was read as 8 points per 1/625 s. A small network was taught what the points mean from the second tone recording, tested on the first, and then used to read the middle. The result was compared with every soundtrack as a wave at 8 speeds, and by loudness at every speed from 1/20 to 20.
- **Run:** `bash analysis/harvest-middle/run.sh WORK HARVESTMAP HARVESTELSE PYTHON TORCHPYTHON`, about 45 minutes and 17 GB
- **Result:** the layer is one recording of about 480 s (496 s with the silence at the end of the video): first tone recording, middle, second tone recording. The middle is a 200 Hz tone with overtones, switched about once a second, with stretches of noise.
- **Also at normal speed:** HARVEST plays 145 to 345 s of the recording from 2:12:09 to 2:15:29, and other parts from 1:15:17, 2:52:49 and 3:09:20. At the first place 18 of 27 pieces of the middle beat 99% of random places, 17 of them within 0.5 ms. No other soundtrack has it (best 0.103, backward 0.099).
- **The shapes:** a 200 Hz tone whose numbers start again every 256 steps. Fitted on one piece (0.51), it predicts three others at 0.52. Moved by 7 rows it gives 0.06 at most, and without the restart −0.02. **Corrected on December 23, 2026:** the restart is every 16 units, in the last four bits of the low byte, and a point is 4 bits, not a byte. [[test-log-soundtracks#do-harvests-four-pointed-shapes-follow-from-the-telephone-format|The later test]] reaches 0.61 to 0.62.
- **Why 70.56:** 44,100 steps a second × 2 channels × 4 bytes ÷ 5,000 bytes a second = 70.56 exactly. This was noticed as arithmetic and is not a test. Other formats with 8 bytes to a step would give the same figure. [[test-log-soundtracks#in-what-number-format-is-harvests-slowed-sound-file|A later test]] replaced this account: 2 bytes for each number, sent as 4-bit codes at 2,500 bytes a second.
- **Second check:** `lead_bytes.py` averages the wave over 1/625 s in eight one-minute stretches. The eight places have different averages and return from step to step (0.48 to 0.97 where no louder sound covers them).
- **Controls:** the first tone recording, read in the same way, was found in HARVEST (12 of 16 pieces by wave, 5 of 6 by loudness). The second had only 2 pieces in line in each search.
- **Failed checks:** the reader scored 0.676 on the first recording, and the criterion was 0.7. The first check of the normal-speed plays found nothing because the starting times had been rounded. A tone with a swinging pitch would draw the same shapes, and only the reader speaks against it. Plain number formats did not explain the pattern of the eight points.
- **Could not see:** a copy hidden under louder sound, most content above 4,000 Hz, and the exact number format.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/harvest-middle/`

### In what number format is HARVEST's slowed sound file?

HARVEST has a layer of sound that is a computer file played as if it were sound, and this test asked what kind of file it is. It is very probably an ordinary 16-bit stereo sound file, opened in a program as "VOX ADPCM", an old telephone format that stores each step of the wave in 4 bits.

**Question:** in what number format is the file that [[harvest|HARVEST]] plays, and what does it contain once decoded?

- **Date:** December 23, 2026. **Status:** The format was confirmed by a second program that tests another prediction. The full script has not been run from start to finish.
- **Inputs:** HARVEST, read as 175 million points at 5,000 a second, and the averaged normal-speed copies of its two tone recordings. For the last part, 585 soundtracks.
- **Method:** the criteria were written first, and several tests were added on the way. A search found the 4-bit codes that fit the points best. The codes were joined to 16-bit numbers and compared with the normal-speed copies, which the search did not use. Two further tests predict heights with nothing to adjust.
- **Run:** `bash analysis/harvest-bytes/run.sh WORK HARVESTMAP LIST PYTHON`, about 2.5 hours
- **Result, format:** VOX ADPCM codes read from 16-bit stereo. The number 32,767 should give a lone point at 71.0% of full height; it stands at 70.0 to 71.1%. The next point should take heights 9.47% apart; they are 9.26 to 9.53% apart. The similar IMA code predicts 93.7% and 12.50%.
- **Result, speed:** 44,100 × 2 channels × 2 bytes ÷ 2,500 bytes a second = 70.56, the measured slowing.
- **Result, sound:** 57.5% of the layer can be read. Its likeness with the normal-speed copies is 0.74 and 0.75 (median), and about 0 on average when moved by 1 s. The two channels differ. In the middle part 200 Hz stands 18 and 48 times above its surroundings, but the numbers read there were [[test-log-soundtracks#do-harvests-four-pointed-shapes-follow-from-the-telephone-format|later found not to be reliable]].
- **Jump at 6:48:** 37,113 points are missing, or 18,556.5 bytes. The odd number of points speaks for a cut in the sound, not in the file. No file header was found.
- **Second check:** in VOX no single step can exceed 71.0% of full height; in IMA the limit is 93.7%, and plain bytes have none. `lead_step.py` measured all 175 million points. Of 11.6 million steps of more than 20% up from the floor, most of the large ones are 69 to 71% high, and 0.4% exceed 85%. The 4.0 million steps down from the ceiling end at the same place. In the ten-minute stretches where no other sound lies on top, almost none exceeds 85%.
- **Comparisons:** IMA ADPCM, a wrong step table, other starting points, points backward and upside down, and 32-bit, 24-bit, 16-bit and 64-bit numbers read directly from the points.
- **Failed checks:** the marks for wave error, smoothness and likeness (over 0.9, and 1.5 times the best rival) were missed. A wrong step table with the same largest step does as well on the copies. Low byte first is clear only in the middle part. The numbers of the middle could not be confirmed against its normal-speed plays.
- **Not done:** a simulation of whole stretches in every format, because the known copies have one channel. The mu-law and A-law formats were not tested.
- **Other soundtracks:** a pattern at 1,250 and 5,000 Hz like HARVEST's is also in RESET_STRANGE_YD and HOLDOUT. They were not decoded, and the measurement also lists many plain tones.
- **Raw results:** `CHECKS.txt`, the `.txt` files and `candidates.tsv` in `analysis/harvest-bytes/`

### Do HARVEST's four-pointed shapes follow from the telephone format?

Part of HARVEST's slowed sound draws four-pointed shapes when it is laid out in rows. This test asked whether they appear by themselves when a sound file with a plain tone is read as VOX ADPCM, an old telephone format with 4 bits for each height. This is the case: the low byte of the numbers draws them.

**Question:** do the [[harvest-sound#the-four-pointed-shapes|four-pointed shapes]] follow from a 200 Hz tone in a 16-bit stereo file read as VOX codes, and which of the 8 codes of a sample (one left and one right number) draws them?

- **Date:** December 23, 2026. **Status:** Run once. A separate short program for readers repeats the main result on three other shapes (0.59, 0.56, 0.57).
- **Inputs:** HARVEST, read as 5,000 points a second.
- **Method:** the criteria were written first. A tone was calculated, stored as 16-bit numbers, read as VOX codes and laid out as the points were. It was fitted to the shape at 5:45:48 and then compared with others, nothing changed.
- **Run:** `bash analysis/harvest-shapes/run.sh WORK PYTHON`, about 6 minutes, after `analysis/harvest-bytes/run.sh`. For readers: `python3 analysis/harvest-shapes/harvest_vox.py VIDEO`
- **Row length:** a row is 220.5 samples of the file, or 1,764 points, or one cycle of 200 Hz. The older tests used one value for each sample, so their row length was right.
- **Result:** the left channel stands at −32,768, and the tops of the tone rise 104 units above it in the middle of a shape. Three later shapes are predicted at 0.614, 0.618 and 0.622. Moved by 7 rows the calculation gives 0.10 to 0.14, and without a restart −0.02. Two measured shapes agree at 0.43 to 0.45, so about 0.66 is the most possible.
- **Which code:** the low byte of the left channel. With both its codes exchanged for those of other samples 0.00 is left (−0.017 to 0.012), with the upper one 0.45, with the lower one 0.35. The high byte and the right channel change nothing.
- **Everywhere else:** slid along the middle part, the calculated shape is found at 86 places from 3:24:46 to 6:05:37. The 51 before 4:52:58 and the 35 after 5:00:56 each stand at one place within the second, 9,732 samples apart.
- **Comparisons:** the older formula (restart every 256, one byte a point) 0.52. IMA codes 0.60 to 0.61, a wrong step table 0.61 to 0.62, the high byte first 0.58 to 0.59, a tone 16 times larger 0.36 to 0.38, one 256 times larger 0.17 to 0.18.
- **Failed checks:** the first calculation, with the tone as read by the earlier decoding, gave 0.11 to 0.12. The explanation was then found by looking at averaged points, and tested on shapes not used for that. The shapes do not single out VOX among codes of this kind. A tone around 0, not stuck at the lowest number, does as well in the bright half and worse over whole rows (0.41 to 0.42 against 0.47 to 0.48). One control of the search along the middle was badly made and was replaced after its result was seen.
- **Consequence:** the numbers read earlier from the middle part are not reliable, although 54.3% of it was counted as readable.
- **Could not see:** the full loudness of the tone, and the fainter shapes in the other half of some seconds.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/harvest-shapes/`

## DEPTH's pieces, and what BRINE hides

### Is DEPTH's recording, in order, in another soundtrack at another speed?
No copy was recognized, but the control failed, so a changed copy is not excluded.

**Question:** does the ordered recording of [[depth|DEPTH]] lie in another soundtrack at a changed speed, and does another video run past its beginning or end?

- **Date:** December 25, 2026. **Status:** run three times, repaired twice.
- **Inputs:** five runs of ten files, against 579 soundtracks, 232.7 hours.
- **Method:** loudness in sixths of an octave, speeds 1/8 to 8, forward and backward. Once with pitch tied to speed, once by loudness alone.
- **Run:** `o_feat.py`, `o_search.py`, `o_search_574016.py` and `o_leads.py` in `analysis/depth-order/`
- **Result:** the highest score forward is 0.920, in [[clean|CLEAN]], which has a regular pulse; the highest backward is 0.916, also there. By waves CLEAN is no copy (0.14 at most).
- **Control:** failed. Of 20 changed copies mixed into other sounds, 2 were found with pitch and 11 by loudness; 16 were asked. 574016 is found at speed 1.000.
- **Where BRINE and 574016 lie:** all inside files 0 to 100. None runs past the beginning or the end.
- **Raw results:** `o_search.txt`, `o_search.tsv`, `o_search_574016.txt` and `o_leads.txt` in the same folder

### Do the events of DEPTH share one shape?
The events resemble each other about as much as one man's repetitions of one word. A stricter run did not meet its criterion narrowly. The test cannot tell a word from another repeated sound.

**Question:** is one word repeated in [[depth|DEPTH]], spoken afresh each time?

- **Date:** December 25, 2026. **Status:** run twice, the second time with stricter controls.
- **Inputs:** 140 events of the ordered recording. Eight men of the Buckeye corpus, each word set alone into DEPTH's filter and noise.
- **Method:** the criteria were written first. Groups of 12 are laid on each other, and each member is compared with the average of the others. The yardstick had to separate one word from different words at 0.90.
- **Run:** `o_shape.py`, `o_word.py` and `o_speech.py` in `analysis/depth-order/`
- **Result:** the yardstick reaches 0.920. The recording scores 0.785, one word 0.800, and 95% of the groups of different words stay under 0.757. Passed.
- **Second run:** events found by loudness alone, words of nearly one length: 0.760 against a limit of 0.768. Missed.
- **Copies:** none. Above 550 Hz the most alike of 9,870 pairs reaches 0.75; a copy gives 0.9.
- **Is it speech?** Not shown. A speech detector gives 0.12 forward, 0.15 backward and 0.11 in a wrong order. Talk through the same filter gives 0.54.
- **Could not see:** the difference between a word and another sound repeated by one source.
- **Raw results:** `o_shape.txt`, `o_shape_strict.txt`, `o_word.txt` and `o_speech.txt` in the same folder

### Do the events of DEPTH resemble each other at a fixed distance?
No. The [[depth|DEPTH]] recording's events do not resemble each other at any fixed distance from 2 to 70 events. Of 80 made lists that repeat after 10, 26 or 36 words, damaged like DEPTH's sound, 79 were recognized. This does not show whether the recording is a voice.

**Question:** do the 141 events of DEPTH's recording, in their true order, resemble each other at a fixed distance, as the words of a list that repeats would?

- **Date:** December 26, 2026. **Status:** the test on made lists run once after the settings were fixed; DEPTH measured once afterward. No speech program was used.
- **Inputs:** `DEPTH-recording-original-only.mp3` and the 141 starts in `o_events.tsv`, both in `analysis/depth-order/`. For the made lists: espeak-ng, [[unknown-voice|the reading of 36 letters and digits]], and words cut from the talk of 10 men in the Buckeye corpus.
- **Method:** the criteria were written first. Each event is described by its loudness in 16 bands from 90 to 3,000 Hz over time, without its mean level and without the pattern common to all. Every pair is compared, with small shifts and changes of speed allowed. For each distance the likeness is added up along the recording. The distance may slip by up to two events, because events are missed or counted twice. The score is the number of spreads above random orders of the same events.
- **Settings:** chosen on other made lists. The later half of each event served better than the whole. The permitted error of the distance was raised from 1 to 2 events before the test.
- **Damage to the made lists:** DEPTH's pauses, spectrum, noise, cuts and one silent file. The search for events made its own errors, and a further 4% of the events were removed and 4% false ones added.
- **Run:** `WORK=FOLDER bash analysis/depth-counting/run.sh PYTHON BUCKEYEFOLDER`, about 15 minutes with two processes. The list of steps was written afterward and has not been run from start to finish.
- **Comparisons:** 69 distances, against the highest score of all distances in 2,000 random orders.
- **Result:** the highest score is 1.98, at distance 22, where 3.71 was needed; 56% of the random orders reach as much. With events found by loudness alone it is 1.19, at distance 24, where 3.85 was needed (97%). The made lists that repeat score 5.2 to 23.1.
- **Control, lists that repeat:** the right distance or its double, within 2 events, was found above the 99% line in 20 of 20 lists of numbers, 20 of 20 lists of letters, 19 of 20 lists from the series' own reading, and 20 of 20 lists of words from talk. The criterion was 18 of 20 in each of the first three.
- **Control, lists that do not repeat:** of 20 lists of words in no order and 20 of one word said again, one passed the 99% line (3.9), and none met all the criteria.
- **Added after the result:** 90 further lists with 10% of the events removed and 10% false, with noise 6 dB stronger, or with words 1.5 times slower. Of these 89 passed the line, 87 at the right distance.
- **Could not see:** ordinary speech, a list that does not repeat within 70 events, a list whose parts do not sound alike, or a voice that varies more than the men in the corpus. One word said again gives the same result as DEPTH, and so do unrelated words.
- **Raw results:** `CHECKS.txt`, `gate.txt`, `gate.tsv`, `depth.txt`, `depth.tsv` and `reach.txt` in `analysis/depth-counting/`

::image analysis/depth-counting/distances.png | Score at each distance for three made lists and for DEPTH. A list that repeats gives high bars at its length and at the multiples of it. DEPTH gives none above the dashed line, which 1% of random orders reach

### What kind of sound is DEPTH's recording, measured in order?
The recording has 141 similar events, about 1.6 seconds apart but irregular. It plays forward. Its speed remains unknown, and no second sound was shown.

**Question:** which beat, parts, direction and speed does [[depth|DEPTH]]'s recording have in its true order, and what differs between its two sides?

- **Date:** December 25, 2026. **Status:** repeated, identical.
- **Inputs:** the ordered recording, 574016, and talk of four men from the Buckeye corpus, passed through DEPTH's filter and noise.
- **Method:** the criteria were written first. Beat, change of pace, parts, repeats, rise against fall of events, steady lines, and the difference between left and right were measured.
- **Run:** `o_rhythm.py`, `o_kind.py`, `o_pitch.py`, `o_side.py`, `o_rest.py` and `o_rest2.py` in `analysis/depth-order/`
- **Result, beat:** 1.59 seconds in the middle, 1.21 to 2.11 for 80% of the intervals. It becomes faster by 0.11 seconds in 100 (p = 0.025, mark 0.01, missed).
- **Result, parts:** files 0 to 10 do not differ from the rest in six measures. No stretch of 4 seconds is a copy of another (0.72 at most, mark 0.8).
- **Result, direction:** forward. Events rise faster than they fall (−0.35; talk forward −0.40 to −0.18, backward the reverse). Any natural sound predicts this.
- **Result, speed:** no hum or other steady line, so the speed is not known. The overtones lie about 112 Hz apart.
- **Result, sides:** left and right differ by a rest 25 dB fainter, which 574016 has too (0.75 to 0.98). The rest follows the loudness of the sound (0.91). Whether it is a second sound is undecided.
- **Failed checks:** a step in the interval at file 23 passed the criterion, but neighboring files share that measure, so it is not counted. The first control for the sides was no control, because all copies come from one coded file.
- **Raw results:** the `.txt` files of the same names, and `o_events.tsv`

### Is DEPTH's recording continuous in its true order?
Taken together, the joins run on from each piece to the next. No single join can be confirmed.

**Question:** with [[test-log-soundtracks#in-which-order-were-depths-sounds-filed|the order of all 100 pieces]] known, are the pieces cuts of one recording, and can the lost parts be restored?

- **Date:** December 25, 2026. **Status:** most steps repeated, identical.
- **Inputs:** [[depth|DEPTH]]'s pieces in the order of files 0 to 100, [[574016]], and the cleaned clips of [[brine|BRINE]].
- **Method:** the criteria were written first. A score for "runs on" was learned from cuts made inside pieces, with loudness, spectrum, strongest tone and rumble. It was applied to the 76 joins not known from elsewhere, against 20,000 wrong assignments.
- **Run:** `o_joins.py`, `o_best.py` and `o_sections.py` in `analysis/depth-order/`
- **Result:** the 76 joins score 0.128, the 22 known ones 0.132, and wrong joins −0.17 (p = 0.00005). Of single joins 5 of 76 have the right piece in the first 5 of 98; chance gives 3.9.
- **Also measured:** the step is 101,528 samples, one less than given before. 574016 then agrees with DEPTH at 0.999 over its whole length.
- **Controls:** joins backward and files two apart score no better than wrong ones. Files three apart score somewhat better (p = 0.01), probably because of the beat. On pieces left out of the learning the score separates true from wrong joins at 0.658, where 0.65 was asked.
- **Failed checks:** a calculated filling of the lost 0.05 seconds was as wrong as silence in the gaps where the truth is known.
- **Could not see:** a few breaks among the 76 joins, or the length of the gap at any of them.
- **Raw results:** `CHECKS.txt`, `o_joins.txt`, `o_best.txt`, `o_sections.txt` and `o_sources.tsv` in the same folder

### In which order were DEPTH's sounds filed?
[[depth|DEPTH]] drew from 101 numbered files, the 100 pieces and one of silence. The numbers give the order of all pieces.

**Question:** does .NET's `Random` choose DEPTH's sounds, and does it show the order of the 73 pieces whose place was unknown?

- **Date:** December 25, 2026. **Status:** proven for the numbering; checked with two further programs.
- **Inputs:** the joined video of 6,621 clips and DEPTH's 100 sounds.
- **Method:** the criteria were written first. [[test-log-letters#did-a-random-number-generator-pick-the-characters-of-nil-point-lee-el-and-ria|The rule of 55 and 34 places]] puts the pieces on a circle. Counted in whole numbers, it also fixes which file is number 0. All starting numbers were then searched.
- **Run:** `depth_labels.py`, `circle.py`, `depth_circle.py`, `depth_zero.py`, `depth_exact.py`, `depth_101.py`, then `deep.c` in `analysis/mnat-round3/`; `label_check.py` in `analysis/nil-seed/`
- **Result:** start 27353390 gives 6,621 of 6,621 clips. File 0 is piece 36, file 10 is piece 37, file 11 is silence, and files 12 to 100 are the other pieces (`depth_order.tsv`).
- **Controls:** moved by one place, 60 clips agree. The 22 neighbors known from [[574016]] and [[brine|BRINE]], which were not used, all lie one step apart in the right direction.
- **Second check:** a program that is not told the order finds that each of the 101 numbers always goes with one and the same sound, in 6,621 of 6,621 clips.
- **Test on clips that are not held:** 7,184 saved tweets after DEPTH 6709 give the length of the clip, 2,301 or 2,000 milliseconds. The generator gives the silent file at 66 of these numbers, and exactly these 66 clips have the shorter length (`make.py` and `make.txt` in `analysis/generator-page/`; the mark, no exception, was written first). The list therefore runs on at least to DEPTH 13975.
- **Failed checks:** the first solver put all pieces at one point, which decides nothing. With 100 files, 889 of 6,230 triples broke the rule.
- **Changed on the way:** those failures pointed to an empty place after piece 37. The supposition of a 101st file, silence, was written down before it was tested. It breaks 0 of 6,230 triples, and 0 of 164 with silent clips.
- **Seen afterward:** joined in this order, the loudness of files 12 to 100 repeats best after 1.60 seconds (0.417); 200 random orders reach at most 0.199.
- **Could not see:** whether the sound runs on across each cut. This is shown only for the 22 known neighbors.
- **Raw results:** `depth_101.txt`, `depth_circle.txt`, `depth_exact.txt`, `second_check.txt`, `depth_order.tsv` and `depth_join_final.txt` in `analysis/mnat-round3/`

::sound analysis/mnat-round3/DEPTH-files-in-order.mp3 | The pieces of DEPTH joined in the order of their files, 3 minutes 52 seconds. About 0.05 seconds are missing at each cut

### How many sounds does DEPTH have, and how are they used?

DEPTH's thousands of clips reuse a small set of sounds. This test counted them: there are 100, plus silence, in no order that could be found by this test. A later test showed that [[test-log-soundtracks#in-which-order-were-depths-sounds-filed|a random number generator selected them]]. Nine of them joined end to end are the sound of 574016.

- **Date:** December 23, 2026. **Status:** The count was repeated. The search of other videos was run once.
- **Inputs:** the two joined [[depth|DEPTH]] files, and about 540 other videos with sound.
- **Method:** compare the middle 1.8 seconds of every clip. Test use against 1,000 shuffles. Slide each sound over other videos.
- **Run:** `sh analysis/depth/run.sh EMPTYFOLDER`, then `joins.py`, `in_these.py` and `brine_look.py`
- **Result:** 100 sounds plus silence, in no order that could be found. Nine of them, end to end, are the sound of [[574016]]: 36, 45, 51, 52, 95, 26, 71, 48 and 6.
- **Second check:** `lead_check.py` finds the same nine at 0.995 or better. The tenth best reaches 0.56.
- **Changed on the way:** the sound windows, the silence rule and the search limits. `CHECKS.txt` says when and why.
- **Could not see:** other speeds, most of the longest videos, and sounds used only after DEPTH 6709.
- **Raw results:** the `.txt` and `.tsv` files in `analysis/depth/`

### Putting DEPTH's 100 sounds in order

DEPTH's 100 sounds may be cut from one recording. This test tried to restore the order by matching the end of each sound to the start of another. It failed on the cases with a known answer, so its other joins cannot be trusted.

- **Date:** December 23, 2026. **Status:** The held-out joins were scored once. `run.sh` has not been run from start to end.
- **Inputs:** the 4 h 14 min joined [[depth|DEPTH]] video, and [[574016]], which holds nine of the sounds in order.
- **Method:** find each clip's exact edges from the sound coder's fade. Score all 9,900 pairs by hum, cut words and rhythm. Tune on four known joins, test once on the other four. Mark: three of four in the top 5 of 99.
- **Run:** `sh analysis/depth-order/run.sh` with the folders named at its top
- **Result:** failed. The true next sounds ranked 15, 16, 54 and 29. Separately, the end of 574016 is the start of sound 1 (1.00, next best 0.51), so ten are in order: 36, 45, 51, 52, 95, 26, 71, 48, 6, 1.
- **Second check:** `lead_check.py`, written separately, also picks sound 1 (0.998, next best 0.70).
- **Could not see:** the 50 ms lost at each cut, and any order for the other 90.
- **Later result, December 25, 2026:** the order of all 100 was [[test-log-soundtracks#in-which-order-were-depths-sounds-filed|found from the generator that selected them]].
- **Raw results:** `heldout.txt`, `tenth.txt`, `tune3.txt` and `CHECKS.txt` in `analysis/depth-order/`

### Putting DEPTH's sounds in order, second try

By this time 21 joins between DEPTH's sounds were known from other videos. This test used some to learn what a true join looks like, and then predicted the rest. It was right in 2 of 10 known cases, so it failed.

**Question:** can the known joins be used to find the others?

- **Date:** December 23, 2026. **Status:** The test joins were scored once. `run.sh` has not been run from start to end.
- **Inputs:** the joined [[depth|DEPTH]] video, 21 joins known from [[574016]] and [[brine|BRINE]], and all 16 BRINE videos.
- **Method:** the criteria were written first. Score every pair by hum, rhythm, pitch, and a small network trained on cuts made inside the sounds. Tune on 11 known joins, test on the other 10. Mark: the true next sound first in 7 of 10.
- **Run:** `bash analysis/depth-order2/run.sh` with the folders named at its top
- **Result:** failed, 2 of 10. No join was taken from the score. Separately, the last 0.06 s of BRINE 3's stretch is the start of sound 38 (0.94, next best 0.63), so 56, 64, 38, 60 and 50 are in order.
- **Control:** the same short comparison was right in 8 of 8 places where the answer is known. Its criterion was written after the main test failed, but before looking.
- **Second check:** `after64_check.py` cleans BRINE 3 again, and also picks sound 38 on the exact sample (0.98 over 20 ms, next 0.87 at the wrong loudness).
- **More in BRINE?** No. The recording's hum is heard in the eight known stretches and BRINE 14's copy of one, and nowhere else for 0.05 s or more.
- **Changed on the way:** the first tuning run counted ties as wins. That was mended before the test.
- **Could not see:** any order for the other 73 sounds ([[test-log-soundtracks#in-which-order-were-depths-sounds-filed|found later]]), or whether they come from one recording or several made the same way.
- **Raw results:** `CHECKS.txt`, `heldout.txt`, `wrong.txt`, `after64.txt`, `hum_places.txt` and `brine_short.txt` in `analysis/depth-order2/`

### Can DEPTH's pieces be ordered by their background noise?

DEPTH's pieces have a low rumble and a faint noise under the voice-like events. This test asked whether that background changes slowly enough to show which pieces are neighbors, and it does not.

**Question:** is the recording one track or several, and does its background give the order of the pieces?

- **Date:** December 23, 2026. **Status:** Run once, step by step.
- **Inputs:** [[depth|DEPTH]]'s 100 sounds with their exact edges, [[574016]], and the uncut stretches in [[brine|BRINE]].
- **Method:** the criteria were written first. Measure noise color, rumble level, rumble frequency and left/right balance in the last and first 1.1 s of each piece. Rank the 22 known neighbors among all pieces. Mark: median rank 10 or less of 99, and 8 of 22 in the first five. Then look inside each piece for silence, jumps and steps in the noise.
- **Run:** the scripts in `analysis/depth-drift/`, in the order ranks, hum, controls, breaks, second_check. The first line of `lib.py` names the two inputs.
- **Result, order:** failed. The median ranks are 47.5 to 63.5, where chance gives 50, and at most 2 of 22 are in the first five. The two halves of one piece do not find each other either. No other piece was ordered.
- **Result, hum:** no steady line was found. The rumble's likeness to itself falls to 0.37 or less within the 0.05 s lost at a cut.
- **Result, breaks:** none found. The longest silence inside a piece is 0.86 ms, and no jump reaches twice the highest in the 27 pieces of known order.
- **Controls:** a drift of 3 dB in four bands, added by this project with a time constant of 60 s, was found in 9 of 10 trials. Of 300 straight cuts made by this project, 89% passed the highest value of the 27 pieces, and 66% reached the mark for a break.
- **Second check:** `second_check.py`, a separate program, gives a median rank of 57.5 and none in the first five.
- **Failed checks:** the first drift control, one level with a time constant of 10 s, did not meet the criterion at every strength. Such a drift was still noticed as better than luck in 9 of 10 trials at 3 dB. A test tone 20 dB under the rumble was missed at 50, 60 and 122 Hz.
- **Changed on the way:** the drift control with four bands and 60 s was added after the first one failed. The marks for the real pieces were not changed.
- **Could not see:** joins with a fade of 5 ms (12% passed), a weak steady hum near the rumble, the outer 0.05 s of each piece, or whether the recording is one track or several.
- **Later result, December 25, 2026:** the order was [[test-log-soundtracks#in-which-order-were-depths-sounds-filed|found by another way]]. [[test-log-soundtracks#is-depths-recording-continuous-in-its-true-order|A further test]] examined whether the recording runs on across the cuts.
- **Raw results:** `CHECKS.txt`, `ranks.txt`, `hum.txt`, `controls.txt`, `breaks.txt` and `second_check.txt` in `analysis/depth-drift/`

### Does DEPTH's piece 37 come directly before piece 36?

Piece 37 ends with the first quarter of the handshake and piece 36 begins with the second. This test asked whether one handshake runs through the cut between them. It does not, so the order is open.

- **Date:** December 23, 2026. **Status:** Run once. A description; no criterion was set beforehand.
- **Inputs:** DEPTH's 100 sounds with their exact edges, [[574016]], and the handshake from [[zufcho|ZUFCHO]].
- **Method:** slide 0.2 s of the handshake along each piece, 60 to 3,500 Hz. Compare the distance between the two cuts with the fixed step of 101,529 samples. Find the first and last sample over 1% of each piece's peak.
- **Run:** `python -B analysis/depth-page/check.py FOLDER`, where FOLDER holds `edges.npz` and `fold.npz` from `analysis/depth-order/run.sh`.
- **Result:** the likeness is 0.99 in both pieces. The distance would be 99,601 samples, 43.7 ms too short. The handshake stops at 0.248 s and resumes at 0.275 s. Piece 36 has the longest silence of all 100 at its start (469 samples), and piece 37 the longest at its end (449). 574016 and piece 36 start at the same instant, within 1 ms.
- **Also measured:** the background noise of the 28 pieces with a known neighbor or the handshake, and of the other 72, differs by at most 0.8 dB in four bands.
- **Could not see:** whether 36 is the first piece and 37 the last, or whether they come from two recordings.
- **Later result, December 25, 2026:** the order is no longer open. [[test-log-soundtracks#in-which-order-were-depths-sounds-filed|Piece 36 is the first file]], number 0, and piece 37 is number 10, followed by the silent file. Piece 37 therefore does not come before piece 36. The step between two cuts was [[test-log-soundtracks#is-depths-recording-continuous-in-its-true-order|later measured]] as 101,528 samples, one less than given here.
- **Raw results:** `analysis/depth-page/check.txt`

### Do BRINE's MP4 copies change the order of DEPTH's pieces, or the pauses?

DEPTH's recording also plays under BRINE's hiss, and YouTube's MP4 files of BRINE give a cleaner view of it than the WebM files used before. The known order stays the same, no further piece can be placed, and the recording resumes within about 8 ms of where it stopped.

**Question:** with both copies joined, do the joins and pauses hold, and can more of the 100 pieces be put in order?

- **Date:** December 24, 2026. **Status:** Run once, step by step. `run.sh` was written afterward and has not been run from start to finish.
- **Inputs:** the WebM and MP4 files of all 16 [[brine|BRINE]] videos, [[depth|DEPTH]]'s 100 pieces with their exact edges, and [[574016]].
- **Method:** the criteria were written first. Take the hiss out of each copy, then join the two by band and loudness, with weights learned only from the other BRINE videos. Read every slot on DEPTH's fixed step of 101,529 samples. Slide all pieces over every place, down to 0.2 s in common. Fit the edges of each pause to the piece that lies across it.
- **Run:** `bash analysis/depth-brine-mp4/run.sh PYTHON WORK ORDER`, about 45 minutes. ORDER holds `edges.npz` and `fold.npz` from `analysis/depth-order/run.sh`.
- **Result, sound:** passed. From 40 to 1,700 Hz the joined sound is better than the better single copy in 8 of 8 places, by 1.8 dB in the middle, and better than the WebM by 5.5 dB.
- **Result, joins:** all hold. 18 before 82 rises from 0.89 to 0.98, and 56 before 64 from 0.96 to 0.99; the best controls reach 0.75 and 0.50. With the hum removed they score 0.55 and 0.77, above every control but under the criterion of 0.80.
- **Result, order:** none of the 73 unplaced pieces fits. Every part of BRINE and 574016 long enough to test already has its piece.
- **Result, pauses:** the criterion was not met. Read as straight cuts, the four steps are +0.7, +0.3, -0.1 and +0.8 ms in the WebM, and +1.2, +1.1, -2.3 and +8.3 ms in the MP4, which decided by its smaller error. A pause and a split track with its parts moved apart predict the same.
- **Result, the other nine BRINE sounds:** nothing. In mixes made by this project, 21 of 22 pieces were still found at 30 dB below the known places.
- **Controls:** the other 99 pieces, pieces backward, all other moments of all pieces, and cuts made by this project at the same four moments.
- **Second check:** `lead_check.py`, written apart from the others, uses only the listening clips and lets each of the 100 pieces slide by 0.09 seconds. Before 82, piece 18 is first with 0.981, and the next has 0.734. Before 64, piece 56 is first with 0.990, and the next has 0.528. With the hum removed 56 stays clear (0.767 against 0.275), but 18 leads only by 0.576 to 0.566. The join 18 to 82 therefore rests on the hum. A first version of this check looked in the wrong place, because the piece files do not all begin at their cut.
- **Also found:** Tomas F's WAV of BRINE 0 comes from the same AAC sound as the MP4. It lies on the MP4's grid of 1,024 samples and differs from it by about 3 steps of 16 bits. Its silence between the places is made by the coder.
- **Failed checks:** backward pieces were too easy a control for the unplaced ones, as placed pieces also reached 0.90 at wrong places. The first mark for the AAC blocks was badly made.
- **Changed on the way:** passes were compared with the piece known to be there. The control for the pauses was rebuilt twice, and a fault in it was mended.
- **Could not see:** the order of the other 73 pieces ([[test-log-soundtracks#in-which-order-were-depths-sounds-filed|found later]]), whether the track was paused or split, or a passage more than about 30 dB fainter than the known ones.
- **Later result, December 25, 2026:** the step was [[test-log-soundtracks#is-depths-recording-continuous-in-its-true-order|measured again]] as 101,528 samples, one less than given here.
- **Raw results:** `CHECKS.txt`, `joined.txt`, `joins.txt`, `passes.txt`, `pauses3.txt`, `nine.txt` and `phases.txt` in `analysis/depth-brine-mp4/`

### Is DEPTH's recording anywhere else?

DEPTH's sounds are cut from longer recordings. This test looked for those in every other video. Seven BRINE videos hold stretches of them under their hiss, which shows how 12 more pairs of sounds follow each other.

- **Date:** December 23, 2026. **Status:** Run once, and checked with a separate script. `run.sh` was written afterward and has not been run from start to finish.
- **Inputs:** [[depth|DEPTH]]'s 100 sounds and [[574016]]'s 21 seconds, against all 579 distinct soundtracks held, whole: 232.7 hours, of which 28.8 are silent.
- **Method:** the criteria were written first. Slide each sound over left, right, and right minus what the left predicts, without the hum. A match needs 0.8 over 2 seconds, and must beat every sound played backward. Changed copies were looked for by the shape of the sound, at half to double speed, any pitch within an octave, forward and backward.
- **Run:** `bash analysis/depth-elsewhere/run.sh WORKFOLDER ORDERFOLDER DEPTHFOLDER PYTHON`, about an hour and a half with a graphics card (an estimate)
- **Result:** yes, in [[brine|BRINE]] 0, 2, 3, 7, 8, 9 and 14, under hiss. The best sound in each scores 0.89 to 0.97. The best backward one anywhere scores 0.69. It gives 12 new joins between DEPTH's sounds. Nothing else matches.
- **Second check:** `lead_check.py` cleans 1.6-second pieces of BRINE and slides them along all 4.2 hours of DEPTH. The best pieces of BRINE 8, 2 and 7 reach 0.91, 0.92 and 0.86. Pieces that cross one of DEPTH's cuts score less. BRINE 1 and 4, where nothing was found, reach 0.10 at most.
- **Weakest joins:** 18 to 82, and 56 to 64. Little more than hum is heard there.
- **Control:** DEPTH's sounds find 574016, and 574016's find DEPTH.
- **Changed on the way:** the right-minus-left channel was added while the search ran. The hum was left in to read the ends of the stretches, after two of them failed without it.
- **Failed checks:** the test for changed copies found only 2 of 100 cuts of [[delock|DELOCK]] in [[redloc|REDLOC]]. The mark for "shared tone" was badly made and was overruled. In `grid.txt`, sound 29 at 105.8 s of BRINE 0 is a wrong reading. `join.txt` has the right one, 38 then 60.
- **Could not see:** strongly changed copies, or one under hiss that differs left and right.
- **Later result, December 25, 2026:** the search was [[test-log-soundtracks#is-depths-recording-in-order-in-another-soundtrack-at-another-speed|repeated at other speeds]] with the pieces in their true order.
- **Raw results:** `CHECKS.txt`, `search.tsv` and the `.txt` files in `analysis/depth-elsewhere/`

### Is the recording under BRINE's hiss also a computer file?

BRINE's hiss is a computer file played as sound, and another sound lies under it. This test asked whether that sound is a file too, and found no sign of it.

**Question:** is the sound that BRINE hides, DEPTH cuts up and 574016 begins, a file played as sound or a recording?

- **Date:** December 23, 2026. **Status:** Run once, step by step.
- **Inputs:** the WAV of [[brine|BRINE]] 0, BRINE 2, 3, 7, 8 and 9, [[574016]], and 28 of [[depth|DEPTH]]'s 100 sounds, whose order was taken as known. A [[test-log-soundtracks#does-depths-piece-37-come-directly-before-piece-36|later test]] left 27 of them in order.
- **Method:** the criteria were written first. Look for a sharp upper edge and for a steady clock from 500 to 12,000 values a second, also in the copies without hiss. Compare the copies band by band. Lay each place in BRINE on the joined recording, and measure the hiss before, under and after it.
- **Run:** the scripts in `analysis/depth-bytes/`, in the order clock, clock2, clock3, ruler, places, sides_and_repeats, figure.
- **Result:** no clock and no common edge. At 5,000 values a second the hiss stands 64 times above its surroundings, and the recording 1.5 times at most in the same measure. The recording has notes up to about 3,500 Hz, but BRINE's copy ends at 2,500 Hz, as the hiss does. The file runs on unchanged under the recording.
- **Mixing:** the recording is 0.594 ± 0.002 as loud on the left as on the right. The hiss is the reverse, 1/0.595. Correction, December 24, 2026: 0.595 is a step of the MP4 copy's format. The WebM copies give 0.60 to 0.61.
- **Pauses:** in all four steps that can be measured, the recording goes on within 0.03 s of where it stopped, after 28 to 154 seconds of hiss. Two of these times assume that the videos follow each other directly.
- **Repeats:** no two of its 42 loud events are more than 0.93 alike. Two copies of the same event give 0.99.
- **Controls:** 16 of 20 files made for this test were found, which is the mark. None of 12 voice sounds showed a clock.
- **Failed on the way:** the first version found only 9 of the 20 and was repaired twice. The mark of 5 ms for the pauses was reached in only two of four steps. The mark for pasted sounds had no least length.
- **Could not see:** a sound file played correctly, an artificial voice, a clock under 500 or over 12,000 a second, or whether the recording was slowed. LOCK's right side and CULLET, both known, were not named by the marks.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/depth-bytes/`

## First channel: seasons, DELOCK and QUOT

### Do the knocks of season 12 have the voice's gap, or speech under them?
No for the gap: none of the 33 different knocks has it. Whether faint speech lies under them was not settled by this test; [[test-log-sound#is-speech-under-the-knocks-of-season-12|a later one]] excludes the usual voice.

**Question:** [[unknown-voice|The usual voice]] lacks the pitches between about 1,700 and 4,800 Hz. [[original-series-seasons|Season 12]], of June 12, 2015, has knocks and scrapes in place of the voice. mnat, [[investigation#mnat|a member of the community who works independently of this project]], states that all of these passed the same gap, on purpose, and hold no speech. Is this so?

- **Date:** December 25, 2026. **Status:** run once. Gap: refuted. Speech: not settled.
- **Inputs:** the 33 different sounds of season 12, 100 clips of the voice, the full reading, and the 19 noises of season 15.
- **Method:** the criteria were written first. A sound has the gap if 2,200 to 4,400 Hz is at least 12 dB weaker than both the pitches below and those above. For speech, each of the 36 characters was laid on every place of every knock.
- **Run:** `knocks.py` and `knock_steps.py` in `analysis/mnat-round11/`
- **Result, gap:** 0 of 33 knocks have it, against 100 of 100 voice clips and the full reading. The knocks become steadily weaker with rising pitch: the part above the supposed gap is 10 to 17 dB weaker than the part inside it in all but one. At the upper edge, near 4,800 Hz, the voice rises by 27 to 65 dB; the knocks change by −5.7 to +0.9 dB. A plain fall was very likely taken for one side of a gap.
- **What follows:** the knocks were not filtered as the voice was. That season 12 is the same microphone before the filter does not follow.
- **Result, speech:** no character reaches the highest score of 200 characters played backward (0.58 against 0.66).
- **Failed checks:** characters planted at the loudness of the knocks were found in only 34 of 40 cases, and 36 were asked. At a tenth of that loudness it was 30 of 40. A second measure, for any voice, found at most 5 of 40 and says nothing.
- **Control:** 0 of 19 noises of season 15 have the gap.
- **Added afterward:** the step at the edges, after the first table had been seen.
- **Could not see:** speech by another voice, and speech shorter than a character.
- **Raw results:** `CHECKS.txt`, `knocks.txt` and `knock_steps.txt` in `analysis/mnat-round11/`

### Season 12's repeats

Season 12 has knocking sounds, some of which seem to repeat. This test asked whether they are the same file or different cuts. Some are cuts of one recording, at slightly different places.

**Question:** are season 12's repeated knocks the same file, or different cuts of one recording?

- **Date:** December 23, 2026. **Status:** Repeated. Identical.
- **Inputs:** `NOISE`, season 12 and one clip of season 26.
- **Method:** compare every pair at every shift, over at least one second.
- **Run:** `python3 -I analysis/signals/s12_overlap.py NOISE`
- **Comparisons:** 561 pairs.
- **Result:** one pair at 1.000 with no shift, two more at 0.99 with a shift, and one at 0.92 where knocks were added.
- **Could not see:** changes of speed.
- **Correction, December 25, 2026:** the 34 sounds compared are the 33 of season 12 and one of the supposed season 26. The pair at 1.000 consists of that one and its equal in season 12. [[test-log-sound#is-speech-under-the-knocks-of-season-12|A later test]] found nine pairs over 0.9 among the 33.
- **Raw results:** `analysis/signals/season12_overlap.txt`

::evidence analysis/signals/s12_overlap.py | the test

### Season 20 against DELOCK

McSweepyPants found in 2016 that season 20 is DELOCK's sound cut in pieces. This test compared all 27 of its sounds with DELOCK. 26 fit, nearly all of them five seconds apart, and the next entry explains the last.

**Question:** are [[season-20|season 20]]'s sounds pieces of [[delock|DELOCK]]?

- **Date:** December 23, 2026. **Status:** Repeated. Two different scripts agree.
- **Inputs:** short videos, 173 of season 20, and DELOCK.
- **Method:** find the best place in DELOCK for each of the 27 sounds.
- **Run:** `python3 -I WORK/hunt/v20.py` (needs the videos). The order: in WORK/hunt/audio, `python3 -I s20.py`
- **Result:** 26 of 27 fit (0.90 to 1.00), 25 of them five seconds apart. `cd022736` does not (0.21), because it starts before DELOCK does: see the next entry. Use of the 27 is even: 34 for unevenness, where 26 is expected.
- **Could not see:** the source of the last one. Only DELOCK was searched here.
- **Raw results:** `v20.txt` and `h20.txt`, saved again

::evidence analysis/hunt/v20.py | the test

### Where season 20's 27th sound comes from

One of season 20's 27 sounds was not found in DELOCK. This test found that it starts 1.13 seconds before DELOCK does. Season 20 was therefore cut from a slightly longer recording than the one in DELOCK.

**Question:** one of [[season-20|season 20]]'s 27 sounds, `cd022736`, was not found in [[delock|DELOCK]]. Where is it from?

- **Date:** December 23, 2026. **Status:** Run once, step by step. `run.sh` was written afterward and has not been run from start to finish.
- **Inputs:** 173 short videos of season 20, and DELOCK. For the part DELOCK lacks, also the other 137 files in list `voice-in-long-videos`.
- **Method:** the criteria were written first. Slide the clip along DELOCK, also hanging over either end, whole and in eight pieces, in four pitch ranges, forward and backward. The 26 known slices are the control, and their best wrong places show what chance gives.
- **Run:** `bash analysis/season20-odd-clip/run.sh PYTHON WORK TMP` (needs the videos and the decoded sound)
- **Result:** it is DELOCK's opening. It starts 1.13 s before DELOCK, one five-second step before the first known slice. The last five of its eight pieces score 0.99 to 1.00, where chance gives 0.91 at most. The whole clip scores 0.88, against 0.43 for luck. All 26 known slices were found at their places. The five videos hold the same sound, byte for byte.
- **Also:** the clip holds about 1.2 s of sound that DELOCK lacks. Its first 1.1 s were found nowhere else (0.24 at most in DELOCK, 0.18 in the other files).
- **Second check:** `lead_check.py` takes the two middle seconds. They score 0.97 in the same place, and 0.37 at best anywhere else. Tomas F's copy of DELOCK gives the same numbers and lacks the opening too.
- **Why it was missed:** the older tests only tried places where the whole clip fits inside DELOCK.
- **Failed checks:** pieces this short cannot be placed in [[redloc|REDLOC]]: only 7 of 27 came out best where they belong. ([[test-log-soundtracks#was-redloc-made-from-a-longer-recording-than-delock|A later test]] asks only whether the expected place is among the best 1%, which holds for 20 of 26.) Left minus right cannot be used either. It finds at most 4 of the 26 known slices, because the two sides are nearly the same.
- **Could not see:** why DELOCK lacks the opening. Copies of the missing part at another speed, or in files not on the list, such as LOCUS and MOTH.
- **Raw results:** `CHECKS.txt` and `step0.txt` to `step4.txt` in `analysis/season20-odd-clip/`

### Do REDLOC and DELOCK use the same recording?

Listeners heard the same music in REDLOC and DELOCK. This test lined the two up. Eight pieces fit on one line to within 0.04 seconds, so they use the same recording.

- **Date:** December 23, 2026. **Status:** The search was run once. The fine timing was repeated.
- **Inputs:** [[redloc|REDLOC]] and [[delock|DELOCK]], without the voice. Controls: 28 pairs with RETIO, LOYAL and others.
- **Method:** the criteria were written first. Cut DELOCK from 40 s into eight 15-second pieces. Look for each in REDLOC at speeds from 1/4 to 4, up to 24 semitones up or down, forward and backward.
- **Run:** `python3 -I analysis/families/lock-links/sound.py`, then `sound_fine.py`
- **Result:** yes. All eight pieces lie on one line, within 0.04 s over two minutes. The whole stretch scores 0.264, against 0.185 for the best control and 0.123 elsewhere in REDLOC.
- **Failed check:** it did not find FFW's 2.8-second cleaned clip in REDLOC.
- **Could not see:** which record it is, or whether REDLOC was made from DELOCK itself.
- **Raw results:** `CHECKS.txt`, `sound.txt` and `sound_fine.txt` in `analysis/families/lock-links/`

### Was REDLOC made from a longer recording than DELOCK?
Likely. REDLOC follows DELOCK without drift from DELOCK's first second to its last ten, but it begins about three seconds earlier. The music that season 20 holds from before DELOCK's start fits there.

**Question:** does [[redloc|REDLOC]] drift against [[delock|DELOCK]], as mnat saw against the record, and was it made from the posted DELOCK or from a longer recording?

- **Date:** December 25, 2026. **Status:** run once; the placing of the early music repeated in six settings. The criteria were written first.
- **Inputs:** the sounds of REDLOC and DELOCK, and 27 clips of [[season-20|season 20]]
- **Method:** 33 pieces of DELOCK, five seconds apart, were looked for in REDLOC at 1.524 times the length and 8.4 semitones lower. The line was fitted on the pieces before 200 seconds. Then the 1.13 seconds that clip `cd022736` holds from before DELOCK's start were looked for at the place where the line puts them.
- **Run:** `redloc_path.py` and `redloc_before.py` in `analysis/mnat-round14/`
- **Result, course:** 31 of the 33 pieces are found clearly, and none is more than 0.04 seconds off the line, up to 262 seconds. REDLOC's time is 1.52417 times DELOCK's, plus 3.115 seconds. The drift of about 0.4 seconds that mnat found between the record and the video therefore does not arise between DELOCK and REDLOC.
- **Result, pitch:** slowing alone lowers a sound by 7.3 semitones, and 8.4 were measured. Speed and pitch were changed separately, as mnat states.
- **Result, beginning:** DELOCK's first sound falls at 3.12 seconds of REDLOC, which plays from 0. The early music of `cd022736` is expected at 1.39 seconds. This place is among the best 0.5% of all places (0.4 to 1.9% in six settings). Of 26 clips whose place is known, 20 reach the best 1%.
- **Against it:** the clip's own best place in REDLOC is at 5.3 seconds, slightly better (0.357 against 0.328). The 1.13 seconds that follow do not fit at their place.
- **Could not see:** what program changed the pitch, and whether the first three seconds of REDLOC hold more of the record. (Later: [[test-log-soundtracks#do-delock-and-redloc-play-this-recording-of-homesick-or-only-the-same-song|mnat's comparison with the record was repeated]].)
- **Raw results:** `CHECKS.txt`, `redloc_path.txt`, `redloc_before.txt` and `redloc_before6.txt`

### Do DELOCK and REDLOC play this recording of Homesick, or only the same song?
Yes, both play this recording. DELOCK and REDLOC keep the timing of the record by Bailey's Lucky Seven to a few hundredths of a second, in parts of the videos that had not been used to find the place. Three other bands' records of the same song never do. mnat identified the recording by measurement first, on December 24, 2026, after Freezepond had recognized it by ear in 2020.

**Question:** do [[delock|DELOCK]] and [[redloc|REDLOC]] play the recording of "Homesick" by Bailey's Lucky Seven, or only the same song? mnat had [compared both with the record](https://github.com/MaheshNat/unfavorable-semicircle). In this project [[test-log-soundtracks#are-season-21s-three-tones-a-stretched-piece-of-delock|two earlier tries]] had not found the record's speed in DELOCK.

- **Date:** December 26, 2026. **Status:** run once on each video. The criteria were set from made examples and controls and written down before DELOCK was compared. They were kept unchanged for REDLOC after its own made examples, when DELOCK's result was known. mnat's figures were known and were used only to choose the range of the search.
- **Inputs:** DELOCK and REDLOC; one transfer of the record by Bailey's Lucky Seven (Internet Archive, gbia0198919b); "Homesick" by the Hollywood Dance Orchestra, the Velvetone Dance Orchestra and Paul Whiteman; 16 other dance records.
- **Method:** the notes were compared in 72 bands, each half a semitone wide. A straight line between video time and record time, and the pitch, were fitted on the first 100 seconds of the video, separately for every record and in its favor. Both were then fixed. The rest of the video was cut into pieces of 10 seconds of the record's time, one every 5 seconds, and each was looked for in the whole record.
- **Criteria:** at least 60% of the pieces have their best place within 0.15 seconds of the line; the scatter about a line is at most 0.04 seconds; the likeness on the line exceeds that at every place 0.5 to 20 seconds away by at least 0.05. The record must meet all three and no other candidate may.
- **Run:** `run_controls.sh`, `real.py`, `measure.py`, `weak.py` and `ends.py` in `analysis/delock-record/`
- **Made examples:** 19 other records were altered like a second transfer, changed in pitch and tempo separately, overloaded, mixed with noise and compressed. The right record was found in 58 of 58 cases, down to a likeness of 0.110. None of 52 wrong candidates passed: 12 other bands' versions of the song, 24 other records and 16 records played backward.

| | Pieces on the line | Scatter | Likeness on the line | Excess over displaced places |
| --- | --- | --- | --- | --- |
| Criterion | 60% | at most 0.04 s | | 0.05 |
| Made examples, 58 | 93 to 100% | 0.000 to 0.015 s | 0.11 to 0.51 | 0.09 to 0.46 |
| **DELOCK, Bailey's Lucky Seven** | 11 of 13 | 0.030 s | 0.184 | 0.156 |
| **REDLOC, Bailey's Lucky Seven** | 18 of 21 | 0.037 s | 0.114 | 0.096 |
| Three other bands' "Homesick" | 0 | 0.078 s or more | at most 0.011 | none above 0 |
| 16 other records | 0 | not meaningful | at most 0.012 | none above 0 |
| The record played backward | 0 | not meaningful | none | none |

- **Result, DELOCK:** 4.35 semitones lower and 0.998 times as long as the same passage of the record, so at practically the same tempo. It begins at 4.6 seconds of this transfer and ends at 178.0. The music on the transfer ends at about 179 seconds, so DELOCK lacks the opening and about the last second.
- **Result, REDLOC:** 12.75 semitones lower and 1.521 times as long. It begins at 2.6 seconds of the transfer and ends at 181.4, which is after the end of the music. Slowing alone would lower it by 7.3 semitones.
- **Drift:** over the whole length the pieces lie within 0.14 seconds of a straight line, except one weak piece of DELOCK that was left out. Leaving out weak pieces, both videos leave the line at the same places (correlation 0.72; 0.04 with the weak pieces). The cause therefore lies between this transfer and the common source of the videos, for example in the turntable. The scatter is several times that of the made examples, and in REDLOC the criterion is met only narrowly.
- **Weak stretches:** DELOCK is barely like the record at about 75 to 80 and 95 to 100 seconds of the video, although it resembles REDLOC there as much as elsewhere (0.33). These stretches are in the loudest part of the record. At 75 seconds DELOCK fits the record's own repeat, 21.6 seconds later, better (0.19 against 0.00). Damage in this transfer, a different transfer as the source, or an alteration of the source would all explain this; the test does not decide. The spelled phrase is the only other sound known. The likeness does not fall where it is heard.
- **Failed checks:** none of the criteria. The beginnings of single notes, compared directly, hardly distinguished right from wrong in the made examples, so no criterion was set for them.
- **Could not see:** which transfer was used. Only one is held; mnat also compared a second one, gbia0469872b. A second take by the same band is not held either, but it would have to keep the same tempo to about 0.1 seconds over nearly three minutes. The judged parts had not been compared with the record by this project, but mnat had scored most of them.
- **Raw results:** `CHECKS.txt`, `controls-D.tsv`, `controls-R.tsv`, `real-D.tsv`, `real-R.tsv`, `measure-D.txt`, `measure-R.txt`, `weak.txt` and `ends.txt`

::evidence analysis/delock-record/CHECKS.txt | criteria, controls and results
::evidence analysis/delock-record/real-D.tsv | DELOCK against 21 candidates
::evidence analysis/delock-record/real-R.tsv | REDLOC against 21 candidates

### Is QUOT's sound a file or text played as sound?

QUOT's very low sound ends where a sound of 100 numbers a second would end. This test found that the numbers are characters of a text, but not what the text says, which was [[test-log-soundtracks#what-does-the-text-in-quots-sound-say|read later the same day]].

**Question:** is the sound of [[quot|QUOT]] a file or text played at 100 numbers a second?

- **Date:** December 23, 2026. **Status:** Run from start to finish. The letters were averaged by a second script, which uses the same reading.
- **Inputs:** QUOT. Comparisons: [[fend|FEND]] 12, noise with QUOT's spectrum, and QUOT's text played again as 8-bit, 16-bit and 24-bit sound (all but FEND made by this project). [[per|PER]] for one extra question.
- **Method:** the criteria were written first, after one look at the wave. Undo the filter of the Opus encoder, and set the scale by the clipped tops. Then look for a rate at which the values prefer certain heights and the repeats lie whole steps apart.
- **Run:** `quot_read.py`, then `figure.py`, in `analysis/quot-sound/`. About 6 minutes.
- **Result:** 100 values a second. The 1,038 values gather at 13 heights, which are line feed, return, space and the letters D E a b c i n o s t. 96.6% of the values are text characters.
- **Second look:** `lead_lines.py` finds that 68 of 85 lines consist of one group of three seen characters, repeated 1 to 25 times, and another, repeated 1 to 22 times. From about 7.7 s the numbers of repeats run 1 and 2, 1 and 1, 2 and 1, again and again.
- **Failed checks:** the repeats did not meet their criterion (0.080, limit 0.05) until steady tones were left out more strictly, a change made afterward (0.002). The controls gave back 91 to 93% of the characters, where 95% was asked.
- **Could not see:** whether every character is heard, or only every second or third. The return and the line feed never appear together, which suggests the latter.
- **PER:** not a loop. Its loudness pulses every 1.71 s (0.65). The wave's repeat at 1.82 s is weak (0.32).
- **Raw results:** `CHECKS.txt`, `quot_read.txt`, `characters.txt` and `lead_lines.txt` in `analysis/quot-sound/`

### What does the text in QUOT's sound say?

QUOT's sound was known to be text, but only scattered letters could be read. It says "Estab Discon" about 300 times; where the phrase comes from is not known.

**Question:** which text gives the letters read from [[quot|QUOT]]?

- **Date:** December 23, 2026. **Status:** Repeatable. The main steps were run twice.
- **Inputs:** [[quot|QUOT]], and 10 seconds each of eleven other low sounds. Comparisons: 200 random orders of the same letters, and sounds made by this project in three layouts.
- **Method:** the criteria were written first, but after the idea, which came from the earlier reading. Lay the 1,038 values along the text, four characters to a value, with or without a line end after each copy. Then measure the small fraction that the unseen character before each seen one should add.
- **Run:** `quot_text.py`, `layouts.py`, `hidden.py`, `rivals.py` and `places.py` in `analysis/quot-text/`, in that order, each with `VIDEO EMPTYFOLDER`
- **Result, text:** 97.7% of the values fit within 1. The cost is 797, against 4,108 for the best random order.
- **Result, layout:** the fraction follows the character before (0.90 ± 0.13, where 1 is expected) and not the one after (0.03 ± 0.09). That is 16-bit stereo with one side kept, or 32-bit, low byte first.
- **Second check:** E has the fraction 0.48 after n and 0.11 after a line feed. The text predicts 0.43 and 0.04.
- **Third check:** `lead_every_fourth.py` fits nothing. It writes the text with two, one and one copies a line, keeps every fourth character, and compares the result with 265 letters read before the text was known. 94.3% agree. Keeping every character, or every second, third or fifth, gives 11 to 19%. The letters in the order in which they are heard, `taDionEsb sc`, give 49% at best. All 13 returns stand after `Ebs` and all 39 line feeds after `s c`, as the text requires.
- **Failed checks:** comparing the whole wave could not separate the layouts. The three layout controls each came out nearest to the right one, but with errors of 0.3, too large for the mark.
- **Other videos:** none passed the same reader. This is weak evidence: compressed copies of QUOT, made by this project, peaked at a fifth of the true rate and did not meet the criterion too.
- **Could not see:** the source of the phrase, and 14 short places where the text differs. The phrase was not found in five web searches or in the project's files.
- **Raw results:** `CHECKS.txt`, `text.txt` and the other `.txt` files in `analysis/quot-text/`

### Is DELOCK's loudness modulated at 61 Hz?
No. DELOCK has no steady modulation at 61 Hz; one of 4% or more would have been found. RELOCK, a video with a similar name, does have one at 61.000 Hz.

**Question:** on December 25, 2026, Suspects reported an amplitude modulation of 61 Hz on [[delock|DELOCK]], a regular change of loudness 61 times a second. Is it there?

- **Date:** December 25, 2026. **Status:** run once.
- **Inputs:** DELOCK, REDLOC, RELOCK, UPRIGHT and the 173 clips of season 20.
- **Method:** the loudness was followed in three bands from 300 to 8,000 Hz and its rhythms measured from 60 to 62 Hz. A modulation had to stand 10 times above the usual strength nearby and keep its place within 0.1 Hz in half of the 10-second windows, in two bands.
- **Run:** see `commands.txt`.

| Sound | Strongest place, 60 to 62 Hz | Times the usual strength | Windows that agree |
| --- | --- | --- | --- |
| DELOCK | 61.99, 60.31 and 60.42 Hz in the three bands | 2.5 to 3.8 | at most 4 of 17 |
| RELOCK, 1:00 to 4:00 | 61.000 Hz in all | 11.5 to 144 | 13 to 18 of 18 |
| REDLOC | 60.14 to 61.99 Hz | 2.7 to 2.9 | at most 8 of 27 |
| UPRIGHT, 12 seconds | 60.63 to 61.56 Hz | 2.1 to 2.5 | |
| Season 20, added up | 60.33 to 60.46 Hz | 1.1 to 1.4 | |

- **Result:** the bass and the whole sound of DELOCK show none either (2.5 and 3.5 times; added later). REDLOC, which has the same recording 1.524 times slower, has none at the corresponding 39.4 to 40.7 Hz.
- **Control:** a modulation of 4% at 67 Hz added to DELOCK passes the mark (16.9 and 12.0 times in two bands). One of 3% passes in one band only.
- **Failed checks:** none.
- **Could not see:** a modulation weaker than 4%, or one that lasts only a few seconds. The record of 1922 was not compared in this test. Which file or part Suspects measured is not stated; a confusion with [[relock|RELOCK]] is possible but not shown.
- **Raw results:** `CHECKS.txt`, `envelope.txt` and `later.txt` in `analysis/skill-share/`

::image analysis/skill-share/delock-relock-61.png | Rhythms in the loudness of DELOCK, of DELOCK with an added modulation of 4%, and of RELOCK. Drawing by this project

## Second channel: other videos

### Does WINGSET hold LONE's short tones, and how was its own tone made?
LONE's tones do not occur in WINGSET. WINGSET's pauses keep one beat to 2:02 and very likely to the end, and its tone of 215 Hz was very likely once stored at 2,400 values a second.

**Question:** do the short tones of [[lone|LONE]] return in [[wingset|WINGSET]], posted the day after, does WINGSET's beat last to the end, and what are the faint lines beside its tone?

- **Date:** December 24, 2026. **Status:** run once. Criteria were set beforehand for the tones and the first test of the beat, not for the beat by parts nor for the lines.
- **Inputs:** WINGSET's WebM and MP4 files, and LONE's WebM file.
- **Method:** the tones of 2,000, 3,170 and 5,070 Hz are looked for by pitch, height and duration. The pauses are folded at every beat, with the loudness from 300 to 3,000 Hz. The lines are measured in the pauses and compared with a tone made by this project at 2,400 values a second, with straight lines between the values.
- **Run:** `measure.py`, `beat2.py` and `pairs.py` in `analysis/wingset-page/`; each names its command.
- **Result, LONE's tones:** absent. The rule responded at 5,070 Hz in seven pauses, because of a line at 5,016 Hz that belongs to WINGSET's own tone.
- **Result, beat:** 1.911 seconds from 0:02 to 1:15 and from 1:15 to 2:02, and 1.894 in the short last part, which begins 63.04 beats after the pause at 0:02. From 1:15 to 2:02 the pauses are only shorter.
- **Result, lines:** pairs stand 215 Hz below and above each multiple of 2,400 Hz, in both files. The tone made by this project gives the same pitches and the same decrease. WINGSET's lines are 6 to 8 decibels weaker than those of that tone, which is unexplained.
- **Second check:** `coordinator_check.py`, separate code, finds the beat at 1.911, 1.913 and 1.900 seconds in three parts of the sound; in each, none of 840 other beats does better. In the quietest moments the lines rise above their surroundings by 0.9 decibels in the middle case, against 0.7 at most for 112 other multiples. This second result is weak by itself. A first form of it, which included the noise, could not decide.
- **Controls:** LONE's tones, added to WINGSET at a quarter of their height, were found at 38 to 40 of 40 places.
- **Failed check:** the first test of the beat did not meet its criterion in the last part (7.3%, where 5% was needed).
- **Could not see:** tones weaker than a quarter of their height in LONE; pieces of noise under 8.2 seconds that return.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/wingset-page/`

### When do the pulses in FOLD's sound come?

The middle of FOLD's sound has 16 pulses. Twelve of the 15 intervals between them are 1.111 seconds, and three are shorter. The noise that follows has a cycle of the same length.

**Question:** how many pulses does the sound of [[fold|FOLD]] have, how far apart are they, and does the noise after them repeat?

- **Date:** December 24, 2026. **Status:** repeatable. No criteria were written beforehand.
- **Inputs:** FOLD's saved video.
- **Method:** the pulses are found as places where the slow movement of the wave rises far above its resting height of −0.96. The noise from 0:24 on is compared with itself at a delay.
- **Run:** `python3 -B analysis/fold-page/sound.py`
- **Result, pulses:** 16, from 5.31 to 21.06 seconds. The intervals are 1.111 seconds, except before pulse 6 (0.691), pulse 10 (0.754) and pulse 15 (0.975).
- **Result, noise:** the slow movement scores 0.78 against itself after 1.11 seconds, 0.76 after two cycles, and 0.04 after 2.00 seconds.
- **Second check:** `coordinator_check.py`, separate code that uses only the loudness, finds the same 16 starts, each within 0.02 seconds.
- **Could not see:** whether the pulses continue beneath the noise.
- **Raw results:** `sound.txt` and `coordinator_check.txt` in `analysis/fold-page/`

### Do WINGSET and RETIO change in time with their sound, and what is in LIMIT?

This test asked whether two pictures change in step with their sound; neither does. It also listed the 24 sounds in LIMIT and found that the first six return at the end, in the same order and with the same gaps.

- **Date:** December 23, 2026. **Status:** Repeated. Run twice from the start, same results.
- **Inputs:** the WebM copies of [[wingset|WINGSET]], [[retio|RETIO]] and [[limit|LIMIT]] in `one-offs/second-channel/`, and the 2016 lists by symstym and tomasfra.
- **Method:** find the frame of every picture change. The marks for the sound were then written, before any was decoded. Find the two strongest sound starts per second, and average the distance from each change to the nearest. Compare with the same changes slid around the video by every other number of frames. For LIMIT, list every stretch above the silence and compare all 276 pairs as waves.
- **Run:** `bash analysis/flash-timing/run.sh WORK PYTHON`, about 90 seconds
- **Result:** symstym's 43 stretches are exact. 49 of tomasfra's 56 changes are in the copy held here, at the same frames. Neither video follows its sound: 67% of shifts did as well or better for WINGSET and 16.5% for RETIO (needed: under 5%). LIMIT has 24 sounds, and the first six come back 2,317.2 seconds later.
- **Extra tests:** loud spots (both), beats and tomasfra's own list (RETIO). All no.
- **Later result:** counted channel by channel there are 27. Number 16 is four sounds, and [[test-log-soundtracks#does-limits-sound-12-return-on-the-left-side-of-sound-16|its left side likely repeats number 12]].
- **Failed checks:** no pair in LIMIT reached the wave match of 0.5 set for "same recording" (best 0.32). The repeat rests on equal lengths, equal spacing and spectrogram matches of 0.86 to 0.94, a check added afterward. WINGSET had no bursts to test. RETIO's beat was weak.
- **Second check:** `lead_check.py`, written separately, looks for LIMIT's first six sounds anywhere in the last nine minutes. See `lead_check.txt`.
- **Could not see:** a link in only a few of the changes, a delay that varies, or LIMIT sounds repeated at another speed.
- **Raw results:** `CHECKS.txt` and the `.txt` and `.tsv` files in `analysis/flash-timing/`

### Is UPRIGHT's sound taken from DELOCK, REDLOC or RELOCK?
It was not found in any of the three. The search names the right place for pieces of REDLOC in DELOCK, which an earlier one missed. A copy as badly distorted as REDLOC could still have been overlooked.

**Question:** [[upright|UPRIGHT]]'s picture holds the first three seconds of [[delock|DELOCK]]. Does its sound come from DELOCK as well, or from its relatives [[redloc|REDLOC]] and [[relock|RELOCK]]? Lukidot had noted that its start is like sounds in DELOCK. mnat asks whether UPRIGHT was made from DELOCK or from a shared original ([findings](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/series.jsonl), December 25, 2026).

- **Date:** December 25, 2026. **Status:** run once. The criteria were written first. The numbers of comparisons were reduced for time before any of their results was seen.
- **Inputs:** the four soundtracks, and six others for comparison.
- **Method:** the notes of UPRIGHT's 12 seconds were laid on every place of the other sound, at 1/8 to 8 times the speed, up to 24 semitones higher or lower, forward and backward. The score is the best agreement divided by its usual spread. The limit is the highest score of 12 searches that can only succeed by chance: UPRIGHT in six other soundtracks, and UPRIGHT with its seconds shuffled in DELOCK. A find also asks that both halves of UPRIGHT name the same speed, pitch and place.
- **Run:** `up20.py` in `analysis/mnat-round20/`; see `commands.txt`

| UPRIGHT in | Whole | First half | Second half |
| --- | --- | --- | --- |
| DELOCK | 8.99 | 8.19 | 6.50 |
| REDLOC | 7.67 | 6.76 | 6.48 |
| RELOCK | 9.31 | 10.21 | 9.46 |
| Limit, from chance | 9.83 | | |

- **Result:** in no case do the halves agree. In RELOCK the first half passes the limit, but it fits backward and the second half forward. The best place in DELOCK is also named by a shuffled copy of UPRIGHT (8.75), so it is chance.
- **Control:** three pieces of 12 seconds from REDLOC were each placed correctly in DELOCK, 1.48 to 1.54 times slower and 8.5 semitones lower. Twelve pieces of DELOCK, changed in speed and pitch, overloaded and laid under UPRIGHT's rumble by this project, were all found (11.70 to 27.70).
- **Fault in the run:** the comparison by chance was started twice, and the second start emptied the table of the first. The step with the twelve pieces was therefore given a limit of 8.34. The limit from the complete table is 9.83. All twelve pieces pass it, and they were not run again.
- **Could not see:** a copy as distorted as REDLOC. Two of its three pieces score 7.77 and 8.22, under the limit, although their place is right. All made pieces came from DELOCK, so the result is weaker for REDLOC and RELOCK.
- **Raw results:** `CHECKS.txt` and `up20-*.txt` in the same folder

### Do WINGSET, LANYARD, UPRIGHT and BRING have a steady beat, and does it follow the picture?
WINGSET has a beat of 1.91 seconds through its whole length ([[test-log-soundtracks#does-wingset-hold-lones-short-tones-and-how-was-its-own-tone-made|the last third]] was settled by a later test), and LANYARD a bass pulse of two thirds of a second. Neither follows the picture. BRING has no steady beat.

**Question:** does the loudness of these unidentified sounds come and go at a steady rate, as in music or a loop?

- **Date:** December 24, 2026. **Status:** run once. The marks for the beat were written before the first run.
- **Inputs:** the saved copies of [[wingset|WINGSET]], [[lanyard|LANYARD]], [[upright|UPRIGHT]] and [[bring|BRING]]; LONE, RETIO, HULL and LOVE for comparison.
- **Method:** the loudness in steps of 10 milliseconds was compared with itself 0.3 to 8 seconds later. A beat had to be the same in each third of the sound. For LANYARD the bass alone was then used.
- **Run:** `beat.py`, `pulse.py` and `steps.py` in `analysis/least-known/`, each with `python3 -B`
- **Result, WINGSET:** 1.91 seconds (likeness 0.49), still in step after 40 beats. The last third does not meet the criterion. *Later result:* with the loudness from 300 to 3,000 Hz alone, [[test-log-soundtracks#does-wingset-hold-lones-short-tones-and-how-was-its-own-tone-made|the pauses keep the same beat to the end]]. The 42 changes of its square do not fall at a fixed place in the beat (p 0.36).
- **Result, LANYARD:** 0.6666 seconds, or 90 a minute, still in step after 80 pulses (0.29). The changes of the picture do not follow it. [[test-log-pictures#do-lanyards-pictures-change-at-a-fixed-distance-return-or-follow-the-sound|A later test]] on a better copy of the picture found no link either. *Later result:* up to 0:32 [[test-log-pictures#is-lanyards-picture-a-loop-of-80-frames-and-does-its-sound-have-groups-of-five-beats|two of every five beats are louder]], as mnat's period of 3.333 seconds says.
- **Result, UPRIGHT:** a pulse of 0.35 seconds in the last third only. Its picture moves 15 times a second: 97 of 102 larger changes fall on even frames. In HULL 30 of 33 fall on odd frames.
- **Could not see:** beats slower than 8 seconds, and tunes.
- **Raw results:** `beat.txt`, `pulse.txt` and `steps.txt` in the same folder

### What was done to LIMIT's second copies?

LIMIT's first six sounds return at the end, but not as exact copies. This test tried to find what had been done to them. No single change explains it; they were probably made a second time and not copied.

- **Date:** December 23, 2026. **Status:** Run twice, same results.
- **Inputs:** both copies of [[limit|LIMIT]] in `one-offs/second-channel/`. The MP4 holds only sounds 1 to 3.
- **Method:** the criteria were written first. Line up each of the six pairs and measure how much of copy 2 is left over. Fit one change on pairs 1, 3 and 5, and try it on 2, 4 and 6. It had to explain half the difference on each. The MP4 against the WebM shows what compression alone does.
- **Run:** `bash analysis/limit-copies/run.sh EMPTYFOLDER PYTHON`, about 6 minutes
- **Result:** no single change that was tried explains it. Compression leaves 1.0 to 1.5% over; the second copies leave 99.5% or more. Speed, steady drift and one filter explain 0.4% at most. Loudness is the same within 1 dB in every third-octave.
- **Extra test:** the copies agree slightly better every 2,048 samples, in both halves of the pairs. That suggests an effect that works in blocks. MP4 against WebM does not show it.
- **Failed checks:** "made again with random phases" did not pass its mark. The waves are a little more alike than wrong places are, also in a fairer comparison added afterward (45 of 120 bands, 12 allowed). The beat's best line-up was not as sharp as the mark (0 of 6).
- **Could not see:** which program, speed changes over 1%, filters longer than 100 ms, or several changes at once. Speed was tested on 40 to 400 Hz only.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/limit-copies/`

### Is there a whistle in LANYARD, and does another soundtrack have it?
It is there from beginning to end, but it is a narrow band of noise and not a tone. Its loudness follows the beat, and no other soundtrack has it.

**Question:** mnat names a whistle of 2,735 Hz in [[lanyard|LANYARD]] (`yt2_recover_hull_lanyard_crimp_and_wingset_signal_anatomy`, published on December 25, 2026). When is it there, does it carry a pattern, and does another soundtrack have it?

- **Date:** December 25, 2026. **Status:** run once.
- **Inputs:** both copies of LANYARD, and 140 other soundtracks, the first ten minutes of each.
- **Method:** criteria were written first; those for the wave and for noise were added after the first run. Loudness and pitch were measured every 0.05 seconds and compared with themselves 0.15 to 6 seconds later, against 500 shuffled orders.
- **Run:** `whistle.py`, `whistle2.py` and `others.py` in `analysis/mnat-round12/`
- **Result, presence:** the highest place is 2,733 Hz, 17.9 decibels above its surroundings, in all 17 pieces of five seconds between 2,724 and 2,752 Hz. It stops only in the known pauses.
- **Result, kind:** the band is 29 Hz wide. Its loudness varies like that of filtered noise (1.83; noise 1.80, a wavering tone 1.00).
- **Result, pattern:** the loudness resembles itself most after 3.35 seconds in the first half (0.36, shuffled 0.18 at most) and after 0.70 in the second (0.31 against 0.20). These are the five beats and the single beat already known. No other pattern was found.
- **Result, no loop:** the wave itself does not return after any distance from 0.3 to 14 seconds (0.09 at most, 0.3 asked).
- **Result, other soundtracks:** none. CRIMP's right side has a tone at 2,733 Hz, but it is one of a comb of tones, two in every 50 Hz.
- **Failed checks:** the same distance in both halves was asked. A planted swing of 3 decibels every 0.9 seconds was not found, because the beat covered it, so a weak pattern would be missed.
- **Could not see:** the source of the noise.
- **Raw results:** `CHECKS.txt`, `whistle.txt`, `whistle2.txt` and `others.txt` in the same folder

::image analysis/mnat-round12/lanyard-band.png | Left: the band in the mean spectrum. Right: how much the loudness of the band resembles itself some time later

### Do the exact returns in DIAGONAL's sound show a file, or music with a beat?
Neither is shown. The exact returns of long rows, which an earlier test took as evidence of a computer file, are no more than chance gives: 42 were counted, and lists that share only the sound's short habits have 91 in the middle of 40 tries. Without them, their distances say nothing about a beat. One short record near the end is a true copy, 4,367.00 values later. That the sound is a file is therefore likely at most, and not very likely.

**Question:** the sides (high or low) of the 168,449 values in [[diagonal#the-sound|DIAGONAL's sound]] return exactly over up to 204 values. Do the distances share a beat, as in music made of repeated samples, or not, as in a file?

- **Date:** December 25, 2026. **Status:** run once. The criteria were written first. The first criterion failed in its controls and was replaced; the test against chance was added after the distances had been measured.
- **Inputs:** `one-offs/second-channel/♐DIAGONAL-9m3XuGbURi4.webm`; pieces of SQEN, WINGSET, LANYARD and LOVE; programs and pictures held for earlier tests. No program was run.
- **Method, beat:** every exact return with at least 20 changes of side was listed. For steps of 2,000 to 44,100 values, in tenths of a value, the share of the distances of 1,000 values or more within 3 values of a multiple was counted, and compared with 100 sets of random distances.
- **Method, chance:** 40 lists of the same length were drawn, in which the chance of each next side depends only on the 12 sides before it, as counted in DIAGONAL.
- **Run:** in `analysis/diagonal-file/`: `music.py`, `grid.py`, `markov.py`, `outside.py`; the commands are in `commands.txt`
- **Result, beat:** 0.06 of DIAGONAL's 33 distances lie on the best step. Random distances reach 0.08 in the middle and 0.12 at most.
- **Result, chance:** DIAGONAL has 42 returns, and all 40 lists have at least as many (middle 91, highest 203). Its longest return has 130 changes. The lists reach 86 in the middle and 135 at most, and two of 40 reach 130. The returns lie almost wholly in the groups in which the sides go high, high, low, where little varies.
- **Result, true copy:** eight crossings of the wave near value 159,471 return at 163,838 with equal spacings, within 0.05 values, and part of them stands 4,367.00 values earlier as well. Among 7,126 rows of eight crossings outside the groups no other pair agrees. Between these records the sound is silent.
- **Control, beat:** six pieces of music were made from repeated samples, slowed 55 times, overloaded and saved as Vorbis. Five had enough returns, and all five lie wholly on a step (1.00). Of 20 files 18 lie at chance and two, both pictures, between the marks.
- **Rival:** a true copy after a whole number of values fits a file and also a sample played twice. It decides nothing alone.
- **Corrects:** [[test-log-soundtracks#is-diagonals-sound-a-known-soundtrack-or-a-file-played-more-slowly|the earlier test]], which compared the returns with four overloaded recordings. Those have no groups of high, high, low, so they were no equal control. What still speaks against a recording: those groups, which keep a period of 3 values over more than 500 values and are absent in the four recordings (7.0% of DIAGONAL's values, 0.0% of theirs).
- **Failed checks:** the first mark for a beat passed two of five files, because short distances fit every long step. Outside the groups DIAGONAL's longest return has 45 changes, where the 40 lists reach 40; this passes the mark as written, but the row is 520 low values and the beginning of a group, and is not counted as a copy.
- **Could not see:** a beat in music whose samples do not return exactly, or are placed unevenly.
- **Raw results:** `CHECKS.txt`, `music.txt`, `grid.txt`, `markov.txt` and `outside.txt` in the same folder

### Which kind of file could DIAGONAL's sound be, and is it one of the files held?
The kind of file is not known, and none of the files searched matches. The sides do not come from a plain picture with 24 bits a pixel: no row length was found, and the pattern high, high, low shifts its place, which it does not do in such pictures. The sides were laid on 10,213 files, 18.3 gigabytes, in seven number formats, forward and backward, without a match.

**Question:** if [[diagonal#the-sound|DIAGONAL's sound]] is a computer file, which kind is it, and is it among the files this project holds for other tests?

- **Date:** December 25, 2026. **Status:** run once. The criteria were written before each step; the tests of shifts were added after a look at the values and are dated in `CHECKS.txt`.
- **Inputs:** the 168,449 sides of [[test-log-soundtracks#is-diagonals-sound-a-known-soundtrack-or-a-file-played-more-slowly|the earlier test]], 13.5% high; 10,213 files fetched for tests of LOCK, LOCUS, BRINE, BRILL 49999, BROAD, HULL, GOLDEN, CULLET and others. They include Hearthstone's programs, demo data of Doom 3, the player of Unity 4.6.5, Command & Conquer 3, Blender, Unreal's starter content and Shotcut. The files were only read, and no text in them was looked at.
- **Method, kind:** each file was read as bytes, signed bytes, and numbers of 16, 24 and 32 bits, and cut at the level that leaves 13.5% high. Compared were the share of values in rows of high, high, low, the changes of side, the long low runs, the longest high run, the returns, and the number and spacing of the groups.
- **Method, picture:** row lengths from 1,000 to 20,000 values were compared with 200 lists whose blocks of 1,000 values were mixed. Then the place of the low value among the three was followed inside each group.
- **Method, search:** six pieces of 16,384 sides were compared with the ranks of the file's values, so that no level has to be guessed and single errors do no harm. A find needs two pieces at their right distance.
- **Run:** in `analysis/diagonal-file/`: `stats.py`, `nearest.py`, `rows.py`, `grammar.py`, `tga.py`, `search.py` and `judge.py`; the commands are in `commands.txt`
- **Result, structure:** 22 groups of high, high, low, 130 to 1,275 values long, begin 5,393 to 8,312 values apart (middle 6,180), except the last, 20,069 after the one before. Isolated high values and high runs follow each group. The spacing is never the same.
- **Result, kind:** of 52,046 windows of 4,475 files none agrees in all points. Groups as common as DIAGONAL's stand in 106 windows, 104 of them of pictures. The nearest window is a 24-bit picture of Doom 3, at 0.21, where 0 is alike and the middle of all pictures is 3.4; the nearest program has 0.70.
- **Result, picture:** no row length passes. The best is 6,190 values, at 0.090, where the mixed lists reach 0.125. In 234 steps from one unbroken piece to the next the low place stays 130 times, moves by two 98 times and by one 6 times. In 20 windows of plain 24-bit pictures it stays 2,749 times and moves 5 times. The commonest insertion is two high values alone, 55 times. The list thus looks like elements of three values, high, high, low, with elements of two values, high, high, among them. No format with this habit was found among the files. Since no row length exists, no picture was drawn.
- **Result, search:** no file has two pieces at their right distance. The highest likeness of a single piece is 0.49, in a web library of Java; pieces whose blocks of 400 sides were mixed reach 0.37. In 42 files with many such places the search was repeated with every place listed, with the same result.
- **Control, search:** pieces of eight files, slowed 55 times, overloaded and saved as Vorbis, were found again: 48 of 48 pieces at the right place, at 0.43 to 0.85.
- **Control, rows:** all 11 pictures with a known row returned it or a multiple. The test alone does not prove a picture, because 10 of 12 programs pass it too.
- **Chance match:** a likeness of 0.25 to 0.5 in one piece, without a second piece at the right distance. It comes from long low stretches that both have in common; one level then explains no more of the sides than "always low" does.
- **Failed checks:** the first mark for a find asked that 95% of the sides follow from one level. The planted cases themselves give 85 to 98%, because the slowing smooths the values, and the mark was replaced before the search.
- **Could not see:** content packed inside installers and other compressed files, of which only Blender's were unpacked; Silverlight and Hearthstone data that are not held unpacked; a file with several values joined to one, as when two sides of a stereo sound are averaged; and the levels themselves.
- **Raw results:** `CHECKS.txt`, `stats-show.txt`, `nearest.txt`, `rows.txt`, `grammar.txt`, `tga.txt`, `search-planted.txt` and `judge.txt` in the same folder

::image analysis/diagonal-file/groups.png | DIAGONAL's sound around 21 of the 22 groups, one line for each. Orange is the pattern high, high, low; what follows differs from group to group. Drawn by this project

### Is DIAGONAL's sound a known soundtrack or a file, played more slowly?
**Later result, December 25, 2026:** the exact returns are [[test-log-soundtracks#do-the-exact-returns-in-diagonals-sound-show-a-file-or-music-with-a-beat|no more than chance gives]], so the file is likely, not very likely.

Not the values, but on which side of the middle each one lies can be read, and this shows no recording but likely a computer file. The same row of 204 values, with 130 changes of side, stands at two places 38,200 values apart, and long stretches repeat every 3 values. In no soundtrack held was the sound found at 8,000, 11,025, 22,050, 44,100 or 48,000 values a second, forward or backward, as far as they were searched.

**Question:** the loud sound of [[diagonal#the-sound|DIAGONAL]] changes in step with 802.109 ticks a second. Can its values be read, and is it a known soundtrack played 55 times slower?

- **Date:** December 25, 2026. **Status:** run once in its final form. The criteria were written first; the test of repeats was added after a look at the values, and the search was changed four times on planted sounds before it was used on DIAGONAL.
- **Inputs:** `one-offs/second-channel/♐DIAGONAL-9m3XuGbURi4.webm`, 0:00.01 to 3:30.02; the 581 soundtracks of `analysis/side-difference/list.tsv`, without DIAGONAL itself.
- **Method, reading:** models of three ways of slowing (values held, straight lines between values, smooth curves) were made from three sounds, overloaded and saved as Vorbis. With straight lines every short pulse must contain a tick. Then the side of the wave, high or low, was read once a tick: 168,449 values, 13.5% high.
- **Method, search:** four pieces of 32,768 sides were laid on each soundtrack, forward, backward, and as a control with blocks of 400 sides in another order. A find must have three of four pieces above the highest mixed piece, as far apart as in DIAGONAL.
- **Run:** in `analysis/sound-leads/`, with torch and a graphics card for the search: `python -B diag_ticks.py WORK`, `python -B diag_file.py WORK`, `python -B diag_search.py WORK planted`, then `all` and `long`, and `python3 diag_judge.py TABLE > diag_judge.txt`; WORK is an empty folder
- **Result, slowing:** neither held values nor straight lines. The best place in the tick lies in only 70% of the 5,538 short pulses, where straight lines ask for 99%. The curve was smooth and was overloaded after the slowing. The heights of the values are therefore lost, apart from their side.
- **Result, file:** 17,110 changes of side, with exact repeats at whole numbers of values. In stretches of up to about 1,100 values the sides mostly go high, high, low; the unbroken parts are up to 61 turns long and have a period of 2.9993 values. At the end one record returns twice, each time 4,367 values later. Runs of about 1,055 high values occur twice.
- **Result, search:** no match in 580 soundtracks. 36.8 hours of sound were searched: the whole of every soundtrack up to 4,000 s, and the first 900 s of the 38 longer ones, among them the opening of [[moth|MOTH]]. The highest likeness at 44,100 values a second is 0.086, where mixed pieces reach 0.079; at 8,000 it is 0.069 against 0.063, at 11,025 0.086 against 0.089, at 22,050 0.075 against 0.061 and at 48,000 0.101 against 0.082. In SQEN, WINGSET, LANYARD and LOVE no piece passes 0.041. Three or more pieces at the right distances occur in three clips of 4 seconds only, where the pieces have hardly any other place, and never with three above the mixed ones. The soundtracks up to 370 s were also searched at 1,829.76 and 4,419.2 values a second, the clocks of the files in [[hull|HULL]] and [[broad|BROAD]], without a match.
- **Control, repeats:** four overloaded recordings treated in the same way ([[sqen|SQEN]], [[wingset|WINGSET]], [[lanyard|LANYARD]], [[love|LOVE]]) have no exact repeat with more than 11 changes. DIAGONAL read with a clock wrong by 1% has 39 at most.
- **Control, search:** pieces of SQEN and WINGSET, slowed 55 times, overloaded and saved as Vorbis by this project, were found at the right place in 4 of 4 pieces each: 0.066 to 0.098 for SQEN, where mixed pieces reach 0.047, and 0.14 to 0.23 for WINGSET, where they reach 0.042.
- **Rival:** electronic music made of repeated samples also returns exactly. Its repeats would keep to a beat; the distances here (303, 38,200, 36,984, 50,822 and 113,045 values) have no common step that was seen. This was not tested further, so the file is very likely and not proven.
- **Corrects:** the earlier [[test-log-files#are-the-sounds-that-rest-at-the-lowest-value-computer-files|test for files]] found no sign of one. It names its own blind spot, files made much too loud, and DIAGONAL is such a case.
- **Failed checks:** the mark for straight lines (99%). In the planted cases two of 24 comparisons, both of SQEN, have 1.47 times the mixed value where 1.5 was asked. The first four forms of the search failed for SQEN.
- **Could not see:** the kind of file, the size of the values, whether a value is one byte, and the parts of long soundtracks that were not searched.
- **Raw results:** `CHECKS.txt`, `diag_ticks.txt`, `diag_file.txt`, `diag_search-planted.txt` and its four earlier forms, `diag_search.tsv.gz` and `diag_judge.txt` in the same folder

::sound analysis/sound-leads/diagonal-55-times-as-fast-sides-then-wave.mp3 | DIAGONAL's sound 55 times as fast, 3.8 seconds: first only the sides of the values, then the wave itself averaged over each value, made by this project

### Is LOVE a very loud song, broken by an MP3 program?

LOVE is harsh noise that Lukidot took for damaged music. This test found that it was certainly an MP3, and that one passage returns three times at a steady beat. It is very likely a song made far too loud.

- **Date:** December 23, 2026. **Status:** The note, repeat and tune steps were run twice. The full script has not been run from start to finish.
- **Inputs:** [[love|LOVE]], 18 noises from season 15, and the other single videos of the second channel. Comparisons: three public-domain tunes, 9 seconds of the 1922 "Homesick", and a speech.
- **Method:** the criteria were written first, after one look at LOVE's wave. Make the comparison sounds 0 to 80 dB louder, save as MP3, then as Vorbis. Measure flat stretches, the MP3 block grid, notes and beat.
- **Run:** `bash analysis/love-sound/run.sh WORK PYTHON`, about 20 minutes
- **Result:** it was an MP3: 30.3, needed 6, at the same place in all three thirds. Its opening passage comes three times, 32 and 48 beats apart, at about 70 beats a minute.
- **Failed checks:** the jumps were too uneven (0.82, limit 0.2), and the beat test found none (0.030, needed 0.050). Without the damaged blocks the first is 0.138. That, the gain and the repeats were added afterward.
- **Second check:** `lead_check.py`, written separately, compares the first 10 seconds with every later moment. The best place is 68.27 s, and 27.31 s is also among the top three. The match is weak in itself (0.145 and 0.119), 3.8 and 3.2 sd above the rest.
- **Could not see:** the title, whether anyone sings, or whether the damage was deliberate.
- **Raw results:** `CHECKS.txt` and the `.txt` and `.tsv` files in `analysis/love-sound/`

### What are LOVE's melody and chords?

If LOVE is a song, its melody would help to name it. This test followed the main note. It is a long A with a repeated fall onto it, then a long C sharp. The chords could not be named.

- **Date:** December 23, 2026. **Status:** Repeatable. Run once.
- **Inputs:** [[love|LOVE]], the passage at 0, 27.29 and 68.22 s.
- **Method:** the criteria were written first. Find the strongest note in each half beat, separately in each pass, and count how often two passes agree. Compare with passes slid against each other. Then do the same for chords, every four beats.
- **Run:** `extract.py LOVE.f32`, then `extract2.py LOVE.f32 OUT.mp3`, in `analysis/love-sound/`. `run.sh` shows how the `.f32` file is made.
- **Result, melody:** two passes agree in 0.78 of half beats (0.47 typical when slid, highest 0.70). A long A, with a repeated fall onto it, then a long C♯.
- **Result, chords:** they passed the criterion (0.50, needed 0.42), but are not claimed as a result. The low band reads F or E everywhere, which made the chords look alike. Without it, a test added afterward, the passes still agree (0.42, needed 0.21), but only the main note is clear.
- **Also found:** the match between 0:27 and 1:08 lasts about 24 seconds. The opening matches both for about 14 seconds, then weakly.
- **Could not see:** the song's title, the instrument, or the bass.
- **Raw results:** `TUNE-CHECKS.txt`, `extract.txt` and `extract2.txt` in `analysis/love-sound/`

### Is FOND's left channel data on a clock?

The left channel of FOND is loud noise. This test asked whether it is computer data sent at a steady rate, and found no steady rate. The channel is instead one passage of 4 minutes 18 seconds, repeated without a gap.

**Question:** is the left channel of [[fond|FOND]] a stream of values at a fixed rate, or an ordinary sound amplified far beyond its limits?

- **Date:** December 23, 2026. **Status:** Run once, step by step. The repeat was confirmed by a separate program. The full script has not been run from start to finish.
- **Inputs:** FOND 0 (all eight soundtracks are identical). Comparisons: held and smoothed random values, noise, a recorded test voice and a public-domain tune, clipped to the same two levels and saved as Vorbis.
- **Method:** the criteria were written first. Every jump between the two levels was timed, and the times were tested against the ticks of any clock from 20 to 20,000 a second, in pieces of 2, 10 and 60 s. The channel was then compared with itself at every delay, and with 16 other sounds at other speeds, using only which side of the middle the wave is on.
- **Run:** `bash analysis/fond-left/run.sh WORK SOUNDS PYTHON TORCHPYTHON`. The search needs a graphics card.
- **Result, clock:** none. There are 399,216 jumps. The highest line is 5.0 (10 needed), and at most 0.05 are on tick (0.5 needed). Held values gave 0.93 to 0.99.
- **Result, repeat:** the channel is one passage of 258.196 s, repeated 6.45 times. The turns agree at 0.99. The strongest peaks at other delays are below 0.02.
- **Result, content:** bands at 300 to 550 and 900 to 1,300 Hz come and go about twice as much as in steady noise. No fixed row length was found.
- **Result, other sounds:** no match with CREM, LOVE, DELOCK, REDLOC, LONE, RETIO, HULL, FOLD, LANYARD, CRIMP, WINGSET, RESQEN, SQEN, BROTHER 0 or the voice at 1/8 to 16 times slower, or with FEND's sound A at 1/2 to 64. The best score is 0.41 (0.5 needed). Clipped, slowed copies of CREM and LOVE scored 0.84 and 0.81.
- **Second check:** `lead_check.py` slides three pieces of 4 s over the whole channel by plain correlation. All three return every 258.196 s at 0.99 or more. Everything else, forward or backward, scores 0.126 at most.
- **Failed checks:** smoothed values at 100 and 800 a second were not found once clipped. The mark for pitch was passed, but uneven loudness could explain it, so it is not counted. The search used shorter pieces and fewer speeds than planned.
- **Could not see:** smoothed data that was then clipped, sounds slowed with the pitch kept, other speeds, or whether the passage was slowed at all.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/fond-left/`

::image analysis/fond-left/repeat.png | Top: the left channel's likeness with itself when moved along. Middle: the same 0.12 s in the first, fourth and seventh turns. Bottom: how well the jumps keep to a clock, for the channel (blue) and for a test sound made for comparison (orange)

### Do RECOVER's tones keep time with its picture?

This test compared the moments when RECOVER's picture and its sound change. The two tones on the right channel end and begin within 0.1 seconds of the two large changes in the picture.

- **Date:** December 23, 2026. **Status:** Run once. No criteria were written beforehand.
- **Inputs:** `♐RECOVER-On5s_K6u104.webm` in `one-offs/second-channel/`.
- **Method:** list the frames that differ from the one before by more than 4 of 255 on average, and the stretches of the right channel above 0.02. Compare the left channel with itself at every shift from 0.3 to 6 seconds.
- **Run:** `sounds2.py` and `moments.py` in `analysis/second-pages/`, with `python3 -I`
- **Result:** the first tone (1,202.7 Hz) ends at 0.53 s, and the level bars first change at 0.57 s. The blue picture appears at 5.13 s, and the second tone (2,450.0 Hz) begins at 5.20 s. The left channel repeats every 1.729 s, at 0.99 or more, 4.02 times in all.
- **Could not see:** whether the timing was intended. There are only two such moments, and the match was noticed before it was measured.
- **Raw results:** `sounds2.txt` and `moments.txt` in the same folder. The drawing is `recover.png`

### Is RECOVER's short wave in any other soundtrack?
No. The wave of RECOVER's tones is in none of the 580 other soundtracks held, at 0.7 to 2,200 repeats a second. Its two tones find each other. The wave is no standard waveform.

**Question:** the tones of [[recover|RECOVER]] repeat one short wave. What is its exact shape, and does another soundtrack hold it?

- **Date:** December 25, 2026. **Status:** run once. Criteria were written before each run; changes are dated in `CHECKS.txt`.
- **Inputs:** RECOVER as WebM (2019 archive) and MP4 (2023 archive). For the search, the 581 different soundtracks of `analysis/side-difference/list.tsv`, 237.4 hours: left, right and their difference.
- **Method, shape:** each tone was averaged over its repeats and taken apart into overtones. It was compared with 13,761 standard waves (sine, saw, pulses, sound-chip waves, two-operator FM, synchronized and layered saws) and with the stripes of the picture.
- **Method, search:** windows of 0.09, 0.74 and 5.9 seconds. The strongest peaks were each taken as overtone 1, 2 or 3 of a wave, and overtones 1 to 18 were compared in strength and phase, forward, backward and upside down. A candidate needs a value reached by 1 in 10,000 windows of other sounds, in three windows at one rate. It is confirmed if its average agrees with the wave at 0.95 and better than 20,000 waves with random phases.
- **Run:** in `analysis/recover-wave/`: `restore.py`, `shape.py`, `list.py`, `stripes.py`, `search.py` (40 minutes), `judge.py`, `controls.py`, `holdout.py`, `single.py`, `slow.py` and `figure.py`
- **Result, shape:** overtones 1 to 37 are the same in both copies to 0.5% of the strongest. The lost highest overtones leave an error of 5 of 256 steps in a height. The wave consists of sudden jumps joined by one constant slope: 12 jumps explain 99.2 and 99.5% of its power. The best standard wave reaches 0.79, and random phases under the same search 0.80 in the middle.
- **Result, two tones:** they differ in the original upload, not through the compression: each is alike in both copies (tone 2 to 0.5%), and they agree with each other at 0.953. The difference is of the kind that arises when a finer wave is read at 110 and at 54 points without smoothing. This was not shown.
- **Result, search:** only RECOVER's two tones are confirmed. Of 1.74 million short windows with overtones in the 581 soundtracks, none outside RECOVER agrees better than 0.875. Tone 2 has 0.902.
- **Result, particular places:** HARVEST, BRING, LONE, CRIMP and WINGSET have no candidate. STEM is silent.
- **Controls:** the wave laid under 12 soundtracks was found in at least 10 of them down to 6 decibels under the sound at 60 repeats a second, 12 at 150 and 401, and 18 at 900 and 1,500. Two of the 12 were silent at the chosen place. Without the wave nothing was found. Slow copies of 1 to 30 repeats a second were tried only alone and under noise, and found. Vorbis, AAC, MP3 and Opus leave the agreement at 0.97 or more.
- **Failed checks:** the criterion set first also asked for equal strengths, and so missed RECOVER's own second tone. A rule without the strengths was added before its list was seen. The stripes of the picture are not the wave (0.88 at best, reached by 24% of random waves). That the wave is a list of 110 numbers is suggested, not shown: waves with jumps at free places fit nearly as well. Its few jumps do not by themselves tell it from a voice, which fits as well.
- **Changed on the way:** the sounds chosen for the bound had too few windows, so the higher of their bound and that of all other soundtracks was used.
- **Strengths alone:** they stand out in HOLDOUT, at one tone of 1,250 repeats a second. Its phases do not fit (likeness 0.64 to 0.70, as random phases).
- **Could not see:** a copy from which a filter removed the lower overtones, or all above the first few; a copy of less than three windows; more than 2,200 repeats a second; the wave far under another sound; the short clips of the first channel outside the list.
- **Raw results:** `CHECKS.txt`, `wave.tsv`, `turn.tsv` and the `.txt` files in the same folder

::image analysis/recover-wave/wave.png | Above: one repeat of the first tone (orange) and the second (blue), brought to one length. Below: the best agreement in the short windows of each of the other soundtracks, gray, and that of RECOVER's own tones. The dashed line is the bound for a candidate

### What lies under JALVINSACH's grinding noise?

JALVINSACH's soundtrack is two sounds played at once, and this test separated them. The handshake was found at both ends, but what the two sounds are is still unknown.

- **Date:** December 23, 2026. **Status:** Run once, step by step. The full script has not been run from start to finish.
- **Inputs:** JALVINSACH's soundtrack, 2:18:53. For comparison 567 soundtracks, ZUFCHO's handshake and the voice's full reading.
- **Method:** the criteria were written first, and additions are dated. The wave rests at three heights and changes on a clock of 933.5705 ticks a second, so one value was read at each tick. A value at full height fixes both sounds. A value of 0 means that they are opposite, and another copy of the same hour then decides. Where every copy reads 0, the path with the fewest jumps was taken.
- **Run:** `bash analysis/jalvinsach-layers/run.sh WORK PYTHON TORCHPYTHON`; the script's comments say what WORK must hold
- **Comparisons:** copies laid 1,000 ticks wrong; pieces played backward; three mixtures made by this project; RETIO and BROTHER 12 overloaded by this project; noise of the same color.
- **Result, two sounds:** the copies start exactly 3,369,744 and 3,411,962 ticks apart and never contradict each other (0 of 783,939 ticks for the first two; 54% when laid wrong). Two equally loud sounds, of which one is repeated, give a likeness of 0.500, as measured.
- **Result, handshake:** its second part opens the video and its first part ends it, slowed 51.4 times. The side of the wave agrees with ZUFCHO at 100.0% of 9,188 and 10,002 ticks.
- **Result, what the sounds are:** not recognized. No loop, no match (at most 0.130; backward 0.118), no speech, no text and no picture was found.
- **Second check:** with the third copy hidden, 98.5 to 99.3% of the filled ticks agree with it.
- **Third check:** `lead_check.py`, written apart from the others, gives the same distance (3,369,744.01 ticks) and the same likeness (0.500). Of 19.0 million samples at which both playings stand at full height, none has opposite signs (corrected on December 25, 2026: this holds for heights above 26,000; above 20,000, 9 of 18.9 million have). Laid 1,000 ticks wrong, 63% have.
- **Failed checks:** single distances scatter more than the mark allowed. The speech program is weak on overloaded speech (91 letters, 43 backward).
- **Changed on the way:** the averaging planned at first was replaced by reading values. The first filling did not meet its criterion, and a rounding fault was mended. The first search for loops was discarded.
- **Could not see:** soundtracks not held; other speeds as a wave; soundtracks over 2.5 hours at more than four speeds; whether the sounds were files, since overloading removes the steps.
- **Raw results:** `CHECKS.txt`, `values.txt`, `separate.txt`, `fill.txt`, `handshake.txt`, `coherence.txt`, `control.txt`, `known.txt`, `loudness.txt`, `loops.txt`, `selfspeed.txt`, `speech.txt` and `signs.txt` in `analysis/jalvinsach-layers/`

### Are RAPID, FOLD, HARVEST and DUAL overloaded sounds laid over each other?

RAPID, FOLD and HARVEST have places where two overloaded sounds play at once, and DUAL shows none. In RAPID and FOLD one of the two is the handshake; in HARVEST both were already known.

- **Date:** December 23, 2026. **Status:** Run once, step by step. The full script has not been run from start to finish.
- **Inputs:** the soundtracks of RAPID, FOLD, HARVEST, DUAL 0 and DUAL 9, with JALVINSACH as the known case. The handshake was taken from ZUFCHO, DUAL 0 and HARVEST.
- **Method:** the criteria were written first, and additions are dated. Three rules test whether the wave rests at a few fixed heights. Where the handshake was known to play, its up and down were compared with the height of the wave: at the highest it must be up, at the lowest down.
- **Run:** `bash analysis/overloaded-layers/run.sh WORK PYTHON TORCHPYTHON LIST AVERAGES`; the script's comments say what each must hold
- **Comparisons:** 40 other soundtracks; 20 mixtures made by this project; the handshake laid 5 to 50 ms wrong, backward and at four other speeds.
- **Result, RAPID:** three heights under both handshakes, two in between. At the end 1.28% of 10,822 samples contradict a sum, at the start 2.61% of 7,742 (mark 2%); laid wrong, 39 to 64%.
- **Result, FOLD:** the first 0.43 seconds are the handshake and a buzz of 123.4 pulses a second, added and then cut off at the bottom. The height predicted from both is right at 95.8% of 10,631 samples. Without the cut it is 82.9%.
- **Result, HARVEST:** during the long recording the wave rests mainly at ±0.95 and ±0.48. Its side is the long recording. In two plays, none of 3,005,792 samples at which both are above 0.85 has opposite sides.
- **Result, DUAL:** no few heights in 96.5% of stretches. The rest lie in the quiet between bursts, with two heights at most 0.06 apart.
- **Result, search:** RAPID's second sound is in none of 134 other soundtracks (at most 0.057; backward 0.053).
- **Second check:** `second_route.py`, written apart from the others, compares RAPID's end with DUAL's handshake: 0 contradictions in 8,782 samples. It also makes the prediction for FOLD, from seconds 0.5 to 3.5. HARVEST has no such check.
- **Failed checks:** two heights are common in the archive (26% of ordinary stretches), so they prove no layers. The three rules miss HARVEST's four heights. RAPID's start does not meet its criterion. In HARVEST 8 of 10 pairs of plays miss theirs, and the slowest layer could not be taken out better than it already is.
- **Changed on the way:** the test with the handshake, the cut-off after adding and the count of HARVEST's heights were added after first looks. HARVEST's separation was mended once.
- **Could not see:** a layer at a quarter of the loudness, unless slowed about 51 times; in an unslowed sound, a layer at half; a weaker layer that the cut-off removed.
- **Raw results:** `CHECKS.txt`, `summary.txt`, `controls.txt`, `heights-*.tsv`, `under_handshake.txt`, `separate.txt`, `edges.txt`, `second_route.txt`, `harvest_layers.txt` and `search.txt` in `analysis/overloaded-layers/`; first runs in the files ending in `-first.txt`

### Is HOLDOUT built from pieces, and does RESET STRANGE YD repeat it?

**Later result, December 24, 2026:** the pieces are [[test-log-files#what-are-holdouts-one-second-pieces-and-do-they-hold-anything|characters, and spell the poem]].

This test asked whether HOLDOUT's sound changes only once a second, and how closely the last video repeats it. The sound is built from pieces of about 1.00014 seconds, and RESET STRANGE YD holds the same recording, 72.6 milliseconds later.

- **Date:** December 23, 2026. **Status:** Run once. No criteria were written beforehand.
- **Inputs:** `HOLDOUT.webm` and `RESET_STRANGE_YD-234123114.mp4` in `one-offs/second-channel/`.
- **Method, pieces:** in eight stretches of 300 seconds, compare the average spectrum of the 0.4 seconds before each moment with that of the 0.4 seconds after, and average by place in the second. **Method, copy:** slide one soundtrack along the other for 20 seconds at seven places, and again from the start of each file.
- **Run:** `sounds.py`, `sounds2.py` and `moments.py` in `analysis/second-pages/`, with `python3 -I`
- **Result, pieces:** the change is 0.33 to 0.35 at one place in the second and 0.14 to 0.15 at the quietest. The place moves from 0.02 s past the second in the stretch from 0:00 to 0.72 s in the one from 1:25:00.
- **Result, copy:** 0.989 at all seven places, where 1 is identical. HOLDOUT is 1.19 times as loud. From the start of the files the shift is 3,483 samples at 48,000 a second, or 72.6 ms. After shift and level are corrected, 15% of the wave is left over.
- **Failed first:** an earlier measure, the change from one 50 ms to the next, showed no such rhythm. Averaging over 0.4 seconds was tried after a drawing of the sound showed the steps. Jumping into the files gave shifts of 69 to 99 ms, so the figure from the start of the files is used.
- **Could not see:** how many kinds of piece there are, whether their order means anything, or whether the remainder comes from compression.
- **Raw results:** `sounds.txt`, `sounds2.txt` and `moments.txt` in the same folder

### Is CRIMP, slowed down, in ⊕BROTHER 2?

A community member heard a slowed copy of CRIMP's sound in ⊕BROTHER 2. A search at up to 64 times slower did not find it, and CRIMP fits no better there than unrelated soundtracks do.

**Question:** Lukidot heard [[crimp|CRIMP]], slowed down, from about 2:30 in [[sn-brother|⊕BROTHER]] 2. Is it there?

- **Date:** December 23, 2026. **Status:** Run once, step by step. `run.sh` was written afterward and has not been run from start to finish.
- **Inputs:** ⊕BROTHER 2 and CRIMP. Also the 10 other ⊕BROTHER soundtracks and ♐BROTHER 2. Comparisons: HULL, UPRIGHT and FOLD joined, LANYARD, RAPID and LONE.
- **Method:** the criteria were written first. Test 1 lays short pieces of ⊕BROTHER over CRIMP as waves, with CRIMP slowed up to 64 times like a tape, forward and backward. Test 2 compares loudness per semitone over time, at any shift of pitch. Three pieces must agree on one speed and one line.
- **Run:** `bash analysis/brother-crimp/run.sh EMPTYFOLDER PYTHON`, about 4 hours with a graphics card (an estimate)
- **Known copies:** CLEAN 0 was found at 16, 31.25 and 64 times slower, by 8 of 8 pieces each time. Test 2 found DELOCK in REDLOC with 17 of 43 pieces.
- **Result:** not found. From 2:20 to 3:00 the middle best score is 0.36 with CRIMP and 0.31 to 0.38 with the comparisons. No three pieces agree in test 1, and no two in test 2. The 10 other ⊕BROTHER soundtracks and ♐BROTHER 2 gave nothing either (test 1 only).
- **Second check:** `lead_check.py`, written separately, tries 5.8 to 6.7 times, where the strong pitches of the two sounds coincide (1,034 and 6,374 Hz). The best scores are 0.23 to 0.53 and hardly change with speed, so only the pitch agrees. It finds CLEAN at 0.98 to 0.99.
- **Failed check:** the mark for "no" asked that nothing score 0.5. Clicks do, in 33 of 276 pieces with CRIMP and 8 to 57 with the comparisons. By the letter the result is "can't tell".
- **Changed on the way:** for time, the comparisons cover only 2:20 to 3:00, and test 2 has two of the four. LANYARD replaced STEM, which is silent in the part read. `follow_hits.py` was added to check lone matches; none goes on beside the hit.
- **Could not see:** copies with the pitch kept at 20 times slower or more, copies slower than 64 times, very short borrowed sounds, and heavily changed copies. Slowed like a tape 6 to 64 times and mixed in at a tenth of ⊕BROTHER's strength, CRIMP still reached 0.5 in 6 to 14 of 51 to 59 pieces.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/brother-crimp/`

## Stabilitory Newing

### Do ⊕BELT 19 and 15 end in the same music?
Only in their last 11.4 seconds. From 5:59.0 to the end, ⊕BELT 19 contains the music of ⊕BELT 15 from 5:21.4 to 5:32.9, at about 0.06 times its volume, under a louder sound of its own that ends at 6:08. Before that the two differ, although both joins would place them at the same time. ⊕BELT was therefore arranged at least twice from the same material.

**Question:** ⊕BELT 19 very likely runs on into 2, and 2 begins inside 15. Is the last minute of [[belt|⊕BELT]] 19 the same as the minute of 15 before 5:32.8?

- **Date:** December 25, 2026. **Status:** run once. The criteria were written first; the second and third programs were added after the first result and are named in `CHECKS.txt`.
- **Inputs:** the MP4 files of ⊕BELT 2, 5, 9, 15 and 19; as unrelated soundtracks ⊕RATE and ⊕BROTHER 0, 16 and 45.
- **Method:** the two joins allow one place only: 19 at any time belongs 37.61 seconds earlier in 15. Pieces of 2 seconds of 19 were laid within 0.02 seconds of that place, with spectrum and loudness evened from 60 to 2,300 Hz. Each was compared with 200 random other places in 15. Then the unchanged waves were compared in four bands, in steps of 0.5 and 0.1 seconds.
- **Run:** in `analysis/sound-leads/`, with a Python that has scipy: `python -B belt_place.py > belt_place.txt`, `python -B belt_end.py > belt_end.txt`, `python -B belt_onset.py > belt_onset.txt`
- **Result, place:** of the last 60 seconds, 11 of 59 pieces pass. They are the last 11, one after the other, and all lie within 1 thousandth of a second of one place. Their likeness rises from 0.05 to 0.89. Of the whole common time, 11 of 331 pieces pass.
- **Result, beginning:** 15 is silent from 5:17.0 to 5:21.4. With its first sound after the silence, the layer from 5,000 to 15,000 Hz appears in 19 as well (likeness 0.67 in the first tenth of a second, up to 0.85 later).
- **Result, volume:** 15 stands in 19 at 0.05 to 0.07 times its volume, and at 0.068 to 0.070 times in 2. From 6:08.5, when the louder sound of 19 has ended, the likeness is 0.96 to 0.99 below 1,000 Hz.
- **Result, before:** in 58 of 554 half seconds in which 15 has sound, 19 is quieter than half of what 15 at this volume would give. The music of 15 is therefore absent there, not merely covered.
- **What follows:** 19 into 2 is now proven as a join. ⊕BELT 19 and 2 belong to one arrangement, and 14 and 15 to another. Both use the same passage from 5:21.4 of 15 on, which is quiet in the first and loud in the second.
- **Control:** 2 on the end of 15 passes in 35 of 36 pieces and 9 on 2 in 59 of 59. The last minute of 19 passes in 0 of 59 pieces on ⊕RATE and in 0 of 58 on each of the three ⊕BROTHER soundtracks. ⊕BELT 5 on 15 passes in 3 of 59, at no common place. With the place wrong by 1 second the likeness above 1,000 Hz disappears.
- **Rival:** a sample that both soundtracks use would also match. It would be found elsewhere in 15 as well, and would not stay at one place for 11 seconds through different sounds. In 8 of the 11 pieces the required place is the best in all of 15.
- **Failed checks:** the mark for "same recording" (80% of the pieces) was missed with 19%.
- **Could not see:** what the louder sound of 19 is, and which arrangement is the older.
- **Raw results:** `CHECKS.txt`, `belt_place.txt`, `belt_end.txt` and `belt_onset.txt` in the same folder

::sound analysis/sound-leads/belt19-end-then-belt15-same-place.mp3 | The last 15.5 seconds of ⊕BELT 19, five times as loud, then the same time in ⊕BELT 15, three times as loud, set together by this project

### Has ⊕BELT 5 a tempo, and were ⊕BELT's repeats stretched?
A regular grid exists in part of ⊕BELT 5 and 1. In eight of 11 recordings the distances between repeats are whole samples once multiplied by 0.92.

**Question:** mnat reported 150.882 beats a minute and a copy 26 semitones lower in [[belt|⊕BELT]] 5. Do both hold?

- **Date:** December 25, 2026. **Status:** run once. The factor agrees with lengths measured earlier by another program.
- **Inputs:** the 12 soundtracks as MP4; ⊕RATE; ⊕BROTHER 16 and 32; `analysis/loops/lengths.txt`.
- **Method:** criteria were written first. Pieces of 1 second were laid on the following 20 seconds. Distances were measured to a part of a sample and tried against all beats from 12,000 to 40,000 samples, then against ten million factors from 0.3 to 1.3.
- **Run:** `tempo.py`, `note26.py`, `slowed.py`, `slowed_check.py` in `analysis/belt-page/`
- **Result, grid:** 10 of 57 distances in ⊕BELT 5 and 13 of 147 in ⊕BELT 1 are whole multiples of 17,536.96 samples; the best unrelated beat holds 3 in ⊕BELT 5. ⊕BELT 0, 14 and 20 have a grid of 14,434.78.
- **Result, 26 semitones:** the sound at 6:02.83 is that at 4:38.275 lowered (0.977; at half a semitone off 0.455 at most; backward 0.583).
- **Result, factor:** exactly 0.92 is best in ⊕BELT 0, 1, 5, 14, 15 and 20, and ties with its fractions in 6 and 16. Twenty earlier lengths give a coherence of 0.995, where 1 is perfect.
- **Controls:** no distance of ⊕BELT 0, 14, 16 or 20 lies on the grid of ⊕BELT 5. Thirty lengths of other series give 0.10 at 0.92.
- **Failed:** half of all distances on the grid (18%); the beat in the starts of sounds; three of four new soundtracks for the factor (two of the four were duplicates of files already used).
- **Changed after looking:** the factor was seen in the earlier lengths before its test.
- **Could not see:** ⊕BELT 2 and 9 (other factors fit better), 19 (several fit), ⊕RATE and ⊕BROTHER 16 (one and two distances).
- **Conflict:** slowing the whole sound would put the samples 0.19 semitone off the quarter steps, which is not seen.
- **Raw results:** `CHECKS.txt` and the `.txt` files in the same folder

### Is the low band of ⊕BROTHER's sound a row of stored values?
No. One filter with a deep dip at about 455 Hz lies over all of the series, and the band is what it leaves below the dip.

**Question:** a [[test-log-sound#is-there-more-written-text-under-or-inside-the-soundtracks|search for hidden text]] listed a band that ends suddenly at 361 Hz in [[sn-brother|⊕BROTHER]] 1, 13, 16, 32 and 45. A file played at about 760 values a second would leave such an edge. Is it one?

- **Date:** December 24, 2026. **Status:** run once, step by step, and checked in part by a second program.
- **Inputs:** one video of each of the 11 soundtracks, [[rate|⊕RATE]], and the known samples in `analysis/snb-overlay/matches.tsv`.
- **Method:** the criteria were written first. ⊕RATE, the same recording as ⊕BROTHER 16, was sped up 1.132 times and laid on it; the difference between the two is the filter. The dip was then measured in all soundtracks and in samples of known speed. A clock was sought from 500 to 1,000 values a second.
- **Run:** `sh analysis/sn-low-band/run.sh PYTHON`. It was written afterward and has not been run from start to finish.

| Test | Result | Comparison |
| --- | --- | --- |
| Gain of the filter at 380 to 470 Hz | −13.6 dB, lowest −20 dB at 460 Hz | −0.3 dB at 250 to 350 Hz |
| Place of the dip, 22 sides | 450 to 466 Hz | ⊕RATE: no dip |
| Place of the dip, samples 2.77 times apart in speed | 424 to 468 Hz | 2.77 times apart if it belonged to the samples |
| ⊕RATE from 230 seconds on, sent through the filter | Edge at 361 to 399 Hz in 10 of 15 stretches | Without the filter 0 of 15 |
| Sides with a clock in both programs | 0 of 22 | Values planted by this project at the loudness of the band: 6 of 6 stretches |

- **Result:** a filter is proven for the left side of ⊕BROTHER 16, and very likely for the other soundtracks. It also has a ridge at 1,050 Hz, a second dip at 1,150 Hz and an end at about 2,350 Hz. It does not shift the phase.
- **Second check:** `coordinator_check.py`, separate code, finds the dip in all 56 videos and on both sides: 16.5 to 19.4 dB, with the lowest place at 449 or 462 Hz in steps of 1/24 octave. ⊕RATE and three soundtracks of ⊕BELT show none like it.
- **Criteria not met:** 3 of 42 groups of samples lie 4.0 to 5.8% from 450 Hz, where 3% was allowed. Steady tones passed the first clock mark, so a second program was added after this was seen.
- **Could not see:** values 10 dB quieter than the band, values joined by an ideal low-pass, and rates outside 500 to 1,000 a second.
- **Also found:** ⊕BROTHER 5 (right side, 1:00 to 1:50) and 4 (right side, 0:38 to 0:53) hold a sound on a raster of about 375.7 cycles a second, which the filter does not explain. Its cycles do not repeat well enough to be read (0.52, where 0.9 was asked). What it is remains unknown.
- **[[relock|RELOCK]]:** its edge at 1,199 Hz very likely follows from the known 2,773 values a second and the 61 cuts. Without the silences it reads 1,248 Hz, and cut again by this project 1,199 Hz. The first mark, agreement within 3%, was missed (4%).
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/sn-low-band/`

### Do BELT and BROTHER use the same samples at different speeds?

ben's fractals said that ⊕BELT's sound is made of short recordings replayed at other speeds, some of them from ⊕BROTHER. This test measured it, and both parts of the claim are right.

**Question:** ben's fractals said that ⊕BELT's sound is made of short recordings at different speeds, some from ⊕BROTHER. Is it?

- **Date:** December 23, 2026. **Status:** Run once, step by step. The main matches were checked with two separate scripts.
- **Inputs:** the 12 different soundtracks of [[belt|⊕BELT]] and the 11 of [[sn-brother|⊕BROTHER]]. Known pairs: [[clean|CLEAN]], and [[redloc|REDLOC]] with [[delock|DELOCK]]. Comparison: other series.
- **Method:** the criteria were written first. Cut every soundtrack into single sounds, group the repeats, slow examples 1 to 9 times and lay the wave over the others. A copy must score 0.5, and lose more than half of it when 1% off. Then lay two of the sounds over all 23 soundtracks in full.
- **Run:** in `analysis/sn-samples/`: `sounds.py`, `choose.py`, `match.py`, `whole.py`, `strict.py` and `tally.py`. About 4 hours.
- **Result:** yes. A sound in ⊕BELT 2 comes back 2, 3, 6, 10 and 14 semitones lower (0.60 to 0.84). A sound in ⊕BROTHER 32 is in ⊕BELT 2, 14, 15, 16 and 20, 4.3 to 6.9 semitones lower (0.58 to 0.65; other series 0.28). 9 of 20 ⊕BELT sounds have a copy at another speed, and none of 20 comparison sounds do.
- **Speeds:** 14 of 21 sharp copies in ⊕BELT are whole semitones, where chance gives about 1. From ⊕BROTHER to ⊕BELT they are not whole.
- **Second checks:** `lead_check.py`, with no equalizer, gives 0.76 for the 14 semitones, and 0.59 and 0.64 for ⊕BROTHER 32 in ⊕BELT 2 and 14. `main_check.py` tries 401 speeds on the raw wave: the best are 14.00 semitones (0.79; backward 0.48) and 6.28 (0.75; backward 0.54).
- **Failed checks:** clicks score up to 0.73 against anything, so "above every comparison score" fails for ⊕BROTHER. The runner-up was often another copy. REDLOC and DELOCK were not found.
- **Changed on the way:** the grouping rule, the window for ⊕BROTHER 32 and the number of sounds, all listed in `CHECKS.txt`.
- **Could not see:** the 37 semitones (best 0.42, needed 0.5), reuse through heavy effects, very short sounds, and most ⊕BROTHER sounds one by one.
- **Raw results:** `CHECKS.txt` and the `.txt` and `.tsv` files in `analysis/sn-samples/`

### Does a high layer jump where BELT's soundtracks meet?
Between ⊕BELT 14 and 15 the layer above 5,000 Hz is one loop, 4.545 seconds, off its own round. This happens where the files meet, and not together with a change of the picture. Between 4 and 14 it is undecided.

**Question:** mnat reports that in [[belt|⊕BELT]] a layer above 5,000 Hz jumps where 4 goes over into 14 and 14 into 15, and asks why. When does it jump, by how much, and does the picture or the file change at that moment?

- **Date:** December 25, 2026. **Status:** run once. The criteria were written first. That the layers have rounds of three and four loops was seen in one piece of three seconds and then tested on others.
- **Inputs:** YouTube's MP4 files of ⊕BELT 2, 4, 9, 14 and 15, and the separately compressed MP4 files of 4, 14 and 15 from the 2023 archive.
- **Method:** the music repeats every 4.545 seconds. The first 11 seconds of 15 were laid on the end of 14, one to eight loops back, for the pitches from 100 to 1,000 Hz and from 5,000 to 15,000 Hz apart. The same was done within 14.
- **Run:** `belt19.py`, `belt19b.py`, `belt19c.py` and `belt19d.py` in `analysis/mnat-round19/`

| Layer | Within 14, best | 14 against 15, best | Reading |
| --- | --- | --- | --- |
| 5,000 to 15,000 Hz | 3 and 6 loops back (21 of 24 pieces; second copy 12 of 12) | 2, 5 and 8 loops back (22 of 24; 10 of 12) | A round of three loops, one loop off across the join |
| 100 to 1,000 Hz | 4 loops back (14 of 24; 8 of 12) | 4 and 8 loops back (13 of 24; 6 of 12) | A round of four loops that goes on. Under the 80% asked |

- **Size:** one whole loop. Apart from it all pitches agree within 0.2 thousandths of a second at this join. In a round of three, one loop later and two loops earlier cannot be told apart.
- **Rival, a longer overlap of the files:** an overlap of four loops would explain both layers without a jump. It is excluded: 15 leaves the end of 14 in its 14th second (likeness 0.95, then 0.03).
- **4 to 14:** at the join all pitches go on. The loop begins only once before the end of 4, so the rounds can be compared with one loop only: 12 of 14 pieces are off in one copy, 4 of 7 in the other.
- **The files:** the layers were therefore not cut from one finished recording at this place, or the recording itself jumps there. ⊕BELT 2, which plays across the join of 15 and 9, cannot decide this, because the music does not loop there.
- **The picture:** within 14 and 15 the two layers also repeat at different distances, from 62 to 126 seconds and from 218 to 251 seconds. At none of these four times is the change of the bars among the highest 5% (9 to 96%).
- **Failed checks:** the mark for the low layer. A first mark was met at 4 to 14 by an earlier appearance of the same sound, which is no jump.
- **Could not see:** jumps in music without a loop.
- **Raw results:** `CHECKS.txt` and `belt19*.txt` in the same folder

### Are the BELT soundtracks pieces of one recording?

ben's fractals found overlaps between ⊕BELT's soundtracks. This test tried to join them all. Three of them, 15, 2 and 9, make one piece of 12 minutes 21 seconds; the others do not join.

- **Date:** December 23, 2026. **Status:** Repeatable. The full script has not been run from start to finish.
- **Inputs:** the 12 different soundtracks of the 25 [[belt|⊕BELT]] videos, and 11 from other series that are not silent.
- **Method:** every 5.9-second piece against every whole soundtrack, forward, backward and upside down: 137,088 comparisons. Then each likely offset is checked in 0.74-second windows.
- **Run:** `bash analysis/belt-sound/run.sh WORK`, about 2.5 hours and 5 GB
- **Result:** 15, 2 and 9 join into 12 minutes 21 seconds. 15 and 2 match in 100 of 100 windows, 2 and 9 in 747 of 894. The best score against other series was 0.30.
- **Changed on the way:** a window first had to score 0.9. Only 6 and 18 passed, so the limit became the best score of the comparison soundtracks.
- **Could not see:** copies at other speeds. 15 and 9 barely touch, so their join rests on 2 alone. 14 may lead into 15, and 9 into 19, but neither is proven.
- **Raw results:** the `.txt` files in `analysis/belt-sound/`

## Disputed accounts, and how sounds were slowed

### Does GEN's pitch return, or stand on a scale?
Neither was shown. GEN's pitch can now be followed from beginning to end. It stands on no even scale that this test could see, and the one strong return is chance. Whether GEN is a voice made much slower stays undecided.

**Question:** the sound of [[gen|GEN]] is a warble whose pitch wanders. mnat could follow it in 195 of 2,288 seconds and left open whether its glides return or turn over, and whether it uses a scale or simple ratios ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl), `yt3_gen_no_simple_ratios_or_even_ladder`, December 25, 2026). What does the whole course show?

- **Date:** December 25, 2026. **Status:** the course was measured once. The search for returns was run three times, because its control failed twice; the changes are dated in `CHECKS.txt`.
- **Inputs:** GEN's sound, both sides.
- **Method:** every 50 milliseconds, the pitch was taken whose row of multiples stands out most, along the best path through the whole sound. Octaves were not told apart. Pieces of 20 seconds were then compared with all others: plain, turned over and backward. The pitches of the pieces held for 0.3 seconds or more were compared with even scales of 5 to 24 steps to the octave.
- **Run:** `gen20a.py`, `gen20b.py`, `gen20c.py` and `voice20.py` in `analysis/mnat-round20/`
- **Result, course:** the two sides, followed separately, agree within 3% at 95% of the moments. The pitch glides, falls suddenly and is held for up to several seconds.
- **Result, scale:** the best even scale scores 0.046, where chance reaches 0.061. Of the steps between held pieces, 10.2% lie near a simple ratio, where chance gives 10.8%.
- **Result, returns:** one pair of 20 seconds, at 1,575 and 1,874 seconds, is more alike than chance allows (0.944 against 0.925). It rests on two held notes and one fall. The ten seconds before and after do not agree, as they would if a recording were played again. A weaker pair turned over (0.919) lies below the highest value of chance.
- **A slowed voice:** the course resembles the melody of speech. GEN was shortened 4 to 48 times and given to a program that detects speech, which found none. That program also missed one of two known voices treated in the same way, so this decides nothing.
- **Control:** in 20 of 20 sounds made by this project the pitch was followed at 99% of the moments.
- **Failed checks:** of 40 returns hidden in made courses, 35 plain, 39 turned over and 32 backward were found, where 36 were asked. Of 40 made scales 39, 39 and 34 were named in the three runs. No test sounds were made for the simple ratios.
- **Could not see:** scales whose pitch drifts, returns shorter than 20 seconds, and jumps of an octave.
- **Raw results:** `CHECKS.txt`, `gen20*.txt` and `voice20.txt` in the same folder

::image analysis/mnat-round20/gen-course.png | The pitch of GEN in three stretches of a minute, folded into one octave. Orange is the right side, blue the left

### Do mnat's results on the third channel hold?
Most do. FORM 2 holds one more picture, COEF has 25 steps to the octave for 23 seconds, and PORT's last 13.6 seconds are not its loop. CFO's size, FORM's "cycle" and FORM's clock of 11,025 do not hold as published.

**Question:** which of the 25 results on the disputed third channel that mnat published on December 25, 2026, can be confirmed from the videos?

- **Date:** December 25, 2026. **Status:** run once; later tests and changes are marked in `CHECKS.txt`.
- **Inputs:** the third channel's videos from archive.org, AZO 0 also from the channel, and the restored sounds of [[form|FORM]] from `analysis/unstretched/`.
- **Method:** the criteria were written first, and programs written by this project were used. mnat's program was run for the texts, the words and NODE's size.
- **Run:** `colours.py`, `form_joins.py`, `form_edge.py`, `sounds.py`, `rgba.py` and `port_gen.py` in `analysis/mnat-repo/third/`; each states its use in its first lines
- **Result, texts:** AZO 1 to 4 and NEO are identical in every byte.
- **Result, FORM:** 2,048 samples is the best row length from 44.3 to 68.1 seconds of the restored FORM 2, in 6 of 6 windows. Brightness is constant in columns 342 to 1,613. The dots repeat every 8 rows and columns (99.4, 98.0 and 96.9%). Mirrors stand at 11,025 and at 5,512.5 Hz.
- **Result, others:** in COEF 25 steps are the best of 56 in both halves of 3:37 to 4:00, and nowhere else. In NODE 41 of 41 tones lie in one scale. PORT repeats itself with a likeness of 0.98 until 13.6 seconds before the end, then 0.00. In GEN 98% of the power of the faint end lies within 20 Hz of one tone.
- **Failed checks:** the half-size copy of FORM 2's picture reached 0.20, where 0.5 was required (comparisons: at most 0.04). The first test of FORM's dots asked the wrong question and was replaced. Whether pixels are missing between the FORM videos was not decided by the dots.
- **Changed on the way:** the test of PORT's left against right was repeated with an upper limit of 6,000 Hz, after `analysis/mnat-sounds` had found the echo with it.
- **Could not see:** the subject and the colors of FORM 2's picture, and the source of PORT's last seconds.
- **Not checked:** DotCode in FORM, the grids in NODE, letters in COEF's steps.
- **Raw results:** `CHECKS.txt` and the `.txt` files in the same folder

### Does a passage of LIMIT's sound 16 return, and can Paulstretch be told apart?
Likely. The last of the three sounds on the right side of sound 16 repeats the one before it, 35.63 seconds later. Whether [[limit|LIMIT]] was made with Paulstretch cannot be settled with the files held.

**Question:** which of mnat's statements on LIMIT are still open? One had not been tested here: that a passage of about 45 minutes returns after 35.627 seconds (likeness 0.84). The other is that the six known returns are two runs of the program Paulstretch.

- **Date:** December 25, 2026. **Status:** run once. The criteria were written first; the test by quarters was added after the first had missed one condition.
- **Inputs:** the WebM of LIMIT, the only copy that holds these sounds. 15 seconds each of ten other soundtracks, for the made pairs.
- **Method, return:** loudness in 60 bands of pitch every 0.02 seconds, less its average over two seconds. The steady tone near 388 Hz, which looks alike at every shift, then does not count.
- **Method, program:** the ten sounds were given random phases twice, with Paulstretch's own rule and with four other shapes of block, each 4,096 samples long. The course of the agreement within a step of 2,048 samples was to tell them apart.
- **Run:** `limit19.py` and `limit19b.py` in `analysis/mnat-round19/`

| Pair | Likeness | Best at any other shift | One backward | Quarters that give the same shift |
| --- | --- | --- | --- | --- |
| Sounds 5 and 23, known to return | 0.745 | 0.310 | 0.298 | 4 of 4 |
| Second and third sound on the right of 16 | 0.507 | 0.186 | 0.284 | 3 of 4 |
| Nine other pairs with the tone of 388 Hz | 0.12 to 0.23 | 0.12 to 0.19 | 0.15 to 0.21 | 1 of 4 (two tested) |

- **Kind of return:** the waves do not agree (0.18 in the middle), so it is no plain copy.
- **Result, program:** only 11 of 50 made pairs were named rightly, where chance gives 10 and 40 were asked. The beat of 2,048 samples shows the length of the step, not the program. Without the source sound, or another trace, this stays possible and not proven.
- **Failed checks:** for the return, the reversed sound was to stay under half of the likeness (0.254) and reached 0.284. The result is therefore called likely.
- **Could not see:** a second copy of these sounds; none is held.
- **Raw results:** `CHECKS.txt`, `limit19.txt` and `limit19b.txt` in the same folder

### Do two Paulstretch runs on LIMIT's own sounds give its returns?
Not in every measure. With LIMIT's own sounds as material, two runs of Paulstretch again differ from the real pairs in two of five measures. Only processes that work in steps of 2,048 samples give the beat found in LIMIT. The program stays unknown.

**Question:** the first six sounds of [[limit|LIMIT]] return with another wave. mnat, [[investigation#mnat|a member of the community who works independently of this project]], calls them twins made by Paulstretch, a program that slows sound in blocks with random phases. [[test-log-soundtracks#how-were-neo-form-harvest-limit-and-clean-stretched|An earlier test]] with tunes and speech missed two of five measures. Was the kind of sound the reason?

- **Date:** December 25, 2026. **Status:** run once. The criteria were written first.
- **Inputs:** the WebM and MP4 copies of LIMIT.
- **Method:** sounds 1 to 6 were shortened eight times with their pitch kept, then lengthened eight times by Paulstretch, twice, with different chance. Five other processes with random phases were given the same sounds. All were stored as Vorbis and measured with the programs of the earlier test, unchanged. A measure fits if the mean of the six real pairs lies in the range of the six made pairs.
- **Run:** `limit17.py make`, then `changes.py`, `addition.py` and `control.py` of `analysis/limit-copies/` on each folder, then `limit17.py read`, in `analysis/mnat-round17/`

| Pairs | Left over | Loudness, dB | Spread of single cells, dB | Beat at 2,048 samples | Flatness of the beat | Fit |
| --- | --- | --- | --- | --- | --- | --- |
| LIMIT | 0.996 | 0.22 | 7.73 | 0.129 | 0.82 | |
| Paulstretch, step 2,048 | 0.995 | 0.17 | 7.55 | 0.177 | 0.69 | 3 of 5 |
| Paulstretch, step 4,096 | 0.994 | 0.23 | 7.52 | 0.005 | 0.60 | 3 of 5 |
| Random phases without lengthening, step 2,048 | 0.996 | 0.18 | 7.41 | 0.106 | 0.89 | 3 of 5 |
| The same, step 1,024 | 0.997 | 0.17 | 7.32 | 0.004 | 0.67 | 3 of 5 |
| Random phases in one block | 0.998 | 0.04 | 7.95 | 0.007 | 0.83 | 1 of 5 |
| Noise shaped by loudness in third-octaves | 0.998 | 0.08 | 7.71 | 0.005 | 0.65 | 1 of 5 |

- **Result:** the spread and the flatness lie outside for Paulstretch with step 2,048, as in the earlier test. The kind of sound is therefore not the reason. The beat separates the processes: it is 0.101 to 0.158 in the six real pairs, 0.088 to 0.216 in those with a step of 2,048, and at most 0.012 in all others.
- **What follows:** the return was likely made in blocks that advance by 2,048 samples. Whether that was Paulstretch stays possible, not likely.
- **Failed checks:** the mark for "likely" asked for all five measures.
- **Could not see:** other programs with the same step, other amounts of lengthening, and a further effect laid over the result.
- **Raw results:** `CHECKS.txt` and `limit17.txt` in the same folder

### Was LIMIT's sound once stored at a low sample rate?
Not at about 2,400 values a second, as far as 18 of the 24 sounds can show. Higher rates and the other six sounds remain open.

**Question:** [[wingset|WINGSET]]'s tone has faint copies around the multiples of 2,400 Hz, a trace of a low sample rate. Does [[limit|LIMIT]] have such copies?

- **Date:** December 24, 2026. **Status:** run once, with the criteria written first.
- **Inputs:** `one-offs/second-channel/LIMIT-lWOQ1qEzM0c.webm`, and a passage of WINGSET as a check.
- **Method:** the pattern of the low pitches of each sound was looked for, both ways up, around every rate from 1,700 to 16,000 a second.
- **Run:** `pairs.py` and `pairs2.py` in `analysis/limit-page/`
- **Result:** WINGSET gives 2,401 a second. LIMIT's sounds 1 to 12 and 19 to 24 show no common rate.
- **Control:** copies were added to eight of LIMIT's sounds, which were then compressed. At 2,400 a second six of eight were recognized; at 5,000 and 8,000 only two of eight, where six were required.
- **Failed mark:** "one rate in at least three sounds" was also met by the overtones of sounds 13, 14, 16 and 17, and by sounds 2 and 6 with their returns at scores of 0.03 to 0.04. The comparison with the control replaced it.
- **Could not see:** rates of 5,000 and more, any rate in sounds 13 to 18, and copies that a filter had removed.
- **Raw results:** `CHECKS.txt`, `pairs.txt` and `pairs2.txt` in `analysis/limit-page/`

### Does LIMIT's sound 12 return on the left side of sound 16?
Likely yes, in a changed form. Both sounds last 60 seconds and hold five bursts of noise at the same places, but the criteria set beforehand were missed.

**Question:** the left side of sound 16 in [[limit|LIMIT]] had been overlooked, because the first count took both channels together. Is it sound 12 again?

- **Date:** December 24, 2026. **Status:** run once. The likeness was seen in a picture before any mark was set.
- **Inputs:** `one-offs/second-channel/LIMIT-lWOQ1qEzM0c.webm`, each channel by itself.
- **Method:** the two spectrograms were laid on each other, the waves compared in pieces of 2 seconds, and the starts and ends of the bursts taken from each sound alone.
- **Run:** `returns.py` and `course.py` in `analysis/limit-page/`
- **Result:** the spectrograms score 0.69, where 0.85 was required. The waves do not agree. With the first rule for a burst there were five against four. With a rule added afterward both have five, and their middles agree within 0.2 seconds; their edges differ by up to 1.7 seconds.
- **Second check:** `coordinator_check.py`, separate code, finds 27 sounds when each channel is counted by itself, a left sound of 60.05 seconds from 44:27.2, and sound 12 as 11.6 decibels louder than the next loudest.
- **Could not see:** which change would turn one into the other. Two sounds that are only alike in kind are not excluded.
- **Raw results:** `CHECKS.txt`, `returns.txt`, `course.txt` and `coordinator_check.txt` in `analysis/limit-page/`

### Which chords lie under RUN's noise, and which song are they?
RUN holds 24 chords of 4.03 seconds each, in D flat major or B flat minor, with a second line above them from about 1:40. The song was not identified.

**Question:** can the music under the noise of [[run|RUN]] be separated, written down and named?

- **Date:** December 24, 2026. **Status:** run once. The chords were read by three programs that share no code.
- **Inputs:** RUN, 0:10 to 2:25. The chord collection [ChoCo](https://github.com/smashub/choco) v0.1.0, 20,167 songs (CC BY 4.0, two parts CC BY-NC-SA 4.0). 126 soundtracks held by this project, the first 10 minutes of each. NODE's melody.
- **Method:** the criteria were written first. The noise was compared with itself one to sixteen periods later and subtracted. Chords were read every 4.03 seconds from the sum of both sides, and again from the average of the places that repeat.
- **Run:** `loop.py`, `chords4.py`, `chords_b.py`, `control.py`, `line.py`, `confirm.py`, `tune.py`, `clips.py` and `compare.py` in `analysis/run-song/`, from the project folder. The check: `coordinator_check.py`.
- **Result, noise:** one loop of 0.7548 seconds until 0:24 (likeness 0.85 at any distance). From 0:48 the likeness falls from 0.40 to 0.01 within eight periods, as in an overloaded echo that feeds itself. Subtraction removes 14 decibels before 0:24 and at most 3 after 0:48.
- **Result, chords:** G♭maj7, A♭7, G♭maj7, Fm7; then D♭maj7 and E♭m7, four times; then the first four chords three times. The first two programs agree on root and kind in 24 of 24 places, where chance gives 5.3.
- **Third program:** it finds the listed root and kind as the best of 24 in 17 places, where 16 were asked. In the other seven the listed chord is among the best three, except in one. The listed order fits better than all of 10,000 shuffled orders.
- **Result, line:** A♭4, G♭4, F4, returning every 7.51 seconds (standard error 0.04), while two chords last 8.06. No overtones and no voice were shown.
- **Uncertainty of each chord:** the six places of the pattern occur four times each. With the four averaged and redrawn, the third program gives the listed chord in 82, 89, 81 and 96% of redraws for the first part, and in 39 and 100% for the second. In place of D♭ it prefers F minor (61%), which has three of the four notes of D♭maj7. These shares measure how steady the reading is, not how often such readings are right.
- **Result, song:** no song in the collection has the turn from the first part to the second. NODE's melody fits no better than its notes in random order, 68.5% of which do as well. No other soundtrack has the chords.
- **Tolerant search:** `fuzzy.py` repeats the search in all keys with these shares as weights, and allows a chord more or fewer at a cost. The best song scores 36.7 for both turns, where a perfect match gives 47.4. 200 invented progressions with the same pattern reach 39.7 on average, and 72% of them do as well or better. No song is therefore a candidate. The criteria were written before the search.
- **Missed marks:** planted random chords were recovered in 25 to 58% of places without the seventh, where 70% was asked. The reading therefore rests on the repeats and the key, not on this control. The mark for overload was missed as well.
- **Passed control:** of 14 notes of a known tune, laid in after 0:48 at the level of the chords' notes, 11 were read, and 12 to 14 after subtraction, where chance gives 0.8.
- **Changed after looking:** seventh chords and the test on repeats were added after the first results. All changes are in `CHECKS.txt`.
- **Could not see:** beats within a chord, chords before 0:48, a slowing that kept the pitch, a faint voice, and songs outside the collection.
- **Raw results:** the `.txt` files in `analysis/run-song/`

### Is the song in RUN another sound of the third channel?
The corner of RUN's picture says "Did you hear my song". Its sound was compared with the channel's other sounds. No common recording was found, and the song is unknown. RUN's own sound very likely holds chords in one key.

**Question:** is the sound of [[run|RUN]] the same recording as another sound of the [[third-channel|third channel]], or does it share notes or a beat with [[node|NODE]]'s melody?

- **Date:** December 24, 2026. **Status:** the search was run once. The notes were checked with two further programs.
- **Inputs:** RUN, 0:10.0 to 2:25.4. NODE's melody, first squeal, high noise and crunching. PORT (first 11:55), COEF, DIFF, NEO (7:30), and the first 10 minutes of GEN and of FORM 0 to 2. Controls: LOVE, DELOCK, REDLOC, RETIO, LIMIT and MOTH 0, at most 10 minutes each.
- **Method:** the criteria were written first. Pictures of the sounds by pitch and time were laid on each other at 193 speeds from 1/4 to 4, forward and backward. A match had to exceed the best control by 0.10. Then held notes, tuning and repeats were measured.
- **Run:** `song.py`, `chords.py`, `notes.py`, `second_check.py` and `coordinator_key.py` in `analysis/run-page/walk/`, from the project folder. `song.py` takes about 40 minutes.
- **Result, recording:** not found. NODE's sounds reach 0.18 at most, their controls 0.19 to 0.26. The long sounds reach 0.19, their controls 0.23.
- **Result, notes, 0:48 to 1:35:** 99.0% of the summed lengths of held notes fall in one key, D flat major or B flat minor. The same lengths given to notes at random do as well in 1.5% of cases. Notes change about every 4.0 seconds.
- **Third check, 1:35 to 2:20:** the key was suspected from a picture of the first stretch, so the second stretch, not analyzed until then, was counted by a separate program. Its seven most frequent notes are the seven notes of the same key. By chance this happens once in 792.
- **Result, NODE:** none of RUN's seven notes lies within a quarter of a semitone of NODE's, which is tuned about a third of a semitone lower. At another speed any two major keys can be aligned, so this shows nothing.
- **Result, beat:** undecided. NODE's beat is 0.378 seconds, with a margin of 0.31 to 0.41. RUN's noise repeats every 0.752 to 0.755 seconds.
- **Missed mark:** a measure of RUN's tuning failed (evenness 0.34, where 0.6 was asked).
- **Changed after looking:** the first tests of notes and beat failed, because they followed lines of the repeating noise. Both were rewritten.
- **Could not see:** NODE's melody, laid into RUN as a control, was found at equal loudness (0.35 to 0.45) and missed at half. No control was laid into the long sounds. Fainter copies, other performances, later parts of long videos, and the lost SERN and ZORO are not covered.
- **Raw results:** the `.txt` files in `analysis/run-page/walk/`

### What were NEO and FORM before they were stretched?

NEO and FORM had been slowed down. This test undid the slowing. FORM is a computer file with pictures in it, and NEO is 30 seconds of sound, probably a recording, whose content is unknown.

**Question:** what do the sounds hold once the stretching is undone?

- **Date:** December 23, 2026. **Status:** Run once, step by step. `run.sh` was written afterward and has not been run from start to finish.
- **Inputs:** [[neo|NEO]], [[form|FORM]] 0 to 2, and the 579 different soundtracks in `analysis/depth-elsewhere/list.tsv`.
- **Method:** the criteria were written first. Find the stretcher's path through each whole video, put the pieces back, and stretch again to check. Compare the restored sounds with each other and with every soundtrack. Look for widths at which the sound repeats.
- **Run:** `bash analysis/unstretched/run.sh EMPTYFOLDER PYTHON`, about two hours with a graphics card (an estimate)
- **Result:** NEO is 30.27 seconds slowed 14.89 times ([[test-log-soundtracks#which-programs-lay-pieces-of-exactly-these-lengths|later measured as 14.903]]), and each FORM 14 min 57 s slowed 4.2303 times. The FORMs are one sound cut in three, with a block of 11 min 27 s in it twice running. It is a computer file played as sound: 15 of 16 tones are 44,100 Hz divided by a whole number, within 0.01%. FORM 2 holds about 45 pictures of a round shape, at two sizes. (This entry first called them slices. [[test-log-soundtracks#which-file-is-forms-sound-and-what-do-its-pictures-show|They are the frames of an animation.]]) NEO has 50 Hz mains hum and no sign of a file.
- **Second check:** `lead_check.py` measures how busy each row of sound is, and looks for the distance at which that repeats. For the large pictures the best of 320 distances is 128 rows (0.91), and for the small ones the best of 160 is 64 (0.86). Drawn plainly, without shifting, the slices show the same round shape.
- **Other soundtracks:** no match at normal speed. The best scores are 0.54 for NEO and 0.31 for FORM, where reversed pieces reach 0.50 and 0.32.
- **Controls:** speech and tunes stretched by this project came back at 1.000. ROOT was found in LOCUS 12.
- **Failed checks:** FORM 2's left-out pieces score 0.849 (0.9 needed). The picture criterion asked for one width all through. The pictures were found by eye, at a width the row test gave. Three stricter tests of the cuts between the FORMs failed or could not tell. DELOCK was found in REDLOC only by a rule changed after seeing that control.
- **Changed on the way:** the path is held inside the method's 25 ms window. The search was repeated with clipped copies.
- **Could not see:** exact bytes, since the sound was clipped and compressed. Which file it is. Matches for NEO at another speed. A voice test was made later: [[test-log-sound#the-voice-in-other-long-videos|NEO does not hold the known voice]].
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/unstretched/`

### Which file is FORM's sound, and what do its pictures show?

FORM's sound is a computer file, and part of it draws small pictures. This test examined them. They are the frames of four animations, stored the way games store them, and one shows a landscape. The game was not identified.

**Question:** what kind of file is it, and what do the pictures in [[form|FORM]] 2 show?

- **Date:** December 23, 2026. **Status:** Run once, step by step. `run.sh` was written afterward and has not been run from start to finish. The landscape was checked again with a separate script.
- **Inputs:** the restored sounds of FORM 0 to 2, from `analysis/unstretched/`.
- **Method:** the criteria were written first, and several were changed on the way. Look at the 8 samples of each dot separately, and compare them with examples made for the purpose, of five ways to store numbers. Count back through the sizes. Find every stretch that repeats with a fixed picture length. Average the pictures of a set. Look for a center in each picture of the round thing.
- **Run:** `bash analysis/form-file/run.sh FOLDER EMPTYFOLDER PYTHON`
- **Result:** the pictures are frames of animations, not slices of a body. Four sets follow each other, with 34, 46, 47 and 51 pictures, each stored at several sizes, smallest first. The empty space matches an empty DXT1 block at 1.000 (half-floats 0.87, two floats 0.83). The round thing is in the set of 46. The mean of the set of 47 shows a landscape.
- **Comparisons:** means of the odd and even landscape pictures agree at 0.93, and at 0.25 when one is slid by 8 rows. Rings fit better than in row-shuffled copies in 46 of 46 pictures.
- **Second check:** `lead_check.py` averages the large and the half-size landscape pictures separately. The large mean, shrunk by half, fits the other at 0.63. The best at any other place is 0.53, partly because the bright band fits sideways too. By eye the two show the same slope, horizon and streaks.
- **Failed checks:** the likeness between sizes in the set of 46 is 0.86, 0.58, 0.72 and 0.21 (0.9 needed). No VTF header could be found. The half-size copies give the same center in only 5 of 46 pictures.
- **Changed on the way:** the 3D shape was dropped, since there is no body. The end of the 46-picture set was fitted after the first try failed. The landscape was noticed by eye, not predicted.
- **Could not see:** the file's name, the game, true colors, and what the round thing is. No Source engine file was at hand to compare. The examples made for the purpose were not stretched and restored.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/form-file/`

### What moves in FORM's pictures, and which game are they from?

This test looked at what changes from one of FORM's pictures to the next, and searched for the file online. Two sets are fixed views of landscapes. No fitting file was found among about 630,000 in public lists.

**Question:** what changes from picture to picture in [[form|FORM]] 2, can colors be recovered, and is the original file online?

- **Date:** December 23, 2026. **Status:** Picture part run twice with the same results; its main figures read again from the finished drawings. The search was run once.
- **Inputs:** the restored sound of FORM 2, from `analysis/unstretched/`. Public file lists on archive.org and GitHub.
- **Method:** average five neighboring pictures at a time and compare the groups. Subtract the mean and compare the remainder. Try 257 row lengths for the first set. Send colored pictures made by this project through the same equalizer and clipping. Calculate the size of each original file and look for it in the lists.
- **Run:** `bash analysis/form-game/run.sh FORM2.npy EMPTYFOLDER PYTHON` (2 minutes), `python3 analysis/form-game/lead_check.py`. The search scripts are in `analysis/form-game/search/`.
- **Result:** the set of 47 is a fixed view whose end joins its beginning. The set of 51 is another landscape, also a fixed view; whether it repeats is not shown. The set of 34 is 1,024 × 512, format DXT1. No .vtf file of a fitting size was found among about 630,000 listed, many of them duplicates.
- **Comparisons:** adjacent groups 0.783, upside down −0.13, moved by 8 rows 0.21.
- **Failed checks:** green and blue returned at 0.26 to 0.36 in the test picture, where 0.7 was required. Red worked there, but not in FORM, where the start of a block is uncertain. The first shape test for the set of 34 failed.
- **Changed on the way:** two apparent cuts in the set of 34 were slips of 6 and 12 samples in the restored sound. The shape test was replaced. The first rows of the drawn pictures were set by eye. A first search pass read sizes wrongly and was repeated.
- **Could not see:** colors, the game, the Steam Workshop, ModDB, and files packed inside maps and Garry's Mod addons.
- **Raw results:** `CHECKS.txt`, the `.txt` files and `search/results.txt` in `analysis/form-game/`

### Is LOYAL the duet of Taylor Davis and Lara de Wit?
Yes, for the sixth of LOYAL that could be compared (proven). There the public preview of the duet by Taylor Davis and Lara de Wit fits wave for wave: all 29 pieces of one second lie at one constant distance. mnat was right. The other five sixths were not covered. The song is not merely overloaded, however, and what was done to it is unknown.

**Question:** [mnat](https://github.com/MaheshNat/unfavorable-semicircle) named the recording in [[loyal|LOYAL]] on December 24, 2026, with details a day later ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl), `loyal_is_the_fairy_tail_duet`), after Lukidot had named the theme and linked a cover by Taylor Davis. This project had not held the recording. Is it the same one, and does LOYAL hold anything besides it?

- **Date:** December 25, 2026. **Status:** run once. The criteria were written first; a wrong assumption in the second part was corrected and is described below.
- **Inputs:** LOYAL (WebM); the 30-second preview from Apple's store, with the checksum that mnat gives; for comparison the preview backward, three other recordings, and copies of the preview treated by this project.
- **mnat's program:** `verify loyal-duet` was read, built and run without a network connection. It passes: 524.54 to 887.34 seconds of LOYAL, 10 of 10 parts, a [[words#term-match-correlation-or-likeness|likeness]] of 0.352 against 0.102 for the preview backward, and none of four rivals.
- **Own method:** LOYAL was played 12.10595 times as fast, a figure that this project had measured from the noise alone. Each second of the preview was sought in the whole of LOYAL by its wave between 100 and 1,500 Hz. Another performance of the tune cannot agree in this way.
- **Run:** `loyal20.py` to `loyal20g.py` in `analysis/mnat-round20/`; see `commands.txt`

| Compared with LOYAL | Pieces at one distance |
| --- | --- |
| The preview | 29 of 29, at 43.327 seconds of the recording's time |
| The preview backward | 1 of 29 |
| LOYAL 1% or 3% too slow or too fast | 1 of 29 each |
| Three other recordings | 1 of 30 each |
| A recording made as slow and harsh by this project, and sought in the same way | 20 of 30 |

- **Result, recording:** the preview lies from 524.5 to 887.7 seconds of LOYAL. The distance changes by 0.06 milliseconds over 30 seconds, so there is no cut in this part. The wave is upside down, as mnat reports.
- **Result, overload:** LOYAL stands at its highest or lowest value nearly always, and 83% of the time at the low one. The wave was therefore overloaded while shifted off its zero line.
- **Result, more than the song:** which end LOYAL stands at should follow from the song. It does in 80% of the cases (mean for the two ends), where the song overloaded by this project gives 96 to 100%. Another sound as loud as the song would lower the figure to 72 to 79%. The disagreement grows with the loudness of the song (0.53), however. An added voice (−0.18) or noise (−0.61) does not behave in this way. It therefore belongs to the song, as an effect or another version of the same recording. A fixed filter, and two overloads with a filter between them, do not explain it.
- **No lowered copy:** a copy of the song at 0.80 of its pitch, as in [[retio|RETIO]], would have been found clearly.
- **Two steps a value:** LOYAL has two steps for every value of the recording. They are not its left and right side read in turn, because both kinds of step follow both sides equally (0.29 and 0.31).
- **Failed checks:** the first two tests for a second sound assumed that the wave was overloaded about its zero line, and are void.
- **Could not see:** the other five sixths of LOYAL, which the preview does not cover; a sound quieter than the song by 10 decibels or more.
- **Raw results:** `CHECKS.txt` and `loyal20*.txt` in the same folder

::image analysis/mnat-round20/loyal-duet.png | Six seconds of the preview (top) and of LOYAL at its original speed (middle). Below, 27 milliseconds of both waves, LOYAL turned over: it leaves its upper end where the song goes strongly down

### Is ROOT's sound made from LOCUS's?

Heraclitus Akimbo and ben's fractals had heard that ROOT, on the disputed third channel, sounds like LOCUS. This test compared them. All of ROOT's sound comes from LOCUS 12.

- **Date:** December 23, 2026. **Status:** Run once, and checked with a separate script. It agrees with an earlier test of four one-minute pieces. `run.sh` was written afterward and has not been run from start to finish.
- **Inputs:** [[root|ROOT]], [[locus|LOCUS]] 12, and every other soundtrack of a minute or more in `analysis/sound-files/items.tsv`.
- **Method:** the criteria were written first, knowing the earlier result. Compare the waves over the whole length in blocks of 10 seconds. Then lay six 30-second pieces of ROOT over every soundtrack by notes and timing alone, at half to double speed, 12 semitones up or down, forward and backward. The filter test was added after the wave result.
- **Run:** `bash analysis/root-locus-sound/run.sh PYTHON`
- **Result:** yes, all of it. 99.9% of the blocks match at 0.9 or more. ROOT's sound is 0.039 seconds late and has less bass below about 6 Hz. Allowing for that, LOCUS 12 explains 99.96% of it. By notes alone LOCUS 12 scores 0.46 to 0.90, and the best of 122 others 0.18.
- **Second check:** `lead_check.py`, on six 20-second pieces, gives 0.96 to 0.97 against LOCUS 12, and 0.06 at most against LOCUS 0 and 5.
- **Other pairs:** no shared sound found for LOCK and RELOCK, BRILL 49999 and BRINE 11, 574016 and HARVEST, or UPRIGHT and DELOCK. This cannot be called a no.
- **Failed check:** the same search did not find REDLOC from DELOCK, so it misses badly distorted copies.
- **Could not see:** who made ROOT, or whether LOCUS 7 was used, which has the same sound file. Only 20 of the 122 others are over 4 hours long. For pairs other than ROOT, only the first 30 minutes of each soundtrack were searched, except HARVEST.
- **Raw results:** `CHECKS.txt`, `wave.txt`, `wave.tsv`, `filter.txt`, `summary.txt` and `out/` in `analysis/root-locus-sound/`

### Was ROOT's sound made from a YouTube copy of LOCUS 12?

YouTube keeps several copies of a video, each with its own small errors. This test found the errors of one of them, the WebM copy of LOCUS 12, in ROOT's sound. ROOT therefore needed nothing from the creator and could have been made by anybody.

**Question:** did whoever made [[root|ROOT]] have the creator's own file, or a copy from YouTube?

- **Date:** December 23, 2026. **Status:** Run once, step by step. `run.sh` was written afterward and has not been run from start to finish.
- **Inputs:** [[root|ROOT]] (Opus), and YouTube's two versions of [[locus|LOCUS]] 12: Vorbis (WebM, `youtube2`) and AAC (MP4, in `Unfavorable Semicircle Archive.rar`).
- **Method:** the criteria were written first, knowing the earlier filter result. The two YouTube versions differ only by their compression errors. Measure how much of that difference is in ROOT: 1 means made from the Vorbis version, 0 from the AAC one. Then read the rounding steps stated in the Vorbis file, and see whether ROOT is closer to that file than its own rounding error (E) allows for a sound made from the original.
- **Run:** `bash analysis/root-source/run.sh PYTHON WORK`
- **Controls:** sounds made here from the Vorbis version give 1.00 and 0.07 E. From the AAC version, 0.00 and 1.24 E. From a separate original, 0.50 and 1.17 E.
- **Result:** made from the Vorbis version. ROOT gives 0.99 at 20 to 170 Hz, 0.94 at 175 to 500 Hz, and 0.27 E (0.23 to 0.31 in all 40 pieces).
- **Second check:** `lead_check.py`, written separately, fits ROOT as a mix of the two versions at four places. It needs 0.95 to 1.03 of the WebM version and -0.03 to 0.05 of the MP4 one. It does not undo ROOT's bass cut, so more is left over than in the main test.
- **Changed on the way:** one control failed because its two copies were of unequal quality, and was replaced before ROOT was measured. ROOT then failed one condition: it holds more change than one Opus pass leaves. The rounding-step test was added because of that, with its criteria written before it was run.
- **Could not see:** who made ROOT, what the extra change was, or whether the sound came from LOCUS 7, whose sound file is the same.
- **Raw results:** `CHECKS.txt`, `controls.txt`, `root.txt`, `step_controls.txt`, `step_root.txt`, `steps.txt` and `lead_check.txt` in `analysis/root-source/`

### Are SQEN, RESQEN, WINGSET and LANYARD sums of two overloaded sounds?
Yes for SQEN, RESQEN and WINGSET (very likely), undecided for LANYARD. The wave changes between −0.95 and 0.95 almost only by way of 0, as a sum of two overloaded sounds does. The two sounds can be read apart only where one of them stands still. In SQEN this gives 4.8 seconds without any choice, and 4.6 seconds with one stated assumption.

**Question:** are the sounds of [[sqen|SQEN]], RESQEN, [[wingset|WINGSET]] and [[lanyard|LANYARD]] each two overloaded sounds added together, and can they be separated as in [[love#two-sounds|LOVE]]?

- **Date:** December 25, 2026. **Status:** run once. The criteria were written after a first look at the heights and before each program.
- **Inputs:** the one-channel soundtracks in `one-offs/second-channel/`. All copies held have one channel. Known sums: [[revi|REVI]] with both channels added, and [[jalvinsach|JALVINSACH]] from 1,000 to 1,060 s. Known single sounds: one channel of REVI's stereo copy, and [[bring|BRING]].
- **Method:** LOVE's two sounds have different heights, so that every sum of the two is unique. Here both have the height 0.475, so that 0 can arise in two ways. Three predictions of a sum were tested instead: the step stays 0.95 while its middle moves; changes from −0.95 to 0.95 rest at 0 on the way; and in an unbroken stretch with two heights the second half keeps the heights of the first.
- **Run:** in `analysis/sound-leads/`: `python -B layers.py WORK > layers.txt`, `python -B layers_two.py WORK > layers_two.txt`, `python -B layers_slow.py WORK > layers_slow.txt`; WORK is an empty folder

| Soundtrack | Windows of 0.05 s with two heights that are 0.95 apart (within 0.05) | Direct changes from −0.95 to 0.95 | Samples that contradict the sum in unbroken stretches |
| --- | --- | --- | --- |
| SQEN | 79% of 560 | 0.6% of 362 | 0.57% of 103,644; with the other heights 99.8% |
| RESQEN | 94% of 211 | 8.0% of 1,419 | no stretch of 0.5 s |
| WINGSET | 91% of 729 | 11.7% of 15,802 | 7.0% of 16,970 (5% allowed); with the other heights 97.4% |
| LANYARD | 40% of 204 | 14.7% of 980 | no stretch of 0.5 s |
| REVI, both channels (sum) | – | 5.2% | – |
| JALVINSACH (sum) | 87% of 183 | 0% | – |
| REVI, one channel (single) | – | 55.2% | – |
| BRING (single) | 0% of 135 | 98.9% | – |

- **Result, SQEN:** the pair of heights stands at −0.95 and 0, at 0 and 0.95, at −0.31 and 0.67, or at ±0.475, always 0.95 apart. From 35.0 to 39.6 s a second sound changes sides only 6 times while the first does so 267 times. The sum of the two then misses 0.42% of 197,993 samples; with the fast sound moved by 1,000 samples it misses 54%, with the slow one moved by a quarter of a second 33%.
- **Result, WINGSET:** for most of the time up to 1:14 and from 2:08 one sound plays alone, at ±0.475. From 1:16 to 2:08 there are three heights, so a second sound is added there.
- **Result, LANYARD:** it rests at 0 mainly in its pauses, and only 40% of its steps have the right size. The earlier finding stands that its two layers [[lanyard#five-beats|are not two unrelated overloaded sounds]].
- **Control:** the known sums and single sounds in the table. The mark for direct changes was 15%, which LANYARD meets only just.
- **Rival:** one overloaded sound over a slow offset. In SQEN the second sound rests at both of its limits and changes between them at once, which an offset does not do. For WINGSET and RESQEN the rival is excluded by the direct changes alone.
- **Failed checks:** a first rule that read every jump of 0.95 as one sound contradicted itself in 6 to 37% of the samples (2% allowed), and in the known sum REVI in 43%. It misses edges slower than 3 samples. WINGSET's stretches miss their mark.
- **Could not see:** which sound a change belongs to where three heights occur (31 of 106 half seconds in SQEN, 82 of 285 in WINGSET), whether the two sounds are the left and right channel of one recording, as in REVI, and what they are. The separated pieces are too short for a search in other soundtracks.
- **Raw results:** `CHECKS.txt`, `layers.txt`, `layers_two.txt` and `layers_slow.txt` in the same folder

::sound analysis/sound-leads/sqen-0m35-as-it-is-then-fast-sound-then-slow-sound.mp3 | SQEN from 0:35.0 to 0:39.6 as it is, then the faster sound, then the slower one, separated by this project under the assumption that a change belongs to the faster sound unless the heights forbid it

::sound analysis/sound-leads/sqen-one-sound-alone.mp3 | Six stretches of SQEN, 0.5 to 0.9 seconds long, in which one sound stands still and the other can be read without a choice

### Can the two added sounds of WINGSET and SQEN be pulled apart?
Not with the method tried. A trained network had to tell the two sounds apart in at least 8 of 10 sums made by this project from known sounds. Its second version did so in 3 of 10, so it was not used on [[wingset|WINGSET]] or [[sqen|SQEN]].

**Question:** where the sum of two equally loud overloaded sounds is 0, one sound is up and the other down. Can a model that has learned one of the sounds say which is up, so that each can be heard alone?

- **Date:** December 26, 2026. **Status:** run once in two versions. The criteria were written before the ten sums were run, and before WINGSET or SQEN was opened for this test.
- **Inputs:** 25 known sounds, among them the separated sounds of [[jalvinsach|JALVINSACH]] and [[love|LOVE]]. Those not overloaded already were made too loud by this project. In each sum the first sound plays alone for 57 seconds, of which 55 are used, and then both play for 30. The sums were stored as MP3 and then as Opus, as the videos' sound was.
- **Method:** a network learns from the 55 seconds, over which other sounds are laid, and never the second sound of the sum or another sound of the same video. It then says for each place at 0 whether the first sound is up. The first version sees about 0.09 seconds around each place and then learns from its own answers, twice. The second sees about 1.0 second, without its own answers. One choice is one change into or out of 0: which sound changed?
- **Run:** in `analysis/sums-apart/`: `python -B sources.py WORK > sources.txt`, `python -B gate.py WORK 1 1 2 3 10 9`, `python -B gate2.py WORK 1 2 3 4 5 6 7 8 9 10`; WORK is an empty folder. PyTorch on the processor, about 11 minutes a sum
- **Criterion:** at least 0.90 of the choices right, and at least 0.15 above always naming the sound that changes more often, in 8 of 10 sums

| Sum | Choices | Always naming one sound | First version | Second version | Criterion, second version |
| --- | --- | --- | --- | --- | --- |
| JALVINSACH's sound A + its sound B | 2,845 | 0.532 | 0.666 | 0.672 | Not met |
| LOVE's louder sound + its quieter sound | 3,270 | 0.807 | 0.863 | 0.800 | Not met |
| [[loyal|LOYAL]] + [[brill-49999|BRILL 49999]] | 2,630 | 0.699 | 0.562 | 0.466 | Not met |
| [[bring|BRING]] + LOVE's louder sound | 1,904 | 0.563 | not run | 0.662 | Not met |
| JALVINSACH's sound B + LOYAL | 2,788 | 0.616 | not run | 0.940 | Met |
| [[crimp|CRIMP]] + JALVINSACH's sound A | 512 | 0.777 | not run | 0.221 | Not met |
| [[retio|RETIO]] + [[relock|RELOCK]] | 29,803 | 0.689 | not run | 0.904 | Met |
| BRILL 49999 + RETIO | 27,303 | 0.683 | not run | 0.535 | Not met |
| [[lock|LOCK]] + BRING | 12,232 | 0.606 | 0.984 | 0.995 | Met |
| LOVE's quieter sound + JALVINSACH's sound B | 1,273 | 0.510 | 0.746 | 0.603 | Not met |

- **Result:** the first version met the criterion in 1 of 5 sums and was stopped, since 8 of 10 could no longer be reached. The second met it in 3 of 10.
- **Control:** always naming one sound, in the table. The true sides, fed into the count, give 1.000 in every sum.
- **Why it fails:** in one sum outside the ten, with [[cullet|CULLET]] as the known sound, the network was right at every choice where the sum held a part of CULLET that it had learned, and at 0.39 where it held a later part. With another second sound the later part gives 0.69. It learns the recording by heart. A share below 0.5, as in two of the ten sums, probably means that it takes one sound for the other.
- **Its own sureness does not help:** among the choices to which the second version gives 0.80 or more, 0.205 to 0.999 are right, depending on the sum. A doubtful separation can therefore not be recognized from the network's answers.
- **Failed checks:** the criterion itself, twice. Learning from its own answers helped the first version in four of five sums, and harmed the second in the two practice sums, so it was left out there.
- **Could not see:** anything about WINGSET or SQEN, which were not measured. Two sounds that change sides at the same instant. The result holds for this method only, and does not show that the sounds cannot be separated.
- **Raw results:** `CHECKS.txt`, `sources.txt`, `practice.txt`, `by_heart.txt`, `gate.txt` and `gate2.txt` in the same folder

### Is REVI's soundtrack two overloaded sounds laid over each other?

REVI's one-channel soundtrack is the left and right channel of a stereo sound added together (proven), and each channel was very likely overloaded by itself. A stereo copy shows both channels, but what the recording is remains unknown.

- **Date:** December 23, 2026. **Status:** Run once, step by step. The full script has not been run from start to finish.
- **Inputs:** REVI's one-channel file (two copies, identical sound) and a viewer's stereo re-upload on YouTube. For the search, 577 soundtracks including REVI's own two files, and ZUFCHO's handshake. For the side checks, samples of RESET STRANGE YD and BROTHER 3.
- **Method:** the criteria were written first, and additions are dated. The height of the one-channel wave was compared with the sides of the two channels: at the top both must be up, at the bottom both down, in the middle opposite.
- **Run:** `bash analysis/revi-layers/run.sh WORK PYTHON`; the script's comments say what WORK must hold
- **Comparisons:** the channels laid 1,000 samples wrong; one channel moved by 1 to 14 seconds; pieces played backward; files and mixtures made by this project.
- **Result, sum:** 0.80% of 1,064,832 samples contradict it; laid wrong, 69%. Every stretch stays under 2%.
- **Result, the two sounds:** the channels have unlike waves (0.12) but the same tones at the same moments (0.579; moved, at most 0.239). They are one stereo recording.
- **Result, form:** the tones of the start come again after 30.2 seconds, but the wave does not repeat. No clock was found.
- **Result, search:** no match from 8 times faster to 64 times slower. The nearest to its mark is COEF, 0.264 (mark 0.283). The handshake was not found.
- **Result, side checks:** RESET STRANGE YD shows no three heights in five samples of 20 seconds. BROTHER 3 shows them in one of 30 stretches, not evenly spaced.
- **Second check:** `second_route.py`, written apart from the others, uses jumps in odd seconds only. At 93.3% of 6,366 jumps exactly one channel changes, in the right direction; laid wrong, 12 to 13%. The criterion was 95%.
- **Third check:** `lead_check.py` takes the mean height of the one channel for each pair of sides. With both channels up it is +0.974, with both down −0.974, and with one up and one down −0.001 and 0.000.
- **Failed checks:** the mean of the channels has a likeness of 0.930 with the one-channel file (mark 0.95). Neither channel passes the strict rule for two heights. Compression explains this only in part.
- **Changed on the way:** the stereo copy was found after the first steps, and its criteria were added then. The second check counted some jumps twice and was mended once. The clock program was rewritten to use less memory.
- **Could not see:** who folded the sound; a clock at the file's own 44,100; the handshake at 16 times slower or more; soundtracks not held.
- **Raw results:** `CHECKS.txt`, `heights.txt`, `clock.txt`, `shares.txt`, `channels.txt`, `stretches.txt`, `own_test.txt`, `second_route.txt`, `second_route-first.txt`, `search.txt`, `search.tsv` and `side_checks.txt` in `analysis/revi-layers/`

### Is NEO's restored sound in another soundtrack at another speed?
No copy was found of the 30 restored seconds of [[neo|NEO]] in 556 other soundtracks, at 1/8 to 8 times the speed, forward or backward, with the pitch moved or kept. Clear and strongly distorted copies made for the test were found. A copy much quieter than another sound over it, or changed as much as [[redloc|REDLOC]] against [[delock|DELOCK]], is not excluded.

**Question:** is NEO's restored sound in another soundtrack at another speed?

- **Date:** December 25, 2026. **Status:** run once. The criteria were written before the search. The limit was changed after a first look, and the test with distorted copies was added after the result; both are dated in `CHECKS.txt`.
- **Inputs:** NEO's sound with the stretching undone (`analysis/unstretched/neo-restored-whole.mp3`), left and right side, and every soundtrack of `analysis/side-difference/list.tsv` except NEO and three videos with the sound of [[moth|MOTH]] 0. 556 have sound, 173.8 hours in all; 21 are silent.
- **Method:** compare 60 bands of pitch from 200 to 6,400 Hz over time. NEO's 30 seconds were cut into three thirds and laid on each soundtrack at 279 speeds, 1.5% apart, as a tape (pitch moves with the speed) and as a change of tempo (pitch kept), forward and backward. The score is the mean likeness of the three thirds in line.
- **Run:** `python -B analysis/small-picture-leads/neo_plant.py WORK`, `neo_search.py WORK`, `neo_tally.py WORK` and `neo_wave.py WORK`; 44 minutes with a graphics card
- **Result:** the highest scores of NEO are 0.187 at less than half the length, 0.191 at 1/2 to 2 times and 0.178 at more than twice. NEO with its pitches upside down, which can match only by chance, reaches 0.179, 0.193 and 0.155.
- **Leads:** 21 places lie slightly above that luck, counted by the whole or by a single third. In the 12 strongest no piece of the wave agrees (highest mean likeness 0.28; 0.5 asked).
- **Control:** 12 copies of NEO were planted at 0.15 to 7 times, half of them at half the loudness of another sound. 10 were found, at 0.378 to 0.761. The two missed lay under another sound: a change of tempo to 0.6 (0.178) and a tape at 7 times (0.077).
- **Control, distorted copies:** 8 of 8 were found (0.553 to 0.775), at 0.4 to 2.5 times, cut off 20 decibels above full scale, four of them also limited to 150 to 2,500 Hz with noise added.
- **Control, known pair:** 30 seconds of [[rate|⊕RATE]] were found in [[sn-brother|⊕BROTHER]] 16 at 0.874 times, which is 1/1.144 (0.541).
- **Rival:** hum, clicks and loops match each other in many soundtracks. The upside-down copy has the same loudness over time and shows how much that gives.
- **Failed checks:** 30 seconds of REDLOC were not found in DELOCK, although they share a recording; the mark had asked for it. Eight random sections of other soundtracks were meant as a measure of luck, but score up to 0.917 because they share loops and samples with other videos. NEO is under all of these limits as well. The wave test found 5 of 6 planted tapes and none of 6 changes of tempo, so leads of the second kind rest on the first score alone.
- **Could not see:** a copy of only a part of the 30 seconds shorter than a third, sounds above 6,400 Hz, and copies under a louder sound at the ends of the range.
- **Raw results:** `CHECKS.txt`, `neo_tally.txt`, `neo_wave.txt` and `neo_distorted.txt` in `analysis/small-picture-leads/`

### How were NEO, FORM, HARVEST, LIMIT and CLEAN stretched?

Programs that slow a sound down leave different traces. This test compared five soundtracks with known methods. NEO and FORM were slowed by the method that Audacity uses, CLEAN by plain slowing, and LIMIT possibly by the Paulstretch method.

**Question:** which kind of program slowed these sounds down, and by how much?

- **Date:** December 23, 2026. **Status:** Run once, step by step. The full script has not been run from start to finish.
- **Inputs:** [[neo|NEO]], [[form|FORM]] 0 to 2, [[harvest|HARVEST]], [[limit|LIMIT]] (WebM), [[clean|CLEAN]] 0 and 1. Comparisons: three public-domain tunes, a computer voice, a recorded test voice and a public speech.
- **Method:** the criteria were written first. Stretch the ordinary sounds with each method, save them as YouTube did, and set a rule on three of them. Test it on the other three, then use it on the videos. A method can be named only if 9 of 10 test sounds come out right.
- **Run:** `bash analysis/stretching/run.sh WORK PYTHON`, about 1.5 hours
- **Comparisons:** 110 test sounds, 40 more for Paulstretch, and 24 pairs put through Paulstretch twice.
- **Result:** NEO and all three FORMs are cut into pieces every 5,160 samples, as Audacity's low-quality Change Tempo does. NEO was slowed 14.9 times, the FORMs about 4.2. HARVEST is 5,000 points a second joined crudely. LIMIT's copies differ much as two Paulstretch runs do, with the same beat of 2,048 samples, but not in every measure. CLEAN is plain slowing, going by the earlier comparison of its copies.
- **Second check:** `undo.py` follows the pieces one by one. It reads 14.88 for a sound that this project slowed 14.89 times. Put back together, NEO and FORM lose the mark. `lead_check.py`, written separately, asks how well each moment repeats a piece later. That comes and goes every 5,159 or 5,160 samples in both places tried in NEO and all nine in FORM, and not in DELOCK.
- **Failed checks:** clean plain slowing, ffmpeg's atempo and Rubber Band cannot be named. Paulstretch passed only in a second test, for steps of 2,048 and 4,096. LIMIT missed two of five measures, and one copy alone does not show the mark (7 of 16 sounds, 8 needed).
- **Changed on the way:** two rules were mended on the training sounds, before the test.
- **Could not see:** Audacity's high-quality option (SBSMS), steps of 1,024 or less, and which program was used, since several share the method.
- **Raw results:** `CHECKS.txt`, `known.txt`, `test.tsv`, `test2.tsv`, `real.tsv`, `undo.txt`, `undo_check.txt`, `harvest_steps.txt`, `limit_extra.txt` and `pairs_*.txt` in `analysis/stretching/`
