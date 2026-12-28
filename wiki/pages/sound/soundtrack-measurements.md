---
title: Measurements of the soundtracks
order: 13
menu: Measurements of the soundtracks
tags: [tables and lists, method]
summary: "The measured values behind the list of soundtracks of Unfavorable Semicircle: how files and recordings were counted, which files hold the same recording, how alike the left and right channels are, and which soundtracks had been MP3s before they were uploaded."
evidence:
  - analysis/soundtracks-page/measures.tsv | rate, channels, length, level and pitch of one copy of every different long soundtrack
  - analysis/soundtracks-page/measure.py | the script that measured them
  - analysis/soundtracks-page/formats.tsv | format and checksum of the sound in every long video held, and in 150 clips of each short series
  - analysis/soundtracks-page/same.txt | which soundtracks hold the same recording although their files differ
  - analysis/soundtracks-page/same.py | the script for that comparison
  - analysis/soundtracks-page/slim.txt | the comparison of SLIM's two soundtracks
  - analysis/soundtracks-page/moth.txt | the comparison of MOTH's four sound files
  - analysis/soundtracks-page/shift.txt | the delay between two files of one recording, in samples
  - analysis/mp3-survey/table.txt | which soundtracks were once MP3s
---
[[soundtracks|The soundtracks]] lists what each video of Unfavorable Semicircle plays. This page holds the measurements on which that list rests, for a reader who wants to check or repeat them. Its main results are these:

