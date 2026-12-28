---
title: FOND
also: {second-channel: 3D shapes}
family: Pictures
families: [text-in-sound]
tags: [one pixel per frame, 3D shape, two pictures in one, text in the sound, the poem, sound used again, Blender, found by the community, in the 2022 answers]
summary: "Eight videos that make one picture of 200 × 228 pixels. Half of its pixels are the corners of a 3D surface, very likely listed in the order of a tool of the program Blender. The other half show upright lines, whose colors very likely were calculated row by row. The right sound channel holds an alphabet and a poem as text. The left one repeats 4 minutes 18 seconds of unidentified noise."
date: 2016-06-11
until: 2016-06-14
count: "8"
held: "all"
group: second
state: partly solved
shows: "A 3D surface with several flat arms, mixed with a picture of upright lines, 200 × 228"
channel: "[[second-channel|Second channel]]"
length: "27:45 each"
sources: [FOND, FEND, Google_Plus]
evidence:
  - analysis/fond-closed/CHECKS.txt | the marks for the closed surface, set before the test, and every later change
  - analysis/fond-closed/score.txt | its results: made objects, FOND, hidden squares, shuffled list
  - analysis/fond-closed/closed.py | calculates the closed surface
  - analysis/fond-closed/figure.py | draws it and makes the 3D view
  - analysis/fond-objects/CHECKS.txt | the marks for the comparison with 3D objects, set before the test, and every later change
  - analysis/fond-objects/fond.txt | the best objects for FOND's body
  - analysis/fond-objects/compare-third.txt | the same search on known objects and on others
  - analysis/fond-objects/describe.txt | the measured arms and flat faces
  - analysis/fond-objects/compare.py | the comparison
  - analysis/mnat-repo/solids/CHECKS.txt | the marks for the 3D surface, set before the tests
  - analysis/mnat-repo/solids/fond_rows.txt | the rows, and brightness against distance
  - analysis/mnat-repo/solids/fond_mask.txt | the pixels in which a number is missing
  - analysis/mnat-repo/solids/fond_place.py | puts the squares on the grid
  - analysis/mnat-repo/solids/fond_fill.py | joins them, and leaves out those that do not fit
  - analysis/mnat-repo/solids/fond_surface.py | makes the 3D view
  - analysis/mnat-repo/solids/fond_place.txt | the first calculation, with its two controls
  - analysis/fond-page/surface/measure.py | brightness of repeated corners, rows, pieces, freedom along a ray, size of the squares
  - analysis/fond-page/surface/measure.txt | its results
  - analysis/fond-page/surface/ends.txt | where the list ends in the order of Remesh
  - analysis/fond-page/surface/figures.py | draws one square, one ray, the shuffled list and the settling lines
  - analysis/fond-page/lines/CHECKS.txt | the marks for the test of the upright lines, set before each run
  - analysis/fond-page/lines/down.txt | the test on columns that were not used for the fit
  - analysis/fond-page/walk/fond_read.py | the program on this page
  - analysis/fond-page/walk/figures.py | draws the figures and cuts the clips
  - analysis/weaves/lead_check.txt | columns and rows compared with their neighbors, in FOND and other pictures
  - analysis/woven-halves/pull.txt | which column belongs to which pattern
  - analysis/woven-halves/fond3d-columns.txt | the test for a map of heights
  - analysis/fond-rows/predict.txt | the search for a rule from row to row
  - analysis/fond-rows/updown.txt | the direction of the small marks
  - analysis/fresh-reader/fond_by_hand.txt | the picture's figures repeated from the words of this page (program beside it)
  - analysis/fresh-reader/fend_fond_text_by_hand.txt | the first line of the poem read again from FEND 12 and FOND 0, with a program of its own
  - analysis/poem-page/sound_checks.txt | the soundtracks compared bit for bit, and the times of each page
  - analysis/fond-left/repeats.txt | the whole left channel compared with itself
  - analysis/fond-left/fold.txt | the exact length of the repeated passage
  - analysis/fond-left/clock.txt | its jumps tested against every clock
---
FOND 0 to 7 are eight videos, posted from June 11 to 14, 2016. Each shows one plain color after another, four a second, with a few dots of other colors. The colors of all eight videos, in order and with 200 to a row, make one picture, a [[composites|composite]]:

::image analysis/fond-page/walk/fond.png | The picture of FOND, 200 × 228 pixels, enlarged five times. FOND 0 fills the first 28½ rows, and each later video the next 28½

