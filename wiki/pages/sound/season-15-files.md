---
title: "Season 15: files played as sound"
order: 7
also: {first-channel: The numbered videos}
tags: [computer file as sound, game file, sound used again, found by the community, found by this project]
date: 2015-08-10
summary: "On August 10, 2015, the first channel posted 406 clips with harsh noises, of which 19 are different. Fourteen of the 19 are proven to be computer files played as sound: a fire effect of the Unreal game engine, five more Unreal files, five JPEG pictures, one of them used twice, and one unidentified file, also used twice."
sources: [Original_unnamed_series, audio_composites]
evidence:
  - analysis/season15-page/v2/claims.tsv | each statement of this page and how it was checked, December 25, 2026
  - analysis/season15-page/v2/check.py | the number of videos, the times and the worked example measured again
  - analysis/season15-page/v2/check.txt | its results
  - analysis/season15-page/v2/programs.txt | the programs of this page run again, with their time and memory
  - analysis/mnat-repo/files/finder.txt | the repeated name in ♐809259
  - analysis/mnat-repo/files/small.txt | the rows of ♐832347
  - analysis/season-15-page | all scripts and drawings of this page
  - analysis/season-15-page/fire_check.txt | 9,325 other Unreal files
  - analysis/season15/ue4/fire_match.py | matches a noise to the fire effect
  - analysis/season15/ue4/fire_control.txt | ten other versions of it
  - analysis/sound-pages/facts.py | three results again, with separate code
  - analysis/sound-pages/facts.txt | its output
  - analysis/season-15-page/engine_version.txt | the version of Unreal
  - analysis/season-15-page/jpeg-four-five.txt | labels in pictures 4 and 5
  - analysis/season15/ue4/names.py | reads the names in the Unreal files
  - analysis/season15/ue4/clips.py | their number formats
  - analysis/season15/files/README.txt | the noises
  - analysis/season15/files/hdr.txt | labels in pictures 1 to 3
  - analysis/season15/files/same_file.txt | one JPEG in two formats
  - analysis/season15/files/direct.txt | against 9,361 public files
  - analysis/season15/files/gsm.txt | the phone noises against 7,996 public files
  - analysis/unreal/results/gsm.txt | the same against 2,968 other files
  - analysis/season15/jpeg-recovery/README.txt | reading the pictures in the JPEGs
  - analysis/season15/jpeg-recovery/results/checks.txt | its tests
  - analysis/gsm-bytes/isgsm.txt | how well GSM explains them
  - analysis/fresh-reader/brine_season15_by_hand.txt | the label and the first row, repeated by a reader
