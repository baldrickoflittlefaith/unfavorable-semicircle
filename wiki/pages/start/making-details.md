---
title: Methods in detail
tags: [two pictures in one, computer file as sound, game file, in the 2022 answers, method]
order: 7
summary: "The exceptions and figures behind \"How the videos were made\": woven pictures, lists of corners, dots, changes of speed, files and formats of sound, differences between years and channels, and posting."
sources: [ANSWERS, Video_Composites, 3D_Composite, List_of_Ideas]
evidence:
  - analysis/how-made-page/v2/draw.py | draws the overview and the way of one video, from LOCK's own frames and sound
  - analysis/how-made-page/v2/draw.txt | the numbers in those drawings
  - analysis/how-made-page/model_to_video.py | draws the way from a 3D model to a video, with BREADTH
  - analysis/how-made-page/model_to_video.txt | the numbers in that drawing
  - analysis/how-made-page/check.py | measures the main numbers about pictures, shapes and titles again from the saved colors and tables
  - analysis/how-made-page/check.txt | its results
  - analysis/compared-page/count.txt | the counts by year and channel
  - analysis/how-made/lock_rows.py | sets the two views of the icon side by side
---
[[how-it-was-made|How the videos were made]] explains the principle and follows one video, [[lock|LOCK]], from its source to the upload and back. This page holds the exceptions and the figures of single videos and series. Names in capitals are their titles, and the words of certainty have [[how-this-project-works#degrees-of-certainty|fixed meanings]].

## LOCK as a whole, from its sources to the upload

::image analysis/how-made-page/v2/chain.png | The making of LOCK, step by step. The colors, frames and wave are the video's own, and the wave is scaled to the height of the bars. The bytes are those of the genuine file

- **The picture.** The 49,342 frames of the video, divided by the 197.4 to 197.6 frames of a row, give 249.7 to 250.0 rows, very likely 250. A square picture then has 250 × 250 = 62,500 pixels. In the length of the video, 1,644.7 seconds, that is 38 a second. At 30 a second 13,158 were left out [@1], and a row of 250 shrank to 197.4.
- **The second file** in the left channel, very likely `DOOM3.exe`, runs at 1,468 bytes a second. [[lock#the-program-of-doom-3|33 of 40 stretches of it]] are heard within a second of the calculated time, where chance gives each 1 in 800. It is not graded proven, because a later test [[lock-sound#random-passages|missed both criteria set beforehand]].
- **The right channel** is very likely another file, not identified. It holds and changes short blocks of sound [[lock#the-right-channel|as a player does]] when it opens a wrong file as GSM.

::image analysis/how-made-page/v2/process.png | The same steps for all kinds of video, with the certainty of each program. The names below the sources are the videos shown. The cube is a picture inside the program of Doom 3, drawn here from LOCK's sound. The ten further shapes are those of CULLET, POINT, STEM, FEND, SLIM, LOCUS, FOND, MOTH, DUAL and the dark bands of HARVEST

## The icon of Hearthstone in LOCK's sound <span id="a-check-on-this-site"></span><span id="worked-example"></span>

1. Open [LOCK in the sound viewer](/wiki/sound-viewer#one-offs/lock&t=0.001333&s=180.2&ch=l&view=rows&px=128&w=256&slide=55&mirror=1&dark=1). It draws the first three minutes, one pixel for every 128 samples, 256 pixels in a row. The picture that appears is a spiral in a ring with points.
2. Change "Pixels in a row" to 250, a wrong length for this icon, and the picture breaks into slanting streaks. (The 250 columns of the picture in LOCK's frames are another matter.)
3. Return to 256 and untick "Mirror". The picture is reversed left to right, because the file is played backward.
4. Compare with [[lock#the-icon-in-colour|the genuine icon]]. [[decoding#sound-7|The decoding page]] reads the colors from the same sound.

::image analysis/how-made/lock-rows.png | LOCK's left channel, as the sound viewer draws it, with the correct row length (left) and a wrong one (right). The pale stripe near the top is a voice that says the title. The lower half is covered by the second program, Doom 3's

Neighboring rows [[lock#a-picture-in-the-left-channel|agree at 0.83]] with 256 pixels, where 1 is identical, and at most at 0.06 with lengths more than ten away. That the program itself is played, and not a separate icon file, rests on [[how-it-was-made#computer-files|20 pieces of the sound]].

## Files known by name <span id="computer-files"></span>

Thirteen files are known by name, counting two versions of one of them:

| Files | Belonging to | Played in | Certainty |
| --- | --- | --- | --- |
| `Hearthstone.exe`, `DOOM3.exe` | Two games | [[lock-sound#the-program-of-hearthstone|LOCK]] | Very likely |
| A fire effect | The Unreal game engine | [[season-15-files#the-fire-effect|Season 15]], clips of 2015 | Proven |
| `libcef.dll`, in [[test-log-files#which-copy-of-libcefdll-is-played-in-brine|two versions]] | A web browser engine | [[locus#files-in-the-sound|LOCUS]] and [[brine|BRINE]] | Proven |
| `Qt5WebKit.dll` | The video editor Shotcut | [[brine#a-part-of-qt5webkitdll|BRINE]] | Proven |
| `jfxwebkit.dll` | Oracle's JavaFX | The long [[brill-49999#the-sound|BRILL 49999]] | Proven |
| Four libraries | Microsoft Silverlight | [[broad#silverlight|BROAD]] | Proven |
| `CNC3.exe`, `cnc3game.dat` | The game *Command & Conquer 3* | [[locus#files-in-the-sound|LOCUS]] | The first proven, the second very likely |

[[audio-composites#known-cases|The table of known cases]] gives the evidence, the bytes played and the files that are known only by their kind.

## Frames

- **Clips.** One clip of a few seconds is one pixel in BRILL and in several seasons of the [[original-series|original series]], the clips titled only with numbers, posted in 2015 and early 2016 and divided into 26 parts, called **seasons** (numbered 1 to 25, with 7 in two runs). BRILL's titles give the place of the pixel. Those of the original series are [[test-log-letters#are-the-titles-even-draws|evenly spread numbers]].
- **Woven pictures.** In three videos, HARVEST, [[golden|GOLDEN]] and [[fond|FOND]], [[composites#woven-pictures|two pictures are woven together]]: their pixels alternate, by columns or in every second place of every second row. The alternation is measured. Whether two pictures were joined, or one was edited through a fine mask, cannot be told from it. In FOND one of the two is a list of corners, and the other was [[fond#the-upright-lines|very likely calculated row by row]].
- **Models.** For BREADTH [[breadth#the-steps-in-blender|nine steps in Blender]] are known: a cube is rounded, thinned at random, doubled and turned three times. FEND sends a chart first, a small square of colors, and then very likely [[fend#the-second-list|the surface that Blender built from it]].
- **Triangles.** BREADTH, CULLET, LOCUS and [[stem|STEM]] repeat corners [[how-it-was-made#3d-shapes|as CULLET does]]. [STL](https://en.wikipedia.org/wiki/STL_(file_format)), a common file format for models, holds such a list, but its use is only possible.
- **Repeats and additions.** The list can be sent more than once: STEM's shape about 3.4 times, and [[slim#rounds|SLIM]]'s surface of 4,710 squares about six times, across its four videos. In SLIM the colors do not show the shape, because each corner has a new, unrelated color in each of the first five rounds. The surface was recovered from [[slim#the-surface|the way its corners are connected]]. In the first 16.4% of BREADTH's list the hues were then replaced by those of [[breadth#a-second-picture-in-the-hues|a second picture]].
- **Dots.** They were made apart from the colors: in LOCUS [[locus#the-videos|they continue where the color is missing]]. A suggestion of 2016, that they stopped YouTube from refusing copies, does not explain them in long videos, [[test-log-dots#which-videos-have-dots-and-were-they-there-to-make-files-differ|which differ from one another without them]].
- **Speed.** Most long videos were saved at 30 frames a second, but many pictures [[true-sizes|were made at another speed]]: LOCK at 38, [[brine|BRINE]] at 55.5, [[brother|BROTHER]] at 23. HARVEST, made at 14 and saved at 15, shows the order of the steps: [[harvest|a repeated frame has the same dots]], so the change came after the dots. The change was [[test-log-files#who-changed-the-speed-of-the-videos-the-creator-or-youtube|very likely made before the upload]] in BROTHER and HARVEST, because YouTube keeps rates below 30. In BRINE it was [[test-log-sizes#which-pixels-were-lost-in-brine-breadth-and-clean|likely so]]: YouTube would now halve its rate, but an older program at YouTube is not excluded. In LOCK it was likely made by YouTube, which drops pictures in an upload of more than 30 frames a second. One upload of 40 was tested and came out at 30; none of 38 was.
- **Two kinds of repeat.** Some videos on the disputed accounts [described below](#differences-between-years-and-channels) show one frame in six twice in a row. That is the trace of a video made at 25 frames a second and saved at 30. The list of triangles gives a similar trace, because corner 3 follows itself. The dots distinguish the two cases. A change of speed shows a finished frame twice, with the same dots. In LOCUS, STEM, [[moth|MOTH]] and CULLET [[test-log-files#which-repeats-are-a-change-of-speed|the repeated color has new dots]], so their repeats are no evidence of 25 frames a second.

::image analysis/frame-rate/two-repeats.png | Two kinds of repeat, with six frames of each. PORT shows one finished picture twice, dots included. CULLET sends one color twice, with new dots

::image analysis/how-made-page/model-to-video.png | The steps from a model to a video, with BREADTH as the example. Parts 1 to 3 were calculated by this project, and parts 4 and 5 are from the video. Compression changes the numbers slightly

## Sound

- <span id="fold-files-number-formats-speeds-loops-and-the-pages-of-the-poem"></span>**Number formats.** A **number format** states how bytes become heights. In the simplest, one byte is one height. [[season-15-files|Season 15]] has six formats, and very likely a seventh, VOX ADPCM, a telephone format in which half a byte is one step up or down. [[harvest-sound#the-format|HARVEST]] and [[slim-sound|SLIM]] very likely have VOX too. LOCUS's files [[audio-composites#worked-example|were opened twice]], in two formats.
- **Speeds.** They reach from 100 characters a second in the poem to 5,000 bytes in BRINE and 44,100 in season 15. [[audio-composites#known-cases|The table of known cases]] gives each.
- **Raising the rate.** A sound file needs tens of thousands of heights a second, so a program must calculate the values between the few that it has. The way in which it does so [[programs#libsoxr|leaves a trace]].
- **Texts.** The poem was [[poem-extraction#blocks-of-235|padded with blanks]] and stands on [[poem-extraction#the-alphabet-page|pages with an alphabet]] in [[fond|FOND]] and [[max-tend|MAX TEND]]. CULLET's text is the list of its own colors, so one list was used twice, as frames and as sound. [[clean#the-left-channel|CLEAN]], [[quot|QUOT]] and [[crimp#the-word-list|CRIMP]] hold other texts.
- **The noises of HOLDOUT** stand for characters. They were cut one after another from [[holdout#the-file-behind-the-noises|one long sound]], in the order a to z, then A to Z (proven).
- **Combining.** HARVEST plays [[harvest-sound|two recordings]] over a slowed file, which holds the second of them again, and seven BRINE videos have [[brine#the-recording-under-the-hiss|a recording under the hiss]].
- **Loops.** Of 180 soundtracks of 20 seconds or more, 96 [[test-log-soundtracks|play a passage again]]. HOLDOUT and [[port|PORT]], on a disputed account, repeat after a whole number of samples at 44,100 a second, so they were likely edited at that rate. FOND does not, so its speed or rate was likely changed after the repeats were joined.
- **Slowing like a tape,** where the pitch falls with the speed. The recording of [[redloc|REDLOC]] is slowed 2.05 times in HARVEST, and JALVINSACH's two overloaded sounds about 51.4 times. REDLOC itself is DELOCK slowed 1.52 times, but lowered by [[lock-family#one-recording-three-speeds|about 1.2 semitones more]] than slowing alone gives. The page on programs lists [[programs#slowing-without-a-change-of-pitch|sounds slowed without a change of pitch]].
- **Raising the pitch.** [[golden#the-sound|GOLDEN]]'s sound, a Windows event log, was raised about 3.19 times. To keep the length, pieces of 36.6 milliseconds were played that overlap by two thirds.
- **Overloading.** HARVEST's long recording and, very likely, [[love|LOVE]] were made too loud, which cuts off the tops of the wave.
- **MP3.** [[soundtrack-measurements#soundtracks-once-stored-as-mp3|At least 20 soundtracks]], one only in part, were MP3s before the upload.

## Differences between years and channels <span id="differences-between-years-and-channels"></span><span id="development-of-the-methods"></span><span id="working-habits-shown-by-the-videos"></span><span id="what-this-says-about-how-they-worked"></span>

[[compared|All series compared]] gives these properties for 107 series and videos. The counts below are of its rows, where a series is one row.

| Period or account | Sources and form | Dots on a frame | Speed |
| --- | --- | --- | --- |
| 2015 to February 2016, [[first-channel|first channel]] | Short clips: 23 of the 26 rows of 2015. LOCK is the first long picture | One, black, until February 5, 2016. About ten, dark and light, from February 14 (a count by program, which misses faint ones, finds 5 to 10) | Clips saved at 30 frames a second, BRILL at 25. LOCK made at 38 |
| 2016 and 2017, [[twitter|Twitter]], [[second-channel|second channel]] and [[ot-channel|OT channel]], a further YouTube channel on the list of real accounts of March 2019 | Short clips on Twitter. Long pictures, and 3D shapes from May 26, 2016 | About ten in 26 rows, none in four | Made at 1 to 55.5 pixels or corners a second before November 2016, afterward at 15 to 31 |
| [[channels#left-off-the-list|Disputed accounts]], from November 2017 | Pictures, and text sent as colors. No text in the sound | Up to five, light, in ten rows. None in five | Made at 25 a second in 13 of the 14 rows where this is known: 12 were saved at 30, and NEO at 25 |

The disputed accounts are a second Twitter account and a third YouTube channel, whose authorship is uncertain. Their videos are later than all others, so a change of habit by one maker and a different maker predict the same differences. The speed is [[third-channel#speed|weak evidence]] for a different maker, because 25 is what ffmpeg uses when no speed is given.

The order of posting is not always the order of work. Season 20 is [[original-series#season-20-is-delock-in-pieces|DELOCK cut into pieces]], posted two days before DELOCK, and GOLDEN contains parts of DUAL, posted a day later.

## Posting, changes made by YouTube, and the statements of 2022 <span id="naming-and-posting"></span><span id="5-name-it-and-post-it"></span><span id="5-naming-and-posting"></span><span id="processing-by-youtube"></span><span id="statements-of-the-2022-account"></span><span id="what-the-2022-account-says"></span>

- **Posting.** The original series began with about 31 videos a minute (1,247 in 40 minutes). [[programs#posting|The page on programs]] gives the evidence for a script.
- **YouTube** converted every upload. This blurs the bytes of a file played as sound, sets the sample rate of some copies to 48,000 whatever it was before, and [[missing-repeats|likely removed exact repeats]].
- **Text turned into colors** is known only from [[hidden-text|videos of disputed accounts]].
- **The 2022 account,** which [[answers-tested|likely belongs to the creator]], named no program and gave no source file. Two of its statements about method agree with the measurements: CULLET consists of "various built up shapes, distorted with displacement noise," and parts of DUAL are in GOLDEN. Of a third, that DUAL is LOCK turned into depth, [[dual#is-it-lock-in-3d|no sign was found]].

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **BREADTH and Blender 2.78.** The timeline placed BREADTH beside version 2.78, the current one when it was posted. Its traces are those of an older version, most likely 2.77a.
- **NEO and FORM.** The method of slowing was called proven. It is very likely, and Audacity is not shown, because other programs use the same method.
- **BREADTH's edges.** The number compared was given as 15,566. It is 15,565.
- **VOX in season 15.** VOX was named for HARVEST and SLIM only. One noise of season 15, ♐456844, very likely has it too.

</details>
