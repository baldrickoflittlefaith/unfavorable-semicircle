---
title: Files and pictures in sound
order: 6
tags: [computer file as sound, game file, found by the community, method, interactive]
summary: "The soundtracks of 24 Unfavorable Semicircle videos and series are computer files or texts, played wholly or in part as if they were sound: Windows programs, files of a game engine, JPEG pictures, poems and word lists. The page follows one file from the sound back to its bytes, lists every case with its coding and the number of bytes played, and explains what survives YouTube's compression."
sources: [audio_composites, Hearthstone]
evidence:
  - analysis/audio-composites-page/claims.tsv | every statement of this page and how it was checked, December 25, 2026
  - analysis/audio-composites-page/fire.py | the worked example, the copies slowed and compressed by this project, and two drawings
  - analysis/audio-composites-page/fire.txt | its results
  - analysis/audio-composites-page/share.py | draws which part of each file is played
  - analysis/audio-composites-page/share.txt | the bytes played of nine files
  - analysis/fresh-reader/file_as_sound_by_hand.py | the fire effect, read from the words of an earlier version of this page alone
  - analysis/fresh-reader/file_as_sound_by_hand.txt | its results
  - analysis/fresh-reader/file_as_sound_icon_by_hand.py | LOCK's icon, drawn from the words of that version alone
  - analysis/fresh-reader/file_as_sound_icon_by_hand.txt | its results
  - analysis/audio-lists/wave_to_bytes.py | draws the sentence in LOCUS 2 from the video
  - analysis/audio-lists/wave_to_bytes.txt | how far the wave of the video lies from the heights of the file
  - analysis/audio-lists/count_cases.py | counts the cases in the table
  - analysis/files-as-sound/locus_steps.txt | the sentence in LOCUS 2 step by step, and the test on the WAV header
  - analysis/files-as-sound/locus_steps.py | the script for that
  - analysis/files-as-sound/three_readings.py | draws the twelve bytes as text, sound and grays
  - analysis/lock-sound-page/walk/slow_or_fast.txt | what slowing and compression do to the bytes of a program
  - analysis/lock-silences/CHECKS.txt | the silences and the probable size of the file in LOCK's right channel
  - analysis/brine-cef/line.txt | the places of BRINE's sound in its two libraries
  - analysis/brill-blocks/placed.tsv | the places of BRILL 49999's sound in `jfxwebkit.dll`
  - analysis/locus-values/CHECKS.txt | how LOCUS's files were read
  - analysis/season15/ue4/clips.py | the number formats in which five season 15 noises were read
  - analysis/season15/files/same_file.txt | one JPEG in two number formats
  - analysis/sound-pages/lock.txt | the width of the first icon, measured again with separate code
  - analysis/sound-pages/draw.py | draws LOCK's icon
  - analysis/sound-pictures-page/pictures.txt | the widths of LOCK's pictures
  - analysis/lock-icons/lead_check.txt | 40 stretches of Doom 3's program looked for in LOCK's sound
  - sources/community-wiki/docs/audio_composites_LOCK_left.zip | scripts by Elbe, a member of the community, that draw LOCK's icons
  - lock-audio-composites/left-channel-icon-256-and-192-wide.png | an earlier drawing of the icons
  - lock-audio-composites/left-channel-cube-146-and-ball-156-wide.png | an earlier drawing of the cube and ball
---
Any computer file can be played as sound. The result is usually a buzz, a hiss or a row of clicks, in which the file can be recognized with the right method. In 24 videos and series of Unfavorable Semicircle the sound was made in this way, wholly or in part. Sixteen of them play files such as programs and pictures, and eight play written text. The identification as a file or text is proven in {count:files-proven|words}, in LOCK only for the pictures stored in its program, and very likely in RELOCK, HARVEST, SLIM, HOLDOUT and ⊕BROTHER[@1].