---
Season 15 is a group of 406 short videos that Unfavorable Semicircle posted on its [[original-series|first YouTube channel]] on August 10, 2015, from 18:05 to 19:24 UTC ([timeline](/wiki/timeline-viewer#2015-08-10T17:50/2015-08-10T18:20)). The channel posted more than 48,000 short videos, titled with ♐ and a number, and divided by the community into [[original-series#seasons|seasons]]. In most of them a voice reads a letter or a digit. Those of season 15 have a noise instead, and share only 19 different noises. Fourteen of the 19 are computer files that were opened in a sound program and played as if they were recordings. They hold twelve files, two of which were used twice.

::video original-series@917263 | ♐917263, one of the 406 videos. Its harsh noise lasts 0.8 seconds, and the volume should be reduced before playing

::sound analysis/season-15-page/fire-noise-then-file.mp3 | The noise of ♐917263 and, after a gap, the file `Blueprint_Effect_Fire.uasset`, a flame effect of the game engine Unreal, played as sound by this project. Both were made quieter. They sound alike because they are the same file

<span id="certainty"></span>

| Statement | Certainty |
| --- | --- |
| The noise of ♐917263 is [the file `Blueprint_Effect_Fire.uasset`](#the-fire-effect), supplied with the Unreal Engine 4, a program for making games | Proven[@4] |
| Five further noises are [files of the Unreal Engine](#five-more-are-unreal-files): four Blueprints and one level. Their exact files are not known | Proven for the kind of file[@3] |
| These five belong to one game of Pong, built after a public tutorial | Very likely[@5] |
| Six noises hold [five JPEG pictures](#the-jpeg-pictures), one of them twice. Only a coarse layer of each can be drawn, and what they show is unknown | Proven for the kind of file[@1][@3] |
| ♐621998 and ♐318834 play [one file in two ways](#one-file-both-ways). The file itself has not been identified | Proven[@8] |
| ♐781246 is a file played as [the sound of a mobile phone](#played-as-phone-sound) | Very likely[@7] |
| ♐838362 is a file as well | Possible[@7] |
| ♐984586, ♐832347 and ♐199018 were files other than sound | Unknown |
| The sound program was Audacity | [Likely](#the-sound-program) |
| Why these files were chosen, and whose they were | Unknown |

The words of certainty have [[how-this-project-works#degrees-of-certainty|fixed meanings]], in which "proven" requires that chance is excluded and that every other explanation considered fails.

## One file from sound to picture: ♐970558 <span id="the-jpeg-pictures"></span><span id="from-sound-to-picture-970558"></span>

A computer file is a list of numbers from 0 to 255, called **bytes**, and a digital sound is a list of heights of a wave. [[audio-composites#how-a-file-becomes-sound|A sound program can therefore open any file as sound]], and the bytes can be calculated back from the heights. The example is ♐970558, whose noise lasts 0.28 seconds.

::sound analysis/season-15-page/jpeg-970558.mp3 | The noise of ♐970558, made quieter

::image analysis/season-15-page/worked.png | The four steps from sound to picture. Panels 1 to 3 were drawn by this project from the sound of the video, without cleaning. Panel 2 does not show bytes below 0. In panel 3 a height of −1 is black and 1 is white. Panel 4 is the community's file without its first five rows. Both pictures are 16 points wide and 128 high, stretched to a square

### From heights to bytes

The video has 44,100 heights a second, on a scale from −1 to 1 with silence at 0. In plain 8-bit sound each height is one byte, and byte = height × 128 + 128. Height 7,748, counted from 0, stands at 7,748 ÷ 44,100 = 0.1757 seconds. It is 0.93, and 0.93 × 128 + 128 gives 247; with the unrounded height the result is 248. This height and the thirteen after it are:

| | |
| --- | --- |
| Heights, rounded | 0.93, 0.56, −0.96, −0.91, −0.79, −1.08, −1.03, −1.02, −0.82, −0.82, −1.17, −0.99, −0.87, −0.99 |
| As bytes | 248, 200, 5, 12, 27, −10, −4, −3, 23, 23, −22, 1, 17, 1 |
| JPEG standard | 255, 218, 0, 12, 3, 1, 0, 2, 0, 3, 0, 0, 0, 16 |

YouTube's compression has blurred the heights. The bytes read are therefore 12 off on average[@2], and some fall outside 0 to 255.

### From bytes to a kind of file

The third row of the table is a label from a **JPEG file**, the usual format for photographs. A JPEG can store its picture in layers, from coarse to fine, with a label before each. The standard fixes the bytes of a label, so their sound can be calculated without knowledge of the picture.

The fourteen bytes alone do not show the place, because they fit as well at several earlier places, where similar labels begin. The common program libjpeg writes five short tables, each with its label, before this one. The whole row of 184 bytes, [listed below](#the-184-bytes), was therefore tried at every place in the noise. Here it is 0.85 at one place, at which the row begins at height 7,578 and ends with the fourteen bytes of the table, whereas more than 200 bytes away it is 0.30 at most[@1].

### From bytes to a picture

The layer begins directly after the label, at height 7,762. It holds single bits, each black or white, one for the brightness and two for the color of every block of 8 × 8 pixels. Other layers of a JPEG are packed so tightly that one wrong bit spoils the rest, but this one is not packed.

- **The size.** The first bit of a byte agrees with that of the byte 48 places later in 98% of the cases, and 47 or 49 places later in 77 to 78%[@1]. A row therefore has 48 bytes, or 384 bits, which is 128 blocks with 3 bits each. The layer is followed to its end by 128 such rows, 6,144 bytes. This is right for a picture of 1024 × 1024 pixels, or up to 7 fewer in either direction. All five pictures have this size.
- **The points.** The first bit of a byte decides whether the height is above or below the middle, 128, which the blur seldom changes. In every third byte, beginning with the first, this bit is a brightness. Every third height alone therefore gives panel 3, with 16 columns, one for every eighth block.
- **The first row.** Bytes 1, 4, 7, 10 and 13 of the layer are read as 12, 130, 149, 125 and 16. Above the middle counts as 1, so they give 0, 1, 1, 0, 0. The eleven others up to byte 46 lie between −9 and 12 and give 0. The row is 0110000000000000, a white mark near the left edge at the top of panel 3[@10]. [The sound viewer](/wiki/sound-viewer#clip/original-series/970558&t=0.17601&s=0.13932&view=rows&px=1&w=48) shows the rows with all 48 values.

### Comparison with the picture of 2024

N25_CT13, a member of the community, found a small [[audio-composites|picture]] in this sound in July 2024, before the kind of file was known. The file is 16 pixels wide and 133 high. Its red, green and blue values, one after another, have a [[words#term-match-correlation-or-likeness|likeness]] of 0.994 to the heights[@2], and it begins five rows before the layer. Its brown is not the color of the original. Where the brightness is 1 and both colors are 0, the bits run 100100100…, which makes the bytes 146, 73 and 36, and these are brown when they are read as red, green and blue. The sound averages 146, 73 and 38 there[@2].

<details class="data" markdown="1"><summary>The row of labels: its 184 bytes, drawn at its best place and tried at the others</summary>

<span id="the-184-bytes"></span>The row has five parts of 34 bytes, then the fourteen bytes in the table above. Each part belongs to one layer without content, and consists of:

- a table with one entry: 255, 196, 0, 20, *a*, 1, then fifteen times 0, then the entry
- the label of the layer: 255, 218, 0, 8, 1, *b*
- two bytes of the layer itself.

In the five parts, *a* is 16, 17, 17, 16 and 16, and *b* stands for five bytes:

- part 1: 1, 0, 1, 5, 2
- part 2: 3, 1, 1, 63, 1
- part 3: 2, 1, 1, 63, 1
- part 4: 1, 0, 6, 63, 2
- part 5: 1, 0, 1, 63, 33

The search used neutral values for the entry (0) and for the two bytes of the layer (127, 127), because they depend on the picture. In an empty layer of 128 × 128 blocks they are 224, 0 and 1. With these the likeness at the same place is 0.97, against 0.82 to 0.83 with the neutral values, both without imitating the blur, and 0.34 at most more than 200 bytes away ([program](/wiki/file/analysis/fresh-reader/brine_season15_by_hand.py), [figures](/wiki/file/analysis/fresh-reader/brine_season15_by_hand.txt)). The drawing shows the neutral values, so its second peak in each part leans.

::image analysis/season-15-page/jpeg-header.png | The noise predicted from the JPEG rules, the noise of ♐192733, which is the same as that of ♐970558, and their likeness at each place. The noise can also be examined [in the sound viewer](/wiki/sound-viewer#clip/original-series/970558&t=0&s=0.5&f=0-24000)

Depending on how the blur is imitated, the likeness is 0.84 to 0.85[@1]. The next best places are 34 bytes to either side (0.74 to 0.76), the length of one part, where the row overlaps itself. Half of all places lie between −0.03 and 0.03. The same bytes in shuffled order reach 0.42 at most, in 20 orders tried at all places[@1].

</details>

## All 19 noises <span id="what-we-have-identified"></span><span id="identified-files"></span>

Each noise is named by the first video that has it. "Played as" is the **number format**, the rule by which bytes became heights[@3]. "Kind proven" means that the kind of file is known, but not which file.

| Noise | Videos | File, and size in bytes | Played as | Recognized by | Certainty |
| --- | --- | --- | --- | --- | --- |
| ♐917263 | 21 | Unreal's fire effect, 8,332 | 8-bit, stereo, 5,000 a second for each ear | The genuine file | Proven |
| ♐809259 | 23 | Unreal file, about 959,000 | 8-bit, stereo | Names, and rows of 28 and 68 | Kind proven |
| ♐150399 | 19 | Unreal file, about 260,500. [[brill-49999#the-sound|BRILL 49999]] plays it too, and very likely [[hull|HULL]] | A-law | Names, and rows of 28 and 68 | Kind proven |
| ♐176309 | 18 | Unreal file, about 98,000 | 8-bit signed | Names, and rows of 28 and 68 | Kind proven |
| ♐990284 | 20 | Unreal file, about 153,000 | 16-bit | Names, and rows of 68 | Kind proven |
| ♐719594 | 17 | Unreal file, about 73,000 | 16-bit | Names, and rows of 68 | Kind proven |
| ♐192733 | 22 | JPEG 1, about 13,000. ♐970558 has it too | 8-bit | Labels and a layer | Kind proven |
| ♐958540 | 26 | JPEG 2, about 13,600 | A-law | Labels and a layer | Kind proven |
| ♐86016 | 16 | JPEG 3, about 13,600. ♐8338, which mnat left open, has it too | A-law | Labels and a layer | Kind proven |
| ♐183263 | 20 | JPEG 4, about 120,000 | µ-law | Labels and a layer | Kind proven |
| ♐657683 | 20 | JPEG 5, about 196,000 | µ-law | Labels and a layer | Kind proven |
| ♐456844 | 21 | JPEG 5 again | VOX ADPCM, [[test-log-files#which-other-soundtracks-are-files-opened-in-a-telephone-format|very likely]] | Its steps follow ♐657683 | Proven, same file |
| ♐621998 | 26 | Unidentified, about 148,000 | GSM | Repeated blocks, and agreement with ♐318834 | Proven that it is a file, and GSM |
| ♐318834 | 25 | The same file | One byte a value; the rule is not known | Agreement with ♐621998 | Proven, same file |
| ♐781246 | 14 | Unidentified, about 170,000 | GSM | Repeated blocks, which GSM can produce | Very likely |
| ♐838362 | 21 | If a file, about 34,000 | If a file, GSM | One repeated block | Possible |
| ♐984586 | 28 | None found. A steady noise | – | [[soundtracks#which-were-once-mp3s|Once an MP3]] | Unknown |
| ♐832347 | 30 | None found | – | [[soundtracks#which-were-once-mp3s|Very likely once an MP3]] | Unknown |
| ♐199018 | 19 | None found. A smooth thump, perhaps ordinary sound | – | – | Unknown |

All but the first were played at 44,100 values a second.

<details class="data" markdown="1"><summary>The number formats, and the missing first bytes</summary>

- **8-bit.** One byte is one height, where 0 is the lowest, 128 the middle and 255 the highest.
- **8-bit signed.** 0 is the middle, 1 to 127 lie above it, 128 to 255 below.
- **A-law and µ-law.** One byte is one height, by a table of the telephone networks, with finer steps near the middle.
- **16-bit.** Two bytes make one height. The second decides nearly all of it, so the first is mostly lost. In Unreal's 16-bit noises only every second letter is read.
- **ADPCM.** Half a byte is one step up or down. VOX and IMA differ in the size of the steps.
- **GSM.** 33 bytes make 160 heights. This is the format of older mobile phones.

The format was found by trial. For JPEG 1 the labels fit at 0.84 as plain 8-bit, and at 0.67 at most in the three other one-byte formats. For JPEG 2 and 3 the figures are 0.80 (0.81 with another imitation of the blur) against 0.55, and 0.73 against 0.59 at most, for A-law[@3].

Where it could be checked, a noise starts a little way into its file: 48 bytes in the fire effect, 448 values in the single-channel noises. The reason is unknown. ♐984586 and ♐832347 passed through an MP3, which does not decide whether they were files. ♐832347 repeats in rows of 384 values (likeness 0.46 and 0.41 on the two sides, and at most 0.15 one value beside it), as mnat [found](https://github.com/MaheshNat/unfavorable-semicircle) in ♐61460, which has the same noise. This suggests a table or a picture, but the kind of file is unknown. [[test-log-files#do-mnats-remaining-findings-on-sounds-and-signs-hold|A cycle of 32 values within a row]], also first reported by mnat, and [[test-log-files#is-61460-an-uncompressed-picture-and-what-is-8338|a test for an uncompressed picture]], whose criterion was not met, did not decide it. The 30 clips with this noise are the same sound bit for bit, so they give no second reading.

</details>

<span id="the-sound-program"></span>The noises do not show with which sound program they were made. Audacity, a free sound editor, offers all these formats [[audio-composites#the-program-that-may-have-been-used|in one window]], but other programs read them too. It is likely, because [[locus#saved-with-audacity|the files in LOCUS]], a series of November 2016, were turned into sound with it. The fire effect was very likely brought to 44,100 heights a second by [[programs#libsoxr|libsoxr]], a method that Audacity uses and that the program SoX uses as well.

## The fire effect <span id="one-is-unreals-fire-effect"></span><span id="the-fire-effect-step-by-step"></span>

The file behind ♐917263 is the only one of the twelve that is known by name and held for comparison.

::image analysis/season-15-page/fire.png | The noise of ♐917263 (top), two thousandths of a second of it with the numbers read (middle), and the same numbers as bars, with those of the genuine file in orange (bottom)

1. **The speed.** Only 0.10% of the energy lies above 2,500 Hz ([sound viewer](/wiki/sound-viewer#clip/original-series/917263&t=0&s=1&f=0-8000)). A sound made of 5,000 numbers a second has this limit. A recording with little treble has it too, so the limit gives only the speed to try.
2. **The numbers.** The wave of each channel was read 5,000 times a second, and the two lists were joined, left and right in turn.
3. **The words.** Computers store letters as numbers, for example B as 66 and l as 108. The numbers read are typically 6 off, which hides single letters. Unreal files, however, begin with a list of names in alphabetical order, each preceded by its length. For each length, the best-fitting name was chosen from about 48,000 found in public files. Some choices are wrong, but five names agree in containing `Blueprint_Effect_Fire`.
4. **The genuine file.** The file of this name has 8,332 bytes. Its first 48 are missing from the noise, and the other 8,284 follow it with a likeness of 0.990[@4]; a second program, which reads the heights between the samples in another way, gives 0.994. Among them is the serial number, 16 random bytes that Unreal writes anew each time a file is saved. In the noise they are 15.2 off (root mean square), whereas the best of 200,000 random serial numbers is 42.0 off.

::image analysis/season-15-page/scores.png | The likeness of ♐917263 to the fire effect (orange) and to 9,325 Unreal files unrelated to it (gray), of which none exceeds 0.44. The height of a dot has no meaning

<span id="public-sources-of-the-files"></span>The Unreal Engine is free from its maker, Epic Games, and the fire effect belongs to its starter content, an optional set of examples. [[repeat#a-computer-file-from-noise|A public archive]] gives out the exact file. The match does not show how the maker of the videos came by it.

## Five further Unreal files <span id="five-more-are-unreal-files"></span>

::sound analysis/season-15-page/unreal-809259.mp3 | Six seconds of ♐809259, made quieter

The kind of file follows from its tables. Four of the files are, like the fire effect, of the kind called **Blueprint**, which holds the logic of a game, that is, what an object does and when. The fifth, ♐719594, is a level. An Unreal file has a list of names, then a table with 28 bytes to a row, then one with 68. In rows of the right length such a table has upright columns:

::image analysis/season-15-page/tables.png | Tables in the genuine fire file (top) and in the noise of ♐809259 (bottom). Each small square is one byte, from black for 0 to white for 255. The columns differ in detail because the files differ, and because the noise is blurred

All five noises have rows of 68 just after the list[@3]. In the three that are not 16-bit, the rows of 28 were found between them. The lists hold Unreal's own names, such as `EdGraphPin` and `SimpleConstructionScript`, although any single name can be wrong.

The five files very likely come from one game of Pong, built after the public video tutorial ["How to Make Pong In UE4"](https://www.youtube.com/playlist?list=PLSfh6YsA0Lhu8r5xVSp5pnMziDkdt-vrW) of March 2015. The names in each noise were [[test-log-files#do-season-15s-unreal-files-come-from-the-same-pong-game-as-hulls|compared with 5,336 public lists of names]], and each noise is most like a different file of the tutorial[@5]. The score is 1 for a complete agreement of the lists:

| Noise | Part of the game | Score | Best file outside such games |
| --- | --- | --- | --- |
| ♐809259 | The ball | 0.801 | 0.542 |
| ♐150399 | The left paddle | 0.803 | 0.661 |
| ♐176309 | The horizontal border | 0.851 | 0.822 |
| ♐990284 | The screen display | 0.774 | 0.631 |
| ♐719594 | The level for one player | 0.699 | 0.493 |

♐176309 also holds the name `BP_HorizontalBoundry`, with the tutorial's spelling mistake. The files are not the tutorial's own copies: the left paddle is about 48,000 bytes larger and very likely has a value named "LPaddle Speed". Whose version they are is unknown.

One of the five was played twice, and very likely three times. The file of ♐150399 returns on the second channel in [[brill-49999#the-sound|BRILL 49999]] of February 2016, 18 times slower ([[test-log-files#which-unreal-files-are-played-in-brill-49999|proven]]), and in [[hull|HULL]] of March 2017 ([[test-log-files#do-season-15s-unreal-files-come-from-the-same-pong-game-as-hulls|very likely]]). In LOCUS the maker played [[locus#files-in-the-sound|a library]] that Epic Games ships with another Unreal game. Unreal is free and widely used, so this shared source is compatible with one maker without proving one.

♐809259 is proven to begin with a search index, a list by which the engine's editor finds words. From 1.29 to 7.61 seconds the right side repeats one name about 2,100 times: `FindInBlueprintManager`[@11]. The name occupies one side only, because the index stores two bytes for each letter, of which the second is 0. mnat [published this](https://github.com/MaheshNat/unfavorable-semicircle) on December 25, 2026, with 1,896 to 1,979 copies. [Separate code](/wiki/file/analysis/mnat-repo/files/finder.txt) of this project confirms it.

<details class="data" markdown="1"><summary>What the names show about the file <span id="fold-what-the-names-describe-a-test-of-the-names-the-search-index"></span></summary>

mnat had found independently that ♐176309 and ♐809259 are Blueprints, that ♐917263 is the fire effect, and that ♐456844 is 4-bit ADPCM. mnat considers ♐150399, ♐719594 and ♐990284 not to be Unreal files, but tested them only as 8-bit sound, whereas they are A-law and 16-bit.

The names were tested by the table with rows of 28, which lists what the file uses. Each row points to names in the list, so a right reading makes sense. The rows were read as they are, and three times in shuffled order:

| Noise | Rows that made sense | Shuffled, best of three |
| --- | --- | --- |
| ♐176309 | 23 of 24 | 17 |
| ♐150399 | 45 of the 47 tested ([[test-log-files#which-unreal-files-are-played-in-brill-49999|of 52]]) | 35 |
| ♐809259 | 73 of 108 | 46 |

Shuffled rows also give many false readings. ♐990284 and ♐719594 have not had this test. Names that occur in no public file cannot be read.

::evidence analysis/season15/files/imports_fa8ce465.txt | the parts that ♐150399 uses, line by line
::evidence analysis/season15/files/imports_controls.txt | the same reading on shuffled data

For the search index of ♐809259, this project's code first averaged the commonest passage of the sound without being told the name. The name, with the highest pitches removed as in the video, then differs from the average by 5.1 of 255 levels, and the best of 5,000 other orders of its letters by 7.6[@11]. The value 13 places before each name rises from copy to copy, as a number that counts them would.

The files were very likely saved in Unreal 4.7, of February 2015, or a version close to it. The name `EventSignatureName`, read in all five, is in 995 of 11,061 public files, none newer than 4.7. The name `bVisualizeComponent`, read in three, is in 1,334, none older than 4.7. ♐990284 has no name that sets so late a lower limit. In ♐719594 a short name, `Shapes`, points to a later version, so one of its names was misread.

</details>

## The five pictures <span id="visible-content"></span><span id="what-they-show"></span>

::image analysis/season-15-page/layers.png | The one-bit layer of each of the five pictures, cleaned by this project by comparing each block with its neighbors. The last panel is a color layer of picture 4

The layer that can be drawn is not the picture itself. A JPEG stores the brightness of a block as a whole number, and this layer holds its last bit, which is 0 for even and 1 for odd numbers. A smooth slope therefore turns into bands, as between contour lines on a map.

- **Pictures 1 and 2** are almost the same picture, smooth, in a few neighboring shades. The streaks at the bottom right of picture 2 may be errors of reading.
- **Picture 3** is full of small shapes.
- **Picture 4** is a detailed picture in color. Long level bars are crossed by upright shapes.
- **Picture 5** has broad curved bands and almost no color. It resembles pictures 1 and 2, but a test showed no link.

<details class="data" markdown="1"><summary>The brightness of pictures 1 and 2, and the color layers of 4 and 5 <span id="fold-the-brightness-of-pictures-1-and-2-and-the-colour-layers-of"></span></summary>

In pictures 1 and 2 the brightness steps themselves were read from the first, packed layer, with the one-bit layer as a guide. In rows 3 to 109 of 128 the two pictures agree in 99.4% of the blocks. One method read both, so a shared error would not show. With a wrong one-bit layer as guide, the result was clearly worse in only one of four runs, so these steps are less certain than the outlines.

::image analysis/season15/jpeg-recovery/results/pair_levels.png | The brightness steps of pictures 1 (left) and 2 (right), with the contrast stretched. The striped part of the second could not be read

::image analysis/season15/jpeg-recovery/results/a77b5c54_layers.png | The layers of picture 4, with brightness on the left and the two color values in the middle and on the right. The color values contain shapes too, so the picture is not gray

::image analysis/season15/jpeg-recovery/results/425f50ca_layers.png | The layers of picture 5, in the same order. The color panels are almost entirely black

</details>

<span id="picture-5-twice"></span><span id="picture-5-played-in-two-formats"></span>Picture 5 was played in two formats. ♐657683 holds it with one value for each byte, and ♐456844 with two. The first therefore predicts every second step of the other, and [the prediction holds](#tests)[@6].

<details class="data" markdown="1"><summary>How the two noises were compared <span id="fold-the-shift-between-the-two-and-vox-against-ima"></span></summary>

In ADPCM the first bit of each half-byte says whether the wave steps up or down; in µ-law the first bit of a byte says whether it lies above or below the middle. The shift of 224 bytes results if both sounds lack their first 448 values: 448 bytes in one, 448 half-bytes in the other. VOX and IMA store the direction of a step in the same way, so this test cannot tell them apart. They are distinguished by the spectrum, which for ♐456844 differs from test files read as VOX by 0.34 dB on average, and from those read as IMA by 2.01 dB.

</details>

## Files played as phone sound <span id="played-as-phone-sound"></span>

::sound analysis/season-15-page/phone-621998.mp3 | Eight seconds of ♐621998, made quieter

Three noises repeat in steps of 160 values ([a tenth of a second of ♐621998](/wiki/sound-viewer#clip/original-series/621998&t=2&s=0.1&f=0-24000&detail=0.25)). This is the block size of **GSM**, the sound format of older mobile phones. A GSM player reads 33 bytes at a time and turns them into 160 values. It accepts a piece only if its first byte is from 208 to 223, and otherwise repeats the last block. Any other file therefore gives one block many times, then another[@7].

| Noise | Blocks | New blocks | A new block, on average |
| --- | --- | --- | --- |
| ♐621998 | 4,483 | 279 | 1 in 16.1[@7] |
| ♐781246 | 5,142 | 367 | 1 in 14.0 |
| ♐838362 | 1,038 | 2 | 1 in 519[@7] |

Of the 256 possible bytes 16 are accepted, so random bytes, which a compressed file resembles, give 1 in 16. The first two rates fit this. ♐838362 repeats one block almost throughout, as a loop would[@7]. [[lock#the-right-channel|LOCK's right channel]] behaves alike, but [[test-log-files#are-forty-season-15-videos-locks-right-channel-at-full-speed|its blocks are others]].

### One file played in two ways <span id="one-file-both-ways"></span>

Each new block in ♐621998 marks a piece of its file that starts with a byte from 208 to 223. A noise that plays the same file with one value for each byte should stand at one steady level, whatever its format, in just those places. Of the 16 noises without blocks, ♐318834 does:

::image analysis/season-15-page/phone.png | Comparison of the two noises. The upper part shows that ♐621998 repeats each block until a new one is accepted. In the lower part each dot is the level of ♐318834 where a block starts, orange where ♐621998 starts a new one, and the lines are the averages

At the 279 places where ♐621998 starts a new block (the first 14 blocks, which hold none, are missing from ♐318834), ♐318834 averages 0.25, and at the 4,190 others −0.02[@8]. The best fit is with no shift, as expected if both start at the same place in the file, and each half of the places gives this answer alone. Both give a file of about 148,000 bytes, which has not been recovered.

<details class="data" markdown="1"><summary>How the two noises were tested as one file <span id="fold-gsm-tested-on-single-blocks-the-level-of-318834-in-each-form"></span></summary>

For about 20 blocks of each noise the best block that GSM can produce was sought, and the part of the sound that it does not explain was measured:

::image analysis/season-15-page/gsm-fit.png | Share of the sound that GSM cannot explain. A ring is the middle value and a bar the middle half of the blocks. "Known" are files played as GSM by this project, and "not GSM" is its own sound of repeated blocks of noise

The middle values are 0.81% for ♐621998, 0.41% for ♐781246 and 4.73% for the sound that is not GSM. The criterion set beforehand was that 70% of the blocks stay under 1.07%, as only 5% of those that are not GSM do. ♐781246 meets it with 78%, but ♐621998 does not, with 52%, and is proven by the comparison with ♐318834.

In the possible formats of ♐318834, bytes from 208 to 223 lie at 0.63 to 0.74 in 8-bit sound, below −0.25 in signed, and at 0.00 to 0.03 in A-law and µ-law. The blur lowers 0.63 to 0.74 to about 0.50, still twice the 0.25 measured[@8]. Half volume would explain the average, but not the spread.

On weak evidence the file is a sixth JPEG. It has a stretch in rows of 48 bytes, measured at about 4,500 bytes. The one-bit layer of picture 4, measured in the same way, gives 5,277 of its 6,144. ♐809259, an Unreal file, has rows of 48 too. No JPEG labels have been found in ♐318834, and no picture has been drawn.

<span id="reading-the-phone-files"></span><span id="reading-the-files-from-the-phone-sound"></span>A method of reading the bytes was tried on two known files played as GSM. The median over 50 blocks was 55.0% of the bits for a Windows program, and 58.7% for an Unreal file, where guessing gives 50%. It was not applied to the videos. The test log describes [[test-log-files#can-the-bytes-of-a-file-be-read-from-the-gsm-clips|the method and the reasons for the failure]].

</details>

## Tests and alternative explanations <span id="tests"></span><span id="could-it-be-another-file"></span><span id="other-explanations"></span><span id="tests-and-rival-explanations"></span>

Each statement was compared with a control, that is, the same measurement on material for which the statement is false[@9]. The last column states whether another explanation would give the same result.

| Statement | Measure and result | Control | Alternative explanation, and whether it predicts the same |
| --- | --- | --- | --- |
| ♐917263 is the fire effect | Likeness 0.990. The 16 bytes of the serial number are off by 15.2 of 255[@4] | 9,325 unrelated Unreal files: 0.44 at most. Best of 200,000 random serial numbers: off by 42.0 | Another version: no, ten others reach 0.23 at most. The effect saved again: no, its serial number would differ. A change of a few bytes would not be seen |
| Five noises are Unreal files, four Blueprints and a level | Rows of 68 just after a list of Unreal's names. Likeness of a row to the next: 0.41 to 0.99, in 2 to 77 of the stretches of 1,500 bytes examined | The 13 noises not known to be Unreal files: one stretch at most with rows of 28 or 68 at 0.4 or more. The fire effect: both, in a Blueprint's order | Chance rows: no, they stand where an Unreal file of this kind has them. Names chosen because one must be: yes, so names alone prove nothing |
| The five come from one game of Pong | Each noise is most like another file of one tutorial, at 0.699 to 0.851[@5] | 5,336 public lists of names. Best outside such games: 0.493 to 0.822 | Projects of several people after one tutorial: not excluded for the five as a group |
| Pictures 1 to 3 are JPEGs | Labels 0.85, 0.81, 0.73. Then rows of 48: the first bit agrees in 98%, 95%, 88%[@12] | Labels in shuffled order: 0.43 at most. Rows of 47: 78%, 74%, 66% | A sound that repeats every 34 values: it predicts peaks like the labels', but not the rows, nor the heights of the bytes 146, 73, 36, which all three have to within 0.04 |
| Pictures 4 and 5 are JPEGs | A label, off by 0.12 and 0.09 on average; the only long stretch in rows of 48, 68% and 73% alike; then the next label | Elsewhere: 50% alike. A single label fits as well at another place | Chance: it predicts single labels, but not one at each end of the stretch. ♐809259, an Unreal file, has rows of 48 without them |
| ♐456844 is picture 5 | All ten pieces of ♐657683 fit it best at one shift, 224 bytes[@6] | The seven other noises with one byte a value fit at no common shift, eight times more weakly | Chance: no, the pieces would give scattered shifts |
| ♐621998 and ♐318834 are one file | At no shift the average stands out by 16 times its usual variation over all shifts | 473,018 comparisons: 16 noises against ♐621998 and ♐781246, three speeds, shifts of up to 3,000 bytes. No other noise passes 5 | A loop, or another format with blocks of 160: no, the places follow GSM's 33 bytes for each block |
| ♐781246 is a file played as GSM | A new block 1 time in 14. GSM leaves 0.41% of a block unexplained[@7] | A sound that is not GSM: 4.73% | Another sound held in blocks: not excluded, since only one kind was tried and no second noise confirms it |

## Open points <span id="what-we-dont-know"></span><span id="not-established"></span><span id="what-remains-open"></span>

- **The five Unreal files and the five pictures:** their names, what the pictures show, and whose they are. A copy whose bytes agree with the sound would settle each. Most public projects, and the templates of Unreal 4.7, were not available.
- **♐621998 and ♐781246:** their contents. A copy could be recognized by the places of its accepted pieces.
- **♐838362, ♐984586, ♐832347 and ♐199018:** whether they were ever files other than sound.
- **The purpose:** why files were played as sound, and why these.

<span id="searches"></span><span id="searches-for-the-files"></span>No search has found a further file. The table lists the collections compared. A collection that lacks the file cannot decide anything about it.

| Searched | Among | Result |
| --- | --- | --- |
| The five Unreal files | 9,361 public Unreal files, by their first 4,000 bytes | No match. The best, 0.69 for ♐176309, is a file of the wrong size; openings alone are more alike than whole files. The fire effect scores 0.99 |
| Pictures 1 to 3 | 670 pictures from public Unreal projects | No match. Two scored 0.49, enough for a match (0.33), but look different. Pictures 4 and 5 were not compared |
| ♐621998 and ♐781246 | 7,996 public files, then 2,968 more | No match. The best is 0.20, where a true match scores at least 0.68 |
| The Unreal files, pictures and phone sounds, [[test-log-files#does-a-search-with-short-pieces-name-the-file-behind-another-sound|by short pieces]] | 25,928 files | No single file. Pieces of the Unreal noises agree at up to 0.99, each with a different package, because the engine writes the same parts into all of them |
| Every file, by its size | 18,956 files in 45 public Unreal projects | No match. Equal sizes are as frequent as chance gives |

The test log has the [[test-log-files#which-files-are-the-season-15-noises|methods]] and [[test-log-files#season-15s-computer-files|every other test]].

## Discovery <span id="credits"></span><span id="who-worked-on-this"></span>

- **March 2016.** tomasfra [described some sounds](https://www.reddit.com/r/UnfavorableSemicircle/comments/48slsm/) as "glitchy sounds," "perhaps some kind of data streams."
- **July 2024.** N25_CT13 found a small [[audio-composites|picture]] in the sound of ♐970558.
- **December 2024.** Fufeng Industries reported that forty videos share a sound resembling the right channel of [[lock|LOCK]], another video of the channel. The example given has the noise of [♐621998](#played-as-phone-sound), which with ♐781246 makes forty.
- **December 2026.** This project identified the other files, and the kind of file behind the picture.
- **December 24, 2026.** mnat [[investigation#mnat|published drawings]] of the same layer of pictures 1 and 2, from ♐62963 and ♐7965. They agree with the [drawings above](#what-they-show) in 92% and 88% of the blocks ([measurement](/wiki/file/analysis/mnat-files/mnat_frame.txt)).

<span id="the-videos-called-season-26"></span>Ten of the videos were long listed as "season 26", because the copies held are dated 2016. They were [[original-series#there-was-no-season-26|posted in August 2015]].

## Repeating the work

Two programs need nothing from the repository but themselves, and are run as described under [[repeat#requirements|Repeating the work]]. Each downloads what it compares and ends within 5 seconds:

::evidence analysis/season-15-page/jpeg_labels.py | `python3 jpeg_labels.py` finds the labels in ♐970558 (70 KB) and prints the layer as text. `python3 jpeg_labels.py FILE.mp4` uses a saved copy
::evidence analysis/repeat-page/fire.py | `python3 fire.py` compares ♐917263 with the genuine fire effect

The further measurements of this page can be repeated in a copy of the project's repository. The first command downloads one video for each noise and the genuine file (3 MB). The others then need no network:

```
python3 analysis/season15-page/v2/make_noise.py
python3 -I analysis/season-15-page/fire_check.py
python3 -I analysis/season-15-page/rules.py
python3 -I analysis/season-15-page/controls.py
python3 -I analysis/season-15-page/gsm_same_file.py
python3 -I analysis/season-15-page/lead_check.py
cd analysis/season15/files
python3 hdr.py ../inputs/noise.pkl
python3 gsm_check.py
python3 same_file.py ../inputs/noise.pkl
```

<span id="fold-what-each-command-measures-its-time-and-memory-and-what-cann"></span>They ran in at most 21 seconds and 184 MB each, and every line printed agreed with the result files linked at the foot of this page ([time and memory of each](/wiki/file/analysis/season15-page/v2/programs.txt)).

The comparisons with 9,325 and 9,361 public Unreal files, 5,336 lists of names, 670 pictures and 25,928 other files cannot be repeated from the repository. The collections were gathered from public sites and mostly not kept, because they belong to other authors.

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **The level of ♐318834, December 23, 2026.** It was called "fairly high", as expected. It is half of what plain 8-bit sound gives, so the format is not known.
- **Labels in pictures 4 and 5, December 23, 2026.** The fit of single labels was given as evidence, but such a label fits as well elsewhere. The evidence is the rows of 48 bytes between two labels.
- **Unreal files, December 23, 2026.** `EventSignatureName` was read in all five noises, not three. The likeness of the rows of 68 begins at 0.41, not 0.49.
- **The decoded noises, December 25, 2026.** The file behind the programs was said to hold the average of all copies of each noise. It holds the sound of one video for each. Videos whose sound has the same checksum are identical in it, so the results do not change.

</details>
