---
title: BREADTH
family: 3D shapes
tags: [3D shape, silent, Blender, found by the community]
summary: "Two silent videos of seven hours each, in plain colors. Used as positions in space, the colors draw a ball inside two hollow balls, a 3D model made in the program Blender in nine steps that can be repeated. In the first sixth of the list the hues were replaced by those of a second picture, which adds three flat discs to the shape."
date: 2016-12-05
until: 2016-12-06
count: "2"
held: "all"
group: second
state: partly solved
shows: "A 3D shape, a ball inside two hollow ones, to which replaced hues at the start add three flat discs"
channel: "[[second-channel|Second channel]]"
length: "7:18:05 each"
sources: [BREADTH, 3D_Composite]
evidence:
  - analysis/fresh-reader/breadth_by_hand.txt | the balls, the rings and the second picture, repeated from the words of this page (program beside it)
  - analysis/breadth-page/v3/claims.tsv | every statement of this page and how it was checked
  - analysis/breadth-page/v3/CHECKS.txt | the marks for the test of the replaced hues, and the results
  - analysis/breadth-hidden/CHECKS.txt | the second picture: marks, changes and results
  - analysis/breadth-page/walk/breadth_shape.py | the first program on this page: the shape, the length of the rows and the second picture
  - analysis/breadth-page/walk/output.txt | what it printed
  - analysis/breadth-page/walk/compare.txt | its second picture against the fuller reading
  - analysis/breadth-page/walk/figures.py | draws a face, the test of the seeds, the change of hue and the second picture
  - analysis/breadth-page/walk/model.py | makes the opened shape for the 3D viewer
  - analysis/breadth-page/walk/copies.txt | equal frames by their place among 90, measured again
  - analysis/breadth-page/run.sh | runs the script for Blender and draws its nine steps
  - analysis/breadth-page/blender-2.79b.txt | what the script printed in Blender 2.79b
  - analysis/breadth-page/blender-4.2.23.txt | the same in 4.2.23, which gives another model
  - analysis/breadth-page/check.txt | what the check printed for BREADTH 1
  - analysis/breadth-page/check-breadth-0.txt | the same for BREADTH 0
  - analysis/breadth-page/check-seed-3.txt | the same with seed 3 in the first selection
  - analysis/breadth-mixed/CHECKS.txt | the marks for the replaced hues, the changes and the results
  - analysis/breadth-mixed/lag.txt | the repeat after 1,376 corners
  - analysis/breadth-hidden/lead_first_look.py | lays the hues out in rows
  - analysis/breadth-steps/compare.txt | the list of Blender against the edges of the videos
  - analysis/breadth-steps/boxes.txt | the test of the removed regions
  - analysis/breadth-steps/path2.txt | the cubes of three groups of versions
  - analysis/breadth-steps/CHECKS.txt | the marks for the steps, the changes and the results
  - analysis/breadth-steps/real_chain.py | the steps, as a script for Blender 2.79b
  - analysis/breadth-steps/lead_seeds.txt | the test with other seeds
  - analysis/breadth-model/lead_votes.txt | the second method: directions counted after all steps are undone
  - analysis/breadth-model/cube.txt | the inner edges against the numbering of nine shapes
  - analysis/breadth-model/odds.txt | the same, charged for the number of candidates
  - analysis/breadth-point/lead_turn.py | the check that does not assume a turn
  - analysis/breadth-point/lead_turn.txt | its results
  - analysis/breadth-point/screw.txt | what Blender's Screw modifier lists
  - analysis/breadth-point/mixed.txt | the mixed part at the start
  - analysis/ramps/breadth_rings.py | follows the points around the rings
  - analysis/shapes-pages/breadth_shells.py | measures the balls and the length of a ring
  - analysis/shapes-pages/breadth_shells.txt | its results
  - analysis/shapes-pages/measure.txt | sizes, repeated frames and distances
  - analysis/turned-shapes/breadth_groups.py | puts each frame back at its place in a group of five
  - analysis/turned-shapes/breadth_groups.txt | its results for both videos
  - analysis/slim-order/breadth_six.py | tests the reading with groups of six
  - analysis/slim-order/breadth_six.txt | its results
  - analysis/turned-shapes/inside_compare.txt | the discs of BREADTH and STEM, measured
  - analysis/turnable/models.py | makes the views that can be turned
---
BREADTH is two silent videos of just over seven hours each, posted in December 2016. Each frame is close to one plain color. A color is stored as three numbers, for red, green and blue, and three numbers can also give a [[3d-composites|position in space]]. Used in this way, the frames draw a dense ball inside two hollow balls, with three flat discs that cross in the middle.

::cloud models/breadth-open@-0.62,0.42,1.5 | The three balls, with one quarter left out to show the inside, and the three flat discs in white. "Quarter left out" closes the balls, and "Discs" hides or shows the discs. The colors and the shading were added by this project | Opened @-0.62,0.42,1.5 | From above @-0.62,1.2,1.5 | Discs edge-on @-0.785,0.615,1.5

