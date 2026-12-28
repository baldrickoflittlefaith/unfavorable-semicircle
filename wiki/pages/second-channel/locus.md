---
title: LOCUS
family: 3D shapes
tags: [3D shape, computer file as sound, game file, sound used again, Blender, found by the community, found by this project, first published by mnat]
summary: "Sixteen videos of more than seven hours each. Their colors are the points of one solid piece and its images in three mirrors, listed in the order of a tool of the 3D program Blender. Their sound consists of parts of computer files: the browser library libcef.dll, the launcher of the game Command & Conquer 3 and, very likely, two more files of that game. The game's icons can be recovered in color. The files were saved as one sound file with the editor Audacity."
date: 2016-11-16
until: 2016-11-24
count: "16"
held: "all"
group: second
state: partly solved
shows: "A 3D shape made of eight copies of one piece"
channel: "[[second-channel|Second channel]]"
length: "7:16:45 each"
sources: [LOCUS, Timeline]
evidence:
  - analysis/locus-closed/CHECKS.txt | the marks for the closed surface, set before the test, both attempts and every later change
  - analysis/locus-closed/second.txt | its results: made lists, LOCUS, hidden squares, halves, random order
  - analysis/locus-closed/again.py | calculates the closed surface
  - analysis/locus-page/v5/claims.tsv | every statement of this page and how it was checked, December 25, 2026
  - analysis/fresh-reader/locus_files_by_hand.py | the sentence, the icon and the places of the soundtracks, read by a program written from the words of an earlier version of this page
  - analysis/locus-page/v5/CHECKS.txt | the marks for the places found from the noise alone
  - analysis/locus-page/v5/places.txt | the places of the twelve soundtracks
  - analysis/locus-page/v5/join.py | draws the noise at the cut between LOCUS 3 and 1
  - analysis/locus-page/v5/join.txt
  - analysis/fresh-reader/locus_picture_by_hand.py | the shape of one video, from its frames
  - analysis/fresh-reader/locus_picture_by_hand.txt
  - analysis/mnat-round11/CHECKS.txt | the pictures and sounds of the game: marks, failures, results
  - analysis/fresh-reader/locus_shape_by_hand.txt | the squares, the mirrors, the grid and the boxes, repeated from the words of this page (program beside it)
  - analysis/fresh-reader/locus_sound_by_hand.txt | the example of the CRC-32 table, repeated in the same way (program beside it)
  - analysis/fresh-reader/locus_dither_choices.txt | the likeness of the dither with ten sets of random memories (program beside it)
  - analysis/mnat-repo/solids/locus_mirror.py | the order of the eight copies and their corners, against Blender's Mirror
  - analysis/mnat-repo/solids/locus_mirror.txt | its results
  - analysis/locus-page/v4/CHECKS.txt | the marks for the table in LOCUS 6 and the lengths of the game files, and the attempts that missed
  - analysis/locus-page/v4/figure.py | draws the example and the cuts
  - analysis/locus-page/v4/claims.tsv | every statement of this page and how it was checked
  - analysis/locus-page/v2/follow.py | the dither of all twelve soundtracks, from the videos alone
  - analysis/locus-page/v2/follow.txt
  - analysis/locus-page/v2/shape.py
  - analysis/locus-page/v2/match.py
  - analysis/locus-dither/CHECKS.txt | the test for Audacity
  - analysis/locus-dither/align.txt | the start places in libcef.dll
  - analysis/audacity-clock/CHECKS.txt
  - analysis/locus-cef/CHECKS.txt
  - analysis/locus-cef/files.txt
  - analysis/locus-files/CHECKS.txt
  - analysis/file-chains/lead_check.py | the predicted table in LOCUS 6
  - analysis/file-chains/lead_check.txt
  - analysis/locus-values/CHECKS.txt
  - analysis/remesh-order/CHECKS.txt
  - analysis/remesh-order/fit.txt
  - analysis/locus-page/check.py
  - analysis/locus-page/check.txt
  - analysis/locus-page/models.py
  - analysis/locus-page/draw.py
  - analysis/locus-page/draw.txt
  - analysis/locus-page/figures.py
  - analysis/slim-order/hands.txt | the six frames compared
  - analysis/slim-order/lead_check.py
  - analysis/locus-page/soundtracks.txt
  - analysis/ramps/locus_pieces.py
  - analysis/locus-grid/CHECKS.txt
  - analysis/point-order/CHECKS.txt
  - analysis/locus-gaps/CHECKS.txt
  - analysis/blender-real/CHECKS.txt
  - analysis/blender-steps/locus_score2.txt
  - analysis/blender-versions/remesh_unsubdivide.txt
  - analysis/audit/dates.txt | the channel page before LOCUS
---
LOCUS is a series of sixteen videos, numbered 0 to 15, posted from November 16 to 24, 2016. Each lasts 7 hours, 16 minutes and 45 seconds. The picture is one plain color at a time with a few small bright dots, and the sound is a low rumble.

If the red, green and blue of each color are used as a [[3d-composites|position in space]], the colors draw a solid shape. The rumble consists of parts of computer files, played as if they were a recording, and the icons of a game can be recovered from it in color. All text, pictures and sounds read so far belong to these files. No message of the maker has been found.

::image analysis/locus-page/v2/shape.png | The shape obtained by using the color of each frame as the position of a point. The left panel shows the shape drawn by LOCUS 0 (blue) and LOCUS 1 (yellow), here called the piece, with its flat base on the left and its tip on the right. The right panel shows all sixteen videos together, with each of the eight copies in its own color. Colors and shading were added by this project, and only points near the outside are drawn | 3D: models/locus-copies@-0.4,0.35,1.5

The page has two parts, which can be read separately:

