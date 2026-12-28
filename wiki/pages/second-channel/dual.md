---
title: DUAL
family: 3D shapes
finds: [always more, there is always more]
families: [text-in-sound]
tags: [3D shape, text in the sound, handshake, found by the community, found by this project, first published by mnat, in the 2022 answers]
summary: "Ten videos of plain colors. Used as positions in space, the colors draw one solid object, very likely built in flat layers and sent as a list of 197,120 small triangles. What it represents is unknown. Apart from a short signal at both ends, its sound is made from one sentence, \"THERE IS ALWAYS MORE\", stored as text."
date: 2017-03-19
until: 2017-03-24
count: "10"
held: "all"
group: second
state: partly solved
shows: "A solid 3D object in flat layers"
channel: "[[second-channel|Second channel]]"
length: "1:06:40 each, the last 1:06:00"
sources: [DUAL]
evidence:
  - analysis/dual-two-reliefs/dual.txt | the measure for two height pictures, on DUAL and on the made solids
  - analysis/fresh-reader/dual_by_hand.txt | the triangles, the boxes and the sentence, repeated from the words of this page (program beside it)
  - analysis/dual-page/v2/CHECKS.txt | the marks of Remesh in DUAL's list: limits written beforehand, results, and what cannot be told
  - analysis/dual-page/v2/marks.py | measures the cube, the spacing of the corners and the lid
  - analysis/dual-page/v2/marks-controls.txt | its results for lists whose origin is known
  - analysis/dual-page/v2/marks-dual.txt | its results for DUAL
  - analysis/dual-page/v2/middle.txt | the middle of the cube, by a second program without a fit
  - analysis/dual-page/v2/axes.txt | the order of the list with the axes turned
  - analysis/dual-page/v2/claims.tsv | the statements added or checked again in the latest version of this page
  - analysis/first-frames/lists.txt | the first and last frames of each video
  - analysis/dual-page/v3/claims.tsv | each statement of this page and how it was checked, December 25, 2026
  - analysis/dual-page/v3/CHECKS.txt | the marks for the count of GOLDEN's points in each video of DUAL
  - analysis/dual-page/v3/points.py | makes this count and draws the points
  - analysis/dual-page/v3/points.txt | its results
  - analysis/dual-page/v3/counts.py | draws the number of points at each level
  - analysis/dual-page/claims.tsv | the statements of the earlier version of this page
  - analysis/dual-page/joins.py | counts neighboring triangles that meet exactly, in two copies of the videos
  - analysis/dual-page/joins.txt | its results
  - analysis/dual-page/colours.py | the colors of the MP4 files, in two ways
  - analysis/dual-page/joins-median.txt | the same count with the middle value of each frame
  - analysis/dual-page/loose.py | the control: loose points and four-cornered faces, sent through a video
  - analysis/dual-page/loose.txt | its results
  - analysis/dual-page/sound.py | reads the whole soundtrack in order of time and draws it
  - analysis/dual-page/sound.txt | its results
  - analysis/dual-page/offset.txt | the mean height of the noise against the mean of the text
  - analysis/dual-page/ends.txt | where the sound ends in DUAL 0 and DUAL 9
  - analysis/dual-page/flat.py | lays the points out in rows of 769
  - analysis/mnat-repo/words/dual_block.txt | the repeating block, written out in characters
  - analysis/mnat-repo/words/dual_fast.txt | the noise against the sentence and 2,000 other orders of its letters
  - analysis/mnat-repo/words/dual_whole.txt | the block made again from its text
  - analysis/mnat-repo/dual_levels.py | reads the sentence in the sound and draws its levels
  - analysis/mnat-repo/dual_levels.txt | its output: the 17 levels. Its 25 rounds are 425 letters divided by 17, and not 25 sentences
  - analysis/mnat-repo/own_check.txt | all 425 held letters of the soundtrack
  - analysis/dual-page/dual_shape.py | the program on this page
  - analysis/dual-page/measure.py | the main figures, measured a second time from the colors
  - analysis/dual-page/measure.txt | its results
  - analysis/dual-page/pieces.tsv | the 18 pieces: the depth at which each starts and stops, its size and its place
  - analysis/dual-page/skin.py | lays the shaded surface over the points
  - analysis/dual-page/models.py | makes three of the views that can be turned
  - analysis/dual-page/figures.py | draws the frames, the triangles and the stretch of the list
  - analysis/dual-solid/CHECKS.txt | the marks for the tools, the changes and the results
  - analysis/dual-solid/score-dk.txt | the number of triangles for each chain of tools
  - analysis/dual-solid/corners-d.txt | the pairs and the order for each chain of tools
  - analysis/dual-solid/score-bk.txt | the control for the number of triangles
  - analysis/dual-solid/end.txt | where the list stops
  - analysis/dual-faces/CHECKS.txt | the test for triangles and for Blender's tools: limits, changes, results, and what was withdrawn
  - analysis/dual-faces/jumps.txt | the size of the step at each place in a group of six frames
  - analysis/dual-faces/swing.txt | the test for the order 1 2 3, 3 4 1, and the 43 chains of tools
  - analysis/dual-faces/confirm.txt | the same chains on numbers kept aside
  - analysis/dual-raw/walls.txt | which way the surfaces face
  - analysis/dual-raw/count.txt | how many points lie at each depth
  - analysis/dual-raw/order.txt | the cube in which the points are sorted
  - analysis/rerun-shapes/t1.txt | loose points and points inside
  - analysis/rerun-shapes/t5_solid.txt | the mirror images
  - analysis/rerun-shapes/lead_mirror.txt | the mirror images, by a second program
  - analysis/shorter-pages/shapes.py | draws the four layers
  - analysis/ramps/box.py | works out the order of the colors
  - analysis/ramps/histmatch.py | compares its colors with 622 pictures
  - analysis/diagrams-sound/box_order.py | draws the box cut into eight, and the order of the points
  - analysis/turnable/models.py | makes the view colored by time
  - analysis/audit/dates.txt | the frame count
---
DUAL is a series of ten videos, posted from March 19 to 24, 2017. The picture is one plain color at a time, and the sound is a whirring noise with quiet pauses. A color is stored as three numbers, for red, green and blue, which can also give a position in space: across, up and back. The color with red 43, green 160 and blue 86, for example, becomes the point 43 steps across, 160 up and 86 back. Used in this way, the colors of DUAL draw the surface of one solid object, very likely built in flat layers. Its subject is unknown.

::cloud models/dual-surface@3.14,0,1.65 | The object from its near side, where blue is lowest. No object has been recognized in this shape. "Surface" is a skin that this project laid over the points to give light and shade, and it stands about 1 level outside them. To see the points alone, press "Points" and then "Surface". The points have their own colors, lightened, and 60,000 of them are drawn | Near side @3.14,0,1.65 | Oblique @2.5,0.35,1.65 | Far side @0,0,1.65

