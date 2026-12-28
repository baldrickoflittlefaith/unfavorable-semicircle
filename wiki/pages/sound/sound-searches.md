---
title: Searches of the soundtracks
tags: [method, tables and lists, sound not explained]
order: 12
summary: "The 37 searches for voices, signals, computer files, texts and shared recordings in the sounds of all videos: how many soundtracks each covered, whether it found a known case, the smallest thing it could find, and its result. The page ends with what all of them together could not see."
evidence:
  - analysis/audio-lists/claims.tsv | every statement of this page and how it was checked
  - analysis/audio-lists/check_log.py | looks up the figures of the table in the test logs, and counts the searches
  - analysis/audio-lists/known_answers.py | draws the chart of the tests on known cases
  - analysis/voice-hunt | the search for speech
  - analysis/data-signals/det.py | the detectors of the search for standard signals
  - analysis/file-sounds/CHECKS.txt | computer files by their tones, with the tests on known files
  - analysis/slow-files/CHECKS.txt | files played slowly, with the tests on known files
  - analysis/file-chains/CHECKS.txt | common texts of computer files, read as in LOCUS
  - analysis/vox-search/CHECKS.txt | files opened as VOX
  - analysis/value-rates/CHECKS.txt | steady rates of values
  - analysis/table-rows/CHECKS.txt | tables with rows of equal length
  - analysis/files-on-sounds/CHECKS.txt | short pieces laid on known files
  - analysis/quiet-text/CHECKS.txt | English text at any loudness
  - analysis/text-levels/CHECKS.txt | held letters and looped words
  - analysis/spelled-sounds/CHECKS.txt | rows of repeated pieces
  - analysis/loops/CHECKS.txt | passages played again
  - analysis/speed-matches/CHECKS.txt | one recording at different speeds
  - analysis/hidden-pieces/CHECKS.txt | sounds changed in pitch or tempo by laying short pieces
  - analysis/mnat-round9/CHECKS.txt | one playing of a passage subtracted from another
