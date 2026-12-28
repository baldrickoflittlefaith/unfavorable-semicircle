---
title: The soundtracks
names: [audio, sounds, soundtrack, list of sounds, list of soundtracks]
tags: [tables and lists, interactive]
order: 1
wide: true
summary: "Which kinds of sound the Unfavorable Semicircle videos hold, which video holds which, and how each kind was recognized. The soundtracks form 92 entries: 26 are explained, 24 partly explained and 30 unexplained, nine are silent, and of three no sound is held. Ten kinds are recognized, among them one spoken alphabet, computer files, text and music."
sources: [Handshake, DC_offset]
evidence:
  - analysis/soundtracks-page/claims.tsv | every statement of this page and how it was checked
  - analysis/soundtracks-page/table.py | the entries of the table, and the script that makes it and counts them
  - analysis/soundtracks-page/counts.txt | every count of entries, files and recordings on this page
  - analysis/soundtracks-page/overtime.py | draws the kinds over time and counts them by year
  - analysis/soundtracks-page/overtime.txt | its results
  - analysis/soundtracks-page/check.txt | the main number for each kind
  - analysis/soundtracks-page/check.py | the script for those numbers
  - analysis/soundtracks-page/draw.py | the pictures and sound clips on this page
  - analysis/soundtracks-page/clips.py | cuts the clips in the table that no other page had
  - analysis/soundtracks-page/repeats.py | finds and draws the six playings of PORT's passage
  - analysis/soundtracks-page/repeats.txt | its results
  - analysis/loops/lengths.txt | the lengths of the repeated passages
  - analysis/signals/hs_all.txt | the search for the handshake in the long videos
  - analysis/diagrams-sound/sound_map.py | draws the map of shared sounds, and names the results behind each line
  - analysis/soundtracks-page/map.py | adds later results to that map
