---
title: STEM
family: 3D shapes
tags: [3D shape, silent, Blender, found by this project, first published by mnat]
summary: "A video of nine hours with slowly changing pastel colors, which are the points of one 3D shape, sent about 3.4 times and turned each time. Its discs were very likely made in the 3D program Blender."
date: 2016-12-07
group: second
state: partly solved
shows: "A 3D shape: flat discs, a ball and a small lump"
channel: "[[second-channel|Second channel]]"
length: "9:15:33"
sources: [STEM]
evidence:
  - analysis/stem-size/lead_check.py | rounds: the distances between points
  - analysis/stem-size/lead_check.txt | its results
  - analysis/stem-size/solid.py | the angle of each round
  - analysis/stem-size/solid.txt | its results
  - analysis/stem-size/shape.txt | the discs, measured
  - analysis/stem-size/squares.txt | the squares, measured
  - analysis/shapes-pages/measure.txt | the distances inside a group
  - analysis/stem-page/v2/checks.py | equal frames, small squares, blocks of the half cube
  - analysis/stem-page/v2/checks.txt | its results
  - analysis/stem-blender/CHECKS.txt | discs: limits, changes, results
  - analysis/stem-blender/run.sh | runs it
  - analysis/stem-blender/lead_check.py | discs: the second test
  - analysis/stem-blender/lead_check.txt | its results
  - analysis/shapes-pages/stem_square.txt | place, size and fit of each disc
  - analysis/dual-faces/claims.txt | the discs against lists written by Blender 2.79b
  - analysis/stem-ball/CHECKS.txt | half cube: limits, changes, results
  - analysis/stem-ball/test.txt | the half cube against its rivals
  - analysis/stem-ball/lead_units.txt | the repeated blocks
  - analysis/stem-rings/CHECKS.txt | five rings: limits, and the controls at which the test stopped
  - analysis/blender-steps/CHECKS.txt | rest of the ball, version of the cube: limits, changes, results
  - analysis/blender-steps/tree.txt | boxes with unequal sides
  - analysis/blender-steps/treefit.txt | the finer fit and the smooth paths
  - analysis/blender-steps/last_checks.txt | the controls made with Blender 2.79b
  - analysis/blender-steps/cube_version.txt | the half cube with both lists of the cube
  - analysis/blender-versions/stem_cube.txt | its first 192 squares with both lists
  - analysis/blender-versions/CHECKS.txt | which versions can stand for one another
  - analysis/blender-versions/subdivision.txt | subdivision in five versions
  - analysis/blender-versions/remesh_unsubdivide.txt | Remesh in three versions
  - analysis/turned-shapes/inside_compare.txt | STEM's discs beside BREADTH's
  - analysis/turned-shapes/order.txt | the search for them in BREADTH
  - analysis/three-d-figures/stem.py | makes seven of the 3D views, among them the first
  - analysis/stem-page/v2/draw.py | draws the half cube and the distances
  - analysis/stem-page/draw.py | draws the two cubes, the ball and the 3D view of the parts in their places
  - analysis/stem-size/draw_turns.py | draws the 3D view of the rounds
  - analysis/stem-size/draw_squares.py | draws the squares
---
STEM is a video of 9 hours 15 minutes 33 seconds, posted on December 7, 2016. Every frame is close to one plain color, and the sound is silent. When the red, green and blue of each frame are used as a [[3d-composites|position in space]], the video draws one 3D shape about 3.4 times, turned to a new angle each time. This project found the turns, and with them the shape, on December 23, 2026.

::cloud models/stem-rounds@0.12,0.1,2.7 | Three-dimensional shape obtained from the video STEM by using the color of each frame as the coordinates of a point, averaged after the turns were undone by this project in December 2026. Three discs are seen nearly edge-on. The button "All rounds, as sent" adds the points before this step, with one color for each pass through the shape, in which the turned copies hide each other. The colors were added by this project

<span id="fold-3d-view-the-shape-to-turn-with-a-button-for-each-part-loads"></span>The shape is a list of 49,032 small squares, which form eight flat discs, a ball and a lump. The discs and the first part of the ball, 40.8% of the list, can be calculated square by square and were very likely made in the 3D program Blender. The rest of the ball, 40.4%, was likely also made with a Blender tool, from an unknown object. The origin of the lump, and what the whole represents, are unknown.