| Subject | Result |
| --- | --- |
| [The files](#known-cases) | Thirteen are known by name, among them the programs of Hearthstone and Doom 3, three browser engines and a fire effect. The others are known only by their kind or their text |
| [The amount played](#known-cases) | From 9% (`jfxwebkit.dll`) to the whole, in nine files measured. Of `Hearthstone.exe` it is 21%, and of `DOOM3.exe` 41%[@2] |
| [The coding](#the-program-that-may-have-been-used) | Mostly one byte for each height of the wave. Seven codings were found, and one window of the sound editor Audacity offers all seven |
| [Survival of the compression](#survival) | Most files were slowed, which moves them to low pitches that compression keeps. The bytes return with small errors, so that a file can be recognized but not restored |

## How a file becomes sound

A file is a list of **bytes**, numbers from 0 to 255, whose meaning depends on the program that opens the file. A text editor shows 97 as the letter a. In the simplest kind of digital sound, each byte is the height of the wave at one moment, called a **value** here, with 128 as the middle.

::image analysis/files-as-sound/three-readings.png | The same twelve bytes, the text of [[quot|QUOT]], read in three ways, as calculated from the bytes and not measured from a video

::bytes Moon, 42 | The conversion of any text into its bytes, shown as heights from −1 to 1, then as characters, bytes and grays. The sound is played at 100 characters a second at first; the speed can be changed. The buzz comes from the sharp steps, which are smoothed in the videos

A file that is not a recording does not state how it is to be played. Two settings must be chosen: the speed, which is the number of bytes played each second, and the [coding](#the-program-that-may-have-been-used), the rule by which bytes become heights. The free program [ffmpeg](https://ffmpeg.org/) plays any file. The following command takes every byte of `FILE` as one height, 8,000 a second:

```
ffmpeg -f u8 -ar 8000 -ac 1 -i FILE sound.wav
```

## A worked example: the fire effect <span id="worked-example"></span><span id="a-worked-example-from-the-wave-to-the-bytes"></span>

The noise of ♐917263, a video of [[season-15-files|season 15]], is the file `Blueprint_Effect_Fire.uasset`, a flame effect of 8,332 bytes supplied with the game engine Unreal Engine. The genuine file [[repeat#a-computer-file-from-noise|is public]], so every step can be checked.

::sound analysis/soundtracks-page/file.mp3 | The harsh noise of ♐917263, left channel, reduced to a quarter of its level

1. **The speed is measured.** The noise has almost no pitch above 2,500 Hz, vibrations a second. A sound of *R* values a second holds none above *R* ÷ 2, so each of the two channels has 5,000 values a second.
2. **The place of each byte is calculated.** The bytes go to the left and the right channel in turn. Byte *n*, counted from 0, is therefore heard at 0.03161 + *m* ÷ 5,000 seconds, where *m* is *n* ÷ 2 without its remainder. Even bytes are on the left and odd ones on the right. The start was found by moving the file along the sound until the two agreed best.
3. **One height is read.** Byte 593 is odd, and *m* is 296, so it is heard on the right at 0.03161 + 0.0592 = 0.09081 seconds. The wave there stands at −0.52, on a scale from −1 to 1. It was interpolated from the nearest of the video's 44,100 samples a second.
4. **The height becomes a byte.** 128 + 128 × (−0.52) gives 62 with the unrounded height. The file has 66, the letter B, which would stand at (66 − 128) ÷ 128 = −0.48.
5. **The next bytes give the name.** The heights from byte 593 on follow `Blueprint_Effect_Fire`. Four bytes earlier stands its length: 21 letters and a closing zero, 22 in all.

::image analysis/audio-composites-page/fire-word.png | The name in the sound, over 0.002 seconds. The wave is gray, the rings are the heights calculated from the file, and the white dots are the heights read. The level lines are 0

| Byte number | In the file | Channel | Height expected | Height heard | Byte read |
| --- | --- | --- | --- | --- | --- |
| 589 | 22, the length | Right | −0.83 | −0.81 | 25 |
| 593 | 66, B | Right | −0.48 | −0.52 | 62 |
| 594 | 108, l | Left | −0.16 | −0.18 | 105 |
| 595 | 117, u | Right | −0.09 | −0.07 | 119 |

Read singly, these three letters would be ">iw" in place of "Blu", and a file is therefore recognized as a whole. The measure used is the correlation of two lists of numbers, called their [[words#term-match-correlation-or-likeness|likeness]]. The first 48 bytes are missing from the noise, for an unknown reason. The other 8,284 agree with the file at a likeness of 0.994[@3], whereas the best of 9,325 unrelated Unreal files [[season-15-files#the-fire-effect|reaches 0.44]].

::image analysis/audio-composites-page/fire-bytes.png | The whole file, 98 bytes to a row, from black for 0 to white for 255. The 48 missing bytes are marked by the orange line. Names are gray, and tables consist of zeros and white marks

<details class="data" markdown="1"><summary>How the example can be repeated <span id="fold-settings-of-the-example-the-scale-and-a-repetition-from-the"></span></summary>

- The first value was sought in steps of a tenth of a sample. The heights between samples were calculated with a windowed [sinc function](https://en.wikipedia.org/wiki/Sinc_function) over 32 samples to each side.
- The scale is nearly that of the plain formula. The best straight line through all pairs is byte = 132.5 × height + 129.7, so the volume is almost unchanged. All shares of exact bytes on this page use this line.
- The 21 letters of the name are 3.0 off on average with that line, and have a likeness of 0.978. The best of 100,000 other orders of the same letters reaches 0.887, so the name alone is weaker evidence than the whole file.
- The page on season 15 gives 0.990 for the same comparison, by an earlier program with another way of reading the heights.
- The repetition used the words of the page alone. [A program](/wiki/file/analysis/fresh-reader/file_as_sound_by_hand.py) written from an earlier version gives 0.984 for all 8,332 bytes and 0.994 without the first 48, which that version did not say were missing ([output](/wiki/file/analysis/fresh-reader/file_as_sound_by_hand.txt)). With a speed wrong by 0.2% the likeness of the left channel falls from 0.985 to 0.53.

</details>

<details class="data" markdown="1"><summary>A file opened twice: the sentence "This program cannot be run in DOS mode." in LOCUS 2</summary>

Most Windows programs contain this sentence near their beginning. It is in the sound of [[locus#files-in-the-sound|LOCUS 2]], a rumble, from 0.59 seconds after the start.

::image analysis/audio-lists/wave-to-bytes.png | The end of the sentence in LOCUS 2. The gray line is the wave in the video, in units of 1/128 of full height. The dots are the values after the lost pitches were restored, blue for the first byte of each pair and orange for the second. The bytes that fit these heights are given below

1. **The rate is measured.** The wave of LOCUS is built from 360 values a second ([method](#how-the-rate-is-found)). The 39 characters fill 78 values.
2. **The lost pitches are restored.** The program that slowed the sound removed the highest pitches. In this sentence each value therefore lies 13 to 23 units too high or too low, by turns, where a unit is 1/128 of full height. The loss can be calculated and undone, because it changes slowly and every second value can only have one of a few known heights. In the picture it is the distance from the wave to each dot.
3. **Heights become bytes.** The heights of the dots fit the table of A-law. The height 86.0 belongs to byte 160, and −20.5 to byte 1.
4. **Two bytes become one number.** The pair 1 and 160 is a number of 16 bits, as in an ordinary sound file: 1 + 160 × 256 = 40,961. Numbers from 32,768 upward stand for negative ones, with 65,536 added. This one is therefore −24,575.
5. **The number becomes a byte of the program.** Divided by 256 and rounded it is −96, and 96 below the middle, 128, is 32. Byte 32 is a space.

The file had therefore been opened as sound twice[@4]. The program was opened first, one byte a value, and saved as a WAV sound file with two bytes a value. That WAV file was then itself opened as A-law and played at 360 values, or 180 bytes of the program, a second.

| Character | Byte in the program | Two bytes in the WAV file | Heights expected | Heights in LOCUS 2 |
| --- | --- | --- | --- | --- |
| h | 104 | 3, 232 | −22.5 and 7.4 | −22.3 and 8.1 |
| i | 105 | 3, 233 | −22.5 and 7.1 | −22.0 and 7.7 |
| Space | 32 | 3, 160 | −22.5 and 86.0 | −22.7 and 86.7 |
| p | 112 | 0, 240 | −21.5 and 2.7 | −21.2 and 2.3 |
| Period | 46 | 1, 174 | −20.5 and 110.0 | −20.9 and 109.9 |

The second heights of the 39 characters miss by 0.58 units on average. At the next best place in this part of the sound the sentence misses by 31.6.

The reading has a limit, because letters lie close together in A-law. "h" and "i" are 0.3 units apart, which is less than the error, so the nearest byte is the right one for only 13 of the 39 characters. Spaces and periods stand far from the letters and can be read directly. The sentence was recognized because its wording is known, and the numbers in the picture are those of the known sentence.

The second opening was tested separately. A WAV file begins with 44 bytes that describe it, such as the letters RIFF. In LOCUS 2 the 28 of them that are known in advance stand exactly 44 values before the program, at a likeness of 0.91. The alternative explanation, that the sign of every second value was turned in the whole sound, gives −0.38 there.

- **The first byte** should be 0. It is between 0 and 5, or 254 or 255 (−2 or −1), because the sound editor added a little noise on saving, mostly between −6 and 6 units of 65,536. Below 0 the noise also lowers the second byte by one. In this comparison the noise was read from the sound and not predicted, so only the second height tests the reading. It has since [[test-log-files#which-program-saved-the-wav-file-heard-in-locus|been predicted for the nine soundtracks from `libcef.dll`]].
- **The loss is highest in pitch.** The slowed sound fades out at 95% of half its rate, or about 171 Hz. What is missing above changes its sign from one value to the next, which is why the dots lie above and below the wave by turns. The first bytes of the pairs take only the eight heights that belong to 0 to 5, 254 and 255, and serve as the known points.
- **Turned signs.** The method in the [[test-log-files#what-are-the-values-in-the-soundtracks-of-locus-and-slim|test log]] describes the same values as A-law with the sign of every second value turned. For the program itself both descriptions give identical heights, because in A-law two bytes 128 apart have the same height with opposite signs. Only the header tells the two apart. At other places in the first 1,900 values the likeness with the header is at most 0.74.
- **To repeat it:** `analysis/files-as-sound/locus_steps.py` prints all 39 characters and the test on the header. Its input is the values of YouTube's two copies of LOCUS 2, averaged, which `analysis/locus-values/read.py` makes. `analysis/audio-lists/wave_to_bytes.py` draws the picture from the WebM copy.

::image analysis/files-as-sound/sentence.png | The restored values of the same words, drawn as steps. [[locus#files-in-the-sound|LOCUS's page]] shows all 39 characters

::evidence analysis/files-as-sound/locus_steps.txt | every character, step by step

</details>

## Known cases <span id="other-videos"></span>

"Bytes played" is followed by the size of the file where it is known, and numbers after "about" are calculated from length and speed. The certainty is that of the second column, on [[how-this-project-works#degrees-of-certainty|the scale used on every page]]. Season 15 is a set of 406 short videos with 19 different noises.

| Video | File or text | Coding; bytes a second | Bytes played | Direction | Certainty |
| --- | --- | --- | --- | --- | --- |
| [[lock-sound#the-program-of-hearthstone|LOCK]], left channel | `Hearthstone.exe`, a game | One byte a value; 1,500 | 2.47 of 11.63 million | Backward | Very likely. Its icon: proven |
| [[lock-sound#the-program-of-doom-3|LOCK]], left, at the same time | `DOOM3.exe`, a game | One byte a value; 1,468 | 2.41 of 5.84 million | Backward | Very likely. Its pictures and its table of letters: proven |
| [[lock-sound#the-right-channel|LOCK]], right channel | Unidentified | GSM; about 134 | Likely the whole, 213,000 to 220,000 | Open | Very likely |
| [[relock#restored-sound|RELOCK]] | Unidentified | Not settled; about 2,773 values in each channel | About 3.5 million values in each channel | Open | Very likely |
| [[season-15-files#the-fire-effect|Season 15]], 1 noise | The fire effect of the example, from the Unreal Engine | One byte a value, stereo; 10,000 | 8,284 of 8,332 | Forward | Proven |
| [[season-15-files#five-more-are-unreal-files|Season 15]], 5 noises | Five Unreal files, very likely of one Pong game | One byte a value (unsigned and signed), A-law, 16 bit; 44,100 values in each channel | About 73,000 to 959,000 each | Forward | Proven for the kind |
| [[season-15-files#the-jpeg-pictures|Season 15]], 6 noises | Five JPEG pictures, one used twice | One byte a value, A-law, µ-law, and very likely VOX; 44,100 values | About 13,000 to 196,000 each | Forward | Proven for the kind |
| [[season-15-files#one-file-both-ways|Season 15]], 2 noises | One unidentified file, perhaps a JPEG | GSM, and one byte a value; 44,100 values | About 148,000 | Alike in both | Proven that it is one file |
| [[season-15-files#played-as-phone-sound|Season 15]], ♐781246 | Unidentified | GSM; 44,100 values | About 170,000 | Not tested | Very likely |
| [[brine#a-windows-program-as-sound|BRINE]], the hiss of all 16 videos | `libcef.dll` 3.2272.2029, a browser engine | One byte a value; 5,000 | 10.17 of 54.79 million, in 19 pieces | Forward | Proven |
| The same | `Qt5WebKit.dll` 5.5.0, as shipped with the video editor Shotcut | The same | 3.33 of 30.46 million, in 7 pieces | Forward | Proven |
| The long [[brill-49999#the-sound|BRILL 49999]] | An Unreal file, that of ♐150399 in season 15 | One byte a value; 2,400 | About 260,500, nearly the whole | Forward | Proven |
| The same, following it | A second Unreal file, unidentified | The same | About 50,000 or more | Forward | Very likely |
| The same, during both and after them | `jfxwebkit.dll`, the browser engine of Oracle's JavaFX | One byte a value; 5,000 | At least 3.35 of 39.3 million | Forward, later mostly backward | Proven |
| [[locus#files-in-the-sound|LOCUS]], nine of twelve soundtracks | `libcef.dll` 3.2623.1395, as shipped by Epic Games | Opened as sound, saved as WAV, opened again as A-law; 180 | 42.45 of 73.05 million, in 9 pieces | Forward | Proven |
| [[locus#files-in-the-sound|LOCUS]] 2, 14 and 6 | Three files of the game *Command & Conquer 3* | The same | Two whole, 2.49 and 1.11 million; 10.55 of 13.67 million | Forward | The launcher: proven. The other two: very likely |
| [[harvest-sound#the-slowest-layer|HARVEST]], the slowest of several sounds | A 16-bit stereo sound file | VOX; 2,500 | About 84.7 million | Forward | Very likely |
| [[slim-sound|SLIM]] 0 to 3, right channel | A list of 16-bit numbers, likely an overloaded recording | VOX; 142.5 | About 102,600 in each video | Not tested | Very likely |
| [[hull#the-file|HULL]] | The Unreal file of ♐150399 again | One byte a value; 1,829.73 | About 40,750 of 260,500, some 3,100 of them twice | Forward | Very likely this file. An Unreal file: proven |
| [[broad#silverlight|BROAD]], one soundtrack in ten videos | Four libraries of Microsoft Silverlight 5.1.20513.0 | One byte a value; 4,419.19 | 64.8% of about 14.1 million | Forward | Proven. The rest a file: very likely |
| [[golden#the-sound|GOLDEN]] | Records of a Windows event log, very likely of two | One byte a value; 171.47 without repeated pieces | About 1.1 million | Forward | Proven |
| [[holdout#the-file-behind-the-noises|HOLDOUT]], the noises that spell the poem | The search index of an Unreal file | Opened as sound, saved as 16-bit stereo, opened again; 5,000 bytes of that sound | About 17,900, cut into slices of one second | Forward | Very likely |
| [[belt#unreal|⊕BELT]] 12, 15, 19, 20 and 22 | The list of contents of an Unreal file | One byte a value; several speeds | 9,588 in ⊕BELT 20 | Forward | The list proven, the engine very likely |
| [[belt#the-search-index|⊕BELT]] and [[rate|⊕RATE]], 187 sounds | The search index of an Unreal file | One byte a value; many speeds | Not counted | Forward | Proven |
| [[belt#a-map-of-the-starter-content|⊕BELT]] 6 and 18 | A map from Unreal's Starter Content | One byte a value | About 860 | Forward | Very likely |
| [[sn-brother|⊕BROTHER]], ⊕BELT and ⊕RATE, other samples | Pieces of unknown files | One byte a value; many speeds | Not counted | Not known | Very likely |
| [[form#what-the-sound-is|FORM]] 0 to 2, on a [[third-channel|disputed channel]] | One file with four animations, likely from a game | Not settled; 44,100 values, then slowed 4.23 times | Not known | Not tested | Proven that it is a file |
| [[fend#the-sound|FEND]], 11 videos | An alphabet or [[poem|a poem]] | One byte a value; 100 | About 166,700 in each video | Forward | Proven |
| [[fond|FOND]], right channel, and [[max-tend|MAX TEND]] | The alphabet three times, and the poem | The same | About 148,000 | Forward | Proven |
| [[clean#the-text-in-the-right-channel|CLEAN]], right channel | "GREET", then "stabilitory", "hold", "testing" and "no_results" | One byte a value; 300 | 299,069 | Forward | Proven |
| [[clean#the-left-channel|CLEAN]], left channel | The 255 characters of MS-DOS, one to a line | One byte a value; 50,000 down to 100 | The list 43 times at each speed | Forward | Proven, except for about ten lines |
| [[dual#the-sentence-in-the-sound|DUAL]], one soundtrack in ten videos | "THERE IS ALWAYS MORE" | One byte a value; 17.64, and about 0.5 in the quiet parts | 2,919 in the block that repeats | Forward | Proven |
| [[crimp#the-word-list|CRIMP]], right channel | The word LIST, very likely from a text file | One pulse every 60 milliseconds, its height giving the letter | 823 pulses | Forward | Proven for the word |
| [[cullet#sound|CULLET]], on the [[ot-channel|OT channel]] | The colors of its own video, as numbers | One byte a value; 300 | 5,202,000 | Forward | Proven |
| [[quot#sound|QUOT]] | "Estab Discon", about 300 times | Four bytes a value, of which one is heard; 400 | About 4,150 | Forward | Proven |

Entries that only repeat a sound are not counted among the 24. [[root|ROOT]] has the sound of LOCUS 12, ten [[numbered-second-channel|numbered videos]] that of BRINE, and [[reset-strange-yd|RESET STRANGE YD]] that of HOLDOUT.

::image analysis/audio-composites-page/share.png | The part of each of nine files that is played, drawn from the first byte of the file to its last. The places in `cnc3game.dat` are those published by mnat. For BRILL 49999 only the right side is counted

One file was played in two videos, and very likely in a third. ♐150399, BRILL 49999 and, very likely, HULL [[test-log-files#do-season-15s-unreal-files-come-from-the-same-pong-game-as-hulls|play the same file]], at 44,100, 2,400 and 1,830 bytes a second. `jfxwebkit.dll` was found by mnat, [[investigation#mnat|a member of the community who works independently of this project]].

<details class="data whole" markdown="1"><summary>How each was recognized, in the order of the table above <span id="fold-how-each-was-recognised-in-the-order-of-the-table-above"></span></summary>

| Video | How it was recognized |
| --- | --- |
| [[lock#the-program-of-hearthstone|LOCK]], left channel | Its icon, then 38 of 40 pieces at the calculated byte |
| [[lock#the-program-of-doom-3|LOCK]], left channel, at the same time | Three pictures, then 33 of 40 stretches within a second of the calculated time |
| [[lock#the-right-channel|LOCK]], right channel | A block of sound is held and changes only at the edge of a block |
| [[relock#inserted-silences|RELOCK]] | [[test-log-sound#were-relocks-silences-inserted-into-its-sound|Level bands]] from tables of eight and of three values, which give one rate to within 0.2% |
| [[season-15-files#one-is-unreals-fire-effect|Season 15]], 1 noise | The genuine file, as above; the best of 9,325 others reaches 0.44 |
| [[season-15-files#five-more-are-unreal-files|Season 15]], 5 noises | Lists of names in alphabetical order, and tables with rows of 28 and 68 bytes |
| [[season-15-files#the-jpeg-pictures|Season 15]], 6 noises | The fixed labels between the layers of a JPEG |
| [[season-15-files#one-file-both-ways|Season 15]], 2 noises | Where one noise begins a new block, the other is higher |
| [[season-15-files#played-as-phone-sound|Season 15]], ♐781246 | A new block 1 time in 14, where random bytes give 1 in 16 |
| [[brine#a-windows-program-as-sound|BRINE]], the hiss of all sixteen videos | Ten seconds of sound fit [[test-log-files#which-file-holds-the-rows-of-brine-12|Shotcut's file]] at one place only, at 0.91 to 0.96, and [[test-log-files#which-copy-of-libcefdll-is-played-in-brine|`libcef.dll`]] at 0.89 to 0.93 |
| The long [[brill-49999#the-sound|BRILL 49999]], right channel | 34 of 54 blocks of ♐150399 lie on one line. The second has 622 rows of 68 bytes, each of which [[test-log-files#what-is-the-noise-in-brill-49999|begins where the last one ends]] |
| The same, `jfxwebkit.dll` | [[test-log-files#is-javafxs-web-library-played-in-brill-49999|Laid on a genuine copy]]. Found by mnat |
| [[locus#files-in-the-sound|LOCUS]], nine of twelve soundtracks | 94.6 to 99.3% of the blocks of each piece match the public file. Backward none does |
| [[locus#files-in-the-sound|LOCUS]] 2, 6 and 14 | The title of the game, a build number, and texts to which addresses point. mnat compared two of the three with public copies on December 24, 2026, with the counts a day later: 1,038 of 1,039 and 10,513 of 10,514 blocks match |
| [[harvest-sound#the-slowest-layer|HARVEST]], the slowest of several sounds played at once | The steps of the wave end at 69 to 71% of full height, as in VOX ADPCM; the similar format IMA allows 93.7% |
| [[slim-sound|SLIM]] 0 to 3, right channel | A steady tone has the shape that VOX gives to the highest number, to within 1.04 of 128 units; IMA misses by 24.5 |
| [[hull#the-file|HULL]] | [[test-log-files#which-files-are-played-in-hull-and-broad|A sentence of the engine]], of 83 letters. It fits at 0.990, and its words in 300 other orders at most at 0.527 |
| [[broad#silverlight|BROAD]], one soundtrack in ten videos | [[test-log-files#which-files-are-played-in-broad|The digest of the last file]], a checksum of 20 bytes, fits at 0.997; other signatures at most at 0.760 |
| [[golden#the-sound|GOLDEN]] | [[test-log-files#what-is-under-the-repeated-pieces-of-goldens-sound|Record numbers, names and words of the format]] |
| [[holdout#the-file-behind-the-noises|HOLDOUT]], the noises that spell the poem | [[test-log-files#which-file-was-holdout-cut-from|Two noises match a public Blueprint]] at 0.971 each, at the distance that their letters require. Backward at most 0.76. [[holdout#second-check|A second check]] narrowly missed its criterion |
| [[belt#unreal|⊕BELT]] 12, 15, 19, 20 and 22 | In 141 rows of 68 bytes in ⊕BELT 20 [[test-log-files#which-other-soundtracks-hold-tables-as-brill-49999-does|the position plus the size]] gives the next position |
| [[belt#unreal|⊕BELT]] and [[rate|⊕RATE]], 187 sounds | [[test-log-files#what-are-the-sounds-of-belt-and-rate-in-which-every-second-value-is-constant|A name that stands in every such index]] is found at 1,216 places, other orders of its letters at none |
| [[belt#a-map-of-the-starter-content|⊕BELT]] 6 and 18 | [[test-log-files#does-a-search-with-short-pieces-name-the-file-behind-another-sound|The bytes agree]] at 0.93 to 0.97 from end to end; the next place reaches 0.58 |
| [[sn-brother|⊕BROTHER]], ⊕BELT and ⊕RATE, other samples | [[test-log-files#are-the-other-samples-of-belt-brother-and-rate-computer-files|The same rows of values]] return at other speeds, with numbers of 2, 4 or 8 bytes |
| [[form#what-the-sound-is|FORM]] 0 to 2 (disputed channel) | 15 of 16 tones are 44,100 Hz divided by a whole number, to within 0.01% |
| [[fend|FEND]], 11 videos | The text was read |
| [[fond|FOND]], right channel | The text was read |
| [[max-tend|MAX TEND]] | The text was read |
| [[clean#the-text-in-the-right-channel|CLEAN]], right channel | The text was read; as a wave it agrees at 0.996 |
| [[clean#the-left-channel|CLEAN]], left channel | [[test-log-files#what-is-the-short-pattern-in-cleans-left-channel|246 lines]] agree with Microsoft's table |
| [[dual#the-sentence-in-the-sound|DUAL]], one soundtrack in ten videos | [[test-log-sound#does-duals-sound-spell-a-sentence|425 held letters]] miss whole numbers by 0.044 on average, where chance gives 0.25 |
| [[crimp#the-word-list|CRIMP]], right channel | [[test-log-files#are-the-sounds-that-rest-at-the-lowest-value-computer-files|823 pulses]] at four heights: 75.8, 72.9, 82.7 and 83.8, where L, I, S and T are 76, 73, 83 and 84 |
| [[cullet#sound|CULLET]] (OT channel) | About 96% of the lines read match the video's frames |
| [[quot#sound|QUOT]] | Of 265 characters heard and compared, 94.3% are those that the phrase predicts |

⊕BROTHER is counted as a case of its own, because ⊕BROTHER 16 was posted eight months before ⊕RATE and neither can have been made from the other's video. For HARVEST, [[test-log-soundtracks#in-what-number-format-is-harvests-slowed-sound-file|some criteria set beforehand were not met]], and for SLIM [[test-log-files#what-is-the-data-in-the-right-channel-of-slim-0-and-1|one was narrowly not met]]. The launcher in LOCUS is [[test-log-files#does-the-publishers-own-update-hold-the-launcher-and-the-game-program-of-locus|proven from the publisher's own update]]. The other two files of LOCUS stay at very likely.

</details>

## The codings and the program <span id="the-program-that-may-have-been-used"></span>

In the plain codings one byte is one value, or two or four bytes together are one. **[A-law](https://en.wikipedia.org/wiki/A-law_algorithm)** and **µ-law**, used for telephones, turn one byte into one value by a table with fine steps near the middle. **[VOX ADPCM](https://en.wikipedia.org/wiki/Dialogic_ADPCM)** turns half a byte into one step up or down. **[GSM](https://en.wikipedia.org/wiki/Full_Rate)**, used by early mobile telephones, turns 33 bytes into 160 values.

One window of the free sound editor [Audacity](https://www.audacityteam.org) would explain all the codings. It opens any file as sound with File > Import > [Raw Data](https://manual.audacityteam.org/man/file_menu_import.html), and the user chooses from [14 formats](https://github.com/libsndfile/libsndfile/blob/1.0.28/src/sndfile.c), those of the library libsndfile. Seven have been found in these videos. Season 15 used six of them, and very likely VOX as the seventh, within 80 minutes, which fits a person or script going through the list.

The use of Audacity on Windows is proven [[locus#saved-with-audacity|for LOCUS only]], where its noise on export was predicted for 42,448,938 values from one starting number. HOLDOUT very likely carries the same noise. For the other videos Audacity is only likely, because [[programs#audacity|programs such as SoX]] read the same formats and would leave the same sound.

<details class="data whole" markdown="1"><summary>The list of formats, and where each was found</summary>

| Format in the list | Found in |
| --- | --- |
| Unsigned 8 bit | Season 15 (♐917263, ♐809259, ♐192733); LOCUS, first opening |
| Signed 8 bit | Season 15 (♐176309) |
| Signed 16 bit | Season 15 (♐990284, ♐719594) |
| A-law | Season 15 (♐150399, ♐958540, ♐86016); LOCUS, second opening |
| µ-law | Season 15 (♐183263, ♐657683) |
| GSM 6.10 | Season 15 (♐621998; very likely ♐781246) |
| VOX ADPCM | [[harvest-sound#the-slowest-layer|HARVEST]], [[slim-sound|SLIM]] and season 15 (♐456844), all very likely |
| 24 and 32 bit; 32 and 64 bit with decimals; DWVW, a compressed format, with 12, 16 and 24 bit | Not recognized so far. [[quot|QUOT]] fits 32 bit as well as 16-bit stereo |

♐456844 holds the same JPEG as ♐657683, [[season-15-files#picture-5-twice|read as VOX]] and not as the similar IMA ADPCM, which is not in the list.

</details>

## Pictures in the files <span id="how-a-sound-becomes-a-picture"></span>

Some of the files contain pictures. If each value of the sound is drawn as a shade of gray, in rows of the right length, such a picture appears. N25_CT13, a member of the community, began turning soundtracks into images in December 2023. Earlier, bono drew QUOT's sound [as a picture](https://discord.com/channels/193619269794267137/193619269794267137/836791174931939358) from its raw data on April 28, 2021, and concluded: "it is nothing." The results are called **audio composites**, after the [[composites]] made from the colors of the videos.

::image analysis/sound-pages/lock.png | The first three minutes of [[lock|LOCK]]'s left channel, without cleaning, beside the genuine icon of Hearthstone ([the same in the sound viewer](/wiki/sound-viewer#one-offs/lock&t=0.001333&s=180.2&ch=l&view=rows&px=128&w=256&slide=55&mirror=1&dark=1)). The stripe near the top is a voice, and the lower half is covered by the second program

The peaks of the buzz are the pixels, and the correct row length is the one at which neighboring rows are most alike, here 256. The clearest part matches the icon at a likeness of 0.61 in the right place and at most at 0.22 in any other.

<details class="data" markdown="1"><summary>The procedure in four steps, and what distinguishes a real picture</summary>

1. **The length of a pixel** is measured. LOCK's left channel opens with a buzz of 375 peaks a second, one every 128 of the 48,000 samples in a second. The highest value of each 128 samples becomes one pixel, drawn dark where the peak is high.
2. **The length of a row** is found by comparing each pixel with the one *N* places later, for many values of *N*. From 0:35 to 1:35, where the picture is clear, rows of 256 score 0.81 and rows of 250 score 0.06[@5]. Over the first three minutes 256 still leads, with 0.50.
3. **The rows before the voice are moved, and the result is mirrored.** [[lock-sound#the-shift|The program runs 0.149 seconds late]] until the voice, so the first rows stand sideways by nearly 56 pixels. Windows stores pictures from the bottom row up. A file played backward therefore gives an upright but mirrored picture.
4. **It is compared with a known picture.** The clearest part matches the icon at 0.61, as stated above. The best of 121 unrelated pictures reached 0.20.

<span id="recognising-a-real-picture"></span>A high score at one row length does not show a picture, because any sound that repeats at that distance gives one. A stored picture also changes gradually from row to row, begins and ends at a definite place, and matches a known picture in one position only.

</details>

<span id="the-pictures-found"></span>Pictures were found in three places:

- <span id="lock"></span><span id="the-other-pictures-in-lock"></span><span id="the-width-of-a-pixel"></span><span id="origin-of-the-pictures"></span><span id="why-are-there-pictures-in-the-sound"></span><span id="the-icon-in-colour"></span>The left channel of LOCK holds Hearthstone's icon at nine sizes, and a color cube, a color wheel and a star from Doom 3. Both programs hold them for their windows and buttons. noxxy had suggested an executable file as their source on February 10, 2024. The page on LOCK's sound has [[lock-sound#the-hearthstone-icon|the icon in color]] and [[lock-sound#every-picture-reported|every picture reported]].
- Season 15 holds [[season-15-files#the-jpeg-pictures|five JPEG pictures]]. One rough layer of each can be drawn, whereas the rest is compressed and cannot. What they show is unknown. N25_CT13 made the first drawing, from ♐970558, in July 2024.
- FORM 2 holds [[form#the-pictures-in-the-sound|a single picture and four short animations]]. Two of the animations show landscapes and one a round object.

::image analysis/lock-page/doom-pictures.png | Three pictures decoded from LOCK's sound, mirrored back, with the contrast stretched (top), and the same three in Doom 3's files (bottom)
::image analysis/season-15-page/layers.png | The layer that can be drawn from each JPEG of season 15, cleaned. It shows only whether the stored brightness of a block is even or odd

No picture is known that was drawn as a sound on purpose.

<details class="data" markdown="1"><summary>Patterns that are not pictures</summary>

<span id="false-alarms"></span><span id="the-right-channel"></span>

- [[harvest-sound#the-four-pointed-shapes|HARVEST]] draws columns of four-pointed shapes for two and a half hours. They are contour lines of a steady tone of 200 Hz. Each of its 16-bit numbers is read as four half bytes, and each half byte moves the wave one step.
- [[lock#the-right-channel|LOCK's right channel]] draws bands, because short blocks are held and repeated. Any sound that repeats one short piece does the same.
- [[handshake#other-things-people-noticed|The handshake]], a short signal in several videos, makes rows of blobs, as steady tones generally do.
- [[cullet|CULLET]] holds its picture as text. Laid out in rows, the sound shows columns of digits and not the object.
- [[season-15-files#the-jpeg-pictures|♐970558]] appears brown. The color is [[test-log-files#do-the-tests-on-the-season-15-noises-hold-against-controls|an effect of a bit pattern in the file]] and not one of the original.

Mike & Rich, who like others compared LOCK to a printer, hears the same in [[stabilitory-newing|Stabilitory Newing]], and noxxy suggested trying [[moth|MOTH]] and [[rate|⊕RATE]]. No picture has been reported in them.

</details>

## Texts

In eight videos and series the bytes are plain text. Because letters, digits and blanks all have numbers under 128, the wave stays below the middle.

::image analysis/diagrams-words/text-wave.png | The word "moon" in FEND 12, at 4:43, with its numbers. The text was stored with 3 added to every number

::sound analysis/soundtracks-page/text.mp3 | Ten seconds of the poem in FEND 12, of which small loudspeakers reproduce only faint clicks

The longest text is [[poem|the poem of 19 lines]] in FEND, FOND and MAX TEND. [[text-in-sound|The page on text played as sound]] gives the method of reading and [[text-in-sound#tests-of-a-reading|the tests that a wrong reading fails]].

<details class="data" markdown="1"><summary>The noise of ♐917263 and the text in FEND 12 as pictures</summary>

::image analysis/soundtracks-page/file.png | The 0.8 seconds of noise in ♐917263, left channel, with pitch from bottom to top. The orange line marks 2,500 Hz
::image analysis/soundtracks-page/text.png | Ten seconds of FEND 12 from 4:40, on the scale of the text file. The line rests at the level of a space, and each spike is one character; those above 128 are special symbols

</details>

## Survival of the compression <span id="survival"></span>

YouTube stores sound in a compressed form that discards detail which is hard to hear. The files remain recognizable for two reasons.

The first is that slowing places the file among the low pitches. At 1,500 bytes a second, as in LOCK, each byte is spread over 32 samples and nothing lies above 750 Hz, so the whole data rate serves a narrow range of pitches. This project [[test-log-files#how-much-of-a-file-survives-being-played-as-sound-and-compressed|played a program at several speeds]] and compressed it with the encoder Opus:

| Bytes a second | Likeness before compression | At 189 kbit/s, LOCK's rate | At 96 kbit/s |
| --- | --- | --- | --- |
| 48,000, not slowed | 1.000 | 0.90 | 0.67 |
| 24,000 | 0.98 | 0.97 | 0.88 |
| 6,000 | 0.98 | 0.98 | 0.97 |
| 1,500 | 0.98 | 0.98 | 0.98 |

The second is that many bytes are compared at once. An error of a few units hides a single letter, but it hardly lowers the likeness of thousands of bytes. For this reason even noises that were not slowed, as in season 15, can be recognized.

In a slowed sound, [[test-log-files#what-costs-the-fire-effect-its-exact-bytes-the-slowing-or-the-compression|most of the loss]] comes from the slowing itself. It rounds off sharp steps, because a slowed sound cannot hold the highest pitches; [[programs#libsoxr|the method found in four sounds]] cuts at 95% of half the speed. This project slowed the genuine fire effect in the same way, which alone lowers its likeness to 0.994, the figure of the video. Compression at 128 kbit/s in the format of the video, AAC, does not lower it further (0.995), whereas at 64 kbit/s it falls to 0.979[@3]. YouTube's own encoder was not tested.

The following is lost:

- **Exact bytes.** In the test with a program 7% returned exactly, and of the bytes of the fire effect that are not zero 7% as well. A program cannot be restored from the sound. With a calculation that allows for the losses, [[hull#the-file|nine of ten bytes in HULL]] were read to within one unit.
- **Very low tones,** in some formats. A long run of equal bytes then becomes silence.
- **The beginnings of some files.** The fire effect lacks 48 bytes, and [[season-15-files#identified-files|other noises of season 15]] 448 values.
- **Packed content.** In a compressed picture one wrong bit spoils what follows, so the JPEGs cannot be decoded in full.

<details class="data" markdown="1"><summary>The fire effect, slowed and compressed by this project, beside the video</summary>

| The fire effect | Likeness | Exact bytes | Within 8 of 255 |
| --- | --- | --- | --- |
| Slowed only | 0.994 | 34% | 87% |
| Slowed, then compressed at 128 kbit/s | 0.995 | 36% | 87% |
| Slowed, then compressed at 64 kbit/s | 0.979 | 28% | 70% |
| The video ♐917263, stored at 126 kbit/s | 0.994 | 35% | 84% |

Shares are those of 8,284 bytes, of which 56% are zeros. The exact bytes are mostly zeros: 57% of them return exactly, and 7% of the others.

</details>

## Recognition, proof and alternative explanations <span id="recognition-proof-and-rival-explanations"></span><span id="how-a-file-is-recognised"></span><span id="finding-the-rate-and-the-format"></span>

<span id="proof"></span>The signs that suggest a file have other possible causes as well, so none of them proves one:

| Sign | Why a file gives it | Other causes | What settled the matter |
| --- | --- | --- | --- |
| No sound above a certain pitch | The rate is limited | Any recording with little treble | Agreement with the genuine file, for the fire effect |
| A steady clock, few heights | One byte gives one of 256 heights | A slowed recording, a steady tone or a pulse | The heights of A-law and the sentence, in LOCUS |
| The wave lies on one side of the middle | Letters, digits and spaces are all bytes under 128 | An overloaded sound, or another cause of an [[dc-offset|offset]] | The characters read |
| Tones at fractions of the rate | Tables and pictures have rows of equal length | A machine or a loop | Names and fixed labels, in season 15 |
| One block of sound is held, then changes | A telephone format repeats the last valid block | A loop, if the changes are regular | The same file played plainly, for ♐621998. Nothing yet for LOCK's right channel |
| A picture appears | Programs contain icons, stored without compression | Any sound that repeats at the row length | A known picture in one position only |

The strongest proof is a genuine file. Once one part of it has been placed, the time of every other part can be calculated and compared with the sound. The files in the fire effect, BRINE, LOCUS, BROAD and BRILL 49999 were proven in this way. In LOCK, 38 of 40 pieces of the sound were found in `Hearthstone.exe` at the calculated byte. This program is only very likely, because [[lock-sound#random-passages|a later test missed its criteria]].

Where no genuine file is available, a text of known wording can take its place. It must fit far better than the same words in other orders. For a file that is itself text, the proof is the reading.

<details class="data" markdown="1"><summary>How the speed and the coding are found</summary>

<span id="how-the-rate-is-found"></span>The speed shows itself in three ways: by the highest pitch, as in the example; by a steady clock in the bending of the wave, which in [[broad|BROAD]] [[test-log-files#which-soundtracks-play-values-at-a-steady-rate|stands at 4,419.2 a second]] in 94 of 107 stretches; and by tones at fractions of the speed, because a table with rows of eight bytes gives a tone at one eighth. It must be exact. In [[hull|HULL]] a known sentence misses by 5.4 to 6.6 units at the right speed, and by 11.7 to 13.0 at one wrong by half a percent.

The coding follows from the heights that occur and the steps between them. A-law allows 256 unevenly spaced heights, and VOX no step larger than 71.0% of full height. GSM holds one block of sound until the next valid one arrives.

</details>

## Open questions <span id="what-is-open"></span><span id="files-not-found"></span><span id="searches-without-a-result"></span>

- The names of the other files are unknown. A public copy whose bytes agree with the sound would settle each. The file in LOCK's right channel [[test-log-files#do-the-silences-of-locks-right-channel-identify-the-file|likely has 213,000 to 220,000 bytes]] and is not among 4,274 files compared.
- Neither a third of BROAD nor [[test-log-soundtracks#can-the-sound-of-brill-49999-be-put-back-in-order|the additional sound in 153 blocks]] of BRILL 49999, heard beside its known files, is explained.
- [[soundtracks#unidentified-sounds|Other unidentified soundtracks]] may be files as well.
- The purpose of playing files, and the reason for choosing these, are unknown. <span id="did-the-creator-know-about-them"></span><span id="whether-the-creator-knew-of-them"></span>Whether the creator knew of the pictures in LOCK is unknown as well, since they come with the two programs. [[answers|The answers of June 2022]], likely from the creator, said that perhaps 30% of what was hidden had not been found. They did not mention pictures in sound, which were found a year and a half later.

<details class="data whole" markdown="1"><summary>Seven searches for one particular file, and what each could miss</summary>

| Search | Result | What it misses |
| --- | --- | --- |
| [[test-log-files#which-file-is-locks-right-channel|LOCK's right channel in 2,748 files]], and [[test-log-files#is-locks-right-channel-another-file-of-the-hearthstone-folder|in 146 more]], among them the Hearthstone folder. Later in [[test-log-files#do-other-sounds-play-files-of-shotcut-blui-or-epics-library|1,326]] and, with the silences compared too, in [[test-log-files#do-the-silences-of-locks-right-channel-identify-the-file|4,274 files]] | Best scores 0.27, 0.19 and 0.22, where 0.5 was required. The last search gave 0.49, where 0.54 was required | Files under about 72,000 bytes, in the last search under 150,000, and two files mixed together. The file likely has 213,000 to 220,000 bytes |
| [[test-log-files#do-other-sounds-play-files-of-shotcut-blui-or-epics-library|The unidentified sounds in 3,117 files]] of programs already tied to the videos: Shotcut, the Unreal add-on BLUI, and Epic's library | No file. BROAD's end was recognized as a signature, and [[test-log-files#which-files-are-played-in-broad|its source found later]] | Files under 4,096 bytes, and packages still compressed |
| [[test-log-files#which-unreal-file-is-played-in-belt|⊕BELT's list of contents in 3,145 public Unreal files]] | No match | Lists beyond the first 90,000 bytes of a file |
| [[test-log-files#which-file-was-holdout-cut-from|HOLDOUT's noises in 16 public Blueprints]] that contain the name `AddMovementInput`, which was read in them | The best agrees in 23% of its length, where 60% was required | Blueprints that are not public |
| [[season-15-files#five-more-are-unreal-files|Five Unreal files of season 15 in 9,361 public ones]] | No match | Unreal's own 4.7 templates, and most public projects |
| [[season-15-files#what-they-show|Three of the JPEGs in 670 public pictures]] | No match | The other two JPEGs were not compared |
| [[test-log-soundtracks#what-moves-in-forms-pictures-and-which-game-are-they-from|FORM's file in lists of about 630,000 game pictures]] | No fitting size | The Steam Workshop, and files packed inside game maps |

The second Unreal file in BRILL 49999 has 622 objects and matches none of 1,720 public ones. [[diagonal#the-sound|DIAGONAL]], [[loyal|LOYAL]] and the left side of [[crimp|CRIMP]] [[dc-offset#rest-at-the-lowest-value|rest at the lowest value]] and were likely made much too loud. Of these, only DIAGONAL is likely a file. [[sound-searches|The searches that looked for unknown files in all soundtracks]] are listed on a page of their own.

</details>

## Scripts <span id="draw-them-yourself"></span>

Two short programs repeat a case from the public videos: [[repeat#a-computer-file-from-noise|`fire.py`]] and [[repeat#an-icon-from-sound|`lock_icon.py`]]. The [[sound-viewer|sound viewer]] lays any soundtrack out in rows. In the community, Dom, ShinyQuagsire ([decoder](https://gist.github.com/shinyquagsire23/383450a11b81d3c952599af9f633ceb3)) and Elbe published scripts that draw the icons.

<details class="data" markdown="1"><summary>Four of these scripts</summary>

::evidence analysis/repeat-page/fire.py | compares ♐917263 with the genuine file
::evidence analysis/repeat-page/lock_icon.py | draws the nine sizes of LOCK's icon
::evidence analysis/sound-pictures-page/pictures.py | the cube, ball and star in LOCK
::evidence sources/community-wiki/docs/audio_composites_LOCK_left.zip | Elbe's scripts

</details>

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **Rows of 250 in LOCK's icon, December 25, 2026.** This page gave their score as 0.05. The value measured is 0.06; 0.05 is the best score more than ten places away from 256.
- **The files known by name, December 25, 2026.** The list left out the launcher and the program of *Command & Conquer 3* in LOCUS, which mnat has compared with public copies.
- **The number of cases, December 25, 2026.** This page counted 21 videos and series. HOLDOUT, CRIMP and ⊕BROTHER were missing.
- **HOLDOUT, December 25, 2026.** At one place this page said that HOLDOUT's sound was only likely a file. That was changed to proven. Since December 26, 2026, the grade is very likely everywhere, because [[holdout#second-check|a second check]] of the kind of file narrowly missed its criterion.
- **A drawing removed, December 25, 2026.** It showed the way from file to soundtrack, called the files of HULL and BROAD unknown and gave only two files for BRILL 49999.
- **BRINE and LOCUS, December 23, 2026.** This page called the whole of BRINE's file unidentified, and listed LOCUS only as a sound whose values change at a steady rate.
- **The Hearthstone icon, December 23, 2026.** This page said that the icon was a separate file, chosen by itself. It is a part of the program `Hearthstone.exe`.

</details>
