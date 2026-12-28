---
title: Text played as sound
order: 5
shows: Text files, opened as if they were recordings
texts: {quot: "\"Estab Discon\", about 300 times", fend: "The poem in five videos, the alphabet in six", fond: "The poem and the alphabet", max-tend: "The poem and the alphabet", clean: "\"stabilitory\" and \"hold\", repeated; a list of characters on the left", dual: "\"THERE IS ALWAYS MORE\"", cullet: "Its own colors, as numbers"}
summary: "The soundtracks of these videos are text files played as sound. FEND, FOND and MAX TEND hold a poem, DUAL one sentence, CLEAN and QUOT repeat a few words, and CULLET holds its own picture as a list of numbers. The page gives a method for recognizing and reading such a sound."
also: {sound: }
tags: [text in the sound, the poem, found by this project, first published by mnat, method]
evidence:
  - analysis/poem-page/read_poem.py | reads the poem out of FEND, FOND and MAX TEND
  - analysis/text-pages/clean_breaks.py | reads CLEAN
  - analysis/sound-files/cullet_read.py | reads CULLET
  - analysis/text-pages/levels.txt | the resting level of each sound
  - analysis/sound-files/onesided.py | the search for other sounds on one side of the middle
  - analysis/sound-files/golden/wg.txt | the attempt to read GOLDEN, with CULLET as the control
  - analysis/text-pages/figures.py | draws the plan of the soundtracks
  - analysis/diagrams-words/text_wave.py | draws the word "moon" as a wave
