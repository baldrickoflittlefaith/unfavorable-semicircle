---
title: The unknown voice
names: [voice, the voice, who is speaking]
order: 3
tags: [speech, voice says letters or numbers, found by the community]
was: [spoken-order]
summary: "A male voice, human or synthetic, is heard reading the alphabet and the digits in one muffled recording of 67 seconds. About 144,000 short videos each played a piece of it, nearly always one letter or digit. This page shows how the recording was recognized and how each piece was identified."
sources: [Unknown_Voice, https://www.reddit.com/r/UnfavorableSemicircle/comments/46syun/, https://www.reddit.com/r/UnfavorableSemicircle/comments/46zwat/, https://www.reddit.com/r/UnfavorableSemicircle/comments/477bau/, https://www.reddit.com/r/UnfavorableSemicircle/comments/478jzw/, https://www.reddit.com/r/UnfavorableSemicircle/comments/47apxi/, https://www.reddit.com/r/UnfavorableSemicircle/comments/48slsm/, https://www.reddit.com/r/UnfavorableSemicircle/comments/4ew1tw/, Original_unnamed_series]
evidence:
  - analysis/unknown-voice-page/check.py | measures the main numbers of this page again, with separate code
  - analysis/unknown-voice-page/check.txt | its results
  - analysis/unknown-voice-page/CHECKS.txt | what was changed in it after the first result
  - analysis/unknown-voice-page/draw.py | the pictures on this page, and the sound of similar letters
  - analysis/unknown-voice-page/claims.tsv | each statement of this page, its source and how it was checked
  - analysis/rapid-words/CHECKS.txt | the search for the voice in RAPID at other speeds
  - analysis/voice-speeds/CHECKS.txt | the search of 164 soundtracks at a quarter to double speed: criteria written first, and the result
  - analysis/letters-pages/facts.txt | the 2016 labels against the corrected ones
  - analysis/letters-pages/count_abc.py | counts the clips of BRILL that say "A, B, C"
  - analysis/letters-pages/count_abc.txt | its results
  - analysis/voice-page/measure.py | where each clip lies in the recording, and which pitches are missing
  - analysis/voice-page/measure.txt | its results
  - analysis/voice-page/draw.py | the sounds of the full reading and of MAX TEND
  - analysis/voice-page/depth_check.txt | the 36 characters against DEPTH, 574016 and RAPID
  - analysis/voice-page/words.txt | the letters spelled in long videos, with scores
  - analysis/transcription/fp.py | sorts the videos by soundtrack
  - analysis/transcription/alpha.py | matches the clips against the full recording
  - transcripts/retranscribed.csv | the corrected transcript, with the old label beside each new one
---
In most of the short videos of Unfavorable Semicircle a man's voice says a single letter or digit. Every such clip that is held was cut from one recording, in which the voice reads A to Z and then 0 to 9:

::sound analysis/voice-page/full-reading.mp3 | The full reading, 67 seconds long, from the video ♐100453, converted to MP3 and otherwise unchanged

A typical video shows one color with a small dot and lasts four seconds:

::video original-series@535348@alone | A clip of the original series in which the voice says "7"

The voice is heard in 45,182 videos of the [[original-series|original series]] (2015 and early 2016), in [[brill|BRILL]], a series of about 40,000 videos, and in six series on [[twitter|Twitter]], namely EL, RIA, LEE, NIL, POINT and [[april-10|that of April 10, 2016]], which repeats characters of NIL. Together about 144,000 such clips were posted, and this project holds 92,166 of them. In 789 of them, all from BRILL, the voice says "A, B, C" instead of one character. Another 749 videos of the original series, each 67 seconds long, play the whole recording.

| Statement | Certainty | Main reason |
| --- | --- | --- |
| All the clips held come from one recording | Proven | [Each fits one place in it](#why-we-say-it-is-one-recording) almost exactly |
| The clips were cut from the recording, and the recording was not assembled from them | Proven for 22 characters, very likely for the other 14 | [Neighboring clips share the same noise](#overlap) |
| The character of each clip is known | Proven for 34 characters, very likely for G and Q | [The place in the reading](#which-sound-is-which), checked by other evidence |
| The pitches between about 1,700 and 4,800 Hz are missing | Proven | [Measured](#why-it-is-hard-to-understand) |
| A program removed them | Very likely | The edges of the gap are too sharp for a microphone |
| The voice read without a break, and belongs to a person and not to a program | Unknown | Not tested |

Whether the characters form a text is examined in [[letters]]. This wiki does not speculate about whose voice it is.

## Evidence for a single recording <span id="why-we-say-it-is-one-recording"></span>

Each character is always the same piece of sound. A person who says "A" twice produces two sounds that differ in detail, whereas the 1,567 videos of the original series and BRILL that say "A" have only five different sound files, and all five are the same sound, saved more than once by YouTube. The other 35 characters have four to six files each, 162 in all.

Each piece is found in the full reading. Each of the 162 files was moved along the recording, and the two waves were compared at every step, with a score of 1 for identical and 0 for unrelated waves [@1]. Every file scores at least 0.996 at its own character. The best score at any other place is 0.88, for M laid over N. The 17,725 clips held from the six series on Twitter were compared in the same way, and each matches one of the 36 characters at 0.976 or better.

::image analysis/unknown-voice-page/map.png | The whole reading, 10.6 seconds to a row, with the sound in gray. Each bar is the piece that one clip of BRILL plays, and continues in the next row if it is cut off. The 14 pale strips mark the moments that two clips share

<span id="overlap"></span>The clips were cut from the long recording. The scores alone would also fit the reverse, 36 separate files joined later to make the long one, but this is excluded by the overlaps between neighboring clips. The clip that says "7" runs on into the pause after the word, and the clip that says "8" starts inside that same pause. For 0.19 seconds both hold the same faint background noise.

::image analysis/unknown-voice-page/shared.png | The moment shared by the clips that say 7 and 8, marked by the gray strip. The lower half enlarges the part of it above the white line, in the recording and in both clips. Each trace is drawn at its own scale, because the noise is far quieter than the voice

Of the 35 pairs of neighbors, 14 overlap by 0.07 to 0.5 seconds. The shared stretch of one clip was compared directly with that of the other, in the original series and in BRILL. The 28 scores lie between 0.81 and 1.00 [@2]. For comparison, each stretch was laid on thousands of places in other pauses, or some hundreds for the pair A and B. In 99 of 100 such places the score was below 0.21, and for most pairs lower still.

An alternative explanation is that 36 separate files were mixed so that their ends overlapped. Each file would then have brought its own noise, and the two clips would not agree with each other. Because they do, this is excluded for the 22 characters in these pairs. The clips of the other 14 characters (C, D, E, F, J, M, N, O, P, V, W, X, 3 and 9) share too little or nothing with a neighbor. They were very likely cut in the same way, but the noise cannot show it.

It is not shown that the man read without a break, because a recording joined from pieces and then cut up again would look the same. Nor is it shown that he is a person, since the output of a speech program could be cut up too. Fiddlerblue, after cleaning the sound of some BRILL videos, [called it](https://www.reddit.com/r/UnfavorableSemicircle/comments/47zuap/) "a human male" and "not a synthesized voice." This is a listener's judgment, and has not been tested.

::evidence analysis/unknown-voice-page/check.txt | the scores of the 162 files and of the 28 overlaps
::evidence analysis/voice-page/measure.txt | the place of every clip. [[test-log-letters#how-the-clips-were-cut-from-the-reading|How to repeat it]]

### Discovery

The Reddit user McSweepyPants [posted a video with the full reading](https://www.reddit.com/r/UnfavorableSemicircle/comments/46syun/) on Reddit on February 21, 2016. Two days later they [wrote](https://www.reddit.com/r/UnfavorableSemicircle/comments/475dyj/) that every video has a snippet "from UFSC's alphabet recordings". On the 24th somebody whose account is now deleted was ["fairly certain that all the other videos are just clips from this one"](https://www.reddit.com/r/UnfavorableSemicircle/comments/477bau/). On the same day MDob [laid a clip from BRILL beside the full alphabet](https://www.reddit.com/r/UnfavorableSemicircle/comments/478jzw/), and it "aligns perfectly" with the letter E.

## Transcription <span id="which-sound-is-which"></span>

The sound is so muffled that several characters can hardly be told apart by ear:

::sound analysis/unknown-voice-page/alike.mp3 | Four groups of characters that listeners confused, C, G, Z, then T, P, then 8, H, then 2, Q, cut from the reading and joined by this project

Each clip has a known place in the reading, however, and the place identifies the character: the second is B, and the 27th is 0. All 36 can be heard in [the full reading](/wiki/sound-viewer#clip/original-series/100453&f=0-8000) in the sound viewer.

### Earlier transcripts

Two minutes after MDob's comparison, in another thread, Lamdba [suggested](https://www.reddit.com/r/UnfavorableSemicircle/comments/47apxi/) that the alphabet "would act as a key." In March Tomas F (tomasfra) [sorted the soundtracks by computer](https://www.reddit.com/r/UnfavorableSemicircle/comments/48slsm/), found about 275 different ones, and wrote most of them down by ear. In April, for the Twitter series [[nil|NIL]], they [checked the muffled ones](https://www.reddit.com/r/UnfavorableSemicircle/comments/4ew1tw/) against the full alphabet.

### Method

1. Take a checksum of the soundtrack of each video of the original series and BRILL. A checksum is a short code calculated from a file, and videos with the same checksum have the same sound, bit for bit. The 77,417 videos have 262 different soundtracks, noises and silences included.
2. Compare the sounds with each other and group those that score above 0.96.
3. Slide one sound of each group along the full reading and note the place of the best score.
4. Number the 36 places found in order of time: the first is A, the last is 9.
5. Give that character to every video with one of those checksums.

The method relies neither on hearing nor on a guess at a word. The program [[repeat#letters-from-the-voice|`voice.py`]] does the same for nine short videos and names the character in each, in about 3 seconds after the download.

### Accuracy

- **Repeat of the matching.** Two separate programs took each of the 162 one-character files, found its best place again, and compared the result with the transcript. All 162 agree [@1]. They cover 73,554 videos.
- **Another video.** [[n-brill|N* BRILL]] is the start of BRILL joined into one video. 4,983 of its characters were read from that sound and compared with the single videos, and all agree. This confirms which video has which sound, but not the names of the sounds, because the same reading was used.

<span id="order-of-the-reading"></span>The method assumes that he read A to Z and then 0 to 9. Three observations test this order:

- **Labels made by ear.** The labels of 2016 do not depend on the order. For 26 of the 36 characters they are always the same as the place gives, and for another seven in part. Only B, G and Q were never heard as such.
- **A word.** B is confirmed by a longer video, [listed below](#where-else-it-speaks), that spells FREEBIRD3.
- **The order of the sound files.** For five Twitter series [[posting-machine#random-numbers|a random number generator]] selected the sound of each clip. The program had a list of sound files, numbered from 0, and the generator gave a number from this list. The numbers can be calculated today and compared with the sounds that are heard. In LEE and NIL, the two compared here, every number goes with one sound, apart from one clip in 11,935. The reading has the letters first and the digits last, whereas the list has the digits first: files 0 to 9 hold the last ten sounds of the reading, which are the digits, and files 10 to 35 the first 26, which are the letters, each group in the order of the reading. Computers sort file names in this way, digits before letters, if each file is named after its character.

G and Q are therefore very likely. No listener recognized them, but the seventh sound of the reading is also the seventh letter file, and the seventeenth sound the seventeenth. The alternative explanation is that somebody numbered the files by their place in the reading, with the digits moved to the front. The list would then say nothing new about these two. This explanation fits less well: in EL and RIA the list has a 37th file, which stands between P and Q. An added file is expected at the end of a numbered list, but anywhere in a list sorted by name.

The transcript has no known error in a letter. An error would affect every video that has the same sound file. One video, ♐400074, has no soundtrack in the saved copy, and its character is unknown. The noises and silences of the original series, in 2,327 videos, keep the descriptions given by ear in 2016 with a few corrections.

### Corrections to the older transcript

In the new transcript 9,595 labels were changed and 11,542 blanks filled [@3]. In the 62,474 one-character videos that had a label, 52,911 were right, or 85%. The errors are confusions of similar sounds.

<details class="data" markdown="1"><summary>The ten characters whose labels were wrong in some or all videos</summary>

| Character | Labels given in 2016, with the number of videos |
| --- | --- |
| B | C 546, E 544 |
| G | C 1,062, Z 252 |
| H | 8 1,046, H 195 |
| N | M 602, N 487 |
| P | T 1,096, P 276 |
| Q | 2 1,094 |
| U | G 1,132, U 233 |
| V | V 840, Z 532 |
| Z | G 1,098, Z 512 |
| 3 | 3 1,324, Q 559 |

</details>

::evidence transcripts/retranscribed.csv | every video's character, with the old label beside it

### The 37th sound

One more sound is used about as often as any single character. In the original series it is the whole reading, and in BRILL it is "A, B, C": [[test-log-letters#how-the-clips-were-cut-from-the-reading|the first five seconds of the reading]], cut off where the video ends. Both series therefore likely used the same 37 sound files. Two later series on Twitter, EL and RIA, also [[posting-machine#random-numbers|drew from 37 files]], but the content of the 37th is not known there. In transcripts on this wiki it is written `*`.

## The missing band of pitches <span id="why-it-is-hard-to-understand"></span>

Part of the sound is absent. In the picture below, time runs from left to right, low pitches are at the bottom, and brighter means louder. Between about 1,700 and 4,800 Hz there is almost nothing, and much of what separates one consonant from another lies in that range.

::image analysis/unknown-voice-page/gap.png | Spectrogram of the first eleven seconds of the reading, A to F. The dark band between 1,700 and 4,800 Hz runs through all of it, apart from a click in C

There is sound again above the gap: a hiss that rises and falls with the voice, seen as bright columns, and fainter noise in the pauses. It does not make the speech clearer. In ordinary speech the hiss of an S is strong up there and a vowel is weak. Here the vowels are strong, and the loudest part of S above the gap is 6 decibels weaker than that of A.

MDob [noticed the sound above the gap](https://www.reddit.com/r/UnfavorableSemicircle/comments/478jzw/) on February 24, 2016. crackedMagnet gave the argument about the microphone on January 22, 2022: "[No way a bad mic cuts an eq cut this heavy](https://discord.com/channels/193619269794267137/193619269794267137/934303586702213262)." ben's fractals, on Discord, described the gap itself. They put it at 1.6 to 4.9 kHz, and thought that the middle had been removed with an audio editor's "spectral delete" command.

The gap was very likely made by a program, because its edges are sharp. At the lower edge the level falls by 26 decibels, to about one four-hundredth of the power, between 1,640 and 1,730 Hz. At the upper edge it rises by 23 decibels between 4,780 and 4,845 Hz [@2]. Two other explanations fit less well:

- A poor microphone loses pitches gradually, not within a tenth of an octave.
- Compression by YouTube would have damaged other soundtracks in the same way. [[test-log-sound#which-other-soundtracks-have-the-voices-gap|A search of 152 long ones]] found no other speech with this gap [@4], although few of them hold speech. The stronger evidence is a clip of EL, which was posted on Twitter and has the gap with the same edges.

A recording program or a compressed format that the maker used before posting would fit as well as an audio editor. Which program it was, and whether the gap was intended, is therefore unknown.

The community's page suggests a rudimentary microphone, such as a webcam's, for which the gap is evidence neither way. alex_bass_guy had [said this of DEPTH](https://www.reddit.com/r/UnfavorableSemicircle/comments/4tcylo/) in July 2016, and thought that the earlier letters were recorded with a better one. onetrickbaloneypony [heard a British accent](https://www.reddit.com/r/UnfavorableSemicircle/comments/475dyj/), "or at least not American," on February 23, 2016. hrnnnn later [took "zee"](https://www.reddit.com/r/UnfavorableSemicircle/comments/4b3y3r/), as Z is said in the recording, for a sign of an American. The question has not been settled.

## Other videos with the voice <span id="where-else-it-speaks"></span>

A few longer videos use the same clips to spell words or numbers:

::sound analysis/voice-page/freebird3.mp3 | The start of MAX TEND, where the clips spell FREEBIRD3, converted to MP3 and otherwise unchanged

In the table, the first figure is the score of the character named, on the same scale as above, and the second is the best score of any other character. Only pitches below 2,000 Hz were compared. Other sounds cover the voice in several of these videos and lower its score, so the distance between the two figures counts for more than the first alone. In every row with scores, the character named is the best of the 36 at each place. The characters are proven, except the "I" of DELOCK and the 0 and the three 9s of BRILL 49999, which are very likely.

| Video | Characters spoken | Scores and remarks |
| --- | --- | --- |
| [[max-tend|MAX TEND]] | F R E E B I R D 3 | 0.96 to 1.00, against 0.58 to 0.81 |
| [[nameless|A video with no name]] | 1 0 X 1 0 | 0.97 to 0.99, against 0.31 to 0.76 |
| [[lock|LOCK]] | L O C K | 0.90 to 0.93, against 0.55 to 0.63, in the right channel |
| [[delock|DELOCK]] | I A M N O T H | 0.83 to 0.99, against 0.52 to 0.87. The "I" is weaker: 0.53 against 0.32 |
| [[redloc|REDLOC]] | R E D L O C K | 0.61 to 0.83, against 0.37 to 0.67. |
| [[brill-49999|BRILL 49999]], 22 minutes long | 0 4 9 9 9, at three places. The title has one 9 more | The 4 is proven, the 0 and the three 9s very likely. [[test-log-soundtracks#are-the-shifts-of-the-offset-in-brill-49999-joins-and-is-the-voice-copied-with-its-background|The three places]] are very likely one recording and two copies, so they do not confirm one another. [[brill-49999#the-sound|Every position]] |
| [[harvest-sound#the-voice-and-other-sounds|HARVEST]] | G, then C twelve times, and once the whole reading | G 0.90, against 0.63. C 0.59 to 0.82, against 0.38 to 0.56. A thirteenth C is uncertain |
| [[zufcho|ZUFCHO]] | E, in the right channel only | 0.99, against 0.82. The left channel has a different voice |
| [[n-brill|N* BRILL]] | The start of BRILL, joined into one video | 4,983 characters were compared with BRILL's, and all agree |
| [[sern|SERN]] | G U O E N 3 S | Reported by the community. Its sound is not held here |

::evidence analysis/voice-page/words.txt | the time of each letter, and its scores

The community's list of videos with this voice has three more. The voice was not found in them:

- [[mul|MUL]], a Twitter series, has bursts of static that [[sequence|take the voice's place]].
- [[rapid|RAPID]] has loud, distorted strokes with short events between them. Whether any of it is speech is undecided. None of the 36 characters was found [[test-log-sound#are-there-single-words-between-rapids-strokes-and-are-they-the-usual-voices|at a quarter to four times the normal speed]]. Up to twice the speed, the test would have found most characters that were somewhat louder than the sound around them, but fainter ones could have been missed.
- [[depth|DEPTH]], a Twitter series, has sounds cut from another recording, parts of which also lie under the hiss in [[brine#the-recording-under-the-hiss|BRINE]]. None of its 100 sounds matches any of the 36 characters at normal speed. The best scores 0.43, whereas the criterion set for a match was 0.85, as nothing covers these sounds. The tests could not settle whether it is a voice at all.

In [[crem|CREM]] a voice very likely reads [[poem|a poem]]. The Reddit user thisiss [took it for this one in 2016](https://www.reddit.com/r/UnfavorableSemicircle/comments/4xlcay/), which could not be determined.

[[test-log-sound#the-voice-in-other-long-videos|The other long soundtracks]] were searched for the 36 characters at normal speed [@5]. [[test-log-sound#does-the-usual-voice-speak-in-a-long-soundtrack-at-another-speed|A second search, at a quarter to double speed]], covered 164 soundtracks and found no new word. It found 91 of 100 words that this project had laid into them as loud as the sound around them. The same man saying anything else would not have been recognized. [[test-log-sound#do-the-soundtracks-hold-short-texts-or-single-words|A search for short texts stored as numbers]] in 387 soundtracks did not include the spoken clips.

## Dates of use <span id="when-it-appears"></span>

The first 1,247 videos, on April 5, 2015, are silent. The voice starts on April 7, and by the end of that day has used all 36 characters. In four runs it says only 0 and 1: on April 13, on April 17, from May 27 to 28 (season 9), and on May 28 and 29 (season 10). McSweepyPants [reported the May runs](https://www.reddit.com/r/UnfavorableSemicircle/comments/46zwat/), called them Logic, and mentioned a similar run in April. The community's page says that the voice kept mostly to 0 and 1 until June, but 17,991 of the 30,707 characters before June 12 are something else. The characters of each season are given in the [[original-series#every-season|season table]].

After the original series the voice continued in BRILL in February 2016, then on Twitter in [[el|EL]], [[ria|RIA]], [[lee|LEE]], [[april-10|the April 10 clips]] and NIL. The last long run was [[point|POINT]], from January 29 to February 13, 2017.

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **Clips that say "A, B, C".** An earlier version counted 786. Three clips of BRILL on the second channel were missing, and 789 is right.
- **The noise shared by two clips.** An earlier version gave scores of 0.31 to 1.00 and explained the low ones by compression. This was wrong, because the clips had been laid on each other to a whole sample only, which spoils the comparison of hiss. The scores are 0.81 to 1.00.
- **G and Q.** An earlier version stated that they rest on the order of the reading alone. This was incomplete, because the order of the sound files supports them too.
- **The first days.** An earlier version stated that the voice uses every character from the beginning. This was wrong, because the first run with the voice, of 147 clips, lacks E. The second, on the same day, has all 36.
- **RAPID.** An earlier version called its sound badly distorted speech. Whether it is speech is undecided.
- **The lower edge of the gap.** An earlier version gave a fall of 19 decibels. The fall is 26, because the first measurement joined separate pieces of the reading, which blurs the edge.

</details>
