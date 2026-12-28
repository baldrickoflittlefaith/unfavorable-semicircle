---
title: HULL
finds: [paddle, lpaddle, lpaddle speed, table tennis]
family: 3D shapes
tags: [stacked frames, moving picture, computer file as sound, game file, sound used again, found by this project, first published by mnat]
summary: "A video of twenty seconds whose gray pictures resemble the slices of a medical scan. Stacked in order they can be drawn as a solid; whether one was meant is not known. The sound is part of a file of the Unreal Engine 4, a program for making games, whose bytes are played one after another. The file contains a name chosen by its author that very likely reads \"(L)Paddle Speed\", with the first letter chosen by sense, and very likely belongs to a game of Pong built after a public video tutorial of March 2015."
date: 2017-03-29
group: second
state: partly solved
shows: "Slices, like a scan, that stack into a solid"
channel: "[[second-channel|Second channel]]"
length: "0:20"
sources: [HULL]
evidence:
  - analysis/hull-page/v2/again.txt | the main figures once more, from both copies of the video, by separate code; again.py made it
  - analysis/hull-page/v2/second_piece.txt | the place of both pieces in the file of ♐150399, with its marks in CHECKS.txt
  - analysis/hull-page/v2/overlap.txt | both pieces between 12.1 and 15.9 seconds
  - analysis/hull-page/v2/claims.tsv | the statements of this page, each with its source and a check
  - analysis/hull-source/CHECKS.txt | the comparison with the tutorial and other projects, with the marks
  - analysis/hull-source/coordinator_check.txt | the typed numbers by plain distance
  - analysis/pong-others/CHECKS.txt | the same file in ♐150399, and the other files of season 15
  - analysis/hull-page/measure.txt | the picture, the rate, the two clocks and the texts, measured again by separate code; measure.py made it
  - analysis/hull-page/coordinator_check.txt | the four frames and the rate, by separate code
  - analysis/hull-page/steps.txt | one word followed from bytes to sound, and two pieces added as a control; draw.py made it and the figures
  - analysis/hull-broad-bytes/CHECKS.txt | the search for the kind of file, with the marks set beforehand
  - analysis/hull-broad-bytes/lead_check2.txt | the check written apart
  - analysis/hull-blueprint/CHECKS.txt | the version of the engine, the search index and the two pieces, with the marks
  - analysis/mnat-round2/methods/hull_ml.txt | the bytes read with cut-off parts as limits: the name and the numbers
  - analysis/mnat-round2/methods/coordinator_check.txt | the name checked by plain distance
  - analysis/mnat-repo/files/paddle.txt | the name at 2.3 seconds against other words
  - analysis/turnable/models.py | makes the view that can be turned
  - analysis/second-pages/measure.txt | the file, its colors and its sound, measured
  - analysis/second-pages/sounds.txt | the difference between the two channels
  - analysis/crimp-page/rates.txt | the rate, which the program is not given, for HULL and BROAD
  - analysis/resting-low/drift.txt | the rate by a different method
  - analysis/resting-low/fours.txt | the distances at which values are alike
  - analysis/resting-low/read_hull.txt | how well single bytes can be read