The sound is made from [the sentence "THERE IS ALWAYS MORE"](#the-sentence-in-the-sound), apart from a short signal at both ends. [[words#term-mnat|mnat]], a member of the community who works independently of this project, published the quiet parts on December 24, 2026, and the noise a day later.

The words of certainty are [[how-this-project-works#degrees-of-certainty|defined on a page of their own]].

<span id="certainty"></span>

| Statement | Certainty |
| --- | --- |
| The colors draw [one closed solid object](#one-closed-solid) | Proven. Its surface encloses a space, and almost no corners lie inside[@4] |
| Every three points are the corners of [a triangle](#the-triangles) | Proven. Neighbors in the list share an edge in the way in which a 3D program divides a face with four corners, and loose points sent as a control do not. One criterion of an earlier test was not met; the grade rests on this later count[@2][@3] |
| The object is built in [at least four flat layers](#the-layers) | Very likely[@5] |
| It has [no two matching halves](#symmetry) | Very likely |
| It consists of [separate shapes](#the-pieces) and not of one picture turned into height | Possible[@6] |
| The triangles are sorted [box by box](#the-order-of-the-points) | Proven. Only 2.6% of random pairs of points are out of order, against 50% in a shuffled list[@16] |
| The list was made with [two tools of the program Blender](#blender) | Likely. It is not graded higher because [two criteria set beforehand were not met](#the-number-of-triangles)[@7] |
| The original object [extended about 9 levels further down](#the-cube) than the one that was sent | Likely, on the condition that these two tools were used[@1] |
| [[golden|GOLDEN]], posted the day before, contains [parts of DUAL](#dual-in-golden) | Proven. Its scattered points come from DUAL 1 to 9 by two counts, and from DUAL 0 only by the count in the copy of GOLDEN posted in 2022. A rectangle comes from DUAL 0 and 1[@8] |
| The quiet parts of the sound spell ["THERE IS ALWAYS MORE"](#the-sentence-in-the-sound), and the loud noise is [the same sentence](#the-machine-noise) | Proven. The 17 heights read as its 17 letters, and the noise differs from the sentence by 0.64 of a step, from 2,000 other orders of its letters by 3.29 or more[@10][@11][@17] |
| What the object represents, and what it was made from | Unknown |

## The videos

::video series/dual-0

<details class="data" markdown="1" open><summary>Working on this shape</summary>

- **File.** [DUAL.obj](/wiki/file/analysis/dual-page/DUAL.obj) (15.9 MB) holds all 197,120 triangles in the order sent, for Blender and other 3D programs. It is the output of the program under ["Repeating the work"](#procedure).
- **Axes.** In the file X is 255 − red (across), Y is green (up) and Z is 255 − blue (toward the viewer, with the near side in front). The unit is one level of a color, and the object measures 226 × 220 × 117.
- **What was tried.** [The table of techniques](/wiki/coverage?row=DUAL#the-table) lists every test of DUAL, with links to the entries.
- **What would settle it.** The entry in [[ledger|the open problems]] names the evidence that would identify the object or its source.

</details>

::sound analysis/soundtracks-page/clip-dual.mp3 | The first eight seconds, with a short signal followed by the whirring noise

DUAL 0 to 8 last 1:06:40 each, and DUAL 9 lasts 1:06:00. Every color is shown for two frames, a fifteenth of a second. The color of a frame is the average of its pixels, which is identical in both frames for 92 to 94% of the colors, depending on how the average is rounded. The pictures were very likely made at 15 a second and [[test-log-files#who-changed-the-speed-of-the-videos-the-creator-or-youtube|doubled to 30 before the upload]]. The colors end at 57:04 of DUAL 9, after which only the sound continues.

The list begins with the first frame of DUAL 0 and runs through all ten videos without a gap. DUAL [[test-log-sizes#is-there-one-rule-for-how-the-videos-start|lacks the two additional frames]] with which each video of [[slim|SLIM]] and [[fend|FEND]] starts and which must be left out there: in every video of DUAL the pairs of equal frames begin with the first frame and are still in step at the end.

## The flat picture

The ten videos hold 591,361 colors, which is exactly 769 × 769. [[true-sizes|Other series]] also send a square picture, one pixel after another. As a [[composites|composite]] with 769 to a row, the colors of DUAL show bands and no drawing:

::image analysis/dual-page/flat.png | DUAL's 591,361 colors in the order sent, 769 to a row. The bands are [the boxes](#the-order-of-the-points) in which the list is sorted. The white frame marks the piece that also stands in [GOLDEN](#dual-in-golden). The composite maker shows the same picture at 1,538 frames to a row, because every color lasts two frames

The length of the rows cannot be seen in DUAL itself, because each color resembles all of its neighbors in the list. The width is made very likely by GOLDEN, a picture of 769 × 769 pixels, in which a rectangle of DUAL stands. A rectangle could not be cut from a list never laid out in rows.

## From colors to a solid <span id="how-it-is-built"></span><span id="from-colours-to-a-solid"></span>

### From points to triangles <span id="the-triangles"></span><span id="from-frames-to-triangles"></span>

Each color is one point. Red is the distance across, green the height, and blue the distance back. One step of a color, from 0 to 255, is called a **level**, and serves as the unit of length.

That red, green and blue are the three directions follows from the order of the list, which is [sorted by boxes](#the-order-of-the-points): space is cut into eight equal boxes, each of them into eight again, and all points of one box come before those of the next. The sides of these boxes lie along red, green and blue. If boxes are laid along brightness and the two color differences, in which a video stores its colors, eight times as many pairs of points contradict the order [@1]. Which end of each direction is up or near cannot be known.

A 3D model is usually stored as a list of **faces**, small flat pieces with three or more corners. A face with four corners is often written as two triangles: corners 1, 2, 3, and then 3, 4, 1. DUAL does the same:

::image analysis/dual-page/frames-to-triangle.png | Twelve frames of DUAL 2, from 33:14.6, which last less than half a second and draw one face with four corners. The colors are those of the video and differ by only a few levels. This pair of triangles was chosen because its corners agree exactly; in most pairs the video has moved them a little

The points come in threes. Within a group of three, the squared distance from one point to the next is 2.6 on average, in square levels, and from one group to the next it is 69 [@2].

Neighboring groups share a side in one way. Two triangles of one face have corners 1 and 3 in common, so the last point of the first group equals the first of the second, and the first equals the last. Two triangles can share a side in 18 ways. The table counts the pairs of neighbors that share one exactly [@3], in the MP4 and WebM files in which YouTube saved the same videos. The two were compressed separately, so their errors differ.

| List | Pairs compared | As 1, 2, 3 and 3, 4, 1 | Commonest of the 17 other ways |
| --- | --- | --- | --- |
| DUAL 0 to 8, MP4 files of 2023 | 63,313 | 9,532 | 564 |
| The same, with groups begun one point later | 51,927 | 217 | 305 |
| Control: loose points near the triangles of DUAL 4 | 7,683 | 30 | 43 |
| Control: faces with four corners only | 10,534 | 5,320 | 22 |

Both controls were made by this project and sent through a video of the same kind. The alternative explanation, a list of loose points sorted by place, does not give the result.

Faces with three corners stand among the others. In a list of four-cornered faces only, nearly every pair begins at an even place, counted from 0; in the control 5,307 of 5,320 do. In DUAL 4,764 pairs begin at even places and 4,768 at odd ones[@3], because a face with three corners is a single triangle and moves the following pairs by one place.

The triangles are graded proven by this count, which a program written anew confirmed on [[test-log-colours#do-the-mp4-files-of-2019-show-duals-triangles|two further files]].

<details class="data" markdown="1"><summary>Further counts of the triangles <span id="fold-the-count-in-the-other-copies-mnat-s-count-the-first-test-by"></span><span id="fold-the-count-in-the-other-copy-mnat-s-count-the-first-test-by-b"></span><span id="fold-the-count-in-the-other-copy-mnats-count-the-first-test-by-br"></span></summary>

- **The 18 ways.** Each side of the first triangle can meet each side of the second in either direction, which gives 3 × 3 × 2 = 18.
- **Triangles on a line.** The table counts only triangles whose corners do not lie nearly on one line: the sine of the angle at the first corner must exceed 0.3. The middle corners of the two triangles must differ. These conditions are needed because a video can place loose points on a line and thereby imitate a shared side. Two earlier tests had been misled in this way and were withdrawn.
- **Two further MP4 files.** The archive of 2019 also holds DUAL 5 and 9 as MP4 files, in which [[test-log-colours#do-the-mp4-files-of-2019-show-duals-triangles|the expected way leads as well]], with 858 against 95 and 646 against 58 pairs. DUAL 9 is lacking in the table. Every color stands in two frames, of which the first was used.
- **The WebM files of 2019.** In all ten videos 22,898 pairs were compared. The expected way occurs 493 times and the next 387 times. Fewer corners agree exactly in this copy, so the lead is small and is no evidence by itself.
- **mnat's count.** mnat [published](https://github.com/MaheshNat/unfavorable-semicircle) 3,959 pairs of this kind, against 22 in one other order, 1, 2, 3 and 1, 3, 4. Triangles on a line are not left out there. Counted in that way, the nine MP4 files give this project 10,748 against 143, and all ten WebM files 996 against 94. The number depends strongly on how a frame becomes one color. This project took the mean of all pixels; with the middle value, which ignores stray dots, its count is [17,648 against 179](/wiki/file/analysis/dual-page/joins-median.txt). mnat's program for this count is not in the repository, so 3,959 could not be reproduced. All counts support the same order, and in all of them even and odd places are equally common.
- **The controls.** Their files have 6 to 7 kbit/s of picture, against 22 in DUAL 4, and lack its stray dots. The loose points move by 7.3 squared levels within a group, against 4.1 in DUAL 4. The criterion, a lead of at most 2 to 1 for loose points, was set before the run and was met.
- **Criteria of the count.** The count uses the MP4 files, whereas the triangles were found in the WebM files. It was made after the test by brightness, described next, had not met one of its criteria. No criterion was set for DUAL's own count. That for the control of loose points was set after DUAL's count was known and before the control was run: the expected way was not to occur more than twice as often as any other. The control met it, with 30 against 43.
- **The test by brightness.** A video keeps brightness better than color. The score is about 1 if neighbors always share corners 1 and 3, and 0 if they are unrelated. DUAL has 0.53, with an error of 0.004, loose points −0.02, and a list of four-cornered faces alone 0.89.
- <span id="earlier-test"></span>**A criterion not met.** With corners 1, 2 and 3 of every group renamed 3, 1 and 2, the score by brightness was to fall to a fifth of 0.53. It fell to 0.17, a third. The triangles are graded proven by the table above, which does not use this score.
- **Distances.** From group to group the distance is between 48 and 116 squared levels in the single videos. The test log describes [[test-log-colours#are-dual-and-fend-lists-of-faces-from-blender|both tests]].

</details>

### From triangles to a closed solid <span id="one-closed-solid"></span><span id="from-triangles-to-a-surface"></span>

Triangles that follow each other in the list mostly lie side by side, and all 197,120 together cover the object:

::image analysis/dual-page/triangles-to-surface.png | Triangles 84,401 to 84,800, which DUAL 4 sends in 80 seconds (left), and their place among all points, which are brighter when nearer (right). The object is seen from the near side | 3D: models/dual-triangles@0,0,1.8

The object measures about 226 × 220 × 117 levels: across, up and back. Its surface encloses a space: when space is divided into cubes of 4 levels, no path leads from outside to the 6,555 empty cubes within, unless it crosses the surface. A hole narrower than 4 levels would not be noticed. Only 0.002% of the corners stand apart from all others, and 0.08% lie more than 5 levels inside the solid [@4]. An alternative would be [[test-log-colours#are-duals-points-dithered-between-layers|points scattered between two depths]], as dots make up a gray in print. When this project scattered 3% of the triangles by one layer, however, the share inside rose [[test-log-colours#six-tests-of-shapes-and-pixel-orders-with-present-inputs|to 0.9%]].

This holds for the object as sent. The original may have been open, because the [likely tool](#blender) closes every surface that it is given.

The list ends where the square of 769 × 769 is full, and not where the object is complete, since 197,120 triangles and one point fit into it. The order of the list shows that [a small remainder is missing](#blender).

<span id="procedure"></span>

<details class="data" markdown="1"><summary>Repeating the work: a program that makes the shape from the videos</summary>

The program needs Python with numpy, and ffmpeg ([[repeat#requirements|how to install them]]), and runs for one to two minutes.

1. The ten videos, 370 MB with two spare MP4 copies, are downloaded with `python3 get_files.py files.tsv "DUAL *" --archive 2019`. The program and the list named here are on the page [[downloading|Downloading the videos]].
2. The program, linked below, is saved in the same folder as `dual_shape.py`, and started with `python3 dual_shape.py *DUAL*.webm`.
3. It writes `DUAL.obj`, the list of triangles, which 3D programs such as Blender open, and `DUAL.pgm`, a picture of the near side in which nearer points are brighter.

The program is [`dual_shape.py`](/wiki/file/analysis/dual-page/dual_shape.py).

It prints:

```
1182722 frames, 591361 points, 197120 triangles
average squared move after frame 1 to 6 of a group: 0.09 2.7 0.08 2.63 0.1 68.42
size in levels, across, up and back: 226 219 117
```

The second line is the check. The color hardly moves after frames 1, 3 and 5 of a group of six, moves a little after 2 and 4, and jumps after 6[@2], because the groups are three points of two frames each. The height, about 219.5 levels, is printed as 219 and given on this page as 220.

The colors must be used raw. A copy that this project first worked with had its contrast stretched, which doubled the depth and made the sides look steeper. All figures on this page come from the raw colors.

</details>

## Form of the object

### The layers

From front to back, the outlines stay where they are for some depth, until a whole sheet fills in and new outlines begin.

::image analysis/shorter-pages/dual-layers.png | The points near four depths, in white, on the whole object, in gray, from the near side. Filled white areas are flat sheets, and white outlines are the sides of a part that goes on

| Layer | Front at blue | Most points at blue | Content |
| --- | --- | --- | --- |
| 1 | 12 | 15 | Four lumps near the middle, and a slanted bar below them |
| 2 | 34 | 37 | The large flat piece behind them |
| 3 | 55 | 58 | A band along the upper edge, and the ragged edge at the bottom |
| 4 | 81 | 88 | The spikes |

The evidence for the layers is the direction of the surface. Of the small patches of surface that are flat enough to have a direction, 15 to 17% face straight to the front or back, along blue[@5]. For red it is 1 to 2%, for green 2 to 3%, and for a random smooth shape 3% [@5]. The points also crowd at the depths in the table, but this is weak evidence by itself, since they crowd at one place in green and one in red as well.

<details class="data" markdown="1"><summary>Four other explanations of the layers, and why they fit less well</summary>

- **The program that made the triangles.** The [likely program](#blender) divides space into small cubes, and could leave steps. Its cubes, however, are about 1 level wide here, whereas the layers are 21 to 26 levels apart, and steps of cubes would appear in red and green alike.
- **The video.** Rounding and compression move a color by a few levels, not by 20.
- **A picture whose brightness was turned into height.** With a few shades of gray it would give flat sheets too. The layers do not exclude it; [the next section](#the-pieces) compares it with separate shapes.
- **A lid.** The likely program closes an open surface with a sheet across the opening. In [[fend|FEND]] [[test-log-colours#what-is-the-lower-layer-in-fends-second-list|such a lid]] was found, at the height of the surface around it. One of DUAL's flat sheets could be a lid as well, since the list [does not show](#marks-of-remesh) which sheets the original had.

</details>

<details class="data" markdown="1"><summary>The layers in 3D, and how they were measured <span id="fold-3d-view-the-object-cut-into-its-layers-slices-counts-and-the"></span></summary>

::cloud models/dual-depths@1.95,0.25,1.3 | The surface, cut at blue 24, 46 and 70, with the near side to the left. Each button shows or hides one part. The colors and the shading were added by this project | Oblique @1.95,0.25,1.3 | Edge-on @1.57,0,1.3 | Near side @3.14,0,1.65

::image analysis/dual-raw/slices-blue-raw.png | The object in 31 slices of four levels, from front to back, in rows from the top left. The 3D viewer can show a slice at any depth, for example [layer 2, at blue 34 to 40](/3d#all/dual@3.14,0,1.3@slice=blue,37,6)

::image analysis/dual-page/v3/counts.png | Number of points at each level, with each color on its own scale. The numbers in blue are the layers of the table; the peak without a number, at 71, is mostly the back of layer 2. In green and red only the highest peak is numbered

- **Sides.** Straight walls would be side-on to blue. They make up 19 to 29% of the clear surface, and a random shape gives 26%, so there is no sign of them.
- **Counts.** Blue runs from 1 to 123. The peak at 58 is weak and disappears when the count is smoothed most, so a thin extra layer could have been missed. The front has flat pieces at that depth, however.
- **Further views.** The general [3D viewer](/3d#all/dual) draws high blue nearest, so it opens on the far side of DUAL. An [X-ray](/wiki/file/analysis/dual-raw/xray-raw.png) adds the points of all depths together. A [flat drawing of the near side](/wiki/file/analysis/dual-raw/drawing-both-ways-raw.png) marks each jump in depth with a line, both ways around. Which way around is right is unknown.
- **A strict test** asks for sheets and walls together to make up half of the clear surface. Only [[fend|FEND]] passes, with 0.86 to 0.90; it is a flat picture with brightness as its depth. DUAL reaches 0.36 to 0.45, because it lacks the walls.
- **A second test** asks whether many faces point along one axis and gather at three or more depths. The solid rebuilt from DUAL passes it, DUAL's loose points do not, and it [[test-log-colours#six-tests-of-shapes-and-pixel-orders-with-present-inputs|finds no such layers]] in CULLET, POINT, SLIM, STEM, BREADTH or DIAGONAL. LOCUS cannot be told.

</details>

### Separate shapes, or one picture <span id="the-pieces"></span>

The object may consist of separate flat shapes, each given its own thickness, or be one gray picture turned into height. A comparison did not decide between them. Separate shapes explain 70% of the points and one picture 64%[@6]. The criterion set beforehand, a lead of 10 percentage points, was not met, and separate shapes are therefore graded only possible [@6]. The shapes were also fitted to DUAL, which favors them.

The simplest form of a picture turned into height is unlikely, because it has a flat back, or one that mirrors the front, and DUAL has neither. An open picture closed by the likely tool would have a lid as its back, which in FEND departs from one plane by about 4 levels (standard deviation).

Two pictures, one for the front and one for the back, [[test-log-pictures#can-duals-solid-be-written-as-two-height-pictures|do not give the exact form either]], because every line from front to back would then meet the solid once. In two small areas of DUAL, 0.3% of its outline, a second part lies behind the first, whereas ten solids made from two height pictures showed no such area. The test does not favor separate shapes, because one of ten made stacks of separate shapes showed none either.

::image analysis/dual-two-reliefs/double-places.png | Left: the near side, nearer parts brighter, with the two double places in orange. Right: cuts through both, seen from above, with the near side at the top. In the shaded stretches a separate part lies behind the first, with nothing between them

<details class="data" markdown="1"><summary>The 18 pieces in 3D <span id="fold-3d-view-the-18-pieces-that-were-told-apart-by-hand-and-signs"></span></summary>

::cloud models/dual-pieces@3.14,0,1.4 | The 18 pieces, numbered from the nearest front to the farthest. Yellow, green, blue and violet stand for fronts before blue 24, 46, 70 and behind it. The colors and the shading were added by this project, and the points were thinned. "Sides and backs" adds the points that belong to no piece's front | Near side @3.14,0,1.4 | Oblique @2.4,0.35,1.4 | Edge-on @1.57,0,1.4

- In the two areas in which a second part lies behind the first, the parts are 24 and 35 levels apart. Elsewhere no lasting second part was found, and gaps thinner than about 10 levels could not be judged.
- The fronts of 14 pieces lie within 2 levels of one of the four depths, which both explanations predict.
- Of the 12 pieces whose own back can be seen, 6 have a sloping back, which neither explains.
- Piece 2 has a matching lump at the back, so it may go right through. Pieces 3 and 4 are hollow from behind.
- The front lumps are not flat to the edge: they curve back by about 5 levels. The object was likely smoothed a little, or drawn with rounded edges.
- The test log describes [[test-log-colours#is-dual-separate-shapes-or-one-picture-turned-into-height|the comparison]], and a file gives [the table of the pieces](/wiki/file/analysis/dual-page/pieces.tsv).

</details>

### Symmetry <span id="symmetry"></span>

The object as a whole has no two matching halves. Its best mirror image shares 48% of its volume with it. Among 178 free 3D models drawn at random from public projects the middle value is 94%, and 7% of them lie below DUAL. A [[test-log-colours#six-tests-of-shapes-and-pixel-orders-with-present-inputs|second program]], which measures distances between surfaces, agrees. A symmetrical object that was cut or joined to others is not excluded.

## Order of the list <span id="the-order-of-the-points"></span>

The triangles are sorted by position. The object stands in a cube, which is cut into eight equal boxes, each of those into eight, and so on. Apart from the end of the list, the points of one box come before those of the next:

::cloud models/dual-boxes@-0.5,0.35 | The eight boxes pulled apart, here from the far side. The numbers give the order in which the boxes come. At most 12,000 points of each box are drawn, and the colors were added by this project

Of random pairs of points, 2.6% are in the wrong order, where a shuffled list gives 50%[@16]. The points on the first cuts between the boxes, about 1% of the list, come last. The tool described below sets them apart in this way, whereas a plain sort by boxes has no reason to do so. [[locus|LOCUS]] and most of [[fend|FEND]] are [[3d-composites#order-by-boxes|sorted in the same way]].

<details class="data" markdown="1"><summary>The order of the list as a chart and in 3D, and three counts of the pairs out of order <span id="fold-the-order-of-the-list-as-a-chart-and-in-3d"></span><span id="fold-the-order-as-a-chart-the-object-coloured-by-time-and-the-dep"></span></summary>

::image analysis/turnable/box-order-charts.png | The box in which each point lies, with time running from left to right. The upper chart shows the eight boxes. The lower chart shows box 3 cut into eight again, which has points in only four of its eight small boxes

::cloud models/dual-order@-0.5,0.35,1.35 | DUAL in its cube, colored by the time at which each point was posted, from purple (first) to orange (last). The colors and the shading were added by this project, and about one point in nine is drawn. "The last 1%" shows the last 5,461 points, in white: 51% lie within 1.5 levels of a cut through the middle, against 6% of the others

The share of pairs in the wrong order depends on what is counted. It is 2.6% for all points, which is the figure used on this page, 1.5% for the points without the end of the list (the last 5,461), and 1.9% for whole triangles without that end[@1]. With boxes along brightness and the two color differences, the 1.5% become 12.1%[@1].

Three fits give a cube 251 to 254 levels wide, with its middle at red 124, green 127 to 128 and blue 61. It fits best with equal sides. A box half as deep sorts the points worse, 3.2% against 2.6%[@16]. The object was therefore as shallow as it is now when the list was made.

</details>

## Blender <span id="programs-used"></span>

The list was likely made with two tools of the free 3D program Blender. **Remesh** divides space into small cubes, builds the surface of an object anew with one small square for each edge of a cube that crosses it, and lists the squares box by box. **Un-Subdivide** then merges some of them into larger faces with three or four corners.

The idea was tested by calculation. A closed solid was rebuilt from DUAL's points, without using their order. It was put through several chains of tools in Blender 2.79b, and each list that came out was compared with DUAL's [@7]:

| | DUAL | Remesh, then Un-Subdivide twice | Remesh alone | Remesh, then Collapse |
| --- | --- | --- | --- | --- |
| Triangles | 197,120 | 190,946 | 326,396 | 197,120, set by hand, so no evidence |
| Pairs of triangles in the wrong box order, without the end of the list | 1.9% | 2.4% | 0.5% | 25.6% |
| Largest difference from DUAL in how triangles pair up along the list; the criterion was 0.02 at most | – | 0.034 | 0.328 | 0.385 |

Collapse is another Blender tool that reduces the number of faces. No chain meets the criterion of the last row. The [true chain of a control](#blender-details) misses it as well, with 0.037, so this row cannot decide between them. Remesh lists the squares on the cuts in a fixed sequence, and DUAL breaks off before the end of it. The list was therefore cut short when the square picture was full, and its number of triangles is not the tool's total.

### Marks of Remesh in the list <span id="marks-of-remesh"></span>

Remesh leaves characteristic features, several of which are present in [[fend|FEND's second list]], very likely made with it. In DUAL:

| Feature | In DUAL | Meaning |
| --- | --- | --- |
| Faces with four corners only | No, [three-cornered ones stand among them](#the-triangles) | Remesh alone is excluded. Un-Subdivide after it leaves such a mixture |
| Closed surface | Yes | Agrees, but any solid model is closed too |
| Order box by box, with the squares on the cuts last and in a fixed sequence | Yes | Agrees. The strongest sign |
| Direction in which the corners run round | Seems reversed | Disagrees, unless a later step turned the faces |
| Cube 1/0.9 times as wide as the object | Yes: 0.9 × 251.6 is 226.4, and the object measures 225.7 | Agrees with 0.9, the value that Remesh uses unless it is changed |
| Middle of the cube at the middle of the object | Red and blue yes, [green no](#the-cube) | If Remesh was used, it was given a slightly different object |
| Corners at equal distances on flat sheets | Not found | Cannot be told. The errors of the video hide it |
| A lid over an opening | – | Cannot be told. A lid has no mark that sets it apart from other flat sheets |

No feature excludes the two tools together, and none proves them. The reversed direction and the middle in green each need a further assumption.

<span id="the-cube"></span>The cube lies lower than the object. Remesh puts its cube around the middle of the object it is given, and the middle of DUAL's cube was found from the order of the list alone [@1]:

| | Red | Green | Blue |
| --- | --- | --- | --- |
| Middle of the cube | 124.3 | 127.6 | 60.6 |
| Middle of the object as sent | 124.0 | 132.1 | 61.5 |

::image analysis/dual-page/v2/cube-middle.png | DUAL from the near side in the cube of its order. The cube's middle lies 4.5 levels below the object's. An object that also filled the strip at the bottom would have the same middle as the cube. Only the height of the strip is known, not where in it the missing part lay | 3D: models/dual-cube@3.14,0,1.6 | Near side @3.14,0,1.6 | Oblique @2.5,0.35,1.5

On two lists with a known cube the method was wrong by at most 0.7 levels, where the criterion was 1.5. A second program, which only looks for the level that parts neighboring boxes, puts the four cuts in green at 127.4 to 128.4. If Remesh was used, the object given to it therefore reached about 9 levels further down, to green 14 and not 23. The missing end of the list does not explain this, because it belongs at high red and high green. A small loose piece below would explain the difference, since Remesh by default removes pieces that are not joined to the rest, and [[fend#the-program|likely did so in FEND]]. This was not tested. The alternative explanation is a program that places its cube by another rule.

<details class="data" markdown="1"><summary>How the equal distances and the lid were tested</summary>

Remesh puts one corner into each of its small cubes, so that on a sheet square to a direction the corners stand 0.98 levels apart in DUAL's cube. [[test-log-colours#does-duals-list-show-the-marks-of-blenders-remesh|A test of these distances]], and one of the places of the corners in a lid, could not decide: DUAL does not show the distance, but neither does the list calculated in Blender, once its corners are moved as a video moves them.

</details>

### The number of triangles

Two criteria set beforehand were not met, and the two tools are therefore graded likely and not very likely. The chain was chosen by the number of triangles in four of the eight boxes, and tested on the other four:

| Test | Criterion, at most | DUAL | Control |
| --- | --- | --- | --- |
| Error of the calculated number in the other four boxes | 3% | 4.9% too few | 3.1% too few |
| Typical error in the 32 smaller boxes of these four | 9.2% | 11.6% | 4.8% |

The control is a list that this project made with the same two tools. The method itself thus explains most of the first error, but not the second. The likely cause is that thin parts of the object were lost when the solid was rebuilt. In the 18 small boxes where it is complete, with 75% of DUAL's triangles, the calculated number is 99.2 and 99.7% of DUAL's in the two halves. This was examined after the result, and does not replace the criteria.

mnat came to the same two tools with separate programs and with Blender 2.78c, the version current in March 2017. In mnat's measure, the share of neighbors that pair up is 0.594 in DUAL and 0.558 to 0.603 after the two tools, against 1.000 for Remesh alone and 0.103 for Collapse. This project has not repeated the test. Another program with the same code would give the same list, and [[programs#blender|none was tested]].

<span id="blender-details"></span>

<details class="data" markdown="1"><summary>How the two tools of Blender were tested <span id="fold-what-the-test-could-not-decide-the-version-of-blender-and-th"></span></summary>

- **mnat's solid.** mnat's first list had 25% too many triangles, and the solid was then smoothed until the number was near.
- **Rounds.** Two, three and four rounds of Un-Subdivide fit about equally well.
- **Direction.** The corners of DUAL's faces seem to run round in the opposite direction to Remesh's own. The step that turned them is not known, nor is the object that was given to Remesh.
- **Tests without a decision.** The order and the corners of single triangles could not be tested, because the video is too coarse for triangles of this size. The criteria for the pairs, such as 0.02 for the swing below, were met neither by DUAL nor by the control's true chain, with 0.034 and 0.037.
- **Version.** Blender 2.79b was published in 2018, a year after DUAL, when 2.78 was current. Remesh is [the same file in 2.78 and 2.79b](/wiki/file/analysis/remesh-order/source.txt). The code of Un-Subdivide [differs only in names](/wiki/file/analysis/blender-versions/remesh_unsubdivide.txt), but the helper functions that it calls were not compared. Version 4.2.23 cannot stand for them: [at most 0.6% of the triangles](/wiki/file/analysis/dual-faces/oldnew.txt) are at the same place in its list.
- **Swing.** If triangles come in pairs, the score for a join is high at one step and low at the next. The swing is the correlation of this score with itself one, two, three and four triangles further on. All lists were sent through a video first:

| Swing | DUAL | Un-Subdivide twice | Remesh alone | Collapse |
| --- | --- | --- | --- | --- |
| To the next triangle | −0.168 | −0.171 | −0.109 | 0.217 |
| To the second | 0.143 | 0.156 | 0.471 | 0.049 |
| To the third | −0.060 | −0.060 | −0.166 | 0.042 |
| To the fourth | 0.070 | 0.064 | 0.315 | 0.046 |

::image analysis/dual-solid/dual-solid.png | Comparison of DUAL with lists calculated in Blender 2.79b from the rebuilt solid. The upper row shows the number of triangles in each small cell in DUAL and in two of these lists, seen along blue and turned by half a turn against the views above. Thin blades at the top and on the right are incomplete in the calculated lists. The chart at the lower left gives the number of triangles, with DUAL's as a line, and the chart at the lower right how strongly pairs of triangles repeat along the list, after a video. No 3D view of this comparison is offered, because the lists calculated in Blender were not kept

The test log describes [[test-log-colours#which-tool-made-duals-list-of-triangles|how the tools were tested]].

</details>

## DUAL inside GOLDEN <span id="dual-in-golden"></span>

GOLDEN was posted on March 18, 2017, the day before DUAL 0. Parts of DUAL are woven into it: single points over the whole picture, a rectangle, stripes, and dots in the strip along the bottom. [[golden#dual-is-scattered-through-it|GOLDEN's page]] shows each kind and the evidence for it. The drawing gives the scattered points at their places in DUAL:

::image analysis/dual-page/v3/points.png | DUAL laid out in rows of 769 and darkened by this project. The yellow dots are 546 of its points that stand in GOLDEN at the same row and column, enlarged. The white frame is the piece that GOLDEN shows as a rectangle, from which no scattered point was taken

Practically the whole list, or a source of both, existed before the first video of DUAL was posted. In the copy of GOLDEN posted in 2022, the scattered points come from [[test-log-dots#do-goldens-scattered-points-come-from-all-ten-videos-of-dual|all ten videos]], 44 to 71 from each, and the last is the 590,035th of the 591,361 [@8]. The points were evidently taken from every second row and column of DUAL. For DUAL 1 to 9 all 497 lie on an odd row and an odd column, and for DUAL 0 49 of 53, where only one in four would by chance.

The share of DUAL 0 in the scattered points rests on the copy of 2022, because [[golden#scattered-points|a second count]], on the videos as posted, meets its criterion for DUAL 1 to 9 only. The rectangle, however, comes from DUAL 0 and 1.

## Sound

Both channels carry the same sound. After the opening signal, which is the second half of the [[handshake|handshake]] found in many of the videos, 132.6 seconds of loud noise alternate with 33 seconds of near-silence. All ten videos have one soundtrack. It ends at 1:06:00 with the same signal.

::image analysis/dual-page/sound-track.png | Plan of the soundtrack of DUAL 5, measured by this project, in which "Machine noise" is [the loud noise](#the-machine-noise). The pattern is regular up to 43:50. There, and again at 55:13, noise is inserted into the middle of a sentence. From 58:40 to the end the pieces are cut short

### The sentence in the sound

The near-silent parts spell "THERE IS ALWAYS MORE", without its spaces. mnat [published this](https://github.com/MaheshNat/unfavorable-semicircle) on December 24, 2026 [@9], and [[test-log-sound#does-duals-sound-spell-a-sentence|this project confirmed it]] a day later with a program of its own [@10]. In these parts the wave does not swing. It rests at one height for 1.5 to 2.3 seconds, then steps to the next, 17 heights in all:

::image analysis/dual-page/sound-letters.png | The wave in the quiet part of DUAL 5 that begins at 4:58, in which each flat stretch is one letter. The scale on the left is the height of the wave, counted so that silence is 128. T stands at 84, H at 72 and E at 69

1. Measure the heights. Use the MP4 copy of DUAL 5, because the WebM copy [distorts the heights](#copies-of-the-sound). Smooth the sound over 0.05 seconds, and take every stretch that stays level for 0.6 seconds or more as one height.
2. Find the unit. In sound of 8 bits, heights are whole numbers from 0 to 255, and silence is 128. The program, which was given no word, sought the size of step for which all heights become whole numbers, and found 0.00265 of full height. This is about a third of a step in 8-bit sound at full volume (1/128), so the sound was made quieter. The 17 heights then lie within 0.15 of a whole number. Over the whole soundtrack, 425 heights differ from one by 0.044 on average, whereas heights unrelated to whole numbers would differ by 0.25.
3. Read the numbers as letters. A computer stores each letter as a number, such as 84 for T, 72 for H and 69 for E. The first 17 numbers are 84, 72, 69, 82, 69, 73, 83, 65, 76, 87, 65, 89, 83, 77, 79, 82 and 69, or THEREISALWAYSMORE[@10].

Two choices are made. Half of the step fits equally well, and the largest step that fits is taken. Silence is assumed to be 128; with 129 the heights would read UIFSFJTBMXBZTNPSF, and no other value gives only capitals. The assumption can be avoided: when the sentence that the account of 2022 had stated is laid on the heights, silence falls at 128.02.

The sentence is heard 22 times[@10]. The first begins at 2:12, and the next 14 follow at intervals of 165.5 seconds. In all, 20 are whole and two are broken in two by inserted noise. Eight shorter pieces, such as REIS, stand among the cuts at the end.

The same words are proven to stand in a line of tiny letters in [[golden#the-text|GOLDEN]]. The [[answers|answers]] of June 2022, likely from the creator, state them too.

### The loud noise <span id="the-machine-noise"></span><span id="the-recording"></span>

The noise is the same sentence with its spaces, played fast: 17.64 characters a second, in a loop of 21 characters or 1.1905 seconds. mnat published this on December 25, 2026, and [[test-log-sound#how-does-clean-begin-and-what-fills-duals-block|this project confirmed it]].

Two playings of a passage of DUAL 0 [[test-log-soundtracks#does-one-playing-of-a-passage-hold-a-sound-that-the-other-lacks|differ in short stretches]]. Both are about equally loud there, and the difference has the pitches of the noise itself: the same noise is laid at other moments.

The letters are not visible in the noise, because the sound is blurred, so that each height runs into the next. The blur was measured only at the steps between the held letters, where the noise plays no part. The sentence was then blurred in the same way:

::image analysis/dual-page/sound-loop.png | One turn of the loop, as the average of 60. The orange line is DUAL's noise, the blue line the sentence with the blur measured elsewhere, and the gray marks are the letters before the blur

The two lines differ by 0.64 of a step[@11], where a step is the distance between two neighboring letters of the alphabet and the noise itself varies by 8.17. The best of 2,000 other orders of the same letters differs by 3.29 [@11]. The alternative explanation, a recording of a machine, gives no reason for an agreement with a sentence.

What is heard is very likely a trace of the slowing. The sentence itself lies below 8.4 Hz, too low to be heard. [[test-log-sound#why-is-duals-sentence-heard-as-a-loud-noise|A test of the audible part]] suggests that the sentence was first 5 to 7 times faster and was slowed by a program that lays short pieces of the sound one after another, about one every 23.4 milliseconds. Each joint leaves a trace. A wave calculated in this way agrees with the noise by 0.984 between 10 and 130 Hz, where 1 is identical, and the best of 300 other orders of the characters reaches 0.638 [@12]. Above 130 Hz the calculation does not agree.

DUAL's soundtrack is therefore [[text-in-sound|a text opened as sound]] and slowed. The program that slowed it is unknown.

<details class="data" markdown="1"><summary>Further measurements of the sound <span id="fold-the-whole-repeating-block-the-rate-of-the-values-the-copies"></span></summary>

- **The block holds nothing else.** It has 2,919 characters: the sentence 111 times, two low characters, and the 17 letters, each repeated 27 to 40 times. A wave made from this text differs from the real one [by 0.54 of a step](/wiki/file/analysis/mnat-repo/words/dual_whole.txt). The two low characters are likely the end of a line (13 and 10), as in a text file, but other pairs of low numbers fit as well.
- <span id="copies-of-the-sound"></span>**MP4 and WebM.** The search for the step needs no word only in the MP4 copies. In the WebM copy of DUAL 5 all heights are shifted by 0.4 of a step, so that silence stands at 127.6. The search then prefers a false step of 0.0022, which gives no words. The MP4 file in the archive of 2019 is sufficient: a second program, written from this page, read all 425 letters from it. A stretch counted there as level if it changed by less than 0.004 of full height.
- **Rate.** The noise consists of [[test-log-files#which-soundtracks-play-values-at-a-steady-rate|exactly 5,000 values a second]][@18], as the sounds of [[brine|BRINE]], [[harvest-sound|HARVEST]] and [[holdout|HOLDOUT]] do. It ends sharply at 2,500 Hz, half that rate. The handshake in front of it does not, and was therefore added separately. One character lasts about 283 of these values, so the rate belongs to the slowed sound and not to the text.
- **Copies.** DUAL 0 to 8 have one soundtrack, bit for bit in the WebM files. The file of DUAL 9 ends with the sound, at 1:06:00, where the others go on with [39 seconds of silence](/wiki/file/analysis/dual-page/ends.txt)[@15].
- **Offset.** The whirring has a [[dc-offset|DC offset]]: its wave is not centered on zero. The text explains it. The mean of the 21 characters is 68.2, which is 59.8 under silence. At the size of a step measured in the held letters, the mean height should be −0.159 of full height, and [−0.158 is measured](/wiki/file/analysis/dual-page/offset.txt) in DUAL 5[@14].
- **Repeats.** Before the sentence was known, a search with pieces of 8 and 41 seconds found that 63% of the soundtrack [[test-log-soundtracks#which-soundtracks-play-a-passage-again-and-is-fonds-passage-in-any-of-them|is heard more than once]] by its stricter measure.

::image Dual_audio.png | The wave of DUAL in both channels: one long loud part, and after it the quiet part with its steps. Drawn by Risto
::image Dual_no_dc_offset_in_handshake.png | The start of DUAL's sound. The handshake lies evenly about the zero line, and the whirring after it far below that line. Drawn by Risto

</details>

## Searches for a source <span id="other-tests"></span><span id="comparisons-without-a-match"></span>

No source of the object was found among 4,183 free 3D models, 40,767 free drawings and 40,539 font characters. A source that was cut or strongly changed would have been missed.

<details class="data" markdown="1"><summary>7 searches and comparisons without a match</summary>

| Compared with | Result |
| --- | --- |
| Free 3D models, by position | [[test-log-colours#are-dual-and-locus-meshes-from-unreals-starter-content|None of 1,958]] has the same shape |
| Free 3D models, by shared volume | [[test-log-colours#six-tests-of-shapes-and-pixel-orders-with-present-inputs|None of 4,183]]. The best shares 51% |
| Outlines of 40,767 free drawings and 40,539 font characters | [[test-log-colours#are-dual-and-fend-made-from-drawings-in-the-free-collections|None]]. Nor is DUAL a drawing simply given thickness: the sides of its outline lean by 8.7 degrees, against 0.9 to 1.8 in twelve drawings treated so by this project. About three quarters of the Openclipart collection was not compared |
| 622 pictures, for the same colors in another order | [[test-log-colours#what-are-the-colours-in-moth-fend-dual-locus-breadth-and-golden|None]] |
| [[golden|GOLDEN]], for the same pixels sorted | [[test-log-pictures#is-dual-goldens-pixels-sorted|No]] |
| [[point|POINT]], for the same surface; and DUAL itself, for a part repeated by a turn or a shift | None found by mnat, December 2026, nor by this project, which also looked for [[test-log-colours#do-the-3d-models-of-point-and-dual-share-a-part|shared parts]] with POINT. A test of the turn by this project [saw none either](/wiki/file/analysis/mnat-round2/links/spin.txt), but it hardly found the known turn in BREADTH and so proves little |
| Other color systems and printing inks, in place of red, green and blue | [[test-log-colours#do-duals-points-fit-another-colour-system-or-four-inks|Cannot be told]]. The systems score between 0.46 and 0.99, partly by the way they are built, with red, green and blue at 0.52, where 1 means that every surface lies along an axis. The [order of the list](#the-triangles) decides for red, green and blue |

</details>

### LOCK in 3D <span id="is-it-lock-in-3d"></span>

The 2022 [[answers|answers]] call DUAL the "LOCK image interpreted to 3D depth with additional 3D noise/shapes (best I can tell)". [[test-log-pictures#is-dual-the-lock-picture-in-3d|A test found no sign of it]]. [[lock|LOCK]]'s picture fits DUAL with a score of 0.781, where 1 is a perfect fit, whereas a scrambled copy of LOCK reaches 0.782 and an unrelated picture 0.928 [@13]. A LOCK of which more than about 70% was hidden or changed could have been missed.

<details class="data" markdown="1"><summary>Picture of the test, and its control</summary>

Shapes that this project made from LOCK's brightness scored 0.79 to 0.98, even with 70% of the shape hidden by extra blades. A plain conversion would thus have beaten the scrambled copy.

::image analysis/dual-lock/lock-scrambled-and-planted.png | The test for LOCK in DUAL. Each row shows a picture, a shape, and the first in red over the second in green. The top row has LOCK and DUAL, and the middle row a scrambled LOCK, which fits slightly better. The bottom row has LOCK and a shape that this project made from it

</details>

## Credits <span id="who-found-what"></span>

| Date | Person | Finding |
| --- | --- | --- |
| March 22, 2017, at the latest | extra, of the community | The [first known 3D view](https://web.archive.org/web/20170322190327/http://www.unfavorablesemicircle.com:80/wiki/DUAL), when the series was not complete. The [[composites|flat picture]] of the community's page is also by extra |
| Not dated | Risto, of the community | The bursts of noise are identical, a silence in steps follows each of them, and the handshake lacks the offset of the noise |
| June 2022 | The [[answers|answers]], likely from the creator | Parts of DUAL are scattered over GOLDEN and stand in its top right corner |
| December 23, 2026 | This project | The layers, the triangles, the order by boxes, the two tools of Blender, and the parts of DUAL in GOLDEN's video |
| December 24, 2026 | mnat | First publication of the size of 769 × 769, of the two tools of Blender, and of parts of DUAL in GOLDEN ([[investigation|found independently]]); the sentence in the quiet parts |
| December 25, 2026 | mnat | The sentence in the noise. Published on the same day: the exact pairs of triangles, and GOLDEN's lack of points from the place of the rectangle |

<span id="what-people-see-in-it"></span><span id="impressions-of-the-community"></span><span id="what-do-people-see-in-it"></span>

<details class="data" markdown="1"><summary>Impressions of the community, March 2017</summary>

These are impressions and not evidence. Most were written before all ten videos were out, from loose dots without light or shade. By March 28, 2017, extra had [placed the points of DUAL and POINT together](https://www.reddit.com/r/UnfavorableSemicircle/comments/61x7pk/its_time_to_dual_discord_correspondence_vii/).

| Who | Words |
| --- | --- |
| Heraclitus Akimbo, March 19, 2017 | "like a bunny from one angle." Only DUAL 0 was out |
| Another Discord user, the same day | "a sea horse kinda thing" |
| Heraclitus Akimbo, March 21, 2017 | "two separate 'lobes'," which would suit the name, since dual means twofold |
| Freezepond, March 24, 2017 | "a sort of hammer shape," set beside GOLDEN |

The community's page describes the shape as roughly half of a ball. Readers interested in [[astrology|astrology]] link the name to Gemini, the twins.

</details>

## Open questions <span id="what-is-unknown"></span>

- What the object represents, and what it was made from.
- Whether it is separate shapes, or one or two pictures turned into height with small parts added, and which way around it is meant to be seen.
- The object that was given to Remesh, if Remesh was used: whether it was open or closed, and what reached 9 levels further down. Also the step that turned the direction of the corners.
- The program that slowed the sentence, and the meaning of the sentence.

## Publication

DUAL 0 was posted the day after GOLDEN, and DUAL 9 five days before [[hull]]. The series has one of the more detailed [[video-scopes|video scopes]], graphs of the brightness of its flat picture. Copies are on YouTube: [0](https://youtu.be/cmcweRQdj1w), [1](https://youtu.be/WOjLgReg8AE), [2](https://youtu.be/BGEZIUfLHjI), [3](https://youtu.be/RIoyGm9SfNM), [4](https://youtu.be/YSOFv2vpX7s), [5](https://youtu.be/yRm1LNID5sc), [6](https://youtu.be/Jj9Vl8kiQOM), [7](https://youtu.be/D3-0zG1D1C8), [8](https://youtu.be/7wWVFFnTfYY), [9](https://youtu.be/LRdFLCk-_d0).

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **Width of the cube, December 25, 2026.** The page gave 254 levels. Three fits give 251 to 254.
- **Depth and walls, December 23, 2026.** The first tests used the stretched copy described [above](#procedure). They were done again on the raw colors. The layers stand; the straight walls first reported do not.
- **Triangles, December 23, 2026.** The page described the points as a plain list. They are the corners of triangles. It also said that DUAL, LOCUS and FEND were likely made with the same tool. Only LOCUS and FEND fit Remesh alone.
- **Pieces, December 24, 2026.** The page said that 15 of the 18 pieces start at one of four depths. Within 2 levels it is 14.
- **The loop, December 25, 2026.** Its length was given as 1.1936 seconds and later as 1.1905. Both are right: the sentence returns after 1.1905 seconds, and the audible noise after about 1.1936.
- **The sound, December 25, 2026.** The page said that no text was found in the sound, and took the machine noise for a recording.
- **The number of sentences, December 25, 2026.** The page said that the sentence comes 25 times, every 165.5 seconds. It comes 22 times, with eight shorter pieces. The 425 held letters equal 25 × 17 by chance.
- **The bursts, December 25, 2026.** Their length was given as 2 minutes 48 seconds, after the community's page. The noise lasts 2 minutes 12 seconds, and one round with the letters 2 minutes 45 seconds.
- **DUAL 9, December 25, 2026.** The page said that its recording stops 39 seconds earlier. Only silence is missing.
- **Triangles, December 25, 2026.** Raised from very likely to proven, after a count of exact pairs with two controls.
- **Depths, December 25, 2026.** Most points of layers 1 and 3 were said to lie at blue 16 and 59. Two programs give 15 and 58.
- **A turn within DUAL, December 25, 2026.** The page said that mnat's test had not been repeated. A test by this project agrees, but is weak.
- **The smaller boxes, December 25, 2026.** The error of 11.6% was said to belong to 64 boxes. It belongs to the 32 in the half of the cube that served as the test.
- **Counts, December 24, 2026.** The page said that red and green show much weaker peaks than blue. One peak in green is nearly as strong. The layers rest on the direction of the surface.

</details>
