---
title: ⊕BELT
names: [sn belt]
tags: [picture from bars, moving picture, computer file as sound, game file, sound used again, found by the community, in the 2022 answers]
summary: "Twenty-five videos of jumping bars and robot-like chirps. Together they hold one picture of 365 × 365. Some of the chirps are pieces of computer files played as sound, and many more very likely are. Those recognized come from the Unreal Engine, a program for making games."
date: 2017-05-17
until: 2017-06-01
count: "25"
held: "all"
group: stabilitory-newing
state: partly solved
shows: "One picture, 365 × 365"
length: "6:10 each"
channel: "[[stabilitory-newing|Stabilitory Newing]]"
sources: [BELT]
evidence:
  - analysis/belt-page/claims.tsv | each statement of this page and the file that supports it
  - analysis/belt-page/CHECKS.txt | the marks for the beat, the 26 semitones and the factor 0.92, set before each run
  - analysis/belt-page/tempo.txt | distances between repeats in six soundtracks
  - analysis/belt-page/slowed.txt | the search for the factor 0.92
  - analysis/belt-page/slowed_check.txt | the same on lengths measured earlier by another program
  - analysis/belt-page/box_number.txt | the six places with a box number, and the nearest wrong numbers
  - analysis/mnat-round4/coordinator_check.txt | the box numbers, found by a second program
  - analysis/table-rows/lead_check.txt | the list of contents in ⊕BELT 20, checked with a second program
  - analysis/belt-text/lead_check.txt | the engine's name in 20 sounds, checked with a second program
  - analysis/sn-clock/lead_check.txt | a separate check of 12 samples as files
  - analysis/sn-clock/verdict-BE.tsv | every sound of ⊕BELT examined for a steady rate
  - analysis/belt-unreal/lead_check.txt | the check that a number is one byte
  - analysis/belt-unreal/belt-20-table.tsv | the 141 rows as read
  - analysis/newing-page/measure.txt | the count of the bars and the likeness at each row length
  - analysis/mnat-repo/first/belt_joins.txt | the overlap of every pair of soundtracks. mnat's records on the joins are `belt_4_14_15_9_follow_on`, `belt_2_plays_across_15_and_9`, `belt_soundtracks_reuse_passages` and `belt_not_rebuilt_as_one_recording`
  - viewer/build.py | compares the soundtracks, bit for bit
---

⊕BELT is a series of 25 videos, numbered 0 to 24, on the related channel [[stabilitory-newing|Stabilitory Newing]]. Each shows a row of 50 white bars that change height 15 times a second:

::video belt/0