The words of certainty have [[how-this-project-works#degrees-of-certainty|fixed meanings]].

| Statement | Certainty |
| --- | --- |
| The colors are the points of [one 3D shape](#the-rounds), sent about 3.4 times and turned each time | Proven |
| Six frames draw [one small square](#the-squares) | Very likely |
| Seven discs are [a square, subdivided and extruded in Blender](#the-discs-and-blender), and disc 4 is [such a disc after the tool Remesh](#disc-4) | Very likely |
| The first part of the ball is [half a cube, thickened four times](#half-a-cube) | Very likely |
| The rest of the ball was made [with Remesh and then stretched](#the-rest-of-the-ball) | Likely |
| The origin of the lump, of five rings and of seven large squares | Unknown |
| What the shape represents | Unknown |

## The video <span id="the-video-as-it-was-posted"></span>

::video one-offs/stem | The video as posted ([copy on YouTube](https://youtu.be/rlb7_ofpoSY))

The colors are pastel and mostly change slowly. The file has a stereo soundtrack, in which every sample is zero.

A video color is three numbers from 0 to 255, and one step of such a number is a **level**, the unit of distance on this page. The community member Lukidot plotted the colors as sent and found a round cloud with a few lone dots far outside it, which are the corners of seven large squares, sent in the first 1.4 seconds.

## From colors to squares <span id="the-squares"></span><span id="how-we-know"></span><span id="from-colours-to-squares"></span>

Six frames draw one square. They hold corner 1, corner 2, corner 3, corner 3 again, corner 4, and corner 1 again:

::image analysis/stem-size/stem-squares.png | Frames 19 to 24, which draw the fourth square (top), and squares 1, 2, 3, 5 and 6 (bottom) | 3D: models/stem-squares@-0.5,0.35,1.2

The first seven squares ([played in order](/3d#one-offs/stem@-0.62,0.42,0.9@order=0,42,line@fit=0)) are large enough to be measured. The two diagonals of each have nearly the same length and middle, and cross at 86 to 95 degrees[@1]. The later ones are hardly larger than the error of the video: in 84.5% the corners lie on average less than one level from the middle[@2], so that each works as a single point.

The alternative explanation is that a later group is one point with random errors. Frame 6 would then be as far from frame 1 as opposite corners are from each other, but in the 28,093 groups that move most it is only half as far, 1.8 against 3.7 and 3.9.

Each group is very likely a four-cornered face stored as two triangles, 1, 2, 3 and 3, 4, 1. The page on 3D composites [[3d-composites#faces-from-six-frames|compares this with the alternative, a repeated frame]].

<details class="data" markdown="1"><summary>Measurements: the sides and corners of the squares, and equal frames</summary>

- **The first seven squares.** The diagonals are 47 to 265 levels long. In each square the two differ by at most 6 levels and have the same middle to within 5.2. Frame 6 returns to frame 1 to within 4.6[@1]. In the later rounds, small squares that continue the ball are sent in the places of these seven.
- **The later squares.** The video has 1,000,000 frames, or 166,666 whole groups. The 28,093 groups are 17% of all, those whose corners lie, all added up, more than 6 levels from their middle. The distances given are the differences in red, green and blue added up. In 61.9% of all later groups every corner is less than one level from the middle ([[test-log-sizes#are-stems-groups-of-frames-squares|test log]], [results](/wiki/file/analysis/stem-page/v2/checks.txt)).
- **Equal frames.** [[cullet|CULLET]] and [[point|POINT]] have the same pattern. In STEM, frames 3 and 4 are exactly equal in 83% of the groups, and other neighbors in 66%. A change from 25 to 30 frames a second would repeat the whole frame with its dots. Here [[test-log-files#which-repeats-are-a-change-of-speed|the dots are new]]. The pair at corner 3 is the most often equal in 166 of 166 stretches of 1,000 groups.

</details>

## The rounds

After 49,032 squares the video goes through the same points again, in the same order, but turned. One such pass is called a **round** here. Because a turned object keeps the distances between its points, the distances of 200,000 random pairs of squares in the first round were compared with those of the same pairs one, two and three rounds later[@3]:

::image analysis/stem-page/v2/stem-agreement.png | Agreement of the distances, where 1 is identical and 0 unrelated. The orange dots stand one, two and three rounds later. The gray dots are the control, 579 other places in the video, which reach at most 0.793 and typically 0.08. Places within 1,000 squares of a full round are left out

A repeated flat picture would pass this test as well, but then the colors themselves would also repeat, which they do not. Green in the fourth round runs opposite to green in the first (correlation −0.95).

The later rounds are turned by 91, 50 and 152 degrees from the first. These turns were fitted on half of the squares and explain 95% to 96% of the positions in the other half, but at most 36% when the round is slid by a random amount[@4]. The end of the video cuts the fourth short. The seven large squares are sent once, before the first.

<details class="data" markdown="1"><summary>The rounds in 3D (loads 0.2 MB), and how exactly they fit <span id="fold-3d-views-the-second-round-laid-on-the-first-loads-0-2-mb-and"></span></summary>

::cloud models/stem-turned-back@-0.62,0.42,1.2 | Two rounds as sent, enlarged 5.2 times. Switching off "Round 2, as sent" and switching on "Round 2, turned back" lays the second on the first

::cloud one-offs/stem | All colors of STEM as sent, with the rounds on top of each other

Corresponding points differ by about 1.0 level, and the sizes of the rounds agree to within 2%. For the slid rounds, 20 random amounts were tried. A mirrored copy is excluded, because the rounds keep the same handedness ([[test-log-sizes#how-wide-is-stem|test log]]).

</details>

## The parts of the shape <span id="the-parts"></span>

::cloud models/stem-spread@0.12,0.1,1.75 | The parts of the shape, averaged and moved apart by this project. "×3" means drawn three times larger than the discs, and the large squares are drawn about eight times smaller. Each button shows or hides one part, and the viewer has [the same parts in their places](/3d#models/stem-parts@1.167,0.894,1.4). The colors were added by this project

A 3D model is a list of flat **faces**, here the squares. The order of the list depends on the tool that made it and is the main evidence for what follows.

| Part | Squares | Share of a round | Tool in Blender | Certainty |
| --- | --- | --- | --- | --- |
| Seven round discs | 7 × 2,176 = 15,232 | 31.1% | [A square, subdivided and extruded](#the-discs-and-blender) | Very likely |
| Disc 4 | 1,446 | 2.9% | [The same disc after Remesh](#disc-4) | Very likely |
| Half cube, the first part of the ball | 3,328 | 6.8% | [A cube, subdivided, halved and thickened four times](#half-a-cube) | Very likely, but proposed after the order had been seen |
| Five rings of 32 larger faces | 160 | 0.3% | Unknown | – |
| Rest of the ball | 19,824 | 40.4% | [Remesh, stretched afterward](#the-rest-of-the-ball) | Likely, from the order only |
| Lump | 9,042 | 18.4% | Unknown | – |
| Seven large squares, before the first round | 7 | Not in the round | Unknown | – |

The **miss**, given for each part below, is the typical distance between a calculated square and STEM's. The **noise** is the error left in STEM's averaged squares, measured from the differences between the rounds: 0.3 to 0.7 levels. The miss is given as a multiple of the noise, so that 1 is the best that can be reached. The criterion set beforehand was 1.5 at most. The lists in a wrong order or place that were tested below miss by more than 2. The **share of the positions explained** is 100% for a perfect fit, and 0% for a model that puts every square at the middle.

### The round discs <span id="the-discs-and-blender"></span>

Seven of the discs are one shape, a plain square that was rounded and then given a thickness. Subdivision divides each face into four and smooths the result. After five subdivisions by the [Catmull–Clark method](https://en.wikipedia.org/wiki/Catmull–Clark_subdivision_surface) a square has 1,024 faces and is nearly round. Blender lists them a quarter at a time, in 16 rows of 16:

::image analysis/shapes-pages/stem-square.png | Order of the faces in a disc. The left panel shows a square subdivided five times, calculated by this project. The right panel shows 1,024 squares from STEM's largest disc, averaged over three rounds. The color gives the order, from purple (first) to yellow (last), and lines join each face to the next. The gaps between the quarters come from the video, which falls short by about 0.8 levels after every jump | 3D: models/stem-disc-order@0,0,1.8

Extrusion then pulls the disc out to a thickness. Two sides of 1,024 faces and a rim of 128 make 2,176, as in STEM ([the first disc, played in order](/3d#one-offs/stem@0.3,0.4,2.2@order=42,12288@copies)).

The calculated square misses the seven discs by 1.04 to 1.15 times the noise, which is nearly the best possible value of 1[@5]. The list written by version 2.79b explains 97.8% to 99.5% of the positions in the five larger discs. That of 4.2.23, which has another order, explains 11%.

Any program with this method gives the same places, so only the order points to Blender. A second test, which was not told where the discs are, explains up to 98.7% in Blender's order, whereas the same places in 32 plain rows of 32 explain at most 29.3%, and shuffled 0.9%[@6]. Another program with the same order would fit as well, but [[programs#blender|none was tested]].

<details class="data" markdown="1"><summary>How the eight discs were measured <span id="fold-the-eight-discs-place-in-the-list-size-and-distance-from-the"></span></summary>

| Disc | Squares, counted from 0 | Radius, levels | Middle, from the middle of the ball | Positions explained | Letter in the test log |
| --- | --- | --- | --- | --- | --- |
| 1, near the lump | 7 to 2,182 | 3.3 | 12.7 | 94.5% | – |
| 2, near the lump | 11,225 to 13,400 | 5.5 | 12.9 | 97.8% | A |
| 3 | 13,401 to 15,576 | 11.3 | 8.0 | 99.2% | B |
| 4, after Remesh | 15,577 to 17,022 | – | 4.1 | – | C |
| 5 | 17,023 to 19,198 | 10.9 | 0.3 | 99.2% | D |
| 6 | 19,199 to 21,374 | 10.7 | 0.4 | 99.3% | E |
| 7, very small | 21,375 to 23,550 | 1.8 | 1.5 | 92.0% | – |
| 8, the largest | 23,551 to 25,726 | 14.7 | 0.8 | 99.5% | F |

- Discs 5, 6 and 8 cross at the middle of the ball. The share explained is for the first side. It is lower for small discs, where the noise is large beside the disc.
- **Outline.** A square pressed into a circle, listed in the same order, fits only 3% to 8% worse. The order is therefore more certain than the exact outline.
- **The rim.** The calculated square, with its faces in the order of 2.79b, was extruded 800 times in Blender 4.2.23. Every time the two sides and the sequence around the rim were STEM's. The face at which the rim starts depends on memory addresses, as [the source of 2.78](/wiki/file/analysis/cullet-blender/CHECKS.txt) also has it, and agreed in 4 of the 800. The [Solidify](https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/solidify.html) tool lists the rim in another order, which does not fit.
- **Criteria not met.** Every alternative shape was to be clearly worse, and nothing but noise was to be left over. What is left over is mostly the shortfall of 0.8 levels, which is the same in discs of all sizes and so comes from the video.

The test log describes [[test-log-colours#are-stems-discs-subdivided-squares-from-blender|how the discs were tested]]. CULLET has [[programs#blender|the same order of small faces]].

</details>

### Disc 4

Disc 4 is the same disc after Blender's tool Remesh, which encloses an object in a cube, halves it in all three directions into eight boxes, halves these again and again, and then builds a new surface from small squares, listed box by box. Applied to the thickened disc with five halvings and the usual value, 0.9, of its setting "Scale", it gives exactly 1,446 faces, which in order miss by 1.34 times the noise[@14]. As a control, the same list slid by one place misses at least 2.6 times as far.

### The half cube <span id="half-a-cube"></span><span id="the-first-part-of-the-ball"></span>

Squares 25,727 to 29,054 agree with half a cube that was thickened four times:

1. A cube is subdivided three times, which rounds it and gives 384 faces.
2. The upper half is removed. 192 faces remain.
3. Blender's Solidify tool thickens the rest four times by the same amount. Each time it adds a second side, and the first time also a rim of 32 faces. This gives 416, 832, 1,664 and 3,328 faces.

::image analysis/stem-page/v2/stem-half-cube.png | The eight blocks of 416 faces, seen from the side, as calculated in Blender (top) and in STEM (bottom), with equal blocks averaged. The likeness is rough, because the spread of the points is only three times the noise. Each dot is one face, and the color shows the order inside a block, from dark (first) to yellow (last). Blocks 2, 3 and 5 are the same points sent three times, and so are 4, 6 and 7 | 3D: models/stem-half-cube@0,0,1.75

The calculated faces, in order, miss by 1.22 times the noise and explain 83% of the positions, or 0.1% when shuffled[@7]. The other five halves of the cube miss 1.95 to 2.24 times as far.

Thickening by equal amounts puts new sides on older ones, so some blocks must be sent again. In the raw colors of every full round, blocks 2, 3 and 5 differ by at most 1.0 level, and so do 4, 6 and 7. The two sets differ by 2.7 to 3.7[@8].

The half cube was proposed after the order had been seen. Two criteria were not met: every alternative was to miss 2 times as far, and block 8 alone misses by 1.7 times its noise ([[test-log-colours#is-part-of-stems-ball-a-cube-cut-in-half|test log]]).
[[words#term-mnat|mnat]], a member of the community who works independently of this project, [published an explanation](https://github.com/MaheshNat/unfavorable-semicircle) of block 8 on December 25, 2026 ([details](https://github.com/MaheshNat/unfavorable-semicircle/blob/main/findings/findings.jsonl))[@9]. mnat adds one step after the fourth thickening, Recalculate Normals Outside, which turns all faces to look outward. In mnat's runs of Blender 2.78c and 2.79b, a fit on the first block alone then predicts all eight in order, to within 0.55 to 0.64 levels, block 8 included. This project has not repeated the run.

### The rest of the ball

The remaining 19,824 small squares are likely a list from Remesh as well, of an object that was stretched afterward. The evidence is the order alone. It is measured by a score, which says how much the place in the list tells about the place in space, where 0 means nothing.

::image analysis/stem-page/stem-ball-remesh.png | Two tests of the order in the ball. The upper chart shows the last 2,733 squares of the ball in the order sent. Remesh lists last the squares on the three planes of its first halving, one plane after the other. The planes were found by fitting the eight boxes, and in STEM the line of each plane stays at zero in its own section. The lower chart shows the score of the order in the smaller boxes

| Score of the order | STEM's ball | Alternative: smooth random paths | Control: an object put through Remesh in Blender 2.79b |
| --- | --- | --- | --- |
| First halving: eight boxes, then the squares on the planes between them. The most possible is about 2.1 | 1.19 | 0.85 to 1.10, so this is weak evidence | 1.15, for an object of the size of the lump |
| Smaller boxes (each of the eight halved again and again) with unequal sides, here 5.7, 28.6 and 22.7 levels | 0.89 | At most 0.56 | 0.94, if made four times narrower in two directions before Remesh and stretched back |
| Smaller boxes with equal sides | 0.64 | – | 0.53 for the same object. 1.18, the best, if it was not made narrower |

The sides were chosen on four of the eight boxes and scored on the other four[@10]. STEM's ball thus behaves like an object that was narrower when Remesh divided it. Stretching an object with Blender's object scale, which acts after Remesh, gives this result.

The conclusion is likely and not graded higher, because two criteria set beforehand were not met, the unequal sides were proposed after a plot had been seen, and the object is unknown.<span id="fold-the-score-the-limits-that-were-missed-and-a-finer-fit"></span>

<details class="data" markdown="1"><summary>The score, the criteria that were not met, and a finer fit</summary>

- **The score** is the average natural logarithm of how much more probable a square's box becomes when its place in the list is known. The first halving has eight boxes, hence the limit of 2.1.
- Unequal sides are 1.4 times better than equal ones, where 1.5 had been demanded.
- The two halves of the ball give sides that differ by up to 1.6 times, where 1.2 was allowed. The second half gives 5.7, 18.0 and 28.6 levels.
- A finer fit, in which the direction and the middle of the boxes were free too and the first halving counted as well, gives 6.1, 21.4 and 16.1 levels and a score of 0.84. The stretch was thus between 2.6 and 5 times.
- The three planes hold 350, 1,275 and 1,108 squares. Cubic boxes in a round ball would give about equal numbers, as in a control. The few on the first plane suit an object that was long and thin, and cut across by that plane.
- None of 3,048 lists made with Remesh from the half cube has 19,824 faces.

The test log describes [[test-log-colours#is-the-rest-of-stems-ball-a-remesh-list|how the ball was tested]].

</details>

## The version of Blender <span id="the-version"></span><span id="which-version-and-why-later-ones-were-run"></span>

The tests were run in Blender 2.79b, [[breadth#version-evidence|dated March 23, 2018]], and 4.2.23, which is later still. Neither made the video, which is older than both, but they can stand for the version used where the code that sets the order is the same. This is so for [subdivision](/wiki/file/analysis/blender-versions/subdivision.txt) from 2.76b, older than the video, to 2.79b, for [Remesh](/wiki/file/analysis/blender-versions/remesh_unsubdivide.txt) from 2.77a to 2.79b, and for [Solidify](/wiki/file/analysis/breadth-steps/versions.txt) in 2.78c and 2.79b. For the rim of the discs, extruded in 4.2.23 only, it is not shown. The older versions were only read ([[test-log-colours#which-versions-of-blender-can-stand-for-one-another|all comparisons]]).

If the part is half a cube, the cube is of version 2.78 or later. Version 2.78 is [[cullet#it-was-very-probably-made-in-blender|of September 2016]]. The faces of a new cube are listed in one order up to 2.77a and in another from 2.78 on. With the later list the half cube misses by [1.22 times the noise](/wiki/file/analysis/blender-steps/cube_version.txt), and with the older one by 2.59 times[@11]:

::image analysis/stem-page/stem-cube-version.png | The first 192 squares of the half cube (left) beside the lists of Blender 2.78 and later (middle) and of 2.74 to 2.77a (right). Each dot is the average of four squares in a row, and the color shows the order, from purple (first) to yellow (last). The yellow end lies at the lower left in STEM and in the list of 2.78 | 3D: models/stem-cube-version@0,0,1.75

This dates the cube, not the program used on the day, because a saved cube keeps its order. [[breadth#version-evidence|BREADTH's cube]] has the older order.

<details class="data" markdown="1"><summary>How the versions of Blender were compared <span id="fold-the-versions-2-78a-2-78c-and-4-2-23-and-the-first-192-square"></span></summary>

- **2.78c** is of February 2017. It stands for 2.78 and 2.78a, the newest versions when STEM was posted, because the files for the new cube, subdivision, Solidify and Remesh [are identical in all three](/wiki/file/analysis/blender-versions/278.txt).
- **Version 4.2.23** keeps [the order of Remesh](/wiki/file/analysis/remesh-order/source.txt), but not [those of subdivision and of an open shape thickened by Solidify](/wiki/file/analysis/dual-faces/oldnew.txt).
- **The first 192 squares.** The thickness does not affect them. They miss by [1.26 times the noise with the later list and 2.20 with the older](/wiki/file/analysis/blender-versions/stem_cube.txt)[@12] ([[test-log-colours#which-version-of-blenders-cube-is-in-stem|test log]]).

</details>

## Comparison with BREADTH

The two [[breadth|BREADTH]] videos, posted on the two days before, also draw flat discs that cross inside a ball, but they show another object. STEM's discs are round and are part of its model. BREADTH's are not round, cross at 60 degrees, and [[breadth#the-mixed-first-part|result from a change of hues]].

<details class="data" markdown="1"><summary>The two shapes side by side, feature by feature, and the search for STEM's discs in BREADTH</summary>

::cloud models/stem-beside-breadth@0,0,1.75 | The shapes of STEM (top), averaged and drawn 6.6 times larger, and BREADTH (bottom), thinned. The discs are colored and the rest is gray. The view "Face-on", with "The other discs" and "The rest" switched off, shows one disc of each, in the lighter colors, of which that of STEM is round and that of BREADTH is longer one way. The colors were added by this project | Edge-on @0,0,1.75 | Face-on @1.571,0,1.75

| Feature | STEM | BREADTH |
| --- | --- | --- |
| Discs | Eight, all round. In the six larger ones the longest reach is 1.05 to 1.11 times the shortest | Three, not round. About 125 levels one way, none seen beyond 78 the other |
| Angles | No three of the six larger discs cross at 60 degrees. The nearest three are at 56, 58 and 72 | 60 degrees |
| Balls | One | Three, one inside another |
| Copies | Four rounds, the last one cut short | The model itself is [[breadth#how-it-was-made|one object turned about Z, then Y, then Z again]] |

A search for STEM's discs inside BREADTH, by the distances between their points, reaches 0.33 to 0.37. It finds a disc of STEM in STEM's own later rounds at 0.98, and gives 0.40 to 0.51 for shapes that cannot contain it[@13] ([[test-log-colours#is-stems-shape-breadths-and-is-any-other-shape-sent-again-turned|test log]]).

</details>

## Open questions <span id="what-is-not-explained"></span>

- **The lump.** The test for Remesh gives no clear result: 0.64 for smaller boxes with unequal sides, against 0.32 to 0.41 for smooth paths, but 0.51 for the first halving, where 1.0 had been demanded.
- **The object given to Remesh.** It is unknown.
- **The five rings.** They are squares 29,055 to 29,214. Whether they start on the open edge of the half cube, which also has 32 sides, is not known. [[test-log-colours#do-stems-five-rings-start-on-the-edge-of-the-half-cube|A test of the places]] was stopped at its controls, because it placed only 6 of 8 rings of known origin with the certainty required. It was not applied to the five rings.
- **The seven large squares.** No relation to the discs was found.
- **The name.** Nothing was found that points to a meaning, such as a stem as opposed to branches.

## Repeating the work

Two small programs find [[repeat#a-shape-from-colours|the rounds]] and [[repeat#the-order-of-blender|the seven discs]] from the public video, in about four and a half minutes with the reading of the video. These commands, run in the project folder, repeat the tests without Blender:

| Test | Program | Time | Expected |
| --- | --- | --- | --- |
| Squares | [squares.py](/wiki/code/analysis/stem-size/squares.py) | 1 s | Seven squares, diagonals from 47 to 265 levels |
| Rounds | [stem-size/lead_check.py](/wiki/code/analysis/stem-size/lead_check.py) | 8 s | 0.976, 0.978, 0.977. Elsewhere at most 0.793 |
| Discs | [stem-blender/lead_check.py](/wiki/code/analysis/stem-blender/lead_check.py) | 3 s | 0.987 at best. In plain rows 0.293 |
| Repeats in the half cube | [lead_units.py](/wiki/code/analysis/stem-ball/lead_units.py) | 1 s | At most 1.0 in the two sets of blocks |
| Version of the cube | [stem_cube.py](/wiki/code/analysis/blender-versions/stem_cube.py) | 1 s | 1.26 and 2.20 times the noise |
| Rest of the ball | [avg.py](/wiki/code/analysis/blender-steps/avg.py), [gain.py](/wiki/code/analysis/blender-steps/gain.py) and [tree.py](/wiki/code/analysis/blender-steps/tree.py) | 3 min | 0.89, and 0.64 with equal sides |

```
python3 -B analysis/stem-size/squares.py
python3 -B analysis/stem-size/lead_check.py
python3 -B analysis/stem-blender/lead_check.py
python3 -B analysis/stem-ball/lead_units.py
python3 -B analysis/blender-versions/stem_cube.py
mkdir WORK
python3 -B analysis/blender-steps/avg.py WORK
python3 -B analysis/blender-steps/gain.py WORK
python3 -B analysis/blender-steps/tree.py WORK
```

They need Python 3 and numpy, the last two also scipy and numba. The input, `viewer/composites/one-offs/stem.rgb`, is the average color of each frame, made by `viewer/composites.py`. The eight programs were run again for this page and gave these figures. Disc 4, the whole half cube and the control object need Blender and were not run again.

## Earlier views of the video

Tomas F [made a 3D model](https://web.archive.org/web/20191030162859/http://tomasf.se/projects/semi/STEM_composite3D.stl), dated [[3d-composites|February 3 or 4, 2017]], of the colors as sent. The community member hellajt noticed that STEM is 33,333 seconds long and has exactly 1,000,000 frames, and laid it out as a square of 1,000 × 1,000, which shows only bands. Salo had suspected on January 21, 2017, that "[STEM is exactly one million frames](https://discord.com/channels/193619269794267137/266676732122103831/272242740451082241)." The number is no evidence of a square: [[broad]]'s ten videos together and each full video of [[moth]] have it too.

<details class="data" markdown="1"><summary>The flat picture, 1,000 colors wide <span id="fold-the-flat-picture-1-000-colours-wide"></span></summary>

::composite one-offs/stem@1000 | The colors of STEM as a flat picture, 1,000 frames to a row, in the order sent

</details>

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **The sound.** The video was said to have no soundtrack. The file has one, and all of it is digital silence.
- **The small squares.** In 84.5% the corners were said to lie less than one level from the middle. That is true of their average. Every single corner does so in 61.9%.
- **The rest of the ball** was given as 19,984 squares from Remesh. This included the 160 larger faces of the five rings, which are a separate part. The number is 19,824.
- **The state** was given as solved. The shape is known, but the origin of the lump and of the object behind the ball is not.
- **The numbers of the discs.** Discs 2, 3, 4 and 5 are now 3, 4, 5 and 6, because all eight are counted in the order sent.

</details>