| Question | Result |
| --- | --- |
| [Number of different sounds](#entries-files-and-recordings) | The long videos held have 147 different sound files, of which 133 are not silent. These hold 118 different recordings |
| [Files that hold one recording](#one-recording-in-different-files) | Twelve pairs were found by comparing the waves, eight of them in BROTHER. The four files of MOTH are one recording as well |
| [Left and right channels](#left-and-right-channels) | Unrelated in five videos and series, and equal or nearly equal in nine |
| [Earlier storage as MP3](#which-were-once-mp3s) | Proven for 20 soundtracks, one of them only in part, and very likely for five more |

**Likeness** is the correlation of two waves after one has been slid along the other to the best position, where 1 means identical. The best of many tries is always above 0, so each score is given with that of a comparison that should fail.

## Entries, files and recordings

The long videos held have 147 different sound files, of which 14 are silent. The other 133 hold 118 different recordings, because [some files repeat a recording](#one-recording-in-different-files) [@1]. Of the 35 unexplained recordings, 10 belong to one series, [[brother|BROTHER]].

The short clips are counted apart. Their voice is a single recording, and the other clips of the first channel with sound use 82 different noises: 33 in season 12, 19 in season 15, 27 in season 20 and 3 in season 21. CAB and MUL share 19 sounds, and DEPTH has 100.

::data analysis/soundtracks-page/measures-headed.tsv | All the measurements, with one line for each of the 147 sound files and four that belong to no entry

### Measurements of the examples <span id="measurements-of-the-examples"></span>

Three of the [[soundtracks#the-kinds-one-by-one|examples of each kind]] were measured further.

- **Filter of the usual voice.** Between 1,800 and 4,700 Hz it has 70 dB less power per hertz than between 200 and 1,600 Hz. Any sound passed through the same filter would have this gap, so it does not identify the reading.
- **Letter in CAB 0.** The mean levels of its eight slots between 6,500 and 10,000 Hz are −39, −9, −8, −32, −38, −3, −30 and −5 dB. The four loud slots stand for 1.
- **Speed of CULLET's text.** Read 1% too fast or too slow, a stretch of 40 seconds gives 120 of 1,057 and 140 of 1,078 lines of three numbers, where the correct speed gives 988 of 1,090.

## Soundtracks of each series <span id="within-a-series"></span>

"Files" counts soundtracks that differ in their data. "Recordings" counts those that still differ after a comparison of the waves.

| Series | Videos | Files | Recordings |
| --- | --- | --- | --- |
| [[fond|FOND]] | 8 | 1 | 1 |
| [[broad|BROAD]] | 10 | 1 | 1 |
| [[breadth|BREADTH]] (silent) | 2 | 1 | 1 |
| [[dual|DUAL]] | 10 | 2 | 1. The file of DUAL 9 lacks the 39 seconds of silence at the end |
| [[slim|SLIM]] | 4 | 2 | 2: one in SLIM 0 and 2, one in 1 and 3 |
| [[fend|FEND]] | 20 | 3 | 3 |
| [[clean|CLEAN]] | 8 | 3 | 3, with the same text in the right channel |
| [[moth|MOTH]] | 55, one without sound | 4 | 1 |
| [[sn-brother|⊕BROTHER]] | 56 | 11 | 11 |
| [[belt|⊕BELT]] | 25 | 12 | 11: ⊕BELT 6 and 18 are the same |
| [[locus|LOCUS]] | 16 | 12 | 12, as far as tested |
| [[brine|BRINE]] | 16 | 15 | 15: BRINE 8 and 14 are the same |
| [[brother|BROTHER]] | 32 | 18 | 10 |

## One recording in different files

Every pair of long soundtracks whose lengths differ by less than 2% was compared at five places, 10 seconds each, allowing one to slide by up to 0.25 seconds. The "middle likeness" is the median of the five scores.

Of the 908 pairs, 13 have a middle likeness of 0.93 or more. Twelve of them hold the same recording. The thirteenth, FEND 2 and MAX TEND, shares one page of text and differs elsewhere (0.15 at one of the five places). The next highest are SQEN and RESQEN (0.72), SLIM 0 and 1 (0.68) and CLEAN 1 and 2 (0.60), which are related but not equal. The highest for two soundtracks with no known link is 0.19 [@2]. In 11 pairs too few of the places had sound; those of MOTH were compared separately. A pair whose lengths differ more, or whose shift is larger, would be missed.

The 32 videos of BROTHER have 18 different sound files. Eight recordings used in BROTHER 0 to 15 occur again, in new files, among BROTHER 16 to 31, each about 0.046 seconds later than before:

| First posted in | Again in | Middle likeness |
| --- | --- | --- |
| BROTHER 0 | 16 | 0.9990 |
| 1 | 26 | 0.9991 |
| 3 | 23 | 0.9995 |
| 5 | 31 | 0.9997 |
| 6 | 18 | 0.9995 |
| 9 | 30 | 0.9997 |
| 10 | 21 | 0.9999 |
| 13 | 19 | 0.9998 |

BROTHER 16 to 31, posted from November 14 to 19, 2016, reuse sounds from BROTHER 0 to 15, posted by October 5.

The four sound files of MOTH hold one recording. MOTH 0, 47 and 55 have different files but the same sound at the same time (likeness 1.0000 in both channels at 0:01 and 1:55:01, one place in each of the two long stretches with sound). MOTH 5 has it 1,024 samples, or 0.023 seconds, later (0.997 to 0.998) [@4]. [A later comparison](/wiki/file/analysis/moth-page/walk/same_sound.txt) at 25 places gives 1.0000 in all four files, with MOTH 5 moved by 1,024 samples. MOTH 0, 5, 47 and 55 stand for all 54 videos that have sound.

The delay in BROTHER is 2,042 to 2,054 samples, about twice that in MOTH, with an error of some 20 allowed by the files' rounded time stamps [@3]. Common compressed formats, among them AAC, work in blocks of 1,024 samples and can add whole blocks of silence at the start. The later videos may therefore have gone through one more round of compression or other export settings. YouTube's own processing could do the same.

The two soundtracks of SLIM are partly alike. Their left channels have a likeness of 0.67 to 0.68, at one constant shift of 0.237 seconds, at five places from 0:30 to 5:50. A shared piece of sound would explain this, and so would a steady hum of the same pitch. After 5:50 the likeness is 0.27 at most, partly because the left side of SLIM 1 plays HARVEST's sound from about 6:14 to 9:56. The right channels reach 0.22 [@5].

## Left and right channels

In LOCK, ZUFCHO, FOND, CLEAN and SLIM the two channels hold separate sounds.

| The two channels | Videos |
| --- | --- |
| **Unrelated**: −0.01 to 0.01 | LOCK, FOND, CLEAN, SLIM, ZUFCHO |
| **Nearly unrelated**: 0.04 to 0.22 | MOTH (its first 15 seconds are nearly the same in both), BROTHER, the long BRILL 49999, RECOVER, CRIMP, RELOCK |
| **Partly alike**: 0.27 to 0.83 | ⊕BROTHER, ⊕BELT, ⊕RATE, GEN, DIFF, PORT, RUN, LIMIT |
| **Nearly the same**: 0.95 to 0.995 | BRINE, CREM, NEO |
| **The same**: 0.999 or more | DELOCK, the nameless video, 574016, UPRIGHT, DUAL, HULL |
| **One channel only** | All other long videos with sound |

## Soundtracks once stored as MP3 <span id="which-were-once-mp3s"></span>

At least 20 soundtracks, one of them only in part, were stored as MP3s, a common compressed format, before they were uploaded. Five more very likely were. This shows that a program wrote an MP3, but not that there was a second author, since the creator could have saved it so.

MP3 stores sound in blocks of 576 samples. The edges of the blocks can still be detected after the sound has been saved in another format. All 537 different soundtracks held, short clips included, were tested [@6].

| Result | Soundtracks |
| --- | --- |
| **Yes** | One [[season-15-files|season 15]] noise, the long [[brill-49999|BRILL 49999]], RELOCK, REDLOC, LONE, WINGSET, RETIO, LIMIT, SQEN, RESQEN, LOVE, JALVINSACH, HARVEST, RAPID, FOLD, LANYARD, HOLDOUT, RESET STRANGE YD, FORM |
| **Very likely** | A second season 15 noise, PORT, RUN, COEF, GEN |
| **In part** | MAX TEND |
| **Unclear** | FOND: an MP3 has one position at which its blocks begin, and FOND gives three equally strong ones |
| **No sign, where the test works** | MOTH's four files, ⊕RATE, two of CLEAN's three, five season 15 noises, one BRILL clip |
| **Not testable** | 498 soundtracks, including the voice, most of BRILL, and all of Twitter |

"No sign" excludes only an MP3 of ordinary or low quality. At 192 kilobits a second or more, an MP3 leaves almost no trace after YouTube's compression. The program `mp3_blocks.py`, in the box "Check this page", repeats the test for any soundtrack. It examines two stretches of 13 seconds, and both must show the blocks at the same place. HARVEST, HOLDOUT, RESET STRANGE YD, REDLOC, LONE, WINGSET, RELOCK, LOVE, RETIO, JALVINSACH and the long BRILL 49999 pass, and so do RAPID, FOLD, LIMIT, SQEN, LANYARD and FORM 0 and 1. RESQEN and FORM 2 do not pass in this short form. ⊕RATE passes only after it has been made an MP3 by the program. A second method, which looks for rounded values (`mp3_before.py`), is weaker. It confirmed REDLOC, LONE, HARVEST and HOLDOUT, but not RETIO, JALVINSACH and BRILL 49999. The test log describes [[test-log-soundtracks#which-soundtracks-were-once-mp3s|the method and its limits]].

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **Equal recordings.** The page of soundtracks said that 13 pairs of files hold the same recording. It is 12; FEND 2 and MAX TEND share only a part.

</details>