Half of these pixels are also the corners of a 3D surface. This was [published](https://github.com/MaheshNat/unfavorable-semicircle) on December 25, 2026, by [[words#term-mnat|mnat]], a member of the community who works independently of this project, and confirmed here with a separate program:

::cloud models/fond-closed@-0.62,0.42,1.4 | The surface as a closed body of 7,644 small squares, calculated by this project. Gray squares have colors of their own in the list. The 326 orange ones follow only from the rule that the surface has no open edge. No object has been recognized in this shape. "Smoothed" is the version in which this project evened out the steps of the grid. The colors and the shading were added by this project

::video series/fond-0

The words of certainty have [[how-this-project-works#degrees-of-certainty|fixed meanings]].

| Statement | Certainty |
| --- | --- |
| The videos hold [200 × 228 pixels](#size) | Proven. The colors fill exactly 228 rows of 200, the row length at which neighboring rows are most alike |
| The maker's own picture had no more rows | Very likely |
| [Two patterns alternate](#two-pictures-in-alternate-columns) in its columns, with irregular places | Proven. Columns two apart are alike, and neighboring ones are not |
| One of them, the bands, is a list of [the corners of small squares](#the-surface), six colors to a square | Proven. The two colors that stand for one corner agree in direction, and only if the groups of six begin at this place |
| The order of the squares is that of [Blender's Remesh tool](#the-test) | Very likely. On four videos not used for the fit it does far better than other orders. One criterion set beforehand, which concerned a finer version of the same order, was not met |
| Blender made the list | Very likely |
| [The surface](#the-surface) has the form shown above | Very likely, if the order is that of Remesh. [Either half of the list alone](#closed) gives its part of the same body. Unknown in detail finer than a box |
| The colors of the other, [the upright lines](#the-upright-lines), were calculated row by row from the top | Very likely |
| The surface is [none of the 4,224 3D objects](#closed) held by this project, stretched or bent ones not considered | Very likely. The best overlap is 0.49, and 20 of 20 known objects reach 0.73 or more |
| What the surface and the lines represent | Unknown |
| Strips seen when the videos are combined bit by bit ([XOR](#xor)) are held frames | Proven. With one frame kept for each color the strips vanish |
| The right sound channel holds [the alphabet and a poem](#right-channel) as text | Proven. 542 of the poem's 570 characters read from FOND alone agree with the final text |
| The left channel is [one passage, repeated](#left-channel) | Proven. Pieces of it return every 258.196 seconds at 0.99 or more, and elsewhere at 0.126 at most |
| Where that passage comes from | Unknown |

## The picture

### Size

The videos show 30 frames a second. Each color is held for 7 or 8 frames, 7½ on average, and counts here as one **pixel**. A video has 42,751 frames, which are 5,700 colors and one extra frame of the first. The eight videos therefore hold 45,600 pixels[@1]. The count was [tested on every pair of neighboring frames](#tests-of-the-picture).

To find [[composites#finding-the-width|the length of a row]], every color was compared with the one 1, 2, 3 and up to 1,000 places later. The [[words#term-match-correlation-or-likeness|likeness]], here the correlation, is 1 for identical colors and 0 for unrelated ones. It is highest at 200 places, with 0.62, whereas at 199 and 201 it is −0.09[@1]. It is nearly as high at 400 and 600, 0.61 and 0.59, which are two and three rows down. This width had been used by tomasfra [in June 2016](https://www.reddit.com/r/UnfavorableSemicircle/comments/4np1mi/), as 1,500 frames, which are 200 colors of 7½ frames.

The 45,600 colors fill exactly 228 rows of 200. The list in half of the pixels also ends with the picture, because its order, [explained below](#step-3-the-order-of-the-list-gives-the-distance), has a last part that is recognizable, and FOND's last 340 or so squares belong to it. More rows are therefore very unlikely. The page [[true-sizes|True sizes]] has the count for other videos.

The video editor [[test-log-files#were-any-of-the-videos-made-with-shotcut|Shotcut]], of which a file is played in [[brine|BRINE]], very likely did not hold the colors for 7 or 8 frames, because all changes of color fall on frames that its rule would fill with repeats.

### Two pictures in alternate columns

One pattern has slightly wavy bands of color, and the other upright colored lines, with olive or teal speckle between them.

::image analysis/fond-page/walk/halves.png | The two patterns in alternate columns. The upper part shows columns 55 to 78 and rows 120 to 127, in which bright green-blue columns alternate with darker olive ones. The lower part shows the columns of each kind put together, with all 228 rows

In an ordinary picture, neighboring columns are most alike. In FOND their likeness is −0.09, and that of columns two apart 0.39, whereas the rows do not alternate and have 0.62 for neighbors and 0.61 two apart[@1]. [[test-log-dots#which-other-pictures-are-two-woven-together|A second program]] found the same, and no alternation in two other pictures, those of [[lock|LOCK]] and [[brother|BROTHER]]. Two more, GOLDEN and part of HARVEST, [[composites#woven-pictures|also have alternating patterns]].

The two patterns were [separated by the community member tomasfra](https://www.reddit.com/r/UnfavorableSemicircle/comments/4ntjpr/) on June 13, 2016, when four of the videos had been posted: "It looks striped vertically, so here it is split into two composites made out of alternating pixels"[@2]. This project added the measurements, the full size and the irregular places.

The alternation is not regular. At 30 places, many of them beside colored lines, two columns of one kind stand side by side, as near the right end of the enlarged piece. For the figure above, a program therefore assigned each column to the pattern whose colors it fits, 91 to the bands and 109 to the lines. In the columns of lines, 9% of the pixels still have the color of the bands. No regular spacing was found among them.

A single pixel can also be assigned by itself. A color is stored as three numbers from 0 to 255, for red, green and blue. In 22,517 pixels, the bands, all three are present, which means 12 or more. In 23,029, the upright lines, one or two of them are practically zero, which means under 6. Only 54 lie between.

## The surface <span id="the-surface"></span><span id="in-3d"></span>

The bands resemble a picture only because the list is laid out in rows. [[3d-composites|In other videos]] the three numbers of a color are a place in space, given by the distance across, the height and the nearness. In FOND this does not give a shape directly, because the brightness of the pixels was changed. The shape is recovered in three steps.

### Step 1. A color gives a direction <span id="step-1-a-colour-gives-a-direction"></span>

If a color is made darker or brighter, its three numbers grow or shrink together, and their proportions remain. In space, the point then moves along the straight line, or **ray**, that joins it to black, the place where all three numbers are zero. The **direction** of the ray remains, and the distance along it is lost.

An example is the first and the sixth color of the six in the next figure: 118, 49, 217 and 105, 44, 194. Each number of the first is 1.11 to 1.12 times that of the second, so the two are one direction, at two brightnesses.

### Step 2. Six colors give one square <span id="step-2-six-colours-give-one-square"></span>

::image analysis/fond-page/surface/square.png | Pixels 111 to 116 of row 48, in FOND 1, as the corners 1, 2, 3 and 3, 4, 1 of a square. The two dots of corner 1, and those of corner 3, nearly coincide. The square is seen at a slant and with the errors of the video

The list repeats this pattern of corners 1, 2, 3, 3, 4 and 1 without a break, as in the videos [[stem|STEM]] and [[locus|LOCUS]]. A 3D program lists a square in this way when it has cut it into two triangles.

Neighboring colors in the list differ by a small angle. In FOND 4 to 7 the third and fourth color of a group differ by 0.26 degrees, and the first and sixth by 0.25, whereas the other steps are 0.68 to 0.80 degrees[@3]. If the groups are begun one to five colors later, these two places no longer stand out together. The 45,600 pixels are thus 7,600 squares, of which most have some corners replaced by pixels of the lines.

A separate test, which uses neither the shape nor the order of the boxes, [[test-log-colours#do-other-videos-hold-a-list-of-corners-that-was-not-noticed|finds the same period]]. In the directions of the colors the line at one sixth of a cycle is 1,066 times as strong as chance, and its phase moves by 120.0 degrees from row to row, as a list of sixes at 200 colors a row requires.

### Step 3. The order of the list gives the distance

**Remesh** rebuilds an object from small squares. It encloses the object in a cube, halves the cube again and again, and sets one square wherever the surface crosses an edge of the smallest boxes. [[locus#the-order-of-the-points|Its source code fixes the order]] in which it visits the edges. With six halvings there are 64 boxes along each side, and 762,048 edges, or places, each with its number in the order. Distances are given in boxes here, because the number of steps of color in one box is unknown after the change of brightness.

The ray of a square passes many of these places, near ones and far ones, whose numbers in the order differ widely. The number of a square must be higher than that of the square before it in the list, and lower than that of the square after it. This excludes nearly all of them:

::image analysis/fond-page/surface/ray.png | The places on the ray of square 1,586, the one shown above. The ray passes 167 places, at distances of 0.8 to 71.8 boxes from black. The nearest squares in the list that could be placed, 1,580 and 1,589, have the places 154,420 and 154,484. Between these numbers lie three places, 56.9, 57.8 and 58.4 boxes away

Because no neighbor is known beforehand, the program takes all squares together and seeks the longest chain in which the numbers always rise.

### The test

Because a chain can be found in any list by chance, its length was compared with that for other orders[@3]. The place of black in the cube is not known beforehand. It was fitted on FOND 0 to 3, and lies 1.25 to 1.5 boxes inside a corner. The order was then tested on FOND 4 to 7, which have 3,245 squares with enough corners left to give a direction. The figure is the share of them that can be put on places in rising order. Each alternative had the same freedom, to choose any place on the ray. With six halvings a ray passes 216 places on average. The three directions of space can be exchanged and reversed in 48 ways, so there are 47 besides that of Remesh:

| Order | Share of the squares |
| --- | --- |
| Remesh, six halvings | 93.9% |
| Remesh, seven halvings | 91.9% |
| Best of the 47 other arrangements of the three axes | 69.0% |
| Box by box, without the rule for the squares on the cuts | 65.0% |
| Remesh, five halvings | 56.1% |
| The list backward | 38.2% |
| Squares in random order | 25.9% |

A flat picture would be expected to do no better than random order, and a list that is only smooth no better than the plain order box by box; neither was simulated. Seven halvings do not contradict the result, because the order is the same with every box cut once more. The size of the squares decides between them, since opposite corners are 0.95 degrees apart, where the boxes of six halvings would give 1.02 and those of seven 0.51. mnat's own program gives 90.7 to 92.2% for the same four videos.

Two further checks use nothing that went into the order:

- A more distant corner should be brighter, if some of the original brightness is left. The likeness of brightness and calculated distance is 0.55 over 13,561 colors, and 0.00 when the squares are exchanged at random.
- A square can be listed in eight ways, by the first corner and the direction, of which Remesh uses two. With all eight allowed, 61% of the squares fit these two best, where chance gives 25%.

The order is very likely that of Remesh. It met its criterion of at least 85% of the squares, but is not proven, because one alternative, with seven halvings, exceeded the 75% allowed. Another program with the same published code would give the same list, so the order alone does not show that Blender was used. mnat compared the list with 112 shapes with five or six arms, made in Blender 2.78c, and none agreed. This comparison was not repeated here.

### Form and accuracy <span id="the-form-and-how-far-it-can-be-trusted"></span>

::image analysis/fond-page/surface/shuffled.png | The calculation after 14 rounds, before squares that do not fit are removed, for FOND's list (left) and for the same squares in random order, treated in the same way (right). No 3D view of this comparison is offered, because the calculated places of the shuffled list were not kept

As the right side shows, this first calculation does not make a shape by itself. From FOND's list it gives a body with several flat arms that extend from its middle. In the cleaned version, 4,220 of the 7,600 squares join into a large piece of 3,945 and a small one of 275, one box away from it. mnat placed 4,422 squares, with a similar form. What the body represents is unknown.

The large parts are very likely right. If the neighbors are taken as right, the places left on a ray lie within 2 boxes of each other for 88% of the squares, and the body is about 50 boxes across, so an error of that size does not change its arms. Single neighbors can be wrong, but squares that do not join the others were removed.

Fine detail is lost, because only the box of each corner is known, and not where in the box it lies. A step or a small bump on the surface may be an error. The first calculation left holes, where too few corners were left or a square did not fit.

<span id="closed"></span>[[test-log-colours#which-closed-surface-agrees-with-fonds-whole-list|A second calculation]] closes them with two rules that the first did not use. Remesh sets a square wherever the surface separates an inner from an outer point of the grid, so the surface has no open edge. The number of squares between two others is also known from the list. In ten calculations from different starts, at least nine agree on the place of 7,395 of the 7,600 squares. This number alone does not show that the colors fit, because a square can be placed by its number in the list. Of the 7,318 placed squares that have usable colors, 7,119 agree with their place within one box. The body measures about 52 × 52 × 54 boxes, and its flat arms taper outward from the middle.

::image analysis/fond-closed/fond-closed.png | The closed body from six directions, calculated by this project. Gray: squares with colors of their own. Orange: squares that rest on closure alone. The shading and the colors were added

The method was tested in two ways. Six closed objects made by this project, with FOND's losses and errors, were recovered to 98.6% or more of their boxes. In FOND, 422 of the squares placed before were hidden with all their colors. The calculation put 95.5% of them within one box of their former place, where the place of the nearest square in the list does so for 34.8%. These 422 were drawn from the squares that the first calculation had been able to place. Of the same squares in random order, at least nine of ten calculations agree on only 2.

[[test-log-colours#which-closed-surface-agrees-with-fonds-whole-list|A second check]], with a separate program for the order and the directions, tried to refute the body. The colors point to the middles of their boxes with a median error of 0.44 degrees, where a box measures about 1.1. With the list moved by five squares the error is 2.7 degrees, and with the body turned or mirrored at least 9.8. A body 3% larger or smaller, seen along the same rays, gives 6 degrees or more. The same calculation on FOND 0 to 3 alone and on FOND 4 to 7 alone gives each time that part of the same body, with 98% of the squares at the same place.

The calculation bridges single missing squares, but not long gaps. When 760 of all 7,600 squares were hidden at random, 87% of their colors lay within one box of the prediction. When 300 squares in a row were hidden, under 1% did, and only 37 to 65% of the squares that closed the gap were right (three trials). FOND has no such gap, since no two neighboring squares both lack usable colors.

The body is [[test-log-colours#is-fonds-closed-body-one-of-the-3d-objects-held-here|none of 4,224 objects held by this project]], turned, mirrored or resized. The best of them overlaps it by 0.49, whereas 20 known objects with the same losses were each found first, at 0.73 to 0.97. It has four single flat arms, 27 to 37 boxes long, and a larger compound one, but no symmetry, and 35 flat faces cover 86% of its surface.

The form depends on the order of Remesh with six halvings, which is itself graded very likely.

<details class="data" markdown="1"><summary>How the surface was calculated and checked, step by step <span id="fold-the-calculation-step-by-step-its-controls-a-limit-that-was-n"></span><span id="fold-the-calculation-step-by-step-its-controls-a-limit-that-was-m"></span></summary>

1. **Directions.** Of the 45,600 colors, 22,517 have red, green and blue of 12 or more. Each is divided by its length. Of the 7,600 squares, 6,388 have both corners of at least one diagonal, whose middle gives the direction of the square. All six colors are left in only 19.
2. **Places.** For every direction, all edges whose middle lies within half a box are listed, with their places in Remesh's order. The longest rising chain is then sought.
3. **Joining.** Two squares that share a corner must give it the same direction. The chain is calculated again with this condition, 14 times, with edges up to one box away. In the end 6,065 squares are placed, and 77% of their corners lie in a box that two or more squares use. The same calculation on the plain box order gives 42%, and on squares in random order 30%, with 1,162 placed.
4. **Cleaning.** Squares that share fewer than two sides with others, or whose directions miss their boxes, are left out, and free places are filled where a square fits. 4,220 squares remain.

- **Criterion not met.** Every alternative was to stay under 75%, and seven halvings reach 91.9%. They are the same order with every box cut once more, so the failure concerns the number of halvings, and not whether the order is that of Remesh. The size of the squares, which decides for six halvings, was measured afterward without a criterion of its own. No later test on new data has replaced the criterion.
- **Neighbors.** With both neighbors fixed, a median of two places is left on a ray, and only one for 43% of 4,078 squares.
- **Changed brightness.** Where a corner was sent twice, the brighter color exceeds the darker by 16 to 18% (median), and in about one case in seven by more than half. The change was therefore made pixel by pixel.
- **Files.** [The marks](/wiki/file/analysis/mnat-repo/solids/CHECKS.txt), [the order](/wiki/file/analysis/mnat-repo/solids/fond_order.txt), [the further measurements](/wiki/file/analysis/fond-page/surface/measure.txt), and [the surface for any 3D program](/wiki/file/analysis/mnat-repo/solids/fond-surface.obj). mnat's results are in [the published list of findings](https://github.com/MaheshNat/unfavorable-semicircle/blob/main/findings/findings.jsonl) (entry `fond_faces_may_follow_a_remesh_order`).

::cloud all/fond | The colors of FOND as sent, as points in space. The straight rays from the black corner are the upright lines, and the wide cloud is the list with its changed brightness

</details>

### The 2022 description

In 2022 an account that is likely the creator's published [[answers|answers]] to questions, which describe FOND as a "3D scene of terrain/valley (& trees?)." The word "3D" is right, but whether the surface is a part of such a scene cannot be determined. It is not a map of heights, as terrain might be stored, because it extends in all directions from a middle.

## The upright lines

::image analysis/fond-page/surface/settle.png | The settling of the colors. The upper part shows the top left corner of the picture, made equally bright by this project. The graph below follows columns 7 (orange), 11 (blue), 13 (green), 22 (yellow) and 63 (pink, to the right of the part above), wherever only red and green are present. All five end at the same mixture

The colors settle from top to bottom. Where a line has two of the three numbers, their mixture differs from column to column at the top, changes a little from each row to the next, and comes to rest. This explains the disturbed rows at the top of the picture. The mixture of red and green, measured as an angle from pure red (0 degrees) to pure green (90), is 17.2 degrees away from its resting value in rows 1 to 5 (median), 1.5 in rows 16 to 20, and 0.5 in rows 36 to 40[@4]. The list is not disturbed there. Lower down, new disturbances begin at single places, and settle in the same way.

The settling follows a simple rule: a pixel keeps 0.75 of the distance from rest that the pixel above it has. This one number was fitted on red and green in columns 1 to 100. The resting value of a column is the median of its rows 101 to 228. Columns with fewer than 30 such pixels there, or with a middle half wider than 4 degrees, were left out. The rule was then applied to pixels that had not been used, wherever the pixel above was 3 to 30 degrees from rest[@4]:

| Pixels | Error of the rule | Error if the color above stayed | Error of such a rule fitted from bottom to top |
| --- | --- | --- | --- |
| Red and green, columns 101 to 200 | 1.6° | 3.2° | 4.8° |
| Green and blue, all columns | 1.5° | 2.8° | 3.6° |
| Red and blue, all columns | 0.9° | 2.4° | 3.2° |

These are 184, 111 and 32 pixels, in 47 columns. The rule works only downward, whereas a finished picture with lines and noise would have no such direction. The colors were therefore very likely calculated row by row from the top, by an unknown program. A filter that smears a picture downward is one such calculation, and is not excluded.

The lines are not made from the list. Where a corner was sent twice, once in the bands and once in the lines, the second does not follow the first. The mixture of the two numbers left differs by 9.9 degrees, as much as between different corners (9.7 to 10.0). The likeness of the brightness is −0.02 to 0.02, against 0.28 and 0.38 where both are in the bands[@5]. Where a pixel of the list stands in a line, the line continues below it with its own color, in 92% of 640 cases. What starts the disturbances, and what decides which pixels show the list, is unknown.

::image analysis/fond-page/walk/even.png | The two patterns with every pixel made equally bright by this project. The olive and teal speckle disappears, which shows that it is in the brightness and not in the color. The dots that remain among the lines are mostly pixels of the list

<details class="data" markdown="1"><summary>How the pixels and the upright lines were tested <span id="fold-the-count-of-the-pixels-the-criteria-for-the-test-of-the-lin"></span><span id="tests-of-the-picture"></span><span id="fold-the-count-of-the-pixels-the-marks-for-the-test-of-the-lines"></span></summary>

- **Count of the pixels.** A color change means here a difference of more than 4 on the scale from 0 to 255. Where a color should be held, 40 of 296,408 pairs of frames show a change. Where a new color is due, 99.3% do; in the others the two colors are nearly alike.
- **Shape of the picture.** Of all rectangles that hold exactly 45,600 pixels, 200 × 228 is the nearest to a square. The width may therefore have been chosen to fit the list.
- **Steady columns.** In 104 of the 109 columns of lines, and in none of the 91 of bands, the hue is the same nearly all the way down.
- **Bands from row to row.** The bands also resemble the row above (0.61), because a list in this order returns to the same region: a color differs by 5.45 degrees from the one 200 places back, and by 18.2 from any other. It differs by 0.82 from the next in the list. mnat noticed that the hue does not continue downward as in a picture.
- **The criteria.** [They were set](/wiki/file/analysis/fond-page/lines/CHECKS.txt) after columns 1 to 46 had been looked at. The first rule had three numbers, and met its criterion on 41 pixels, with 1.68 degrees where 1.74 was allowed[@6]. Unchanged, it met it on 17 pixels of green and blue. Two of its numbers had almost no weight, and the simpler rule in the table, made after that, had no criterion of its own.
- **The earlier search for a rule.** [[test-log-dots#is-each-row-of-fond-worked-out-from-the-row-above|A program that learns from examples]] was given the seven nearest pixels in the row above. It found no rule, since it predicted 12% of the places where the color changes from one kind to another, against 10% from the row below, where 50% had been required. It did not measure how a color drifts within one kind.
- **Small disturbances.** At 86 places below the first rows a line changes its color briefly and returns. Of the 42 long enough to compare both ends, 29 start more sharply than they end, 6 the other way, and 7 are equal. This agrees with colors that settle downward.
- **Source.** Both patterns were [[test-log-dots#are-the-other-woven-in-pictures-made-from-pictures-we-hold|compared with 39 other pictures]], rotated and mirrored in every way. No match was found. A bent or oddly resized copy, or one made of slowly changing stripes, could have been missed.

</details>

## XOR

XOR is an operation that combines files bit by bit, so that equal parts cancel and only differences remain. A [[google-plus|Google+ post]] of September 2016 contained the sign ⊕, which can stand for it, and the community member Piecat combined all eight videos in this way. The result had strips of one color, alternately 7 and 8 pixels wide, and the community's wiki considered that they might hide a file or a message.

The strips are only the held frames, because every video has the same rhythm of 7 and 8 frames before any XOR. With one frame kept for each color, the strips vanish, and no pattern stands out: the strongest likeness left is 0.024, and half of 100 comparisons with shifted videos reached 0.025 or more[@7].

::image analysis/fond-page/walk/held.png | The first 3,600 pixels of the result with all saved frames (left) and with one frame for each color (right), in rows of 60
::image Fond_xor_composite.PNG | The original XOR of all eight videos, by Piecat

A message in the exact color values is not excluded, since YouTube's compression would have damaged it. The rhythm had been [listed by Fiddlerblue](https://www.reddit.com/r/UnfavorableSemicircle/comments/4nokol/) in June 2016, and its link to the strips was added by this project.

The post very likely did not refer to XOR or to FOND, because the sign ⊕ begins every title of [[stabilitory-newing|Stabilitory Newing]], another channel of Unfavorable Semicircle, and the post gives that channel's first date beside it.

## Sound

All eight videos have the same soundtrack, bit for bit[@poem-1], as unfavorablist [had found](https://www.reddit.com/r/UnfavorableSemicircle/comments/4nq2l4/) for FOND 0 and 1 in June 2016. Its left and right channels are unrelated (correlation 0.00).

| Time | Left channel | Right channel |
| --- | --- | --- |
| 0:00.0 to 1:27.3 | The passage begins | Alphabet page |
| 1:27.3 to 21:45.2 | The same, starting again every 4:18.2 | [[poem|The poem]] |
| 21:52.5 to 23:19.8 | The same | Alphabet page |
| 24:31.3 to 25:58.6 | The same | Alphabet page |
| To the end, 27:45.1 | The same, cut off in the seventh turn | Silence, as between the pages |

### Right channel

This channel is [[text-in-sound|text played as sound]], in which each character is stored as a number and each number became one height of the sound wave, 100 a second, as [[fend#the-sound|described for FEND]]. A blank is 32, a row has 236 places, and in the poem every character is stored three places higher. A symbol of two or three high numbers takes one place in its row. The channel holds a page with the alphabet, a page with [[poem|a poem of 19 lines]], and the alphabet page twice more. The poem is also in two other works, the series [[fend|FEND]] and the video [[max-tend|MAX TEND]]. From FOND alone, 542 of its 570 letters and punctuation marks agree with the final text, which rests on all three[@poem-15]. The text is on [[poem|the poem's page]]. The method and its checks, in which FOND's alphabet provides the scale for the letters, are on [[poem-extraction#extraction-procedure|the page on its extraction]].

On June 12, 2016, unfavorablist [noticed](https://www.reddit.com/r/UnfavorableSemicircle/comments/4nq2l4/) that the channel starts and ends with a wave "very similar to" one of FEND's, which is the alphabet page.

### The alphabet page

The page is a column of single characters, a to z, then 1 to 9 and 0. Its rows have 236 places, so one character comes every 2.36 seconds, each as a short pulse. The first letter, a, is cut off.

::image analysis/fond-page/walk/alphabet.png | The wave of the right channel in the first 12 seconds. It rests at the level of a blank, and each peak is one character, slightly higher than the one before
::sound analysis/fond-page/walk/alphabet.mp3 | The first 15 seconds of the right channel, in which each beat is one character, b to g

The extraction page explains [[poem-extraction#the-alphabet-page|how the 35 peaks were identified]] and what became of the a. The purpose of the page is not stated anywhere. The community member N25_CT13 suggested in February 2026 that it was a key, and it can serve as one, because it shows the speed, the width of the page and the level of each character.

### Left channel

This channel is loud noise from beginning to end, one passage of 258.196 seconds played 6.45 times without a gap.

::sound analysis/fond-page/walk/repeat.mp3 | Seven seconds from 1:40, one second of silence, then seven seconds from 5:58.2, one turn later. The two passages are the same. This project lowered the volume by 12 decibels
::image analysis/fond-page/walk/left.png | The turns of the left channel, and the wave at the same place in three of them

Three pieces of 4 seconds, from 0:20, 1:51 and 3:20, were compared with every place of the channel. Each returns every 258.196 seconds with a likeness of 0.99 or more, whereas everywhere else, played forward or backward, it is at most 0.126[@8]. The channel as a whole, laid on itself one to six turns later, also agrees at 0.99.

The wave jumps between two levels, about +0.5 and −0.8 on a scale from −1 to 1, as a sound does when it is amplified far beyond its limits. Computer data played as sound was sought and not recognized. An ordinary sound, overloaded, fits the measurements but is not proven.

The source of the passage was not found. It was [[test-log-soundtracks#which-soundtracks-play-a-passage-again-and-is-fonds-passage-in-any-of-them|compared with 560 other soundtracks]], without a match[@9]. A copy at a speed that was not tried, or under a louder sound, would have been missed.

<details class="data" markdown="1"><summary>What kind of sound the left channel may be <span id="fold-data-or-overloaded-sound-the-exact-length-and-other-tests-of"></span></summary>

- **Computer data played as sound.** If each value is held for a fixed time, the wave jumps only at the ticks of a clock. The 399,216 jumps follow no clock from 20 to 20,000 ticks a second. Data smoothed before it was amplified is not excluded, because test sounds made in that way were not recognized either.
- **An ordinary sound, overloaded.** The loudness of two bands of pitch, 300 to 550 and 900 to 1,300 Hz, varies about twice as much as in steady noise. This fits, but uneven loudness could also cause it.
- **Length.** Averaged over all repeats, a turn has 11,386,434.47 samples at 44,100 a second. This is not a whole number, as copies joined at that rate would give. The speed or rate was therefore likely changed after the repeats were joined.
- **At other speeds.** [[test-log-soundtracks#is-fonds-left-channel-data-on-a-clock|A first search]] compared the passage with 16 sounds, slowed up to 16 times, or 64 for one of them. On a scale where 1 is identical, the best score was 0.41, where 0.5 had been required beforehand. As a control, two other videos' sounds, [[crem|CREM]] and [[love|LOVE]], were overloaded and slowed, and were found at 0.84 and 0.81.
- **LOCUS.** Unfavorablist and hellajt heard the sound of the later series [[locus|LOCUS]], sped up, as similar to FOND. The passage slowed 8 to 32 times gave no match there.
- **A report not tested.** After removing noise, unfavorablist [heard](https://www.reddit.com/r/UnfavorableSemicircle/comments/4nq2l4/) "the familiar phasey/warble sounds" underneath.

</details>

### Two lengths, 27:45 and 23:45

YouTube listed the videos at 27:45, but the community found that they played, and opened in the program Audacity, at 23:45, and asked whether minutes were hidden, as in the video [[limit|LIMIT]]. In the copies held by this project the picture ends at 23:45, after 5,700 colors, and the sound at 27:45. This explains the two lengths in a player, though not what Audacity showed. The last four minutes hold only repeats, namely the alphabet page for the third time and the passage of the left channel.

## Repeating the result

The program `fond_read.py` makes the picture, separates odd and even columns, and finds the repeat of the left channel. It does not calculate the surface, for which the programs are named with the evidence of this page. It needs Python with numpy, and ffmpeg ([[repeat#requirements|how to install them]]), and takes about half a minute.

<details class="data" markdown="1"><summary>The three steps, the output, and the program</summary>

1. The eight videos, 322 MB, are downloaded into an empty folder with `python3 get_files.py files.tsv "FOND *" --archive 2019`. The download program and its list are on [[downloading|Downloading the videos]].
2. The program below is saved as `fond_read.py` and started with `python3 fond_read.py FOLDER`, where `FOLDER` is the folder with the videos.
3. It writes the pictures `FOND.ppm`, `FOND-odd.ppm` and `FOND-even.ppm`, and prints the figures given above, among them:

```
colours in all: 45600 = 200 x 228.0
best distances: [200, 400, 600, 800, 1000]
columns: neighbours -0.09, two apart 0.39
rows:    neighbours 0.62, two apart 0.61
the four seconds from 0:20 are heard at:
    20.000 s, likeness 1.000
  1569.175 s, likeness 0.997
   ...
   842.439 s, likeness 0.124   (the best of all other places)
```

::data analysis/fond-page/walk/fond_read.py | The program `fond_read.py`

</details>

## The name

Shortly before FOND appeared, the Reddit user Freezepond had wondered publicly what it would be like to have a video named after them, and believes that FOND was.

<details class="data" markdown="1"><summary>Corrections to this page</summary>

The first is of December 26, 2026, the next four of December 25, the others of December 24.

- **The order of the squares.** It was graded proven. One of its criteria was not met and no later test has replaced it, so the grade is very likely.
- **The bands.** Both patterns were treated as pictures, and no 3D scene was reported. The bands are a list of the corners of a 3D surface, as mnat found.
- **The lines.** It was stated that no rule from row to row was found, and that the disturbed first rows were unexplained. The colors settle downward by a simple rule.
- **Likeness of the rows.** It was attributed to the upright lines alone. The bands have it too, 0.61 against 0.62.
- **One body.** The surface was called connected. As placed, it is two pieces, one box apart.
- **The picture.** The community's composite, shown earlier, has red and blue exchanged, and holds only the first seven videos, 39,900 of the 45,600 pixels.
- **The two patterns.** That tomasfra had separated them in 2016 was not mentioned.
- **The size** of what was sent was given as very probable. It is proven, because the count of colors is exact.
- **The small marks.** Of 86, 29 were said to start sharply and 6 to end so. Only 42 of the 86 could be measured.

</details>

Mirrors: [0](https://youtu.be/3a9LSIXuKNc), [1](https://youtu.be/Jbz7Ayc_zVs), [2](https://youtu.be/6YK1oXbnYvw), [3](https://youtu.be/YXDeKBYz8zs), [4](https://youtu.be/hMLw6API3CU), [5](https://youtu.be/PsgoI1mVnEU), [6](https://youtu.be/pq8C-XmjRl8), [7](https://youtu.be/aaTL_F3HZ6U)
