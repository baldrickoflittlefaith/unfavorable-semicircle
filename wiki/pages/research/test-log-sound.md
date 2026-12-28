---
title: "Test log: voices and text in the sound"
tags: [speech, text in the sound, the poem, method]
order: 10
section: test-log
summary: How to repeat every test for speech, signals, pictures and text in the soundtracks.
filter: Filter the tests on this page
---
Part of the [[test-log]], which explains the status words. Commands run from the project folder ([[downloading#local-paths|the public files that stand for its paths]]).

Tests that compare soundtracks with each other are in [[test-log-soundtracks]].

## Voices and signals

### Does a faster playback settle CREM's lines 1 to 6 and line 13?
No. It helps only lines 7 to 12, which were already recognized.

**Question:** [mnat](https://github.com/MaheshNat/unfavorable-semicircle) found that [[crem|CREM]] fits the poem better at 1.4 times its speed. Does this settle what the [[test-log-sound#does-crem-read-the-poem|earlier test]] left open?

- **Date:** December 25, 2026. **Status:** run once.
- **Inputs:** CREM; HARVEST for comparison; 24 LibriVox readings; Gutenberg books 19221 and 1322.
- **Method:** the speed was chosen on lines 7 to 12 only: 1.5.
- **Run:** `speed7.py WORKDIR poem` and `speed7.py WORKDIR control` in `analysis/mnat-round7/`
- **Result, lines 1 to 6:** 6 of 119 wrong orders and 102 of 1,000 other verses fit as well. At the posted speed the figures are 4 and 0.
- **Result, line 13:** 501 of 1,000 other verses fit as well; 10 were allowed.
- **Control:** at the chosen speed 9 of 48 known readings were recognized, at the posted speed 13. Nothing false passed in 96 trials. A failure is therefore weak evidence.
- **Raw results:** `poem7.txt` and `control7.txt` in the same folder

### Were CREM and DEPTH slowed?
Not decided for either. CREM's rate of words speaks against slowing by 1.25.

**Question:** [mnat](https://github.com/MaheshNat/unfavorable-semicircle)'s program names 1.25 for [[crem|CREM]] and 1.55 for [[depth|DEPTH]] as speeds of playback, without a reason. Can the sounds confirm them?

- **Date:** December 25, 2026. **Status:** run once.
- **Inputs:** CREM; DEPTH's recording in its order; 24 LibriVox readings.
- **Method:** three measures were named beforehand: mains hum, rate of words, and the speed at which Whisper large-v3-turbo is surest of the known text. For DEPTH, pitch and upper edge.
- **Run:** `hum7.py`, `speed7.py` and `speeds_report.py` in `analysis/mnat-round7/`
- **Result, CREM:** no hum. 2.31 words a second; the readers have 1.83 to 2.77. Played 1.25 times faster it would have 2.89, which 1 of 24 reaches. Whisper is surest at 1.43.
- **Control:** failed. Of 48 readings at their own speed, 37 gave 0.85 to 1.18; 90% was asked. Slowed readings were told apart in 32 of 48.
- **Result, DEPTH:** no hum. The pitch is about 112 to 125 Hz, or 174 to 194 at 1.55 times. Both occur in human voices.
- **Could not see:** a hurried reader or a program speaking fast.
- **Raw results:** `hum7.txt`, `readings.txt`, `speeds_report.txt` and `crem7.txt` in the same folder

### Which file is RELOCK's sound, and does it hold pictures?
The file was not identified. The sound holds tables with short rows, even noise and one nearly empty stretch. No picture was recognized, but the test for pictures is weak.

**Question:** the sound of [[relock|RELOCK]] without its silences is very likely a computer file. Which one, and are there pictures in it, as in [[lock-sound|LOCK's]]?

- **Date:** December 24, 2026. **Status:** run once, step by step. `run.sh` was written afterward and has not been run from start to finish.
- **Inputs:** the sound with the silences removed, and 10.0 GB of files held: 1,020 programs and data files, 10,521 packages of the Unreal Engine and 289 others.
- **Method:** the criteria were written first. The two copies of each passage that returns were laid over each other to find the clock. The sound was laid out in rows of 8 to 1,100 values. Four short pieces were compared with every place in the files. As controls, known programs were sent through the supposed steps, RELOCK's silences and MP3.
- **Run:** `sh analysis/relock-file/run.sh SCRATCH PYTHON RELOCK.webm PROGRAM CORPUS LIST`
- **Result, returns:** the passage from 0:07 to 1:18 returns at 3:58, and the one from 9:00 to 10:30 at 18:17.
- **Result, clock:** inside these passages the distance between the copies jumps about every 0.14 seconds, by whole steps of 1/3,050 second. Between two jumps one value of the file lasts 1.1 steps, which gives 2,773 values a second. A program that changes pitch or tempo in short pieces very likely did this.
- **Result, sections:** left and right change their kind together, which suggests that they take turns within one file. Rows of 3, 8, 16 and 32 values repeat with a [[words#term-match-correlation-or-likeness|likeness]] of 0.45 to 0.87.
- **Result, search:** no file matches. Read as 16-bit values the best likeness is 0.41, against 0.38 for a piece laid backward. DOOM3.exe and node.exe, used as controls, are found at the right place with 0.87 to 0.95.
- **Second check:** `coordinator_check.py`, separate code. Its first version used pieces of one second and found no return, because the jumps break them. With pieces of 0.1 seconds the likeness is 0.65 and 0.73 at the two distances, 0.31 and 0.42 backward, and 0.25 to 0.29 at four other distances. The jumps come every 0.14 seconds in both passages. In the second the step is 3,050 a second (sharpness 0.43, chance at most 0.20). In the first it could not be confirmed, with 53 jumps.
- **Failed checks:** the planned test of the rate failed, because the level bands wander. LOCK's icon did not pass the test for pictures. Rows of 768 bytes, suspected in two passages, were not confirmed.
- **Could not see:** files not held, 24-bit values, and most pictures. Whether the even noise is packed data or program code is open.
- **Raw results:** `CHECKS.txt`, `sections.txt`, `unit.txt`, `selfmap.txt`, `search.txt` and `coordinator_check.txt` in `analysis/relock-file/`

### Does CREM go on into line 13?
mnat stated on December 24, 2026, that the voice in CREM reads lines 1 to 13 and stops in the middle of line 13. This wiki had said that the sound ends after line 12. Sound does follow line 12, but the test could not show what is said there.

**Question:** does the voice end after "A source of lost ancient wishes", or does it begin "The time of tommorow is the bed of tracks"?

- **Date:** December 24, 2026. **Status:** run once. `run.sh` was written afterward and has not been run from start to finish.
- **Inputs:** [[crem|CREM]], 1.2 to 40.95 seconds; [[harvest|HARVEST]] and BROAD 0 for comparison; the 24 LibriVox readings of [[test-log-sound#how-often-does-the-test-used-on-crem-err|the earlier control]]; Gutenberg books 19221 and 1322 for other verse.
- **Method:** the criteria were written first. The end of line 12 was estimated with 40 other verses placed after it. Then line 13 was added to lines 7 to 12, cut after each possible word, and its best gain was compared with that of 1,000 other verses and of the 17 other lines, which had the same choice of cut.
- **Run:** `bash analysis/crem-end/run.sh NEMO_PYTHON WORKDIR OUT`, about 80 minutes on a shared graphics card
- **Result, room:** line 12 ends at about 37.7 seconds, or between 36.6 and 39.1 with the error found on known readings. After 37.7 come 1.08 seconds of loud sound, and after 39.1 still 0.82. The last stretch lies at 39.76 to 40.66.
- **Result, text:** not settled. Line 13 fits best when cut after "The time of tomorrow is", with a gain of 3.1 points, but 41 of 1,000 other verses do as well; 10 were allowed. With BROAD as comparison the figures are 2.8 and 35.
- **Lines 1 to 13 against 1 to 12:** undecided, +0.9 points after the allowance for nine possible cuts. The criterion was 3.
- **Control:** on known readings cut off in mid-line, the line that is begun passed in 9 of 24 cases with noise and 2 of 24 without pitch. Nothing false passed in 144 trials. A failure is therefore weak evidence.
- **Second check:** `coordinator_check.py`, separate code, measures the sound only, not its words. After 37.7 seconds it finds 0.94 seconds of loud sound, 0.76 of them from 39.7 to 40.7. There 82% of the loud steps have a pitch, against 62% in lines 1 to 11.
- **Failed checks:** the last stretch alone (185 and 105 of 1,000 verses as good), and two letter-by-letter programs, which prefer no further words but had failed their own tests before.
- **Could not see:** which words are spoken in the last second. A late "wishes" is not excluded.
- **Raw results:** `CHECKS.txt`, `report.txt`, `voice.txt`, `times.txt`, `control.txt`, `letters.txt` and `r/` in `analysis/crem-end/`

### Were RELOCK's silences inserted into its sound?
Very likely: the silences were inserted between pieces of a continuous sound, and no sound was replaced. Without them 20:51 of sound remain, very likely a computer file played at about 2,773 values a second. The file is unknown.

**Question:** did the silences in [[relock|RELOCK]] replace sound, or were they inserted, and what is the sound without them?

- **Date:** December 24, 2026. **Status:** run once, step by step. None of the three tests with written marks met them in full (see the failed checks); the answer rests on measurements that agree, some of them added after the first result.
- **Inputs:** RELOCK's WebM file; LOCK, DELOCK, RETIO, HOLDOUT and HARVEST for controls; 581 soundtrack files for the last step.
- **Method:** the values before each silence are used to foretell those after it, once as if no time had passed and once as if the silence had. The phase of a steady tone is compared across the cuts. The silences are then taken out.
- **Run:** `bash analysis/relock-inside/run.sh WORK PYTHON`
- **Result, cuts:** of 92,512 cuts on each side, 0.79 (left) and 0.76 (right) continue as if no time had passed, and 0.000 as if the silence had. The tone near 694 Hz stands still for 56.6 to 57.3 samples of its cycle, where insertion foretells 56.9 to 57.0 and replacement 0, which equals a full cycle of 63.5.
- **Result, silent periods and breaks:** the wave also continues across 4,136 single silent periods and 170 breaks. The burst in the middle of a break is the next piece of the sound.
- **Result, pattern:** a break follows after every 464 sounding periods (spread 1.5), or 6.34 seconds of sound. Its silence grows by 0.117 periods on each side from one break to the next. Found on the first half, the rule finds 91% of the silent periods of the second half's breaks, and 88% of those it foretells are right. Single silences follow at 14 to 28 sounding periods, without an exact rule.
- **Correction:** the [[test-log-sound#how-often-is-relocks-sound-switched-off|earlier entry]] counted 1,929 single silent periods with a limit that was too low. There are about 4,140.
- **Result, sound:** bands at 1/8, 1/4 and 3/8 of one rate, which are multiples of one tone, give 2,773 to 2,776 values a second, and a band at 1/3 in other sections gives 2,771. A passage at 9:44 returns 556.5 seconds later (0.70 and 0.78, backward 0.32 and 0.38).
- **Result, comparison:** no recording shared with LOCK, DELOCK, REDLOC, RETIO or another soundtrack of 20 seconds to 40 minutes, at 1 to 20 times the speed. No other soundtrack has a steady switch.
- **Controls:** ten sounds with silence inserted or replaced, stored as MP3 and Vorbis: the true answer has over five times the share of the other in all ten. Three soundtracks slowed 1.5 times and cut in the same way were missed as they were, and found after restoration (DELOCK at the second attempt).
- **Second check:** `coordinator_check2.py`, separate code without a model of the wave, compares the step across each cut with the steps over known gaps inside the sound. Four blurred values are left out on each side, so an inserted silence should read as a gap of 8 values and a replaced one as 128. In 18 of the 20 parts that can tell, the nearest gap is exactly 8. In the other two it is 32, and in none 96 or more. An earlier version, `coordinator_check.py`, only leaned to insertion (0.27 to 0.29 of the cuts against 0.15 to 0.17).
- **Third check, December 25, 2026:** `analysis/relock-page/v2/`, separate code, no criteria set beforehand. Values after each cut are calculated from those before it. In 28 of 30 parts the error is nearer to that for inserted silence. From 12:30 to 15:00 it cannot decide; the steady tone does. From 15:00 to 17:30 two controls give 0.061 to 0.066 for insertion and 0.169 to 0.193 for replacement, and RELOCK 0.075 to 0.083.
- **Failed checks:** the rule of the breaks did not meet its criterion: 88% right, where 90% was asked. From 15:00 to 17:30 only 0.09 and 0.07 of the cuts continue as if no time had passed, and 0.001 and 0.000 as if the silence had; the rest fit neither. The first test favors insertion in 79% and 75% of pieces, where 90% was asked. Three controls did not meet the criterion of the second. The step of the wave could not decide two controls, and in one part of the right side it points to replacement.
- **Could not see:** which file it is, its exact values, and matches with soundtracks over 40 minutes.
- **Raw results:** `CHECKS.txt` and the `.txt` and `.tsv` files in `analysis/relock-inside/`

### How often is RELOCK's sound switched off?
RELOCK's buzz was known to have a gap about every eight seconds. It is in fact silent for a moment 61 times a second, and its breaks grow longer at a steady rate. According to a later test [[test-log-sound#were-relocks-silences-inserted-into-its-sound|the silences were very likely inserted]].

**Question:** what is the pattern of the silences in the sound of [[relock|RELOCK]]?

- **Date:** December 24, 2026. **Status:** repeatable. The limit for silence and the rule for leaving out four pairs were set after a first look, not beforehand.
- **Inputs:** RELOCK's WebM file, 1,650 seconds, two channels.
- **Method:** the sound is divided into periods of 1/61 second. The quietest part of each period is found, and each whole period is read as sounding or silent (loudness under 0.01).
- **Run:** from the project folder, `gate.py`, `breaks.py`, `lines.py` and `figures.py` in `analysis/relock-page/`
- **Result, cuts:** the sound is off for about a sixth of every period, 2.7 milliseconds. The rate is 61.0 a second and keeps one beat for the whole video, to 0.01 milliseconds.
- **Result, breaks:** a break is a run of silent periods, one sounding period, and a second run about as long. The first recognized break, at 0:41, has one silent period on each side; the last, at 27:26, has 25 and 26. The number grows by 1.7 a minute (correlation with a straight line 0.988). The sound between breaks keeps a length of about 7.93 seconds. 142 breaks were read, and about 193 would fit the rhythm.
- **Result, other silences:** 1,929 single periods are silent as well, at irregular distances. *Corrected since:* the limit was too low, and there are [[test-log-sound#were-relocks-silences-inserted-into-its-sound|about 4,140]].
- **Second check:** `coordinator_check.py`, separate code, finds 61.0000 a second, silence in 0.17 of each period in all six parts of the video, and breaks whose silence grows from 0.06 to 0.62 seconds and whose spacing grows from 8.09 to 8.62 (middle values of six parts).
- **Could not see:** whether the silences replaced sound or were inserted between pieces of it. *Answered since:* [[test-log-sound#were-relocks-silences-inserted-into-its-sound|they were very likely inserted]].
- **Raw results:** `gate.txt`, `breaks.txt`, `lines.txt` and `coordinator_check.txt` in `analysis/relock-page/`

### How is LONE's sound built?

LONE's sound consists of noise, a steady tone, short tones and the handshake at both ends. The tone was laid over the handshake, and the sum was then overloaded. Nothing but the handshake returns. Whether the passage at 0:09 is a voice remains open.

**Question:** which parts does the sound of [[lone|LONE]] have, does any part return, and was the sound changed in speed or direction?

- **Date:** December 24, 2026. **Status:** run once in its final form.
- **Inputs:** LONE's WebM file; ZUFCHO's handshake, right side, 2.81 to 3.79 s; WINGSET, 60 s; for controls, the full reading (♐100453) and 40 syllables made with espeak-ng.
- **Method:** the criteria were written after a first look at the spectrogram and before the measurements. The parts are timed by their loudness. ZUFCHO's handshake is mixed with a tone and cut off, with level, phase and gain searched. For repeats, pieces of 0.25 and 1 s are slid over the whole sound, 200 to 4,000 Hz, without the steady tone.
- **Run:** in `analysis/lone-page/`: `measure.py`, `repeats.py FOLDER`, `patches.py`, `picture.py FOLDER`, `draw.py FOLDER`, from the project folder
- **Result, order of the steps:** the handshake scores 0.892 against LONE's start as it is, and 0.990 with a tone of 1,294 Hz and an overload. The same settings give 0.987 at the end. Overload alone gives 0.902, the tone alone 0.911, and a tone of 1,194 Hz 0.902.
- **Second check:** `coordinator_check.py`, separate code, finds the tone and the overload on the first half of the opening handshake only. They then predict the second half at 0.990 and the closing handshake at 0.988. Overload alone, the tone alone, and tones of 1,194 and 1,394 Hz give at most 0.946 and 0.914.
- **Result, tone:** 1,294.000 Hz, in one phase to 71.9 s. From 71.96 to 72.36 s it lies near 1,100 Hz, and afterward it has another phase.
- **Result, repeats:** the handshake returns at 0.53 to 0.62. Everything else scores 0.26 at most, and pieces played backward 0.30. At 24 other speeds the best is 0.17, forward and backward.
- **Result, speed:** the handshake has ZUFCHO's speed within 0.002%, forward.
- **Result, picture:** 5 of 27 edges of the sound lie within 0.15 s of a change of the picture, against 7 by chance.
- **Controls:** a second of LONE laid over another place is found at equal loudness (0.52 to 0.55), but not at 6 dB below (0.33; the criterion is 0.5).
- **Failed checks:** the bursts at 0:09 pulse as a voice does in 8 of 13 stretches, but 22 of 40 bursts of plain noise pass as well, so the test is no evidence. The direction of planted speech was named in 67 of 100 cases, where 90 were required. The usual reading was no use as a planted voice, because it has almost no sound above 1,800 Hz.
- **Changed on the way:** the gain found from the handshake predicted the tone's third part within 1.5 dB, but missed the fifth by 8 dB (2 dB allowed). A gain a fifth higher, chosen afterward, fits both and the handshake.
- **Could not see:** a repeat fainter than the noise over it, repeats among the short tones, and repeats at speeds between the semitones tried.
- **Raw results:** `CHECKS.txt`, `measure.txt`, `repeats.txt`, `patches.txt`, `patches-first.txt` and `picture.txt` in `analysis/lone-page/`

### Standard signals, with detectors tried on real recordings
The first search for data signals used detectors that had never met a real one. This one was tried on 18 real recordings before it was run. It decoded no message.

**Question:** do any soundtracks hold touch tones, modem, fax, Morse, teletype, slow-scan TV, amateur radio or computer tape signals, at any speed from 1/16 to 16?

- **Date:** December 24, 2026. **Status:** repeatable. Criteria were written first; three tests used to judge hits were added afterward.
- **Inputs:** 575 of 581 soundtrack files, whole length, left, right, and left minus right: 227.3 hours, **149.5 with sound**. Eight sounds freed of a slowdown, 1.0 hour.
- **Left out:** RESET STRANGE YD (the same recording as HOLDOUT, which was scanned), AZO 0 to 3 and a second upload of AZO 0.
- **Method:** nine passes, one for each doubling of speed. A hit must decode and pass the check of its own standard. Tones or timing alone count as a lead.
- **Controls:** 18 real recordings and 14 signals made for the test, at 13 speeds, in Vorbis and AAC at 64 and 128 kbit/s. 15 of the 18 are read. The table on [[sound-searches#data-signals|the page on searches]] gives the speeds. Under another sound, 41 to 43 of 45 are read when the signal is 20 dB louder, 36 to 40 at 10 dB, and 19 to 22 when both are equally loud.
- **Run:** `analysis/data-signals/run.sh`
- **Result:** none. 522 hits passed a check by accident. Those stored were judged: low rumble and repeating rhythms taken for Morse, loops whose data bits never change, a buzz in RELOCK, and computer tapes that hold nothing but zeros.
- **[[handshake|The handshake]]:** beside seven real modem and fax recordings, at 1/16 to 16 times the speed and in both directions, the best likeness is 0.67. Unrelated sounds reach 0.74, and true copies at least 0.86. No detector finds a message in it.
- **Changes during the run:** the survey stopped while saving file 502, and was stopped by hand before the last six files. The detectors were not changed.
- **Could not see:** the data part of fast modems and of fax pages; modems, slow-scan TV and tape as quiet as the sound over them; speeds 8 and 16 in the 29 files of two hours or more; weather fax, MFSK16 and FT8; codes with no public standard.
- **Raw results:** `reach.txt`, `mix.txt`, `survey.tsv`, `hits.txt`, `hits-opened.txt`, `tape-opened.txt`, `morse-waves.txt`, `relock-psk31.txt` and `handshake.tsv` in `analysis/data-signals/`

::evidence analysis/data-signals/det.py | the detectors
::evidence analysis/data-signals/CHECKS.txt | the marks, and each change

### How often does the test used on CREM err?
The test that recognized the poem in CREM had never been tried on distorted speech with known words. Here it was applied to 24 readings of printed verse. It missed many texts that were read, and accepted none that were not.

**Question:** how often does the test miss a text that is read, and how often does it accept one that is not?

- **Date:** December 24, 2026. **Status:** run once. The main test was interrupted after 17 cases and continued. `run.sh` was written afterward and has not been run from start to finish.
- **Inputs:** 24 LibriVox recordings (`recordings.tsv`), with texts from Project Gutenberg: 20 little-known poems and 4 famous ones; [[crem|CREM]]; [[harvest|HARVEST]] from 4:42:10 for comparison; the transcripts of 2016.
- **Method:** the criteria were written first. Six lines of each reading were distorted in two ways, with noise and by removing the pitch, until the free transcript of the program Whisper gave at most 1% of the content words. In CREM it gives 1.2% and 0% for the two halves. The unchanged test then compared the true text with 100 wrong orders and 100 other verses.
- **Run:** `bash analysis/crem-control/run.sh NEMO_PYTHON OUT`, about five hours on a shared graphics card
- **Result:** of the 20 little-known texts, 13 (noise) and 7 (no pitch) beat all 200 others. The mark of 16 was not reached. Of the 4 famous ones, 4 and 2 did. A text tested on another reading never did, in 48 trials, so the true rate of false acceptance is probably below about 6%.
- **Single lines:** true lines pass in 50% and 39% of trials, lines that are not read in 4% and 2%.
- **CREM:** lines 7 to 12 score 51.5 and beat all 719 wrong orders (41.4 at most) and 1,000 other verses (12.9). Lines 1 to 6 score 21.2 and beat all 1,000 verses (8.2), but 4 of 119 wrong orders do as well. Lines 13 to 19 as a whole fail.
- **"Such as":** CREM favors "as" by 4.1 points, or 4.3 with BROAD as comparison. In 20 trials where a reader said "is", "as" never led by more than 1.9.
- **Line times:** on undistorted readings the program places the start of a line 0.76 s too early (middle value). On distorted ones 90% of the starts lie within 1.25 s (noise) and 3.0 s (no pitch).
- **People and programs:** the listeners of 2016 found 5 or 6 of the 46 content words of lines 1 to 12. Without the text, Whisper found 1 and the program Parakeet v3 found 5.
- **Second check:** the numbers of 13, 7, 4 and 2 and the points for single words were counted again from the saved results, with separate code.
- **Failed checks:** the test for poems that the program knows by heart found nothing even for famous ones. The second distortion was harsher than intended in 22 of 24 cases.
- **Could not see:** the rate of error for CREM's own distortion, which is unknown. In CREM the pauses are 12.7 dB below the loud moments; with noise the figure is 2.6, without pitch 10.4. A free transcript near zero shows only that a sound is at least as illegible as CREM.
- **Raw results:** `CHECKS.txt`, `report.txt`, `after.txt`, `people-count.txt` and `r/` in `analysis/crem-control/`

### What does ZUFCHO share with other videos, and where?
ZUFCHO's right channel holds two sounds known from other videos: the usual voice's E and the handshake. No copy of the left channel's phrase was found at normal speed. At other speeds the test failed its own control, so that question is open.

**Question:** which stretches of [[zufcho|ZUFCHO]] occur in other videos, and at which times?

- **Date:** December 24, 2026. **Status:** run once in its final form. The E was compared again by the lead with separate code.
- **Inputs:** ZUFCHO's WebM file; the full reading (♐100453); one clip of E each from the original series, BRILL and EL, and MAX TEND; the handshake in CAB, MUL, LONE, HARVEST and DUAL. For the phrase: DEPTH's 100 sounds, 574016, CREM, LONE, RAPID, REDLOC, DELOCK and LOCK's left side.
- **Method:** the criteria were written first. Slide pieces along each sound, 60 to 3,500 Hz. For the phrase, four pieces of 0.5 s at 1,388 speeds from 0.5 to 2, 90 to 1,000 Hz.
- **Run:** `python -B analysis/zufcho-page/measure.py FOLDER`, then `speeds.py`
- **Result, E:** right side, 1.08 to 1.83 s, 0.997 to 0.9998. The best wrong character scores 0.82, E backward 0.37, unrelated sounds 0.29. It starts 1.144 s into the video and 1.146 s into the clip, so the whole clip was probably laid at the start.
- **Result, source of the E:** not the tested files of BRILL or EL. For the original series it could not be decided.
- **Result, handshake:** right side, 2.81 to 3.80 s. Six copies agree with the earlier figures within 0.01. Backward 0.55 at most, unrelated 0.13. In all 266 clips of CAB and MUL that have it, it starts at 2.54 s after complete silence.
- **Result, phrase:** left side, 0.44 to 2.62 s. At other speeds the best score is 0.41, under the criterion of 0.5.
- **Result, channels:** unrelated. No stretch of ZUFCHO is repeated within it.
- **Failed check:** the phrase, planted at 0.8 speed in CREM and DEPTH, was found in one of eight pieces at equal loudness and in four at 6 dB above. A first run with steps of 0.3% also failed (`speeds-coarse.txt`), and read DELOCK in place of LOCK.
- **Changed on the way:** the mark for the source of the E assumed two copies with equal errors, and now counts only shares near 0. The limits for the phrase's edges were set after a first look.
- **Could not see:** a slowed copy of the phrase that is not much louder than the sound around it. The noise in the pause before the E did not survive compression.
- **Raw results:** `CHECKS.txt`, `measure.txt`, `speeds.txt` and `speeds-coarse.txt` in `analysis/zufcho-page/`

### Which other soundtracks have the voice's gap?
No new case was found. The test sees long passages of the voice, but it misses single letters under another sound.

**Question:** [[unknown-voice|The usual voice]] lacks the pitches between about 1,700 and 4,800 Hz. If the maker had treated other speech in the same way, the gap would show it even where the words are none of the 36 known characters. Which soundtracks have the gap?

- **Date:** December 25, 2026. **Status:** run once; not settled for short passages.
- **Inputs:** 152 soundtracks of long videos, 88 hours, each side and the difference of the sides. In a first run also BRILL 50000 to 50099, BROAD, BROTHER, CLEAN, DUAL, FEND, FOND and LOCUS 0 to 3.
- **Method:** the criteria were written first. Windows of one second, two for each second. A window counts if the gap is at least 12 dB deep on both sides and both edges lie where the voice has them. Two windows in a row name a soundtrack.
- **Run:** `gaps.py` in `analysis/mnat-round11/`
- **Result:** the usual voice was named in BRILL 50000 to 50099, [[n-brill|N* BRILL]], [[nameless|the nameless video]], [[brill-49999|BRILL 49999]] and [[delock|DELOCK]].
- **Two false alarms:** the right side of [[rate|⊕RATE]] has 17 passages, one of them repeated about every 17.4 seconds. They consist of level tones with silence between them, not of speech. [[neo|NEO]] has 1.5 seconds, only in the difference of its sides.
- **Control:** 100 of 100 single clips of the voice were found, and none of 52 knocks and noises.
- **Failed check:** the letters in [[zufcho|ZUFCHO]], [[lock|LOCK]] and [[max-tend|MAX TEND]] were not named, although their spectra show the gap. They are too short or lie over another sound.
- **Could not see:** speech without the gap, at another speed, or shorter than about 1.5 seconds.
- **Raw results:** `CHECKS.txt`, `gaps-1.txt` and `gaps.txt` in `analysis/mnat-round11/`

### The voice in other long videos

The usual voice says letters and digits in many videos. This test searched 55 hours of longer soundtracks for the 36 known characters at normal speed. It found the words already known and no new ones.

**Question:** do the long videos hold any of the 36 spoken characters that nobody has noticed?

- **Date:** December 23, 2026. **Status:** Repeatable. It takes hours, so it was not run again.
- **Inputs:** 138 files, 55.1 hours. List `voice-in-long-videos`.
- **Method:** each file at 4 kHz, left, right and left minus right, against the 36 characters at normal speed, plain and with loud pitches evened out. It also looks for every noise clip from the short videos.
- **Run:** `bash analysis/work-folder.sh WORK videos sound` (slow, 2 GB). In WORK, `python3 -I transcription/sim.py WORK PROJECT/transcripts`, which makes `clips.pkl`. In WORK/hunt/speech, `python3 -I clips.py .`, which makes `nonchar.pkl`. Empty `out/`, then `bash run1.sh .` starts the search and `python3 -I rep.py .` lists the hits.
- **Result:** the known words, and no new ones.
- **Later check:** [[neo|NEO]] was searched above as posted, slowed 14.90 times. Its restored 30 seconds do not hold the voice either: the best score is 0.14 at normal speed, and 0.46 at any speed from half to double, against 0.42 for the sound backward. The voice laid over it on purpose scores 0.76. The script is `analysis/reconcile/neo_voice.py`.
- **Could not see:** other voices, changed speeds in most files, and speech under loud noise. [[test-log-sound#does-the-usual-voice-speak-in-a-long-soundtrack-at-another-speed|A later search]] covers a quarter to double speed in 164 soundtracks.
- **Raw results:** `analysis/hunt/kept/speech/out/`, one file each

::evidence analysis/speech/long.py | the search
::evidence analysis/inputs/voice-in-long-videos.tsv | the files

### Does the usual voice speak in a long soundtrack at another speed?
No new word was found. In all 164 long soundtracks with sound, searched at a quarter to double speed, the usual voice speaks only where it was already known, at normal speed. One weak match in a joined copy of DEPTH was rejected by a further test.

**Question:** [[unknown-voice|the usual voice]] had been sought in the long soundtracks [[test-log-sound#the-voice-in-other-long-videos|at normal speed only]], while many sounds of the second channel are slowed. Does it say a word in one of them at another speed?

- **Date:** December 26, 2026. **Status:** run once, with criteria written first. A first part covered 24% of the hours with sound, and the rest followed on the same day.
- **Inputs:** 180 soundtracks of 20 seconds or more, of which 16 are silent; some are copies of a video, or recordings about the videos by other people. Searched: all 164 with sound, 171.5 hours, left and right apart where they differ. The list is `sounds.tsv`.
- **Method:** the waves of the 36 known characters were laid along each sound at 1,040 speeds, 0.2% apart, with loud pitches evened out. A word needs two different characters at one speed within 36 seconds of the voice's own time. Its mark is the likeness of the second-best character, multiplied by how far it exceeds the second-best character played backward in the same window. Two neighboring speeds must both reach 0.62.
- **Limit:** 0.62 was set before the search, from 11,040 chance windows with the characters played backward, for the number of windows in a full search. In the search itself, 16,741,820 windows, the backward characters reached 0.47 at most.
- **Test on planted words:** 100 words of four characters were laid by this project into real soundtracks at chance speeds, half of them overloaded, and saved again in YouTube's format.
- **Run:** the commands in `analysis/voice-speeds/commands.txt`

| Loudness of the planted word against the soundtrack | Found | Criterion |
| --- | --- | --- |
| Equal | 91 of 100 | 85 |
| 6 decibels lower | 80 of 100 | none |

- **Known words, found without a hint:** FREEBIRD3 in [[max-tend|MAX TEND]], "I AM NOT" in [[delock|DELOCK]], REDLOCK in [[redloc|REDLOC]] and LOCK in [[lock|LOCK]], all at normal speed. "0 4 9 9 9" in [[brill-49999|BRILL 49999]] was missed under its louder noise. Four of five were required.
- **Nearest values below the limit:** 0.61, on the right side of the joined copy of [[depth|DEPTH]] in which the match below was found, and 0.59, in a shorter joined copy at 0.743 times the speed. At the second, neighboring speeds name different characters, up to 39 seconds apart, so it is no word.
- **Failed checks:** none of the criteria. Two faults of the programs were found with made sounds and mended before the search. The search was restarted once with settings that save time; on a made sound both settings gave the same marks.
- **A match in DEPTH, rejected:** at about 78 minutes of a joined copy of more than four hours, two neighboring speeds near 0.654 reach 0.638, above the limit. By the criteria of the search this counted as a confirmed word. A further test, with criteria of its own written first, compared the match with the same place at speeds 1 to 5% away. It fits 1.09 to 1.10 times better at its own speed, where 1.15 was required. The voice, laid into the same soundtrack 100 times, reached 1.15 in 99. No other passage of that soundtrack reaches the limit, so chance alone was not shown.
- **Could not see:** a single character or one character repeated; another voice, or the same man saying anything else; a change of pitch or tempo alone; speeds outside a quarter to double, among them [[neo|NEO]]'s, slowed 14.9 times; a voice much fainter than the sound around it; a voice played backward, which served as the control.
- **Raw results:** `CHECKS.txt`, `gate.txt`, `controls.txt`, `hits.txt` and `results.tsv` in the same folder; the first part alone in `first-part/`, and the further test in `depth-match/`

### Letters in HARVEST's slowed-down pattern, or in BRINE

HARVEST has a repeating pattern that might be slowed-down speech, and BRINE is mostly hiss. This test looked for the known voice in both. The best match is 0.44, where a real one scores over 0.8, so no letters were found.

**Question:** if the [[harvest-pattern|pattern in HARVEST]] is slowed-down sound, is it speech? Does [[brine|BRINE]] hide any?

- **Date:** December 23, 2026. **Status:** Repeated. The same best score.
- **Inputs:** HARVEST, RESET STRANGE YD and the BRINE soundtracks, all in list `voice-in-long-videos`.
- **Method:** turn each buzz into one value, treat the values as sound, and compare with the 36 characters at five speeds from half to double.
- **Run:** in WORK/hunt/audio: `python3 -I h4.py HARVEST.webm 70.56 harv_px.npy`, `python3 -I PROJECT/analysis/log-checks/letter_sounds.py ../videos.csv letters.pkl` (needs the videos), then `python3 -I lt3.py`.
- **Comparisons:** 3,060.
- **Result:** best 0.44. A real one scores over 0.8.
- **Could not see:** speeds outside that range, or another voice.
- **Later result, December 25, 2026:** the test was repeated for HARVEST on the decoded layer, 496 seconds with all its values, left and right, at the same five speeds. The best score is 0.52, and 0.56 for the characters played backward; 0.80 was asked. Of 36 characters laid over the layer at equal loudness, 35 were recognized. No letter was found. Only 57.5% of the layer is readable, and its middle, from 173 to 307 seconds, is unreliable. Script and result: `restored.py` and `restored.txt` in `analysis/reconcile/`. BRINE was not repeated, because its hiss is a [[test-log-files#which-program-is-brines-64-bit-windows-program|known program file]].
- **Raw results:** `lt3.txt`, saved again

::evidence analysis/hunt/kept/audio/lt3.py | the test

### On-off bytes in other sounds

The static in CAB and MUL stores letters as half-second bursts of on and off. This test looked for the same code in other videos and did not find it.

**Question:** do other videos hold half-second on-off bytes, like the static in [[sequence|CAB and MUL]]?

- **Date:** December 23, 2026. **Status:** Repeated for the season clips. The long soundtracks were not run again.
- **Inputs:** `NOISE`, 18 CAB clips for comparison, and the 141 files in list `standard-signals`.
- **Method:** loudness every 10 ms, overall and above 2 kHz. Fit eight equal slots, each loud or quiet, at widths from 0.30 to 0.80 seconds. A real signal should favor widths near half a second.
- **Run:** `python3 -I analysis/signals/onoff.py clips NOISE "FOLDER/CAB series"`. For the long ones: `python3 -I analysis/signals/onoff.py env analysis/signals/scan-list.tsv ENV 100000 0/1`, then `python3 -I analysis/signals/onoff.py score ENV`. ENV takes 390 MB and is not kept.
- **Result:** none. CAB clips score 0.86 in the middle of the range. Season clips score 0.00 to 0.47. In the long files single places reach 0.97 (BELT 10), but other widths do as well just as often, so these are chance.
- **Could not see:** slots of other lengths, or signals under louder sound.
- **Later result, December 25, 2026:** the test was repeated on HARVEST's decoded layer and on [[neo|NEO]] at its original speed, and decided nothing. No sound came near the criterion: over eight bytes in a row the best score is 0.32, where 0.86 was asked. The control failed in all six cases, however: on-off bytes laid over the sounds were not recognized either. The rule was changed twice, each time after a failed control, as `analysis/reconcile/CHECKS.txt` states. NEO could not have met the criterion: at its original speed the sound lasts 30.27 seconds, and eight bytes at the 0.513 seconds a slot of the control need 32.8. NEO can hold seven whole bytes of this kind at most, HARVEST's layer 121. The question remains open for these two sounds, and no bytes have been read from either.
- **Raw results:** `analysis/signals/onoff_scores.txt`, and `onoff.txt` saved again

::evidence analysis/signals/onoff.py | the test

### Where HARVEST's 13 Cs fall

The voice says "C" 13 times during HARVEST. This test asked whether those moments mark something in the picture or the sound. Nothing beyond luck was found, but 13 moments are too few to show a weak link.

**Question:** do the 13 spoken Cs in [[harvest|HARVEST]] mark something in the picture or the sound?

- **Date:** December 23, 2026. **Status:** Repeatable. The first output was not saved, only its picture.
- **Inputs:** frame colors of HARVEST, and its soundtrack at 4 kHz.
- **Method:** ten measures at the 13 times: loudness, change of sound, brightness, color, change of picture. Compare with 20,000 random sets, and with the same spacing shifted 2,000 ways.
- **Run:** `ffmpeg -i HARVEST.webm -map 0:a:0 -ac 1 -ar 4000 -f s16le H.s16`, then `python3 -I analysis/signals/harvest_c.py viewer/composites/one-offs/harvest.rgb H.s16 OUT.png`
- **Result:** the strongest is loudness, at 0.02. With ten tries that is about 1 in 5, so nothing.
- **Later check:** the Cs do not follow [[harvest|HARVEST]]'s repeated recordings. Two of the 13 fall inside a play, where 1 to 6 are expected by chance (`analysis/reconcile/harvest_cs.py`). The rows in the first test were taken as 750 wide, and the picture is 700.
- **Could not see:** links to anything not measured. 13 is few, so only strong links would show.
- **Raw results:** `harvc.txt`, saved again

::evidence analysis/signals/harvest_c.py | the test

### Drawn pictures in spectrograms

A spectrogram shows the pitches of a sound over time, and pictures can be drawn in it. This test viewed the long soundtracks in that way. None was seen, by eye only, in the parts that were viewed.

**Question:** do the long soundtracks show drawn pictures when viewed as spectrograms?

- **Date:** December 23, 2026. **Status:** Incomplete. It was done by eye. **There is no list of the files and stretches that were looked at.**
- **Inputs:** soundtracks of the long videos.
- **Method:** draw spectrograms and look.
- **Run:** `rend.py` and `r1.py`, `r2.py` and `r7.py` in WORK/hunt/audio, after `dec.py` has read the soundtracks
- **Result:** none seen.
- **Could not see:** anything outside the parts viewed, or faint.
- **Raw results:** the pictures `r1.png` to `r7.png` in `analysis/hunt/audio/`

::evidence analysis/hunt/audio/rend.py | draws them

### Standard signals in the soundtracks

Touch tones, Morse, fax and modem signals are common ways to hide data in sound. This test searched for them in 201 hours of soundtracks. Every strong hit turned out to be music, a loop or an effect of compression, so none was found.

**Question:** do any soundtracks hold touch tones, modem or fax tones, Morse, teletype or slow-scan TV?

- **Date:** December 23, 2026. **Status:** Repeated. Four files scanned again gave identical scores.
- **Inputs:** 141 files, list `standard-signals`. One file stands for each group with the same soundtrack. They last 200.9 hours, of which **135.8 hours have sound**. The rest is silence. Every file was scanned to its end.
- **Left out:** the short spoken clips of the first channel and Twitter. For [[moth|MOTH]] only files 0 and 55 were scanned, after five MOTH files were compared and matched.
- **Method:** each file at 8 kHz, in 40 ms windows every 20 ms, on left, right, and left minus right. Eight kinds of modem and teletype tones, touch tones, six slow-scan TV and fax line speeds, Morse from 12-second stretches, and any two-tone keying. The exact limits are at the top of the script.
- **Run:** `python3 -I analysis/signals/scan.py analysis/signals/scan-list.tsv OUT 100000 0/1`, then `python3 -I analysis/signals/report.py OUT 6`
- **Result:** nothing real. The strongest hits were opened and were music, loops, overtones or compression.
- **Could not see:** fast modems (V.22 and later), and signals that were sped up or slowed down. The detectors were not tried on a real modem or fax recording. Weaker hits were not all opened. [[test-log-sound#standard-signals-with-detectors-tried-on-real-recordings|A later search]] covers both points and also found none.
- **Raw results:** `analysis/signals/raw-scores/`, summary in `analysis/signals/scores.txt`

::evidence analysis/signals/scan.py | the detectors
::evidence analysis/inputs/standard-signals.tsv | the 141 files

### Is there sound in MAX TEND after the voice?

MAX TEND seems silent once the voice stops. A listener heard bumps in it, and this test measured them. There are faint steps and clicks to the very end, which later proved to be [[poem|the poem]].

- **Date:** December 23, 2026. **Status:** Repeatable. Suggested by TheAmazingDoctorLOL on the community's Discord on November 27, 2026. In July 2016 a user whose account has since been deleted had [heard "a very faint bumping"](https://www.reddit.com/r/UnfavorableSemicircle/comments/4sw0rn/).
- **Inputs:** [[max-tend|MAX TEND]]'s video, in `one-offs/second-channel/`.
- **Method:** follow the offset in steps of a tenth of a second, remove it, and measure what is left.
- **Run:** `python3 -I analysis/max-tend-quiet/quiet.py VIDEO`
- **Result:** the offset jumps from -0.341 to -0.329 at 87.3 seconds, where the listener heard a bump. It jumps 343 times in all. After the first minute, 9,336 tenths of a second hold clicks, right to the end.
- **Could not see:** what the sounds are.
- **Raw results:** `analysis/max-tend-quiet/quiet.txt`

### Is there a second voice in MAX TEND?
None was found. A second voice as loud as one hundredth of the quiet sound would have been noticed.

**Question:** does [[max-tend|MAX TEND]] hold a second voice under the one that spells FREEBIRD3, or under the quiet text? mnat reports none, without figures.

- **Date:** December 25, 2026. **Status:** run once, with two tests added for one doubtful place. The criteria were written first.
- **Inputs:** the WebM copies of MAX TEND and [[fond|FOND]] 0; clips of the 36 characters from the first channel; 16 pieces of other speech, recorded and artificial.
- **Method:** the quiet sound is the right side of FOND 0. It was fitted and taken away, which leaves about 3% of it (−30 decibels). In the first 22 seconds the known voice was taken away as well. What is left was given to a speech detector in pieces of 10 seconds, and compared with the 36 characters.
- **Run:** `maxtend.py`, `followup17.py` and `followup17b.py` in `analysis/mnat-round17/`
- **Result, any voice:** the detector reports speech in none of 165 pieces. In the first 22 seconds it stays under its limit too.
- **Result, the known voice:** two of 81 stretches pass the limit of 0.228: an H at 17:55.5 with 0.258 and an F at 4:49.5 with 0.233. The H is no spoken letter: a real one at the loudness measured there scores 0.38 to 0.61 in 18 of 20 cases, and it explains only 9% of the wave. The F was not followed further.
- **Control:** speech planted before the subtraction, at 40 decibels below the quiet sound, was found in 16 of 16 cases, and single characters in 37 of 40. At 50 decibels below it was 9 of 16 and 34 of 40.
- **Failed checks:** the mark for the known voice asked that no real stretch pass the limit, and two did. 20 pieces of other speech were planned and 16 came out. One control, with six clips of the same letter, was useless, since they are one recording.
- **Could not see:** fainter voices, and distorted ones, which the detector may not recognize. In the first 22 seconds the rest is louder (−16 decibels), and no voice was planted there.
- **Raw results:** `CHECKS.txt`, `maxtend.txt`, `followup17.txt` and `followup17b.txt` in the same folder

### Is speech under the knocks of season 12?
The usual voice is not under them. Another voice is excluded for 30 of the 33 sounds, down to a tenth of their loudness, and undecided for three.

**Question:** does speech lie under the knocks of [[original-series-seasons|season 12]], posted on June 12, 2015? [[test-log-soundtracks#do-the-knocks-of-season-12-have-the-voices-gap-or-speech-under-them|An earlier test]] found too few planted characters to say.

- **Date:** December 25, 2026. **Status:** run once. The criteria were written first; what the detector heard in three sounds was examined afterward.
- **Inputs:** the 33 different sounds of season 12, the 36 characters of [[unknown-voice|the usual voice]], and 20 pieces of other speech.
- **Method:** each sound is evened by its own pitches, so that the knocks count less, and every character is laid on every place, from 150 to 7,500 Hz. The limit is the highest score of 200 characters played backward on any sound (0.254). Other voices are looked for with a speech detector.
- **Run:** `knocks17.py`, `knocks17b.py` and `followup17.py` in `analysis/mnat-round17/`
- **Result, the usual voice:** the highest score is 0.243, and none passes. Planted characters are found at the right place in 39 of 40 cases at a thirtieth of the knocks' loudness (−30 decibels), and in 34 of 40 at a hundredth.
- **Result, another voice:** 18 of 20 planted pieces are found at a tenth of the loudness (−20 decibels). Three real sounds pass the limit as well: ♐815330, ♐452785 and ♐423804. The first and the third are one recording. Between the knocks they hold only a rumble below 1,000 Hz, where speech would have more. A pitch is clearly commoner where the detector reports speech in only one of the three.
- **Result, shared recordings:** nine pairs of the 33 sounds are cuts of the same recording, up to 5.6 seconds apart (likeness 0.94 to 1.00; unrelated pairs reach 0.64). [[test-log-soundtracks#season-12s-repeats|An earlier test]], which compared the first ten seconds, had found two of them.
- **mnat:** published on December 25, 2026, that no speech leaked into these sounds. For the usual voice this is confirmed.
- **Failed checks:** knocks in disorder do not mislead the detector (0 of 33), so its three reports are not explained. Ten sounds pass their own limit, where chance gives five; most of the letters are H and F, which are mostly breath.
- **Could not see:** another voice at less than a tenth of the loudness.
- **Later test:** [[test-log-sound#is-anything-voice-like-left-when-the-knocks-of-season-12-are-removed|with the knocks cut out]], none of the 33 sounds holds anything voice-like, the three named here included.
- **Raw results:** `CHECKS.txt`, `knocks17.txt`, `knocks17b.txt` and `followup17.txt` in the same folder

### Is anything voice-like left when the knocks of season 12 are removed?
Nothing voice-like was found once the knocks were cut out. A single spoken character would have been noticed down to a third of the knocks' loudness, if it holds a pitch.

**Question:** is anything voice-like under the knocks of [[original-series-seasons|season 12]], posted on June 12, 2015, once the knocks are removed? [[test-log-sound#is-speech-under-the-knocks-of-season-12|An earlier test]] excluded the usual voice, but a speech detector had named three of the 33 sounds without a known reason.

- **Date:** December 25, 2026. **Status:** run once in its last form. Two earlier forms failed. All criteria were written before their runs.
- **Inputs:** the 33 different sounds of season 12; 72 clips of [[unknown-voice|the usual voice]], two of each character; 20 pieces of five seconds of other voices.
- **Method:** moments 10 decibels over their surroundings were cut out. What stands still in pitch through the whole sound was divided out. Then a row of multiples of one pitch, from 70 to 350 Hz, was looked for that lasts 0.2 seconds and may move. The limit for each sound is the highest value of 40 sounds made from it: 20 of noise with the same loudness, and 20 copies with scrambled phases.
- **Run:** `knocks19.py`, `knocks19b.py`, `knocks19c.py` and `knocks19d.py` in `analysis/mnat-round19/`
- **Result:** none of the 33 sounds passes its own limit; chance would give 0.8. The three sounds named by the detector reach 1.98, 1.91 and 2.22, with limits of 2.85, 2.80 and 2.65.

| Loudness of the added voice against the knocks | Usual voice, 62 clips with a pitch | Other voices, 20 pieces of 5 seconds |
| --- | --- | --- |
| 0 decibels | 62 | 20 |
| −10 | 61 | 20 |
| −20 | 47 | 20 |
| −30 | 41 | 20 |
| −40 | 24 | 19 |

- **What the sounds share:** all 33 have standing tones at 289 and 547 Hz. The second is not twice the first, so they are no row of multiples, as a voice has, but fit the ringing of a room, an object or a device.
- **Failed checks:** the first form held the knocks down over 0.2 seconds, which also removed the falling pitch of the usual voice (24 of 72 clips found without any knocks). The second form was misled by the standing tones: all 33 sounds and all their scrambled copies passed. With one common limit for all sounds, −10 decibels gives 50 of 62, where 56 were needed.
- **Could not see:** whispering; the characters F, H, S, X and 6, which are mostly breath (the earlier test covers them for the usual voice); a single character at a tenth of the knocks' loudness or less.
- **Raw results:** `CHECKS.txt` and `knocks19*.txt` in the same folder

### Is there speech that everyone missed?

**Later result, December 24, 2026:** BROAD's sound [[test-log-files#are-the-sounds-that-rest-at-the-lowest-value-computer-files|is a list of values at 4,419.2 a second]]. At two of the three places, 7:29 and 10:17, it [[test-log-files#which-files-are-played-in-broad|plays a library of Microsoft Silverlight]], with [[test-log-files#what-lies-over-the-files-in-broad|a noise of unknown source]] over it. The steady rate alone does not exclude speech.

This test searched every soundtrack held, 145.5 hours of sound, for speech at nine speeds and in both directions. The only new candidate was in BROAD, and listening made it unlikely. Voices as faint as the possible one in LONE would have been missed.

One script holds every command: `bash analysis/voice-hunt/run.sh VENV_PYTHON NEMO_PYTHON OUTDIR`, run in the project folder. It takes about 2.5 hours on a graphics card with 16 GB. It has not been run from start to finish. Versions are in `requirements.txt`.

**Inputs:** list `voice-hunt`, 226 files. They hold 315 different soundtracks, 229.9 hours long, of which 145.5 hours have sound.

| Question | What was compared | Result | Status |
| --- | --- | --- | --- |
| Which stretches sound like speech? | 1,484,264 windows of 10 seconds, 9 speeds from 1/8 to 20, both directions, raw and cleaned | [[broad|BROAD]] was the only likely new one. The owner of this project has since listened, and thinks it unlikely | First 60 short clips run again: identical |
| Can programs read the best ones? | 70 windows, 3 speech programs. Then 63 windows in 30 versions each | Agreed words only in [[crem|CREM]], apart from one "What?" on a 4-second clip, which was put down to chance | Repeatable |
| Does the known voice appear anywhere new? | 36 characters against every soundtrack | [[brill-49999|BRILL 49999]] says 4 where people heard 8 and 2 | Repeatable |
| Is [[rapid|RAPID]] the NATO alphabet? | the alphabet against 400 random word lists | No better: 297th and 282nd of 401 | Weak test |
| Is any speech reused elsewhere? | 818,914 comparisons at normal speed | No other copy of the passages tested from BROAD, CREM, LONE and ZUFCHO | Repeatable |
| Is any speech turned upside down in pitch? | 49,980 windows, 5 settings | None | Repeatable |

**Could not see:** voices as faint as the possible one in [[lone|LONE]], which the scan missed. SERN, ZORO and DEPTH, whose sound is not held. At slow speeds, long files were only sampled, and part of that choice was random, so a repeat will differ slightly there.

::evidence analysis/voice-hunt | scripts, clips and results

### Does CREM read the poem?

CREM contains distorted speech that listeners could not agree on. After the poem was found in other videos, this test compared CREM with it. CREM very likely reads lines 7 to 12 of the 19 lines aloud, and likely lines 1 to 6, which did not meet the criterion (graded very likely until December 26, 2026).

- **Date:** December 23, 2026. **Status:** Partly passed. `run.sh` has not been run from start to finish.
- **Inputs:** [[crem|CREM]], first 42 s; BROAD 0, 440 to 482 s, for comparison; Gutenberg books 19221 and 1322 for other verse.
- **Method:** score how much better a text fits CREM than it fits BROAD, with the speech program Whisper large-v3. Compare the poem with its own lines in the wrong order, and with other verse of the same length. The main tests were written before any scoring.
- **Run:** `bash analysis/poem/crem/run.sh TORCH_PYTHON NEMO_PYTHON OUTDIR`
- **Line numbers:** the scripts count "Violet orange often gives rise …" as one line. So their lines 1 to 11 are lines 1 to 12 of the 19 on [[poem|the poem's page]], and their second half, 6 to 11, is lines 7 to 12.
- **Result:** the second half, from "A day in a drop" to "wishes", beats all 200 other texts. The first half, from "By the swing" to "yesteryear", beats all 100 other verses, but 4 of 100 wrong orders did as well. The last four lines also pass one by one.
- **Repeated, December 24, 2026:** for lines 7 to 12, with the voice of HARVEST as comparison in place of BROAD, the outcome is the same: 49.2, against 33.6 for the best wrong order and 10.8 for the best of 1,100 other verses (`analysis/poem/voices/crem.txt`). A [short program](/wiki/file/analysis/crem-page/walk/order_test.py) without any comparison sound gives 0 of 100 wrong orders for these lines. On the first 19 seconds, where other lines are spoken, the same texts give 23 of 100.
- **Failed checks:** two letter-by-letter models. 2 of 1,000 wrong orders and 440 of 1,000 other verses did as well as the poem, so their word tests do not count.
- **Could not see:** most single words, or who is speaking. The method had not been tried on another distorted voice with known words. [[test-log-sound#how-often-does-the-test-used-on-crem-err|A later test]] did this, and gives the rates of error.
- **Later result, December 24, 2026:** the stretch of BROAD used for comparison [[test-log-files#which-files-are-played-in-broad|plays a program file]], with an unknown sound over it. It was chosen as a second distorted voice, and is probably none. It served to cancel the program's preference for ordinary English. The comparisons between texts for CREM remain, since every text was treated alike, but the size of the scores depends on it.
- **Raw results:** `analysis/poem/crem/`

### Do other videos read the poem?

CREM reads only part of the poem, so this test looked for the rest in RAPID, BROAD, ZUFCHO and REDLOC. None of 170 tests passed. A single line, or speech more distorted than CREM's, could have been missed.

- **Date:** December 23, 2026. **Status:** Run once. `run.sh` was written afterward and has not been run from start to finish.
- **Inputs:** [[rapid|RAPID]], first 52 s; BROAD 0 at 7:27, 10:15 and 49:20; [[zufcho|ZUFCHO]]'s left side; [[redloc|REDLOC]], 2:03 to 2:13 at half speed. [[crem|CREM]] as the known case. For comparison, [[harvest|HARVEST]] from 4:42:10, where the usual voice reads the alphabet. Gutenberg books 19221 and 1322 for other verse.
- **Method:** the score used for CREM, with Whisper large-v3, but with the place of the line unknown. A text must beat 100 other verses and 100 wrong orders, then 1,000 fresh verses against two comparison sounds. The criteria were written first. Pairs of lines were added after the single-line control, before the other videos were scored.
- **Run:** `bash analysis/poem/voices/run.sh NEMO_PYTHON VERSEDIR OUTDIR`, about two hours on a graphics card
- **Result:** no. None of 170 tests passes the first round. In RAPID, the unread lines in order score 2.8, and 76 of 100 wrong orders do as well.
- **Control:** in CREM, the last four lines it reads score 53.6 and pass, and so do all three pairs of them. Lines 13 to 19 fail. *Later result:* line 13 was tried here whole, which would miss a line that is cut off; [[test-log-sound#does-crem-go-on-into-line-13|a test of that case]] did not settle it. Its first line also passes alone.
- **Later result, December 24, 2026:** [[test-log-sound#how-often-does-the-test-used-on-crem-err|on readings with known words]] the test found six lines in a row in 13 or 7 of 20 cases, depending on the distortion. The failures here are therefore weak evidence that these videos do not read the poem.
- **Failed check:** single lines. Only one of CREM's last four is found alone, so a single line elsewhere could be missed.
- **Could not see:** speech much more distorted than CREM's, or other parts of BROAD and REDLOC.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/poem/voices/`. They number the poem as 18 lines, so their lines 12 to 18 are 13 to 19 on [[poem|the poem's page]].

### Does a published reading fit the phrase in ZUFCHO better than other words?
None was supported. Fourteen published wordings and spellings of the phrase in the left channel of ZUFCHO were scored by two speech programs against 1,000 other phrases each, and none met the criterion. The same test recognized 35 to 40 of 40 made phrases and 4 to 7 of 7 human ones after similar distortion. One of the two programs detects less sound in ZUFCHO than in nearly all of those known cases, so the result does not show that every published reading is wrong.

**Question:** does any of the [[zufcho#what-does-the-left-channel-say|readings published for the phrase]] in [[zufcho|ZUFCHO]] fit the sound better than other phrases of the same length and equally common words?

- **Date:** December 26, 2026. **Status:** run once. The criteria were written before the first score. Three sets of additions are dated in `CHECKS.txt`.
- **Inputs:** ZUFCHO's WebM file, left, 0.36 to 2.72 s. Twelve wordings from its page, with their variants, and the title spelled forward and backward. "Hear me" and "hear you" alone, "azey-kay-yeero" and "not English" were not scored.
- **Method:** two programs already on the disk, wav2vec2-large-960h-lv60-self (letters) and wav2vec2-lv-60-espeak-cv-ft (phonemes), give the probability of a phrase for a sound. The average for 24 unrelated distorted phrases is subtracted. Each word of the 1,000 comparison phrases has the same number of syllables as the word it replaces and is about equally common. Each sound was scored as uploaded, with its pitches evened out, and as [[test-log-soundtracks#is-zufchos-phrase-in-any-other-soundtrack-at-any-speed|restored]]. Two programs and two versions give four scores.
- **Known cases:** 40 phrases made with espeak-ng in ten voices and seven stretches of two human readings, 1.7 to 2.3 s long, with ZUFCHO's spectrum, rumble, hiss, overload and compression. Required in each of the four scores: at least 24 made and 4 human phrases in the top 1%.
- **Criterion for a reading:** at most one of 1,000 comparison phrases scores as high, in all four scores, and the reading leads the others.
- **Run:** in `analysis/zufcho-readings/`, with a Python that has torch, transformers and scipy: `passages.py FOLDER > passages.txt`, `cases.py FOLDER > cases.txt`, `damage.py FOLDER > damage.txt`, `emissions.py FOLDER`, `score.py FOLDER > gate.txt`, `readings.py FOLDER > readings.txt`, `after.py FOLDER > after.txt`. About 35 minutes on one processor core.
- **Result, readings:** none of the 14 met the criterion.
- **Control, known cases:** passed in all four scores.

| Version | Program | Made phrases in the top 1%, of 40 | Human phrases, of 7 | Wrong phrases, of 47 |
| --- | --- | --- | --- | --- |
| Undamaged | Letters | 40 | 7 | 0 |
| Undamaged | Phonemes | 40 | 7 | 0 |
| As uploaded | Letters | 35 | 7 | 0 |
| As uploaded | Phonemes | 37 | 4 | 1 |
| Restored | Letters | 40 | 7 | 0 |
| Restored | Phonemes | 40 | 6 | 0 |

- **Control, backward:** ZUFCHO played backward supports no reading either.
- **Control, planted readings:** each of the 14 was said by a made voice and distorted. Nine would have been supported, and 13 came first among the readings.
- **Strictness:** the criterion for a reading was met by 32 of the 40 made phrases and by three of the seven human ones. A true reading in a human voice could therefore be missed.
- **Limit found afterward:** the letter program detects a sound in only 4 steps of 0.02 s in ZUFCHO as uploaded and in 6 as restored. Of the 47 known cases, one and none have so few. The check set beforehand looked at the certainty of the programs, not at this count, and found ZUFCHO comparable (below 95% of the known cases in one score of four, where two were needed).
- **Failed checks:** none of the criteria. `score.py` stopped while printing its table, after the scores had been saved. The line was corrected, and the scores were not computed again.
- **Could not see:** words that nobody has proposed, other languages, a reading of which only a part is right, and a voice changed in speed or pitch beyond ordinary speech. The imitation follows ZUFCHO in spectrum, loudness and share of samples at the limit only.
- **Raw results:** `CHECKS.txt`, `passages.txt`, `cases.txt`, `damage.txt`, `gate.txt`, `gate.tsv`, `readings.txt`, `readings.tsv` and `after.txt` in the same folder. The last three give the scores of single readings, and are better opened after listening

### Is 574016 one word said over and over?

574016 holds 12 short sounds that may be a voice. This test asked whether they are all one word. The result does not settle it, because no example of one word repeated by that voice was available for comparison.

- **Date:** December 23, 2026. **Status:** Run once, a first look.
- **Inputs:** [[574016]], and the voice's 36 known characters as a yardstick.
- **Method:** the criterion was written first. Cut the sound at its loud parts, and compare every pair by the shape of its spectrum, letting the timing stretch. "Same word" needs the typical pair to be closer than 90% of pairs of different characters.
- **Run:** `python analysis/depth-word/same_word.py`
- **Result:** cannot tell. The typical pair is closer than 65% of them.
- **Failed checks:** the cutting found 10 of the 12 sounds, and joined the first to the burst after it.
- **Could not see:** what one word said twice should score, because the yardstick has only different characters. The steady hum below 900 Hz was left out, and much of the voice may lie there.
- **Raw results:** `CHECKS.txt` and `same_word.txt` in `analysis/depth-word/`

### Does 574016 follow the rhythm of the alphabet reading?

574016 has about the same pace as the recording in which the usual voice reads the alphabet. This test compared the timing word by word and found that it is not that recording.

- **Date:** December 23, 2026. **Status:** Repeated. Identical.
- **Inputs:** [[574016]], and the 67-second reading of A to Z and 0 to 9 that [[unknown-voice#why-we-say-it-is-one-recording|all the letters were cut from]].
- **Method:** the criterion was written first. The gaps between words survive distortion. Slide the run of 12 word starts along the 36 characters, forward and backward, at any one speed from half to double. A match must leave under 0.05 s of error, and be twice as good as the next place.
- **Run:** `python analysis/depth-word/rhythm.py`. It needs scipy and soundfile
- **Result:** no. The best place leaves 0.105 s, and the next 0.114 s. So it is not that recording. The pace is about the same, though: a word every 1.79 s here and every 1.74 s there.
- **Could not see:** another take by the same voice. Word starts were found by an older script and are good to about 0.1 s.
- **Raw results:** `CHECKS.txt` and `rhythm.txt` in `analysis/depth-word/`

### What is in LOCK's two channels?

The community had drawn the icon of the game Hearthstone from LOCK's left channel. This test confirms it: the icon fits at 0.61, and the best other picture at 0.20. The right channel is unrelated to the left and was examined again in the next entry.

**Question:** is the icon in [[lock|LOCK]]'s left channel really Hearthstone's, and does the right channel repeat as GSM phone sound would?

- **Date:** December 23, 2026. **Status:** Each script run once in its final form.
- **Inputs:** this project's copy of LOCK, which is in Opus at 48,000 samples a second, the Hearthstone icon of April 2015, and 121 other pictures from the community's wiki.
- **Method:** draw the height of each spike as a pixel, 256 to a row, with no cleaning. Slide it over the icon, as it is and mirrored, and over the other pictures. For the right channel, find the strongest repeat in each ten-second piece.
- **Run:** `icon.py`, `sound_facts.py` and `sound_picture.py` in `analysis/lock-page/`. The commands are at the top of each.
- **Result, icon:** the clearest part, 35 to 96 seconds, scores 0.61 against the icon, mirrored and as a negative. It is mirrored because the file is played backward. The picture itself [[test-log-files#can-locks-hearthstone-icon-be-read-in-colour|is not a negative]]: this test drew one height for each four bytes. The best wrong place gives 0.22 and the best other picture 0.20. Red (0.613) and green (0.610) cannot be told apart.
- **Result, right channel:** in 6 of 164 pieces the strongest repeat is within 2 samples of 160. The likeness reaches 0.98 at 160, and also at 128. A repeat at 160 alone is therefore no evidence for GSM.
- **Also found:** the voice is on both channels, one letter every two seconds from 0:27. The channels are otherwise unrelated from the start.
- **Could not see:** GSM sound that was slowed down, since the repeat would move. The next test allows for that, and does find it.
- **Raw results:** `icon.txt` and `sound_facts.txt` in `analysis/lock-page/`

### Does LOCK's right channel repeat in GSM blocks?

Telephone sound (GSM) comes in blocks of 160 samples. This test asked whether LOCK's right channel does, once its slowing is undone. It repeats at 150 to 162 samples, which fits but is not proof, because other formats use the same length.

**Question:** GSM phone sound comes in blocks of 160 samples. Does [[audio-composites#the-right-channel|LOCK's right channel]] repeat at that length, once the slowing of the sound is allowed for?

- **Date:** December 23, 2026. **Status:** Run once in its final form.
- **Inputs:** this project's copy of LOCK, right channel, 48,000 samples a second.
- **Method:** measure the distance between repeats in ten steady stretches of eight seconds, trying 11,790 to 11,841 samples in steps of 0.2. Find the highest pitch in the sound, since a recording can hold pitches only up to half its sample rate. Then see where in a block the sound changes.
- **Run:** `right_channel.py` in `analysis/sound-pictures-page/`. The commands are at its top.
- **Result:** the repeats are 11,815.4 samples apart in all ten, with a likeness of 0.83 to 1.00. The sound falls away between 305 and 330 Hz. So it once had 610 to 660 samples a second, and a block is 150 to 162 samples. At 650 a second, 160 samples take 11,815.4.
- **Changes:** 141 clear ones. (A later count from 0:34 on, with another rule, gives 147, or 123 when neighbors are joined: [[lock#the-right-channel|LOCK]].) 98 start within the same 15% of the block, where an even spread would put about 21.
- **Could not see:** which phone format, since others also use 160. No file was decoded. The 141 changes in about 5,300 blocks with sound are fewer than the 1 in 16 that random bytes read as GSM would give. A real file need not be random, and changes close together were counted once.
- **Raw results:** `right_channel.txt` in the same folder

### Drawing the pictures in LOCK's left channel again

The community found several pictures in LOCK's sound. This test drew them again from the copy held here and measured their widths. All were found except possible letters whose place nobody recorded, and the second Hearthstone icon is confirmed.

**Question:** do the [[audio-composites|pictures the community found]] come out of this project's copy, and is the second Hearthstone icon real?

- **Date:** December 23, 2026. **Status:** Run once in its final form.
- **Inputs:** this project's copy of LOCK, left channel, the Hearthstone icon of April 2015, and 121 other pictures from the community's wiki.
- **Method:** for each picture, find the row length that makes neighboring rows most alike, and the speed of the buzz. Draw one pixel per buzz. Slide three parts of the second icon over the real one, shrunk to 192 pixels, in four ways around and every position.
- **Run:** `pictures.py` in `analysis/sound-pictures-page/`. The commands are at its top.
- **Result, first icon:** the heights of the peaks are most alike at 256 to a row, 0.81. At widths from 60 to 399 more than ten away, the best is 0.05. The program begins 48 samples before 0:35. Begun exactly at 0:35, the same measurement gives [0.83 and 0.06](/wiki/file/analysis/fresh-reader/lock_by_hand.txt), the figures on the page of LOCK.
- **Result, widths:** 256 and 192 pixels for the icons, 48 and 32 for the star at 4:30 and 5:17, 190 for the cube, 202 for the ball. A row is bound to be a whole number of buzzes in a repeating sound, so that alone proves nothing. The sizes, and the round ball and ring, are what count.
- **Result, second icon:** the three parts score 0.10, 0.19 and 0.23, all mirrored and as a negative, at icon rows 0, 94 and 140. The best other pictures get 0.06, 0.09 and 0.11.
- **Since then:** the icon has been [[test-log-files#can-locks-hearthstone-icon-be-read-in-colour|read in color at nine sizes]], and is not a negative.
- **By eye only:** the star 16 pixels wide, the star at 9:03, and the gradient. The script does not draw the last two. To repeat them, use rows of 4,186 samples from 9:02 and 6,277 from 9:05 for the star, and 14,650 from 25:15 for the gradient. The first audio composite is the right channel in rows of 11,815.
- **Could not see:** the possible letters, because nobody recorded where they are.
- **Raw results:** `pictures.txt`, `cube-and-ball.png` and `pentagrams.png` in the same folder

### Is DEPTH one word, over and over?

DEPTH uses 100 short sounds that some listeners hear as speech. This test asked whether they are one word repeated, and whether they are speech at all. Neither question could be settled.

- **Date:** December 23, 2026. **Status:** Run twice: on the mix, then on the left channel with the noise reduced.
- **Inputs:** the 88 whole voice-like sounds in DEPTH. Yardsticks: four men from the Buckeye corpus of recorded talk, and the voice's 36 characters.
- **Method:** compare spectrum shapes with timing allowed to stretch. The yardstick had to separate same from different words at 0.85.
- **Run:** `analysis/depth-order/sameword.py`
- **Result:** cannot tell. The yardstick reached 0.795 and 0.758. No two sounds are the same recording (best 0.85, mark 0.9).
- **Is it speech?** Not settled. One of six measures passed on both sides, a speech detector. No word from the speech programs was accepted.
- **Could not see:** a yardstick recorded as badly as DEPTH.
- **Later result, December 25, 2026:** the sounds are [[test-log-soundtracks#in-which-order-were-depths-sounds-filed|consecutive pieces of one numbered list]], and [[test-log-soundtracks#do-the-events-of-depth-share-one-shape|a later test]] asked again whether their events share one shape.
- **Raw results:** `sameword.txt` and `sameword_left.txt` in `analysis/depth-order/`

### Do six descriptions by viewers hold for REDLOC, STRAND, LOCUS 1, BRILL 49999 and BROTHER 31?
None of the six could be confirmed. Two are refuted for the copies held, three were not found, and one is undecided because the video may be lost.

**Question:** members of the community described voices, letters and movements in five videos, which nobody had tested. Are they in the files?

- **Date:** December 25, 2026. **Status:** run once.
- **Inputs:** [[redloc|REDLOC]], STRAND 0 and 1, [[locus|LOCUS 1]], the long [[brill-49999|BRILL 49999]], and [[brother|♐BROTHER]] 31 with the [[sn-brother|⊕BROTHER]] videos.
- **Method:** the criteria were written first. For REDLOC the 36 characters of the [[unknown-voice|usual voice]] were tried forward and backward at 17 speeds from half to double.
- **Run:** `redloc_voice.py`, `pictures.py`, `dot49999.py`, `dot49999b.py` and `brother31.py` in `analysis/reddit-reading/`

| Statement | Result |
| --- | --- |
| [Fiddlerblue, March 19, 2016](https://www.reddit.com/r/UnfavorableSemicircle/comments/4b1ijr/): two more letters at the end of REDLOC, and a burst of data | The letters were not found: best score 0.50, other passages up to 0.41, and 0.51 was asked. The noise stops at 4:31.0; after 0.9 seconds of silence a sound of 0.1 seconds ends the file |
| [AvarisX31, March 20, 2018](https://www.reddit.com/r/UnfavorableSemicircle/comments/85rde5/): a voice in REDLOC at 4:05 to 4:07 | The usual voice was not found, 0.32. Another voice is not excluded |
| [L-1-3-S, February 13, 2018](https://www.reddit.com/r/UnfavorableSemicircle/comments/7ls9lu/): a human voice in STRAND at 0:54 | Undecided. The number of the video is not given. STRAND 0 is silent there, and STRAND 1 has a steady tone of 151 Hz |
| [beasterbrook, December 29, 2016](https://www.reddit.com/r/UnfavorableSemicircle/comments/5dfe3x/): parts of numerals in the first frame of LOCUS 1 | Refuted for the copy held. The frame has one color, single dots and traces of compression |
| [emperor4d, March 19, 2016](https://www.reddit.com/r/UnfavorableSemicircle/comments/4af177/): a blurred dot moves to the right in BRILL 49999 at 16:06 | Refuted for the file. No spot moves to the right for 20 frames anywhere. The dots change place in every frame |
| [IDECm, January 8, 2017](https://www.reddit.com/r/UnfavorableSemicircle/comments/5mpj0v/): the bars of ⊕BROTHER 31 grow where ♐BROTHER 31, at double speed, flickers | Not found: likeness 0.05. 27% of all shifts in time and 14 of 55 other ⊕BROTHER videos fit as well |

- **Control:** in REDLOC the seven letters of REDLOCK were found at 0:27 to 0:39, at 0.61 to 0.84.
- **Failed checks:** the first rule for the dot in BRILL 49999 could not work, because every frame has dots. A new rule was written before the second run.
- **Could not see:** voices other than the usual one, and how the videos looked in the player of the time. IDECm also named a sound near the end of ♐BROTHER 31; that was not tested.
- **Raw results:** `CHECKS.txt` (T1, T3, T4, T6, T7), `redloc_voice.txt`, `pictures.txt`, `pictures.png`, `locus1-first.png`, `dot49999b.txt` and `brother31.txt` in `analysis/reddit-reading/`

### Can the overload in LONE be undone to hear the passage at 0:09?
Not decided. A method that partly undoes the overload works on the handshake, but it did not make recorded speech in noise like LONE's any clearer. The passage was therefore not treated.

**Question:** is the passage at 9.1 to 11.2 s of [[lone|LONE]] speech, once the overload is partly undone?

- **Date:** December 26, 2026. **Status:** run once with fixed settings. The criteria were written first.
- **Inputs:** LONE's WebM file; ZUFCHO's handshake, right side, 2.81 to 3.79 s; two undamaged LibriVox passages of 16 s kept in the project.
- **Method:** the added tone, the gain and the limit are known, so a program looks for the sound of least power, with high pitches counted as more costly, that gives LONE's wave after the same steps. Samples under the limit fix a value, and samples at the limit only a minimum. The settings were chosen on the opening handshake alone, from 75 tried.
- **Run:** in `analysis/lone-declip/`: `gate.py FOLDER`, `planted.py FOLDER`, `why.py FOLDER`, from the project folder
- **Result, usable samples:** 34% of the samples in LONE's noise lie clearly under the limit. In an imitation, only 68% of such samples had truly been under it.
- **Result, handshake:** the likeness of the closing handshake to ZUFCHO's rises from 0.892 to 0.974 (0.95 required). With a wrong tone of 1,194 or 1,394 Hz it reaches 0.902 at most.
- **Failed check, speech:** ten stretches of 2.1 s of recorded speech were laid in imitated noise, overloaded and compressed. None gained the 4 decibels required of eight, and all lost between 0.0 and 1.4.
- **Failed check, noise:** all ten bursts of plain noise passed the test for the buzz of a voice, before the treatment and after it. One was allowed.
- **Added afterward:** on six other stretches, with the true average spectrum given and no errors from compression, the gain was 2.9 decibels on average. With compression, it was a loss of 2.7.
- **Could not see:** what another method, for example one trained on speech, would recover. The stretches came from two recordings and were not whole sentences. The imitation is milder than LONE, whose wave heights spread by 0.38 of the limit, against 0.27.
- **Raw results:** `CHECKS.txt`, `gate.txt`, `planted.txt` and `why.txt` in `analysis/lone-declip/`

## Text played as sound

### Can the letters of CLEAN's right channel be read without the sense of the words?
Yes. All characters of "stabilitory", "hold", "testing" and "no_results" round to the right number.

**Question:** four characters of [[clean|CLEAN]] had been read from the rest of their word. Does a measured pulse settle them?

- **Date:** December 25, 2026. **Status:** run on three copies.
- **Inputs:** CLEAN 0 and 1 (WebM), CLEAN 0 (MP4).
- **Method:** as in [[test-log-files#what-do-the-unclear-lines-of-cleans-list-say|the reading of the left channel]].
- **Run:** `right7.py` in `analysis/mnat-round7/`
- **Result:** h of "hold" 103.90 to 104.06 (g is 103); n of "no_results" 109.66 three times (m is 109).
- **Control:** 97.0 to 99.7% of known characters rounded right, mean error 0.19 to 0.23.
- **Criterion not met:** the misfit on the plain loop is 0.65 to 0.76; 0.5 was asked. The n passes the limit of 0.35 by 0.01.
- **Loop at the end:** three characters at 250 a second stay undecided. GAP misses by 3.5, AGP by 2.7 to 2.9.
- **Correction, December 25, 2026:** the MP4 of CLEAN 0 used here had been made by this project from the WebM and is no further copy. YouTube's own MP4 [[test-log-sound#is-the-last-letter-of-cleans-opening-word-a-t-and-which-digits-stand-beside-hours|gives the same letters]]. There the misfit on the plain loop is 0.40, so that the criterion of 0.5 is met. The share of known characters read right is 96 to 98% in passages of 7 and 10 characters, 94 to 95% in passages of 13 and 91 to 92% in passages of 26; the criterion of 95% is met for 7 and 10, in one of two videos for 13, and not for 26.
- **Raw results:** `right7.txt` and `gap7.txt` in the same folder

### Do EL, RIA, LEE, NIL, CAB or MUL hold a sound that was never tested?
No. 19,463 clips hold 55 different soundtracks, and all were already in the lists of the older searches.

**Question:** does a clip of these series, or of [[april-10|April 10]], carry a sound of its own?

- **Date:** December 25, 2026. **Status:** run once; exact comparison.
- **Inputs:** the clips held: April 10, 932, EL 1,394, RIA 214, LEE 7,653, NIL 4,282, CAB 1,009, MUL 3,979.
- **Method:** a checksum of the coded sound of every clip.
- **Run:** `python3 analysis/second-sound/twitter_sounds.py FOLDER`
- **Result:** April 10, EL, RIA, LEE and NIL use the same 36 sounds, bit for bit. CAB and MUL use the same 19.
- **Controls:** none are needed, because equal checksums mean equal sound.
- **Could not see:** clips that are not held.
- **Raw results:** `analysis/second-sound/twitter_sounds.txt`

### Do the soundtracks of SECOND and STRAND hold text, the handshake or a file?
None was found. Two of the seven soundtracks are music-like sequences at 124 beats a minute, and STRAND 1 very likely repeats the end of STRAND 0.

**Question:** do the seven soundtracks held of [[second|SECOND]] and [[strand|STRAND]] contain text, a known recording or a computer file, and do they belong together?

- **Date:** December 25, 2026. **Status:** run once. That STRAND 0 and 1 overlap is very likely, because one criterion was not met. Whether they hold other known soundtracks at a changed tempo or pitch is undecided.
- **Inputs:** SECOND 737, 2054, 2055, 2057 and 2106; STRAND 0 and 1. No other soundtrack of the two series is held.
- **Method:** held levels; bursts and their distances; steady rates; the [[handshake|handshake]] and 33 spoken characters from 1/4 to 45 times their length; every soundtrack of 13 seconds or more at free tempo and pitch; the wave of each on the others.
- **Run:** `sh analysis/second-sound/run.sh PYTHON WORK`. The file was written afterward and has not been run from start to finish.
- **Result, text:** at most one held level; DUAL 5 has 20. The bursts of 2054 (43) and 2057 (53) start on multiples of 0.1210 seconds.
- **Result, recordings:** the handshake reaches 0.42 at most. The voice is never 0.10 above its score backward.
- **Result, clock:** no rate that points to a file. The lines in 737, 2054 and STRAND 1 belong to tones.
- **Result, order:** STRAND 1 starts 36.996 seconds into STRAND 0. Seven pieces of the wave agree at 0.80 to 0.91, all at one distance. The search at free tempo gives the same place, 37.0 seconds.
- **Controls:** 32 of 32 planted sounds were found at 0.80 or more. None of 1,000 random lists of bursts fits a grid as well.
- **Rival:** an on-off code in the bursts, but their lengths do not form two groups. For STRAND, equal steady tones; these would not give one distance in seven pieces, and backward they do not.
- **Failed:** the search through all soundtracks found 6 of 12 planted pieces, where 9 had been asked. The wave played backward reached 0.69, where the limit was 0.5. Four of eight ordinary sounds pass the test for a clock, so only the absence of lines counts.
- **Corrected:** the [[coverage]] table said that the seven had been left out of the older searches. They were in them, under their YouTube names (`names.tsv`).
- **Could not see:** the other 5,807 and 196 soundtracks, which are not held; a quiet sound under the overload; a known recording with only its tempo or only its pitch changed.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/second-sound/`

### Do the letters of the poem sit on whole bytes without any known word?
Yes, in the combined reading.

**Question:** the scale that turns a click of [[poem|the poem]] into a byte comes from the alphabet page. Is it right by a measure that knows no letter?

- **Date:** December 25, 2026. **Status:** run once. The measure is mnat's.
- **Inputs:** 558 letters from three copies. The signs around the poem were not used.
- **Run:** `coherence.py` in `analysis/mnat-round5/`
- **Result:** the mean of cos(2π × value) is 0.417. It is highest at scale 1.0000 and shift 0.000, among 161 scales and 41 shifts.
- **Control:** random fractions stay under 0.107 in 99 of 100 searches.
- **By copy:** FOND 0.42, FEND 12 0.20, MAX TEND 0.06, which is no better than luck.
- **Also tried:** mnat's program holds a check sum of its text of the poem. None of 134,305 near variants of this project's text has it (`poem_sum.py`).

### Why is DUAL's sentence heard as a loud noise?
Very likely because it was slowed by laying short pieces, about one every 23.4 milliseconds.

**Question:** the sentence in [[dual#the-machine-noise|DUAL's loud noise]] moves too slowly to be heard. What makes the audible sound?

- **Date:** December 25, 2026. **Status:** run once on DUAL 5; the two periods and the grid of lines were found again with a second program.
- **Inputs:** the soundtrack of DUAL 5, from its MP4 copy.
- **Method:** the noise was divided by pitch, and the time after which each part returns was measured. The sentence was then slowed by calculation in pieces and compared with the noise from 10 to 130 Hz. The mark, 0.90, was written before the comparison.
- **Run:** `dual_two.py`, `dual_pieces.py` and `coordinator_check.py` in `analysis/text-levels/`, each with the video
- **Result, periods:** below 8.4 Hz the noise returns after 1190.55 milliseconds, from 17.6 to 1,000 Hz after 1193.4 to 1193.8. Fifty-one pieces last 1193.6.
- **Result, pieces:** the agreement is 0.984. The best of 300 other orders of the characters gives 0.638, and the sentence without pieces 0.005. With nothing fitted anew, 20 seconds earlier and later, it is 0.977.
- **Second check:** the periods are 1190.47 and 1193.56 milliseconds. Of the power from 17.6 to 1,000 Hz, 92% lies on the lines that such pieces would cause: whole multiples of one spacing, plus or minus whole multiples of the sentence's 0.84 Hz. The middle value for 1,501 other spacings is 3%.
- **Limit of the second check:** spacings 0.84 Hz apart, such as 41.89, 42.73 and 43.57 Hz, give nearly the same lines. It shows that there are pieces, but the length of 23.4 milliseconds rests on the first program.
- **Other copy, December 26, 2026:** the WebM copies of DUAL 0 and DUAL 5 give an agreement of 0.981, and 0.634 for the best other order.
- **Original speed:** 5 to 7 times higher, about 90 to 125 characters a second. All speeds in this range give 0.978 or more.
- **Could not see:** which program was used. Above 130 Hz the calculated wave does not agree (−0.05 to 0.21), although the lines there stand on the same grid.
- **Raw results:** `dual_two.txt`, `dual_pieces.txt`, `coordinator_check.txt` and `CHECKS.txt`

### Do the soundtracks hold short texts or single words?
No new short text was found. The search read the known words of [[clean|CLEAN]] without being told where they are, but it missed [[dual|DUAL]]'s sentence. It covers mainly texts that stand in a quiet place, and only soundtracks with a copy in the AAC format.

**Question:** does a soundtrack hold a text of 15 to 200 characters, or one long word without spaces, played as sound? Each character would be the height of the wave at one moment. [[test-log-sound#is-there-more-written-text-under-or-inside-the-soundtracks|An earlier search]] could not see texts that short.

- **Date:** December 25, 2026. **Status:** run once in two passes, with the same marks. The plan was written first; later changes are dated in `CHECKS.txt`.
- **Inputs:** 387 soundtracks: the long sounds of all channels, one of each distinct sound of the Twitter series, and 91 clips of the first channel that are not spoken letters. The first pass used 246 MP4 copies, one MKV, 130 WebM and 10 in the Opus format. The second pass used YouTube's MP4, from the packed archive of 2023, for 125 of the 140 others. 16 soundtracks are silent or nearly so. Of sounds over 2.5 hours, the first and last five minutes, 30 other places and up to 25 pauses were searched.
- **Method:** left, right and left minus right, in stretches of 16 seconds, at every rate from 15 to 12,000 characters a second. Rate, starting point, volume and the smoothing by the sound program are solved together with the characters.
- **Criteria:** a text must pass two. Its heights must lie near whole numbers, as character numbers do: 1 in 1,000 lists of random heights passes. Its letters must follow each other as in English, better than in any sound without text that passes the first mark.
- **Run:** `survey.py`, once with `inputs.tsv` and once with `INPUTS=analysis/short-text/inputs_mp4.tsv`; then `table.py`, `known.py`, `port_test.py` and `again.py`, all in `analysis/short-text/`
- **Result:** 3,125 readings in CLEAN 0, 1 and 2 pass, all in the right channel at 300 characters a second. They read "..hold...stabilitory...hold...", as [[clean|already known]]. Five other single readings pass, all close to a mark, and none is accepted as a text.
- **The five others:** two are in [[port|PORT]]. PORT plays the same passage six times, and the other playings give other letters: at most 40% agree, where 80% was asked beforehand. The others are in [[locus|LOCUS]] 6 and 12 and [[golden|GOLDEN]], which are known computer files. They are unconfirmed. Chance is enough to explain five: 17,522 readings had passed the letter mark, and 1 random list in 1,000 passes the other.
- **Control, sounds without text:** none of 185 (speech, hum, music, computer files) gave a passing reading.
- **Control, planted texts:** known texts were put into quiet stretches by this project and compressed as AAC, five for each length and rate from 50 to 12,000 characters a second. Found and read, with smoothed steps: 23 of 35 with 15 characters, 31 of 35 with 30, 20 of 35 with 60, 24 of 35 with 100 and 29 of 35 with 200. With hard steps, 39 of 40 texts of 30 to 200 characters were read at 50 and 100 a second, and 2 of 80 at 1,000 or more.
- **Failed checks:** the first rule for the marks rejected all 420 planted texts. It was replaced before any soundtrack was searched, and the new rule was tested on new sounds. DUAL's sentence, CLEAN's left channel, the poem in [[fend|FEND]], [[fond|FOND]] and MAX TEND, [[cullet|CULLET]]'s numbers, [[holdout|HOLDOUT]] and [[quot|QUOT]] were missed. A test meant to settle the three readings in computer files failed on CLEAN itself, with 5 of 8 where 6 were asked, and decides nothing.
- **Correction during the work:** the plan asked for the AAC copy wherever one is held. The first pass overlooked 125 of them, and in WebM copies it could not confirm even CLEAN. The second pass repaired this.
- **Could not see:** most texts beside an unrelated sound in the other channel, or under a louder sound; texts in the 15 soundtracks held only as WebM or Opus, among them [[lock|LOCK]], [[root|ROOT]], [[diff|DIFF]] and three videos of [[moth|MOTH]]; hard steps at more than about 300 characters a second; words of up to 7 characters repeated without a break; tables and digits; text that runs down a page; the unsearched parts of sounds over 2.5 hours.
- **Raw results:** `CHECKS.txt`, `controls.txt`, `reach.txt`, `known.txt`, `port_test.txt`, `again.txt`, `survey.tsv` and `survey_mp4.tsv` in `analysis/short-text/`. The readings from computer files are not kept.

### Can whole differences between characters reveal a text without its offset?
The test failed on known cases, so it was not run on all soundtracks. It found none of 6 known texts and 33 of 60 planted ones, and gave a false alarm on a hum. Whether another soundtrack holds a text whose offset was removed remains open.

**Question:** the text in [[quot|QUOT]] lost its [[dc-offset|DC offset]] when the video was saved, so searches that expect the wave below the middle miss it. The differences between characters stay whole numbers without an offset. Can they reveal such a text when neither the volume nor the language is known?

- **Date:** December 26, 2026. **Status:** run once, and stopped after the known cases. The criteria were written first. The program was changed twice on separate development sounds, before the limit was fixed; both changes are dated in `CHECKS.txt`.
- **Inputs:** known texts in QUOT, [[fend|FEND]] 12, [[fond|FOND]] 0, [[max-tend|MAX TEND]], [[clean|CLEAN]] 1 and [[dual|DUAL]] 0, and [[cullet|CULLET]] as an extra case. Made by this project: 60 texts of 60 seconds without an offset, 10 program files played slowly, and 26 of 100 planned ordinary sounds (speech, music, hums and noise, slowed and limited to low pitches).
- **Method:** the filter of the Opus encoder is undone. At every whole rate from 40 to 1,000 characters a second that suits the highest pitch, neighboring heights are added and subtracted with whole-number weights, which cancels the offset and most of the smear between characters. A finer list of rates from 15 to 40 covers held letters. Half of the blocks choose the rate, the starting point and the size of a step. The other half gives the score: how close the sums lie to whole steps, each different group of characters counted once. Chance gives about 0.
- **Criteria:** a hit needs 5.0. The highest of 30 ordinary development sounds was 3.79. To pass, the test had to find 5 of the 6 known texts and 40 of 60 planted ones at the right rate, with no hit in 100 ordinary sounds.
- **Run:** `known.py OUT.tsv`, `gate.py gate text 0 60 OUT.tsv FOLDER`, the same with `file 0 10` and `plain 0 100`, `why.py OUT.tsv` and `coder_error.py FOLDER`, in `analysis/no-zero-line/`. About 30 seconds for each made sound.
- **Result, known texts:** none found. The highest scores are 0.04 in QUOT, 0.77 in FEND 12, 1.86 in FOND 0, 1.02 in MAX TEND, 1.69 in CLEAN 1, 0.31 in DUAL 0 and 1.13 in CULLET.
- **Result, planted texts:** 33 of 60. With smoothed steps 20 of 24 were found in AAC and 10 of 24 in Opus; with hard steps 3 of 12. Of the 15 texts that repeat one phrase, as QUOT does, 2 were found.
- **Control, ordinary sounds:** one hit in 26, a hum with a score of 6.82. The other 74 were not run, because one hit already fails the criterion.
- **Control, computer files:** 4 of 10 pass at the right rate. A hit would therefore not show that a sound is text.
- **Failed checks:** all three criteria.
- **Added afterward:** `why.py` supplies the true rate of the texts with 100 or 300 characters a second. The best scores are then 0.30 in QUOT, 2.15 in FEND 12, 2.64 in FOND 0, 1.73 in MAX TEND and 1.21 in CLEAN 1. The search for the rate is therefore not the only cause. `coder_error.py` measures how far the compression shifts the sums. In the four development texts of sentences and words saved as Opus it is 0.2 to 0.6 of a step, and three of the four were missed. In the four saved as AAC it is 0.04 to 0.15, and all were found. One list with 0.2 to 0.7 was found nevertheless, so this is only a likely part of the explanation. The error in the known cases was not measured. QUOT also has only 13 different heights, each with a fraction from a character that is not heard.
- **Could not see:** nothing follows for the other soundtracks, because none was searched. The method also leaves out smoothed text at rates that are not whole numbers, rates above 1,000, and text under another sound.
- **Raw results:** `CHECKS.txt`, `known.tsv`, `gate.tsv`, `why.tsv`, `coder_error.txt`, `dev.tsv`, `dev-first-version.tsv` and `dev-second-version.tsv` in the same folder

### Do other soundtracks spell a word in regular pulses, as CRIMP does?
None was found besides CRIMP's own word. The rule for reading failed its control and CRIMP did not meet one criterion by two points. The search for such pulses itself finds 56 of 60 made texts.

**Question:** [[crimp|CRIMP]] spells LIST in regular pulses: each pulse is a line of text with one character, and the two signs that end the line set the loudness. mnat's program for CRIMP (`crimp.rs`) reads this without any other assumption. Does another soundtrack hold such pulses?

- **Date:** December 25, 2026. **Status:** run once. The criteria were written first. The count of listed texts was added after the control had failed.
- **Inputs:** 205 sound files, one for each distinct soundtrack that is not only the usual voice, both sides separately. After the first hour, every third stretch of four seconds.
- **Method:** pulses of equal spacing with flat tops and flat pauses were listed. The pause was taken as the mean of 13 and 10, the numbers of the two line ends, and silence as 128. The heights then follow as numbers of characters. A text needs 90% of its pulses within 0.35 of a letter, a digit or a space.
- **Run:** `scan18.py`, `read18.py` and `pulse_more.py` in `analysis/mnat-round18/`
- **Result:** 11 sides of 10 soundtracks have such pulses: JALVINSACH, BROTHER 9 and 30, CRIMP (both), FOLD, GEN, LOCK, SLIM 0 and 1, and CULLET. In FOLD, GEN and one direction of others the pause gives no usable scale. Of the rest, only CRIMP's right side and CULLET (71%) have more than 2% of their pulses on characters. CULLET's sound is a known list of numbers, whose digits run together here.
- **Result, SLIM:** its pulses, one every 14.05 milliseconds, are the known tone of 71.25 Hz on the [[slim-sound|right side]].
- **Control, CRIMP:** 795 pulses, 60.00 milliseconds apart, give L, I, S and T in turn. 88% lie on characters, where 90% was asked.
- **Failed checks:** of 60 texts made by this project, 22 were read, where 48 were asked. Of the same 60, 56 were listed as regular pulses, and 54 of these have at least 80% of their averaged heights on characters. The rule for reading was therefore too strict.
- **Could not see:** pulses under 2 milliseconds, uneven pulses, pulses under a louder sound, and texts with several characters to a line.
- **Raw results:** `CHECKS.txt`, `read18.txt` and `pulse_more.txt` in the same folder

### Do other soundtracks hold held letters or short looped words?
None was found. DUAL's letters and CLEAN's main loop were read again without supplying a word.

**Question:** [[dual#sound|DUAL]] holds letters as steady levels and repeats a sentence as a loop, [[clean|CLEAN]] opens with a looped word, and [[crimp|CRIMP]] spells LIST in pulses. Does any other soundtrack do the same?

- **Date:** December 25, 2026. **Status:** run once, step by step. The criteria were written first; dated changes are in `CHECKS.txt`.
- **Inputs:** 387 soundtracks, 230 hours, each channel by itself.
- **Method:** three searches. (a) Levels that stand still for 8 milliseconds or more are laid on whole character numbers. (b) Repeating stretches of 0.8 milliseconds to 5.6 seconds are averaged; the overtones give the number of characters, and the values are laid on whole numbers. (c) Stretches wholly on one side of zero are listed, as plain text must be. In (a) and (b) random values go through the same fit.
- **Run:** `scan.py`, `levels.py`, `loops.py`, `cut.py`, `oneside.py`, `edges.py` and `named.py` in `analysis/text-levels/`
- **Result:** in 22,749 tests of held levels, no group of five or more different levels outside DUAL passes 1 in 10,000. Of 4,079 repeating stretches, only CLEAN's main loop and CULLET's lines give text.
- **Known cases:** DUAL's letters are read in the WebM copy. CLEAN 1 gives "ilitory...hold...stab" at a volume of 1.0026. GREET and DUAL's fast sentence are found as loops but not read. CRIMP appears only in a list for inspection by eye.
- **Controls:** all 108 planted loops of 12 characters are found, the number of characters is named in 84, and the text is read in 8.
- **Failed checks:** by the rule set beforehand, the search for loops counts as failed for reading, because two known loops were not read. The first version of the search for levels missed CRIMP.
- **False alarms:** evenly rising waves in ⊕BROTHER 1 and 13 fit any number of characters.
- **Could not see:** smooth loops under about 1,000 characters a second, except long and clean ones; words under 8 characters, for which several readings always fit; slow levels after a high-pass filter; text under louder sound; and text that does not repeat and has lost its offset, as in [[quot|QUOT]]. Of the Twitter series only samples were searched. The search undid one stage of a filter at 3 Hz. The encoder Opus of 2015 used two stages at 1.91 Hz, as mnat found, so the few Opus soundtracks, among them LOCK, ROOT and DIFF, were searched less well than the others.
- **Raw results:** `CHECKS.txt`, `levels.tsv`, `loops.tsv`, `cut.tsv`, `edges.tsv`, `oneside_sum.txt`, `named.txt`, `plant_levels.tsv` and `plant_loops.tsv` in the same folder

### Are the symbols on the poem's page in the cipher of the Google+ post?
Yes. The whole poem page was moved three places up in the table of signs, and 674 of its 675 symbols are then signs of Windows-1252, the character set of Western versions of Windows. *Later result, December 25, 2026:* the alphabet page is not moved. On the scale of its own letters silence reads 127.8 to 128.0 on seven alphabet pages (`analysis/poem-page/alphabet_shift.txt`).

**Question:** mnat [reported](https://github.com/MaheshNat/unfavorable-semicircle) that the symbols around [[poem|the poem]] come from the same list, moved in the same way, as those of [[google-plus|the Google+ post]]. Is this so on the page as measured here?

- **Date:** December 25, 2026. **Status:** run once, then checked by the lead with a separate program.
- **Inputs:** `analysis/poem-scatter/table.tsv`, read from three copies on December 24 without this idea; the decoded post and the tweet of March 19, 2016.
- **Method:** every byte is raised by three, because silence, which is 128, reads 125.00, 124.94 and 124.97 on the scale of the letters in the three copies. The symbols are read as UTF-8 and moved back by 0 to 8 places.
- **Run:** `cipher.py`, `cipher2.py` and `coordinator_check.py` in `analysis/mnat-round2/links/`
- **Result:** moved back by three, 674 of 675 are signs of the list (99.9%). This includes 14 cases of } and ~, which the shift turns into symbols. By any other amount it is 86 to 91%.
- **Result, kinds:** the page has 82 kinds. All 43 kinds of the post that belong to the list are among them, and all 15 of the tweet. By chance this would happen with a probability of 7 in 100,000 million and of 1 in 800.
- **Second check:** with the plain distance to the nearest sign, a shift of three and a scale three too low fit 99.4%; every other pair of shift and scale at most 92.4%, and 200 random lists of the same length at most 75.0%.
- **Failed checks:** that the bytes are valid as UTF-8 does not fix the shift, since a scale four or five too low passes as well. A first count without } and ~ gave 97.8%, where 99% was required. The count above also accepts a miss of up to 0.55 in each byte, instead of plain rounding.
- **Still open:** the replacements are not even. No capital letter but one Z occurs among the 477 single ones, 41 signs of the list never occur, and some are used up to 27 times. Their frequencies agree with those in the post and the tweet (rank correlation 0.47, not reached in 10,000 random exchanges).
- **Raw results:** `cipher.txt`, `cipher2.txt`, `cipher-signs.tsv` and `coordinator_check.txt` in the same folder

### Does the loop at the end of CLEAN's right channel hold three or four characters?
Undecided. Three values fit the start of the loop better, and four fit its end.

**Question:** the right channel of [[clean|CLEAN]] ends in a short loop, which may be a word. How many characters does one round hold?

- **Date:** December 25, 2026. **Status:** two forms, the second set after the first had failed. The criteria were written before each.
- **Inputs:** CLEAN 0 (WebM and MP4) and CLEAN 1 (WebM), right channel, 997.58 to 998.00 seconds.
- **Method:** loops of three to six values with a round of 0.012 seconds, through the pulse measured in the left channel. First form: the values fitted at one edge must foretell the other. Second form: 0.06 seconds at each edge, with and without four free values there.
- **Run:** `edge8.py` and `edge8b.py` in `analysis/mnat-round8/`. Both need the pulses written by `analysis/mnat-round7/odd7.py`.
- **Result, first form:** no number of values foretells both edges. The worse misfit is at least 3.8, where 1.5 was allowed.
- **Result, second form, CLEAN 0:** at the start three values fit best (1.33, the next 1.46 times worse), at the end four (1.33, the next 1.43 times worse). A factor of 1.5 was asked.
- **Control, known text:** the text that breaks off after "stabilit" is described with a misfit of 0.53 to 0.67.
- **Control, planted:** 37 and 40 of 40 loops of three and four letters were recognized in the first form, and 27 to 37 of 40 in the second, where 36 were asked.
- **Not done:** no words were compared, because no value is certain enough. [[test-log-sound#can-the-text-of-the-loop-at-the-end-of-cleans-right-channel-be-recovered|A later test]] found why: the edges have the rate of the text before the loop, 300 a second.
- **Correction, December 25, 2026:** the MP4 used here had been made by this project from the WebM. [[test-log-files#were-the-mp4-files-counted-as-second-copies-really-copies|Repeated with YouTube's own MP4]], the test is still undecided: three values fit the start (1.31, the next 1.47 times worse), four the end (1.35, the next 1.46 times worse).
- **Raw results:** `CHECKS.txt`, `edge8.txt` and `edge8b.txt` in the same folder

### Can the text of the loop at the end of CLEAN's right channel be recovered?
No. The loop reached the video as a tone of 83.33 Hz on a constant level, and a filter had removed everything that tells one text from another. Even with its edges modeled, the right text comes first in 35 to 85% of test loops of three to six characters, where 90% was required. GAP, the earlier possible reading, no longer has support.

**Question:** the right channel of [[clean|CLEAN]] ends in a loop of 0.42 seconds that returns every 0.012 seconds. [[test-log-sound#does-the-loop-at-the-end-of-cleans-right-channel-hold-three-or-four-characters|Earlier tests]] could not describe its edges. Which text of one to six characters is it?

::image analysis/clean-loop/edges.png | The two edges of the loop in CLEAN 1. Above: the sound (gray) and a plain tone cut at both ends (green). Below: what each description leaves over. The plain tone needs no letters and leaves less than the best three or four characters

- **Date:** December 25, 2026. **Status:** run once. Criteria written before each step. The first form of steps 1 and 2 had faults, found on known text, and was replaced; later additions are dated in `CHECKS.txt`.
- **Inputs:** CLEAN 0 and 1, right channel, 997.54 to 998.00 seconds, YouTube's MP4 (2023 archive) and WebM (2019 archive).
- **Method:** the pulse of a single character was taken from the left channel. A loop of n characters, at 83.33 × n a second, was sampled at 300 values a second, the rate of the text before it, and then raised to 44,100. Place and length were fitted on half of the rounds and each text was judged on the other half, over all printable characters and the line ends. The search is exact.
- **Run:** `grid.py`, `grid2.py`, `texts.py model`, `cut.py`, `control.py loop`, `control.py control`, `extra.py` and `figure.py` in `analysis/clean-loop/`. They need the pulses written by `analysis/mp4-copies/odd_rar.py`, and `decode.c` compiled.
- **Result, the edges:** what is left after the tone is removed is a ripple of 141.4 to 142.5 Hz at both ends, in all four files. That is the limit of a sound with 300 values a second (143 Hz). Three characters a round would give 119 Hz, four 159 Hz. The loop therefore was already in one sound with the text when that sound was slowed, and lasts 126 of its values.
- **Result, what is left of it:** only pitches under 143 Hz passed, which are the constant (72.0) and the tone (height 8.7). A plain tone cut at both ends, without any characters, misses the MP4 copies by 0.43 and 0.20. The best three characters, A, G, P in turn, miss by 0.86 and 0.73, the best four by 0.57 and 0.46, five by 0.45 and 0.25, six by 0.43 and 0.21. GAP is the reverse order and is not among the twelve best.
- **Result, equal texts:** in CLEAN 1, 17 texts of five characters and at least 60 of six fit about equally well (within 3 in log-likelihood), and in CLEAN 0 three of each. The best are rows of signs such as `9T0aI`, and none is a word.
- **Control, known words** (pieces of "GREET", "stabilitory", "hold", "testing" and "no_results" made into loops, with the noise of the copy): the right text is first in 100, 98, 72, 68, 65 and 35% of 40 loops of one to six characters. **Random texts:** 100, 100, 85, 50, 65 and 52%. The real loop holds neither one nor two characters (misfit 6.3 and 5.9; at most 0.88 for a right text).
- **Control, the plain tone:** in 160 test loops of three and four characters it misses at least 0.95 times as much as the right text. In the real loop it misses 0.28 to 0.75 times as much as the best such text. The loop is therefore very likely not three or four characters made in this way.
- **Failed checks:** the criterion for the number of characters. No number is 1.5 times better than the next. The tone on the grid of the text was to fit twice as well as every older description, and fits 1.1 to 1.4 times as well (`grid2.txt`). Single values of the loop could not be solved, since the same method read only 8 to 28% of known characters.
- **Added after the results:** the plain tone cut at both ends, and a second judgment by the whole loop (right text first in 35 to 82% for three to six characters).
- **Could not see:** which text the loop held. Five, six or more characters, or a piece cut out of a longer loop, leave the same tone. Only a copy of the sound from before it was slowed could show them.
- **Raw results:** `CHECKS.txt`, `grid_first.txt`, `grid2.txt`, `model.txt`, `cut.txt`, `loop.txt`, `control.txt`, `extra.txt`, `loop_first.txt` and `control_first.txt` in the same folder

::evidence analysis/clean-loop/control.py | the search over all texts and its control

### How does CLEAN begin, and what fills DUAL's block?
CLEAN's right channel begins with GREET, 38 times. DUAL's block is one sentence 111 times and its letters held once, with nothing else.

**Question:** are mnat's readings of [[clean|CLEAN]]'s opening and [[dual#sound|DUAL]]'s noise right, and does either sound hold more text?

- **Date:** December 25, 2026. **Status:** Repeated with programs written by this project.
- **Inputs:** CLEAN 0 and DUAL 5 as MP4 (2023 archive); CLEAN 0 and 2 and DUAL 0 as WebM (2019 archive).
- **Method:** CLEAN's timing is taken only from the list 0 to Z that follows the word. DUAL's blur is taken only from the steps between held letters, and the block is then made again from text and compared.
- **Run:** `greet.py`, `edges.py`, `tail_word.py`, `dual_block.py`, `dual_whole.py` and `dual_fast.py` in `analysis/mnat-repo/words/`, each with the name of the video
- **Result, CLEAN:** 71.06, 82.06, 69.10, 69.09 and 84.00, a mean miss of 0.071. The next string of five capitals misses by 0.405.
- **Result, DUAL:** the sentence misses the fast part by 0.64 steps, the best of 2,000 other orders of its letters by 3.29. The whole block of 2,919 characters, made again from text, misses by 0.54.
- **Failed:** the WebM copy of CLEAN leaves S or T open for the last letter. With the timing left free, other strings fit almost as well, so the list is needed. A test of the rate of the short loop at CLEAN's end failed, so its reading GAP is only possible.
- **Raw results:** the `.txt` files in the same folder

### Is the last letter of CLEAN's opening word a T, and which digits stand beside "hours"?
The word is GREET: its last letter measures 83.8 to 84.0, and T is 84. Of the 41 digits in a round beside "hours", 39 are read. Several marks set before the test were missed.

**Question:** the WebM copy of [[clean|CLEAN]] had left the last letter of the opening word open between S and T, and the digits beside "hours" were known to half a step. Does a measured pulse settle them?

- **Date:** December 25, 2026. **Status:** run on all eight videos in both kinds of file. The criteria were written first; later changes are dated in `CHECKS.txt`.
- **Inputs:** CLEAN 0 to 7 as WebM (2019 archive) and as MP4 (2023 archive, made by YouTube in 2016).
- **Copies:** the eight videos hold three soundtracks with the same errors, so there are two separate encodings. On the known characters their errors are independent (correlation −0.05). The MP4 files of this wiki's viewer were made from the WebM files and are no separate copies. [[test-log-sound#can-the-letters-of-cleans-right-channel-be-read-without-the-sense-of-the-words|An older test]] had counted one as such. Repeated on the 2023 file, it gives the same letters (n 110.1 to 110.3, h 104.45).
- **Method:** as in that test, at 500 and 200 characters a second. The five letters are solved together from 38 repeats, each digit in each of four or five repeats. Volume and constant come from known text.
- **Run:** `look.py`, `volume.py`, `word.py`, `list_error.py`, `digits.py` and `right_rar.py` in `analysis/clean-last/`
- **Result, the word:** 71.08, 82.08, 69.09, 69.11 and 84.03 in the MP4 with the volume of the main text; 70.89, 81.89, 68.91, 68.93 and 83.83 with that of the list. The WebM gives 83.84 and 83.96. In all 24 solutions the last letter lies between 83.66 and 84.30.
- **Why the WebM had pointed to S:** the older program had laid the list 0 to Z one line too late there.
- **Result, the digits (MP4):** 4, 4, blank, 5, blank, 6, 684359, 3, 45, 6, 78, 4, 2, blank, 1, 76, 7, 4, 3, 3, 4, 45, 7, 8, 7?, blank; after the words 0, 2, 3, 4, 59?, 23. The open ones measure 53.53 and 50.57. The 7 of "76" is weak: the WebM gives 55.97, an 8. In the WebM 29 of the 39 are confirmed.
- **Result, "hours":** all five words together round to it in both encodings. The u measures 116.62 and does not meet the criterion of 0.35 by 0.03.
- **Control:** the known characters 0 to T are read with an error of 0.17 to 0.23 in the MP4 and 1.04 to 1.09 in the WebM; 0.35 was allowed. Known digits, averaged over five repeats, have an error of 0.25 in the MP4, and 99% of those within 0.35 are right. In the WebM it is 0.36, and 90%.
- **Criteria not met:** over the whole list the error is 1.3 to 1.8, because the last six lines beside the cut to the main text cannot be solved. They were left out after this was seen. With volume and constant free, the list fits one or two lines away as well; with those of the main text its place is clear in the MP4 (0.36, the next 0.60) and less so in the WebM (0.94 and 1.01).
- **Raw results:** `word.txt`, `list_error.txt`, `digits.txt` and `right_rar.txt` in the same folder

### Is the second word in CLEAN "gold" or "hold"?
"Hold". This test made it very likely, and [[test-log-sound#can-the-letters-of-cleans-right-channel-be-read-without-the-sense-of-the-words|a later one]], with a measured pulse, settled it. This project had read "gold" on December 23, 2026. mnat [read "hold"](https://github.com/MaheshNat/unfavorable-semicircle) on December 24.

**Question:** g and h have the numbers 103 and 104. Which of them stands in the loop of [[clean#the-text-in-the-right-channel|CLEAN's right channel]]?

- **Date:** December 25, 2026. **Status:** Run on two copies of CLEAN 0.
- **Inputs:** CLEAN 0 as MP4 (2023 archive) and as WebM (2019 archive).
- **Method:** a round of 21 characters has ten overtones and a mean. The tenth, at 142.9 Hz, was weakened by an unknown amount when the sound was made, so it is left out. The mean and the other nine are compared with "stabilitory...?old...", for each letter from a to z in the open place.
- **Run:** `python3 -B analysis/mnat-repo/hold_gold.py CLEAN_0.mp4 CLEAN_0.webm`
- **Result:** in the MP4 "hold" is best in all 8 places tried (miss 0.226, "gold" 0.357). The WebM is noisier by a factor of four and does not decide (0.267 and 0.252).
- **Why the first reading was wrong:** the weakened overtone was restored from the periods alone, and g came out at 103.3. An error of that size was visible in other letters (r 113.47 for 114), so the difference between g and h was not secure.
- **Further reason:** "hold" suits "testing" and "no_results", which resemble messages of a program.
- **Raw results:** `analysis/mnat-repo/hold_gold.txt`

### Does DUAL's sound spell a sentence?
Yes: "THERE IS ALWAYS MORE". The quiet parts of the soundtrack hold 17 steady levels, and each is the number of a letter.

**Question:** mnat [published](https://github.com/MaheshNat/unfavorable-semicircle) on December 24, 2026, that the stepped quiet parts of [[dual#sound|DUAL]]'s sound are text. Does separate code read the same?

- **Date:** December 25, 2026. **Status:** Repeated. mnat's program was run on this project's copy, and a program written by this project read the levels without it.
- **Inputs:** DUAL 5 as MP4 (2023 archive); DUAL 2, 5 and 9 as WebM (2019 archive).
- **Method:** the sound is smoothed over 0.05 seconds. Flat pieces of 0.6 seconds or more are taken as levels. If they are characters stored as 8-bit sound, all levels are whole multiples of one unit, counted from 128, the value of silence. The unit is searched from 0.0022 to 0.0031 without a word.
- **Run:** `python3 -B analysis/mnat-repo/own_check.py CLEAN_0.mp4 DUAL_5.mp4` and `python3 -B analysis/mnat-repo/dual_levels.py DUAL_5.mp4 OUT.png`
- **Result:** the 17 levels stand at 84.0, 72.1, 68.9, 82.1, 68.9, 73.1, 83.0, 65.0, 76.0, 87.0, 65.0, 89.0, 82.9, 77.0, 78.9, 82.0 and 69.0, which is THEREISALWAYSMORE. The sentence is heard 22 times, 20 of them whole and two broken in two by inserted noise; eight shorter pieces follow the same text. (The 425 levels are 25 × 17 by chance; this entry first said "all 25 rounds".) The mean miss is 0.044 over 425 levels, where random levels miss by 0.25.
- **Rivals:** the unit and the letters depend on silence being 128. With 129 every letter moves by one, to UIFSFJTBMXBZTNPSF. No other value gives only capitals. In the WebM copies, a straight line fitted to the sentence places silence at 127.6.
- **mnat's controls:** none of 10,000 random lists of levels lies as near to whole numbers.
- **Failed:** in the WebM copy the free search chose a wrong unit (0.0022), so that copy confirms the sentence but does not give it by itself.
- **Not checked here:** mnat's further statement that the loud machine noise is the same sentence with its spaces, played much faster. mnat's program gives a fit of 0.9997, and 0.9996 for the best exchange of two letters.
- **Raw results:** `own_check.txt` and `dual_levels.txt` in `analysis/mnat-repo/`, and `analysis/dual-page/sound.txt`

### Is there more written text under or inside the soundtracks?
None was found. A long English text with spaces between its words would very likely have been noticed in most soundtracks. Short texts, and texts under loud sound, could have been missed.

**Question:** do other soundtracks hold text played as sound, as [[text-in-sound|seven known ones]] do, at any loudness or in the difference between left and right?

- **Date:** December 24, 2026. **Status:** run once. The criterion was written before the search; dated changes are in `CHECKS.txt`.
- **Inputs:** 581 soundtracks, 561 of them with sound; 75,980 short clips of the first channel; 2,000 of 22,736 clips from Twitter, drawn at random.
- **Method:** left, right, their sum and their difference were read as characters at every rate from 5 to 1,000 a second, in samples up to 4,000 a second, and at 27 common rates up to 48,000. Readings were scored by the order of letters in English, against the same readings backward. A second search looked for a flat, low band that ends suddenly, as in [[fend|FEND]].
- **Run:** `bash analysis/quiet-text/run.sh`. The steps were run one by one; the file as a whole was not.
- **Result:** 19 readings passed the criterion, and none is text. Sixteen are in [[gen|GEN]], where a repeating wave of changing pitch imitates words such as "Vime Vime Sine". Two are one passage of [[dual|DUAL]], which reads equally well at other rates. One is a row of digits and slashes in BRILL 50079.
- **Second check:** `coordinator_check.py`, separate code, finds that GEN's wave repeats at 1,913 seconds every 14.2 milliseconds, with a likeness of 0.97. That is about five letters at the rate of the reading.
- **Control:** a book's text of 28 seconds was planted by this project in 140 variants. It was read in 96, of which only 68 passed the criterion. Of 20 planted texts of 200 characters 10 were read, of 100 characters 4, and of 30 none.
- **Failed check:** the words in the right channel of [[clean|CLEAN]], which are joined by dots and not by spaces, were missed. FEND, FOND and MAX TEND were not read, as foretold, but the second search lists them.
- **Added afterward:** the tests that rule out GEN and DUAL, after their scores had been seen.
- **Could not see:** most texts under 200 characters, text under sound as loud and full as [[love|LOVE]]'s, words without spaces, and text that runs down a page and not along the rows. Low bands with a sudden end in five ⊕BROTHER soundtracks (about 361 Hz) and in [[relock|RELOCK]] (about 1,199 Hz) were not tested for a clock here. [[test-log-soundtracks#is-the-low-band-of-brothers-sound-a-row-of-stored-values|A later test]] explains both: a filter in ⊕BROTHER, and the known rate and cuts in RELOCK. [[test-log-sound#do-the-soundtracks-hold-short-texts-or-single-words|A later search]] looked for short texts and words without spaces, and found no new one.
- **Raw results:** `CHECKS.txt`, `coordinator_check.txt` and the folder `results/` in `analysis/quiet-text/`

### Does mnat's recipe read the poem as well as this project's program?
The recipe that mnat posted with the poem was carried out on the copy that it names. It gives 220 of 570 characters, where this project's program gives 528 on the same copy and 565 on three copies. The published texts themselves are about equally exact.

**Question:** is the method "FEND 5 using FEND 10 as a 25-step click-height ruler (100 Hz, stride 235, offset 234, +3 shift)" better than, worse than or equal to `read_poem.py`, the program described in [[poem-extraction]]?

- **Date:** December 24, 2026. **Status:** run once. The scoring program was run twice with the same output.
- **Inputs:** FEND 5, FEND 10, FEND 12, FOND 0's right channel and MAX TEND. No program by mnat had been published.
- **Method:** the unclear parts of the recipe were listed before scoring, and all 1,344 combinations were run. The removal of the smear, the refined scale and the average of three copies were then added in all eight combinations. The poem's words served for scoring only.
- **Run:** `measure.py`, `recipe_heights.py` and `score.py` in `analysis/poem-mnat/`, in this order, each with a folder for temporary files
- **Result:** the plain recipe gives 220 of the 570 letters and punctuation marks, and the best combination 238. With the smear removed it gives 461, with the refined scale as well 528, and with three copies as well 565. mnat's published text has 565.
- **What it means:** the recipe as posted does not account for the published text. Either it leaves out steps, or the text was corrected afterward. The test cannot decide between the two.
- **Symbols:** mnat's ₯, Ā and ì agree with the bytes measured in three copies, if 3.1 to 3.5 is added to each. With 3 added, 99.6% of the later bytes of all 675 symbols lie in the range that UTF-8 allows, against 85.1% without. This check was added after the bytes had been seen.
- **Second check:** `coordinator_check.py`, separate code, gives 220 for the plain recipe as well. With the smear removed it gives 266, not 461: its values lie about half a step too high, on the border of rounding. The scatter does not depend on that. The middle half of the errors spans 2.06 steps before the removal and 0.73 after it. With the constant offset taken out, 247 letters are right before and 368 after. The second check thus confirms the effect of the smear, but not the exact count of 461, which depends on the scale. It finds the letters by means of the known text; with the poem's letters in shuffled order it gives 69 to 86. Its first way of removing the smear, a division of the spectra, failed.
- **Corrected during the test:** the first version of the ruler made every letter about 3 too high. The corrected ruler was added after the first scores. Both are in the table.
- **Could not see:** which steps mnat used, and whether the recipe has a meaning that was not listed.
- **Raw results:** `score.txt`, `readings.tsv` and `CHECKS.txt` in `analysis/poem-mnat/`

### Do the separate finds share words more often than chance?
The poem, the titles, the sentence in HARVEST and the short finds have hardly a word in common. The samples are too short to show whether that means anything, so the question stays open.

**Question:** do the texts found on the accepted accounts share more words than unrelated texts do?

- **Date:** December 24, 2026. **Status:** run twice with the same program and the same result. Not decided. No second program has checked it.
- **Inputs:** the poem as in HOLDOUT, 139 words; the word titles and two channel names, 61 word stems; HARVEST's sentence, 13; the short finds and Google+ words, 16; the account's own words in the tweets of June 2022, 44. The third channel, text in computer files, and words that only repeat a title were left out. CREM reads the poem and is no separate source. For comparison, the books in `analysis/poem-style/books.txt`.
- **Method:** the criteria were written first, though the author of the plan had read the texts and noticed "generation" and "gold". The score is the number of word stems that two lists share, function words left out. The poem was compared with 160 passages of 139 words from 20 books of verse. The other lists were compared with 10,000 draws of words of equal frequency. The mark for each of three tests was p below 0.0167.
- **Run:** in `analysis/words-page`, `POEM_BOOKS=BOOKS python3 -B overlap.py`
- **Result, poem with titles, sentence and short finds:** 2 of 90 stems, "generation" and "new" (from Newing). 36% of the passages share as many or more; 5 were needed.
- **Result, titles, sentence and short finds with each other:** none shared. Chance gives 0.23 on average; 3 were needed.
- **Result, poem with the tweets of 2022:** 2 of 44 stems, "answer" and "work". 21% of the passages share as many or more; 5 were needed.
- **Control, known answer:** the tweets share 29 stems with ANSWERS, by the same account, and at most 18 with 21 pieces of the community's wiki.
- **Failed check:** power. Verse and prose by one writer passed in 3% of 1,152 trials with a list of 90 stems, and in 1% with 44, where 50% was required. By the rule set beforehand the first and third tests cannot decide, and no other measure was tried.
- **Not run as planned:** the plant for the second test. Its limit of 3 shared words follows from the draws.
- **Could not see:** likeness of meaning or style. The verse is of about 1840 to 1926. The earlier count of 22 of 62 stems shared by the poem and ANSWERS is not new evidence and was not used.
- **Raw results:** `CHECKS.txt` and `overlap.txt` in `analysis/words-page/`

### What kind of text is the poem?
The poem was compared with human verse and with texts from five kinds of generator. At 133 words the two groups overlap, so it cannot be decided whether a person or a program composed it. It is not assembled from the 43 books searched, and no rhyme, syllable scheme or acrostic was found.

**Question:** was [[poem|the poem]] written by a person, assembled from known texts or generated, and does its wording link it to [[answers|ANSWERS]]?

- **Date:** December 24, 2026. **Status:** run once; everything but the training of the networks was repeated with the same result. The main procedure did not meet its criterion.
- **Inputs:** the poem as in FEND, FOND and MAX TEND, and HOLDOUT's longer version. 37 books of Project Gutenberg (`books.txt`) and six held here. The text of ANSWERS, and the community's wiki.
- **Method:** the criteria were written first. Runs of 3 to 5 words were looked up in all books. Sixteen measures were taken on texts of 133 words: metrical, free and amateur verse, word chains of order 1 to 3 (each word chosen from what follows the last one, two or three words in human verse), a letter network of 2015's default size, and a template. Two classifiers were trained on 60 texts a class and tested on 20 unseen ones. Eight writers of verse and prose gave the error rate for authorship. Eighteen forms were tested against 10,000 shuffles.
- **Run:** `sh analysis/poem-style/run.sh PYTHON BOOKS WORK`, about 50 minutes on one core.
- **Result, known texts:** 101 of 131 runs of three words, 125 of 130 of four and all 129 of five occur in no book. Human verse gives the same shares.
- **Result, generated:** not decided. The probability of "generated" is 0.15, or 0.86 if only measures without vocabulary are used. A word chain of order 1 and a template with six patterns do not fit. A chain of order 3 does.
- **Result, errors:** "tommorow", "the the" and "a answer" fit a person typing. None of 640 comparison texts has all three.
- **Result, ANSWERS:** 22 of 62 word stems are shared. This does not pass the mark (p 0.031 and 0.045, mark 0.025). The poem is closer to the community's wiki, written by others, than to ANSWERS.
- **Result, structure:** none. The only form that passes, line ends that are not random, is passed by nearly all human verse too.
- **Controls:** cut-ups of the books searched were all recognized; cut-ups of other books were not. A rhymed poem and a planted acrostic were found.
- **Failed checks:** the procedure puts 22% of human texts wrong, where 10% was allowed. The author test errs in 40 to 43% of cases, where 25% was allowed.
- **Decided after looking:** the word list was corrected, because it lacked forms such as "is". The version without vocabulary, the count of equal line patterns, the community's wiki in the letter score, two controls and a nineteenth form were added.
- **Could not see:** a cut-up of books not searched, a larger network, a template with about 50 patterns or more, and generated text edited by a person. No human verse of 2016 was available; the verse is of about 1840 to 1926.
- **Raw results:** `CHECKS.txt` and the `.txt` files in `analysis/poem-style/`

### By which rule do blocks of blanks stand between the poem's characters?
The poem is cut into single characters and runs that end after the next space, with one block of 235 blanks between any two pieces. This fits 599 of 609 steps. No rule was found for where a run begins, and no second text.

**Question:** does the number of blocks between the characters of [[poem|the poem]] follow a rule, and could it carry a second text?

- **Date:** December 24, 2026. **Status:** run once, and checked with a second program. The rule was found after looking at the steps.
- **Inputs:** `analysis/poem-scatter/table.tsv` and `analysis/poem-page/characters.tsv`. *Pride and Prejudice* for letter pairs and word counts.
- **Method:** the tests were written first. Rules were compared with two kinds of shuffle: block counts dealt out again (A), and whole word patterns exchanged between words of equal length (B). Published codes were tried without a key.
- **Run:** the programs in `analysis/poem-blocks/`. Each gives its command in its first line.
- **Result, rule:** a piece is one character, a run up to and including the next space, or a line end. Ten steps break this. In 200 shuffles A at least 107 do. If runs stopped before the space, 45 would.
- **Result, other rules:** none of 27 rules on letters, widths, words, lines, places or times beats both shuffles.
- **Result, where runs begin:** at 56 of 478 possible places. One constant chance is not rejected (p 0.096). The same word is cut alike no more often than by chance (122 of 192 pairs, 123 expected).
- **Result, second text:** none in ASCII, Baudot, Morse or letters by number, 1,318 settings (p 0.41 against shuffle B).
- **Result, scattered characters:** no relation to the blocks in 20 tests.
- **Controls:** planted rules on letters and on character number were found when 30% of the borders between characters obeyed them. A planted Baudot text in the choice "run or single" was found from 15 letters, and one in the blocks themselves from 60.
- **Second check:** `coordinator_check.py` counts borders between characters instead of steps. In the poem 18 of them break the rule, and in 1,000 shuffles at least 87. The criterion set beforehand was 15 and was missed. The rule is therefore clear but not exact. A first version gave 32, because it asked for a block inside each line end, which consists of two characters.
- **Decided after looking:** the rule of pieces, and the final score for texts, which was changed twice because it missed a planted text.
- **Failed checks:** the first form of the rule broke at 16 steps. Three weak signs that runs stand in groups (p 0.026 to 0.039) do not pass the corrected mark of 0.0071.
- **Could not see:** a cipher, a text of about ten letters or fewer, and whether a person or a program made the choice. Six steps have one to three blocks more than the rule gives.
- **Raw results:** `CHECKS.txt`, `steps_table.tsv` and the `.txt` files in `analysis/poem-blocks/`

### Does an ordinary way of editing give the blocks of blanks in the poem?
The layout can be made by ordinary editing, but the method cannot be named. A cursor that moves by single characters and by word jumps, as in a plain Windows text field, explains 599 of 609 steps. Typing or a program that adds "the rest of the word and its space" explains the same steps with fewer choices.

**Question:** does an ordinary way of editing put the blocks of 235 blanks where they stand between the characters of [[poem|the poem]]?

- **Date:** December 25, 2026. **Status:** run once. The layout was known beforehand from [[test-log-sound#by-which-rule-do-blocks-of-blanks-stand-between-the-poems-characters|the earlier test]], so the scores explain it and predict nothing.
- **Inputs:** the saved readings of FEND 12, FOND 0 and MAX TEND in `analysis/poem-scatter/table.tsv` and `analysis/poem-page/characters.tsv`. HOLDOUT and RESET STRANGE YD have no blanks and say nothing on blocks. For the editors: Microsoft's pages on [word breaks](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nc-winuser-editwordbreakprocw), [shortcuts](https://support.microsoft.com/en-us/windows/keyboard-shortcuts-in-windows-dcc61a57-8ff0-cffe-9796-cb9706c75eec) and [Word's words](https://learn.microsoft.com/en-us/office/vba/api/word.words), the source of [Wine 1.8](https://github.com/wine-mirror/wine/blob/wine-1.8/dlls/user32/edit.c) and of [Notepad++ 6.9](https://github.com/notepad-plus-plus/notepad-plus-plus/blob/v6.9/scintilla/src/Document.cxx), [Vim's help](https://vimhelp.org/motion.txt.html), and [an issue of VS Code](https://github.com/microsoft/vscode/issues/3577).
- **Method:** the rules and criteria were written first. For each mechanism a program finds the least number of steps against it and the jumps needed. Both are charged in bits; fewer is better. Each was compared with 1,000 random layouts that have the same runs in another order.
- **Run:** `slots.py`, `compare.py`, `made.py`, `starts.py` and `e_or_s.py` in `analysis/poem-blanks/`. Each gives its command in its first line.
- **Result, table:** all 610 marks are read in all three copies, 574 of them as sure, 28 as likely and 8 as uncertain. Every block has exactly 235 blanks. At 56 spaces one block stands on one of the two sides, and the side cannot be read.
- **Result, word jump:** the jump of a plain Windows text field, which stops only after spaces and at line ends, leaves 10 steps unexplained (336 bits, 68 jumps). Random layouts leave 69 or more.
- **Result, other jumps:** where punctuation counts as a word, as in Notepad++, 15 steps are unexplained (357 bits), because five runs go through a comma or period. Vim's jump by blanks leaves 16 (370 bits), its jump by words 19. A jump to the end of the word leaves 51, jumps to the left 66, the End key 159, a fixed number of characters 71.
- **Result, without choice:** a block after every character leaves 202 steps, after every word 365, after or before chosen characters 182 and 179, after every k-th character 304. Padding is excluded, because no block is shortened by the run before it.
- **Result, the rival:** if a run that starts on a space may take the next word as well, the same 10 steps remain, with 56 runs and 316 bits. None of the editors' rules read does this. A person who types and pastes, or a program, can do it.
- **Result, both ends:** 235 blanks stand before the first letter and 235 after the last period. This is what "block, piece, block, piece, block" gives.
- **Result, copies:** the blocks are the same in all three, and so are the scattered characters around them (1,755 of 1,761 filled places). One finished page was copied; the blocks were not put in anew.
- **Result, where runs start:** no dependence on the letter, the place in the word, the place in the line or a fixed count. If the rule is the word jump, jumps are too frequent on the last letter of a word (p 0.0035), in some lines (p 0.0030) and next to each other (p 0.0001). With the rival rule none of the nine tests passes the criterion of 0.0056.
- **Controls:** in made texts the score named the right mechanism in 50 of 50 cases for nine of eleven. In 3,000 texts made with the word jump, with three habits of the writer, the rival was never ahead by the 20 bits seen in the poem; it was in 114 of 1,000 texts made by the rival.
- **Failed checks:** the two jumps to the left were mixed up in 7 of 50 texts, and blocks drawn at random at every place were named correctly in 4 of 50. By the mark set beforehand, 10 bits and 3 steps, the word jump and its rival cannot be told apart, because they fail at the same steps.
- **Decided after looking:** the rival rule was added after the first run, and so were its made texts and the 3,000 texts. The pattern of the missing blocks was seen, not predicted: of nine steps with a block missing, eight lead to the first letter of a word, five of them at the start of a line.
- **Could not see:** the code of Notepad and of Word. Wine is a rebuilding, and Word's jumps were assumed to follow its own count of words. A program with a random choice gives the same layout as a person.
- **Raw results:** `CHECKS.txt`, `slots.tsv` and the `.txt` files in `analysis/poem-blanks/`

### What are the characters scattered around the poem?
The changed characters behave like random filling: single characters of a finished page, replaced at about 1 in 105. The same test showed that the page is the poem with blocks of 235 blanks between its characters, which makes its spaces readable.

**Question:** are the characters around [[poem|the poem]] a second text, part of its making, a border, or random?

- **Date:** December 24, 2026. **Status:** the tests of the scattered characters were run once. The rule of 235 was checked by a second program.
- **Inputs:** FEND 12, FOND 0's right channel, MAX TEND, and FEND 2 for the alphabet. A list of 38,406 English words, and *Pride and Prejudice* for letter pairs.
- **Method:** the tests were written first. Each copy was read by itself and the three were joined in one table. The scattered characters were compared with 1,000 shuffles, in which they exchange places or get new ones.
- **Run:** the seven programs in `analysis/poem-scatter/`, in the order `read_page.py`, `symbols.py`, `faint.py`, `page.py`, `steps.py`, `tests.py`, `figure.py`. Each gives its command in its first lines.
- **Result, table:** 1,755 of 1,761 places are filled in all three copies. There are 1,147 scattered marks and 24 fainter ones. Two marks of the earlier count of 1,149 are the edge of the sound.
- **Result, order:** none found. Of 33 tests three pass the corrected mark, all on how often characters are used: the letters are neither English nor the poem's, and the one-byte characters are not used evenly. No path of three letters exists, so no words can be read as the poem is read. The best of 90 fixed readings has p = 0.051 before correction.
- **Result, relation to the poem:** no copy at any shift, and no trace of "bureaucracy belated" or "at a cost and". Eight of the poem's 722 characters are replaced, spaces and line ends counted; 6.9 are expected at the rate of the page.
- **Result, blocks:** all 609 steps along the poem are 1 or 2 characters plus a multiple of 235. The remainder gives each space. Lines 15 and 18 end in a space.
- **Controls:** the path rule finds 154 words in the poem. 195 of its letters copied at a fixed shift, or laid out in any of the 45 orders, are found.
- **Second check of the blocks:** `lead_check.py`, written separately. Of all block lengths from 150 to 400 only 235 explains every step; the next, 234, explains 81%. The six steps that had seemed irregular all fit; by chance this would happen about 4 times in 10 million million. [[holdout|HOLDOUT]] spells the spaces out with a noise of their own. They agree in all 19 lines, apart from the wording that differs in lines 15 and 16 and four spaces on which another character lies.
- **Decided after looking:** the rule of 235, the search for faint characters, and the comparison of the symbols with Windows-1252.
- **Failed checks:** the symbols could not be named. 85.5% of their following bytes were in the valid range, where 99% was asked. 68 of the 70 three-byte symbols match nine characters of Windows-1252, but 54 two-byte symbols contradict that set. [[test-log-sound#are-the-symbols-on-the-poems-page-in-the-cipher-of-the-google-post|The contradiction disappears]] when three is added to every byte.
- **Could not see:** a cipher that needs a key, the character "!", and why some characters are more frequent.
- **Raw results:** `CHECKS.txt`, `table.tsv`, `steps.txt`, `tests.txt` and `lead_check.txt` in `analysis/poem-scatter/`

### Is CULLET's sound its own picture?

CULLET's sound is the numbers of its own colors, written as text and played as sound. This test read them and compared them with the video. The text follows the picture from the start and stops after 92% of it.

- **Date:** December 23, 2026. **Status:** Repeated, with a second script. The wider search of other soundtracks was not finished.
- **Inputs:** [[cullet|CULLET]]'s video, and its colors in `viewer/composites/one-offs/cullet.rgb`.
- **Method:** read 40 seconds of sound at four places, one character every 160 samples at 48,000 a second, as the nearest digit, comma or line break. Then find where the lines fit the video's colors best.
- **Run:** `python3 -I analysis/sound-files/check/cullet_check.py VIDEO`
- **Result:** 967 to 1,084 well-formed lines at each place, out of 1,021 to 1,090. Lines within 5 of the video's colors: 26%, 95%, 47% and 72%.
- **The whole file:** `cullet_read.py` in `analysis/sound-files/` reads it from start to end. 5,201,993 characters, then 10,850 characters' worth of silence. 95.86% of lines are three numbers from 0 to 255. Line n stays on frame n to the end.
- **The end:** checked with a second script, `check/cullet_ends.py`. The last sound is at 17,340.03 seconds, or 289.000 minutes.
- **Could not see:** why it stops there.
- **Raw results:** `cullet_read.txt`, `check/cullet_check.txt` and `check/cullet_ends.txt` in `analysis/sound-files/`

### Is there text in the sound of FEND, FOND and MAX TEND?

Text can be played as sound, with each character as one height of the wave. This test read three soundtracks in that way. They hold an alphabet and a poem of 19 lines.

- **Date:** December 23, 2026. **Status:** Repeated. The rerun gave the same poem and the same letters.
- **Inputs:** FEND 12, FOND 0's right channel and MAX TEND.
- **Method:** read the sound as 8-bit text at 100 characters a second. Measure how each character smears into its neighbors, undo it, and average the three copies. The scale is set on 19 words that contain none of the doubtful letters.
- **Run:** `python3 analysis/poem/read_poem.py EMPTYFOLDER`, about three minutes. It needs numpy, scipy and ffmpeg.
- **Result:** [[poem|a poem]] of 19 lines on a page 236 characters wide. On sure letters the error is about 0.3 of a step in FEND and FOND, and 0.64 in MAX TEND. MAX TEND was sampled 0.022 of a character too early; the entry below corrects this.
- **Separate check:** `1_sample.py`, `2_undo_smear.py` and `3_test_wording.py` in `analysis/poem/check/` read FEND 5 without the main program. The wording misses by 2.85 on average, against 5.2 to 5.4 for six shuffles of the same words. 99% of its spaces fall on empty places. This was run on a slightly earlier wording, with one "the" fewer. With the present wording it misses by 2.85, against 5.4 to 5.5 for shuffled words and 5.4 to 5.7 for other English text (`analysis/poem-page/wording_again.txt`).
- **The other 474 characters** (479 in the later count)**:** no words along the lines or down the columns. They look random.
- **Could not see:** a letter with a random character on top of it. Those are marked in `poem.txt`.
- **Raw results:** `poem.txt`, `poem_as_read.txt`, `letters.tsv` and `read_poem.txt` in `analysis/poem/`

### How exactly can the poem be measured?

This test read the poem again with nothing repaired, from each of three copies and from their average. The average gives 566 of 570 characters as in the corrected text. Four letters still have to be supplied from context.

**Question:** how many letters of [[poem|the poem]] are read correctly without any repair, from one copy and from three?

- **Date:** December 23, 2026. **Status:** Repeated with a new program. The old programs were rerun first and gave their saved results exactly.
- **Inputs:** FEND 12, FOND 0's right channel and MAX TEND.
- **Method:** one value for every 441 samples, taken at the exact center of each character. The smear into neighboring characters is undone. The straight line from height to byte is fitted on ordinary words. The steps are on [[poem-extraction#extraction-procedure|the page on the poem's extraction]].
- **Run:** `python3 analysis/poem-page/read_one.py VIDEO` for one copy, and `facts.py` in the same folder for the figures
- **Without a known word:** `read_poem.py` takes its scale from the alphabet page and refines it on its own reading. It gives 565 of 570 (`analysis/text-pages/trials.txt`). The rule that chose this version was fixed before the scores were seen.
- **Result:** the average of three copies gives 566 of the 570 letters and punctuation marks as in the corrected text. FEND 12 alone gives 541, FOND 542 and MAX TEND 532. The earlier reading differed in 18 places, and 14 of those now read as the repair already chosen.
- **Still supplied from context:** s in "rise", e in "While", g in "message" and h in "has".
- **The start of the page:** the alphabet page has 35 marks, 236 places apart, for 36 letters and digits. Its first mark has the value of b, and the sound begins one row earlier, so the a was cut off. The poem has 234 blanks before its first letter, and one more was probably cut off in the same way.
- **Corrected by this test:** the commas after "past" and "penmanship" are commas (44.2 and 44.1), not halfway to a hyphen. The first check of the start, in `analysis/poem-start/`, took the first mark of the alphabet for a and was wrong about the blanks before it.
- **Could not see:** what the 675 special symbols are, and why the column moves left in six places.
- **Run again, December 25, 2026:** `read_poem.py` now drops the last, silent fraction of a second before the Fourier transform. The largest memory use is 1.86 GB and the reading takes 35 seconds; the output is identical (`analysis/poem-page/one-account/run.txt`). The earlier version needed about 8.5 GB. On December 24 it was also run on a Mac with an Apple processor, with its own download, in 41 seconds and at most 8.3 GB, with the same reading.
- **Causes of the first reading's errors:** it sampled MAX TEND 0.02 of a character too early, which raised that copy's error from about 0.3 to 0.64. With only the instant corrected it gives "rock", "tracks" and both commas. It also counted some symbols of two bytes as part of their neighbors, which put a false gap in "frightened".
- **Raw results:** `facts.txt`, `uncorrected.txt` and `characters.tsv` in `analysis/poem-page/`

### Is GOLDEN's sound a text file?

**Later result, December 24, 2026:** the sound [[test-log-files#are-the-sounds-that-rest-at-the-lowest-value-computer-files|repeats pieces of 36.6 milliseconds]], which this test did not take out, so it does not cover the source. The source is [[test-log-files#what-is-under-the-repeated-pieces-of-goldens-sound|a Windows event log]], whose text has two bytes to a letter.

CULLET and FEND have text as sound, so this test tried GOLDEN in the same way. It is not text: no reading speed fits, and the wave rises above the range that plain text uses.

- **Date:** December 23, 2026. **Status:** The levels are repeatable. The rate test was run once.
- **Inputs:** [[golden|GOLDEN]]'s video, with [[cullet|CULLET]]'s as the control.
- **Method:** try 100 to 900 characters a second on four short stretches, and see how close the values come to the bytes of digits and separators. Then look at the levels of the whole sound.
- **Run:** the commands are at the top of the scripts in `analysis/sound-files/golden/`: `wg.py`, `decode.py`, `lv.py`, `env.py`, `per.py` and `q.py`
- **Result:** no. The best left-over is 0.88 to 0.98 of a byte, where CULLET gives 0.24 at exactly 300. 3.5% of the sound is above the highest plain-text byte, and its silences sit at byte 0 and not at a space.
- **Against the picture:** loudness by the second does not follow GOLDEN's picture, best 0.23. This is a weak test.
- **Could not see:** text made louder or quieter before posting, and other rates.
- **Raw results:** `analysis/sound-files/golden/`

### How do the poem's letters lie on the page?

The letters of the poem are scattered down a mostly blank page. This test looked for the rule. Inside a word each letter is one place down or one place right of the last, and a sideways run lasts to the end of the word.

- **Date:** December 23, 2026. **Status:** Repeated. Identical.
- **Inputs:** `analysis/poem/letters.tsv`, the place of every letter of [[poem|the poem]].
- **Method:** compare each letter's place with the one before. Then ask whether a word that turns sideways ever turns down again before it ends.
- **Run:** `python3 -I analysis/poem/layout.py`
- **Result:** within a word every step is one down or one right. Of 111 undamaged words, 72 are all down, 19 all sideways, and 19 go down and then sideways to the end. One seems to turn back, but it is two words joined by a stray letter. The same steps placed at random give about 46 that turn back, and never fewer than 32 in 10,000 tries.
- **Decided after looking:** the rule was noticed in the list of sideways runs, and counted afterward.
- **Could not see:** the 30 words with a damaged letter.
- **Raw results:** `analysis/poem/layout.txt`

### Would speech in RAPID's first 52 seconds be found?
Clear speech yes, badly distorted speech or speech under RAPID's own noise no. Whether these seconds hold speech stays undecided. The damage was modeled too mildly, as a later test found.

**Question:** mnat calls the claim of speech in [[rapid|RAPID]] refuted, and this project's programs heard none. Would they have heard it?

- **Date:** December 25, 2026. **Status:** run once. The marks came first; the two harder grades were added after the first run, before theirs.
- **Inputs:** RAPID, 0:01 to 0:49; 20 pieces of 10 seconds of known speech, one recorded and four artificial voices; 24 pieces of music and noise; CREM.
- **Method:** each piece was given RAPID's share of cut-off samples and its balance of pitches, and stored as AAC. A piece counts as found if a speech recognizer gets 30% of its words, or a speech detector says speech for 30% of the time. 17 of 20 were asked.
- **Run:** `rapid_speech.py` in `analysis/mnat-round13/`
- **Result, RAPID:** the detector gives 0.00 in all five pieces, and the recognizer no letter.
- **Result, speech with RAPID's coloring:** 19 of 20 found. Speech no more distorted than this is excluded.
- **Correction, December 25, 2026:** the program took RAPID's share of cut-off samples as 1.2%, because it read the overshoot of the coder as the limit. In fact 71% of the samples lie above 0.8 of full scale. The first three grades of distortion were therefore much too mild. [[test-log-sound#does-rapids-sound-have-the-properties-of-speech-that-survive-distortion|The later test]] uses a closer model.
- **Result, under RAPID's own sound:** at equal loudness 11 of 20, at half the loudness none.
- **Result, distorted first:** with 80% of the samples cut off 10 of 20, slowed to half speed as well none.
- **Control:** no music or noise was taken for speech. CREM, which holds a distorted voice, was not found either.
- **mnat's reason:** 99.38% of the soundtrack is silent. This would be the same if RAPID spoke all through its first 52 seconds.
- **Failed checks:** 24 pieces of speech were planned, 20 came out. The criterion was not met in four of five grades, so those stay undecided.
- **Raw results:** `rapid_speech.txt` and `CHECKS.txt` in the same folder

### Does RAPID's sound have the properties of speech that survive distortion?
Undecided. A rule that finds damaged speech was built and passed on held-out sounds, but it missed CREM, and its answer for RAPID depends on how the damage is modeled.

**Question:** listeners take the first 52 seconds of [[rapid|RAPID]] for badly distorted speech. Do they have the properties of speech that survive such distortion?

- **Date:** December 25, 2026. **Status:** two rounds, the second added after the first had refused RAPID. The marks came first. The tester had seen RAPID's spectrogram.
- **Inputs:** RAPID, 0:01 to 0:49, in both copies; 202 known pieces of 48 seconds, 83 of them speech; [[crem|CREM]]; ⊕BELT 2 from 5:22.
- **Damage:** a loud rumble between 25 and 78 Hz was added to a weaker sound, and the sum was cut to two heights. The original has one channel: left and right of the MP4 differ only by coding noise above 4,000 Hz. The speed is unknown.
- **Method:** each known piece got the same rumble, cut, balance of pitches and number of jumps between the heights, then MP3 and Vorbis. A logistic rule on 39 measures (gliding pitch, voiced and unvoiced parts, rhythm, jumps, movement of the strongest band) was learned from 94 pieces and tested on 108 from other sources. In round 2, noise was added before the cut until loud and quiet parts differed as little as in RAPID.
- **Criterion:** 80% of the speech found and 80% of the other sounds refused, with CREM found and ⊕BELT 2 refused.
- **Run:** `commands.txt` in `analysis/rapid-voice/`

| | Round 1 | Round 2 |
| --- | --- | --- |
| Held-out speech found | 41 of 44 | 42 of 44 |
| Held-out other sounds refused | 62 of 64 | 60 of 64 |
| CREM, damaged as RAPID | **Missed** | **Missed** |
| ⊕BELT 2, damaged as RAPID | Refused | Refused |
| RAPID against the limit | −1.05, limit 0.90: refused | 2.38, limit 0.50: like speech |

- **For speech:** in round 2 RAPID lies above all 64 other sounds, the highest of which reaches 1.34, and 17 of the 44 speech pieces lie below it. The MP4 gives 2.51.
- **Against a verdict:** the answer turned with one change of the damage model. That change was made after RAPID's measures had been seen.
- **Failed checks:** CREM was missed in both rounds; as it is in the video it is found. In round 1 only 21 of 44 speech pieces were found when the sound was three times weaker. With the noise of round 2 only 16 of 77 readings and word lists still match RAPID in all four marks of the damage. The first damage model did not meet two criteria and was replaced.
- **Undoing the damage:** of six ways, one helped by the mark, a linear rule for the loudness of 24 bands: likeness to the undamaged speech 0.36 before and 0.61 after. A speech recognizer still gets under 1% of the words of known speech treated in this way. It returns no text for RAPID.
- **Could not see:** speech that was noisy before the cut, as CREM shows. Singing was made by this project, and 2 of 6 pieces pass for speech. The drums were made here too, and 2 of 7 pass in round 2. Some readers may occur in both halves.
- **Raw results:** `CHECKS.txt`, `held.txt`, `held2.txt`, `rapid.txt` and `rapid2.txt` in the same folder

### Are there single words between RAPID's strokes, and are they the usual voice's?
The pounding is real: at least 45 strokes of a low tone in 48 seconds, at uneven intervals. Between them are 31 short events that are not shown to follow the strokes. Whether the events are words could not be decided, because dance music gives similar ones. No character of the usual voice was found at 1/4 to 4 times its speed. The test would have found most of them up to twice the speed, if they were somewhat louder than the rest of the sound.

**Question:** the first 52 seconds of [[rapid|RAPID]] were described as possible single words at uneven intervals, separated by a pounding. Can the pounding and the events between be measured, and are the events cut from [[unknown-voice|the usual voice]] or another known recording?

- **Date:** December 25, 2026. **Status:** run once. The marks came first, except those named under "Failed checks".
- **Inputs:** RAPID, 0:01 to 0:49; the 36 characters of the usual voice; [[zufcho|ZUFCHO]]'s phrase in five pieces; the 202 known sounds of the test above. CLEAN's words are bytes and not recordings, so they cannot be compared. The words spelled in other videos use the same 36 characters.
- **Method, strokes:** falling tones were laid along the band from 80 to 160 Hz. The bound is the height that chance sounds with RAPID's spectrum pass 0.05 times a second.
- **Method, events:** the mean course of loudness around a stroke was taken off. An event is a rise of the bands from 300 to 3,000 Hz for 0.2 to 1 second.
- **Method, recordings:** each character was laid along RAPID as a wave, forward and backward, at 6,933 speeds in steps of 0.04%. The bound is 1.05 times the best value of pieces of other people's speech of the same lengths.
- **Run:** `commands.txt` in `analysis/rapid-words/`
- **Result, strokes:** a tone near 100 Hz that falls to about 88 Hz and lasts about 0.15 seconds, with a short attack at higher pitches. Half of the gaps lie between 0.71 and 1.33 seconds. They follow no even grid and cannot be told from chance places. Some weak strokes lie just under the bound, so part of the long gaps may be missed strokes.
- **Result, one sound repeated:** probably, by a narrow margin. The middle likeness of two strokes is 0.49. One stroke repeated gives 0.68 after the same damage, and strokes varied by up to 15% give 0.27. Of 83 known pieces of speech, damaged in the same way, none has as many strokes or strokes as alike. Of 14 drums made by this project 9 have both.
- **Result, events:** 31, of 0.20 to 0.42 seconds, at uneven intervals. Steady noise under the same strokes gives about 4. Ten readings give 39 to 48 and ten dance records 15 to 31 (the middle 80%), nearly all uneven too.
- **Result, usual voice:** none. Other people's speech fits better at every speed:

| Speed | Best of the usual voice | Best of other voices | 80 of 100 hidden characters are found from |
| --- | --- | --- | --- |
| 1/4 to 1/2 | 0.091 | 0.101 | 6 decibels under the other sound (27 of 33) |
| 1/2 to 1 | 0.155 | 0.181 | equal loudness (25 of 26) |
| 1 to 2 | 0.248 | 0.299 | 3 decibels over it (18 of 20) |
| 2 to 4 | 0.291 | 0.340 | not reached: 18 of 24 at 12 decibels over it |

- **Result, ZUFCHO's phrase:** none of the five pieces passes. No pieces of it were hidden as a control.
- **Control:** single characters were hidden between strokes in noise with RAPID's balance of pitches, and the damage was added. Over all speeds together 80 of 100 are found at 3 decibels over the noise, 59 at equal loudness and 29 at 6 decibels under it.
- **Failed checks:** the marks for the recordings, as first written, were passed: "6" at 8.78 s, 3.19 times the speed, 0.291 against a bound of 0.263. That bound came from the characters cut into pieces and reordered, which breaks their steady tones. The bound from whole pieces of other speech was added after this result. The "6" also fits over 4.1% of speed, where hidden characters fit over 0.7%. A second comparison, by loudness in 24 bands, found 0 of 100 hidden characters and says nothing. A search for the same sound twice within RAPID found none, but its control found only 4 of 40 repeats at equal loudness. The model of the damage has too few quiet and too few loud moments.
- **Could not see:** another voice, or the same man saying something else; characters changed in tempo or pitch alone; most characters weaker than the sound around them, or played faster than twice the speed; words shorter than 0.2 seconds.
- **Strokes removed:** a clip was made in which about a quarter of their height is left. In ten known readings the same treatment did not bring the sound nearer to the original (0.519 against 0.520), so the clip is not clearer by measurement. The mark for keeping it was missed.
- **Raw results:** `CHECKS.txt`, `strokes.txt`, `strokes2.txt`, `known_strokes.txt`, `events.txt`, `waves.txt`, `waves-others.txt`, `waves-table.txt`, `shapes.txt`, `repeats.txt`, `repeat-control.txt` and `clips.txt` in the same folder

::image analysis/rapid-words/strokes.png | RAPID from 0:01 to 0:49. Orange: strokes. Blue: events in the sound above them. Gray: how well a falling tone fits, with the bound as a dotted line. Below: the strokes laid over one another, and their average

::sound analysis/rapid-words/rapid-without-strokes.mp3 | RAPID from 0:01 to 0:49 with the strokes weakened to about a quarter by this project

::sound analysis/rapid-words/known-reading-1-under-strokes-2-strokes-off-3-original.mp3 | A known reading for comparison: under strokes and damaged as RAPID is, with the strokes taken off, and undamaged

### Does BRILL 49999 say its own number?

The voice in this video was thought to say its title. It says "0 4 9 9 9" three times, which is one 9 short of 49999.

**Question:** which characters does the voice say in the long [[brill-49999|BRILL 49999]], and how many?

- **Date:** December 23, 2026, after the project's owner pointed out that the description contradicted itself. **Status:** Settled. Run once.
- **Inputs:** the long video, both channels, and the 36 characters of the known voice.
- **Method:** an earlier search had found the 4 and the time between characters. All 36 characters were scored at each of nine positions around each 4, with the earlier search's rule: 15% above the next character.
- **Run:** `python3 analysis/voice-hunt/slots49999.py VIDEO analysis/voice-hunt/inputs/voice-reading-16k.npy viewer/review/segments.json`
- **Result:** 0 and 4 pass at all three places. The three 9s are the best character at every position by the plain score, and no position before the 0 or after the third 9 holds a character that passes.
- **Failed:** of the nine 9s, five pass the rule. The first at 10:31 and all three at 1:42 do not, because Z and U are close.
- **Listeners:** people heard the 4 as an 8 and as a 2 in two of the places. The comparison by computer favors the 4 in all three.
- **Added later, December 25, 2026:** [[test-log-files#does-the-second-copy-of-brill-49999-settle-its-voice-its-bytes-and-its-pictures|with both copies of the video]] the 0 and the 4 pass a stricter mark at all three places, the 9s do not. **Later result, the same day:** the three places are [[test-log-soundtracks#are-the-shifts-of-the-offset-in-brill-49999-joins-and-is-the-voice-copied-with-its-background|very likely one recording]], copied with its background.
- **Raw results:** `analysis/voice-hunt/results/slots49999.txt`

### Are there more words in CLEAN?

CLEAN's right channel was known to repeat "stabilitory" and "hold", then read as "gold", and small irregularities in the loop had been taken for faults. They are two more words, "testing" and "no_results", and they also fix the order of the text.

**Question:** what happens at the places where [[clean|CLEAN]]'s loop is interrupted?

- **Date:** December 23, 2026. **Status:** Settled. Confirmed by a second program that works the other way around.
- **Inputs:** CLEAN 0 to 7, right channel.
- **Method:** the rules were written first, after two breaks had been seen, which looked like "testing". The loop's smear was fitted away from the breaks. Breaks of one kind were averaged, and the added characters solved by least squares with no word given.
- **Run:** `python3 -B analysis/text-pages/clean_breaks.py [VIDEO ...]`
- **Result:** "stabilitory...gold..." 96 times, then "...testing...", 2,029 characters, 147 times. "no_results" follows the first "testing..." and every seventh after it, 21 times.
- **Letters:** "testing" misses by 0.20 of a letter step on average, against 0.42 for the next of 5,570 words. "Results" misses by 0.12 to 0.16, the next word by 1.38 to 1.43. The n of "no" measures 109.3 to 109.5, between m and n.
- **Second check:** `lead_clean.py` makes the wave of the text up to the last "testing", 298,473 of its 299,069 characters, and compares it with 975 seconds of CLEAN 0: 0.996. Without the breaks: 0.00. Among about 70 words tried at each place, no other English word fitted as well.
- **Controls:** 23 known characters treated as unknown: 18 exact, five one step off.
- **Changed after looking:** the rarer kind of break did not fit with 23 added characters, so 26 were solved. "Testing" and "results" were missing from the word list and were added by hand.
- **Failed checks:** in the 21 rarer breaks "testing" and "setting" tie.
- **Could not see:** what the 0.6 seconds before the text and the 0.4 seconds after it are.
- **Raw results:** `clean_breaks.txt` and `lead_clean.txt` in `analysis/text-pages/`

### Do the two channels of a soundtrack draw a picture?
None was found in 83 sounds. A drawing repeated for at least half a second would have been seen. mnat had reported the same for 52 soundtracks.

**Question:** a sound with two channels can draw a picture on an oscilloscope: the left channel moves a point sideways, the right one up and down. Does any soundtrack draw letters or a figure?

- **Date:** December 25, 2026. **Status:** run twice. The first measure was unfair and was replaced; criteria were written before each run.
- **Inputs:** 451 listed sound files, of which 241 have two channels and 196 two different ones. They hold 83 different sounds.
- **Method:** such a drawing must be repeated 15 to 120 times a second to stand still. The program looked for half seconds in which both channels repeat together, and drew the best places of each sound. 20 drawings of words and figures, planted in real soundtracks, were mixed among them, and the sheets were read without the key.
- **Run:** `scope_list.py`, `scope_loop.py` and `scope_eye.py` in `analysis/mnat-round14/`; the first measure is `scope_scan.py`
- **Result, control:** all 20 planted drawings were found and named.
- **Result:** 29 sounds have a stretch that repeats. Their 88 drawings show lines, crosses, frames and loops, and none shows letters or a figure. One, in LOCK at 1,543 seconds, resembled a drawing. With the right channel moved by 0.3 or 1 second the same kind of shape appears, so it does not depend on the two channels together.
- **Failed checks:** the first measure, the disorder of the drawn picture, put none of 20 planted drawings among its best 40 places.
- **Could not see:** a drawing under louder noise, one that changes at every round, one slower than 15 or faster than 120 rounds a second, and anything outside the best four seconds of a sound. Most short clips of the first channel and of Twitter were not included.
- **Raw results:** `CHECKS.txt`, `scope_loop.tsv`, `scope_eye.txt` and `scope_eye_key.tsv`

::image analysis/mnat-round14/scope-examples.png | The first four panels are planted drawings, all of which were found. The other eight come from the videos: left channel to the right, right channel upward

### Is there text in CLEAN's right channel?

CLEAN's right channel stays almost wholly on one side of zero, as text played as sound does. This test read it. It repeats "stabilitory" and "hold", [[test-log-sound#is-the-second-word-in-clean-gold-or-hold|at first read as "gold"]], throughout, and the first word is part of the name of the Stabilitory Newing channel.

- **Date:** December 23, 2026. **Status:** Repeated, with two separate programs.
- **Inputs:** CLEAN 0 to 7.
- **How it was found:** a rule set beforehand. A sound whose wave stays almost wholly on one side of zero could be plain text. [[clean|CLEAN]]'s right channel was the one new sound that passed.
- **Method:** the sound is one loop of 21 characters at 300 a second. Its ten harmonics give the 21 values. One harmonic is weakened by the resampling, and is restored using only the two runs of equal marks.
- **Run:** `python3 analysis/sound-files/clean_read.py`, and `python3 -I analysis/poem/check/clean_words.py VIDEO` for the check
- **Result:** "...stabilitory...gold", the same in all eight videos to within 0.07 of a step.
- **Check:** without restoring the harmonic, the middle of CLEAN 0 misses the words by 1.76 on average. The best of 3,000 shuffles of the same letters misses by 7.87. At two other places the check fits worse, 15.8 and 7.0, because it does not follow small changes in the loop's length.
- **Corrected on December 25, 2026:** the second word is [[test-log-sound#is-the-second-word-in-clean-gold-or-hold|"hold"]].
- **Could not see:** which word comes first ([[test-log-sound#are-there-more-words-in-clean|found since]]). The s reads 114.2, a little nearer to r. The marks could be hyphens.
- **Raw results:** `analysis/sound-files/clean_read.txt` and `analysis/poem/check/clean_words.txt`

## Moved to other pages

This page formerly held these entries as well, and old links to them lead here.

<span id="patterns-and-matches-in-the-sound"></span>[[test-log-soundtracks|Soundtracks compared]]:

- <span id="harvests-repeating-pattern"></span>[[test-log-soundtracks#harvests-repeating-pattern|HARVEST's repeating pattern]]
- <span id="the-handshakes-five-tones"></span>[[test-log-soundtracks#the-handshakes-five-tones|The handshake's five tones]]
- <span id="copies-of-the-handshake"></span>[[test-log-soundtracks#copies-of-the-handshake|Copies of the handshake]]
- <span id="season-20-against-delock"></span>[[test-log-soundtracks#season-20-against-delock|Season 20 against DELOCK]]
- <span id="where-season-20s-27th-sound-comes-from"></span>[[test-log-soundtracks#where-season-20s-27th-sound-comes-from|Where season 20's 27th sound comes from]]
- <span id="season-12s-repeats"></span>[[test-log-soundtracks#season-12s-repeats|Season 12's repeats]]
- <span id="handshake-sqen-and-harvest-second-round"></span>[[test-log-soundtracks#handshake-sqen-and-harvest-second-round|Handshake, SQEN and HARVEST, second round]]
- <span id="do-redloc-and-delock-use-the-same-recording"></span>[[test-log-soundtracks#do-redloc-and-delock-use-the-same-recording|Do REDLOC and DELOCK use the same recording?]]
- <span id="are-the-belt-soundtracks-pieces-of-one-recording"></span>[[test-log-soundtracks#are-the-belt-soundtracks-pieces-of-one-recording|Are the BELT soundtracks pieces of one recording?]]
- <span id="is-love-a-very-loud-song-broken-by-an-mp3-program"></span>[[test-log-soundtracks#is-love-a-very-loud-song-broken-by-an-mp3-program|Is LOVE a very loud song, broken by an MP3 program?]]
- <span id="what-are-loves-melody-and-chords"></span>[[test-log-soundtracks#what-are-loves-melody-and-chords|What are LOVE's melody and chords?]]
- <span id="do-wingset-and-retio-change-in-time-with-their-sound-and-what-is-in-limit"></span>[[test-log-soundtracks#do-wingset-and-retio-change-in-time-with-their-sound-and-what-is-in-limit|Do WINGSET and RETIO change in time with their sound, and what is in LIMIT?]]
- <span id="how-many-sounds-does-depth-have-and-how-are-they-used"></span>[[test-log-soundtracks#how-many-sounds-does-depth-have-and-how-are-they-used|How many sounds does DEPTH have, and how are they used?]]
- <span id="putting-depths-100-sounds-in-order"></span>[[test-log-soundtracks#putting-depths-100-sounds-in-order|Putting DEPTH's 100 sounds in order]]
- <span id="putting-depths-sounds-in-order-second-try"></span>[[test-log-soundtracks#putting-depths-sounds-in-order-second-try|Putting DEPTH's sounds in order, second try]]
- <span id="was-roots-sound-made-from-a-youtube-copy-of-locus-12"></span>[[test-log-soundtracks#was-roots-sound-made-from-a-youtube-copy-of-locus-12|Was ROOT's sound made from a YouTube copy of LOCUS 12?]]
- <span id="which-notes-are-buried-in-harvest-and-are-they-a-tune"></span>[[test-log-soundtracks#which-notes-are-buried-in-harvest-and-are-they-a-tune|Which notes are buried in HARVEST, and are they a tune?]]
- <span id="how-were-neo-form-harvest-limit-and-clean-stretched"></span>[[test-log-soundtracks#how-were-neo-form-harvest-limit-and-clean-stretched|How were NEO, FORM, HARVEST, LIMIT and CLEAN stretched?]]
- <span id="do-other-soundtracks-hide-something-under-the-hiss-as-brine-does"></span>[[test-log-soundtracks#do-other-soundtracks-hide-something-under-the-hiss-as-brine-does|Do other soundtracks hide something under the hiss, as BRINE does?]]
- <span id="is-depths-recording-anywhere-else"></span>[[test-log-soundtracks#is-depths-recording-anywhere-else|Is DEPTH's recording anywhere else?]]
- <span id="what-was-done-to-limits-second-copies"></span>[[test-log-soundtracks#what-was-done-to-limits-second-copies|What was done to LIMIT's second copies?]]
- <span id="which-soundtracks-are-others-at-a-different-speed"></span>[[test-log-soundtracks#which-soundtracks-are-others-at-a-different-speed|Which soundtracks are others at a different speed?]]
- <span id="is-roots-sound-made-from-locuss"></span>[[test-log-soundtracks#is-roots-sound-made-from-locuss|Is ROOT's sound made from LOCUS's?]]
- <span id="which-soundtracks-were-once-mp3s"></span>[[test-log-soundtracks#which-soundtracks-were-once-mp3s|Which soundtracks were once MP3s?]]

<span id="season-15s-computer-files"></span><span id="dates-accounts-and-video-files"></span><span id="what-archives-still-hold"></span>[[test-log-files|Computer files, dates and archives]]:

- <span id="which-files-are-the-season-15-noises"></span>[[test-log-files#which-files-are-the-season-15-noises|Which files are the season 15 noises?]]
- <span id="one-season-15-noise-is-an-unreal-file"></span>[[test-log-files#one-season-15-noise-is-an-unreal-file|One season 15 noise is an Unreal file]]
- <span id="five-more-unreal-files"></span>[[test-log-files#five-more-unreal-files|Five more Unreal files]]
- <span id="do-season-15s-files-match-public-unreal-projects"></span>[[test-log-files#do-season-15s-files-match-public-unreal-projects|Do season 15's files match public Unreal projects?]]
- <span id="are-three-season-15-clips-gsm-sound"></span>[[test-log-files#are-three-season-15-clips-gsm-sound|Are three season 15 clips GSM sound?]]
- <span id="season-26-repeats-season-15"></span>[[test-log-files#season-26-repeats-season-15|Season 26 repeats season 15]]
- <span id="can-the-season-15-jpegs-be-recovered"></span>[[test-log-files#can-the-season-15-jpegs-be-recovered|Can the season 15 JPEGs be recovered?]]
- <span id="posting-times-inside-tweet-numbers"></span>[[test-log-files#posting-times-inside-tweet-numbers|Posting times inside tweet numbers]]
- <span id="pauses-at-brills-missing-numbers"></span>[[test-log-files#pauses-at-brills-missing-numbers|Pauses at BRILL's missing numbers]]
- <span id="who-ran-the-second-twitter-account"></span>[[test-log-files#who-ran-the-second-twitter-account|Who ran the second Twitter account?]]
- <span id="do-the-disputed-accounts-share-the-accepted-ones-file-habits"></span>[[test-log-files#do-the-disputed-accounts-share-the-accepted-ones-file-habits|Do the disputed accounts share the accepted ones' file habits?]]
- <span id="is-there-data-in-the-videos-that-players-skip"></span>[[test-log-files#is-there-data-in-the-videos-that-players-skip|Is there data in the videos that players skip?]]
- <span id="brills-116-gaps"></span>[[test-log-files#brills-116-gaps|BRILL's 116 gaps]]
- <span id="the-february-2016-list"></span>[[test-log-files#the-february-2016-list|The February 2016 list]]
- <span id="thumbnails-of-lost-videos"></span>[[test-log-files#thumbnails-of-lost-videos|Thumbnails of lost videos]]
- <span id="nil-and-depth-from-twitters-servers"></span>[[test-log-files#nil-and-depth-from-twitters-servers|NIL and DEPTH from Twitter's servers]]
- <span id="the-communitys-old-database"></span>[[test-log-files#the-communitys-old-database|The community's old database]]
