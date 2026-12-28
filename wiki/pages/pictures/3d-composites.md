---
title: Composites in 3D
finds: [point cloud, point clouds]
names: [3d composite, 3d shapes, 3d models, 3d pictures]
order: 4
tags: [3D shape, Blender, found by the community, method]
summary: "A 3D composite uses the red, green and blue of each frame as a position in space. Thirteen videos or series are known to hold a shape; in eleven of them the positions show it, in SLIM the connections between the faces, and in FOND the order of the list. Eleven of the thirteen lists have the order of the 3D program Blender."
sources: [3D_Composite]
evidence:
  - analysis/3d-page/return_test.py | looks for corners that return. The later change is at the top
  - analysis/3d-page/return_test.txt | its results
  - analysis/3d-page/return_test-first.txt | the first run, with the earlier score
  - analysis/3d-page/v2/example.py | the three frames and their positions
  - analysis/3d-page/v2/example.txt | its results
  - analysis/3d-page/v2/gradient.py | the comparison of a shape with a gradient, on 158 lists and a control
  - analysis/3d-page/v2/gradient.txt | its results
  - analysis/3d-page/v2/claims.tsv | the statements of this page and of the page on the programs, each with its check
  - analysis/3d-page/v2/versions.py | draws the small picture of HARVEST
  - analysis/3d-page/pictures.py | draws the other small pictures, the four clouds and two 3D views
  - analysis/3d-page/near.txt | distances from one entry to the next
  - analysis/point-order/CHECKS.txt | the test of the order by boxes, with its limits
  - analysis/point-order/results/others.txt | the same test on 181 other lists of colors
  - analysis/turned-shapes/CHECKS.txt | the search for shapes sent more than once
  - analysis/shapes-pages/measure.py | measures all the shapes in one way
  - analysis/shapes-pages/measure.txt | its results
  - analysis/shapes-pages/figure.py | draws the comparison and the shapes at one scale
  - analysis/shorter-pages/shapes.py | draws the four orders
  - analysis/shapes-pages/breadth_shells.txt | the shells and the rings of BREADTH
  - analysis/shape-views/after2.txt | the discs of BREADTH, measured
  - analysis/turnable/models.py | makes the view of the arrows
  - analysis/stem-blender/CHECKS.txt | STEM's discs compared with Blender
  - analysis/slim-order/CHECKS.txt | the groups of LOCUS, SLIM and BREADTH
  - analysis/slim-mesh/CHECKS.txt | the surface of SLIM, read from its connections
  - analysis/slim-page/surface_figures.py | draws SLIM's colors beside its surface, its small picture, and the new line under one of the four clouds
  - analysis/diagonal-mesh/CHECKS.txt | the partners and the two passes of DIAGONAL
  - analysis/blender-steps/CHECKS.txt | POINT, STEM's ball and LOCUS's clumps against Blender
  - analysis/blender-real/CHECKS.txt | Remesh run in Blender
  - analysis/blender-versions/CHECKS.txt | the versions of Blender compared
  - viewer/web/cloud.js | draws the points and faces of the viewer
  - viewer/clouds.py | prepares the list of shapes that the viewer offers
  - tools/model.py | saves a drawing of points and lines for the viewer
  - analysis/harvest-bands/CHECKS.txt | the dark bands of HARVEST
  - analysis/moth-page | the order of MOTH
---

Every color on a screen is stored as three numbers from 0 to 255, the amounts of red, green and blue. An ordinary [[composites|composite]] uses them as a color. A **3D composite** uses them as a position, in which red gives the distance across, green the height, and blue the nearness. The points together are called a **cloud**.

Thirteen videos or series of Unfavorable Semicircle are known to hold a shape in this form. Most of them send the corners of a 3D model, one after another. What any of the objects represents is unknown.