- **Part 1, the shape:** [how frames become points](#from-frames-to-points), [the eight copies](#the-eight-copies), [the piece and its grid](#the-grid-inside-the-piece), [the order of the points](#the-order-of-the-points) and [the unexplained grid](#not-explained)
- **Part 2, the sound:** [how files became sound](#from-file-to-sound), [an example](#worked-example), [the files](#files-in-the-sound), [their text, pictures and sounds](#content-of-the-files), [the cuts](#the-cuts) and [the sound editor Audacity](#saved-with-audacity)

## Summary of results <span id="certainty"></span><span id="how-sure-each-conclusion-is"></span>

| Statement | Main evidence | Certainty |
| --- | --- | --- |
| Six frames give the corners of [one small square](#from-frames-to-points) | The same differences return in all copies | Proven. That it is cut into two triangles: very likely |
| The series draws one piece eight times, [reflected in three mirrors](#the-eight-copies) | The copies agree to 1.1 to 1.3 of 256 color levels | Proven |
| The squares are listed in [the order of Remesh](#the-order-of-the-points), a tool of the 3D program Blender | 98.5% of them fit; the best other order has 83.6% | Proven. That Blender made the list, and its tool Mirror the copies: very likely |
| Nine of the twelve soundtracks are parts of [`libcef.dll`](#files-in-the-sound), a browser library | 94.6% to 99.3% of each matches a public copy | Proven |
| The other three are parts of [three files of the game *Command & Conquer 3*](#files-in-the-sound) | Title, build number and icons. mnat, [[investigation#mnat|a member of the community who works independently of this project]], compared two of the three with public copies; this project confirmed the launcher with the publisher's update | The launcher: proven. The other two: very likely |
| All twelve were cut from one sound file, saved [with the editor Audacity](#saved-with-audacity) on Windows | Its faint noise can be calculated in advance | Proven |
| What the piece represents, and why these files were chosen | Not found | [Unknown](#open-questions) |

The words of certainty are [[how-this-project-works#degrees-of-certainty|defined on a page of their own]].

## The videos

::video series/locus-0

::sound analysis/root-locus-sound/LOCUS-12-at-3h53m20s.mp3 | LOCUS 12 from 3:53:20, at normal speed. The sound is very low and needs headphones or a large loudspeaker
::sound analysis/root-locus-sound/LOCUS-12-8-times-as-fast.mp3 | The same passage, played eight times as fast

Each video has 786,151 frames of 50 × 50 pixels, 30 a second. The color of a frame is here the average of all its pixels. About one frame in 63 is black apart from the dots, and six videos have one black stretch of 8 to 127 seconds; the frames beside them, or other copies of the piece, supply the position. The dots continue while the color is missing, so that the two were made separately and then combined.

<details class="data" markdown="1"><summary>The six black stretches: start, length, and the evidence that they were uploaded</summary>

| Video | Start | Black frames |
| --- | --- | --- |
| LOCUS 3 | 1:35:40 | 2,373 |
| LOCUS 4 | 3:30:09 | 3,813 |
| LOCUS 8 | 2:12:21 | 1,361 |
| LOCUS 10 | 1:52:38 | 1,695 |
| LOCUS 14 | 3:14:50 | 719 |
| LOCUS 15 | 1:55:23 | 234 |

No other video has more than 3 black frames in a row.

YouTube's two versions, VP8 and H.264, were encoded separately and have the same first and last black frames, and 78% to 93% of the dots are at the same pixel in both. The color was therefore missing [[test-log-colours#were-the-long-black-stretches-in-locus-uploaded|before the upload]][@1].

::image analysis/locus-page/black-frames.png | The start of the black stretch in LOCUS 15, in YouTube's two versions. Most dots are at the same places in both

</details>

## Part 1: the shape in the colors <span id="the-piece"></span><span id="the-shape-in-the-colours"></span>

### From frames to points

A video color is three numbers from 0 to 255. Red is used as the distance across, green as the height and blue as the depth. One step of such a number is a **level**, the unit of distance on this page.

::image analysis/locus-page/frames.png | Twelve successive frames from 0:30:00 of LOCUS 0, with their values of red, green and blue. They form two squares, which are only one level wide, so that their corners cannot all be told apart in whole numbers

The first frame of each video stands alone. After it, every six frames give one small square, very likely sent as two triangles. The first has the corners 1, 2 and 3 of the square, and the second 3, 4 and 1:

::image analysis/locus-page/corners.png | Six successive frames and the face that they draw, with [[cullet|CULLET]] as the example, which lists its corners in the same order. The faces of CULLET are larger than the squares of LOCUS, so that the corners can be told apart

In LOCUS the sides measure about 1.0 level, whereas the piece is about 100 levels wide. Each video holds 131,025 squares.

The alternative explanation is one color held for six frames, with small errors from compression. Such errors cancel when the eight copies are compared, which leaves a difference of 0.21 to 0.39 levels between frames that should be different corners, against 0.04 between frames 3 and 4 and 0.06 between 1 and 6[@2]. A held color, encoded as a test, gives up to 0.05. The repeated corners indicate two triangles, 1-2-3 and 3-4-1, as a 3D program writes them for some file formats. A closed outline with one repeated frame [[3d-composites#groups-of-five-or-six-frames|would look the same]].

<details class="data" markdown="1"><summary>The fifteen pairs of frames, and how the differences were measured</summary>

::image analysis/locus-page/squares.png | The difference between each two of the six frames, over all squares. The pairs that should be the same corner are orange, and the white dots show the held color. The bars are shorter than the sides, because a part of each difference had to be left out

The difference between two frames was multiplied by the same difference in another copy and averaged over all squares. The part of it that a late change of color in the video could cause was left out. In mirrored copies the corners run the other way around, which a held color cannot do. The [[test-log-colours#do-locus-and-slim-list-their-points-in-the-same-order-as-stem|test log]] describes the whole test.

</details>

### The eight copies

Videos 0 and 1 list 262,050 squares, which are the piece. Videos 2 and 3 list the same squares in the same order at other positions, and so do the six pairs after them. One movement for each pair (turn, reflection and shift) carries its whole list onto the first. Matching squares then lie 1.1 to 1.3 levels apart in each color, and about 35 if one list is shuffled. The program `locus_copies.py`, in the box "Check this page", repeats the comparison for LOCUS 0, 2 and 4: 1.2 levels, and 28 in random order.

Three mirrors at right angles account for all eight copies[@3]: one piece reflected in the first gives two, these in the second give four, and these in the third give eight. Blender's tool Mirror produces the copies in exactly the order of the videos. It doubles the list along X, the result along Y, and that along Z. It also lists the corners 1, 2, 3, 4 of a mirrored square as 1, 4, 3, 2, which fits best in all four copies with an odd number of mirrors. mnat published this explanation, with runs in Blender 2.78c, 2.79b and 2.80[@4], and this project tested it on the videos.

Copies made and joined by hand could have the same order; in mnat's runs they had it in 2.79b and 2.80, but not in 2.78c. One symmetrical object, sent an eighth at a time, is excluded, because 49.8% of the points of the piece lie beyond at least one mirror.

<span id="what-averaging-gives"></span>Averaging the eight copies reduces the random error of a square's position from 1.50 to about 0.49 levels. The sections below use this average.

<details class="data" markdown="1"><summary>The piece and its three doublings in 3D (0.3 MB each) <span id="fold-3d-views-the-piece-and-the-three-doublings-0-3-mb-each-the-m"></span></summary>

::cloud models/locus-piece@-0.35,0.3,1.7 | The piece, with LOCUS 0 in blue and LOCUS 1 in yellow, drawn with 44,000 points

::cloud models/locus-mirrors@-0.55,0.3,1.2 | The copies and their mirrors, turned so that the mirrors are upright. The view opens with the piece and copy 2, and the buttons add the other mirrors and copies. The eight copies can also be seen [as sent](/3d#models/locus-copies@-0.4,0.35,1.5)

The mirrors cross at red 117, green 120, blue 79, at right angles to within 0.02 degrees in one program and 0.42 in a simpler one. Copy 1 is LOCUS 0 and 1, copy 2 LOCUS 2 and 3, and so on. Mirrors applied: none for copy 1; 1 for copy 2; 2 for copy 3; 1 and 2 for copy 4; 3 for copy 5; 1 and 3 for copy 6; 2 and 3 for copy 7; all three for copy 8.

::image analysis/locus-page/copies-in-time.png | Red, green and blue of every 30th square in copy 1 (top) and copy 2 (middle). At the bottom, copy 2 is carried back onto copy 1 by undoing one reflection

</details>

### The piece and its grid <span id="the-grid-inside-the-piece"></span>

The piece is a lumpy pyramid with a square base, a notch at one corner and a rounded upper part, 116 levels in red, 113 in green and 86 in blue. Most of its inside is filled with squares. It matches [[test-log-colours#are-dual-and-locus-meshes-from-unreals-starter-content|none of 2,005 public 3D models]], although the test could miss a part of a model.

The points gather in clumps, which stand in rows along the directions of the mirrors, like a stack of cubes:

::image analysis/locus-page/tilt.png | The averaged piece drawn like an X-ray, in which brighter means more points along the line of sight. The left panel shows it as posted, with red across and green up, so that the base is straight and the rows slant. The right panel shows it seen along the rows, which are then straight, whereas the base slants

The rows are 4.96 levels apart in all three directions. The strength of this repeat is 0.13 to 0.23, where 0 is an even spread and 1 means that every point lies exactly on a row; in 197 random directions it is at most 0.013. The rounding of colors in the video does not explain it, because its steps fade to 6% or less when the eight copies are carried back and added, whereas the grid keeps 97% or more[@5].

<details class="data" markdown="1"><summary>How the grid inside the piece was measured <span id="fold-the-piece-in-20-slices-a-3d-view-of-64-cubes-and-the-measure"></span></summary>

::image analysis/locus-page/slices.png | The piece in 20 slices along the grid, from base (1) to tip (20), in which brighter means more points. The slices are tipped 9 degrees against the base, so that slices 1 to 4 show only one side of it. Slices 5 to 8 show thin walls around a core

::cloud models/locus-clumps@0,0,1.3 | A group of 64 small cubes from inside the piece, turned straight, with neighboring cubes in different colors

The line at right angles to mirror 1 is 21.9 degrees from the green direction, and that of mirror 3 is 9.0 degrees from blue, whereas the sides of the base run along red and green to within about one degree. The base has a dent about 15 levels deep. The strength of a repeat is |mean of exp(2πi × distance / 4.96)|. The stack is about 29 × 20 × 29 cubes, of which 4,240 hold ten points or more and 184 are empty and fully enclosed. At the center of a full cube the points are 3.7 times as dense as in an even spread, and at its outermost corners 0.6 times. The test log has [[test-log-colours#do-locuss-points-lie-on-a-grid|the test of the grid]].

</details>

### The order of the points <span id="comparison-with-blender"></span>

The squares are sorted by position. A cube around the piece, set along the grid, is cut into eight boxes, which are listed one after another, and each box is cut and listed in the same way. The squares on the first three cuts come last and are 3.1% of the list.

This is the order of Remesh, a tool of Blender that rebuilds the surface of an object from small squares. It halves a cube around the object repeatedly and sets one square wherever the surface crosses an edge of the smallest cubes. Its published source code fixes the order of the edges.

For the test the cube, 158 levels wide, was halved seven times, and the edges of the small cubes were numbered as in the source code. Each square of LOCUS was put on the best-fitting edge within one small cube (1.24 levels). The fit is the share of squares in the longest chain whose numbers only rise:

::image analysis/locus-page/order.png | Comparison of LOCUS with several orders. The upper part shows every 25th square, whose marks rise steadily in the right order. The lower part shows the share of 242,050 squares that fit each order. In "Planes exchanged" the three cuts are taken in another sequence, in "Boxes, no planes" the squares on the cuts are not kept for the end, and "Plain rows" goes row by row, without boxes

Two lists that this project made with Remesh and sent through a video fit at 97.7% and 99.8%, as LOCUS does at 98.5%[@6]. [[test-log-colours#do-locuss-squares-form-one-closed-surface|One closed surface]], as Remesh makes them, places 96.6% of the squares and predicts 88.1% of 13,102 hidden ones within one small cube. A list made without a surface reaches 32.3% and 6.5%. The first attempt did not meet its criteria; the second allowed for the video drawing each square toward the one before it. The alternative explanation is another program with the same published code, by Tao Ju. None was tested, and it would also have to mirror the list as Blender does.

::image analysis/locus-closed/locus-closed.png | The closed surface of LOCUS, calculated by this project. Above: from two sides; gray squares have fitting colors of their own, orange ones rest on the count and the closure. Below: four of 115 slices through the grid, with the points inside the surface in white. The shading and the colors were added

<span id="order-tested"></span>

<details class="data" markdown="1"><summary>How the order of the boxes was tested, with a 3D view (0.2 MB) <span id="fold-3d-view-the-boxes-in-order-0-2-mb-the-cube-versions-of-blend"></span><span id="fold-3d-view-the-boxes-in-order-0-2-mb-the-cube-versions-of-blender"></span></summary>

::cloud models/locus-order@-0.5,0.35,1.35 | The piece in its cube, with the boxes numbered in the order in which their squares are sent. The button "The last 3%" shows the end of the list

- **The cube.** Its middle lies at red 77, green 135, blue 103 in the colors of LOCUS 0. It can be found without a program for Remesh: 99.9% of the last 8,100 squares lie within 1.5 levels of three planes through it, against 5.5% of the others. The cube is 1.16 times as wide as the piece; Blender's usual setting gives 1.11.
- **Extent of the list.** The list has no gap between LOCUS 0 and 1 and ends where Remesh's order ends.
- **Versions of Blender.** The tests used Blender 2.79b and 4.2.23, which are later than LOCUS. The code for the order is [the same file](/wiki/file/analysis/blender-versions/remesh_unsubdivide.txt) in 2.77a, 2.78 and 2.79b, and gives [the same order](/wiki/file/analysis/remesh-order/source.txt) in 4.2.23.
- **Order of the corners.** The source allows two of the eight ways to list the corners of a square. In LOCUS these are the two commonest, with 69% to 74% of the squares, where chance gives 25%.
- **Criteria not met.** Two earlier tests of the closed surface did not meet criteria set beforehand. True Remesh lists do not meet them either after a video.
- **Tests** in the log: [[test-log-colours#is-locus-a-list-of-faces-from-blenders-remesh|how the order was tested]], [[test-log-colours#does-the-real-blender-give-the-order-of-dual-locus-and-fend|an earlier test]], and [[test-log-colours#what-order-are-the-points-of-the-3d-shapes-posted-in|the same order in other shapes]], [[dual#the-triangles|DUAL]] and most of [[fend#the-second-list|FEND]].

</details>

### The unexplained grid <span id="not-explained"></span>

Remesh spreads its squares evenly, whereas LOCUS's gather in cubes. These are as wide as the cubes of five halvings (4.94 levels), which suggests an earlier, coarser Remesh. None of 173 lists made in Blender with such a step met the criterion, a correlation of 0.85 with LOCUS: the best reaches 0.815, and two halves of LOCUS agree at 0.940[@7]. Since Remesh puts squares only on surfaces, the object had surfaces inside as well. mnat tried 218 shapes made in Blender, and none fits.

<details class="data" markdown="1"><summary>The nearest of the 173 lists</summary>

::image analysis/locus-page/clumps.png | All cubes of the grid laid on top of each other and seen along the rows, in which brighter means more squares. Beside LOCUS are three lists made by this project from other shapes, with the same error added. "Remesh once" is one Remesh at seven halvings, "Remesh twice" one at five and then one at seven, and "Solidify between" the nearest list

Each list was compared with LOCUS by how often squares fall on each of the 192 edges in a cube. The nearest one has the tool Solidify, which gives a surface a thickness, between the two. [[test-log-colours#does-a-solidify-between-two-remeshes-give-locuss-clumps|The test]] used Blender 2.79b, whose Solidify [gives the same faces in the same order](/wiki/file/analysis/breadth-steps/versions.txt) as that of 2.78c.

</details>

## Part 2: the sound <span id="sound"></span><span id="the-sound"></span>

The sixteen videos have twelve different soundtracks[@17]. Four are used twice, with identical data: in LOCUS 0 and 5, 3 and 10, 7 and 12, and 9 and 11.

### From file to sound

A sound program can open any file as sound, so that each [[words#term-byte|byte]] of the file becomes a height of the wave ([[how-it-was-made#computer-files|the method]]; [[audio-composites#how-a-file-becomes-sound|other cases]]). LOCUS plays 360 heights, or 180 bytes of a file, each second:

1. The files were opened as 8-bit sound, one byte for each **value** of the wave. In this format 128 is the middle, so 128 is subtracted.
2. The result was saved as one WAV file, a common format for sound, with 16 bits, or two bytes, for each value: (byte − 128) × 256. On saving, the program added a very quiet random noise, called **dither**, which hides rounding errors. The first of the two bytes holds only this noise, and the second the byte of the file.
3. The WAV file was itself opened as sound, as A-law. This telephone format turns each byte into one height by a published table. Each value now gives two heights.
4. The sound was slowed to 360 heights a second and cut into soundtracks.

The beginning of LOCUS 2 shows the second opening: the 44 bytes that describe a WAV file stand there as heights of A-law, [[audio-composites#worked-example|at a likeness of 0.91]].

### Worked example: from the wave to one pixel <span id="worked-example"></span><span id="from-the-sound-to-the-file-an-example"></span><span id="an-example-that-needs-no-file"></span>

At 2:59:59.7 of LOCUS 2 an icon of 48 × 48 pixels begins. The Windows format for such pictures stores each pixel as three bytes, for blue, green and red, row by row from the bottom. The pixel in row 38 from the top and column 35 is heard at [3:00:08.50](/wiki/sound-viewer#series/locus-2&t=10807&s=4&f=0-200), in one sixtieth of a second.

::image analysis/locus-page/v5/icon-steps.png | The steps from the wave to the pixel. The wave in the video is gray, in units of 1/128 of full height, and the first and second height of each of the three bytes are blue and orange. At the bottom is the icon from one copy (left) and from all 17 in LOCUS 2 (right), with a ring around the pixel

1. Six heights are read from the wave, one every 1/360 of a second: −11.5, −56.8, 16.2, −11.5, −11.3 and 10.0.
2. The lost pitches are restored. Slowing removed everything above 171 Hz, vibrations a second. The loss changes its sign from one height to the next and otherwise changes slowly. The first height of each pair can only have one of a few values, because the dither is small: −16.5 to −23.5 if it is 0 to 5, and about 3 to 4 if it is negative. The distance to the nearest of them is the loss, here about 12, which is taken off both heights with opposite signs. The pairs become −23.5 and −44.7, 4.0 and 0.6, −23.3 and 21.9.
3. The heights are converted to bytes by the table of A-law: 2 and 51, 254 and 221, 2 and 128.
4. Each two bytes are joined into one number, first + 256 × second, less 65,536 if it is above 32,767: 13,058, −8,706 and −32,766.
5. The number is divided by 256 and rounded, and 128 is added, which gives a byte of the file. The result is 179, 94 and 0, a strong blue[@8].

The median of the 17 copies is 179, 94 and 1. In a single copy 40% to 43% of the bytes equal the median, and 85% to 87% lie within 8 of it. The errors come from the table of A-law, in which the bytes 64 to 95 stand only 0.06 units apart, but those from 32 to 47 four units. Pictures therefore return recognizably, whereas a text can only be read if its wording is known or if it occurs many times.

<details class="data" markdown="1"><summary>Settings with which the example can be repeated at any place of the twelve soundtracks</summary>

- **Moment of reading.** In LOCUS 2 the first height of byte *p* is read at *p* ÷ 180 + 0.0030 seconds, and the second 1/360 of a second later. The first file begins at *p* = 28, after the 44 bytes that describe the WAV file. In other soundtracks the moment is the one at which the first heights lie closest to their possible values. If it is wrong by a sixteenth of the distance between two heights, the misfit is at least five times as large.
- **Possible first heights:** −21.5, −20.5, −23.5, −22.5, −17.5 and −16.5 for the bytes 0 to 5, and 3.4 and 3.3 for 254 and 255, which stand for −2 and −1. Lower numbers sound almost like these two.
- **The loss** has at most 9 cycles a second, since the sound ends at 171 Hz where 180 would be needed. It is followed as a smooth line through the first heights and read half a step later for the second ones.
- **Negative dither** lowers the second byte by one, which the rounding in step 5 corrects.
- **The icon** begins with 40 bytes that hold the numbers 40, 48, 96 (twice the height), 1 and 24 (bits for a pixel). The 17 copies begin at *p* = 1,943,948 + 33,832 × *k*, for *k* from 0 to 15, and at 3,494,416.
- **Programs for this example.** [`locus_files_by_hand.py`](/wiki/file/analysis/fresh-reader/locus_files_by_hand.py) was written from an earlier version of this page, and [`icon.py`](/wiki/file/analysis/locus-page/v5/icon.py) prints the example.

</details>

### The files and their order <span id="files-in-the-sound"></span><span id="the-files-in-the-sound"></span>

The WAV file held at least four files, one after another. Each of its values stands for one byte of them:

| File | Begins at value | Bytes | Played in | Certainty |
| --- | --- | --- | --- | --- |
| Description of the game *Command & Conquer 3 Tiberium Wars* for Windows' list of games | 0 | 2,485,312 | LOCUS 2, until 3:50:07: the whole | Very likely |
| `CNC3.exe`, version 1.9.0.0, which starts the game (the launcher) | 2,485,312 | 1,111,304 | LOCUS 2, until 5:33:01: the whole | Proven |
| `cnc3game.dat`, build 1.6.2717, the game program | 3,596,616 | 13,669,640 | The rest of LOCUS 2, then 14 and 6: bytes 0 to 10,554,124 | Very likely |
| [Not identified](#open-questions) | 17,266,256 | 1,030,144 | No video | |
| `libcef.dll`, version 3.2623.1395, 64-bit: the Chromium Embedded Framework, a browser engine built into other programs | 18,296,400 | 73,048,064 | LOCUS 3, 1, 15, 12 and 8, then 0, 13, 4 and 9: 42.45 million | Proven |

`libcef.dll` was compared with a public copy, which Epic Games shipped with the game *Unreal Tournament*. A block of 256 bytes counts as a match if its [[words#term-match-correlation-or-likeness|likeness]] is 0.95 or more:

::image analysis/locus-page/v2/match.png | Share of the blocks of each soundtrack that match. The official build of nearly the same version is the control. LOCUS 9 contains constants and texts, which change little between builds, whereas the other soundtracks contain machine code, which does change

Played backward, the sound matches in no block. A second program sought three stretches of LOCUS 12 at every place of the file, where they fit at 0.940 to 0.948 and the next best place at 0.076[@9]. Another build is therefore excluded. The same file inside another program would sound the same, so that its source is unknown. It was built on June 16, 2016, by its own time stamp. The oldest package compared is of April 2017.

The launcher and the game program were also compared with public copies. This project could repeat the comparison of the launcher only, which is therefore the one of the two graded proven.

<details class="data" markdown="1"><summary>How the three files of the game were identified</summary>

The game files were first identified by their own text. The description holds the program name `CNC3.exe` and the date 2007-03-28 in each of 16 languages, the launcher the title of the game at two places, and LOCUS 6 the build number at two. mnat compared the launcher and the game program with public copies from the publisher's update 1.09 and published the result on December 24, 2026, with the counts a day later: 1,038 of 1,039 and 10,513 of 10,514 blocks match, and eight other versions of the game program do not fit[@4]. This project repeated the comparison of the launcher with the publisher's update, where 270 of 271 blocks of 4,096 bytes match and no control does[@10], so that the launcher is proven. The game program is compressed in the update and could not be unpacked, although the update states the same length as mnat, 13,669,640 bytes. No comparison of the description is known. Both therefore stay at very likely.

</details>

<details class="data" markdown="1"><summary>Which copies of the files were compared <span id="fold-checksums-places-in-the-files-and-the-title-of-the-game"></span><span id="fold-checksums-places-in-the-files-borders-between-them-and-contr"></span></summary>

| Soundtrack | First byte of `libcef.dll` that can be read, counted from 0 |
| --- | --- |
| LOCUS 3 and 10 | 1,810,548 |
| LOCUS 1 | 6,527,445 |
| LOCUS 15 | 11,244,341 |
| LOCUS 7 and 12 | 15,961,237 |
| LOCUS 8 | 20,678,133 |
| LOCUS 0 and 5 | 28,143,578 |
| LOCUS 13 | 42,294,341 |
| LOCUS 4 | 47,011,237 |
| LOCUS 9 and 11 | 56,445,030 |

- **Checksums (SHA-256).** Launcher `ea6c9209…000dadcc` and game program `fffafc9a…6f57e1b`, by [mnat's list](https://github.com/MaheshNat/unfavorable-semicircle/blob/main/manifests/references.json); `libcef.dll` `78ce7104…1593dfb`, [identical in three packages](/wiki/file/analysis/locus-cef/files.txt).
- **Places in the game program,** by mnat: LOCUS 14 begins at byte 1,120,332 and LOCUS 6 at 5,837,228. The last 3,115,515 bytes, 22.8% of the file, are in no video. Of 657 addresses in LOCUS 14, 157 reach the beginning of a text in LOCUS 6 at the expected distance; at the next best distance 55 do.
- **Title of the game.** It fits its two places with an error of 0.24 and 0.29 units, the nearest other title with 0.73 and 0.85.
- The test log describes [[test-log-files#which-published-program-contains-the-libcefdll-of-locus|how the public file was found]], [[test-log-files#which-exact-files-are-played-in-the-soundtracks-of-locus|how the files were identified]] and [[test-log-files#what-are-the-values-in-the-soundtracks-of-locus-and-slim|how the sound was read]].

</details>

### Text, pictures and sounds in the files <span id="content-of-the-files"></span>

What has been read in the sound was put into the files by their publishers. It shows which files were used and is no message of the maker.

"This program cannot be run in DOS mode." stands near the beginning of most Windows programs. It is heard 0.59 seconds into LOCUS 2, with an average error of 0.58 units and a likeness of 0.96, against at most 0.72 in the other soundtracks, backward and shuffled[@11]. Texts common to many files were sought in 579 soundtracks, and [[test-log-files#which-other-soundtracks-hide-files-read-as-locus-is-read|found at ten places]], all in LOCUS 2, 6 and 11.

::image analysis/locus-page/v5/sentence.png | The sentence in LOCUS 2, drawn as the second height of each character. Letters lie close together, and most spaces and the period stand out. The nearest bytes, read without the text, give "Uioq wsogsmp" for "This program"

LOCUS 2 holds 29 pictures in color, found by this project[@12]: three emblems, very likely those of the game's three sides, GDI, Nod and Scrin, each in nine forms, and two sets of arrow buttons. The first emblem is in the description once for each of the 16 languages and once in the launcher. LOCUS 6 holds the three emblems once more.

::image analysis/mnat-round11/locus2-pictures.png | Pictures recovered from the sound of LOCUS 2 and 6. The three emblems (top) were averaged, the first over 18 copies and the others over two. The arrow buttons (bottom) are shown in four states. Colored specks are bytes that were read wrongly

The launcher also holds three sounds of 0.05, 0.58 and 0.71 seconds, the first at 4:57:30. mnat published them on December 24, 2026, and this project confirmed their places[@12].

::sound analysis/mnat-round11/locus2-three-sounds.mp3 | The three sounds, one after the other. They are noisy because loud and quiet values are easily confused in A-law

### The cuts <span id="the-cuts"></span>

::image analysis/locus-page/v4/cuts.png | The WAV file, drawn to scale, and below it the twelve soundtracks, numbered by video. The game's part consists of the description, the launcher (light) and the game program

The soundtracks are three runs of equal cuts, 4,716,896 values long. LOCUS 2 and LOCUS 0, with which the first and the third run begin, are about 74 values longer. LOCUS 3 is not, so the second run may have begun with a cut that no video plays. mnat proposed the three runs and tested them[@4]: all nine places in `libcef.dll` fit three such runs, whereas none of 20,000 invented sets of nine places fits in more than three.

<details class="data" markdown="1"><summary>The cuts found from the noise alone, without any of the files</summary>

The cuts can also be found without any of the files, once the starting number of the noise is known, which was itself found with the help of `libcef.dll`. [Audacity's noise](#saved-with-audacity) begins afresh every 220,500 values, and its first values then follow from this number alone. The first 150 were calculated for each of the 415 blocks of the WAV file and sought in every soundtrack. The 21 blocks found in LOCUS 3 give value 20,106,942 as its beginning, and 18 of 21 in LOCUS 1 give 24,823,838, which is 4,716,896 later. LOCUS 1 therefore continues where LOCUS 3 ends, at byte 6,527,438 of `libcef.dll`. Each soundtrack is about 14 values, or 0.08 seconds, longer than its cut, so that the join is known only to that precision. In all twelve soundtracks 229 of the 259 blocks were found, at least 17 in each. The twelve beginnings agree to the value with the places found from the files, and no two of the other blocks agreed on a beginning[@13].

::image analysis/locus-page/v5/join.png | The noise at the last block that begins in LOCUS 3 (top) and at the first in LOCUS 1 (bottom), showing only the heights that contain the dither. Of the 60 heights, 59 lie within 4 units of the calculation

</details>

### Saved with Audacity

The dither identifies the program that saved the WAV file: Audacity, a free sound editor, on Windows. [[programs#audacity|The page on programs]] sets this beside the traces of Audacity in other videos. A computer calculates random numbers one after another from a starting number, so the noise can be calculated again:

- Audacity saves 220,500 values at a time and empties the memory of its noise with each block. Of 499,001 block lengths tested, this one fits best.
- One starting number, 1479098033, predicts the dither of all nine soundtracks from `libcef.dll`, 42,448,938 values. Of these, 83% to 94% are read in the sound as calculated, against 26% to 28%, the level of chance, with the random numbers shifted by one place[@14]. The program `locus_dither.py`, in the box "Check this page", calculates the noise at the beginning of every block and agrees with the sound at 0.938 to 0.957 in the middle case.
- Eight seconds of four videos, rebuilt from the file and the calculated dither, have a likeness of 0.996 to 0.997 to the sound. Without dither it is 0.83 to 0.89, and with other starting numbers at most 0.86[@15].
- The same sequence runs on through the three soundtracks of the game, so that all twelve are cuts from one WAV file.

SoX and FFmpeg, two other sound programs, use other blocks and another rule. A modified version of Audacity cannot be excluded. The random numbers follow the rule of Microsoft's C library, which indicates Windows. The versions 2.0.6 to 2.1.2 cannot be distinguished.

<details class="data" markdown="1"><summary>How Audacity's noise was calculated <span id="fold-audacity-s-rule-a-test-on-a-table-that-needs-no-copy-of-any"></span></summary>

In Audacity's rule two random numbers are drawn for each value of the WAV file, from its beginning on. The generator multiplies its last state by 214,013, adds 2,531,011 and keeps the lowest 32 bits; bits 16 to 30 give the random number, divided by 32,767. The two are added and 1 is subtracted. To the value of the file are added its last five rounding errors, times 2.033, −2.165, 1.959, −1.590 and 0.6149, the newest first. The sum and the random part are rounded together to the new value. The sum less the new value is the next rounding error. At the start of each block the five errors are 0, while the random numbers run on.

In four soundtracks the sound repeats itself roughly at a fixed distance, as a table with records of one length does. The records are 10 bytes long in LOCUS 6, 24 in LOCUS 11, 28 in LOCUS 4 and 38 in LOCUS 13. [[test-log-files#do-other-soundtracks-hold-the-rows-of-a-picture|The search that found them]] looked for pictures and found none in LOCUS.

The dither can be tested on a table that is calculated and not taken from a file. Many programs contain a table of 1,024 bytes for CRC-32, a sum by which errors in a file are detected. It follows from a published formula (constant EDB88320, hexadecimal; four bytes to a number, the lowest first). Its first 192 bytes were found at [2:07:27 of LOCUS 6](/wiki/sound-viewer#series/locus-6&t=7646&s=8&f=0-200), at a likeness of 0.971. The other 832 must then follow at 7,648.330 seconds, and stand there at 0.974; the best other place in ten minutes has 0.430. The dither of 896 of these bytes, calculated in steps of 64, has a likeness of 0.930 ([[test-log-files#does-the-likeness-of-the-noise-in-locus-6-depend-on-the-random-starting-memories|0.881 to 0.994]] with other random memories), and with 20 other starting numbers at most 0.115[@16].

::image analysis/locus-page/v4/table-steps.png | Six bytes of the table, numbers 773 to 778 counted from 1. Every number down to the rings was calculated from the formula, Audacity's rule and the starting number
::sound analysis/locus-page/v4/table.mp3 | LOCUS 6 from 2:07:25. The table begins after 2.3 seconds, lasts 5.7 seconds and cannot be told from the rest by ear

The slowing left a trace as well. The sound falls by 3 dB at 171.07 Hz, where the resampler in Audacity, libsoxr, predicts 171.0 Hz. SoX has the same rule. The test log describes [[test-log-files#which-program-saved-the-wav-file-heard-in-locus|how the program and its kind of noise were found]].

</details>

<details class="data" markdown="1"><summary>Commands to repeat the work</summary>

The commands need ffmpeg and are run from the project folder. `VIDEOS` is `archive-org/unfavorablesemicircle_201912/youtube2` ([[repeat|Repeating the work]] explains where it is), `PY` a Python with numpy, scipy and Pillow, and `WORK` an empty folder. They read the icon, find the place of a soundtrack in the WAV file, and measure the shape. The commands for the other results stand in the citations.

```
ffmpeg -nostdin -i "VIDEOS/LOCUS 2.webm" -vn -ar 1440 -f f32le WORK/s2.f32
PY -B analysis/fresh-reader/locus_files_by_hand.py WORK icon WORK/icon.png
PY -B analysis/fresh-reader/locus_files_by_hand.py WORK cuts 2
PY -B analysis/locus-page/check.py WORK
```

`libcef.dll` is not kept here; [a list](/wiki/file/analysis/locus-cef/files.txt) gives its address on Epic's server and its checksum.

</details>

## Open questions

- What the piece represents, and what gave it [its inner grid](#not-explained).
- Why these files were chosen. [[season-15-files|Season 15]] also plays files of Epic, but its Unreal Engine is widely used and shows no common maker.
- What the 1,030,144 values before `libcef.dll` are. By mnat's length of the game program they are exactly 2,012 × 512, and the parts of a Windows program are stored in units of 512 bytes, so that they may be one more program. Chance gives this once in 512, and it was noticed afterward.
- Why the random numbers start from 1479098033. Read as a clock it is November 14, 2016, two days before LOCUS 0. This may be chance: [[test-log-files#is-the-starting-number-of-locuss-wav-file-a-clock-reading|no ordinary use of Audacity]] leaves a clock reading there.
- What the dots and the six black stretches are for.

## Contributors <span id="community-work"></span><span id="who-found-what"></span>

| Date | Person | Finding |
| --- | --- | --- |
| November 24, 2016 | Tomas F | A [flat composite](http://tomasf.se/projects/semi/LOCUS_composite.png) of the series |
| February 4, 2017 | Tomas F | The [3D shape](http://tomasf.se/projects/semi/LOCUS_composite3D.stl), with a [video](http://tomasf.se/projects/semi/LOCUS_composite3D_recording.mp4) of it; both files are very large |
| March 2, 2017, at the latest | unfavorablist, hellajt | The sound, sped up to the length of [[fond|FOND]] or [[max-tend|MAX TEND]], [resembles a data transmission](https://web.archive.org/web/20170313223325/http://www.unfavorablesemicircle.com:80/wiki/LOCUS) |
| November 13, 2025, at the latest | ben's fractals | Sped up about 20 times ([recording](https://github.com/ufscwiki/Unfavorable-Semicircle-Wiki/tree/master/docs/locus0speedup20.wav)), it is static without its high frequencies, and [seems to contain something encoded](https://github.com/ufscwiki/Unfavorable-Semicircle-Wiki/commit/e7d8ec8) |
| December 23, 2026 | This project | The mirrors, the squares and their order, `libcef.dll`, the title of the game, Audacity |
| December 24, 2026 | mnat | First publication of the files, [[investigation|found independently]]: launcher and program of *Command & Conquer 3*, three sounds, and Epic's `libcef.dll`, with the comparison of the two game files |
| December 25, 2026 | mnat | Blender's Mirror, the counts of that comparison, and the three runs of cuts |
| December 25, 2026 | This project | The icons and arrow buttons |

[The complete 3D composite](/3d#all/locus@solid) opens in this wiki's viewer, and [[video-scopes|video scopes]] has graphs of the colors.

<details class="data" markdown="1"><summary>Other reports on the sound, and the flat picture of LOCUS 0</summary>

vantjac's viewer also [shows the shape](http://vanjac.github.io/sketches/ufsc3d/); it is not dated. The sound was compared to a rock tumbler. ben's fractals found it very similar to [[brine|BRINE]]'s, and believed that of [[574016]] to be the same recording. They also reported a voice in static that is panned about 40% to the left. This [[test-log-files#is-a-better-copy-of-any-video-already-held|very likely describes BRINE]], since all LOCUS videos have one channel of sound.

hellajt and ShadowMorphyn made flat composites of LOCUS 0, the latter at widths of [768](https://www.unfavorablesemicircle.com/LOCUS0_768.png) and [1,080](https://www.unfavorablesemicircle.com/LOCUS0_1080.png). They show only bands, because a list of points has no row length.

::composite series/locus-0@768 | Composite of LOCUS 0 with 768 colors to a row

</details>

## Publication <span id="reuse-in-root"></span>

A copy of the channel page of January 21, 2017, lists LOCUS 0 to 6 between numbers 22 and 31 of the series [[brother|BROTHER]]. [[root|ROOT]], posted on January 1, 2019, on the disputed [[third-channel|third channel]], is a copy of LOCUS 12. The colors agree to 0.3 levels, and the black frames fall at the same 12,493 places. Its sound [[test-log-soundtracks#was-roots-sound-made-from-a-youtube-copy-of-locus-12|comes from YouTube's WebM copy]], which was open to anybody.

<details class="data" markdown="1"><summary>Dates, name and copies of the series <span id="fold-the-first-and-last-day-the-name-and-the-sixteen-videos-on-yo"></span></summary>

The community's page dates LOCUS 0 to October 16, but a copy of the channel page of November 12, 2016, lists no LOCUS video. The same page says that LOCUS 0 came about three hours after BROTHER 22, which could not be checked, and LOCUS 15 the day before the video [[crimp|CRIMP]]. In mathematics, a locus is a set of points that satisfy a condition. The creator has not confirmed this meaning.

Copies on YouTube: [0](https://youtu.be/DdUGUsoBD8o), [1](https://youtu.be/Ops6Uug6P5c), [2](https://youtu.be/P7AJOCrJJMc), [3](https://youtu.be/sQApUD4U2Hc), [4](https://youtu.be/cAXosCSUYeA), [5](https://youtu.be/G13-2-LBIzA), [6](https://youtu.be/npzdVfviGQI), [7](https://youtu.be/NmX0v3bH164), [8](https://youtu.be/348x0zlo9wI), [9](https://youtu.be/TsJ5GuD50o8), [10](https://youtu.be/KsLb7hqz7kU), [11](https://youtu.be/8RI-9rWkqUs), [12](https://youtu.be/PZOFovTHi3c), [13](https://youtu.be/Y8Kvt3eqbVE), [14](https://youtu.be/c0ndu7bz8Xs), [15](https://youtu.be/8b_8hHdsISU)

</details>

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **Groups of six** were described as one color held. They are the corners of a small square.
- **The sentence in LOCUS 2** was said to reach 0.78 in the controls. That figure belongs to another sentence; here it is 0.72.
- **The title of the game** was said to stand at two places in LOCUS 2, without the file. Both are in the launcher.
- **mnat's comparison** covers two of the three files of the game, not all.

</details>