---
Many soundtracks of the Unfavorable Semicircle videos are [[soundtracks#unidentified-sounds|unexplained]]. This project searched all of them, or all long ones, for what a sound can hold: a voice, a signal, a computer file, a text, or a recording that another video uses too. Up to December 25, 2026, it made 36 such searches. They led to the recognition of files in BRINE, LOCUS, SLIM and CLEAN, showed that ⊕RATE begins with the sound of ⊕BROTHER 16 at a lower speed, and found the DEPTH recording under BRINE's hiss. In most other soundtracks they found nothing. This page states how much such a "nothing" is worth.

## What a search without a result shows <span id="worth"></span>

Such a search excludes only what it was shown to find. Each search assumes something about speed, format or loudness. Most were therefore also run on sounds with a known answer, called **controls** here. These were either sounds of videos already explained, or test sounds made by this project, in which a file, a text or a voice had been planted. The share found among the controls limits what a result of "none" can mean.

::image analysis/audio-lists/known-answers.png | Number of sounds with a known answer that each search found. The bars count test cases, not soundtracks. "Steps smoothed" means that the edges between the values were rounded off, as a sound program does when it slows a sound. A loop is a short text repeated without a pause

Three videos show how a search can fail. [[hull|HULL]], [[broad|BROAD]] and [[golden|GOLDEN]] were among the 579 soundtracks of two searches for computer files on December 23, 2026, and neither search noticed them. Other methods showed a day later that all three play files ([[test-log-files#which-files-are-played-in-hull-and-broad|test of HULL and BROAD]], [[test-log-files#what-is-under-the-repeated-pieces-of-goldens-sound|test of GOLDEN]]).

- The first search went by tones and expected at least 8,000 values a second[@3]. HULL has 1,829.73, BROAD 4,419.19 and GOLDEN 171.47.
- The second search was meant for such speeds and went by the steady clock of the values. In HULL two pieces overlap and disturb the clock, in BROAD the clock jumps, and GOLDEN's pitch had been raised by a method that plays short pieces more than once.

Because of such failures the same subject was searched several times, by different signs.

## The searches

A "soundtrack" is one sound file; videos with the same file are counted once. The numbers differ because each search left out other short clips. The last column states whether the search found its known cases, and a press on it opens the details, with the smallest, faintest or slowest case that was still found, where this was measured. Each question links to its entry in the test log. The rows stand in the order voices and signals, computer files, texts, recordings, and hidden sounds.

| Question | Soundtracks | Result | Known cases |
| --- | --- | --- | --- |
| <span id="voices-and-signals"></span>[[test-log-sound#the-voice-in-other-long-videos|The usual voice]] | 138 | No new words | Passed for clear speech <!--more--> At normal speed. No limit smaller than the known words was measured. |
| [[test-log-sound#does-the-usual-voice-speak-in-a-long-soundtrack-at-another-speed|The usual voice, at a quarter to double speed]] | 164 | No new words | Passed: 91 of 100 planted words, and four of five known ones <!--more--> At equal loudness; 80 of 100 at 6 decibels below. |
| [[test-log-sound#is-there-speech-that-everyone-missed|Any other speech, at nine speeds, forward and backward]] | 315 | One candidate, in [[broad#the-passages-that-resemble-a-voice|BROAD]], where a voice is unlikely | In part: LONE's faint voice was missed <!--more--> Faintest found: the distorted voice in [[crem|CREM]]. |
| [[test-log-sound#standard-signals-with-detectors-tried-on-real-recordings|Touch tones]], modem, fax, Morse, teletype, slow-scan television and computer tape, at 1/16 to 16 times the speed | 575 | None | Passed for 15 of 18 real recordings <!--more--> Under a sound as loud as themselves 19 to 22 of 45 signals were found, and 41 to 43 when 20 decibels louder. |
| [[test-log-soundtracks#every-copy-of-the-handshake-and-which-part-it-holds|The handshake]], a short signal, whole or in part | 386 | 13 videos and series. [[jalvinsach|JALVINSACH]], which has it 51.4 times slower, was missed and found later | Passed for known copies <!--more--> No criterion was set beforehand. Smallest found: 0.41 seconds, in HARVEST. |
| <span id="computer-files-and-texts"></span>[[test-log-files#which-other-soundtracks-are-computer-files|Computer files, by the tones of their rows]] | 579 | Only FORM and season 15, already known. LOCK, HARVEST and CULLET were missed | Failed for most <!--more--> 18 of 50 uncompressed files were found and none of 30 compressed. It needs 8,000 values a second or more. |
| [[test-log-files#which-other-soundtracks-are-files-played-slowly|Files played slowly, by a steady clock]] | 579 | BRINE, LOCUS with ROOT, and SLIM. QUOT, HULL and BROAD were missed | Passed: 39 of 40 <!--more--> Smooth sounds needed a second test, which found 10 of 10. Slowest found: 285 values a second, in SLIM 0. |
| [[test-log-files#which-soundtracks-play-values-at-a-steady-rate|A steady rate of 80 to 12,000 values a second]] | 581 | DUAL, JALVINSACH and BERING; likely LOYAL and PER. No new file, since a slowed recording has a steady rate too | Passed with steps kept, failed with smoothed ones <!--more--> 48 of 48 and 1 of 16. Shortest found: about 25 seconds. |
| [[test-log-files#which-other-soundtracks-are-files-opened-in-a-telephone-format|Files opened as VOX, GSM or DWVW]] | 144 | None in a long video. SLIM was missed | In part <!--more--> Three stretches of 60 seconds were read of long soundtracks. Of 46 ordinary sounds none passed as VOX or GSM. LOCK's right channel was missed until longer stretches were read. Smallest found: a clip of season 15, ♐456844. |
| [[test-log-files#which-other-soundtracks-are-files-opened-as-vox-and-does-slims-file-hold-harvests-recording|Files opened as VOX, at any speed]] | 581 | Only HARVEST and SLIM | Passed: all 48 overloaded test files <!--more--> Slowest found: 142.5 bytes a second, in SLIM. |
| [[test-log-files#which-other-soundtracks-hide-files-read-as-locus-is-read|93 common texts of computer files, in 33 ways of reading]] | 579 | Ten places, all in LOCUS 2, 6 and 11 | Passed: 58 of 60 <!--more--> Long soundtracks were read only in part. None of 18 sounds without a file passed. One such text is enough. |
| [[test-log-files#which-other-soundtracks-hold-tables-as-brill-49999-does|Tables with rows of equal length]] | 581 | ⊕BELT, a list of contents; tables in BROAD and BRINE 12 | Passed for longer tables, failed for short ones <!--more--> All 12 longer tables were found and 17 of 108 short ones, most of which stood beside another sound. Smallest found: 50 rows alone, or 100 rows beside an equally loud sound. |
| [[test-log-files#do-other-soundtracks-hold-the-rows-of-a-picture|The rows of an uncompressed picture or table]] | 205 | Only known pictures, in LOCK and FORM 2; tables in four parts of LOCUS | Passed: 38 of 40 photographs <!--more--> Long soundtracks were read only in part. A first rule found 13 of 40 and was replaced. It needs rows of up to 0.45 seconds, in pictures of 12 seconds or more. |
| [[test-log-files#does-a-search-with-short-pieces-name-the-file-behind-another-sound|The files themselves: pieces of 512 values laid on 25,928 files]] | Unidentified ones | ⊕BELT 6 and 18 play a map of the Unreal Engine's Starter Content | In part <!--more--> BRINE 0 was found by 20 of 20 pieces, BROAD by 2 of 20, LOCUS 9 by none. Smallest found: about 860 bytes, in ⊕BELT 18. |
| <span id="texts"></span>[[text-in-sound#limits|Text, by a wave on one side of the middle]] | Not recorded | CLEAN | In part: QUOT and CRIMP were missed <!--more--> All in the list then held were tested. No smallest size was measured. |
| [[test-log-sound#is-there-more-written-text-under-or-inside-the-soundtracks|English text at any loudness]], also in the difference between left and right | 561 | None | In part: 96 of 140 texts <!--more--> Also 77,980 short clips. The planted texts lasted 28 seconds, and 68 scores met the criterion. CLEAN's words were missed. Of texts of 100 characters 4 of 20 were read, of 30 characters none. |
| [[test-log-sound#do-other-soundtracks-hold-held-letters-or-short-looped-words|Letters held as steady levels, and short looped words]] | 387 | None besides DUAL, CLEAN and CULLET | Passed for held letters, failed for loops <!--more--> All 108 planted loops were found, but only 8 read. Shortest: 12 characters. |
| [[test-log-sound#do-the-soundtracks-hold-short-texts-or-single-words|Short texts of 15 to 200 characters]], also in the difference between left and right | 387 | CLEAN, already known | In part: DUAL's sentence was missed <!--more--> Long soundtracks were read only in part. CLEAN's words were read. Shortest found: 15 to 30 characters in a quiet place, at most rates, with smoothed steps and an AAC copy. |
| [[test-log-sound#do-other-soundtracks-spell-a-word-in-regular-pulses-as-crimp-does|Words in regular pulses, as in CRIMP]] | 205 | Only CRIMP's own word | Failed for reading: 22 of 60 texts <!--more--> Long soundtracks were read only in part. The pulses themselves were listed in 56 of 60. Shortest: 2 milliseconds. |
| [[test-log-soundtracks#do-other-soundtracks-spell-a-text-as-holdout-does|Rows of repeated pieces whose order could be a text]] | 581 | HOLDOUT, RESET STRANGE YD, N* BRILL and DEPTH, all known | Passed <!--more--> HOLDOUT and a planted poem were found, the poem also under equally loud noise at two of three settings. Shortest pieces: 0.2 seconds. |
| [[test-log-sound#on-off-bytes-in-other-sounds|Letters in static, as in]] [[cab|CAB]] | 141 | None | Passed <!--more--> The season clips were searched too. CAB clips score 0.86, season clips 0.47 at most. |
| <span id="shared-repeated-and-hidden-recordings"></span>[[test-log-soundtracks#which-soundtracks-play-a-passage-again-and-is-fonds-passage-in-any-of-them|A passage played again in the same soundtrack]] | 180 | A return in 96. In 84 there is none | Passed: 544 of 630 known plays <!--more--> All soundtracks of 20 seconds or more. The known plays are HARVEST's. Shortest distance found: 1.9 seconds, in SLIM 0. |
| [[test-log-soundtracks#which-soundtracks-are-others-at-a-different-speed|The same recording at up to 8 times another speed]] | 245 | REDLOC with DELOCK; CLEAN with itself | Passed, but REDLOC in HARVEST was missed <!--more--> 139 long and 106 short soundtracks. None of 60 random pairs passed. |
| [[test-log-soundtracks#which-soundtracks-share-a-recording-at-another-speed|The same, whole soundtracks, up to 20 times]] | 588 | The first 3:24 of ⊕RATE play the notes of ⊕BROTHER 16 (proven to 1:28, very likely to 3:24) | Passed, but ⊕BROTHER 32 in ⊕BELT was missed <!--more--> 21 of them silent. All 21 usable test copies were found, down to a quarter of the loudness of the sound over them. |
| [[test-log-soundtracks#which-soundtracks-were-changed-in-pitch-or-tempo-by-laying-short-pieces|A change of pitch or tempo by laying short pieces]] | 150 | RETIO. GOLDEN, NEO and FORM were found again | Passed: 126 of 134 slowed copies <!--more--> They were slowed 1.5 times. Of those lowered by an octave 127 were found. |
| [[test-log-soundtracks#are-harvests-three-recordings-used-anywhere-else|HARVEST's three repeated recordings]] | 585 | REDLOC's sound, 2.05 times slower | Passed for four known recordings <!--more--> The handshake was too short. Shortest found: 2 seconds. |
| [[test-log-soundtracks#is-depths-recording-anywhere-else|The DEPTH recording]] | 579 | Seven BRINE videos | Passed at the same speed, failed for changed copies <!--more--> Of 100 pieces of DELOCK in REDLOC 2 were found. Shortest found: 2 seconds, under BRINE's hiss. |
| [[test-log-soundtracks#is-depths-recording-in-order-in-another-soundtrack-at-another-speed|The DEPTH recording in its order]], at 1/8 to 8 times the speed | 579 | None, which proves little | **Failed:** 11 of 20 at best <!--more--> Of 20 changed copies 2 were found with pitch and 11 by loudness, where 16 were required. |
| [[test-log-soundtracks#is-recovers-short-wave-in-any-other-soundtrack|The short wave of RECOVER's tones]], at 0.7 to 2,200 repeats a second | 581 | Only RECOVER | In part <!--more--> RECOVER's two tones find each other, the second only by a rule added after the first had missed it. Filtered copies are missed. Faintest found in three seconds: 6 decibels under the sound at 60 repeats a second, 12 at 401 and 18 at 900. |
| [[test-log-soundtracks#is-zufchos-phrase-in-any-other-soundtrack-at-any-speed|The phrase in ZUFCHO's left channel]], at 1/8 to 8 times the speed, forward and backward | 581 | Only ZUFCHO and its cleaned copies | Passed: 92 of 100 changed copies <!--more--> Also 53,453 short clips. The copies lay 6 decibels under another sound. One false phrase passed the bound narrowly, in DUAL. Shortest found: 0.8 seconds at normal speed, 1.5 at other speeds. |
| Sounds separated from one video, sought in the others: [[test-log-soundtracks#what-lies-under-jalvinsachs-grinding-noise|JALVINSACH]], [[test-log-soundtracks#is-revis-soundtrack-two-overloaded-sounds-laid-over-each-other|REVI]], [[test-log-soundtracks#which-soundtracks-play-a-passage-again-and-is-fonds-passage-in-any-of-them|FOND]], [[test-log-soundtracks#what-were-neo-and-form-before-they-were-stretched|NEO and FORM]], [[test-log-soundtracks#are-rapid-fold-harvest-and-dual-overloaded-sounds-laid-over-each-other|RAPID]] | 134 to 579 | None | In part <!--more--> 567, 577, 560, 579 and 134, in the order named. The sounds are overloaded, and most were compared as waves only at a few speeds. |
| <span id="hidden-sounds-and-traces"></span>[[test-log-soundtracks#do-other-soundtracks-hide-something-under-the-hiss-as-brine-does|A sound hidden under another, by subtracting the channels]] | 197 | Only BRINE | Passed: all six BRINE videos <!--more--> All soundtracks with two channels. The criteria were set in the knowledge that these six had to pass. Shortest found: a third of a second. |
| [[test-log-soundtracks#does-one-playing-of-a-passage-hold-a-sound-that-the-other-lacks|A sound laid on one playing of a repeated passage]], by subtracting another playing | 21 pairs | None | Passed for MAX TEND and FOND <!--more--> It was adjusted for these two. A planted voice was seen reliably in ROOT, SLIM and GOLDEN only, down to one character 10 decibels fainter than the sound. |
| [[test-log-soundtracks#were-other-soundtracks-or-pictures-joined-from-numbered-files-in-the-wrong-order|Equal blocks, joined in the order of names sorted as text]] | 116 | Only HOLDOUT and its copy | Passed, except for DEPTH's reordered files <!--more--> All soundtracks of 20 seconds or more. HOLDOUT, N* BRILL and DEPTH's files passed. DEPTH's files, put in the wrong order by this project, were not undone. Joins were found between files of 7 seconds in most soundtracks, and of two minutes in a third. The order is found only with about 400 files. |
| [[test-log-soundtracks#which-soundtracks-were-once-mp3s|Traces of an earlier MP3]] | 537 | 20 yes, 6 at one place only, 13 no, 498 undecided | In part <!--more--> A short program with the same method confirmed 17. A second method confirmed REDLOC, LONE, HARVEST and HOLDOUT, but not RETIO. Only MP3s of under 192 kilobits a second can be found. |
| [[test-log-sound#drawn-pictures-in-spectrograms|Pictures drawn in the pitches, by eye]] | Not recorded | None in the parts viewed | No control |
| [[test-log-sound#do-the-two-channels-of-a-soundtrack-draw-a-picture|A picture drawn by the two channels, as on an oscilloscope]] | 83 | None | Passed: 20 of 20 planted drawings <!--more--> All different sounds with two channels. Shortest found: a drawing repeated 15 to 120 times a second for half a second. |

<span id="data-signals"></span>The search for signals, the third in the table, was tried on 18 real recordings, each at 13 speeds and in four compressed versions[@2]. A signal counts as found only if its message is decoded.

::image analysis/data-signals/reach.png | Range of the detectors. Each row is a real recording, and each column the speed at which it was played. The number says from how many of four compressed versions the message was read. Three recordings are never read, two modem calls and a Morse sample of 11 signs

The search therefore excludes touch tones, teletype, slow-scan television, Morse and the radio text mode QPSK31 at the speeds with a 3 or 4 in the picture, unless a sound as loud as the signal covers it. It is weaker for the opening of modem and fax calls, and does not read the data part of fast modems and fax pages. The 29 soundtracks of two hours or more were searched only up to 4 times the speed.

Passages that return were found in 96 of 180 soundtracks[@5]. Repetition does not identify a sound, since a music loop, a machine and a file played in a loop all repeat.

::image analysis/loops/loops.png | Four of [the soundtracks that repeat](/wiki/soundtracks?loops=1#every-series-and-single-video). Each rising line is one playing of the passage, in gray for the first and in blue where the same sound returns. JALVINSACH's copies agree at only 0.50, because [[test-log-soundtracks#what-lies-under-jalvinsachs-grinding-noise|a second sound plays over them]], the others at 0.85 or more

## Remaining gaps <span id="gaps"></span>

An unexplained soundtrack can still hold any of the following. No search in the table finds them reliably.

- **A compressed file,** such as a ZIP archive or most of a JPEG picture. Its bytes have no rows and no common texts. The search by tones found none of 30.
- **A file with smoothed steps,** unless it contains a long table or a known text. Sound programs usually smooth the steps when they slow a sound. A steady rate was found in 1 of 16 such sounds[@4].
- **A text of fewer than about 200 characters beside or under another sound.** In a quiet place, 31 of 35 planted texts of 30 characters were read, and 20 of 35 of 60. With hard steps at 1,000 characters a second or more, 2 of 80 were read.
- **A looped word of fewer than eight characters, or a slow loop.** The loop is found, but several readings fit it equally well. Smooth loops of less than about 1,000 characters a second were mostly not read.
- **A text whose offset was removed,** if it is not repeated. QUOT is such a text and was recognized by other means. [[test-log-sound#can-whole-differences-between-characters-reveal-a-text-without-its-offset|A test made for such texts]], which looks for whole differences between characters, found none of 6 known texts and was not run on the soundtracks.
- **A voice as faint as the one some hear in LONE,** or one under loud noise[@1]. A voice under a repeated passage is excluded only in ROOT, GOLDEN and SLIM, and only if it was laid on one of the playings.
- **A signal without a public standard,** or one as loud as the sound over it or fainter.
- **A recording at a changed speed that is short or overloaded.** The search for changed copies of the DEPTH recording failed its control.
- **A published record.** The searches compare the videos only with each other. The songs in RETIO and DELOCK were recognized by listeners. A [[test-log-soundtracks#do-any-of-the-unexplained-soundtracks-hold-played-notes|test for music by the 12 steps of its scale]], which needs no record, recognized 30 of 40 made pieces, where 32 were required, and was therefore not run on the unexplained soundtracks.
- **Something in a soundtrack that is not held.** No search covers the lost videos.

A file in a format that was not tried, or a sound that was changed twice, can escape all searches at once. A result of "none" in every row therefore makes a file or a text less likely, but does not exclude it. The searches for one particular file are listed with [[audio-composites#searches-without-a-result|the files]], and those for one song on the page of the video.

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **Number of searches, December 25, 2026.** The page listed 22. The searches for the handshake, for files by short pieces, for held letters and looped words, for DEPTH's recording in its order, for sounds separated from one video, for sounds laid on one playing, and for traces of MP3s were missing.
- **The chart of known cases, December 25, 2026,** was drawn again, with the tests on texts and changed copies added. In the older one a number was cut off.

</details>