---
Seven videos and series have a soundtrack of throbs, clicks and hums that is plain text, opened as if it were a recording. The text can be read back from the sound. This project did so for six of them on December 23, 2026, and mnat published the text of the seventh, DUAL, on December 24[@dual-9]. [[audio-composites#how-a-file-becomes-sound|Files and pictures in sound]] explains how any file becomes sound and lists the other kinds of file. CRIMP, which spells one word in pulses, is counted as an eighth case on [[audio-composites|the page of all files]].

::family

## Principle <span id="how-it-works"></span>

A computer stores each character of plain text as a number from 0 to 255, called a byte. Opened as sound, each byte becomes the height of the wave at one moment, so every character is one step of the wave. One word of [[poem|the poem]] in FEND's sound looks as follows:

::image analysis/diagrams-words/text-wave.png | The word "moon" in the wave of FEND 12, at 4:43. The dots are the ten characters. The curve between them comes from saving the sound at an ordinary speed

Byte 128 is the middle of the wave. The height is (byte − 128) ÷ 128, on a scale from −1 to 1. The numbers are those of [ASCII](https://en.wikipedia.org/wiki/ASCII), the common code for plain text:

| Character | Byte | Height |
| --- | --- | --- |
| Line end | 13 and 10 | −0.90 and −0.92 |
| Space | 32 | −0.75 |
| Comma, period | 44, 46 | −0.66, −0.64 |
| 0 to 9 | 48 to 57 | −0.63 to −0.55 |
| A to Z | 65 to 90 | −0.49 to −0.30 |
| a to z | 97 to 122 | −0.24 to −0.05 |

In six of the seven the text was played at 100 to 400 characters a second, where an ordinary sound has 44,100 heights a second. At 100 a second the sound holds no pitch above 50 Hz, near the lower limit of hearing, and is heard as faint throbs and clicks. At 300 a second the limit is 150 Hz, a low hum. DUAL is slower still: 17.64 characters a second in its noise, and one letter held for 1.5 to 2.3 seconds in its quiet parts.

## The members compared

::image analysis/text-pages/plan.png | Places of the text in FEND, FOND and MAX TEND, each about 28 minutes long. Their four soundtracks with text hold only two different pages. Nine FEND videos, sound A, have [[fend#sound-a|two seconds of faint noise]] and then silence

| Member | Channel | Characters a second | Rests at | Arrangement |
| --- | --- | --- | --- | --- |
| [[fend|FEND]], 6 videos | The only one | 100 | −0.755 | Alphabet, 236 to a row, mostly blank |
| FEND, 5 videos | The only one | 100 | −0.732 | Poem, 236 to a row, mostly blank |
| [[fond|FOND]], 8 videos | Right | 100 | −0.695 | Alphabet, poem, alphabet twice more |
| [[max-tend|MAX TEND]] | The only one | 100 | −0.331 | The same as FOND at 0.476 of the volume |
| [[clean|CLEAN]], 8 videos | Right | 300 | No single level | Words without spaces, 21 characters to a round |
| CLEAN, 8 videos | Left | 50,000, 12,500, 3,125, 781 and 100; 195 in CLEAN 1 | Near −1 | [[clean#the-left-channel|The characters of MS-DOS]], one to a line |
| [[dual#the-sentence-in-the-sound|DUAL]], 10 videos with one soundtrack | Both, alike | 17.64 in the noise. In the quiet parts each letter is held for 1.5 to 2.3 seconds | No single level | One sentence, with spaces in the noise and without them in the quiet parts |
| [[cullet|CULLET]] | The only one | 300 | No single level | One line of three numbers for each frame |
| [[quot|QUOT]] | The only one | 400, of which every fourth is heard | About 0. The offset was lost when the video was saved | "Estab Discon" about 300 times, in lines of one or more copies |

"Rests at" is the middle value of the wave, its median[@1]. A blank page rests at the height of a space.

FEND, FOND and MAX TEND were posted within seven weeks in 2016 and use the same two pages. CLEAN followed in November 2016, on the same channel. QUOT is older, from February 2016, and the only one on the first channel. DUAL is of March 2017. CULLET was posted in June 2017 on the [[ot-channel|OT channel]], with CLEAN's speed. The shared method does not show that one person made them all.

<span id="other-ways-of-storing-text"></span>Two other ways of storing text are not counted in this family, because no text file is shown to have been opened as sound. The right channel of [[crimp#the-word-list|CRIMP]], of November 2016, spells the word LIST four times and begins it again. The height of a pulse is the byte of a letter, and each letter lasts 50 pulses. The bytes are proven. Between the pulses the sound rests at 11.5, the middle of the two characters of a line end (13 and 10), so they very likely came from a text file.

[[holdout|HOLDOUT]] and [[reset-strange-yd|RESET STRANGE YD]], of 2017, are proven to hold the poem too. There each character is represented by [[holdout#the-poem-in-the-noise|one second of noise]], a different noise for each.

## Procedure

This method is for a sound of unknown content. Each step names its result for known cases, so that a trial on them shows whether it is done correctly.

1. **Separate the channels.** Decode each side to plain numbers from −1 to 1: `ffmpeg -i VIDEO -af "pan=mono|c0=c1" -f f32le right.raw`, with `c0=c0` for the left. A mix of both hides the text: FOND's left side is 4.6 times stronger than its right. The videos are [[downloading|public]].
2. **Measure where the wave lies.** Letters, digits and common marks have no byte above 127, so the wave stays below the middle. In CULLET none of it lies above. In CLEAN 2.3% does, because of the ripples between characters. In the poem page 0.8 to 1.0% does, because it has a few special symbols, which are stored as bytes above 127.
3. **Find the highest pitch.** Text at a rate of R characters a second holds nothing above R ÷ 2. The sound breaks off a little lower, at about 95% of that: near 47 Hz in FEND and 143 Hz in CLEAN. Twice the break, divided by 0.95, gives the rate.
4. **Make the rate exact.** Regular marks or a repeating pattern show it. The alphabet page has 35 marks, each 236 characters after the last. The distance divided by 236 is 441.0001 samples to a character, so the rate is 44,100 ÷ 441 = 100. CLEAN's characters stay on a grid of 147 samples for the whole 16 minutes.
5. **Find the sampling instant.** With R characters a second there are 44,100 ÷ R places to start: 441 in FEND, 147 in CLEAN. All of them are tried. The right one leaves the least unexplained, or gives values nearest to whole numbers.
6. **Remove the smear.** Because the highest pitches are missing, a character arrives as a peak with ripples. At *k* characters from its center the shape has the height *f* × sinc(*f* × *k*), where sinc(*x*) is sin(π*x*) ÷ π*x* and *f* is near 0.95. In text with blanks, the marks are found and subtracted one by one ([[poem-extraction#step-4|step 4 of the poem's procedure]]). In dense text the characters are solved together ([[clean#reading-procedure|CLEAN's steps 4 and 7]]).
7. **Set the scale.** If the volume was not changed, byte = 128 + 128 × height. CLEAN needs less than 0.3 of correction. FEND, FOND and MAX TEND were changed, and need two known levels: the blank, which is 32, and silence, which is 128. On the poem page the blank is [[poem-extraction#three-places|stored as 35]]; counting from it as 32 gives the letters as meant.
8. **Round and look up.** Each value becomes the nearest whole number, and that number a character of the ASCII code.

QUOT needs two additions. Its sound was saved in the format [Opus](https://en.wikipedia.org/wiki/Opus_(audio_format)), whose encoder removes the offset and the slowest movements, so that step 2 fails, with an average of −0.001. The encoder's filter is known and was undone first. The scale was then set by the clipped tops of the wave, which lie at full height. The values give only every fourth character, because four bytes made one height, and [[quot#sound|the phrase was worked out from those]][@4].

### Tests of a reading

A result that resembles words is not sufficient evidence. The following tests were used, with the values that a true reading gave. The unit is one step, the distance between two neighboring letters:

| Test | True reading | Without text |
| --- | --- | --- |
| Typical distance of a value from the nearest whole number. Meaningless numbers give 0.289 | 0.145 in the poem | 0.289 |
| Typical difference between the sound and the wave of the text read | 0.15 in CULLET, 0.24 in CULLET with a simpler method | 0.88 to 0.98 in GOLDEN with the simpler method |
| The words against the same letters in random order | CLEAN's words miss the values by 1.76 | The best of 3,000 orders misses by 7.87 |
| Characters not used in setting the scale | The ten digits of the alphabet page, within 1.1 | No fixed value |
| Known text hidden from the program | 18 of 23 characters returned in CLEAN, the others one step off | Not applicable |

The first test alone is not sufficient: if every value is exactly one too high, every letter is read as the next one.

### False alarms

- **An off-center wave.** [[golden|GOLDEN]] averages −0.66 and [[hull|HULL]] −0.82, as text could, and neither is plain text. GOLDEN is [[test-log-files#what-is-under-the-repeated-pieces-of-goldens-sound|a Windows event log]], and HULL [[hull#the-sound|a Blueprint of the Unreal Engine 4]]. GOLDEN has 3.5% of its wave above the middle and rests at the very bottom, byte 0. Fitted as text at rates from 100 to 900 a second, it leaves 0.88 to 0.98 of a step unexplained, where CULLET leaves 0.24[@2]. [[dc-offset|Off-center sound]] sorts the cases.
- **A low limit of pitch.** Any sound with little treble has such a limit. It counts as evidence only if the strength falls suddenly: by 34 dB between 46 and 49 Hz in FEND 12.
- **Regular clicks.** A musical beat has them as well. In text, however, their distance is a whole number of characters.
- **A ripple that mirrors itself.** The format in which YouTube stores sound [[fend#sound-a|makes such patterns]] out of single clicks.
- **Data that is not text.** [[audio-composites#other-videos|Other kinds of file]] played as sound also give fixed steps, but are not confined to the bytes of text.

### Limits

Four searches of the soundtracks held found CLEAN and no further text. The first missed the word in CRIMP and QUOT, and the fourth missed DUAL's sentence. The fourth read CLEAN's words without being told where they are, and 31 of 35 planted texts of 30 characters, alone in a quiet place and with smoothed steps.

| Search | Soundtracks | Looked for | Could miss |
| --- | --- | --- | --- |
| First, by a rule set beforehand | Those held | A wave with at least half of its loud stretches on one side of the middle | Text moved back to the middle, as in QUOT; text under a louder sound in the same channel, or mostly of special symbols |
| [[test-log-sound#is-there-more-written-text-under-or-inside-the-soundtracks|Second]][@5] | 561 | The order of letters in English, at any loudness and in the difference between left and right | Texts of fewer than 200 characters, under loud sound, or without spaces |
| [[test-log-sound#do-other-soundtracks-hold-held-letters-or-short-looped-words|Third]][@6] | 387 | Letters held as steady levels, as in DUAL, and words in a loop, as in CLEAN | Words of fewer than 8 characters, and slow loops |
| [[test-log-sound#do-the-soundtracks-hold-short-texts-or-single-words|Fourth]][@7] | 387 | Texts of 15 to 200 characters, and single long words | Texts beside or under another sound |

## Evidence for each member <span id="how-we-know"></span>

- **Proven.** [[fend|FEND]] holds the alphabet in one of its three sounds and [[poem|the poem]] in another. The program, which is given none of the poem's words, reads 565 of its 570 letters and punctuation marks[@poem-3], and [[poem-extraction#presence-of-the-poem|a second, separately written program]] agrees.
- **Proven.** [[fond|FOND]] holds the same alphabet and poem, in its right channel. This copy was encoded separately, and gives the same text.
- **Proven.** [[max-tend|MAX TEND]] holds the same file as FOND, played more quietly. It can be read by itself.
- **Proven.** [[dual#the-sentence-in-the-sound|DUAL]] spells "THERE IS ALWAYS MORE" in the quiet parts of its sound, one letter for about two seconds, and the loud noise between them is the same sentence played faster. mnat found both, and this project confirmed them with [[test-log-sound#does-duals-sound-spell-a-sentence|a program of its own]].
- **Proven.** [[clean|CLEAN]] repeats "stabilitory" and "hold" in its right channel, after the word "GREET" at the start, with "testing" every 6.8 seconds and "no_results" every 47[@3]. All eight videos give the same letters.
- **Proven.** [[quot|QUOT]] says "Estab Discon" about 300 times. Its text ran at 400 characters a second, and the sound keeps every fourth one, so the phrase was [[quot#sound|worked out from the letters that remain]].
- **Proven.** [[cullet|CULLET]] lists its own colors, one line for each frame. About 96% of the lines match the video closely[@cullet-1].

## Related sounds <span id="close-to-the-family"></span>

[[crem|CREM]] very likely reads lines 7 to 12 of the poem aloud, and likely lines 1 to 6 before them. [[sequence|CAB and MUL]] also spell a word, in bursts of static that stand for ones and zeros. On the disputed third channel text was [[hidden-text|stored in colors]].

## Credits <span id="earlier-work"></span>

ben's fractals found in February 2026 that FEND's sound had been raised from a very low sample rate, and N25_CT13 suggested that one of its sounds was an alphabet. N25_CT13 had also suspected data in CULLET's sound in November 2025.

The text found in all the videos is listed under [[words-found|Hidden words and texts]].