---
Between 2015 and 2020 about 188,000 videos appeared on the accounts connected with Unfavorable Semicircle, about 182,000 of them on [[channels|the accounts accepted as its creator's]]. Most last a few seconds, and in most of these a man's voice says one letter or digit. The longer ones hold distorted music, speech, noise, and computer files played as if they were recordings. This page states which kinds of sound occur, which video holds which, and how each kind was recognized.

The [table of every soundtrack](#every-series-and-single-video) has 92 entries, each of which is one video or a group of videos with related soundtracks. Names in capitals are titles of videos and series. The sign ♐, with which most titles begin, is left out except before numbers.

The persons named on this page are members of the community, one of whom, mnat, works independently of this project. The words of certainty are [[how-this-project-works#degrees-of-certainty|defined on a page of their own]].

## How a file becomes a sound <span id="how-files-become-sound"></span>

A digital sound is a list of numbers, the heights of a wave. A computer file is also a list of numbers, called **bytes**, each from 0 to 255. A sound program can therefore open any file and take its bytes for heights. The result is mostly noise, from which the bytes can be read back in part, as [[audio-composites|Files and pictures in sound]] explains with every known case.

## The kinds of sound <span id="sounds-to-hear-first"></span><span id="how-each-kind-is-recognised"></span>

Unrelated sounds seldom score exactly 0, so each score is given with the best score of a comparison that should fail[@2].

| Kind | Entries | Videos and series | Recognized by | Certainty |
| --- | --- | --- | --- | --- |
| [The usual voice](#the-usual-voice) | 17 | 19 of the 26 seasons of the [[original-series|original series]] (numbered 1 to 25, with 7 in two runs), [[brill|BRILL]], [[n-brill|N* BRILL]], [[el|EL]], [[ria|RIA]], [[lee|LEE]], [[april-10|April 10]], [[nil|NIL]], [[point|POINT]]. Words in [[lock|LOCK]], [[delock|DELOCK]], [[nameless|a video without a name]], [[brill-49999|BRILL 49999]], [[redloc|REDLOC]], [[zufcho|ZUFCHO]], [[max-tend|MAX TEND]] and [[harvest|HARVEST]] | [[words#term-match-correlation-or-likeness|Likeness]] to the full reading: 0.9975 for ♐535348, and 0.56 at the best other place | Proven |
| [The handshake](#the-handshake) | 14 | ZUFCHO, [[cab|CAB]], [[mul|MUL]], [[lone|LONE]], [[574016]], [[depth|DEPTH]], [[jalvinsach|JALVINSACH]], HARVEST, [[rapid|RAPID]], [[fold|FOLD]], [[moth|MOTH]], [[dual|DUAL]]; disputed: [[ddr-done|DDR DONE]], [[run|RUN]] | Likeness to the copy in ZUFCHO: 0.68 to 1.00. Unrelated sounds reach 0.28 to 0.68, depending on the length compared | Proven |
| [Computer files](#computer-files) | 20 | [[season-15-files|Season 15]] (two entries), LOCK, [[relock|RELOCK]], BRILL 49999, [[brine|BRINE]] and its [[numbered-second-channel|ten copies]], HARVEST, [[slim-sound|SLIM]], [[locus|LOCUS]], [[golden|GOLDEN]], [[hull|HULL]], [[broad|BROAD]], [[holdout|HOLDOUT]], [[reset-strange-yd|RESET STRANGE YD]], [[sn-brother|⊕BROTHER]], [[rate|⊕RATE]], [[belt|⊕BELT]]; disputed: [[root|ROOT]], [[form|FORM]] | Agreement with the bytes of a known file (0.990 for ♐917263; 0.286 when the bytes are moved), or tables and names in the sound | Very likely in RELOCK, HARVEST, SLIM, HOLDOUT, RESET STRANGE YD and ⊕BROTHER, and for the two programs in LOCK, of which only the pictures stored in them are proven. Proven in the others |
| [Text](#text) | 11 | [[quot|QUOT]], [[fend|FEND]] (two entries), [[fond|FOND]], MAX TEND, [[clean|CLEAN]], DUAL, [[cullet|CULLET]]; in other forms [[crimp|CRIMP]], HOLDOUT, RESET STRANGE YD | Heights equal to the codes of characters. In CULLET 988 of 1,090 lines are three numbers from 0 to 255; in 20 random orders of the same heights at most 26 of 1,814 are | Proven |
| [Music](#music) | 8 | DELOCK, seasons 20 and 21, REDLOC, [[retio|RETIO]], [[love|LOVE]], HARVEST, [[loyal|LOYAL]] | Songs named by ear, then compared with the records | Proven for RETIO and for the sixth of LOYAL that could be compared, and for the record in DELOCK and REDLOC. Likely for the rest of LOYAL and for LOVE |
| [The DEPTH recording](#the-depth-recording) | 4 | DEPTH, 574016, seven BRINE videos and their copies | Likeness to DEPTH's 100 pieces: nine are in 574016 at 0.995 or more, and the next best reaches 0.64 | Proven |
| [Other speech](#other-speech) | 2 | [[crem|CREM]]; ZUFCHO, left channel | A speech program that scores how well a text fits; in ZUFCHO by ear | Very likely |
| [Replayed samples](#replayed-samples) | 3 | ⊕BROTHER, ⊕RATE, ⊕BELT | One short sound found again at another pitch: 0.79 at 14 semitones lower, and 0.48 when played backward | Proven |
| [Static for letters](#bursts-of-static) | 2 | CAB, MUL | Eight equal slots, each loud or quiet | Proven |
| [Silence](#silence) | 9 | Seasons 1, 22 and 23, [[or|OR]], [[brill-b|BRILL B]], nine FEND videos, [[breadth|BREADTH]], [[stem|STEM]]; disputed: [[azo|AZO]], [[cfo|CFO]], [[fmi|FMI]] | Every number in the sound is 0 | Proven, with [two exceptions](#silence) |
| Unidentified | 32 | [28 of the unexplained entries](#unidentified-sounds), and parts of FOND, HARVEST, SLIM and CRIMP | None of the above fits | – |

An entry with several kinds stands in several rows. "Disputed" marks accounts whose [[channels|authorship by the creator]] is not established.

## The kinds one by one

Most originals are harsh, and the clips are quieter than the videos. All pictures except that of the text are **[spectrograms](https://en.wikipedia.org/wiki/Spectrogram)**, in which time runs from left to right and pitch from bottom to top, and brighter means louder.

### The usual voice <span id="the-usual-voice-17-entries"></span>

::sound analysis/soundtracks-page/voice.mp3 | The video ♐535348, in which the voice says "7"
::image analysis/soundtracks-page/voice.png | Pitches in the same clip. Between the orange lines, at 1,700 and 4,800 Hz, the recording is almost empty

A man reads A to Z and 0 to 9 once, in 67 seconds. About 144,000 short videos play pieces of this reading, and eight longer ones use pieces to say letters or words. [[unknown-voice|The unknown voice]] gives the evidence that it is one recording. In five of the Twitter series, EL, RIA, LEE, NIL and POINT, [[posting-machine#random-numbers|a random number generator]] is proven to have selected every character, so their order holds no message.

### The handshake <span id="the-handshake-14-entries"></span>

::sound analysis/soundtracks-page/handshake.mp3 | The handshake as it occurs in the right channel of ZUFCHO
::image analysis/soundtracks-page/handshake.png | Pitches in the same second. The strongest tone of the second half is at 492 Hz

The handshake is a loud buzz of one second, usually at the start or the end of a video. Its name comes from the community, and its purpose and origin are unknown. [[handshake|Its page]] lists every copy, with those that are cut, slowed or bent.

### Computer files <span id="computer-files-18-entries"></span>

::sound analysis/season-15-page/fire-noise-then-file.mp3 | The noise of ♐917263, followed by the file `Blueprint_Effect_Fire.uasset`, played as sound by this project
::image analysis/soundtracks-page/file.png | Pitches in the left channel of ♐917263. The sound is strongest below the orange line at 2,500 Hz, because the file is played at 5,000 bytes a second

The files are parts of Windows programs, files of the game engine Unreal, JPEG pictures and records of a Windows event log. The 20 are entries of the table of soundtracks, copies included and texts left out. The page on [[audio-composites|files played as sound]] counts {count:files-as-sound} videos and series, with the texts and without the copies. [[audio-composites#other-videos|One table]] gives the file, the speed and the evidence for each video. ♐150399 of season 15, BRILL 49999 and, very likely, HULL [[test-log-files#do-season-15s-unreal-files-come-from-the-same-pong-game-as-hulls|play the same file]], very likely the left paddle of a game of Pong. The noises of HOLDOUT, which spell a text, were [[holdout#the-file-behind-the-noises|cut from an Unreal file played as sound]].

### Text <span id="quot-sound"></span><span id="text-10-entries"></span>

::sound analysis/soundtracks-page/text.mp3 | FEND 12 from 4:40 to 4:50, in which each click is a character
::image analysis/soundtracks-page/text.png | The heights of the same wave as bytes. The line rests at byte 32, which is a space, and each spike is a printed character

In QUOT, FEND, FOND, MAX TEND, CLEAN, DUAL and CULLET [[text-in-sound|a text file was played as sound]]. HOLDOUT and RESET STRANGE YD have one noise of a second for each character, and CRIMP spells LIST in the height of pulses. The longest text is [[poem|a poem of 19 lines]] in FEND, FOND, MAX TEND, HOLDOUT and RESET STRANGE YD. The other texts are [[words-found|single words, one sentence and lists]].

### Music <span id="music-7-entries"></span>

::sound analysis/soundtracks-page/music.mp3 | RETIO from 1:00 to 1:10, with a record of 1922
::image analysis/soundtracks-page/music.png | Pitches in the same ten seconds

- **[[retio#song|RETIO]]** holds "Away Down East in Maine" by Miss Patricola, of 1922, recognized by KomischerKauz in 2017. This project compared it with the record.
- **[[delock|DELOCK]]** holds "Homesick" by Bailey's Lucky Seven, of 1922, recognized by Freezepond in 2020. REDLOC and HARVEST play it more slowly, season 20 in pieces, and season 21 stretched into tones.
- **[[loyal#the-song|LOYAL]]** holds the theme of *Fairy Tail* by Yasuharu Takanashi, very likely slowed 12.106 times. N25_CT13 heard the music and Lukidot named the theme in 2025.

From 8:44 to 14:47, the sixth of LOYAL that a public preview covers, the recording is proven to be the duet by Taylor Davis and Lara de Wit. mnat compared DELOCK and LOYAL with recordings of the songs in December 2026, and this project repeated both comparisons. [[love|LOVE]] is likely music too, and its song is unknown.

### The DEPTH recording <span id="the-depth-recording-4-entries"></span>

::sound analysis/soundtracks-page/recording.mp3 | The first ten seconds of 574016, which begin with a quarter of a second of the handshake
::image analysis/soundtracks-page/recording.png | Pitches in the same ten seconds, in which the columns are separate events over a low hum

This is one recording of low, voice-like sounds. DEPTH cuts it into 100 pieces, 574016 plays its first 21 seconds, and seven BRINE videos have parts of it under a loud hiss. Its origin is unknown, and [[depth#the-recording|whether it is speech]] is not settled. The order of the pieces is known from [[posting-machine#random-numbers|the random number generator]] that selected them.

### Other speech <span id="other-speech-2-entries"></span>

::sound analysis/soundtracks-page/speech.mp3 | CREM from 0:24 to 0:34, not cleaned, and 9.6 times louder than in the video. [[crem|CREM's page]] has a version with less noise
::image analysis/soundtracks-page/speech.png | Pitches in the same ten seconds

CREM very likely reads aloud lines 7 to 12 of [[poem|the poem]] of 19 lines, and likely lines 1 to 6 before them. Lines 7 to 12 fit the sound better than all 719 wrong orders of these lines and 1,000 other verses. The left channel of ZUFCHO has less than three seconds of [[zufcho#what-does-the-left-channel-say|a different voice]], for which no reading is agreed.

### Replayed samples <span id="replayed-samples-3-entries"></span>

::sound analysis/soundtracks-page/samples.mp3 | Ten seconds of ⊕BELT 2, from 5:22 to 5:32
::image analysis/soundtracks-page/samples.png | Pitches in the same ten seconds. The bright lines jump together when one short sound is replayed at another speed

In music, a **sample** is a short recording that is played at different speeds to give different notes. The three series of the channel [[stabilitory-newing|Stabilitory Newing]] are built in this way, as ben's fractals had said of ⊕BELT. Many of their samples are [[belt#unreal|pieces of computer files]]. The first 3 minutes and 24 seconds of ⊕RATE play notes of ⊕BROTHER 16 again, with samples 1.132 times slower and at another tempo, which is proven for the first 1:28. [[rate#the-sound|Two parts with other beats]] follow.

### Static that stands for letters <span id="bursts-of-static"></span><span id="static-that-stands-for-letters-2-entries"></span>

::sound analysis/soundtracks-page/static.mp3 | CAB 0, reduced to an eighth of its level
::image analysis/soundtracks-page/static.png | Pitches in CAB 0. Of eight equal slots, the second, third, sixth and eighth are loud

A loud slot stands for 1 and a quiet one for 0. The slots of CAB 0 give 01100101, the computer code of the letter e. CAB and MUL together use 19 sounds, of which 18 are such letters and one is the handshake. In the order of the sound files the letters are proven to [[sequence#order|spell "sequence" twice, with two extra s's]].

### Silence <span id="silence-9-entries"></span>

::sound analysis/soundtracks-page/end.mp3 | RAPID from 0:42 to 1:02, reduced to a fifth of its level
::image analysis/soundtracks-page/end.png | Pitches in the same 20 seconds. The sound stops at 52 seconds, and the remaining 2 hours 18 minutes are silent

The nine are entries of the table, in which seasons 1, 22 and 23 are one entry. [[compared|The comparison of all series]] counts ten silent rows, because it lists each season by itself and FEND as a whole. In seven of the nine silent entries every number of the sound is exactly 0. The two exceptions are FMI, whose files have no sound track, and nine videos of FEND, which have [[fend#sound-a|a scratch as faint as a rounding error]]. Ten other entries are silent for more than half of their length.

<details class="data" markdown="1"><summary>Which videos are silent, and which are mostly silent</summary>

The videos of each of seasons 1, 22 and 23 have one identical sound file, which contains only zeros. The soundtracks may have been empty when uploaded, or so faint that compression removed everything. ♐400074, one of the numbered videos, and MOTH 20 have no sound track in the saved copies. That of [[moth|MOTH]] 20 was likely lost in saving. For ♐400074, which is counted as not held, the reason is unknown.

RAPID, NODE, RUN, NEO, MOTH, DIAGONAL, LIMIT, six videos of FEND, CREM (40 seconds of sound in 1:33) and DDR DONE (5 in 14) are mostly silent. [[n-brill|N* BRILL]] is silent for 56% of its length, but in the pauses between its letters. [The main table](/wiki/soundtracks?sort=-length#every-series-and-single-video) gives the length of each and the time with sound. Most fall silent once and for good. In three the sound returns: NODE has 51 seconds in 2:19:20, the last at 2:17:11; MOTH 11:32, the last at 2:06:18; LIMIT 8:12 in 59:44, up to the end. (The table counts every second that holds any sound as a whole one, which gives 11:34 for MOTH, 8:28 for LIMIT and 57 seconds for NODE.)

The highest value in the nine FEND videos is 0.000033, about one step of ordinary 16-bit sound (0.000031).

</details>

<details class="data" markdown="1"><summary>Terms and limits: sample, channel, decibel, overload, and what the copies cannot show</summary>

<span id="terms-and-method"></span>Each number in a digital sound is the height of the wave at one instant, from −1 to 1, and is also called a sample. The **sample rate** is the count of these numbers in a second. A stereo sound has two such lists, the left and right **channels**. A sound that repeats 100 times a second has a pitch of 100 **hertz** (Hz). The spectrograms on this page cover 60 decibels (dB): black is a millionth or less of the brightest power. **Overloaded** means made so loud that the wave no longer fits between −1 and 1 and is cut off flat at the ends.

Likeness is the correlation of two waves after one has been slid along the other to the best position. The best of many tries is always above 0, which is why a comparison that should fail is given with it.

The figures come from one copy of each of the 147 different sound files of the long videos, read from start to end. All were downloaded from YouTube or Twitter, which compress every upload again. Three limits follow:

- **The sample rate belongs to the copy.** Every copy in the Opus format, one of YouTube's, has 48,000 samples a second, because Opus is always decoded at that rate. All other copies of videos from the [[channels|channels accepted as genuine]] have 44,100. The rate therefore says nothing about how a sound was made.
- **Exact sample values are lost.** Text and files can be read only through the blur left by compression.
- **An identical file proves an identical sound, but a different file does not prove a different sound.** [[soundtrack-measurements#one-recording-in-different-files|BROTHER, MOTH, DUAL and ⊕BELT]] have one recording in two or more files.

</details>

## The kinds over time

::image analysis/soundtracks-page/overtime.png | Periods in which each kind was posted. A bar runs from the first to the last upload of a video, series or season, and is at least 11 days wide

The voice was posted from April 7, 2015, to February 13, 2017. By number of videos it outweighs all other kinds together, with about 144,000 of the 182,076 videos, at most, that the accepted accounts put online. Computer files occur from LOCK in July 2015 to the last accepted video, RESET STRANGE YD, in September 2017, and text from February 2016. The handshake and the static both began on March 26, 2016. The static ended after four days.

After September 2017 only disputed accounts posted. None of their 18 entries is explained. In none of the sounds held was the voice, a text or a known song found, although listeners reported the voice in [[sern|SERN]], whose sound is not held.

<details class="data" markdown="1"><summary>Number of entries of each kind, by the year of the first upload</summary>

| Kind | 2015 | 2016 | 2017 | 2018 to 2020 |
| --- | --- | --- | --- | --- |
| Voice | 3 | 13 | 1 | 0 |
| Handshake | 0 | 10 | 3 | 1 |
| Computer files | 3 | 8 | 7 | 2 |
| Text | 0 | 7 | 4 | 0 |
| Music | 3 | 5 | 0 | 0 |
| DEPTH recording | 0 | 4 | 0 | 0 |
| Other speech | 0 | 2 | 0 | 0 |
| Replayed samples | 0 | 1 | 2 | 0 |
| Static for letters | 0 | 2 | 0 | 0 |
| Silence | 2 | 4 | 1 | 2 |
| Unidentified | 2 | 14 | 10 | 6 |
| All entries | 11 | 48 | 21 | 12 |

The figures count entries, not videos.

</details>

## Every soundtrack <span id="every-series-and-single-video"></span><span id="the-first-youtube-channel"></span><span id="the-second-youtube-channel"></span><span id="stabilitory-newing-and-the-channel"></span><span id="twitter-first-account"></span><span id="disputed-accounts"></span>

<span id="classes-and-counts"></span><span id="overview"></span>The kind states what a sound is made of, and the class how much of it is explained[@1]:

| Class | Meaning | Entries | Different recordings in long videos |
| --- | --- | --- | --- |
| [Explained](/wiki/soundtracks?class=Explained#every-series-and-single-video) | The words, text, song or file is known for the whole sound, and at least likely | 26 | 16 |
| [Partly explained](/wiki/soundtracks?class=Partly%20explained#every-series-and-single-video) | Only some of the sounds or videos are explained, or it is not known which song or file it is | 24 | 67 |
| [Unexplained](/wiki/soundtracks?class=Unexplained#every-series-and-single-video) | No part of the sound is explained | 30 | 35 |
| [Silent](/wiki/soundtracks?class=Silent#every-series-and-single-video) | No sound, or as good as none | 9 | – |
| [Not held](/wiki/soundtracks?class=Not%20held#every-series-and-single-video) | No copy of the sound is held | 3 | – |

A sound counts as explained when its source is named, and not when it is only recognized. The source of the handshake and of the DEPTH recording is unknown, so finding them in a video does not explain its sound.

The lists above the table choose a class, a kind of sound or a channel. "Play" starts a short clip, which this project cut and in some cases cleaned or sped up. "Viewer" opens the soundtrack in the [[sound-viewer|sound viewer]]. The table scrolls sideways to further columns.

::catalogue analysis/soundtracks-page/table.html

<details class="data" markdown="1"><summary>The columns of the table <span id="fold-the-columns-explained-all-measurements-and-how-entries-files"></span><span id="fold-how-the-entries-are-measured-and-counted"></span></summary>

- **Certainty** *reported* means described by the community and not checked here.
- **"The usual recording"** is the voice of the short videos.
- **Repeats** names passages played more than once. An empty cell means that none is listed, not that there is none.
- **With sound** is the time during which the level is above a thousandth of the loudest possible (−60 dB).
- **More columns** adds the kind, the channel, the number of videos and three measurements. One of these, "99% below", is the pitch under which 99% of the energy lies.
- **Entries.** A series is divided where its videos belong to different classes or hold different texts.

<span id="fold-all-the-measurements-with-one-line-for-each-of-the-147-sound"></span>[[soundtrack-measurements#entries-files-and-recordings|A page of measurements]] states how files and recordings were counted, and gives every value measured of the 147 sound files.

</details>

### Shared sounds <span id="channels-and-mp3"></span>

Many videos share a recording, whole, in pieces or at another speed. A shared sound does not imply a shared picture, or the reverse. In many series all videos have one soundtrack under different pictures.

<span id="within-a-series"></span><span id="fold-how-many-soundtracks-each-series-has"></span><span id="one-recording-in-different-files"></span><span id="fold-one-recording-in-different-files-brother-moth-slim-and-how-a"></span><span id="fold-how-recordings-shared-by-several-files-were-found"></span>In BROTHER, MOTH, DUAL and ⊕BELT one recording stands in two or more different files, which [[soundtrack-measurements#one-recording-in-different-files|a comparison of all files]] found. <span id="left-and-right-channels"></span><span id="fold-the-likeness-of-the-two-channels-in-every-stereo-soundtrack"></span>In LOCK, ZUFCHO, FOND, CLEAN and SLIM [[soundtrack-measurements#left-and-right-channels|the two channels hold separate sounds]].

<span id="which-were-once-mp3s"></span><span id="soundtracks-once-stored-as-mp3"></span><span id="fold-which-soundtracks-were-once-mp3s-and-how-that-is-known"></span>At least 20 soundtracks, one of them only in part, are proven to have been stored as MP3s before they were uploaded, and five more very likely were. [[soundtrack-measurements#which-were-once-mp3s|The list and the test]] stand on the page of measurements.

<details class="data" markdown="1"><summary>Map of the shared sounds, and the measured links between videos of different names</summary>

::image analysis/soundtracks-page/sound-map.png | Map of the sounds that occur in more than one video or series. A line means that the two share a recording, and not that their whole soundtracks are alike. For the voice, only the main users are shown

- The [[numbered-second-channel|ten numbered videos]] of July 2016 have the soundtracks of ten BRINE videos, with identical audio data.
- FEND 2 and MAX TEND hold the same page of the alphabet at the same place, to within 0.1 seconds (likeness 0.997; the median of five places).
- HOLDOUT and RESET STRANGE YD are the same recording from start to finish, [[test-log-soundtracks#is-holdout-built-from-pieces-and-does-reset-strange-yd-repeat-it|0.073 seconds apart]] (0.989 at seven places).
- [[sqen|SQEN and RESQEN]] are one sound treated in two ways (0.70 to 0.85 as they stand, 0.91 once the difference in filtering is undone).
- ROOT has the sound of LOCUS 12, [[root#made-from-a-youtube-copy|taken from YouTube's copy]].
- SLIM 1 and 3 have [[slim#sound-from-harvest|222 seconds of HARVEST's sound]] on the left side.
- <span id="at-another-speed"></span>DELOCK, REDLOC (1.52 times slower) and HARVEST (REDLOC's sound, a further 2.05 times slower) hold one recording. In HARVEST [[harvest-sound#the-long-recording|all 27 pieces tested]] agree on one place at 2.05 times (26 of 27 in a second program), and 1 to 3 of 27 at 2.00, 2.04 and 2.06 times.
- Shorter pieces recur at other speeds: samples in ⊕BELT, the loop in CLEAN, and the handshake in MOTH and JALVINSACH.

</details>

## Searches of all soundtracks

The page [[sound-searches]] lists 36 searches that went through all or many of the soundtracks held, up to 588 at a time, with the known cases on which each was tried.

| Subject | Found, beyond what was known | Main gap |
| --- | --- | --- |
| The usual voice, or any other speech | Three passages in BROAD, where [[broad#the-passages-that-resemble-a-voice|a voice is unlikely]] | Very faint voices, and voices under loud noise |
| Touch tones, modem, fax, Morse, teletype and television signals | None | The data part of a fast modem or fax page; signals under equally loud sound |
| Computer files, in eight ways, and texts, in four | BRINE, LOCUS, SLIM, CLEAN and ⊕BELT | Compressed files, smooth sounds, and files in formats not tried |
| Held letters and looped words | None | Words under eight characters, and slow loops |
| Shared, repeated or slowed recordings | ⊕RATE begins with the samples and notes of ⊕BROTHER 16, slowed; the DEPTH recording is in BRINE; passages return in 96 of 180 soundtracks | Speeds beyond 20 times, and heavily changed copies |
| Sounds hidden under others, and drawn pictures | None | Soundtracks with one channel. The pictures were looked for by eye, in parts |

A search without a result excludes only what it was shown to find. One search for computer files, tried on files that this project had played as sound, found 18 of 50 ordinary files and none of 30 compressed ones. HULL, BROAD and GOLDEN passed two such searches unnoticed on December 23, 2026, and other methods showed a day later that all three play files. More of the 30 unexplained entries may therefore be files.

Sounds that are not held could not be searched. At most 74,909 videos of the accepted accounts are lost, nearly all of them short clips. Of the disputed series [[second|SECOND]] and [[strand|STRAND]] only seven soundtracks of about 6,000 videos are held. For EL, RIA, LEE, NIL, CAB, MUL and the April 10 series, [[test-log-sound#do-el-ria-lee-nil-cab-or-mul-hold-a-sound-that-was-never-tested|the 19,463 clips held]] have only 55 different soundtracks, all of which were included in the searches.

<details class="data" markdown="1"><summary>Repeated passages, with PORT as an example</summary>

[The large table](/wiki/soundtracks?loops=1#every-series-and-single-video) lists the soundtracks that play a passage more than once. Repetition does not identify a sound, since a music loop, a machine, and a short recording or file played in a loop all repeat.

::image analysis/soundtracks-page/repeats.png | Repeats in [[port|PORT]], which plays one passage of 11 minutes 55 seconds six times. Each rising line is one playing, and a dot marks a piece of eight seconds found again with a likeness of 0.8 or more. The same pieces played backward reach 0.26

</details>

## Open questions <span id="what-remains-unexplained"></span><span id="unidentified-sounds"></span><span id="unexplained-sounds"></span>

- Thirty entries have no explanation, 19 on accepted accounts and 11 on disputed ones. Two of them, DEPTH and 574016, share the DEPTH recording. For most of the others there is no lead beyond the general searches.
- Each of the 24 partly explained entries has an unexplained part, which is a file whose exact copy is not found, or a second sound beside the known one.
- Three sounds that recur have no known source: the handshake, the DEPTH recording and the voice.

::sound analysis/jalvinsach-layers/as-in-the-video-10m00.mp3 | An unexplained sound, JALVINSACH from 10:00, in which two sounds are heard at once, neither of them recognized
::sound analysis/least-known/wingset.mp3 | A second unexplained sound, [[wingset|WINGSET]] from 0:44 to 1:04

<details class="data" markdown="1"><summary>The 30 unexplained entries: what is heard, what is known, and what would settle each</summary>

<span id="unexplained"></span><span id="results-for-single-sounds"></span>"What is heard" is a listener's impression, which is no evidence of what a sound is. The original recording or file would settle any of them, so the last column names only what else would. A dash means that there is no lead. [The large table](/wiki/soundtracks?class=Unexplained#every-series-and-single-video) has a clip of most.

| Sound | What is heard | Known, or tried and excluded | Would settle it |
| --- | --- | --- | --- |
| [[jalvinsach#the-sound|JALVINSACH]] | A low grinding | Two overloaded sounds, 67 and 162 seconds long at their original speed, now separated. Neither is in 567 other soundtracks at the speeds tried | A recording or file with the same sliding tones |
| [[revi|REVI]] | Overloaded tones | One stereo recording, with left and right added together. Not found in 575 other soundtracks | – |
| [[depth#the-recording|DEPTH]], [[574016]] | Low, voice-like sounds | 141 similar events. Not the usual reading, and not recognizably a file | A longer copy without cuts |
| [[brother#sound|BROTHER]] | Distorted noise, different on each side | Its 18 files hold ten recordings. Two of these, in BROTHER 9 and 3, are very likely [[brother#sound|one recording cut in two]], with a pulse every 5.5786 seconds | A recording with the same pulse |
| [[port#the-sound|PORT]] | A sputter, almost musical | One passage, played six times, and 13.6 other seconds at the end. [[test-log-soundtracks#do-other-soundtracks-spell-a-text-as-holdout-does|No repeated pieces]] inside the passage, so it does not spell a text as HOLDOUT does | – |
| [[neo|NEO]] | A quick sputter | 30 seconds slowed 14.9 times. A hum of 50 Hz, the frequency of mains electricity in much of the world, suggests an ordinary recording, but could have been added | A search for the restored 30 seconds at other speeds. Only normal speed was tried |
| [[limit#sounds|LIMIT]] | 27 separate sounds in an hour | The first six return 2,317.2 seconds later with the same timing and a different wave. [[test-log-soundtracks#what-was-done-to-limits-second-copies|No single change explains the difference]] | How the second set was made |
| [[sqen|SQEN and RESQEN]] | A distorted buzz | The wave rests at five heights, as a sum of two overloaded sounds would. Not the proposed song "The Most Beautiful Day", as far as the method reaches | The two sounds separated |
| [[rapid|RAPID]] | 52 seconds of what may be speech | No word was recognized, and [[test-log-sound#do-other-videos-read-the-poem|no two lines of the poem fit]]. The NATO alphabet fits no better than random words | A test of speech that works on so distorted a sound |
| [[diagonal#the-sound|DIAGONAL]] | Loud noise for 3 minutes 30 seconds | It changes in step with 802.109 ticks a second, so it is likely a list played slowly | The sound before it was made too loud |
| [[recover|RECOVER]] | Left: like a stuck record. Right: two tones | Left: one sound of 1.73 seconds, four times. Right: one short wave, very likely the same, repeated 401 and 817 times a second | The source of the wave and of the loop |
| [[upright|UPRIGHT]] | A whistling tone | Nothing shared was found with DELOCK, and no handshake | A search that finds badly distorted copies |
| [[per|PER]] | Gurgling | Not a loop. Likely 9,669 values a second, as a slowed recording or a file has | – |
| [[original-series|Season 12]] | Knocks, scrapes and clicks | [[test-log-soundtracks#season-12s-repeats|Some of the knocks]] are cuts of one recording. [[test-log-soundtracks#do-the-knocks-of-season-12-have-the-voices-gap-or-speech-under-them|None of the 33]] was filtered like the usual voice | The source |
| [[season-15-files|Season 15]], four noises | A steady noise, a buzz, a thump and one more | The buzz, ♐838362, is possibly a file. The noise of ♐832347 repeats in rows of 384 values | A file that matches |
| [[moth#sound|MOTH]] | A hum of 15 seconds, then, from 1:55:00, 11 minutes of noise with sliding lines | The handshake is recognized. The lines are very likely those of a phaser, a sound effect, and [[test-log-soundtracks#what-was-moths-noise-before-the-phaser|the sound before it was very likely plain noise]] | The cause of the turn at 361.8 seconds |
| [[lone|LONE]], [[fold|FOLD]] | Distortion; a buzz, pulses and noise | In both the handshake was overloaded together with another sound: a tone of 1,294 Hz in LONE, a buzz of 123.4 pulses a second in FOLD | The noise beside the handshake |
| [[run#chords|RUN]], [[ddr-done|DDR DONE]] | Noise repeating every 0.75 seconds; static that rises in pitch | RUN has 24 chords under the noise (very likely). Beside this only the handshake is recognized | The song that RUN means |
| [[wingset|WINGSET]] | A scratchy sputter | A beat of 1.911 seconds through the whole sound, as a machine or a rhythm gives, and a tone of 215 Hz | – |
| [[lanyard|LANYARD]], [[bring|BRING]] | A grinding warble; distorted tones and crackle | LANYARD has a bass pulse 90 times a minute. BRING has no steady beat, and its tones were likely overloaded | – |
| [[node|NODE]], [[coef|COEF]], [[diff|DIFF]] | Five short sounds; a loud stream; interference with a beat | Listeners named a music video for NODE and sound effects for COEF and DIFF. COEF's tones move in 25 equal steps to the octave from 3:37 to 4:00 (very likely) | A comparison with the sounds named. None was made |
| [[gen|GEN]] | A low warble | A wave that repeats while its pitch wanders | – |
| [[second|SECOND]], [[strand|STRAND]] | Harsh noise; not described | Seven soundtracks are held. [[test-log-sound#do-the-soundtracks-of-second-and-strand-hold-text-the-handshake-or-a-file|No text, handshake or file was found]]. Two consist of short tones at 124 beats a minute | More of the lost clips |

::image analysis/soundtracks-page/knocks.png | Pitches of the knocks in ♐66735, a video of season 12
::sound analysis/soundtracks-page/knocks.mp3 | The knocks of ♐66735

</details>

<details class="data" markdown="1"><summary>What is still unexplained in the 24 partly explained entries</summary>

A file is settled by a public copy whose bytes match.

| Entry | Unexplained part |
| --- | --- |
| [[lock#the-right-channel|LOCK]] | The file in the right channel |
| [[relock#inserted-silences|RELOCK]] | Which file it is. [[test-log-sound#which-file-is-relocks-sound-and-does-it-hold-pictures|None of 10 GB of files]] matches |
| [[locus#files-in-the-sound|LOCUS]], [[root|ROOT]] | LOCUS: a part of the original sound file that no video plays, and a public copy of the description, one of its three game files. The other two were compared by mnat, and the launcher [[test-log-files#does-the-publishers-own-update-hold-the-launcher-and-the-game-program-of-locus|also by this project]]. ROOT copies LOCUS 12; the program from which the library was taken is unknown |
| [[brine|BRINE]] and the ten numbered videos | The program from which the second library was taken, and the DEPTH recording under the hiss |
| [[fond#sound|FOND]] | The passage of 258.196 seconds in the left channel. It [[test-log-soundtracks#is-fonds-left-channel-data-on-a-clock|follows no clock]], as data sent at a steady rate would, and was not found in 560 other soundtracks |
| [[slim-sound|SLIM]] | Which recording the right side holds, and the noise on the left |
| [[crimp#the-left-channel|CRIMP]] | The left channel |
| [[hull#the-file|HULL]], [[season-15-files|season 15]] (14 noises), [[form|FORM]] | The exact files |
| [[broad#the-layer|BROAD]] | 35% of the sound, and the noise that lies over the known files |
| [[golden#the-sound|GOLDEN]] | Whose log it is, and its date |
| [[sn-brother|⊕BROTHER]], [[rate|⊕RATE]], [[belt#unreal|⊕BELT]] | The source of most samples, and for eight of the eleven soundtracks of ⊕BROTHER whether they are files at all |
| [[harvest-sound#the-two-tone-recordings|HARVEST]] | The recording of low tones |
| [[zufcho|ZUFCHO]] | The voice in the left channel |
| [[brill-49999#the-sound|BRILL 49999]] | Which file the second Unreal file is, and [[brill-49999#what-is-not-explained|what else sounds]] in 153 blocks of the right side. The loud sound on the left is very likely `jfxwebkit.dll` again |
| [[love#two-sounds|LOVE]] | The song. Two overloaded sounds were added together, and have been separated |
| [[retio#sound|RETIO]] | Notes that fall by almost two octaves, a band of noise, and something with a break every 1,853 samples. The record is about a tenth of the sound |
| [[cab|CAB]], [[mul|MUL]] | The origin and purpose of the handshake in some clips |

</details>

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **Grades and lengths, December 26, 2026.** The page called the two programs in LOCK, the file in HULL and all of the notes that ⊕RATE shares with ⊕BROTHER 16 proven. The first two are very likely, and the third is proven for the first 1:28 only. It said that this project had not compared LOYAL with the record, which it has. Lengths in the table were rounded and are now cut off to whole seconds.
- **Number of unexplained sounds.** On December 23, 2026, this page counted 41 of 82 series and videos as unidentified, and after a new division 79 unexplained recordings in 45 entries. There are now 35 in 30 entries. LOCUS, ROOT, SLIM, HULL, BROAD, GOLDEN, RELOCK, ⊕BELT, ⊕BROTHER and ⊕RATE turned out to hold computer files, and HOLDOUT, RESET STRANGE YD, CRIMP and DUAL text. Season 21 was made from DELOCK, as mnat had stated.
- **Silence, December 25, 2026.** CREM and DDR DONE, silent for more than half of their length, were absent from the list of such videos.
- **Counts, December 25, 2026.** The page gave 10 entries with text in one place and 11 in another; 11 is right. It gave 30, 32 and 33 unexplained entries; 30 is right. It gave 34 with unidentified sounds; there are 32. HOLDOUT and RESET STRANGE YD are now also counted among the computer files (20 entries, before 18), and season 21 among the music (8, before 7).
- **BRILL 49999, December 25, 2026.** Most of its noise was called unexplained. Two of the three files played in it are identified. The sound added on the left side was also listed as unexplained; it is very likely one of these two, played backward.
- **JALVINSACH.** Its sound was listed without the handshake. It has the handshake at both ends, slowed 51.4 times.
- **GOLDEN.** It was given as a sound without any text. It holds no *plain* text: the words in the log have two bytes to a letter.
- **RETIO.** It was counted as explained by its song. The record is about a tenth of the sound.
- **♐400074.** The sound of this numbered video was called unidentified. The saved copy has no sound track.

</details>
