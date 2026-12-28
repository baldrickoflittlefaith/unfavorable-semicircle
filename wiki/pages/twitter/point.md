---
title: POINT
names: ["point transcription#the-letters"]
family: One letter per clip
tags: [3D shape, speech, voice says letters or numbers, Blender, chosen at random, found by this project, first published by mnat, lost videos, short clips]
summary: "5,804 clips of 4.4 seconds, the last series on Twitter. Each has one spoken letter or digit and 44 colors. The colors of all clips together are the corners of one 3D model, very likely made in the program Blender. The end of the list is missing, very likely because the colors were cut to a square of 506 × 506. What the model represents is unknown."
date: 2017-01-29
until: 2017-02-13
count: "5,804"
held: "3,250"
group: twitter
state: partly solved
shows: "A thin, holed shell of 42,672 small faces, about half of a rough ball"
channel: "[[twitter|Twitter]]"
length: 4.4 seconds each
sources: [POINT, POINT_transcription]
evidence:
  - analysis/point-page/claims.tsv | every statement of this page, with its source and the value measured again
  - analysis/point-page/CHECKS.txt | the test of the 16 small faces without a place: marks, failures and result
  - analysis/point-page/sixteen_left.txt | its first part
  - analysis/point-page/letters_odds.txt | the counts of the letters, and the odds of LOVE and JALVIN
  - analysis/point-page/walk/point_shape.py | the program on this page: makes the model from the clips
  - analysis/point-page/walk/output.txt | what it printed
  - analysis/point-page/walk/models.py | makes the two views that can be turned, and measures the lost and unsent faces
  - analysis/point-page/walk/models.txt | its results
  - analysis/point-page/walk/open_sides.txt | the five gaps that the sent faces leave
  - analysis/point-page/walk/figures.py | draws the three clips in a row and the lost numbers
  - analysis/point-page/read_clips.py | reads the 44 colors of every saved clip and compares them with the community's picture
  - analysis/point-page/read_clips.txt | its results
  - analysis/point-page/surface.py | makes the 3D model and works out the main numbers of this page again
  - analysis/point-page/surface.txt | its results
  - analysis/point-page/draw.py | draws the flat pictures
  - analysis/point-source/CHECKS.txt | the test of the faces and of the object: limits set beforehand, changes and results
  - analysis/point-source/lead_faces.txt | a second program for the faces
  - transcripts/point.txt | the characters read from the clips, in order
  - transcripts/generated/point.txt | all 5,819 characters, calculated
  - analysis/nil-seed/label_check.txt | the calculated characters against the measured ones
  - transcripts/twitter/point-positions.csv | each saved clip, its place in the series, and both readings
  - analysis/tweets/point_match.py | how the clips were put in their places
  - analysis/twitter-pages/measure.txt | match scores and counts of the characters
---
POINT is a series of 5,804 known clips, posted on Twitter from January 29 to February 13, 2017. Each lasts 4.4 seconds. [[unknown-voice|A voice]] says one letter or digit, and the picture is a plain color that changes slightly up to ten times a second:

::video point@3600 | POINT 3600, the clip used as the example below. The other saved clips can also be selected here

A color is stored as three numbers, for red, green and blue, and three numbers can also give a [[3d-composites|position in space]]. Used in this way, the colors of all clips together are the corners of one 3D model, a thin shell with holes:

::cloud models/point-parts@-0.62,0.42,1.6 | The model obtained from the colors of all clips, smoothed, colored and shaded by this project. Faces sent in the clips are blue. Faces that lost colors with 15 missing clips are orange and were filled in from their neighbors. The end of the list, which was never seen, is red and was calculated from the gap that it leaves. Each button shows or hides one part | One side @-0.62,0.42,1.6 | The other side @2.5,0.3,1.6

