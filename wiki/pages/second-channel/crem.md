---
title: CREM
family: Voices and songs
tags: [moving picture, speech, the poem, found by this project, first published by mnat, spoken words]
summary: "A video of 1 minute 33 seconds, whose first 41 seconds are distorted speech. It is very likely [[poem|the poem]] from FEND read aloud. The evidence is strong for lines 7 to 12 of its 19 lines and weaker for lines 1 to 6."
date: 2016-05-24
group: second
state: open
shows: "Moving lines, over speech that is very likely the poem"
channel: "[[second-channel|Second channel]]"
length: "1:33"
sources: [CREM]
evidence:
  - analysis/crem-end/CHECKS.txt | whether the voice goes on into line 13
  - analysis/crem-end/coordinator_check.txt | the sound after line 12, by separate code
  - analysis/poem/crem | scripts and results of the main tests
  - analysis/poem/crem/CHECKS.txt | the tests as planned, and their outcome
  - analysis/poem/voices/crem.txt | lines 7 to 12 with another comparison sound
  - analysis/crem-control/report.txt | the same test on 24 readings whose words are known
  - analysis/crem-page/walk/order_test.py | the short test, planned in PLAN.txt beside it
---
CREM is a video of 1 minute 33 seconds, posted on May 24, 2016, two days before [[fend|FEND]]. For its first 41 seconds a distorted voice speaks, and the rest is silent. The speech is very likely [[poem|the poem]], read aloud. Of the 19 lines, the voice very likely reads lines 7 to 12, from "A day in a drop" to "A source of lost ancient wishes", and likely also lines 1 to 6. The order of the lines is shown only for lines 7 to 12, and whether the voice begins line 13 is [not settled](#line-13). The poem is stored as text in the sound of FEND, where this project found it in December 2026.

::sound analysis/poem/crem/CREM-whole-cleaned.mp3 | The whole reading, with the noise reduced by this project

::video one-offs/crem | [Original link](https://www.youtube.com/watch?v=XCDr5WjuMbw), [mirror](https://www.youtube.com/watch?v=ybVYiDt4sB4)

| Statement | Certainty | Reason |
| --- | --- | --- |
| The voice reads lines 7 to 12, in that order | Very likely | In the main test, lines 7 to 12 as a group fit better than all 719 other orders and 1,000 other verses[@3]. Tested singly, lines 7 and 8 [did not meet the criterion](#test-of-single-lines). Two other programs [could not decide](#tests-that-failed): with them 440 of 1,000 other passages did as well as the poem |
| The voice reads lines 1 to 6 | Likely as a group. Their order is not shown | They fit better than 1,000 other verses, but 4 of 119 wrong orders fit as well, so the group did not meet [the criterion](#test-of-the-whole-text). [[test-log-sound#does-a-faster-playback-settle-crems-lines-1-to-6-and-line-13|Played faster]], they fit no better than 102 of the 1,000 verses |
| Each single word is as in the poem | Not shown | Most words were not tested, and in line 11 the voice likely says "such as" instead of "such is" |
| The voice begins line 13 and breaks off | Possible | mnat states it, without a test of that line alone. There is room for it, but 41 of 1,000 other verses fit the end as well |
| Who or what speaks | Unknown | The test made could not tell voices apart |

## Picture and sound

The picture is 32 pixels wide and high, in shades of gray, white in its upper part and black in its lower part. Between them short level lines, arranged in steps, shift until the last second. In the last half minute the black part grows. What it shows is unknown.

::image analysis/crem-page/walk/frames.png | Four of the 2,816 frames, each pixel enlarged

The sound begins at 1.2 seconds and ends at 40.9. After that every sample is zero, so that nothing more is spoken. The two channels are nearly the same.

::image analysis/crem-page/walk/plan.png | Loudness of the whole soundtrack, and the two groups of lines that were tested separately

## Where each line falls

The times come from fitting the text to the sound, and are rough. On [readings with known words](#known-readings) the program places the start of a line about 0.8 seconds too early, and 90% of the starts lie within 1.3 to 3 seconds. Two [other programs](#tests-that-failed) place the beginnings in CREM up to 1.8 seconds later. The last column gives how many of 40 other pieces of verse fit the place as well as the line does ([method](#test-of-single-lines)). It counts as evidence only for lines 7 to 12.

| Line | Text | Time | Other verses that fit as well, of 40 |
| --- | --- | --- | --- |
| 1 | By the swing of the square man | 0:01 to 0:04 | 0 |
| 2 | the tide of the seawater | 0:04 to 0:07 | 0 |
| 3 | seeps beneath the hidden rock | 0:07 to 0:10 | 30 |
| 4 | In the murkiness a generation will soon arrive | 0:10 to 0:14 | 0 |
| 5 and 6 | Violet orange often gives rise to the the blue moon of yesteryear | 0:14 to 0:20 | 9 |
| 7 | A day in a drop, is an ocean in a monsoon | 0:19 to 0:24 | 3 |
| 8 | To generate clouds a storm becomes frightened. | 0:24 to 0:27 | 1 |
| 9 | A synchronized system is well distilled. | 0:27 to 0:30 | 0 |
| 10 | While, truth is carefully allocated | 0:30 to 0:32 | 0 |
| 11 | Such is a message of a simple thing. | 0:32 to 0:35 | 0 |
| 12 | A source of lost ancient wishes. | 0:35 to about 0:38 | 0 |

::image analysis/crem-end/last-ten-seconds.png | The last ten seconds of CREM. White is loud. The words stand where the program places them if line 13 follows; that it does is not shown

Lines 1 to 6 and 7 to 12 were fitted separately, so line 7 seems to begin before line 6 ends.

## Evidence that it is the poem <span id="how-we-know"></span>

### Suggestions and transcripts from before the poem was read

In August 2016 23Daves wrote on [Reddit](https://www.reddit.com/r/UnfavorableSemicircle/comments/4xlcay/) that "the rhythm of the words, and the regular pauses, sound like someone reading a poem"[@6]. thisiss agreed: "it does sound read and in stanzas."

Five phrases in the [transcripts](#what-people-hear) of 2016, written ten years before the poem was read from FEND, resemble it:

| Heard in 2016 | Poem | Place in the poem |
| --- | --- | --- |
| "the generational divide" | a generation will soon arrive | Line 4 |
| "frightened" | becomes frightened | Line 8 |
| "a system" | A synchronized system | Line 9 |
| "the truth is … allocated" | truth is carefully allocated | Line 10 |
| "such as" | Such is a message | Line 11 |

The order is the same in both. Most other phrases do not resemble the poem, so that the likeness was a reason for a test and no proof.

Two related speech programs had also been run on 30 cleaned versions of the sound before the poem was known. From 0:24 to 0:36 both gave "such", "system", "allocated" and "truth", which are in lines 9 to 11. Both also gave "second", which is not in the poem.

::sound analysis/voice-hunt/clips/01-CREM-0m24-cleaned.mp3 | 0:24 to 0:41, noise reduced
::sound analysis/crem-page/walk/crem-24s-as-posted.mp3 | The same, not cleaned. This project raised the volume by 15 decibels

### Test of the whole text

The test compares how well the sound is fitted by the poem, by other verse, and by the poem's own lines in a different order.

A program for recognizing speech can also be given a sound and a text, and then returns how probable the text is for that sound. The test has four steps:

1. The sound was prepared in eight ways: at two speeds, with and without weakened low pitches, and with and without noise reduction. The results were averaged.
2. The poem's first 12 lines were divided into two halves at 19.5 seconds.
3. The program prefers ordinary English, whatever the sound. To cancel this, each text was also scored against a comparison sound, and the second score was subtracted from the first.
4. Each half was compared with all its wrong orders and with 1,000 passages of the same length from two collections of verse. The criterion, set before the first run, was that the poem beat all of them.

| Part | Score of the poem | Best wrong order | Best of 1,000 other verses | Result |
| --- | --- | --- | --- | --- |
| Lines 1 to 6 | 21.2 | 25.2 (4 of 119 as good) | 8.2 | Not met |
| Lines 7 to 12 | 51.5 | 41.4 (none of 719 as good) | 12.9 | Met |
| Lines 13 to 19, tried on the first half | 6.0 | 10.3 | 10.9 | Not met |
| Lines 13 to 19, tried on the second half | 2.9 | 5.8 | 13.6 | Not met |

A higher score means that the text is more probable for this sound. Only the scores of one row can be compared. Each further point multiplies the probability by 2.7, so that a lead of 10 points, as that of lines 7 to 12 over their best wrong order, means about 22,000 times as probable. By chance the right order would lead all 719 others one time in 720.

The figures are those of the last and largest of three runs, which used every possible wrong order. All three had the same outcome.

Both halves had to meet the criterion, so the test as a whole was not passed. Lines 5 and 6 are scored as one piece, so the first half has 119 wrong orders. Lines 13 to 19 as a whole do not fit either half. This does not exclude that line 13 is begun at the very end.

<details class="data" markdown="1"><summary>The comparison sound, and the two earlier runs <span id="fold-the-comparison-sound-and-a-second-run-with-another-one"></span></summary>

The first run compared each half with 100 wrong orders and 100 other verses[@1]:

| Part | Score of the poem | Best wrong order | Best other verse | Result |
| --- | --- | --- | --- | --- |
| Lines 1 to 6 | 20.8 | 25.0 (4 of 100 as good) | 8.1 | Not met |
| Lines 7 to 12 | 48.2 | 33.1 (none as good) | 7.3 | Met |

For lines 7 to 12 the average wrong order scored 16.9 and the average other verse −2.3.

The comparison sound of this run was 42 seconds of [[broad|BROAD]] from 7:20, which was taken for a distorted voice but is [[test-log-files#which-files-are-played-in-broad|a computer program played as sound]]. A [[test-log-sound#do-other-videos-read-the-poem|later run]] on lines 7 to 12 used a real voice under heavy noise instead, the one that reads the alphabet in [[harvest|HARVEST]]. The poem scored 49.2, the best of 100 wrong orders 33.6, and the best of 1,100 other verses 10.8. The last run, whose results are in the table above this box, used the same voice.

Without the subtraction, no wrong order fits either half as well as the poem.

</details>

### Test of single lines

Each line in turn was exchanged for 40 other pieces of verse with the same number of letters, with the rest of the half unchanged. The criterion was to beat all 40, which lines 9 to 12 met and lines 7 and 8 did not. In the first half lines 1, 2 and 4 beat all 40, but by a rule set beforehand this does not count, because the half did not meet its criterion.

### A short test that can be repeated

The order of lines 7 to 12, and only this, can be tested with the program [`crem_order.py`](/wiki/file/checks/crem/crem_order.py), in the box "[Check this page](#check-this-page)". It uses only the sound as posted, and no comparison sound, because all the texts have the same words.

1. [[downloading|Download]] the video with `python3 get_files.py files.tsv CREM --archive 2019`.
2. Install Python with `numpy`, `torch` and `transformers`, and `ffmpeg`. The first run downloads the program [Whisper](https://github.com/openai/whisper) large-v3, about 3 GB. With a graphics card the test takes 17 seconds and 3.9 GB of memory, after the download. Without one it needs 8 GB and about 20 minutes.
3. Give the command `python3 crem_order.py CREM-XCDr5WjuMbw.webm`, with the name of the downloaded file.

The expected results, whose last digit can differ, are:

| Stretch | Right order | Best wrong order | Average wrong order | Wrong orders that fit as well |
| --- | --- | --- | --- | --- |
| From 0:19.5 on | −231.3 | −239.7 | −260.7 | 0 of 100 |
| Control, 0:00 to 0:19.5 | −266.7 | −261.0 | −268.8 | 25 of 100 |

The control, a stretch in which other words are spoken, tests whether the program prefers the right order as better English, whatever is said.

The picture shows the results of an [earlier version](/wiki/file/analysis/crem-page/walk/order_test.py) of this program, which uses other wrong orders and also counts the mark for the end of the text, so that its scores differ slightly from those of the table[@5].

::image analysis/crem-page/walk/orders.png | Each gray line is one wrong order. The right order (orange) leads only on the stretch where the voice is thought to read it

### Alternative explanations <span id="rival-explanations"></span>

- **Any English verse would fit.** In the main test none of 1,000 passages for each half did. In the first run none of 100 did either, but without the subtraction 4 and 1 did.
- **Another text with lines of the same length.** If only rhythm mattered, other verse of equal length would fit in place of a line. For lines 9 to 12 none of 160 pieces did; for lines 7 and 8, 4 of 80 did. A whole text of this kind was not tried.
- **The words of the poem in another order.** This explanation is contradicted for lines 7 to 12, but not excluded for the first half.
- **The test finds the poem in any distorted sound.** To examine this explanation, the test was applied to [[test-log-sound#do-other-videos-read-the-poem|four other videos]], with single lines and groups of lines. All 170 tests failed[@4], as did lines 13 to 19 on CREM.
- **Another text that shares some of these lines.** Not excluded; none is known.

### The same test on readings with known words <span id="known-readings"></span>

To measure how often the test errs, this project [[test-log-sound#how-often-does-the-test-used-on-crem-err|applied it]] to 24 recordings of printed verse from LibriVox, a public library of readings. Six lines of each were distorted, with noise or by removing the pitch, until a speech program could write down at most 1% of the main words. In CREM it writes down 1.2% in the first half and none in the second. The results were[@2]:

| Measured | With noise | Without pitch |
| --- | --- | --- |
| Little-known poems recognized, of 20 | 13 | 7 |
| Famous poems recognized, of 4 | 4 | 2 |
| Texts accepted that were not read, of 24 | 0 | 0 |
| Single lines that are read and pass | 50% | 39% |
| Single lines that are not read and pass | 4% | 2% |

The test often misses a text that is read, and it never accepted one that is not. A failed test is therefore weak evidence, and a passed one strong. A line that fails alone may still be read.

CREM's own distortion is unknown and resembles neither of the two exactly, so the rate of error for CREM itself is not known. This, and the order of the first half, are why the reading of lines 7 to 12 is called very likely and not proven, and that of lines 1 to 6 likely.

<details class="data" markdown="1"><summary>Two programs for single letters, which could not decide</summary>

<span id="tests-that-failed"></span>Two other programs, which recognize single letters without knowing English, were tried first. With them 2 of 1,000 wrong orders and 440 of 1,000 other passages did as well as the poem. They recognize too few letters in CREM for a decision, and their results on single words were discarded. They supplied the dividing point of 19.5 seconds. The program of the main test begins line 7 at 19.1, so the cut may fall just inside it.

</details>

### The test by mnat

[mnat](https://github.com/MaheshNat/unfavorable-semicircle) published a separate test on December 25, 2026 ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/main/findings/findings.jsonl), entry `crem_speaks_lines_of_the_fend_poem`)[@7]. It asks how much each text gains from the sound in a program for recognizing speech. The poem came first among 51 poems, the other 50 being from Palgrave's anthology, and first among itself and 50 versions with its lines shuffled. With the sound played backward it fell to places 32 to 47. A second program put it first among the shuffled versions, but only 15th of 51 among the poems. This project has not repeated the test. It supports the main result that the text is the poem, but does not settle line 13, for which mnat gives no separate figure.

mnat also examined a report that the players show CREM as slightly longer than its sound. The difference is 11.6 to 37.8 milliseconds of silence that the formats add, without hidden data.

## Differences from the written poem

Alternative wordings were compared in the same way. A difference counted if it reached 3 points and at least seven of the eight versions agreed.

| Line | Written | Alternative | Result |
| --- | --- | --- | --- |
| 11 | such is a message | such **as** a message | The alternative fits better, by 4.1 to 4.3 |
| 10 | While, truth is | While the truth is | The written form fits better, by 5.0 |
| 9 | distilled | still | The written form fits better, by 4.4 |
| 2 | the tide of | the time of | The alternative fits better, by 3.6. It does not count, because the half did not meet its criterion |

On the readings with known words, the program never favored "as" by more than 1.9 points in 20 trials where the reader said "is". The voice therefore likely says "such as". An "is" pronounced like "as" would give the same result.

Eighteen other pairs, such as "drop" and "drip", or "the blue" and "the the blue", could not be decided.

## Open questions <span id="what-is-not-known"></span>

- **The voice.** It could not be determined whether there is one speaker or two, whether the voice is a person or a program, or whether it is [[unknown-voice|the usual voice]], as thisiss [thought in 2016](https://www.reddit.com/r/UnfavorableSemicircle/comments/4xlcay/). A program that compares voices found pieces of CREM no more like each other than like BROAD, which is no voice (0.71 and 0.70, where 1 is identical).
- <span id="line-13"></span>**The last second.** Line 12 ends at about 37.7 seconds. About one second of voice-like sound follows, most of it from 39.7 to 40.7. mnat stated on December 24, 2026, that the voice goes on into line 13, "The time of tommorow is the bed of tracks", and stops in the middle of it. [[test-log-sound#does-crem-go-on-into-line-13|A test]] did not settle this: the line fits better than most other verse, but 41 of 1,000 verses fit as well[@8], and the test misses most lines that are cut off. [[test-log-sound#does-a-faster-playback-settle-crems-lines-1-to-6-and-line-13|Played 1.5 times faster]], the end fits no better: 501 of 1,000 other verses do as well[@9].
- **The speed.** mnat's program gives 1.25 as the speed for playing CREM, without a reason. Lines 7 to 12 have 2.31 words a second, as in ordinary reading of verse; 1.25 times faster, only 1 of 24 readers would keep pace. A speech program is surest of the text at about 1.4 times, but [[test-log-sound#were-crem-and-depth-slowed|this test failed]] on known readings.
- **The rest of the poem.** No recording of lines 14 to 19 has been found. CREM does not reach "bureaucracy belated" and "at a cost and", which [[holdout#the-text|HOLDOUT]] adds in lines 15 and 16.
- **The order of making.** Whether CREM or the written text was made first is unknown. CREM was posted two days earlier.

## Transcripts by listeners <span id="what-people-hear"></span>

On May 24, 2016, unfavorablist [gave the first fragments](https://www.reddit.com/r/UnfavorableSemicircle/comments/4krudr/), among them "frightened" and "allocated", which are in the poem. Fiddlerblue and thisiss then wrote the speech down. The two versions agree mainly near the end, from "frightened" to "allocated". Before cleaning the sound, thisiss had heard quite different words elsewhere. Of the 46 main words in lines 1 to 12 of the poem, the listeners found 5 or 6. Without the text, the program Whisper found one and Parakeet v3 found five. The community also has an [isolated version of the dialogue](https://www.dropbox.com/s/r1jjlj822c9yngv/CREM%20Dialogue%20Isolated.wav?dl=0).

::data analysis/crem-page/walk/transcripts.csv | The three transcripts side by side. Square brackets are guesses

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **The time of line 12.** An earlier version of the table gave line 12 all the sound to 0:41, because no further text had been offered to the program.

</details>