The balls are a model made in the 3D program Blender. The discs are not part of the model and arose when the hues of a second, flat picture were laid over the first sixth of the finished list of colors. In the table, the words of certainty have [[how-this-project-works#degrees-of-certainty|fixed meanings]].

<span id="certainty"></span>

| Statement | Certainty |
| --- | --- |
| The colors are [the corners of the faces of a 3D model](#from-colours-to-rings), in rings of 16 faces | Proven. A turn in 16 steps accounts for 99.2% of the positions, and turns in 15 or 17 steps for 73.8% at most[@5] |
| The model was made in [Blender, in nine steps](#the-steps-in-blender) that begin with a cube | Proven, except for [one corner and the exact sides of the deleted regions](#what-is-not-explained)[@1][@2] |
| The version of Blender was [2.77a](#the-version) | Likely |
| The list was laid out as [a flat picture](#as-a-flat-picture) of 1,376 × 1,299 pixels | Very likely[@12] |
| In its first 213 rows the hues are those of [a second picture](#a-second-picture-in-the-hues), 1,024 pixels wide | Proven. The hue is the same one row further on in 45 to 46% of cases, against 22% at other widths[@7] |
| The second picture is 128 pixels high | Very likely[@8] |
| It had been [sharpened several times](#sharpening) | Likely[@11] |
| The replaced hues [cause the three discs](#the-mixed-first-part) | Proven. Only the hue was replaced: the largest and smallest number of a color are the calculated ones in 99.9% of the frames[@6] |
| What the model and the second picture represent, and whether the discs were intended | Unknown |

## The videos

::video series/breadth-0

Each video has 788,571 frames of 50 × 50 pixels, at 30 a second. Together they hold one list of colors, which runs on from the first video to the second. Because a few small dots in each frame are [[3d-composites|not part of the shape]], the average color of the frame is used here.

## The flat picture <span id="as-a-flat-picture"></span>

The videos leave out 12 of every 102 **entries**, as the items of the list are called here, [at even intervals](#from-colours-to-rings). With these counted, the list has 1,787,424 entries, which is exactly 1,376 × 1,299[@12]. Laid out in rows of 1,376, it gives this picture:

::image analysis/breadth-flat/breadth-flat-stretched.png | The whole list as a flat picture, one pixel for each entry, with the contrast raised 2.6 times by this project. An entry that no frame shows copies the one before it. The greenish band at the top, 213 rows high, has the replaced hues. The bright lines in the middle are corners of the two hollow balls. The picture is also available [in its true colors](/wiki/file/analysis/breadth-flat/breadth-flat.png)

The list was very likely laid out in this way before the video was made. The width is known from the second picture described below, which lies in rows of 1,376, and the whole list would fill complete rows of this width by chance only once in 43 times[@15]. Below the band no scene is visible.

### The second picture <span id="a-second-picture-in-the-hues"></span>

**Hue** is the place of a color on the circle from red through yellow, green, cyan, blue and magenta back to red. In the band, the hue [does not fit the model](#the-mixed-first-part) but does fit a picture, because the same hue often returns 1,376 entries later, so that patches of similar hue continue from one row to the next.

::image analysis/breadth-page/walk/rows.png | The replaced hues in rows, smoothed by this project. With 1,376 entries in a row (top) patches continue from row to row. In the control, with 1,300 in a row (bottom), only stripes and noise are left

Of all widths from 100 to 4,000, 1,376 agrees best from row to row, in the even and in the odd rows alike. The hue is the same there in 45 to 46% of the cases, against 22% at a typical width[@7]. A second program, which does not use the calculated model, finds the same width[@3].

The picture had been enlarged before it was laid on the list, since many of its columns and rows are repeated. The places of the repeats fit a picture of 1,024 columns that was enlarged to 1,370 and then to 1,376, and of 128 rows enlarged to 214[@8], the first of which lies before the list begins. Columns that should be repeats agree in 95.5% of the cases and others in 45.6%, whereas for the rows the figures are 89.0% and 8.5%[@8]. The height is therefore graded very likely and not proven, because 93% had been set beforehand as the criterion. When the repeats are put together, the following picture is left:

::image analysis/breadth-page/walk/hidden.png | The hues of the second picture as read from BREADTH, in two halves and stretched to double height. The six colors stand for hues only, because the brightness and the strength of the colors are lost

The hue of 81.8% of the pixels can be read, those left unchanged included[@9]. Two separate readings of one pixel agree in 90.2% of the cases, where chance gives about 19%[@9]. The subject of the picture is unknown, and it matches [[test-log-colours#is-breadths-hidden-picture-among-the-pictures-held|none of 5,093 candidates]][@10]. No second case is known: a layer of this kind was [[test-log-colours#is-a-second-picture-hidden-in-the-hues-of-other-lists-as-in-breadth|not found in nine other series]] of points, among them DUAL and LOCUS, while [[stem|STEM]] and [[slim|SLIM]] could not be judged.

<details class="data" markdown="1"><summary>How each pixel is read, the search among 5,093 candidates, a single enlargement as the alternative explanation, and further tests</summary>

- **Rows of the whole list.** The count of 1,299 complete rows begins with the first whole ring, not with the first frame, and assumes that no whole ring is missing between the two videos.
- **View in the composite maker.** The composite maker and the player open BREADTH at 1,214.118 frames to a row, because the video holds only 90 of every 102 entries. The gaps differ from row to row, so the picture is less sharp there than in the drawing of the whole list.
- **Places of the pixels.** Rows and columns are counted from 0, and each result is rounded down. Entry *e* of the list stands in column *c* = *e* mod 1,376 and row *r* = *e* / 1,376. It shows column (*m* + ½) × 1,024 / 1,370 of the second picture, where *m* = (*c* + ½) × 1,370 / 1,376, and row (*r* + 1½) × 128 / 214.
- **Reading a hue.** Only a frame with a clear color gives a hue. In [the short program](#procedure) its largest and smallest number must differ by more than 20, and the third number must be nearer to one of them than 15% of this difference. One number is then high (red, green, blue) or two are (yellow, cyan, magenta), which makes six hues.
- **A second reading.** A program written from this page, with slightly different limits, gives a hue for 53.0% of the pixels. Columns that should be repeats agree in 97.4% of the cases there, and rows in 90.7%.
- **Candidates.** The best of the 5,093 scored 0.093, while BREADTH's own hues at wrong places reach 0.089 and known pictures 0.14 to 0.85. The comparison assumes the [sharpening](#sharpening) and could miss a picture that was blurred, blended or retouched before it.
- **One enlargement instead of two.** The best single step is from 1,030 columns to 1,376. Its repeats agree in 84.3% of the cases, against 95.5% for the two steps. mnat published a size of about 1,030 × 126.
- **mnat's search** among 4,115 pictures was inconclusive by mnat's own controls, in which 72 of 108 known strips were found.
- **Blocks.** No trace of the blocks of JPEG or of a video was found in the picture.

The test log has entries on [[test-log-colours#what-picture-is-hidden-in-the-hues-at-the-start-of-breadth|the recovery of the picture]] and [[test-log-colours#was-the-list-of-breadth-a-flat-picture|the flat layout]].

</details>

### Sharpening <span id="sharpening-and-what-can-be-recovered"></span>

In the second picture, green and blue change from pixel to pixel in stripes one pixel wide. A sharpening filter, which raises the contrast between neighboring pixels, produces such stripes when it is applied many times. This project sharpened 48 test pictures with little red, because red is rare in BREADTH. After six passes of a filter of 3 × 3 pixels, three of them agree with BREADTH in all five properties set beforehand, whereas none of 44 other processes gives a fit[@11]. Sharpening is graded only as likely, because most sharpened pictures do not fit either and other filters may have the same effect. If the picture was sharpened in this way, its smooth part is lost, and only areas of red can be recovered.

<details class="data" markdown="1"><summary>What can be recovered: the areas of red. Controls with the same pixels in random order and with a test picture</summary>

Because the filter leaves an even area as it is, places where red was evenly 0 can be told from those where it was about 1 of 255:

::image analysis/breadth-page/walk/red.png | The red of the second picture before the sharpening, as far as it can be inferred: 0 in 19.2% of the picture and about 1 of 255 in 18.3%. In sharpened test pictures made by this project, 98% of the places labeled in this way were right

::image analysis/breadth-hidden/breadth-hidden.png | Hues read from the second picture, and their distribution. From top to bottom are shown the hue read for each of the 1,024 × 128 pixels, a detail of it, the share of pixels with red, the share of unchanged pixels, and a control, which is the red share after the pixels were put in random order. The three lower panels are smoothed
::image analysis/breadth-dither/breadth-red-levels.png | Calculation of the red before the sharpening, with its controls. The first panel shows areas of the second picture where red was 0 (blue) or even at about 1 of 255 (orange), and gray areas are not known. The second shows the same calculation with BREADTH's pixels in random order. The third shows a test picture made by this project, before sharpening, and the fourth the same test picture after six passes of sharpening and the loss of BREADTH's unread pixels

The test log describes [[test-log-colours#which-process-made-the-pattern-of-hues-in-breadths-hidden-picture|how the pattern was tested]], with the results for other numbers of passes.

</details>

## The 3D shape <span id="the-shape"></span>

Red is used as the position to the side (X), green as the position in depth (Y), and blue as the height (Z). The unit of length is the **level**, one step of a color number, which runs from 0 to 255. The middle of the shape is at red 110, green 107, blue 109.

::image analysis/breadth-page/walk/slice.png | A slice through the middle, 9 levels thick, seen along green. The inner ball is filled and the other two are hollow. The straight and slanted spokes are the discs. The 3D viewer shows [the same slice](/3d#series/breadth-1@0,-1.57,1.8@slice=green,107,9)

Of all frames, 91% lie in the inner ball, within 30 levels of the middle. The two hollow balls are thin shells at about 50 and 87 levels, with about 4% of the frames each[@14]. The discs reach about 125 levels. The 3D viewer shows [every frame in its own color](/3d#all/breadth@-0.62,0.42,1.8).

<details class="data" markdown="1"><summary>How the parts of the model were measured <span id="fold-measurements-density-of-the-balls-thickness-shape-of-the-dis"></span></summary>

| Part | Where it lies | Share of all frames |
| --- | --- | --- |
| Inner ball | Within about 22 levels of the middle | 91% within 30 levels |
| Middle ball | A thin shell, 46 to 53 levels from the middle | 4% at 40 to 60 levels |
| Outer ball | A thin shell, 84 to 90 levels from the middle | 4% at 78 to 95 levels |
| Three discs | From the inner ball to about 125 levels | 0.4% beyond the outer ball |

- **View in the 3D viewer.** The general [3D viewer](/3d#series/breadth-0) draws green as the height and blue as the nearness, so BREADTH lies on its side there.
- **Inner ball.** It is filled, and densest at about 10 and 17 levels.
- **Outer balls.** Both are hollow. Away from the planes of the discs there are about 0.28 points in each cubic level at 49 levels and 0.12 at 87, but only about 0.0002 at 74. [A second slice](/3d#series/breadth-0@-0.62,0.42,1.8@slice=0.5,0.5,0.7071,128,8), at another angle, can be turned.
- **Thickness.** Nine tenths of the points of the shells lie within the limits in the table, which include any error added by the video.
- **Flatness of the discs.** Of the different points between 92 and 140 levels from the center, 85% are within four levels of a plane where two of the three colors are equal. The angles between the discs, measured from the points, are 60.1, 59.6 and 60.3 degrees. The three planes of equal colors always meet at 60 degrees, on the line from black to white.
- **Outline of the discs.** They are not round, and reach 119 to 127 levels along one direction, whereas no points were found beyond 78 levels at right angles to it.

::cloud models/breadth-parts@-0.62,0.42,1.5 | The three balls whole, and each disc as a separate part. A point outside the inner ball is counted with a disc if it lies within 2 levels of the plane of that disc. The colors were added and the balls thinned. The last button adds the first 3,000 frames of BREADTH 0, about 35 rings | Discs edge-on @-0.785,0.615,1.5

</details>

## From colors to rings <span id="how-it-was-made"></span><span id="how-it-is-drawn"></span><span id="from-colours-to-rings"></span>

A 3D model consists of **corners**, which are points in space, **edges**, which are straight lines between two corners, and **faces**, which are flat pieces between edges. BREADTH sends the faces one after another, and each entry of the list is one corner of a face[@4]. Six entries give one face, because a face with four corners is written as two triangles: corners 1, 2, 3, and then 3, 4, 1.

::image analysis/breadth-page/walk/face.png | Six frames of BREADTH 1, from 1:01:53.2, a fifth of a second, and the face that they draw. The colors are those of the video. This face was chosen because its repeated corners agree exactly, whereas in others the video has moved them a little. A square of the grid is 5 levels wide, and the green number is left out

Because corner 3 is listed twice in a row, two successive frames should be equal there. Such pairs stand at 15 fixed places in every 90 frames, from which the entries left out are also known.

Sixteen faces give one ring. Faces that follow each other have an edge in common, up to the sixteenth, which joins the first. Each ring, of 96 entries, is one short edge turned about an upright axis in 16 steps of 22.5 degrees:

::image analysis/breadth-page/ring.png | A ring as calculated and as sent. On the left an edge recovered from BREADTH 1 (orange) is turned about the dashed axis by calculation. On the right are 16 faces of BREADTH 1 as sent, from face 1,641 on, the first in orange. Corners left out by the video come from the neighboring face | 3D: models/breadth-ring@0.5,0.45,1.8

The axis was fitted on 60,000 frames of BREADTH 1 and tested on the part of BREADTH 0 after the replaced hues. The turn accounts for 99.2% of the spread of the positions there[@5]. Of the alternatives, rings of 15 faces account for 73.8%, rings of 17 for 71.0%, an axis along red or green for 25.1% at most, and faces in random order for 35.0%[@5].

Turned back, each ring gives the one edge from which it was made. The list has 18,619 rings, of which one is cut by the join of the two videos[@15]. The other 18,618 edges are the evidence for all earlier steps, and the 15,565 of them that lie after the replaced hues are called the **clean edges**.

<details class="data" markdown="1"><summary>How the rings were tested <span id="fold-the-places-of-the-equal-frames-the-shared-edges-and-a-check"></span></summary>

- **Equal frames.** In every 90 frames there are 15 places where a frame equals the one before it, in 65% of cases in BREADTH 0 and 75% in BREADTH 1, against 8% at the other places. The rest differ by small errors of the video. The shares depend on how a frame is reduced to one color, and with ffmpeg's averaging, which [the program below](#procedure) uses, they are 56 and 66%, against 7%.
- **The places,** counted from 0, are 4, 10, 15, 20, 31, 33, 36, 47, 52, 57, 68, 73, 84, 86 and 89. If *n* is the number of a frame in its video, (102 *n* + 414) / 90, rounded down, is the place that it holds in a count of entries. This rule gives these 15 places and no others. An equal pair is a corner that is listed twice in a row, or that becomes so when the entry between is left out.
- **From this count to the list.** The list begins with the first ring, at 6 in the count of BREADTH 0. The entry of the list, counted from 0, is therefore the count less 6 in BREADTH 0, and the count plus 893,706 in BREADTH 1. If the 6 are not subtracted, the columns of [the second picture](#a-second-picture-in-the-hues) do not fit.
- **Shared edges.** In BREADTH 1, 8,687 pairs of neighboring faces could be tested clearly. In 8,484 of them the two faces run along the common edge in opposite directions, as in a closed surface.
- **No turn assumed.** A second program looked for any rule of 12 numbers that takes a corner of BREADTH 1 to the same corner one face later. The rule learned on the first half of the video brings 95% of the second half within 8 levels, where 82% are without any rule. It is a turn of 22.45 degrees about red 111.5 and green 107.0, and [[test-log-colours#are-breadths-and-points-colours-lists-of-faces-from-blender|for two to four faces]] a multiple of it.

</details>

## The steps in Blender <span id="the-model-before-the-turn"></span>

The nine steps below, carried out in the free 3D program Blender, give BREADTH's list of edges[@1]. One unit of Blender is 20.99 levels, and Select Random is used at 50%, its usual setting.

::image analysis/breadth-page/steps.png | The nine steps, from a run of the [script below](#the-nine-steps) in Blender 2.79b. Steps 1 and 2 are enlarged 4.5 times, and steps 5 to 8 are seen from above. The first layer is orange, the second blue, and three of the regions deleted in step 8 are outlined in white. Step 9 has the colors of the video, lightened. At most 50,000 corners are drawn for a step

| Step | Tool and setting | Corners | Edges |
| --- | --- | --- | --- |
| 1. A cube is rounded | Add Cube, side 2. Subdivision Surface, three times | 386 | 768 |
| 2. About half of the corners are deleted | Select Random, seed 1: 208 corners. [One more](#what-is-not-explained), number 113 | 177 | 168 |
| 3. Each corner is given a partner, which makes a second layer | Solidify, thickness 5, clamp 0.1689 | 354 | 405 |
| 4. A full turn about Z | Screw, 16 steps | 5,664 | 12,144 |
| 5. A full turn about Y | Screw, 16 steps, axis Y | 90,624 | 284,928 |
| 6. Half of the corners are deleted | Select Random, seed 2 | 45,084 | 70,553 |
| 7. Half of the corners left are moved toward the middle | Select Random, seed 4. Scale 0.5657 | 45,084 | 70,553 |
| 8. Rectangular regions are deleted, as seen from above | [Three, and perhaps a fourth](#the-nine-steps) | 17,365 | 18,675 |
| 9. A full turn about Z, which makes a ring of 16 faces from each edge | Screw, 16 steps | 277,840 | 576,640 |

The three balls result from these steps. The rounded cube has a radius of 18 levels and makes the inner ball. Solidify puts the partner of each corner on the opposite side, but its clamp limits the distance by the length of the shortest edge at the corner. Of the 177 corners, 17 have lost all their edges in step 2, so that nothing limits their partners, which land at 87 levels and make the outer ball. Step 7 moves half of these inward to 50, which makes the middle ball.

<details class="data" markdown="1"><summary>The steps to turn, and the five distances</summary>

::cloud models/breadth-nine-steps@-0.62,0.42,7 | Each button shows or hides one step, and all are drawn at the same scale. At the start, step 1 (gray) lies behind step 2 (orange). From step 4 on the other views are clearer from further away. Steps 5 to 8 show 7,000 corners each and step 9 shows 10,000, chosen at random | Near @-0.62,0.42,7 | Whole @-0.62,0.42,1.7 | From above @0,0,1.7

Within the inner ball there are three distances, so the shape has five: 3.5, 10.5, 18.0, 49.5 and 86.8 levels. Partners of corners that kept an edge lie at 2 to 6 levels, typically 3.5. Step 7 turns 18 into 10.5 and 86.8 into 49.5.

</details>

## Evidence for the steps <span id="how-each-step-was-found"></span><span id="the-proof-of-the-steps"></span>

The last turn was found first. When it is undone, the list of edges remains, in which each earlier step has left a trace:

| Step | Trace in the videos | Alternative explanation or control |
| --- | --- | --- |
| 1. Cube | The directions of 17 outer corners, with the turns taken off, lie 0.09 degrees from corners of the rounded cube (middle value) | Random directions lie 4.17 degrees away |
| 2. Deletion | [Seed 1](#the-random-selections) is right for 385 of 386 corners, the first 113 of them in a row | Chance gives about 35 in a row at best |
| 3. Solidify | The 17 corners without an edge are exactly the 17 with a partner in the outer ball | By chance, two groups of 17 among 177 agree once in about 10<sup>23</sup> |
| 4 and 5. Turns | With the turns undone in 16 steps each, 631 ends of edges fall on one direction | 19 are expected without structure. With 15, 17 or 18 steps the highest number is 94 to 152 |
| 6. Deletion | Corners were deleted, not edges: wherever both corners of an outer edge are known from other edges, the edge is there, in 624 of 624 cases | If edges had been deleted singly, about 20% would be there |
| 7. Move | The moved corners agree with [seed 4](#the-random-selections) by 88 standard errors, the spread that chance gives | Other seeds, of 60 tried: under 4.5 |
| 8. Regions | Rectangles fitted on half of the steps about Y were tested on the other half: 96.2% of 1,428 missing corners lie inside, 99.6% of 5,803 present ones outside | The same rectangles mirrored, or seen along another axis, hold 51 to 71% of the missing ones |
| 9. Last turn | 16 steps account for 99.2% of the spread of the positions[@5] | [Other numbers of steps](#from-colours-to-rings): 73.8% at most |

Besides the scale, 11 numbers were fitted to the videos: the clamp, the size of the move in step 7 and nine sides of three regions. Two sides of the uncertain fourth region were set as well. About 1,900 calculated lists were fitted on the first half of the clean edges. In the second half, 7,774 of 7,783 edges are then in the calculated order[@2].

<details class="data" markdown="1"><summary>Which regions were deleted <span id="fold-a-picture-of-the-deleted-regions-and-where-the-tests-are-des"></span></summary>

::image analysis/breadth-page/regions.png | The turned corners seen along the blue axis, with the inner 20 levels on the left and all on the right. Corners present in BREADTH after the replaced hues are blue. Corners kept by the random selections but absent from the videos are orange. The three removed regions, fitted by this project, are outlined in white. No 3D view of this comparison is offered, because the corners kept by the random selections were not stored

The test log describes [[test-log-colours#which-3d-model-was-turned-to-make-breadth|how the cube was found]], and [[test-log-colours#which-steps-in-blender-made-breadth|how the steps were tested]], with the attempts that did not meet their criteria. The turns, Solidify, seed 4 and the regions were proposed after looking at the data and then tested.

</details>

### The random selections

A simple loop in any program could turn edges in 16 steps, but the random selections exclude another program. Blender's command Select Random gives each corner a number between 0 and 1 and selects those under the chosen share. The numbers are calculated from a whole number, the **seed**, so the same seed always gives the same selection.

- Step 2 used seed 1. All 4,294,967,296 possible starts of the calculation were searched, and seed 1 is right for all corners but [number 113](#what-is-not-explained).
- Step 6 used seed 2. Numbers below 0.5 are those selected and deleted. Of the corners seen in the videos, 11,156 of 11,337 in the first layer and 1,571 of 1,573 in the outer balls have a number of 0.5 or more, where chance gives half.
- Step 7 used seed 4. The moved corners agree with it about as strongly, and no other of 60 seeds comes near.

To test other seeds, all steps were run in Blender 2.79b ([why this version serves](#version-evidence)) with one seed changed at a time, and a second program compared each list with the clean edges.

::image analysis/breadth-page/walk/order.png | Agreement of BREADTH with calculated lists for different seeds, in which each dot is one run of all steps in Blender. An edge counts if it stands in the calculated order and within 2 levels of the calculated place. The extra corner is number 113, deleted in step 2

The seeds 1, 2 and 4 give 97.6%[@2], or 11.3% if the one extra corner is not deleted, and a change of any one of them at most 28.9%. A program that allows for the small errors of the video better places 99.9% of the clean edges in order, 15,553 of 15,565[@2].

Seven other seeds were tried for each step and gave 8.6 to 10.6% in step 2, 11.2 to 11.6% in step 6 and 26.5 to 28.9% in step 7. With the list shuffled the figure is 6.1%. Position alone would not decide the test, since 87 to 91% of the edges still lie near some calculated edge when a seed is wrong.

<details class="data" markdown="1"><summary>The strength of the seeds in standard errors <span id="fold-the-figures-of-the-test-and-the-strength-of-the-seeds-in-sta"></span></summary>

The average random number of the corners present lies 90.6 standard errors from the middle for seed 2, whereas the next best of the 100,902 trials, with 201 seeds and different counts of corners, has 4.5. For seed 4 it is 88, and the others stay under 4.5. The count of corners was known by then.

</details>

### The version of Blender <span id="the-version"></span>

Two traces narrow the choice of version. The first is the order of the faces in the first cube, which is that of versions 2.74 to 2.77a, where 96.0% of the edges of the first layer follow the list. The cube of 2.78 and later reaches 82.1%. That of 2.73 and earlier reaches 95.5%, almost as much, and is excluded only by the second trace, the seeds 1, 2 and 4. Before 2.77 the command had no seed, and in 2.77 the seed is 0 unless one is typed in. In 2.77a it rises by one each time the command is used, which gives 1, 2, 3, 4. Seed 3 has left no trace, and that selection may have been undone.

If the seeds were not typed by hand, only 2.77a gives both traces. Two alternatives remain: 2.77 with typed seeds, and a cube from an older file, opened in a newer version. Version 2.78 was already out [[programs#dates-of-the-files-and-programs|when BREADTH was posted]].

<span id="version-evidence"></span><span id="why-version-279b-can-stand-for-277a"></span>The tests were run in version 2.79b, which is dated March 23, 2018, after BREADTH, whereas 2.77a is of April 7, 2016. According to the published source code of both, corners and edges are ordered in the same way by each tool, except in the first cube[@2]. The cube of 2.77a was therefore typed in. Version 2.77a itself was not run.

<details class="data" markdown="1"><summary>The comparison of the two versions, tool by tool</summary>

Select Random is identical in both versions. The changes in Subdivision Surface, Solidify and Screw [[test-log-colours#which-steps-in-blender-made-breadth|do not touch the order of corners or edges]], whereas the new cube lists its faces in another order. The dates are those of Blender's public repository.

::evidence analysis/breadth-steps/versions.txt | the comparison, with every changed line, and the functions one by one, for 2.76b, 2.77, 2.77a, 2.78c and 2.79b

</details>

## Effect of the second picture on the shape <span id="the-mixed-first-part"></span><span id="the-replaced-hues-and-the-three-discs"></span>

The nine steps give the color that each frame should have. In the first 3,053 rings, 16.4% of the list, most frames differ from it, the last of them frame 258,608 of BREADTH 0, at 2:23:40. The change can be seen frame by frame:

::image analysis/breadth-page/walk/hue.png | Replacement of the hue in four frames of BREADTH 0, with the color calculated from the nine steps (left) and the color sent (right), each with its red, green and blue. The largest and the smallest of the three numbers are kept, but may move to another color. The third number is replaced by a copy of one of them. In the last row nothing was changed, and the small difference is an error of the video

Only the hue of each color was replaced. The largest and the smallest number are the calculated ones in 99.9% of the frames[@6], against 19.7% for a ring five places further on. In 98.6% of the frames that are clear enough, the color has one of six hues, 60 degrees apart, or is unchanged, whereas two alternative rules give 31.0 and 26.1%[@6].

Picture editors can lay one picture over another so that only its hue is taken over. A nearly gray picture gives exactly these results, because it has one of the six hues where its three numbers differ by one, and no hue where they are equal. Blender's Hue mode gave them in 48 of 48 trials, and the editor GIMP [has the same rule](/wiki/file/analysis/breadth-hidden/CHECKS.txt). The program used is therefore not known.

### Rings or rows

The second picture had no part in the making of the rings. It was laid on the flat list, after the model was finished and before entries were left out, as four measurements show:

- The hues follow the rows. At a distance of 1,376 entries, equal hues are 21 percentage points more frequent than at the distances around it[@7]. A pattern that belonged to the rings would return after 96 entries or a multiple of 96, but at the 14 multiples up to 1,344 the gain is [[test-log-colours#were-breadths-replaced-hues-laid-on-the-rings-or-on-the-rows|at most 0.3 points]], no more than at other distances[@7].
- The hues ignore the corners. Between two neighboring frames the hue changes about as often if both show the same corner (36.7%) as if they do not (38.2%).
- The picture's own borders lie at the ends of the rows. The first and the last of the 1,376 columns have a steady blue outside the six hues, in 66 of 75 and 53 of 63 clear frames, against 3 of about 70 at most in the three columns next to each.
- The distance is constant in entries and not in frames. Where a stretch of hues returns, 96.6% agree at 1,376 entries, and 88.2% at 1,214 frames, the best distance in frames.

### The three discs

The discs exist only in this part. Up to the last changed frame, 6,356 of 258,609 frames lie more than 95 levels from the middle, but only one of the 1,318,533 frames after it[@7]. The middle is here taken at red 111.2, green 107 and blue 109; with the rounded middle of 110, 107 and 109 the counts are 6,263 and two. The model itself ends at 87.1 levels.

At each of the six hues two of the three numbers are equal, so that the point lies on one of three planes, which meet at 60 degrees along the line from black to white and form the discs. To find which property of the second picture matters, this project laid other hues on the calculated model:

::image analysis/breadth-page/v3/discs.png | The model seen along the line from black to white, so that the discs are edge-on, calculated by this project for the 112,128 frames whose hue can be read. Colors near the middle cannot be read, which leaves the hole. "Hues of BREADTH" are those read from the video, and "Same hues, shuffled" are the same in random order. "Hues of all kinds" are taken from the whole circle, as a colorful picture would give them

The discs also appear when the hues are shuffled, so the subject of the second picture has no part in them. They require only these six hues, which a nearly gray picture has, whereas hues of all kinds give a six-sided outline without discs.

<span id="comparison-with-stem-and-other-shapes"></span>[[stem|STEM]], posted the day after BREADTH 1, also holds flat discs inside a ball, but they are part of its model, and STEM is [[stem#comparison-with-breadth|a different object]].

### Intention

The second picture was enlarged to exactly the width of the rows and combined with the list by one fixed rule. An accidental fault does not explain this, so it was very likely laid on by intention, by hand or by a script. Whether the discs were intended cannot be determined, because they follow from any nearly gray picture and may be a by-product. Why the second picture covers only the first 213 of 1,299 rows is unknown.

<details class="data" markdown="1"><summary>How the replacement of the hues was tested <span id="fold-figures-the-two-alternative-rules-the-clear-frames-the-point"></span><span id="fold-figures-the-two-rival-rules-the-clear-frames-the-points-on-t"></span></summary>

- **The new hues.** In the half of the rings kept for the test, 6,986 frames were clear enough, and 81% of them were changed. In the alternative rules, applied by this project to unchanged colors, the three numbers are moved round by one or two places (31.0%), or each number is chosen at random from the three (26.1%).
- **The planes.** Of the 6,356 frames more than 95 levels from the middle, 82.6% have two numbers that differ by less than 4, but only 6.1% of their calculated corners do.
- **The reach.** With the rule applied, the model reaches 127.5 levels, and the video 129.5.
- **The three sets of hues.** The shares beyond 95 levels are [[test-log-colours#were-breadths-replaced-hues-laid-on-the-rings-or-on-the-rows|in the test log]].
- **The distances.** Over all readable frames, without a choice of stretch, equal hues are 45.8% at 1,376 entries and 43.7% at 1,214 frames.

The test log describes [[test-log-colours#by-which-rule-are-the-colours-at-the-start-of-breadth-mixed|how the rule was tested]].

</details>

## Sound

Both videos have a stereo soundtrack in which every sample is exactly 0, as in [[soundtracks|several other videos]]. The colors themselves, [[test-log-colours#what-are-the-colours-in-moth-fend-dual-locus-breadth-and-golden|tested as sound]], give no speech or music.

## Publication and discovery <span id="publication-and-name"></span><span id="publication-discovery-and-name"></span>

BREADTH 0 was posted on December 5, 2016, the day after [[fold]], and BREADTH 1 on December 6. BREADTH was the first shape recognized by plotting colors[@13]. The video [[574016]] had been plotted three hours earlier, and its shape was not recognized.

| Date | Who | Contribution |
| --- | --- | --- |
| October 27, 2016 | Baramus | [Asked on Reddit](https://www.reddit.com/r/UnfavorableSemicircle/comments/59ll1h/), before BREADTH was posted, whether anyone had tried a 3D composite image, without giving a method |
| December 6, 2016 | Tomas F | [A flat composite](http://tomasf.se/projects/semi/BREADTH_composite.png), 1,000 pixels wide |
| February 3, 2017 | dan1601 | The first plot of BREADTH's colors in space, with a Matlab script, three hours after that of [[574016]]. armsinmotion [shared it](https://www.reddit.com/r/UnfavorableSemicircle/comments/5rsta2/) on the same day |
| February 3, 2017 | Tomas F | [A model to turn](http://tomasf.se/projects/semi/stl.html?path=BREADTH_composite3D.stl) |
| October 21, 2021 | taranvh | Noted cyan and magenta points outside the ball, according to mnat; the original was not found |
| December 23, 2026 | This project | The rings, the nine steps, the replaced hues and the second picture. The flat size of 1,376 × 1,299 followed on December 24 |
| December 24 and 25, 2026 | mnat | [Published](https://github.com/MaheshNat/unfavorable-semicircle/blob/main/findings/findings.jsonl), [[investigation|independently]], the rings, and a day later the three turns about Z, Y and Z from a cube subdivided three times, and the second layer in the hues with its rows of 1,376. The whole chain was not rebuilt there |

The name may be related to those of [[depth]], [[slim]] and [[broad]], but nothing in the videos confirms a connection. The copies on YouTube were [0](https://youtu.be/XXtBbxrz6Fg) and [1](https://youtu.be/qZcRpPg44ns).

## Open points <span id="what-is-not-explained"></span>

- **57 edges.** The calculated list has 18,675 edges and the videos 18,618. The cause may be that the sides of the deleted regions are known only approximately. The edge cut by the join is one of the 57. A possible fourth region, at green −22 counted from the middle, rests on about 17 edges.
- **Corner 113**, in Blender's numbering of the 386 corners from 0, is missing after step 2, although seed 1 does not select it. Its random number is 0.638, so that a share slightly above 50% does not explain it. Three other corners were tried in its place, and fewer edges fit.
- **The second picture.** Its subject, the program that laid it on and its first row, which is missing, are unknown.
- **The left-out entries.** The videos show 90 of every 102 entries, [[programs#settings-and-by-products|as if a list played at 34 a second had been saved at 30]]. [[test-log-sizes#which-pixels-were-lost-in-brine-breadth-and-clean|The places fit the rule]] of the program ffmpeg, versions 2.8 to 3.4, from the first frame on, but other programs may share it.

## Repeating the result

### The shape and the second picture <span id="procedure"></span><span id="the-shape-and-the-hidden-picture"></span>

One short program makes the shape and the second picture from the two public videos in about two minutes, without the calculated model.

<details class="data" markdown="1"><summary>The program, its use, the expected output and its limit</summary>

It needs Python with numpy, and ffmpeg ([[repeat#requirements|how to install them]]).

1. Download the two videos, 125 MB, with `python3 get_files.py files.tsv "BREADTH *" --archive 2019`. The program and the list named here are on the page [[downloading|Downloading the videos]].
2. Save the program as `breadth_shape.py` and start it with `python3 breadth_shape.py` and the names of the two files, BREADTH 0 first.
3. It writes `breadth.ply`, the points in their own colors, which Blender and other 3D programs open; `breadth-slice.pgm`, the slice shown [above](#the-shape); and `breadth-hues.ppm`, the second picture.

::data analysis/breadth-page/walk/breadth_shape.py | The program `breadth_shape.py`

It prints:

```
1577142 frames, 124530 different colours
middle: 110 107 109 | share of the frames by distance from it, in levels:
    0 to  30:  90.8%
   30 to  40:   0.1%
   40 to  60:   4.1%
   60 to  78:   0.3%
   78 to  95:   4.3%
   95 to 140:   0.4%
equal hues one above the other, best lengths of the rows:
   1376: 43.9%, 1377: 28.5%, 1375: 28.3% | typical: 21.3%
pixels of the hidden picture that get a hue: 39.9%
```

The check is that 1,376 stands out among all lengths of row. The program does not know the calculated corners. It therefore cannot tell unchanged colors and leaves out grayish ones, and reads fewer pixels than the 81.8% of the full method. Where both give a hue, they agree in 99.6% of the pixels.

</details>

### The nine steps

A script repeats the steps in Blender in a few seconds. A second program tests them against the video without Blender. With the seeds 1, 2 and 4, 96.2% of the video's edges stand in the calculated order, and at most 28.8% do when one of them is replaced by any other from 1 to 8[@1]. This figure does not count calculated edges that the video lacks. Their share, called the surplus, is 4.2%, counted from the first to the last edge that BREADTH 1 needs. Without step 8 the first figure stays at 96.2% and the surplus is 76.2%, so that only the surplus tests the deleted regions, whose sides were fitted to the first half of the video's edges. At the edges not used for the fit, the figures are 96.3% and 4.1%.

<details class="data" markdown="1"><summary>The script, the test, their use and the expected output</summary>

The script for Blender starts with a new cube and leaves each step as an object. It is pasted into Blender's text editor and run with "Run Script". In version [2.79b](#version-evidence) all nine sizes agree with the table above.

::data tools/repeat/breadth_blender.py | The script `breadth_blender.py`

For the test against the video, `python3 breadth_check.py` calculates steps 2 to 8 without Blender, from the small file `breadth_cube.txt`, saved in the same folder, and compares the edges with BREADTH 1, which it downloads (62 MB). The file holds the cube after step 1. The clamp, the scale, the unit and the sides of the regions are the numbers [fitted to the videos](#how-each-step-was-found), and corner 113 is taken out [without a known reason](#what-is-not-explained). The starts of the random numbers can be calculated again from [Blender's source code](https://raw.githubusercontent.com/blender/blender/v2.79b/source/blender/blenlib/intern/noise.c) with `python3 breadth_check.py start noise.c`. The larger file `breadth_mesh.txt` was written in Blender 2.79b by [`breadth_blender.py`](/wiki/file/tools/repeat/breadth_blender.py), which makes it again.

::data analysis/repeat-page/breadth_check.py | The program `breadth_check.py`
::data checks/breadth/breadth_cube.txt | The cube after step 1, `breadth_cube.txt`, written by the script for Blender

</details>

<details class="data" markdown="1"><summary>How the steps in Blender can be repeated <span id="fold-settings-of-the-steps-the-output-of-the-test-and-what-a-newe"></span></summary>

Without a window, the script is started with `blender -b -P breadth_blender.py`. Positions are counted from the middle of the shape.

- **Clamp of Solidify:** it limits the distance to 0.1689 times the shortest edge at a corner.
- **Step 7:** the corners are scaled about the middle of the selected ones.
- **Step 8, in levels:** red −1.65 to 8.59 with green above −10.36; green 2.67 to 4.98; red 38.27 to 47.69 with green −78 to 78; and the uncertain one, green −22.6 to −21.8.

For BREADTH 1 the test prints:

```
386 corners in the cube. Seed 1 keeps 178, corner 113 among them (random number 0.638), which is taken out
788571 frames
a ring begins at face 10. 9309 edges, typical error 3.1 levels;
   9309 of them with an error under 5 levels

seeds of steps 2, 6 and 7           edges calculated   in order  near any edge   surplus
1, 2 and 4                                     18675      96.2%          98.3%      4.2%
the same, edges not fitted to                  18675      96.3%          98.4%      4.1%
CONTROL, list shuffled                         18675       7.3%          98.3%     96.3%
CONTROL, corner 113 kept                       18723      11.6%          87.8%     93.7%
CONTROL, step 8 left out                       70553      96.2%          98.5%     76.2%
```

The program then prints the seven other seeds for each of the three selections: 9.0 to 11.1% in step 2, 11.4 to 12.1% in step 6 and 26.2 to 28.8% in step 7[@1], with a surplus of 71.4% or more. The figure of 96.2% is lower than the 97.6% above because the program is simpler and BREADTH 1 is tested alone. BREADTH 0 gives 93.2%. The programs were written after the result was known, so they show only that it follows from the public file. The run used this project's copy, which has the checksum of that file; the download itself was not tried.

Blender 4.2.23 [cannot stand for the creator's version](/wiki/file/analysis/breadth-page/blender-4.2.23.txt). It puts the 386 corners of the rounded cube in the same places but gives every one another number, and its Select Random takes exactly half of the corners. The seeds then select others, so that 192 corners are left after step 2 instead of 177. The versions between were not tried.

</details>

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **The discs** were described as part of the shape, then as likely an effect of mixed-up numbers. They result from the replaced hues.
- **The first 16.4%** was said to hold the right numbers in the wrong colors (78.6% of the values fitted). In fact the largest and smallest number are kept, the hue is replaced, and the third number is lost.
- **The first two turns** were given as about X, then Y, of a complete cube with its corners put on spheres. They are about Z, then Y, of a cube that had already lost 209 of its 386 corners, and no step puts the corners on a sphere.
- **Equal frames, December 24, 2026.** The 15 frames among 90 were called exact copies. They are equal in 65 and 75% of the cases, and within one level in 81 and 94%.
- **Figures of the turn, December 24, 2026.** The 99.2% and the figures compared with it were given as shares of the positions, but are shares of their spread (variance).
- **The cube of older versions, December 25, 2026.** That the cube of Blender 2.73 and earlier fits almost as well as that of 2.74 to 2.77a, and is excluded only by the seeds, was not stated.
- **Rings or rows, December 25, 2026.** The reason given was that the length of the rings does not divide 1,376. The hues have since been compared at the multiples of 96 themselves.

</details>