---
HULL is a video of 20 seconds, posted on March 29, 2017, on the [[second-channel|second YouTube channel]] of Unfavorable Semicircle. Its pictures are gray on black, and the community wiki compares them to the slices of an MRI scan. The sound is part of a computer file, played byte by byte. The file was made with the game engine [Unreal Engine 4](https://en.wikipedia.org/wiki/Unreal_Engine) and is of a kind called a [Blueprint](#the-file). One of its values has a name that very likely reads "(L)Paddle Speed", with the first letter chosen by sense, and the file very likely belongs to [a game of Pong](#where-it-comes-from) built after a public video tutorial of March 2015. What the pictures show, and who built this copy of the game, are unknown.

The words of certainty in the table are used [[how-this-project-works#degrees-of-certainty|with fixed meanings]].

::video one-offs/hull | HULL ([original link](https://youtu.be/td2T8X1V8P4), [mirror](https://www.youtube.com/watch?v=YegfuaUfaFg))

| Subject | Finding | Certainty |
| --- | --- | --- |
| Pictures | Stacked in order, they can be drawn as a solid | Seen. That a solid was meant is not shown |
| Speed of the pictures | A new picture every four frames, 7.5 a second | Very likely |
| Sound | Bytes of a file, played at 1,829.725 a second to the end | Proven by [texts of the engine](#the-file) in it |
| Kind of file | A Blueprint of the Unreal Engine 4 | Proven |
| Two pieces | From 12.1 to 15.9 seconds two pieces sound at once | Proven |
| One file | Both pieces come from the same file | Very likely |
| Earlier use | The file of the first piece is played in two earlier videos, ♐150399 of August 2015 and BRILL 49999 of February 2016 | Very likely. The boxes of the first piece fit ♐150399 at 0.879, against 0.051 at the next place, but the first criterion was not met (37.4% of the rows, 60% required), and the one that was passed was set later. The second piece was tested with criteria set beforehand and met them |
| Version of the engine | 4.7, of February 2015 | Very likely |
| Origin of the file | A game of Pong built after the video tutorial "How to Make Pong In UE4" of March 2015 | Very likely |
| Subject of the pictures, builder of the game, and existence of a public copy of the file | None established | Unknown |

## The pictures <span id="the-frames-as-a-solid"></span>

The video has 609 frames of 50 × 50 pixels, 30 a second. Red, green and blue are equal in every pixel.

::image analysis/hull-page/frames.png | Ten frames of the video, enlarged, with their times. Under each, the part brighter than 76 of 255 is drawn in white. This part is used for the solid below

In most [[3d-composites|3D composites]] a frame has one color and gives one point, for which red is the distance across, green the height and blue the depth. HULL's frames are gray, so this gives [only a line](/3d#one-offs/hull), and the place has to come from the picture instead. Each light pixel becomes a point, whose distance across is its column, its height the row, and its depth the number of the frame. Pixels brighter than 76 of 255 count as light, the limit that best divides all pixels into two groups (Otsu's method). The community wiki shows [such a view](https://github.com/ufscwiki/Unfavorable-Semicircle-Wiki/blob/11faeac78f2c42f5e60aa6acdebf613c1cdb5f5e/docs/HULL_3d.png), without naming its maker. The view below was made by this project:

::cloud models/hull-parts@-0.6,0.35 | The solid built from the frames, each of which is one layer, with the first nearest. Only the surface of the light areas is drawn, with about a third of its points. The colors and the shading were added by this project

The colors of the drawing change at 11.7 and 16.3 seconds, just before the light does:

- **Up to 11.9 seconds** (blue) the light fills at most the lowest 6 of 50 rows.
- **From 11.9 seconds** (green) it rises in steps, to 11 rows, then 23, then 36.
- **From 16.4 seconds** (yellow) a slanted band reaches the top edge. The last frame is black.

The stack does not prove that a solid was meant, because the frames of any slowly changing film can be stacked in the same way. The depth given to a frame is a choice of this project.

[[test-log-pictures#does-hulls-picture-change-at-a-fixed-number-of-frames|The picture changes]] by more than 4 of 255 levels, averaged over all pixels, at 33 of its 608 steps. Of these, 30 fall on every fourth frame (1, 5, 9 and so on, counted from 0), where chance would give about 8 [@1]. A second copy of the video, compressed separately, gives 30 of 31. The film was therefore very likely made of about 152 pictures, each shown for four frames. Many neighboring pictures are alike: only 99 of the 152 steps show any change in the first copy, and 90 in the second.

## The sound <span id="what-the-word-file-rests-on"></span>

The community wiki describes a "grinding data-transmission type sound." In the first thread on Reddit a user whose account has since been deleted compared it to [power electronics concerts](https://www.reddit.com/r/UnfavorableSemicircle/comments/62bo6k/hull/), a kind of noise music.

::image analysis/hull-page/v2/sound.png | Spectrogram of the whole sound, in which brighter means louder. The numbers are those of the table below. A sound of 1,830 values a second holds no pitch above half of that, the dashed line. Where the sound was too loud, the tops of the wave were cut off flat, which adds the higher pitches above the line. Part 1 was not cut off and has almost nothing there

| Part | Time | Contents |
| --- | --- | --- |
| 1 | 0:00.1 to 0:00.8 | First piece: the search index of the Blueprint, a list of words for the search function of the program |
| 2 | 0:00.8 to 0:15.9 | First piece: the boxes of which a Blueprint consists, and their joints |
| 3 | 0:12.1 to 0:20.3 | Second piece, 2.85 times louder: more boxes, and help texts. It begins while the first is still playing |

::sound analysis/hull-page/start.mp3 | Parts 1 and 2 of HULL's sound, from 0:00 to 0:03, at 0.2 of the volume
::sound analysis/hull-page/overlap.mp3 | HULL from 0:10.5 to 0:17.5, at 0.2 of the volume, with the first piece alone, both pieces from 0:12.1, and the second alone from 0:15.9

The file was recognized in three steps. The sound was found to follow [a steady clock](#how-the-rate-is-found), which gave a rate to try but is no evidence of bytes, because other harsh sounds have one too. Texts that programs store were then turned into sound at that rate, and two of them, both texts of the Unreal Engine, were found in HULL.

### From bytes to sound

A computer file is a row of bytes, numbers from 0 to 255. When a sound program opens it as sound, each byte becomes one height of the wave: 0 is the lowest, −1, and 255 almost the highest, +1. The word K2Node occurs in the file. Its first letter is stored as 75, and (75 − 128) ÷ 128 = −0.41:

| Letter | Byte | Height calculated | Height in HULL, at 0:05.91 |
| --- | --- | --- | --- |
| K | 75 | −0.41 | −0.48 |
| 2 | 50 | −0.61 | −0.55 |
| N | 78 | −0.39 | −0.46 |
| o | 111 | −0.13 | −0.13 |
| d | 100 | −0.22 | −0.30 |
| e | 101 | −0.21 | −0.14 |

The heights differ by up to 0.08, which is 10 steps on the scale of bytes, because YouTube compressed the sound. A known text can still be recognized, because many bytes are compared at once.

### Measurement of the rate <span id="how-the-rate-is-found"></span>

The bytes follow each other at a steady rate, like the ticks of a clock. The wave between them is rounded, so the ticks cannot be seen singly, but they can be found together:

1. The change of the left channel from each sample to the next is squared. The result is large where the wave moves fast.
2. If these moments follow a clock, their row contains a steady tone. The strength of every tone is measured, and divided by the median strength of its surroundings. "Tone" here means a steady rhythm in this row and not a pitch that can be heard.
3. The tone that stands out most from its surroundings is the rate.

::image analysis/hull-page/v2/rate.png | The search for HULL's rate. The top graph shows 15 milliseconds of the sound, with the ticks found below. The three lower graphs show the strength of each tone in three parts of the sound. The orange numbers give how many times stronger than its surroundings a tone is, at the rate and at twice the rate. [The wave in the sound viewer](/wiki/sound-viewer#one-offs/hull&t=5.91&s=0.1&f=0-8000)

In the first and the third of these three stretches the tone at 1,829.725 a second stands out most, by 32.7 and 17.8 times [@2]. A noise made by this project with the same pitches and no clock reaches at most 4.4 times. The strength of the tone gives the rate only, because sounds in which no file was found reach as much: by the shorter program in the box, [[fold|FOLD]] has 29.3 times at 370 a second and [[upright|UPRIGHT]] 13.8 times, where HULL has 29.0 and 16.0. In the first stretch the rate is exact to about 0.003 bytes a second, because in no second from 0:01 to 0:12 do the ticks stray by more than 0.03 of the distance between two of them. The third stretch gives the same rate to within 0.01. It is not a round number, and the reason is unknown. In the middle stretch the tone almost vanishes, because [two pieces overlap there](#the-two-pieces).

### The file

A [Blueprint](https://dev.epicgames.com/documentation/en-us/unreal-engine/blueprints-visual-scripting-in-unreal-engine) is a small program drawn as boxes joined by lines. The file stores the boxes with their names, their joints and their help texts. To find such a text, it was turned into the wave that it would give, and this wave was compared with every place of the sound. The likeness of the two runs from 0, unrelated, to 1, identical:

::image analysis/hull-page/v2/texts.png | Two texts in the sound of HULL. The sound is gray, the text calculated as sound is blue, and its bytes are orange and written above, with the sign ␣ for a space. The top graph shows part of a joint. The number 7 and three zeros give the length of the word that follows, its closing zero included. The other two show the first 40 of the sentence's 83 characters. This part is 2.85 times louder, so that low bytes are cut off at −1

::sound analysis/hull-page/sentence.mp3 | HULL from 0:18 to 0:19.2, at 0.2 of the volume. The sentence is played twice, at 0:18.28 and 0:18.50, for 0.05 seconds each

- **Joints.** At 14 places between 2.9 and 11.4 seconds stand three words in a row, "K2Node", "Target" and again "Target", each with its length before it and a zero after it, as the engine stores them. K2Node is its name for a box. The [[words#term-match-correlation-or-likeness|likeness]] is 0.95 to 0.99, and the same bytes in 300 other orders reach at most 0.83 [@3].
- **A sentence of the engine.** "This node is disabled and will not be called. Drag off pins to build functionality." The engine writes it into boxes that are not yet in use. The likeness is 0.99, where the same words in 300 other orders reach at most 0.53, and four other sentences of that length 0.41.

Three programs written apart found the joints and the sentence, the last of them in both copies of the video [@10]. In FOLD and UPRIGHT the sentence reaches 0.27 and 0.29 at most. The joint reaches 0.85 in FOLD, whose slow waves rise three times as the three words do, so the sentence is the stronger evidence. A slowed or overloaded recording could account for a steady rate, but not for these texts. This project recognized the file on December 24, 2026. mnat, [[investigation#mnat|a member of the community who works independently of this project]], published the same result on December 24, 2026, with details a day later, reached without a list of expected words.

The **search index** is a list by which the program finds words, stored with two bytes to a letter. Every word in it is replaced by a number, and each new word receives the next number. In the 615 characters read, the numbers rise in this way from 973 to 1043. The boxes of the Blueprint follow directly after the index, as they do in public Blueprints.

### The name "LPaddle Speed" <span id="the-name"></span>

Whereas the engine wrote the texts above, the name "LPaddle Speed", at 0:02.3, was chosen by the author of the Blueprint. It suggests the speed of a left paddle, as in a game of table tennis. mnat [published it](https://github.com/MaheshNat/unfavorable-semicircle) on December 25, 2026 ([details](https://github.com/MaheshNat/unfavorable-semicircle/blob/main/findings/findings.jsonl)) as a tentative reading, with the second word uncertain. This project [[test-log-files#which-texts-and-numbers-stand-in-hulls-blueprint|confirmed both words]] with mnat's way of reading bytes. It calculates the row of bytes whose wave comes nearest to the sound, and treats the cut-off parts of the wave as limits and not as values. Tested on known texts of the engine, it brings nine of ten bytes to within one unit.

The thirteen characters are stored as 76, 80, 97, 100, 100, 108, 101, 32, 83, 112, 101, 101 and 100. The values read in HULL differ from them by at most 1.2 [@4], whereas at every other place of the piece the text differs from the sound by 11 units or more. The words are very likely "Paddle" and "Speed", which fit best of 4,738 words of six letters and of 3,804 words of five letters. For the first letter the sound alone allows L, M or N. L was chosen because it makes sense, as the abbreviation of "left".

### Origin of the file <span id="where-it-comes-from"></span>

The file very likely belongs to a game of [Pong](https://en.wikipedia.org/wiki/Pong) built after the video tutorial ["How to Make Pong In UE4"](https://www.youtube.com/playlist?list=PLSfh6YsA0Lhu8r5xVSp5pnMziDkdt-vrW) by Alex Young, whose first part was posted on March 22, 2015, and uses version 4.7.2 of the engine. The project offered with the tutorial was [[test-log-files#which-project-is-hulls-blueprint-from|compared with HULL]]. Two results, reached in different ways, support the conclusion:

- **The boxes.** Thirteen whole boxes can be read in HULL's first piece. Two boxes were counted as equal if at least 90% of their texts agree and stand at the same distances. The tutorial's left and right paddles each hold all 13. Of 200 files outside the tutorial, the best holds 3 and 184 hold none [@5].
- **The list of names.** Every such file begins with a list of the names used in it. HULL does not play this part, but [♐150399](#earlier-use) very likely plays the same file, with its list. The lengths of the names there, and the heights of their letters in the wave, [[test-log-files#do-season-15s-unreal-files-come-from-the-same-pong-game-as-hulls|fit the tutorial's left paddle best]] of 5,336 lists, with a score of 0.803 [@6]. The best list from outside Pong and breakout games has 0.661.

This evidence has limits. Only 3 of the 200 files were saved by version 4.7. Another 88 are of 4.5 and 4.6, which store joints in the same order; the best of them holds 2. The count of boxes was therefore tested on few alternatives of the same version. The tutorial's own ball, of the same version and with 87 boxes, holds only 3 of the 13. The same choice of boxes in another game of that version would agree as well. An older project from which both descend is also possible. One candidate, a Pong project of September 2014, can no longer be fetched and was not compared.

The numbers typed into the boxes agree with the tutorial, but would agree with other projects as well. In the tutorial the boxes keep a paddle on the screen: beyond 1500 or −1500 it is put back to 1499 or −1499. HULL has the same kinds of box. Two of them hold about −1498 and 1498, with the last digit uncertain, and two others a second pair, which could not be read exactly. By one calculation 1500 fits this second pair best, and by a simpler one 1400 and 2400 fit about as well. The lines that join the boxes cannot be read.

HULL's file is not the tutorial's own. The name "LPaddle Speed" does not occur there, where the nearest is "AI Paddle Speed", and the boxes stand in another order. Whether the maker of HULL followed the tutorial or used another person's project is not known. No description of a shape was found in the file, and whether it is related to the pictures is unknown.

### Earlier use of the file <span id="earlier-use"></span>

The first channel had [[test-log-files#do-season-15s-unreal-files-come-from-the-same-pong-game-as-hulls|very likely]] already played this file [@6]. It is the file in ♐150399, a clip of [[season-15-files|season 15]] of August 10, 2015, which plays about 260,500 bytes in six seconds. HULL's boxes stand there in the same order and at the same distance over 20,700 bytes, and the search index before them. The likeness of the boxes is 0.88 at this place and 0.05 at the next best. Where HULL differs from the tutorial, ♐150399 agrees with HULL, in 13 of 13 boxes. The long [[brill-49999#the-sound|BRILL 49999]] of February 2016 very likely plays the file as well. Four further files of season 15 match other parts of the tutorial, and the five very likely belong to one project.

### The two pieces

Between 12.1 and 15.9 seconds the tone at the rate almost vanishes, and the one at twice the rate is stronger. This is explained by two clocks. The ticks of the second piece fall almost midway between those of the first (0.43 of the distance between two ticks), which weakens the tone at the rate and leaves the one at twice the rate.

Both pieces fit the file in ♐150399, which very likely confirms this explanation. In the second piece the low bytes are cut off, so only the pattern of high and low bytes was compared, at each of about 252,000 places in the file:

- The second piece alone, from 15.95 to 20.3 seconds, has a likeness of 0.60 at one place, and the next best place has 0.13 [@7]. Each quarter of the piece, sought by itself, gives the same place. Played backward, or sought in four other files of season 15, no two quarters agree.
- The stretch from 12.2 to 15.85 seconds, read at the ticks of the first piece, fits best exactly where the first piece would go on (0.34, next 0.23). Read at the ticks of the second, it fits best exactly where the second would have begun earlier (0.42, next 0.15) [@8].

::image analysis/hull-page/v2/pieces.png | The two pieces of the file. The top part shows when each piece plays in HULL, and the middle part which part of the file each one is, on an axis that begins at byte 217,500. The bottom graph shows how well each piece fits at its own place in the file. Blue ends and orange begins between the dashed lines, where both are present

HULL therefore plays the end of the file, from about byte 218,150 to 258,900 of 260,500, in two pieces. In the file, the second begins about 3,100 bytes before the first ends, so these bytes are played twice. In the sound the two overlap for longer, 3.8 seconds or about 6,900 bytes, because the second piece begins before the first has reached that place in the file.

The first piece was compared byte value by byte value, the second only by its pattern. Another saved version of the same Blueprint could have the same pattern at its end. One file for both is therefore very likely and not proven.

mnat had also described two overlapping tracks, and withdrew this on December 25, 2026, because the test could not tell one track from two on known files. The comparison above is of another kind. [[test-log-files#what-does-hulls-second-piece-say|Only texts of the engine]] have been read in the second piece.

### Version 4.7

Public files show in which version of the engine each part of the format was introduced [@9]. The first two columns count the public Blueprints that contain the part. The last gives the difference between HULL and the joints as that version stores them, as the median of 13 places, in units of a byte, where a lower value is a better fit. The values fall into two groups, 4.9 to 9.0 and 38.1 to 42.5.

| Version | Search index | The sentence | Joints |
| --- | --- | --- | --- |
| 4.4 | 0 of 125 | 0 of 125 | 42.5, no |
| 4.5 | 0 of 172 | 0 of 172 | 5.0, agrees |
| 4.6 | 0 of 348 | 0 of 348 | 4.9, agrees |
| **4.7** | 160 of 499 | 91 of 499 | 9.0, agrees |
| 4.8 | 241 of 740 | 143 of 740 | 39.5, no |
| 4.9 and 4.10 | 285 of 1,044 | 170 of 1,044 | 38.1, no |

Only 4.7 agrees in all three columns. The joints exclude 4.8 and later but do not separate 4.5 to 4.7; the index and the sentence do. Test versions released between 4.6 and 4.8 are not excluded. By another method mnat limited the version to 4.6 or 4.7. The date is compatible with version 4.7, because the file existed on August 10, 2015, when ♐150399 was posted. The test log describes [[test-log-files#which-version-of-unreal-saved-the-blueprint-in-hull|the version]] and [[test-log-files#which-files-are-played-in-hull-and-broad|the texts, with all failed tests]].

### Searches for a public copy

No public copy of the file was found. This project compared about 11,000 Unreal files, and [[test-log-files#does-a-search-with-short-pieces-name-the-file-behind-another-sound|later 25,928 files]] of many kinds. The 22 other Pong and breakout projects examined do not hold the name. mnat [searched 4,295 public Blueprints](https://github.com/MaheshNat/unfavorable-semicircle) of versions 4.6 and 4.7 (December 25, 2026; not repeated here). By mnat's own account that search left out games of Pong, paddles and breakout, the kind to which the file very likely belongs. The templates supplied with the engine were not available.

Files of the Unreal Engine 4 are also played elsewhere. The noises of [[holdout#the-file-behind-the-noises|HOLDOUT]] were very likely cut from the search index of a Blueprint, and [[belt#unreal|⊕BELT]] and [[rate|⊕RATE]] play one too.

<details class="data" markdown="1"><summary>How the file in the sound was tested further <span id="fold-the-typed-numbers-level-the-two-channels-further-controls-an"></span></summary>

- **Numbers.** The first pair, in two boxes that build a position, stands at 0:04.3 and 0:10.4. The second, in two boxes that compare numbers, stands at 0:07.1 and 0:07.7, and very likely also differs only by the minus sign. The calculation that puts 1500 first of 8,999 limits assumes that the limit is one more than the position, as in the tutorial.
- **Another search by mnat.** It covered 466 packages from Epic, the maker of the engine. None of them was of version 4.6 or 4.7, so it could not have found the file.
- **Picture and sound.** mnat noted, as unconfirmed, that both change together at 12.0 seconds. The light rises at 11.9 seconds and the second piece begins at 12.1. One such agreement can be a coincidence.
- **Level.** The sound is [[dc-offset|off-center]], with an average of −0.82 of full scale. The cause is the file: most of its bytes are 0 or small, and byte 0 is the lowest height. From 0.8 to 12.1 seconds the wave is within 5% of the lowest height for 65% of the time.
- **Channels.** The two channels are almost the same. The community wiki reports a slight difference in the last four seconds. In the WebM copy the difference between left and right swings by 0.011 to 0.017 from 0:16 to the end, and by at most 0.005 before. In the MP4 copy it is about a quarter of that, and the two differences are unrelated (likeness 0.13 at most). They therefore very likely arose in compression. [Other videos](/wiki/file/analysis/side-difference/CHECKS.txt) show the same.
- **Search index.** Its 615 characters, turned into sound again, have a likeness of 0.97 with HULL, and 0.14 in 300 other orders. They were read from this sound, so the rising numbers are the evidence and not this score.
- **Boxes.** Two limits for reading names and lengths were widened after a first run had given 11 of 12 boxes.
- **Same file as the tutorial.** HULL's bytes were cut into rows of 120 and laid on the tutorial's files. At one common place 23.2% of the rows agree with its paddles, where 60% had been required for the same file.
- **Overlap by sum.** Bytes of public Blueprints that fit each of the two clocks were turned into sound and added. The sum has a likeness of 0.84 with the stretch from 12.1 to 15.9 seconds. It is 0.49 if the second piece is taken from another place, and 0.75 if a single, louder piece is used.
- **Overlap by addition.** Four seconds of each piece, taken from where it sounds alone, were added by this project. The tone at the rate fell from 19 times its surroundings to 6.9. In HULL it is 2.7.
- **First criterion not met.** Of the peaks of the wave in the overlap that stand alone, 78% lie on one of the two clocks, where 80% was required beforehand and chance gives 48%. A second count, with another rule for a peak, gave 65%.
- **Second criterion not met.** The first comparison of the second piece with ♐150399 gave 0.41 at the same place, where 0.7 was required. The later one, described above, had this place as a lead and was set up for cut-off bytes, with criteria written before it was run.
- **Distances of 4.** Before the texts were found, values 4, 8, 12 and more places apart were seen to be more alike than others, by 0.042 in the first part and 0.066 in the last; in 1,000 mixtures of the distances none reached this. Files that store four-byte numbers have this property.

</details>

## Date and name

The community wiki gives March 29, 2017, five days after [[dual|DUAL]] ended and about twelve hours before [[broad|BROAD]] began, whose sound also holds computer files, at another rate. The first post on Reddit, by vyzel_, is of 03:38 UTC on March 30. The wiki finds the style related to that of [[love|LOVE]], and more loosely to [[crem|CREM]] and [[sqen|RESQEN]]. In the same thread a user with a deleted account saw a hand in the preview picture. The [[answers|2022 answers]] do not mention HULL.

The wiki lists three meanings: the body of a ship (compare [[brine|BRINE]] and [[port|PORT]]), one of the places called Hull in England, Quebec and the US, and in geometry a [convex hull](https://en.wikipedia.org/wiki/Convex_hull), the tightest shape that wraps a set of points. No evidence favors one of them over the others.

## Open questions <span id="what-is-unknown"></span>

- The object that the pictures show, if they show one.
- The author of the Blueprint, and whether it is public. A file whose search index ends in the same 615 characters, with the same boxes after it, would settle the question.
- The reason why the file was cut in two, and why the pieces overlap.

<details class="data" markdown="1"><summary>Repeating the measurements, and corrections to this page</summary>

The scripts run from the project folder. They require Python with numpy, matplotlib and Pillow, and ffmpeg. `MP4` is the file `♐HULL.mp4` in the folder "Second YouTube" of the [[downloading|archive of 2023]]. The expected output is in the `.txt` file of the same name; that of the first `draw.py` is in `steps.txt`. The sound of ♐150399 is read from `analysis/season15/inputs/noise.pkl`, the average of its copies in season 15.

    python3 -B analysis/hull-page/measure.py
    python3 -B analysis/hull-page/draw.py
    python3 -B analysis/hull-page/v2/again.py MP4
    python3 -B analysis/hull-page/v2/second_piece.py
    python3 -B analysis/hull-page/v2/overlap.py
    python3 -B analysis/hull-page/v2/draw.py

Times on this page are those of the WebM copy, which is the one played above. In the MP4 copy, on which the name and the numbers were read, everything comes 0.04 seconds later.

Read without a list of words, the name "LPaddle Speed" comes out as "MPaddle!Sqdec". One criterion of this reading, set beforehand, was not met: 90% of the bytes in known texts had to be exact, and 57% were.

**Corrections.**

- **The missing rate.** The page said that no rate is found from 12 to 16 seconds because the sound was made louder there and cut off. The cause is the overlap of two pieces, whose clocks differ.
- **The rate.** The page gave 1,829.75 to 1,829.77 beside 1,829.725. The first values were read in coarser steps.
- **The two pieces.** The page said that it was not known whether they come from one file. Both were found in the file of ♐150399.
- **The searches by mnat.** The page did not say that games of Pong were left out of one search, and that the other held no file of the right version.
- **The search index.** The page placed it in the first 0.7 seconds. It lies from 0.12 to 0.79 seconds.

</details>