The words of certainty have [[how-this-project-works#degrees-of-certainty|fixed meanings]].

<span id="certainty"></span><span id="how-sure-each-conclusion-is"></span>

| Statement | Certainty |
| --- | --- |
| Six colors draw [one small face](#from-colours-to-faces), and 16 small faces make a larger one | Proven. In 99.0% of all groups of six the third color equals the fourth and the first the sixth, and at any other start in 14.3% at most |
| The larger faces are in [the order of Remesh](#the-two-tools), a tool of the free 3D program Blender | Proven. Only 0.23% of the faces leave its order, and 12.2% that of the best alternative |
| The list was made [in Blender](#the-program) | Very likely |
| The [end of the list](#the-missing-end) is missing, at least 92 colors | Proven. The list stops inside a face, after 4 of its 96 colors |
| It was cut to a square of 506 × 506 colors. The complete list needs about 11 clips more | Very likely |
| The [letters and digits](#the-letters) were selected by a random number generator and hold no message | Proven. The generator gives all 5,804 characters, and shifted by one place only 157 |
| The account is [the creator's](#the-account) | Very likely |
| What [the model](#the-shape) represents | Unknown |

## From colors to faces <span id="from-colours-to-faces"></span>

One clip holds 44 colors, some of them equal to the one before. It has 132 frames, 30 a second, and the color changes only at every third frame, a rule that all 3,250 saved clips follow. The clips numbered below 2562 are not saved, but [their colors are known](#lost-clips) from a picture made by the community.

Red gives the distance across, green the height and blue the depth. The unit of length is the **level**, one step of a color number, which runs from 0 to 255.

A 3D model is stored as a list of **faces**, small flat pieces with three or more corners. Here six colors draw one small face. They give the corners 1, 2, 3, 3, 4 and 1, which are two triangles that together make one face with four corners:

::image analysis/point-page/clip.png | The steps from colors to faces in POINT 3600. At the top are its 44 colors, with a line under each group of six. In the middle are the first two groups, with their values of red, green and blue. At the bottom are their two faces, which share a side

In 99.0% of all groups of six the third color equals the fourth, and the first the sixth, within one level[@1]. If neighboring colors were merely similar, the share would be the same wherever the groups begin, but it is 14.3% at most if they begin one to five colors later. The clips are pieces of one long list: since 44 is not a multiple of six, a face often begins in one clip and ends in the next.

Sixteen small faces make a larger one. The next small face usually lies close by, but after every 16th there is a jump:

::image analysis/point-page/sixteen.png | One larger face, with its 16 small faces numbered as sent (left), and the median distance from the middle of one small face to that of the next, over the whole series (right). The jump is orange. No 3D view is offered, because the 16 small faces are read here as a flat patch

The jump is 11.8 levels, and the other steps are 1.8 to 4.2[@1]. If the list is divided into groups of 15 or 17 instead, no place in the group stands out, and the longest step is 2.5.

<details class="data" markdown="1"><summary>How the faces were checked further <span id="fold-the-clips-in-a-row-the-stray-dots-shared-sides-and-other-vid"></span></summary>

::image analysis/point-page/walk/join.png | POINT 3600 to 3602, with their 132 colors in the order sent

- **Dots.** Each frame has a few [[test-log-dots#which-videos-have-dots-and-were-they-there-to-make-files-differ|stray dots]] of other shades. The color used here is the average of the middle half of the second of each three frames, in which the dots hardly count.
- **Shared sides.** Faces 1 and 2, 3 and 4, and so on, of each 16 have exactly a side in common in 97.4 to 98.0% of the cases, against 0.6% at most for the pairs between them, such as 2 and 3.
- **Corners.** A corner of the surface is sent 4.1 times on average. In 97.5% of the corners sent more than once, the color is always exactly the same.
- **Other videos.** [[stem|STEM]], [[locus|LOCUS]] and [[cullet|CULLET]] list their faces [[3d-composites#groups-of-five-or-six-frames|in the same way]].

</details>

<span id="repeating-the-result"></span>

<details class="data" markdown="1"><summary>Repeating the result: the program that makes the model from the clips, and what it prints</summary>

The program `point_shape.py` needs Python with numpy, and ffmpeg ([[repeat#requirements|how to install them]]). It takes about three minutes.

1. The clips, 98 MB, are downloaded into an empty folder with `python3 get_files.py clips.tsv point`, where `point` is the name of the series. This download program and its list are on the page [[downloading|Downloading the videos]]. The download takes about four hours.
2. Two more files are saved: [the list](/wiki/file/transcripts/twitter/point-positions.csv) that gives the number of each clip, and [the community's picture](/wiki/file/checks/point/POINT_composite.full.png), which holds the colors of the [clips that are lost](#lost-clips).
3. `point_shape.py`, printed below, is saved and started with `python3 point_shape.py FOLDER point-positions.csv POINT_composite.full.png`, where `FOLDER` is the folder with the clips. The two files stand beside the program.
4. It writes `POINT.obj`, the list of 42,554 whole small faces, which Blender and other 3D programs open, and `POINT.pgm`, a shaded picture.

::data analysis/point-page/walk/point_shape.py | The program `point_shape.py`

It prints, among other lines:

```
clip and picture differ by one level at most in 99.0% of 143000 colours
groups of six from colour 0: 3rd = 4th and 1st = 6th in 99.0%
groups of six from colour 1: 3rd = 4th and 1st = 6th in 6.2%
groups of six from colour 2: 3rd = 4th and 1st = 6th in 14.3%
step to the next face: 11.8 after the 16th, 1.8 to 4.2 after the others
256036 colours are 2667 larger faces of 96 colours and 4 more
42554 faces with all their colours, 118 without
```

::image analysis/point-page/walk/program-picture.png | The picture `POINT.pgm`, which shows the faces as sent, from the first side of the model above. Each larger face has one shade | 3D: models/point-surface@-0.62,0.42,1.6

A missing number leaves 44 empty places in the list, and faces with an empty place are left out. Without the picture, only the clips from 2562 on are used. The numbers of the clips do not rest on the colors but were found by comparing the spoken letters, in the order of posting, with the community's transcript. For the model at the top of the page, [another program](/wiki/file/analysis/point-page/walk/models.py), which needs this project's files, removed the roughness and added the lost faces by the rules of the two tools described next.

</details>

## The two tools of Blender <span id="the-two-tools"></span>

The larger faces were divided by the later of the two tools, Subdivision Surface. It cuts each face into four and rounds the result, so that two applications give 16. Two traces show its use:

- The four small faces in a quarter of a larger one can be listed in 6,144 ways, counting which corner comes first. POINT has the order that Blender used for three test objects made by this project[@2].
- The rounding follows a fixed rule. From the 2,391 corners that the larger faces have in all, it gives back the small faces with an error of 0.6 to 0.8 levels in each color, about that of rounding to whole numbers.

The larger faces were made by Remesh, which builds a new surface for an object. It encloses the object in a cube, halves the cube in all three directions, then each part again, and so on. The new faces are listed part by part, first those in one eighth of the cube, then those in the next, and last those on the cuts. POINT has this order[@3]:

::cloud models/point-boxes@-0.62,0.42,1.6 | The larger faces, before they were divided and rounded. The eighths of the cube have colors 1 to 8, added by this project, in the order sent. The 256 faces on the first cuts, the last of the list, are white

The cube was halved five times, which gives 32 small boxes along each side. Every edge of a box has a place in Remesh's list. In [the test](/wiki/file/analysis/point-page/orders.py), a larger face **fits** if it can be put on an edge less than 0.75 of a box away, with the places rising from each face to the next. The position, tilt and size of the cube were fitted on half of the larger faces, and the percentages come from the other half. Remesh's order leaves out 0.23% of the faces, whereas the best alternative, which lists only the cuts in another order, leaves out 12.2%[@4]:

::image analysis/point-page/order.png | Test of the order of the faces. In the upper part each dot is one of the 2,650 larger faces of which all colors are known, and the right order climbs. This drawing takes the nearest place for each face, which is not always the right one near a cut and causes the scattered dots. The lower part shows the share that does not fit each order

<details class="data" markdown="1"><summary>How other orders and settings were excluded <span id="fold-the-other-orders-the-setting-sharp-and-the-tilt"></span></summary>

- **Other numbers of halvings.** Four, six or seven leave out 52.3%, 6.2% and 31.3%.
- **Eighths.** Eighths 1 and 5 hold only 4 and 9 faces.
- **Other orders.** The cube was fitted anew for each. The three cuts of a box can be listed in six sequences, of which Remesh uses one, and "Cuts in other order" is the best of the other five. In "Cuts not at the end" the faces on the cuts stand among the others, box by box, and "Row by row" has no boxes. "Shuffled" is POINT's own faces in random order.
- **Setting.** Of Remesh's three modes the one used was very likely "Sharp". One object was put through all three for comparison. In "Blocks" every corner is the middle of a box. In "Smooth" no corner lies outside its box, in "Sharp" 25% do, and in POINT 47%. In POINT they lie up to 1.67 boxes from the middle, where a wall is at 0.5, and an error of 0.1 of a box, about that of the calculation, cannot cause that. The difference between 25% and 47% was not examined.
- **Tilt.** The directions of Remesh's cube are 16, 42 and 40 degrees from the nearest of red, green and blue. The model was therefore turned after Remesh. LOCUS [[locus#the-grid-inside-the-piece|is tilted too]].
- **Two divisions.** Whether the second tool was used once with two divisions or twice with one cannot be told apart.
- **Tests.** The [[test-log-colours#which-object-did-blenders-remesh-turn-into-point|test log]] describes how the faces, the order and the object were tested.

</details>

### Certainty of the program <span id="the-program"></span>

The order is proven, but the use of Blender itself is only very likely. Another program with the code of Remesh, whose method is by Tao Ju, would give the same order, but it would also have to divide faces into 16 in Blender's order. No other program was tested. The version is not known. The tests were run in Blender 2.79b, which is later than POINT but sets both orders with the same code.

<details class="data" markdown="1"><summary>The code of the versions compared</summary>

Version 2.79b is [[breadth#version-evidence|dated March 23, 2018]], a year after POINT, 2.77a is of April 2016, and 2.78 of September 2016. Version 2.79b can stand for those of early 2017, because the code that sets the two orders did not change.

- **Remesh:** the file [is identical](/wiki/file/analysis/blender-versions/remesh_unsubdivide.txt) in 2.77a, 2.78c and 2.79b, and [2.78 has the same](/wiki/file/analysis/remesh-order/source.txt).
- **Subdivision Surface:** the function that lists the small faces [is the same](/wiki/file/analysis/blender-versions/subdivision.txt) from 2.76b to 2.79b.

The older versions were [[stem#the-version|read as source code]] and not run.

</details>

## Unsaved and missing clips <span id="lost-clips"></span><span id="the-lost-clips"></span>

::image analysis/point-page/walk/losses.png | State of the numbers 0 to 5829. The orange marks are drawn wider than one number

Of the numbers 0 to 2561 no clip is saved. Except for eight numbers, their colors are known from the community's flat picture, which has 44 pixels for each number. Where a clip is saved as well, 99.0% of 143,000 colors agree within one level[@1], and none differs by more than 3. The picture was therefore used for the whole series, that is for 5,804 numbers and 255,376 colors.

Of 15 numbers, these eight and seven later ones, nothing is known. They are absent from the picture, from the transcript that Tomas F of the community made in 2017, and from the saved clips. Whether they failed to go online, or were deleted, [[twitter#missing-numbers|is not known]].

The missing numbers held pieces of the list, because after each gap the larger faces begin where they should if every missing number took 44 colors with it[@5]. Although 118 small faces lost colors, most of their corners are known from neighboring faces. Of 41,505 corners, 33 were lost with these clips.

<details class="data" markdown="1"><summary>Which numbers are missing, and what was lost with them <span id="fold-the-15-numbers-the-test-for-the-lost-pieces-and-the-pauses-i"></span></summary>

- **Numbers:** 85, 149, 912, 913, 915, 1338, 1425, 1502, 3691, 3845, 3874, 3875, 3876, 4959 and 5349.
- **Pauses.** The names of the saved clips give the time of posting. Neighbors are usually 122 seconds apart. Across a gap of one number it is 243 to 371 seconds, and across the gap of three 489. The posting program thus took its turn for the missing numbers.
- **Lost pieces.** The larger faces were [sought again](/wiki/file/analysis/point-page/walk/gaps.txt) in each of the 12 longer stretches between the gaps, from the colors of that stretch alone. In all 12 they begin exactly where 44 lost colors for each missing number put them, whereas numbers that were merely skipped would have shifted them.
- **Small faces.** The 118 belong to 17 larger ones. All four corners of 33 of them are known from neighbors, and no corner of 7.

</details>

## The missing end

The list stops inside a face. A larger face takes 16 × 6 = 96 colors, and the numbers 0 to 5818 make 256,036 colors, which is 2,667 larger faces and 4 colors more[@1]. The last clip therefore ends after the corners 1, 2, 3 and 3 of a new small face, and at least 92 colors, or three clips, are missing. Two alternative explanations fail: a list that simply ended would end with a complete larger face, and a list cut to whole clips would lose 43 colors at most.

The end was very likely cut to a square. 256,036 is 506 × 506, the largest square that fits into the complete list of 256,512 colors calculated below, and a square picture of the colors would leave out exactly the 476 that are missing. mnat [published the 506 × 506](https://github.com/MaheshNat/unfavorable-semicircle) on December 25, 2026. Only [[test-log-files#were-this-projects-tests-against-mnats-findings-fair|two of the 831 clip counts]] from 5,000 to 5,830 make a square.

The complete list would have needed about 11 clips more. Remesh makes closed surfaces, but the 2,667 larger faces leave 20 sides open, the outlines of five separate gaps, each the size of one larger face. The complete list thus has 2,672 larger faces, or 256,512 colors. They need 5,830 clips, numbers 0 to 5829, the last not quite full[@10]. The five gaps have the last places in Remesh's list, after all faces that were sent. The number 11 is not certain, because a separate piece that was wholly unsent would leave no gap.

The first of the five is the face that the last clip begins. Its three corners in that clip were not used in the calculation, and they lie 0.7 to 2.0 levels from the calculated ones.

If the list was cut to a square, these clips never existed. The [last known tweet](https://twitter.com/unfavorablesemi/status/831074953835454464) is POINT 5818.

## The shape

The model is a thin, uneven shell with holes, around about half of a ball. Every wall has an inner and an outer side, and the holes go through the wall, as in a ring. The walls are on average 3.9 levels thick. A ball fitted to all colors has a radius of 89 levels, and 91% of the colors lie on one side of its center, where a full ball would have 50%. The model has 11 separate pieces, of which the largest has 2,570 of the 2,672 larger faces, and the others 6 to 22.

The object before Remesh must have been a shell of about this form, since Remesh follows the surface that it is given. What it was is unknown. None of 28,368 objects made by this project in Blender, and none of 4,183 free 3D models, matched it[@6], which excludes only what was tried.

The community's page calls the shape somewhat similar to that of the video [[dual|DUAL]]. [[test-log-colours#do-the-3d-models-of-point-and-dual-share-a-part|Measured on December 25, 2026]], the likeness is no greater than that of unrelated shapes: no piece of POINT with a radius of 50 levels returns in DUAL, turned, mirrored, resized or stretched[@7]. For whole copies mnat had [found none](https://github.com/MaheshNat/unfavorable-semicircle). Two halves of one object without a common piece would not have been noticed.

<span id="sixteen-small-faces-without-a-place"></span><span id="sixteen-small-faces"></span>Sixteen small faces, which this project's program first left out, are very likely an ordinary part of the model, one side of a separate closed box of six larger faces[@8]. [[test-log-colours#where-do-points-16-left-over-small-faces-belong|The test log]] describes how they were placed.

<details class="data" markdown="1"><summary>The box to which the 16 small faces belong, and the criteria that the test did not meet <span id="fold-how-the-comparison-was-made-and-which-criteria-it-did-not-me"></span><span id="fold-the-comparison-boxes-and-the-limits-that-this-test-did-not-m"></span><span id="fold-the-comparison-boxes-and-the-missed-limits-of-this-test"></span></summary>

The 16 are the 4,497th to 4,512th of the list, which make up the 282nd larger face, and were sent in clips 613 to 615.

::image analysis/point-page/box.png | The box of six larger faces, in its place beside the shell (left) and as a diagram of its six sides, not to scale (right) | 3D: models/point-box@-0.45,0.3,1.8

- **Position, size and color.** Red is 21 to 28, green 102 to 105 and blue 58 to 63, a dark green. The area is 15 square levels, where the median larger face has 58. The whole box measures 10 × 4 × 7 levels.
- **Connection with the box.** All 16 points on the outline have exactly the color of a point of the four neighboring sides, whereas an unrelated larger face shares 0.07 of 16 on average. This excludes a further object.
- **Difference from other groups.** The most similar other group differs by 2.0 levels on average, and is a neighbor in the same box, so the 16 faces are no repeat.
- **Lost clips.** They have no part in it, since no color is missing and the nearest missing number is 912.
- **Place in the list.** In the order of the list, 40 of the 44 points shared by two or three sides of the box have equal colors, or 90.9%. The six larger faces in the diagram can be put on the six sides in 720 ways. Two others describe the same box, turned about its diagonal, and the best of the remaining 717 reaches 43.2%.

The box is so flat and slanted that two opposite sides, the 281st and 282nd, are tilted past each other: each stands in its right place but faces toward the other's side. Because the program counted that as an error, it put the 281st in the place of the 282nd and left the 282nd out. The result is graded very likely and not proven, because some criteria set beforehand were not met.

The limits, the changes and the results are in [CHECKS.txt](/wiki/file/analysis/point-page/CHECKS.txt), the figures in [the first](/wiki/file/analysis/point-page/sixteen_left.txt) and [the second](/wiki/file/analysis/point-page/sixteen_box.txt) output, which count from 0.

- **Comparison.** Five other boxes of the model have 88.6 to 100% equal points in the order of the list, and 43.2 to 50.0% in the best other order.
- **First position.** Where the program had left a gap, the group lay 2.11 levels from the calculated corners; the limit was 1.44. With the 281st and 282nd in the order of the list it is 1.06, where the median of all others is 1.16, and [[test-log-colours#where-do-points-16-left-over-small-faces-belong|all larger faces sent]] then lie on the calculated surface in that order.
- **Exchange of the two opposite sides.** The six sides were also fitted alone, with only the box's eight corners free, which gave 1.06 levels in the order of the list. Exchanging the 281st and 282nd was to make this 1.5 times as large but gave 1.41, or 1.32 times. In one of the five comparison boxes the factor is 1.33, so the limit was too strict for boxes of this size.
- **Equal colors.** At least 90% were asked of every box, and two comparison boxes have 88.6%. The first version of this limit also overlooked that a box can be turned around. The version reported above was written after those figures were seen, with the same percentages.
- **Turning inside out.** This had been expected of the box, but its two sides stand in the right order, only 0.17 of one of Remesh's small boxes apart.

</details>

::evidence analysis/point-page/point-surface.obj | the 2,672 larger faces for any 3D program (106 KB), in the order of the list. Subdivision Surface at level 2 gives the small faces. The last five, which were not sent whole, are a separate group

<details class="data" markdown="1"><summary>How the shape was measured and compared <span id="fold-other-views-the-ball-fitted-to-each-part-of-the-series-the-s"></span></summary>

[The faces exactly as sent, and the larger faces by order of sending](/3d#models/point-surface@-0.62,0.42,1.7), and [the 255,376 colors as single points](/3d#clips/point@-0.62,0.42,1.6), are in the 3D viewer.

| Colors | Center (red, green, blue) | Radius | Middle 90% of the distances | On one side of the center |
| --- | --- | --- | --- | --- |
| All 255,376 | 122, 122, 65 | 89 | 65 to 112 | 91% |
| Numbers 0 to 2561 | 120, 127, 75 | 83 | 59 to 102 | 98% |
| Numbers 2562 to 5818 | 124, 117, 60 | 89 | 65 to 113 | 98% |

- **The fuller side** is the one with more blue.
- **The two parts** each lie almost wholly on one side of their own center, but not on the same side, so the whole has a lower share. They cover different sides, because Remesh lists one region after another.
- **Flat parts,** as a box or another object with plane sides would give, were not found.
- **Neighbors.** The middle step from one color to the next is 2.2 levels. Two colors picked at random are 99 apart.
- **Size.** The cube is 285 levels wide and a box 8.9, so the walls are 0.44 of a box thick. The shell takes up 25 × 26 × 18 boxes. With the usual setting of Remesh, a scale of 0.9, the longest side should be 28.8. Thin ends that fall between the corners of the boxes can shorten it: 5 to 36% of comparable objects made by this project also measure 26 or less. The setting is therefore neither shown nor excluded.
- **Small pieces.** Remesh has an option that removes disconnected pieces, on by default. The ten small pieces suggest that it was off.
- **The 28,368 objects** were made in the way in which the video [[breadth#the-steps-in-blender|BREADTH]] was made: cubes, balls and other simple shapes, whole, halved or with corners deleted at random, then thickened. Each was put through Remesh in Blender 2.79b ([[breadth#version-evidence|why this version serves]]) and compared with POINT in 48 positions (turned and mirrored). The score is the correlation between the boxes filled by the one and by the other. In the position in which the right object must agree, which is fixed by the order of the list, the best reaches 0.27. The criterion set beforehand was 0.90, and ten wrong objects reached up to 0.24 in a trial, so 0.27 is hardly more than chance.
- **The 4,183 free models** were compared [[test-log-colours#six-tests-of-shapes-and-pixel-orders-with-present-inputs|by overlap]], where 1 is identical. The best reaches 0.369. In a trial with known models, the right one came first and over 0.70 in 11 of 12 cases.

</details>

## The letters

The 36 sounds, A to Z and 0 to 9, are the same ones used since the first YouTube channel, cut from [[unknown-voice#why-we-say-it-is-one-recording|one recording]]. Tomas transcribed the whole series by matching the sound of each clip, and the 3,250 saved clips [[test-log-letters#nil-and-point-against-the-communitys-transcripts|all agree]] with his text.

::evidence transcripts/point.txt | the whole transcription, by Tomas, in which a dash is a missing number

::evidence transcripts/generated/point.txt | all 5,819 characters, calculated

The characters are proven to be numbers of a random number generator, so they hold no message. [[posting-machine#random-numbers|`Random`, the generator of Microsoft's .NET]], was started once, with the number 74861000, and selected each clip's sound from 36 files. It gives all 5,804 characters of the transcript, whereas only 157 agree when the row is moved by one place[@9]. The characters of the 15 missing numbers are calculated.

<details class="data" markdown="1"><summary>Six earlier attempts to read a text, all without success</summary>

| Attempt | Result | For comparison |
| --- | --- | --- |
| How often each character occurs | F most, 190 times, O least, 134 | 161 each on average. [[letters#every-sound-is-used-equally|45 of 100]] random series are at least as uneven |
| A character followed by itself | 157 times | About 161 by chance |
| Another series [[test-log-letters#one-series-as-the-key-to-another|as the key]]: the characters as numbers, added or subtracted. 1,819,956 positions, all long series together | The best score is 4.6 standard deviations, for BRILL and POINT | 5.6 was needed to exceed chance. A hidden message of 1,470 letters scored 7.7 |
| Characters as shades of a picture, in every row length | At most 4.2 standard deviations | 4.4 was needed to exceed chance |
| Shift of the alphabet, by ShadowMorphyn of the community | [LOVE and JALVIN](#love-and-jalvin), in unreadable text | An accident, as the letters come from a generator |
| Bifid cipher, suggested by a comparison tool | Nothing decoded | Not known |

</details>

The characters have no connection with the faces either, because the generator selects them without regard to the picture. Only one clip in three begins with a new small face.

<span id="love-and-jalvin"></span>

<details class="data" markdown="1"><summary>Which messages were sought in the letters <span id="fold-love-and-jalvin-the-bifid-cipher-and-tomas-s-count"></span></summary>

### JALVIN and LOVE

ShadowMorphyn left out the digits and moved every letter 22 places back along the alphabet, which is the same as 4 forward and is written as +22 by the tool in the picture. Two familiar names appeared: LOVE, from clips 197 to 202, and JALVIN, from clips 334 to 343. Both [[love]] and [[jalvinsach]] are videos of Unfavorable Semicircle. This project reproduced the find from the transcript. The clips themselves are lost.

::image POINT_cipher_output.png | The words LOVE and JALVIN under the shift that the tool calls +22. FLYFM, marked above them under the shift +23, is not a known name

The picture shows 250 letters for each shift. For names fixed beforehand, 250 random letters would show LOVE at one of the 25 shifts with a chance of 1.4%, JALVIN with 1 in 50,000, and both at the same shift with 1 in 93 million ([calculation](/wiki/file/analysis/point-page/letters_odds.txt)). The names were not fixed beforehand, however. Other titles and words would have counted too, and other texts and methods had been tried. If any of 1,000 words of four letters and any of 100 titles of six letters had counted, for example, the last figure would be 1 in 930. How many would have counted is not known, so the odds of the find itself cannot be stated. The two names are nevertheless an accident, because [the generator](#the-letters) selected the letters.

A comparison tool also rated the text, like that of [[nil]], as close to a [Bifid cipher](https://en.wikipedia.org/wiki/Bifid_cipher), which mixes the positions of letters in a square, here of 6 by 6.

::image POINT_transcription_frequency.png | Frequency of each character in the transcription, by Tomas

The unevenness of all 36 counts (chi-squared, a standard measure) is 35.3, where random picks give about 35. In the 3,250 saved clips it is 20.0. There R is the commonest (103) and O the rarest (77).

</details>

## The account and the posting <span id="the-account"></span><span id="posting"></span>

The Twitter account very likely belonged to the creator, as [[twitter#authenticity-of-the-first-account|two facts]] indicate:

- The [[google-plus|Google+ page]] of the first YouTube channel listed real accounts in March 2019 and gave this one as valid "until 9/15/17", which includes the time of POINT.
- In June and July 2016 the account posted most of the series [[depth#one-unpublished-source|DEPTH]]. Its pixels are the top 172 rows of a picture that Unfavorable Semicircle's second YouTube channel published three months later, [[harvest|HARVEST]]. No earlier publication is known.

The list could also be by somebody who had taken over the first channel. The voice and the use of Blender do not decide the matter, because both were open to an imitator. Nothing points to a change of owner after DEPTH, but it is not excluded.

The first clip came on January 29, 2017, at 16:15:23 UTC and the last on February 13 at 09:38:04, while the series [[moth|MOTH]] was being posted on YouTube.

## Open points <span id="not-explained"></span>

- What the shell represents.
- Whether the list was cut to a square of 506 × 506 colors, which is very likely but not proven.
- The purpose of the letters and digits.

## Links <span id="community-work"></span>

mnat, [[investigation#mnat|a member of the community who works independently of this project]], [published](https://github.com/MaheshNat/unfavorable-semicircle) on December 25, 2026, that POINT is a list of four-cornered faces, subdivided twice in Blender's order, from 2,667 larger faces in the order of Remesh ([details](https://github.com/MaheshNat/unfavorable-semicircle/blob/main/findings/findings.jsonl)). This agrees with the result on this page, which was reached separately.

Tomas F's site showed the colors in 3D by February 8, 2017. [A 3D viewer](https://lorpus.github.io/sketches/ufsc3d/) made for it by extra, a member of the community, no longer opens. The [[video-scopes|video scopes]], graphs of the colors over time, were noted too.

- [Partial archive, 3,250 clips](https://mega.nz/#!NnhkyJQK!G4PQ_6eqHrrjxxlOQ7ifdnXnQMvFCru3E65gsZIHqcA)
- Original transcription on [Tomas's site](http://tomasf.se/projects/semi/POINT_transcription.txt)

<details class="data" markdown="1"><summary>The flat picture and its ten bursts</summary>

As a flat picture the series shows only soft bands, because a list of faces has no row length.

POINT came in ten bursts of 29 to 1,488 tweets, with pauses of two to 27 hours. Most bursts had about one clip every two minutes, and the third one a minute. Tomas [listed the periods](http://tomasf.se/projects/semi/POINT_periods.txt).

::image POINT_composite_annotated.png | The flat picture, by the community, with marks for the ten bursts

</details>

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **One color a clip.** The clips were read as one color each, 5,804 in all. They hold 44 each, 255,376 in all.
- **Depth 6 and a complete list.** From one color a clip, Remesh seemed to have made 5,804 faces with six halvings, and [[test-log-colours#is-point-a-list-of-faces-from-blenders-remesh|the list seemed complete]]. There are five halvings and two subdivisions, and the end is missing.
- **Steps of 5 levels.** This was the middle distance between the middle colors of neighboring clips. The step between neighboring colors is 2.2.
- **The comparison with 21,486 lists** of simple Blender shapes, of which the best explained [[test-log-colours#are-breadths-and-points-colours-lists-of-faces-from-blender|30.7% of the positions]], also used one color a clip. At that spacing even the right list could not have matched, so the result excludes none of those shapes.
- **The best other order** was given as 12.6%, measured in the position fitted for Remesh. With its own fit, the best of five leaves out 12.2%.
- **The unevenness of the characters** was given as 20.0 for the series, which is the figure of the 3,250 saved clips. All 5,804 give 35.3.
- **The ball** was measured on the middle color of each clip. With all colors the center, radius and share hardly change.
- **Corners lost with the 15 numbers** were given as 42. Nine of them belonged to the 16 small faces that had been left out, so 33 is right.

</details>