The height of one bar, the third from the left, followed through all the videos in the order of their numbers, gives a picture. Each height is the brightness of one pixel. [[stabilitory-newing#from-one-bar-to-a-picture|The method]] is the same for all three sets of the channel.

::image SN.belt.webp | Picture reconstructed from ⊕BELT by N25_CT13 in 2025, using the height of the third bar over time, 365 to a row

| Statement | Certainty |
| --- | --- |
| The videos hold [one picture of 365 × 365](#the-picture) | Proven. The sets of bars number 133,225, which is 365 × 365, and heights 365 apart are the most alike |
| What it shows | Unknown |
| The sound is made of [short recordings replayed at other speeds](#built-from-replayed-samples) | Proven for those tested |
| The distances between its repeats were [stretched from 92% of their length](#stretched) | Very likely. Of ten million factors tried, 0.92 comes first in six of the 11 recordings and ties in two more. It is not graded proven, because the criterion set beforehand was missed: in two of the three recordings not used before, other factors fit as well or better. How it was done is unknown |
| Some of these recordings are [the search index of a Blueprint](#the-search-index), a file of the Unreal Engine | Proven. The engine's own name `FindInBlueprintManager` was found in eight of the videos. The first tests missed [[stabilitory-newing#five-criteria|five narrower criteria]]. The grade rests on a later test with separate code, in sounds that had been drawn by lot before the name was known: the name was read in 8 of 8 sounds of ⊕BELT and 9 of 12 of [[rate|⊕RATE]], where 5 and 6 were required |
| That Blueprint [descends from the First Person template](#the-template) of the engine | Proven by direct comparison. Five box numbers of 32 signs that stand only in files made from this template were found, in its order. A separate check confirmed four of them, and a later one the fifth. An earlier test with short names had failed, because short names agree by chance |
| Five soundtracks play [the list of contents of one file](#the-list-of-contents) of that engine | Proven that it is a list of contents. That the file is one of that engine: very likely |
| Which project the files belong to, and what most other samples are | Unknown |

The series began on May 17, 2017, the day on which [[rate]] was posted, and ended on June 1. [[bring]] appeared on the [[second-channel|second channel]] the next day and is nearly as long: 6:09.8 against 6:10.5. Unlike [[sn-brother]], ⊕BELT has no series of the same name there.

## The picture

The size is 365 × 365, on which two independent results agree [@1]:

- Each of the first 24 videos has 5,500 sets of bars, about 15 rows of the picture, and ⊕BELT 24 has 1,225. The sum is 133,225, which is 365 × 365. In the last video the bars stop after 1:22, because the picture is full, though the sound goes on to 6:10.
- Heights 365 apart have a [[words#term-match-correlation-or-likeness|likeness]] of 0.27, the best of all lengths from 20 to 600. The best length that is not next to 365 gives 0.21. The second bar, treated in the same way, never exceeds 0.01.

::image analysis/sn-bars/pictures/belt-colour-filled-large.png | The same picture in color, which is mostly near white. The scattered colors are weak estimates

The picture uses many shades. The third bar gives one of three color values of each pixel, taken here as the red, and other bars give parts of the green and blue. The red, the one value that is certain everywhere, takes all 39 possible heights. Most of the picture is white or nearly white, with thin black dashes. All three colors are certain in only 4% of the pixels; [[stabilitory-newing#in-colour|the page of the channel]] explains why. A [[test-log-dots#are-the-dots-in-stabilitory-newings-hidden-pictures-dithering|search]] for a second picture woven into it, and for copied rows or columns, found neither.

The subject has not been recognized. The 2022 [[answers|answers]], likely from the creator, had said that there was a picture, and that it "started from image of Saturn's belt it seems." Saturn is not recognizable in it. [[stabilitory-newing#how-the-pictures-were-found|N25_CT13 found the picture]] three years later. No link between it and the smaller picture of [[sn-brother|⊕BROTHER]] is known, apart from the method.

<span id="change-of-speed"></span>The bars change 15 times a second, whereas the videos have 30 frames a second, so that each set of bars stands for two frames. The video editor Shotcut, of which [[brine|BRINE]] plays a file, very likely did not make this change of speed. By its rule nearly all changes of the bars would fall on frames that should be repeats of the frame before. If the repeats are counted from the best other starting point, under 0.1% do[@11], so that the videos do not follow the start that Shotcut uses ([[test-log-files#were-any-of-the-videos-made-with-shotcut|test log]]).

## The sound

The sound is chirping and robotic, in places like game music and in others like a data signal. The left channel is usually louder, with a quieter, rougher version on the right. Many tracks look [half-wave rectified](http://www.visionics.a.se/html/curriculum/Experiments/HW%20Rectifier/Half%20Wave%20Rectifier1.html), meaning that most of the lower half of the wave has been removed.

### Shared soundtracks

The 25 videos have 12 different sound files and [[soundtracks#one-recording-in-different-files|11 different recordings]]. Heraclitus Akimbo [established the groups](https://discord.com/channels/193619269794267137/193619269794267137/335834558232657920) in 2017, counted "[11 distinct audio tracks in the 23 videos](https://discord.com/channels/193619269794267137/193619269794267137/319244234907451392)" posted by then, and noticed on May 30 that 6 and 18 "[have what appears to be identical audio, but shifted](https://discord.com/channels/193619269794267137/193619269794267137/319244326221905931) from each other by a few samples in some parts." A comparison of the files confirms the groups. Each group is identical bit for bit, except 6 and 18, which hold the same recording in two files. Only 14, 15, 16 and 19 have a sound of their own.

<details class="data" markdown="1"><summary>The groups, with a link to each video</summary>

- [0](/viewer#belt/0) · [7](/viewer#belt/7) · [11](/viewer#belt/11) · [17](/viewer#belt/17) · [21](/viewer#belt/21)
- [1](/viewer#belt/1) · [3](/viewer#belt/3) · [13](/viewer#belt/13)
- [2](/viewer#belt/2) · [8](/viewer#belt/8) · [12](/viewer#belt/12)
- [4](/viewer#belt/4) · [20](/viewer#belt/20) · [23](/viewer#belt/23) · [24](/viewer#belt/24)
- [5](/viewer#belt/5) · [10](/viewer#belt/10)
- [6](/viewer#belt/6) · [18](/viewer#belt/18) (the community found parts shifted by a few samples; this project measured no shift)
- [9](/viewer#belt/9) · [22](/viewer#belt/22)
- Alone: [14](/viewer#belt/14) · [15](/viewer#belt/15) · [16](/viewer#belt/16) · [19](/viewer#belt/19)

</details>

### Built from replayed samples

ben's fractals found that the sound is built from **samples**, short recordings replayed at different speeds. The steps were whole semitones, so ben's fractals compared this to a [soundfont](https://en.wikipedia.org/wiki/SoundFont), a set of recordings from which a music program makes its notes. (A semitone is the step from one piano key to the next.) [[test-log-soundtracks#do-belt-and-brother-use-the-same-samples-at-different-speeds|A measurement confirms the samples.]] One sound in ⊕BELT 2 comes back 2, 3, 6, 10 and 14 semitones lower. At 14 semitones the likeness of the two waves is 0.79 [@2]; the same sound backward, as a control, gives 0.48.

::image analysis/sn-samples/matches.png | A twentieth of a second of ⊕BELT 2 (top), the same slowed by exactly 14 semitones, or 2.24 times (middle), and the moment of the same video that it matches (bottom)
::sound analysis/sn-samples/belt2-slowed-14-semitones-then-belt2.mp3 | The sound slowed by this project, followed by the place it matches, six times
::image belt.sampling.full.png | The same match in a picture by ben's fractals, with ⊕BELT 2 above and a copy slowed by 14 semitones below

ben's fractals also matched very high sounds at 37 semitones. The measurement fits there too weakly to prove it. A step of 26 semitones in ⊕BELT 5, reported by [[words#term-mnat|mnat]], is confirmed. The sound at 6:02.83 is the one at 4:38.27, played 26 semitones lower. The two have a likeness of 0.98, whereas half a semitone higher or lower, or backward, it is 0.58 at most[@10]. The same sound also fits at 28 semitones, where it would begin at 4:14.83 (0.97), and at 29, at 5:08.56 (0.87).

Many samples are rows of separate values played at a steady rate, so their speed can be measured exactly. Half of the 217 rates found lie within 0.02 semitone of 44,100 a second lowered by whole quarter semitones, where chance gives 16%. 44,100 is the usual rate of sound files. This is what results when data are opened as ordinary sound at that rate and then lowered in musical steps, as a **sampler** does, an instrument that plays a stored recording at other speeds. The wave between two values is a straight line, the simplest way to slow a sound. An editor in which each speed was typed in would leave the same traces, so the program is not identified.

::image analysis/sn-clock/clocks.png | Rates of the samples. The upper panels show one sample of ⊕BELT 1 at two speeds, 36 values to a row: the pattern is the same. The lower panels, for ⊕BELT and ⊕RATE, show how far the rates of the samples lie from quarter semitones under 44,100 a second, where the dashed line is what chance would give

⊕BELT is proven to share samples with [[sn-brother|⊕BROTHER]], as ben's fractals also thought. A fifth of a second from ⊕BROTHER 32 is in ⊕BELT 2, 14, 15, 16 and 20, slowed down. A later search [[test-log-files#do-the-other-soundtracks-of-brother-play-the-samples-of-belt-and-rate|found many more samples of ⊕BELT]] in ⊕BROTHER 13 and 32. ⊕BELT 12 very likely shares one with [[rate|⊕RATE]] ([[test-log-soundtracks#which-soundtracks-share-a-recording-at-another-speed|test]]). Which series had them first cannot be determined.

::sound analysis/sn-samples/brother32-slowed-then-belt14.mp3 | The sound of ⊕BROTHER 32 slowed by this project, followed by the same sound in ⊕BELT 14, six times

### Regular repeats, stretched <span id="stretched"></span>

mnat published on December 25, 2026, that ⊕BELT 5 has a tempo of 150.882 beats a minute. The grid is confirmed, but not as the tempo of the whole soundtrack. Some of its pieces, and some of ⊕BELT 1, return after whole multiples of 0.39766 seconds.

In eight of the 11 recordings the distances between repeats have very likely been stretched by a constant factor. As posted, the distances are not whole numbers of samples; multiplied by 0.92, they are [@3]:

::image analysis/belt-page/whole.png | Twenty distances between repeats, from ten soundtracks. As posted (top), they fall anywhere between two whole numbers. Multiplied by 0.92 (bottom), they fall on whole numbers

The repeats were therefore very likely laid out in whole samples at 44,100 a second, and later stretched by 1/0.92, as a change of speed by −8% would do.

This conflicts with the quarter semitones if the whole sound was slowed. The samples would then lie 0.19 semitone off the steps under 44,100, and they lie within 0.02 of them or, in a smaller group, 0.13 to 0.15 off. Either only the timing was stretched and not the pitch, or the steps did not start from 44,100. Which is unknown.

<details class="data" markdown="1"><summary>How the grid and the factor were tested</summary>

In ⊕BELT 5, pieces of one second return after 4, 5, 8, 9, 12, 13, 17, 21, 22 and 26 times 0.39766 seconds, each within 0.2 of a sample (one sample is 1/44,100 of a second). ⊕BELT 1, which shares a passage with it, has the same grid. The other 47 of the 57 distances measured in ⊕BELT 5 do not fit it, and neither does any in ⊕BELT 0, 14, 16 or 20. ⊕BELT 0, 14 and 20 share a grid of 0.32732 seconds.

The factor was noticed in the twenty lengths drawn above, from ten of the soundtracks. On a scale on which 1 means that all distances are whole numbers, they reach 0.995 with 0.92, and mostly less than 0.25 with 0.91 and 0.93. Thirty distances from other series reach 0.10 with 0.92.

A program of this project then measured new distances and tried ten million factors from 0.3 to 1.3 on them. In six recordings exactly 0.92 came first, and in ⊕BELT 6 and 16 it tied with its simple fractions. In ⊕BELT 19 other factors fit as well, and in ⊕BELT 2 and 9 others fit better. The criterion, set beforehand, was that the factor come first in three of four soundtracks not used before. It was not met. ⊕BELT 2 and 12 have the same soundtrack, so the four are three recordings, and the factor came first only in that of ⊕BELT 6.

</details>

### Passages in common

In November 2025 ben's fractals noticed that several of the soundtracks overlap, such as 0 and 14, and 6 and 16. N25_CT13 had remarked on February 10, 2024, that ⊕BELT has "[a lot of sections that have the same audio sequence](https://discord.com/channels/193619269794267137/193619269794267137/1205665329426997330)." A check of every pair confirms this.

Four of them, 4, 14, 15 and 9, very likely follow one another. [mnat](https://github.com/MaheshNat/unfavorable-semicircle) published this order on December 25, 2026. At each of the three joins the two soundtracks overlap by the same 55.2 milliseconds (thousandths of a second), whereas 15 other pairs give 138 milliseconds at least[@9]. Together the four last 24 minutes 42 seconds. They were posted out of order.

<span id="belt-2"></span>⊕BELT 2 plays across the third join. [Its beginning is the end of 15](/wiki/sound-viewer#belt/15&t=332.81&s=37.6|belt/2&t=0&s=37.6|together), and [it runs on into 9](/wiki/sound-viewer#belt/2&t=37.61&s=30|belt/9&t=0&s=30|together).

::sound analysis/mnat-repo/first/belt-4-14-then-14-15.mp3 | The last 12 seconds of ⊕BELT 4 and the first 12 of 14, followed by the same for 14 and 15, joined by this project at the measured places
::sound analysis/belt-sound/belt-15-2-9-clip.mp3 | 50 seconds across the join of 15 and 9, with ⊕BELT 2

A [[test-log-soundtracks#is-the-music-of-brother-one-score|later test]] found the three known joins again, and a further one: ⊕BELT 19 runs on into 2, with the same overlap of 55.2 milliseconds. This join was very likely at first and [[test-log-soundtracks#do-belt-19-and-15-end-in-the-same-music|has since been proven]]: in its last 11.4 seconds ⊕BELT 19 contains the music of ⊕BELT 15 from 5:21.4 on, at the same volume as 2 does. Before that the two differ, so ⊕BELT was arranged at least twice from the same material.

For the others no join is known. The soundtracks are therefore partly cuts from one recording and partly new arrangements of the same material.

<details class="data" markdown="1"><summary>Whether the sounds come from one unbroken recording <span id="fold-the-shared-passages-how-the-joins-were-measured-and-what-spe"></span></summary>

The music repeats every 4.545 seconds, so likeness alone proves nothing: a start could fit the end of another soundtrack at any point of a loop. What counts is the overlap that remains when whole loops are taken off. It is 55.2 milliseconds for 4 and 14, and again for 14 and 15. For one given pair, an accidental agreement to a tenth of a millisecond has a chance of about 1 in 20,000. Among the 16 most alike of all pairs, one more comes close: 15 and 19, with 53.6 milliseconds and a likeness of 0.39. Whether 19 also belongs here is unknown.

⊕BELT 1, 5 and 6 share a passage of about 37 seconds, which 1 plays three times. ⊕BELT 6 and 16 share about 160 seconds, but differ before and after. ⊕BELT 0 and 4 have the same blocks in different places. ⊕BELT 12 and 19 share a sound one semitone apart (5:36.9 in 12, 0:18.6 in 19).

The third join is less direct. Compared with each other, 15 and 9 fit best at 1,831 milliseconds, with a likeness of only 0.52. The value of 55.2 is calculated from the two matches of ⊕BELT 2, which this project had found before.

No sound is missing at the joins, because the first 46 to 47 milliseconds of the later file are silent.

Four further statements were [published by mnat](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl), of which this project tested only the second. In another set of files, saved in another form, the overlap is 124.9 milliseconds at each join, so part of it is added by the saving. The part of the sound above 5,000 Hz jumps at the first two joins. [[test-log-soundtracks#does-a-high-layer-jump-where-belts-soundtracks-meet|A test by this project]] confirms the jump between 14 and 15, where it is one whole loop, and is undecided between 4 and 14. The shared passages fall into two groups without a link between them, 0, 4, 14, 15 and 1, 5, 6, 16. An attempt to rebuild one long recording from the overlaps failed.

</details>

## Computer files among the samples <span id="unreal"></span><span id="files-of-the-unreal-engine-among-the-samples"></span>

The heights of a sound wave are a list of numbers, and so are the bytes of a file. Any file can therefore be played as sound.

In [[test-log-files#are-the-other-samples-of-belt-brother-and-rate-computer-files|339 of 5,619 single sounds]] the wave is a row of separate values at a steady rate, and the same values return elsewhere at another rate. At 0:34.6 and 0:50.5 ⊕BELT 1 plays the same 2,160 values, first 14,932 and then 13,290 a second. Of these sounds, 177, spread over all 11 recordings, also show the numbers of 2, 4 or 8 bytes that are usual in files, and are very likely files [@4]. The other sounds gave no clear result and may be files as well.

Three kinds of data have been recognized, all from the [Unreal Engine](https://en.wikipedia.org/wiki/Unreal_Engine), a program for making games.

### The list of contents

At 4:34 ⊕BELT 20 plays part of a list. For three quarters of a second the heights form 141 rows of 68 numbers, each number one byte. In each row one number is a size and another a position, and it is proven that the position plus the size gives the position in the next row. This holds in 140 of 140 steps, where chance would give about one in five, or 28 ([[test-log-files#which-other-soundtracks-hold-tables-as-brill-49999-does|test]]) [@5]. A list of contents has this form: each part of the file begins where the one before it ends.

::image analysis/belt-unreal/belt-20-bytes.png | The table in ⊕BELT 20. The left panel shows its 141 rows, one byte a square, with the fields named as Unreal uses them. The right panel compares the sizes of 104 entries with those of one kind of entry in public files saved by Unreal 4.8 and 4.7

It is very likely the list in a file of the Unreal Engine. There an entry has the same 68 bytes in the same order, and the bytes that are always zero there are near zero here. Its sizes agree with those of a **Blueprint**, a program drawn as boxes and lines, likely saved by [[test-log-files#which-unreal-file-is-played-in-belt|version 4.8 to 4.10]] of the engine.

Five soundtracks very likely play one file, since ⊕BELT 12, 15, 19 and 22 contain other parts of the list, and often the same rows at another speed. The positions reach about 2.4 million, so the file is likely larger than 2.3 million bytes. It matches none of 3,145 public files compared. [[hull|HULL]] and [[season-15-files|season 15]] play files of the same engine, but very likely not this one.

### The search index

Some samples are proven to be the search index of a Blueprint. The engine keeps a list of the texts in each Blueprint, so that they can be searched, and stores each letter as two bytes, the second of which is 0. In 73 of the 333 sounds tested every second value is constant for this reason. The engine's own name [[test-log-files#what-are-the-sounds-of-belt-and-rate-in-which-every-second-value-is-constant|`FindInBlueprintManager` was found]] in ⊕BELT 0, 10, 12, 14, 15, 16, 20 and 22, for example at 4:41 in ⊕BELT 20 [@6]. No other order of its 22 letters was found anywhere. Distances within the index are very likely those of version 4.8 or later.

### The template

The Blueprint is [[test-log-files#from-which-blueprint-does-the-index-in-belt-descend|proven]] to descend from the First Person template, which the engine supplies for games seen through the eyes of the player. The engine gives each box a number of 32 signs, drawn once and kept only in copies of the box. The sounds of ⊕BELT 0 and 20 hold five such numbers that also stand in public files, all in the template's order. Of 1,387 public indexes, only five contain them, all made from this template [@7].

::image analysis/belt-page/box-number.png | The box number at 4:01 in ⊕BELT 0, compared with the public number (top) and with the number that fits next best at this place (bottom). The white dots are the sound. The higher a mark, the higher the code of the sign, and letters lie above digits

The signs are not read one by one: the nearest sign is the right one in only 10 of these 32. The number is recognized as a whole, because the reading follows it with a likeness of 0.98 and no other public number with more than 0.70.

<details class="data" markdown="1"><summary>The six places with a box number, and the controls</summary>

| Place | Number begins | Likeness | Next best number |
| --- | --- | --- | --- |
| ⊕BELT 0 | `CA056A9F` | 0.977 | 0.688 |
| ⊕BELT 0 | `B5B1DB0D` | 0.960 | 0.715 |
| ⊕BELT 0, the one drawn above | `BEB82810` | 0.980 | 0.698 |
| ⊕BELT 20 | `0D550275` | 0.886 | 0.664 |
| ⊕BELT 20 | `85B233A8` | 0.975 | 0.660 |
| ⊕BELT 20 | `BEB82810` | 0.956 | 0.685 |

Each reading is the average of all playings of the same stretch. The controls laid 60,037 invented numbers on all 143,819 stretches of 32 values: the best reached 0.904, and the best public number on sound read backward 0.909. `0D550275` is below this, so a search over the whole sound does not confirm it. At its own place it leads clearly, and a [[test-log-files#which-names-in-belts-index-are-not-the-templates|later solution of the sound]] that did not know the number confirmed it (error 1.4 units of 256; best invented number 5.3). A sixth public number, `11CCF795`, reached 0.936 in such a search and also belongs to the template.

</details>

Entries of the index are numbered. The first box of the template very likely [[test-log-files#what-was-added-to-the-first-person-template-in-belts-blueprint|stands 144 entries later]] in ⊕BELT 20 than in the nearest public copy. This leaves room for about 16 more variables, an inference from about nine entries a variable. Several kinds of boxes in ⊕BELT are absent from the public copies of the template, for example `GetObjectClass`, `Make Vector` and `K2Node_VariableSet`. Another public edition of the template, or a tutorial project based on it, would explain the additions as well. None of 469 indexes [[test-log-files#is-a-public-project-the-source-of-belts-blueprint|from public projects]] made before June 2017 shares a box number with ⊕BELT beyond those of the template.

Two names are not the template's. In most stretches single letters are wrong by 2.5 to 8 units of 256. In three stretches of ⊕BELT 16 and 20 the middle error is [[test-log-files#can-the-letters-of-belts-index-be-read-more-exactly|about one unit]], by mnat's method of solving all values of a sound at once. One of them holds a box that sets a variable. [[test-log-files#which-names-in-belts-index-are-not-the-templates|The variable's name]] has 13 letters, is in no public list held here, and has not been read. A class in the index has a name of 24 letters that ends in `Character_C`; it is not the template's `FirstPersonCharacter_C`. Whether the author or a tutorial chose these names is unknown.

### A map of the Starter Content

At 1:32.75 and 1:46.02 ⊕BELT 6 and 18 play about 860 bytes that [[test-log-files#does-a-search-with-short-pieces-name-the-file-behind-another-sound|stand in maps of Epic's Starter Content]], a set of examples that can be added to a new project (likeness 0.93 to 0.97; reversed 0.35 at most) [@8]. The source is very likely such a map. Seven public copies of two maps, `Minimal_Default.umap` and `Advanced_Lighting.umap`, hold the same bytes, so the exact file is open.

### A list of rising numbers

At 4:38 ⊕BELT 0 plays rows of 8 values in which one number climbs by one from row to row (measured: 0.98 to 1.00). [[test-log-files#what-are-the-samples-of-brother-when-its-filter-is-undone|A sample of ⊕BROTHER 4 and 5]] has the same form. The kind of file is unknown.

### One project or several

| Data | Heard in | Version of the engine |
| --- | --- | --- |
| List of contents | 12, 15, 19, 20, 22 | 4.8 to 4.10 (likely) |
| Search index | 0, 10, 12, 14, 15, 16, 20, 22 | 4.8 or later (very likely) |
| One sound of the index, at 0:02.9 | 10 | 4.9 or later: it holds a name that all 17 public files of 4.9 with such a box have, and none of 18 of 4.8 |
| Starter Content map | 6, 18 | Not determined |

These results do not contradict one another. If the list and the index come from one project saved by one version, only 4.9 and 4.10 remain. That they do is not shown. The template and the Starter Content are both supplied with the engine, so their appearance together does not show it either.

The noises of [[holdout|HOLDOUT]], posted five weeks later on the second channel, [[holdout#the-file-behind-the-noises|were very likely cut from such an index too]]. Whether it is the same one [[test-log-files#is-the-blueprint-in-holdout-the-one-whose-index-is-played-in-belt-and-rate|could not be decided]].

Still unknown are the project, the names given by its author, and the source of most of the 177 sounds that are very likely files. In 54 of 217 sounds compared, half or more of the pieces agree with contents that hundreds of public Unreal packages share. This shows the kind of file, not which one.

## The name

Its meaning is unknown. The answers quoted above suggest Saturn's belt, which is not confirmed. The name could also refer to another belt in space (asteroid, Kuiper, Orion's), or to a [belt problem](https://en.wikipedia.org/wiki/Belt_problem) in mathematics. In ancient times a belt could also carry a secret message when wrapped around a rod, called a [scytale](https://en.wikipedia.org/wiki/Scytale). These suggestions come from the community wiki, and nothing in the videos supports any of them.

<details class="data" markdown="1"><summary>Original links to the 25 videos on YouTube</summary>

[0](https://youtu.be/z0YaPd0I5yM), [1](https://youtu.be/fXOnhFk3SEo), [2](https://youtu.be/AtVSeGO1wdw), [3](https://youtu.be/-YeGonPtXCg), [4](https://youtu.be/ylBKdMN1S0Y), [5](https://youtu.be/JoSf_otrxkg), [6](https://youtu.be/lxfwC8FCqV4), [7](https://youtu.be/X5J277TyYis), [8](https://youtu.be/c5Od6lO7tzg), [9](https://youtu.be/_IIPePL1aqs), [10](https://youtu.be/DGy_yvMkx5o), [11](https://youtu.be/8C2EcEpcFAI), [12](https://youtu.be/ho-HKvVyXUc), [13](https://youtu.be/o_-WG_yjGHE), [14](https://youtu.be/FEEuhsCeZa4), [15](https://youtu.be/CiP685hUCxo), [16](https://youtu.be/Qdu2XRbBpmw), [17](https://youtu.be/9m73CQ4CRrs), [18](https://youtu.be/DBvR_CESejc), [19](https://youtu.be/1phK7of4hW8), [20](https://youtu.be/338nugkm-NU), [21](https://youtu.be/rIkCdZhTEF0), [22](https://youtu.be/ajmm3JBQGLU), [23](https://youtu.be/NpCDEXBR6mE), [24](https://youtu.be/rqvf1I2NxK8)

</details>

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **Joins, December 25, 2026.** This page said that only 15, 2 and 9 join. ⊕BELT 4, 14, 15 and 9 follow one another, and 2 lies across the last join.
- **The rows of the file, December 24, 2026.** A row was given as 34 numbers of two bytes each. The two bytes of the position move independently in the sound, so a row has 68 numbers of one byte.

</details>