| Statement | Certainty |
| --- | --- |
| Thirteen lists hold [a shape or flat sheets](#the-known-shapes) | Proven. That DIAGONAL is one joined surface, and the form of FOND: very likely |
| Eleven of the thirteen shapes are visible [when colors are used as positions](#reading-a-shape-from-positions). That of SLIM is read from [its connections](#connections), and that of FOND from [directions and order](#fond-directions) | Proven for SLIM, very likely for FOND |
| [Smooth change alone](#shape-or-gradient) shows no shape | Proven by a counterexample |
| Eleven of the lists were made [with the program Blender](#the-program) | Proven for BREADTH, very likely for nine, likely for DUAL |
| Subject of the objects | Unknown |

The words of certainty are [[how-this-project-works#degrees-of-certainty|defined here]].

## From colors to points <span id="from-colours-to-points"></span>

Each frame becomes one point. The example is taken from [[breadth|BREADTH]], a series of two videos in which every frame is close to one plain color. Three frames of the first video, BREADTH 0, are used:

::image analysis/3d-page/v2/frames.png | Three frames of BREADTH 0, enlarged from 50 × 50 pixels, with their times and their average red, green and blue. The small dots are not part of the shape

One step of a color is called a **level** and is the unit of distance. The middle of BREADTH's cloud is at red 110, green 107, blue 109. The distance of a point from it follows from the three differences. For frame 300,030 they are 55, −67 and −11, and the square root of 55² + 67² + 11² is 87.4[@1].

| Frame | Across (red) | Up (green) | Near (blue) | From the middle | Position in the shape |
| --- | --- | --- | --- | --- | --- |
| 384,468 | 98 | 119 | 108 | 17.0 levels | Inner ball |
| 605,412 | 72 | 131 | 88 | 49.6 levels | Middle, hollow ball |
| 300,030 | 165 | 40 | 98 | 87.4 levels | Outer, hollow ball |

All 1,577,142 frames of both videos, placed in this way, give a dense ball inside two hollow ones. Within 30 levels of the middle lie 90.8% of them, from 40 to 60 levels 4.1%, and from 78 to 95 levels 4.3%.

::cloud models/colour-position@-0.5,0.35 | The three frames at their positions, with the path from black to the green one, which is 72 across, 131 up and 88 near. The button "BREADTH 0 after 2:23:40" adds the video, thinned. The earlier part is left out because [[breadth#the-mixed-first-part|its hues were replaced]]. The colors were lightened by this project

## Telling a shape from a gradient <span id="shape-or-gradient"></span>

A cloud alone does not show a shape, because any list of colors gives one:

::image analysis/slim-page/four-clouds.png | The colors of three videos as points in space. The upper row shows BREADTH, and beside it the same reds, greens and blues, each shuffled among the frames by this project, after which the balls disappear. The lower row shows [[lock|LOCK]], a flat picture, and SLIM 0, which contains a surface that its colors do not show. Each point has its own color, lightened | 3D: models/four-clouds@-0.35,0.25,1.7

Smooth change does not show a shape either. A **gradient** is a list in which each color is close to the one before, as in a picture that fades from one color to another. Drawn in space it gives a clean curve or sheet, which can look like an object. The list of a model is smooth too, because neighboring faces are close together. Two measurements were therefore compared on 158 lists of colors and on a gradient calculated by this project:

- **Smoothness** is the average distance from one entry to the next, divided by that between two random entries. 0 is a perfect gradient, 1 a list without order.
- **Return** shows whether a list goes around faces. In six entries that draw one four-cornered face, the fourth repeats the third and the sixth repeats the first. The score compares these distances with those between the other neighbors. It is 0 for an exact return, and 1 or more where there is none.

| List | Smoothness | Return |
| --- | --- | --- |
| [[cullet|CULLET]], a list of faces | 0.026 | 0.13 |
| [[point|POINT]], a list of faces | 0.022 | 0.01 |
| The calculated gradient (control) | 0.016 | 3.24 |
| [[lock|LOCK]], a flat picture | 0.822 | 1.10 |
| [[slim|SLIM 1]], a surface sent with unrelated colors | 0.980 | 0.99 |

::image analysis/3d-page/v2/gradient.png | Test of smooth lists for faces. The upper part shows twelve entries of CULLET (from 1:43:48) and of the calculated gradient, joined in the order sent, of which those of CULLET draw two faces that share a side. In the lower part each dot is one list, with its smoothness across and its return upward. Lists with six entries to a face are orange, and other lists that contain a shape are blue. Lists without a known shape, and HARVEST as a whole picture, are gray. Ten lists with a return above 3.4 are not drawn

Smoothness does not separate the two kinds, since the gradient is smoother than CULLET, but the return does. None of the 38 lists without a known list of faces scores below 0.97[@2]. A low score shows a list of faces, but a high score does not exclude one. The faces of LOCUS and STEM are about as small as the errors of the video, and FEND, SLIM, DUAL and DIAGONAL send three corners instead of six entries. Such lists were recognized by the three other tests in the next section.

<details class="data" markdown="1"><summary>How the 158 lists were compared, and what the comparison cannot show</summary>

- The lists are the average colors of the frames of the videos held here, one list for each video of 6,000 frames or more, and POINT's colors. Of these, 38 have no known list of corners, among which HARVEST counts as a whole picture. Their lowest return is 0.966, in CLEAN 6.
- Several of the 38 are smooth as well: five have a smoothness under 0.05 and eight under 0.2. Most of these hold one color for many frames.
- The gradient is a slow curve through the colors, rounded to whole levels and with small errors added. It was made for this comparison.
- The return score had been defined earlier, whereas the comparison with smoothness was made for this page, after the shapes were known. It illustrates the difference and is not a new test of any shape.
- In FOND the same color stands several times in a row, which makes the score meaningless there.

::evidence analysis/3d-page/v2/gradient.txt | the two measurements for every list

</details>

## Reading a shape from positions <span id="shape-picture-and-noise"></span><span id="from-points-to-faces-rings-and-boxes"></span><span id="shared-traits-and-what-they-show"></span><span id="three-limits-of-a-plain-3d-composite"></span>

The order of the list shows which points belong together. Joined in the order sent, the points draw rings, discs, faces and boxes:

::image analysis/shorter-pages/orders.png | Points of four lists, joined or colored in the order sent, beginning with purple. BREADTH is represented by 88 frames, slightly more than one ring, STEM by a quarter of a disc, and CULLET by 64 faces of its rough surface. DUAL is shown whole, with its eight boxes pulled apart and numbered. The colors were added by this project | 3D: models/list-orders@0,0,1.8

Four tests look for such regularities: returning corners, edges shared by two faces, an order by boxes, and turned copies[@3, 4]. An ordinary picture has no reason to pass any of them.

<details class="data" markdown="1"><summary>The four tests, with their scales and results</summary>

A face with corners 1, 2, 3 and 4 is often written as two triangles: 1, 2, 3 and 3, 4, 1. Tests 1 and 3 were also run on other videos, for comparison.

| Test and scale | Lists of a model | Pictures and other lists |
| --- | --- | --- |
| **1. Returning corners.** In the six corners of two triangles, the fourth repeats the third, and the sixth the first. The score is the distance within the worse of these two pairs, divided by that between the other neighbors. 0 is an exact return. 1 or more is none | [[point|POINT]] 0.01, the first 42 frames of [[stem|STEM]], which draw seven large squares, 0.02, [[cullet|CULLET]] 0.13 | LOCK 1.10, [[harvest|HARVEST]], whole picture, 1.05. The lowest of 138 videos is 0.97 |
| **2. Shared edges.** If all faces are listed the same way around, two neighbors run along their common edge in opposite directions. The scale is the share of edges that do so | BREADTH 1: 97.7% (8,484 of 8,687). [[diagonal|DIAGONAL]]: 86% (56 of 65) | Chance gives 50% |
| **3. [Order by boxes](#order-by-boxes).** The scale is the share of random pairs of points in the wrong order. The criterion, set beforehand, is 10% at most | [[fend|FEND]] 1.0%, [[dual|DUAL]] 2.6%, [[locus|LOCUS]] 3.3% | LOCK 44%. The lowest of 125 videos without a known shape is 30%. A shuffled list gives 50% |
| **4. [Turned copies](#turns-and-mirrors).** Distances between points survive a turn. The scale is the agreement of these distances between two stretches of a video, where 1 is identical | STEM, one round and the next: 0.976 to 0.978 | At most 0.793 between STEM and itself, moved by 579 other distances |

- Test 1 needs faces larger than the noise of the video. The small squares of STEM give 0.89 and those of LOCUS 0.93 to 1.13, although finer measurements on the pages of [[stem#the-squares|STEM]] and [[locus#from-frames-to-points|LOCUS]] show that both are lists of squares.
- SLIM fails tests 1 and 3. Test 1 looks for six entries a face, and SLIM sends three. Test 3 uses the colors as positions, and in SLIM they are not the positions of the surface. It passes test 2, with 763 of 850 shared edges, and test 4.
- DIAGONAL passes test 2. It fails test 3 with 42%, and each of its [two passes](#connections), taken alone, with 39 and 38%.

</details>

<details class="data" markdown="1"><summary>Which test was too weak, and why test 1 was changed <span id="fold-a-weaker-test-which-ordinary-pictures-can-pass-and-a-change"></span></summary>

- Shuffling red, green and blue separately destroys BREADTH's balls, but changes an ordinary picture too. In [[jalvinsach#the-cube-in-3d|JALVINSACH]], whose cloud is a cube, 49% of the points lie on the cube's edges after the shuffle and 42% before (measured in the left half of the picture). The cube therefore comes from the choice of colors and not from an object.
- The first version of test 1 averaged the two pairs. Ten ordinary videos, among them [[azo|AZO]], [[run|RUN]] and [[node|NODE]], then scored 0.48 to 0.62, because one frame in six repeats in them, as when 25 frames a second are saved at 30. A return needs both pairs, so the worse one now counts. The 138 videos include the lists of DUAL, FEND, DIAGONAL, SLIM and BREADTH, which lack the complete group of six.

</details>

### Corners of faces <span id="faces-from-six-frames"></span><span id="groups-of-five-or-six-frames"></span>

In CULLET, STEM, LOCUS and POINT, six entries draw one face with four corners, in the order 1, 2, 3, 3, 4 and 1. An **entry** is one item of the list, so a color held for several frames counts once. The six are very likely two triangles that share an edge. BREADTH has the same groups with some entries left out. FEND and SLIM send only three corners of each small square. DUAL and DIAGONAL send triangles. When the corners are joined, a cloud becomes a surface:

::cloud models/cullet-drum@-0.62,0.42,1.3 | One of CULLET's 36 parts, 55,296 frames, enlarged. It is shown first as points, with the first 64 faces outlined. "All faces, as sent" fills the 9,216 faces. "Smoothed", the colors and the shading are by this project

<details class="data" markdown="1"><summary>How six colors for one face were recognized <span id="fold-two-triangles-or-a-closed-outline-the-measurements-and-the-g"></span></summary>

The alternative explanation of the six entries is a closed outline, 1, 2, 3, 4, 1, in which a change from 25 to 30 frames a second repeats one entry. A change of speed, however, repeats the whole frame with its stray dots, and in CULLET, STEM and LOCUS [[test-log-files#which-repeats-are-a-change-of-speed|the dots are new]], so it would have to come before the dots were drawn. This explanation is further weakened by CULLET, whose soundtrack [[cullet#what-the-text-proves|holds the same list as text]] with the same repeats, and by POINT, which holds each color for three frames. Two triangles are therefore very likely, also for STEM and LOCUS, which have the same pattern. Either way, six entries are one face.

The average distance, in levels, between frames of a group:

| Frames compared | STEM, seven large squares | STEM, the rest | CULLET |
| --- | --- | --- | --- |
| 1 and 2 | 107.7 | 0.64 | 2.31 |
| 2 and 3 | 108.1 | 0.64 | 2.29 |
| **3 and 4** | **0.1** | **0.21** | **0.22** |
| 4 and 5 | 108.9 | 0.63 | 2.28 |
| 5 and 6 | 108.7 | 0.62 | 2.29 |
| **1 and 6** | **1.8** | 0.57 | **0.30** |

In the rest of STEM the squares are hardly larger than the noise, so the return to corner 1 does not show there.

The squares of LOCUS are about 1.0 level a side, less than the error of a single frame. Compared between the eight copies, which removes the errors, frames 3 and 4 are 0.04 levels apart and frames 1 and 6 0.06, and [[locus#from-frames-to-points|other pairs]] 0.21 to 0.39.

BREADTH has the same groups, incompletely sent: 90 frames cover 102 entries, [[breadth#from-colours-to-rings|left out at even intervals]].

FEND sends corners 2, 3 and 1 of [[fend#layout-of-the-series|a small square]]. SLIM sends [[slim#the-surface|the same three]], one corner and its two neighbors. DUAL sends each point of [[dual#the-triangles|a triangle]] as two frames.

<span id="the-number-16"></span>The number 16 occurs in BREADTH, STEM and CULLET, as steps of a turn or as rows of squares. It does not connect them, because repeated halving gives powers of two, and 16 is Blender's default for a full turn.

</details>

### Turns and mirrors

Three series send one shape several times, turned or mirrored. STEM sends its shape 3.4 times and turns it each time. The series LOCUS consists of eight copies of one piece, reflected in three mirrors, each copy in two videos. SLIM [[slim#rounds|sends one list about six times]], with new colors in each of the first five rounds. STEM's copies hide the shape until the turn is undone:

::cloud models/stem-turned-back@-0.62,0.42,1.2 | STEM, enlarged 5.2 times and thinned. Two rounds are shown first as sent. "Round 2, turned back" lays the second on the first, after a turn of 91 degrees. "Average of three rounds" shows the discs, colored by this project

<details class="data" markdown="1"><summary>The search for turned copies</summary>

A search through 377 lists of colors found only [[stem#the-rounds|STEM]], [[slim#one-shape-in-two-videos|SLIM 0 and 3]], and LOCUS. [[test-log-colours#is-stems-shape-breadths-and-is-any-other-shape-sent-again-turned|The search]] could miss copies shorter than 1/64 of a video, and copies whose points stand elsewhere, as in SLIM 1 and 2. SLIM 3 and STEM's third round are turned by nearly the same angle, 51 to 53 and about 51 degrees, but about different axes. STEM is [[stem#comparison-with-breadth|not the same object as BREADTH]].

</details>

### Order by boxes <span id="the-order-of-the-points-in-dual-locus-and-fend"></span><span id="three-were-probably-made-the-same-way"></span>

Some lists are sorted by boxes, which is the order of [Remesh](https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/remesh.html), a tool of the 3D program [Blender](https://www.blender.org) that builds a surface anew from small squares. It encloses the object in a cube and halves the cube again and again. All points in one box therefore come before those in the next:

::cloud models/dual-boxes@-0.5,0.35 | DUAL, with its eight boxes pulled apart and numbered in the order in which they are sent. At most 12,000 points of each box are drawn. The colors were added by this project

The order was found in DUAL, LOCUS, FEND after its first 9%, POINT, the dark bands of HARVEST and, likely, most of STEM's ball. In SLIM it appears on the recovered surface and not in the colors, and in FOND it helped to recover the surface. DIAGONAL lacks it.

<details class="data" markdown="1"><summary>How the order was found in each list</summary>

DUAL, LOCUS and FEND were [[test-log-colours#what-order-are-the-points-of-the-3d-shapes-posted-in|found with test 3]], in which the boxes lie along red, green and blue, or for LOCUS along its mirrors. A later test with tilted boxes added POINT and, likely, most of STEM's ball. The order of SLIM was compared after the surface had been joined.

</details>

## Reading a shape from connections <span id="connections"></span>

A list of faces shows which faces meet, even if its colors give no positions. A corner that belongs to several faces is sent several times, always in the same color. The faces can be joined at such corners. In SLIM this gave a closed surface:

::image analysis/slim-page/colours-surface.png | The corners of SLIM placed by the colors of round 1 (left), and the surface read from its connections, smoothed by this project (right). The added colors show the height on the surface, and on the left they are mixed | 3D: models/slim-colours-surface@0,0,1.8

1. **Equal entries are found.** Two entries with one color can be one corner, or agree by chance. SLIM sends its list about six times, mostly with new colors, and chance pairs hardly ever agree every time. In this comparison 22,610 pairs passed, and 234 when the rounds were shifted against each other.
2. **The faces are joined.** SLIM leaves out the fourth corner of each square. Its groups of three looked like separate triangles until that corner was added.
3. **The result is tested.** A false surface does not close, whereas SLIM's has no open side in 4,710 squares. It also follows the order of Remesh, which was not used to join the largest piece of 2,256.

[[slim#the-surface|SLIM's page]] follows one corner through the procedure. The method gives the form in steps of a grid, not exact places.

<span id="fond-directions"></span>In FOND the colors give only directions, because their brightness was changed. The place of each square in the list gives the box in which it lies, and the box gives the missing distance. [[fond#the-surface|FOND's page]] describes the calculation. It depends on the order of Remesh and therefore cannot serve as separate evidence for that order, which was tested beforehand on 3,245 squares.

In DIAGONAL the connections show how the list was made, while the shape is read from the positions. The list covers its surface twice in the same order, first with about 2,613 triangles, then with the other 12,087. This is likely a trace of larger faces cut into triangles.

<details class="data" markdown="1"><summary>How DIAGONAL's triangles were tested <span id="fold-diagonal-the-count-of-partners-and-the-two-passes"></span></summary>

- Two triangles that meet run along their common side in opposite directions and are called partners. After subtraction of those expected by chance, 0.63 partners were found for each side. Closed surfaces made by this project and sent through a video give 0.62 and 0.68. Small openings are not excluded.
- Blender's tool [Triangulate](https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/triangulate.html) writes such a list of two passes when it cuts up larger faces: one triangle stays in the place of each face, and the others follow behind all faces. This was seen with four-cornered faces only, and another program may do the same. The larger faces would have 7.6 corners on average.
- Where neighboring points lie closer together than the errors of the video, entries agree without being one corner. The method therefore requires repeats or small errors.
- The test log describes [[test-log-colours#do-diagonals-triangles-join-or-are-they-corners-of-squares-as-in-slim|how this was tested]].

</details>

## The known shapes <span id="the-shapes-held"></span><span id="the-shapes-compared"></span><span id="other-shapes"></span>

A **face** is a small flat piece of a model's surface, with three or more corners. To **subdivide** it is to cut it into smaller ones and round the result. To **extrude** it is to pull it out to a thickness. The colors of the small pictures were added by this project and show the order of sending, from purple to yellow, except that POINT and SLIM are drawn as shaded faces, and FOND in one color. "Turn" opens the 3D viewer.

| Series | What is sent | Form | What is proven | Program |
| --- | --- | --- | --- | --- |
| [[breadth|BREADTH]] ([turn](/3d#all/breadth))<br>[<img src="/wiki/file/analysis/3d-page/thumbs/breadth.png" alt="A dense ball inside two hollow balls of dots" width="150" height="150" loading="lazy">](/wiki/file/analysis/3d-page/thumbs/breadth.png) | About 298,000 four-cornered faces; of every 102 entries 90 were sent | A ball inside two hollow balls. Three flat discs were added to it | The faces and the steps from a cube. The discs [[breadth#the-mixed-first-part|come from a second picture]], whose hues replaced those of the first 16% of the list | Blender, in [[breadth#the-steps-in-blender|nine steps]]: proven |
| [[stem|STEM]] ([turn](/3d#models/stem-parts))<br>[<img src="/wiki/file/analysis/3d-page/thumbs/stem.png" alt="A ball crossed by discs, with a lump at one side" width="150" height="150" loading="lazy">](/wiki/file/analysis/3d-page/thumbs/stem.png) | 49,032 small squares, sent 3.4 times, turned each time | Eight flat discs, a ball and a lump | The turns. The squares: very likely | Blender. Discs: [[stem#the-discs-and-blender|subdivided and extruded]], very likely. Most of the ball: [[stem#the-rest-of-the-ball|Remesh]], likely. Lump: unknown |
| [[cullet|CULLET]] ([turn](/3d#models/cullet-surface-smooth@-0.62,0.42,1.8))<br>[<img src="/wiki/file/analysis/3d-page/thumbs/cullet.png" alt="A long rough object of several parts" width="150" height="150" loading="lazy">](/wiki/file/analysis/3d-page/thumbs/cullet.png) | 86,880 four-cornered faces, and the same list as text in the sound | A rough object, likely of 36 parts: blocks, drums, rods, boxes and others | The faces and their joining into surfaces | [[cullet#it-was-very-probably-made-in-blender|Blender]], from simple shapes: very likely |
| [[fend|FEND]] ([turn](/3d#all/fend))<br>[<img src="/wiki/file/analysis/3d-page/thumbs/fend.png" alt="A flat plate, its right side incomplete" width="150" height="150" loading="lazy">](/wiki/file/analysis/3d-page/thumbs/fend.png) | Three small pictures (charts), then 303,930 small squares, three corners each | A flat plate from which one form stands out; it stops at 55% | The third chart and the list show the same form | Blender's [[fend#the-program|Remesh]], applied to the third chart: very likely |
| [[dual|DUAL]] ([turn](/3d#all/dual@3.14,0,1.3@solid))<br>[<img src="/wiki/file/analysis/3d-page/thumbs/dual.png" alt="An object with spikes, seen from the front" width="150" height="150" loading="lazy">](/wiki/file/analysis/3d-page/thumbs/dual.png) | 197,120 triangles, each corner sent twice | One closed solid in flat layers | The triangles, the solid and the order by boxes | Blender's [[dual#blender|Remesh and Un-Subdivide]]: likely, with two criteria not met |
| [[locus|LOCUS]] ([turn](/3d#models/locus-piece@-0.35,0.3,1.7))<br>[<img src="/wiki/file/analysis/3d-page/thumbs/locus.png" alt="A lumpy pyramid" width="150" height="150" loading="lazy">](/wiki/file/analysis/3d-page/thumbs/locus.png) | 262,050 small squares, sent eight times | One solid, lumpy piece (shown), reflected in three mirrors | The squares, the mirrors and the order of Remesh | Blender's Remesh, then [[locus#the-eight-copies|Mirror]]: very likely |
| [[root|ROOT]] ([turn](/3d#one-offs/root))<br>[<img src="/wiki/file/analysis/3d-page/thumbs/root.png" alt="Half of the pyramid of LOCUS" width="150" height="150" loading="lazy">](/wiki/file/analysis/3d-page/thumbs/root.png) | 131,025 squares | Half of one copy of LOCUS's piece | [[root|A copy of the video LOCUS 12]] | That of LOCUS |
| [[slim|SLIM]] ([turn](/3d#models/slim-surface))<br>[<img src="/wiki/file/analysis/slim-page/surface-thumb.png" alt="A closed surface with several rounded lobes and thin parts" width="150" height="150" loading="lazy">](/wiki/file/analysis/slim-page/surface-thumb.png) | 4,710 small squares, three corners each, sent about six times | One closed surface with rounded lobes | The surface, [[slim#the-surface|read from its connections]], and the order of Remesh | Blender's Remesh: very likely |
| [[diagonal|DIAGONAL]] ([turn](/3d#one-offs/diagonal@-0.62,0.42@solid))<br>[<img src="/wiki/file/analysis/3d-page/thumbs/diagonal.png" alt="A hollow body with two lobes" width="150" height="150" loading="lazy">](/wiki/file/analysis/3d-page/thumbs/diagonal.png) | [[diagonal#flat-layout-and-groups-of-three|14,700 triangles]] | A hollow body with two lobes | The groups of three, and that the list covers the surface twice. One joined surface: very likely | Unknown |
| [[point|POINT]] ([turn](/3d#models/point-surface@-0.62,0.42,1.7))<br>[<img src="/wiki/file/analysis/3d-page/thumbs/point.png" alt="A rough shell with holes and thin arms" width="150" height="150" loading="lazy">](/wiki/file/analysis/3d-page/thumbs/point.png) | 42,672 small faces, in short clips of 44 colors each | A thin shell with holes, [[point#the-shape|about half of a rough ball]] | The faces and the order of Remesh | Blender's [[point#the-two-tools|Remesh, then two subdivisions]]: very likely |
| [[fond|FOND]] ([turn](/3d#models/fond-closed@-0.62,0.42,1.4))<br>[<img src="/wiki/file/analysis/fond-closed/thumb-fond.png" alt="A body with several flat arms" width="150" height="150" loading="lazy">](/wiki/file/analysis/fond-closed/thumb-fond.png) | 7,600 small squares, mixed with a second pattern; 7,395 were placed | One body with several flat arms | The squares. The order of Remesh, and the large parts of the form: very likely | Blender's [[fond#the-surface|Remesh]]: very likely |
| [[harvest#in-3d|HARVEST]], dark bands ([turn](/3d#models/harvest-bands))<br>[<img src="/wiki/file/analysis/3d-page/v2/thumb-harvest.png" alt="Two flat sheets of small groups of dots, one above the other" width="150" height="150" loading="lazy">](/wiki/file/analysis/3d-page/v2/thumb-harvest.png) | Small squares in rows 630 to 699 of a flat picture; only a part of the list is visible, and [[test-log-pictures#how-large-is-the-list-behind-harvests-dark-bands|how large a part is unknown]] | Two flat sheets, about 2 levels apart | The two sheets and the order box by box. The squares and the order of Remesh: very likely | Blender's Remesh: very likely |
| [[moth|MOTH]] ([turn](/3d#all/moth))<br>[<img src="/wiki/file/analysis/3d-page/thumbs/moth.png" alt="A flat sheet" width="150" height="150" loading="lazy">](/wiki/file/analysis/3d-page/thumbs/moth.png) | [[moth#the-chart|One chart]] of 99 × 99 colors, traversed at five speeds | Four flat sheets, one level apart | The chart, the sheets and the order | Blender, [[moth#origin-of-the-sequence|a grid cut up in three steps]]: very likely |

<details class="data" markdown="1"><summary>Size and noise of each shape</summary>

In the small pictures above, STEM is averaged over three rounds, most clouds are thinned, and the blue of HARVEST's bands is stretched four times. The size is the box that holds the middle 98% of the points, in red, green and blue ([results](/wiki/file/analysis/shapes-pages/measure.txt)). For LOCUS it is the whole averaged piece.

| Video | Size, levels | Noise, levels |
| --- | --- | --- |
| BREADTH | 106 × 105 × 106 | Not measured |
| STEM, one round | 20 × 21 × 22 | About 1.0 |
| CULLET | 185 × 45 × 128 | About 0.3 |
| DUAL | 210 × 207 × 108 | Not measurable from one copy |
| LOCUS, one piece | 116 × 113 × 86 | 1.1 to 1.3 |
| ROOT | 110 × 69 × 81 | 1.5 from LOCUS 12 |
| SLIM, the cloud of its colors | 46 × 74 × 101, two rounds averaged | [[slim#the-slow-wave|A tint]] of 11 to 13% in part of the frames. The surface has no size in levels |
| MOTH | 184 × 192 × 169, and about 1 thick | 1.2 to 2.0 |

[One drawing](/wiki/file/analysis/shapes-pages/compare.png) shows ten of the lists, each as a whole and as a short run of joined points.

</details>

<details class="data" markdown="1"><summary>Nine clouds at their true relative size, to turn</summary>

::cloud models/same-scale@-0.5,0.35,1.2 | Nine clouds, each at its place in the videos, of which STEM and CULLET are shown first. STEM is the small dense cloud, with all its rounds together and a few corners of its seven large squares outside. The colors were added, and at most 14,000 points of each cloud are drawn

</details>

<details class="data" markdown="1"><summary>Other clouds with a form, in which no list of faces is known</summary>

[[jalvinsach|JALVINSACH]] gives the edges of a cube, because each of its three colors is nearly always at 0, about 100 or 255. The top left panel of [[golden|GOLDEN]], a picture, gives straight lines. [[neo|NEO]] and [[azo|AZO]] give small clumps, each [[hidden-text|one letter of a book]]. [[hull|HULL]] is gray and gives a line; its frames, stacked one behind the next, can be drawn as a solid, although it is not shown that one was meant. The [[april-10|April 10 series]] of 2016 lies along a line of grays with a few branches. Its clips are the first 949 pixels of a flat picture, that of [[nil|NIL]] and BRILL.

</details>

A search for further shapes found none. On December 25, 2026, 104 lists of colors were [[test-log-colours#do-other-videos-hold-a-list-of-corners-that-was-not-noticed|searched for lists of corners]], also with the brightness removed and in parts of pictures[@5]. All the known lists were found. A list with squares of about one level, or one that fills only a few rows, could have been missed.

## The program: Blender <span id="the-program"></span><span id="what-follows"></span>

A model can be listed in very many orders, and each program has its own. <span id="order-of-faces"></span><span id="stem-locus-and-slim-against-blender"></span>Eleven of the thirteen lists have an order that Blender writes. The other two are not counted: ROOT is a copy of LOCUS, and DIAGONAL's two passes fit a tool of Blender but were compared with no other program.

FEND shows the relation most directly, because it sends the input of Remesh as well as its result:

::image analysis/fend-page/v2/fend-remesh.png | The third chart of FEND (left), the squares that Blender makes from it, up to where FEND stops, calculated by this project (middle), and the squares that FEND sends (right). The added colors show the place in the list. The lower part compares the number of squares in each of the five boxes that FEND completes | 3D: models/fend-order@0,0,1.8

The page [[programs#blender|Programs that made the videos]] gives the trace, the measured agreement, the control and the alternative programs for each work. <span id="blender-versions"></span><span id="why-later-versions-of-blender-could-be-used"></span><span id="versions-of-blender-used-in-the-tests"></span>It also shows [[programs#later-versions|why later versions of Blender could be used]] for the tests. [[how-it-was-made#3d-shapes|How the videos were made]] gives the steps from a model to a video.

## Making a 3D composite <span id="see-them-for-yourself"></span><span id="tools-for-viewing"></span>

1. **In the browser.** [The 3D viewer](/3d) shows any video held here, clip series such as [[el|EL]] and [[brill|BRILL]], and a picture file from the reader's computer. "Order sent" plays the points in the order of the video. The [[composite-gallery|gallery]] turns two versions together.
2. **As a 3D model.** `python3 shape.py` downloads STEM (73 MB), takes the average color of each frame, writes the faces to `STEM.obj` for any 3D program, and makes tests 1 and 4. [[repeat#a-shape-from-colours|Repeating the results]] gives the program and the expected output.
3. **In Blender.** [[breadth#repeating-the-result|A script]] builds BREADTH in nine steps.

<details class="data" markdown="1"><summary>The buttons under the 3D viewer, with examples</summary>

The address of the page records each choice:

| Button | Effect | Example |
| --- | --- | --- |
| Order sent | Plays the points or faces in the order in which the video sends them | [One drum of CULLET](/3d#models/cullet-surface-smooth@-0.62,0.42,1.1@fit=1@order=48416,9216) |
| Points and distance | Gives a point's frame and color, and the distance between two | |
| Slice | Shows one depth | [DUAL, blue 34 to 40](/3d#all/dual@3.14,0,1.3@slice=blue,37,6) |
| Reduce noise | Averages neighboring points, or turned copies of one shape | [A disc of STEM](/3d#one-offs/stem@0.3,0.4,2.2@order=42,12288@copies) |
| Side by side | Turns two shapes together | [SLIM 0 and SLIM 3](/3d#series/slim-0@-0.62,0.42,1.2@beside=series/slim-3) |

JPEG files and resized pictures blur the colors, which adds a haze of false points.

</details>

## Discovery <span id="discovery-and-earlier-work"></span>

| Date | Who | What |
| --- | --- | --- |
| April 2016 | aeroredbaron | [Suggested](https://www.reddit.com/r/UnfavorableSemicircle/comments/4fvflf/) building LOCK's picture from its frames in another arrangement, "perhaps even in 3D" |
| October 27, 2016 | Baramus | [Asked on Reddit](https://www.reddit.com/r/UnfavorableSemicircle/comments/59ll1h/hey_there_just_wanted_to_contribute_an_idea/) whether anyone had tried a 3D composite |
| February 3, 2017 | dan1601 | [Plotted 574016](https://discord.com/channels/193619269794267137/193619269794267137/276892953232932865), the first video drawn in this way, and [FEND](https://discord.com/channels/193619269794267137/193619269794267137/276895702628564993). At [the suggestion of Salo](https://discord.com/channels/193619269794267137/193619269794267137/276937661552263168) BREADTH [followed](https://discord.com/channels/193619269794267137/193619269794267137/276941009202577409) three hours later, the first shape recognized, with a Matlab script. armsinmotion [shared it](https://www.reddit.com/r/UnfavorableSemicircle/comments/5rsta2/) on the same day, and 4of92000 later [published the code](https://gist.github.com/4of92000/476abaf7192bdfa77401dd988be5f16b) |
| February 3 and 4, 2017 | Tomas F | [Published models](http://tomasf.se/projects/semi/stl.html?path=BREADTH_composite3D.stl) of BREADTH and most of the other shapes known at that time |
| April 2, 2017 | chroma_zone | Wrote a program ["to encode any 3d mesh in a BREADTH-like video"](https://discord.com/channels/193619269794267137/201593678899314688/298159523154362378), and showed a video made from a 3D model with its 3D composite. AIM had [supposed](https://discord.com/channels/193619269794267137/193619269794267137/276982384723755009) on February 3 that the colors are the corners of a 3D model |
| June 12, 2022 | Piecat, inkfish | Piecat proposed to treat FOND's colors "[as vertices of a solid instead of point cloud](https://discord.com/channels/193619269794267137/193619269794267137/985645144558682132)," and inkfish [drew FOND as a mesh](https://discord.com/channels/193619269794267137/193619269794267137/985646565383360512). The order of the corners was not known |
| December 2026 | This project | The faces, the turned copies and the traces of Blender |
| December 25, 2026 | mnat | [Published](https://github.com/MaheshNat/unfavorable-semicircle), [[investigation#mnat|independently]], the order of Remesh in several works. First to give Mirror in LOCUS, the cut grid in MOTH and the surface in FOND; this project confirmed all three |

<details class="data" markdown="1"><summary>Later plots, viewers and models, February 2017 to April 2018</summary>

- The files on Tomas F's site show models of BREADTH, LOCUS, POINT, FEND, SLIM, STEM, JALVINSACH, LOCK, HARVEST, FOND and MUL dated February 3 and 4, 2017. [His viewer](http://tomasf.se/projects/semi/stl.html?path=BREADTH_composite3D.stl) shows one at a time, selected by the name in the address, in the form `NAME_composite3D.stl`. MOTH and DIAGONAL followed on February 14 and March 1.
- By February 19, 2017, the community's page linked [vantjac's viewer](http://vanjac.github.io/sketches/ufsc3d/), which shows color. A [community viewer](https://unfavorablesemicircle.github.io/3d-viewer/) with several modes replaced it there. The member named extra made [one for POINT](https://lorpus.github.io/sketches/ufsc3d/), which no longer opens and of which no working copy was saved.
- On April 30, 2018, javelinRL [posted the 3D composites that were still missing](https://www.reddit.com/r/UnfavorableSemicircle/comments/8g3uu0/all_missing_3d_composites/).
- According to the dates of the community wiki, inkfish had plotted the panels of HARVEST and GOLDEN, and SLIM, by June 11, 2022, N25_CT13 JALVINSACH by April 29, 2024, and ROOT by July 6, 2024, and Lukidot STEM by December 7, 2025.

</details>

## Open questions <span id="what-is-unknown"></span><span id="what-is-not-explained"></span>

| Unknown | What would settle it |
| --- | --- |
| Subject of every object | A model or drawing whose points agree with a shape, or somebody who recognizes one |
| The objects that Remesh was given for [[test-log-colours#which-object-did-blenders-remesh-turn-into-point|POINT]], [[test-log-colours#does-a-solidify-between-two-remeshes-give-locuss-clumps|LOCUS]], DUAL, SLIM, FOND, HARVEST's bands and most of [[test-log-colours#is-the-rest-of-stems-ball-a-remesh-list|STEM's ball]] | An object for which Remesh gives the same list, as FEND's chart does |
| The tool behind STEM's lump, and the program behind DIAGONAL | A tool whose list agrees in order. Less compressed copies would help |
| Meaning of the colors of SLIM, which are not positions on its surface | A rule that gives each corner its color |
| Whether HARVEST's two sheets have a relief | A less compressed copy. Any relief is smaller than about one level |
| Whether the likeness of some clouds to [an arrow](#arrows) is deliberate | A definition set beforehand, and a count in clouds of unrelated pictures |

### Arrows

Several clouds resemble an arrow or an arrowhead from one side. The sign ♐ in the video titles is an archer's arrow, so the resemblance could be deliberate, which has not been tested.

<details class="data" markdown="1"><summary>LOCK, RELOCK, 574016 and RUN as arrows, to turn</summary>

::cloud models/arrows@0,0,1.7 | [[lock|LOCK]], [[relock|RELOCK]], [[574016|574016]] and [[run|RUN]], each turned by this project so that black is at the bottom and white at the top. LOCK, RELOCK and RUN come to a point at black; 574016 is a thin shaft with a barb. RELOCK and RUN were thinned, and all the colors were lightened. tukkek plotted RELOCK from [this side](https://github.com/ufscwiki/Unfavorable-Semicircle-Wiki/blob/11faeac78f2c42f5e60aa6acdebf613c1cdb5f5e/docs/relock.3D.arrow.png)

</details>

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **LOCUS** was described as one color held for six frames. The six are the corners of a small square.
- **Un-Subdivide.** The lists of Blender 2.79b and 4.2.23 were said to differ slightly. At most 0.6% of their places agree.
- **POINT** was listed without a known tool and shown with one color a clip. Its colors follow Remesh, and each clip has 44.
- **CULLET.** Of its 1,318 larger faces, only the 1,309 with four corners have 64 small faces, apart from twelve with 48.
- **SLIM** was described as four clumps under noise, sent as triangles, without a known tool. The clumps belong to the cloud of its colors. The list is a closed surface of squares from Remesh.
- **JALVINSACH.** The figures of 49% and 42% hold for its left half only.
- **The worked example** used frames 20,954 and 97,000 of BREADTH 0. Both lie in the part whose hues were replaced, so their positions do not come from the model. Three frames after that part now serve.
- **HARVEST's dark bands** were missing from the table, which had twelve rows.
- **LOCUS** was said to consist of one piece and seven mirror images. Four of the eight copies are mirrored in the strict sense; three result from two mirrors, which is a turn.
- **LOCUS and Blender.** One section still called the use of Blender likely after the table had been raised to very likely.

</details>
