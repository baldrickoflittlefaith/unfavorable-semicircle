---
title: FEND
also: {second-channel: 3D shapes}
family: Pictures
families: [text-in-sound]
tags: [one pixel per frame, 3D shape, text in the sound, the poem, sound used again, Blender, found by this project, first published by mnat]
summary: "Twenty videos of 28 minutes that send one dark shape twice: first as a small chart, then as the list of small squares that the 3D program Blender very likely made from that chart. Two of their three soundtracks are text, and one of these is a poem."
date: 2016-05-26
until: 2016-06-04
count: "20"
held: "all"
group: second
state: partly solved
shows: "One dark shape, sent twice, as a chart and as a 3D surface of which 55% was sent"
channel: "[[second-channel|Second channel]]"
length: "27:46 each"
sources: [FEND]
evidence:
  - analysis/mnat-repo/solids/fend_turn.py | charts 1 and 2, compared as flat sheets in space
  - analysis/mnat-repo/solids/fend_turn.txt | its results
  - analysis/fend-page/v2/CHECKS.txt | the corrected list of December 25, 2026: what could change, written before the runs
  - analysis/fend-page/v2/plan.tsv | every program that joins the videos, and whether it was run again
  - analysis/fend-page/v2/runs.txt | the results of 21 programs with the old and the corrected list, side by side
  - analysis/fend-page/v2/joins.txt | the 38 entries that differ
  - analysis/fend-page/v2/surplus.txt | the test that the first two frames of a video are surplus, and not the last two
  - analysis/fend-page/v2/fend_read.py | the program on this page: the shape, the test of the second list, and a passage of the text
  - analysis/fend-page/v2/output.txt | what it printed
  - analysis/fend-page/v2/figures.py | draws the order of the boxes, the growth of the second list, and the lid
  - analysis/fend-page/v2/figures.txt | the numbers of squares in these drawings
  - analysis/mnat-round19/fend19b.txt | the lid: squares away from the surface, in FEND and in Blender's list
  - analysis/fend-page/walk/remesh_check.py | gives the program's file FEND.obj to Remesh in Blender 2.79b
  - analysis/fend-page/walk/remesh_check.txt | its results
  - analysis/fend-page/walk/pieces.py | Remesh with and without the option that removes loose pieces
  - analysis/fend-pieces/CHECKS.txt | the test of single loose pieces: criteria written first, and the result on made lists
  - analysis/fend-pieces/planted.txt | its results on the made lists
  - analysis/fend-colors/CHECKS.txt | the second test of single loose pieces, by color: criteria written first, and the result
  - analysis/fend-colors/gate.txt | its results on the made lists
  - analysis/fend-page/walk/pieces_test.py | compares both with the second list
  - analysis/fend-page/walk/pieces.txt | the results
  - analysis/fend-page/walk/stop.txt | the place in Blender's list where FEND stops
  - analysis/fend-page/walk/figures.py | draws the series and the cut through the surface
  - analysis/fend-page/walk/model.py | makes the surface that can be turned
  - analysis/dual-faces/CHECKS.txt | the comparison with Blender: the limits set beforehand, every change, the results and the failed checks
  - analysis/dual-faces/charts2.txt | the three frames of a square in the charts, against 24 ways of taking three corners
  - analysis/dual-faces/sheet.txt | the number of squares that Blender makes from chart 3, box by box
  - analysis/dual-faces/match.txt | the second list compared with Blender's by place, order and corners
  - analysis/dual-faces/control-fend.txt | Blender's list sent through a video made by this project
  - analysis/dual-faces/lead_cross.py | counts the squares without Blender
  - analysis/dual-faces/figure.py | draws the comparison
  - analysis/dual-faces/how_sent.py | draws how one square is sent
  - analysis/dual-faces/fend_model.py | makes the view of the squares as dots
  - analysis/text-pages/fend_check.py | measures the layout and the order of the colors again, from the saved frames
  - analysis/text-pages/fend_check.txt | its results
  - analysis/text-pages/fend_a.txt | measurements of the faint soundtrack
  - analysis/text-pages/fend_a_control.txt | single clicks saved in YouTube's format, for comparison with it
  - analysis/ramps/fend.py | the first reading of the three charts
  - analysis/ramps/fend_silhouette.py | redraws the shape from the rest
  - analysis/point-order/lead_check.txt | the order of the points in a cube
  - analysis/poem-page/sound_checks.txt | the soundtracks compared bit for bit, with times and levels
  - analysis/fresh-reader/fend_by_hand.txt | the picture's figures repeated from the words of this page (program beside it)
  - analysis/fresh-reader/fend_fond_text_by_hand.txt | the first line of the poem read again from FEND 12 and FOND 0, with a program of its own
  - analysis/diagrams-sound/fend_key.py | draws how three squares are read as a picture
---
FEND 0 to 19 are twenty videos, posted between May 26 and June 4, 2016. Each shows nothing but one plain color after another for 27 minutes 46 seconds. A color is stored as three numbers, for red, green and blue, and three numbers can also give a [[3d-composites|position in space]]. In this way the colors of the series draw one surface, a flat plate from which a dark shape stands out. It comes first as a **chart**, a regular net of 99 × 99 squares, and then again as a list of 303,930 much smaller squares, called the **second list** here, which breaks off.

::cloud models/fend-surface@-0.25,0.2,1.65 | The surface obtained from the chart in FEND 1 by using the color of each frame as the position of a point. The dark shape is orange and lilac, and the plate blue and gray. The second list repeats only the orange and blue parts. The colors and the shading were added, and the roughness reduced, by this project | From the front @-0.25,0.2,1.65 | From the right @0.45,0.25,1.55 | From the side @1.35,0.1,1.55

::video series/fend-0

Five of the videos also carry [[poem|a poem of 19 lines]] in their sound, and six the alphabet and the digits, as [[text-in-sound|text played as sound]]. The words of certainty in the table are used [[how-this-project-works#degrees-of-certainty|with fixed meanings]].

<span id="certainty"></span>

| Statement | Certainty |
| --- | --- |
| The videos [are to be joined](#layout-of-the-series) in the order of their numbers | Proven. The rhythm of three frames runs on from video to video without a break |
| The first two frames of each video [are surplus](#the-first-two-frames) | Very likely |
| Chart 2 [is chart 1, turned](#layout-of-the-series) | Very likely |
| Three frames belong together | Proven. 8,913 of 9,552 clear changes fall on the same place in a rhythm of three, where chance gives a third |
| They are [three corners of a square](#from-colours-to-squares) | Very likely |
| The chart and the second list [show the same shape](#the-second-list) | Proven. The depths of the two agree at 0.966, and at 0.034 at most in 200 shuffled orders |
| The list was made from the chart [with the tool Remesh](#the-program), part of the 3D program Blender | Very likely |
| A second layer behind the dark shape [is the lid](#the-lid) with which Remesh closes the surface | Very likely |
| The version of Blender | [Unknown](#the-version) |
| Two of the three soundtracks [are text](#the-sound) | Proven. The heights of the wave are the codes of characters, and give an alphabet and a poem of 19 lines |
| The third is [what rounding leaves of a nearly silent sound](#sound-a) | Likely |
| Whether the third was put there on purpose | Unknown |
| What the shape represents | Unknown |

## Layout of the series

::image analysis/fend-page/v2/series.png | Layout of the series. The upper part shows the videos 0 to 19 in the order of their numbers, with the parts of the list drawn to scale. The lower part shows the three charts of 99 × 99 squares, in which each square has the average color of its three frames

Each FEND video has 50,002 **frames**, or single still pictures, 30 a second. The first two are [surplus](#the-first-two-frames), as in [[slim#start-of-each-video|SLIM]]. The other 50,000 of each video, joined in the order of the numbers, make one list of 1,000,000 colors, as tomasfra [counted](https://www.reddit.com/r/UnfavorableSemicircle/comments/4mr1ez/) in 2016:

| Part | Squares | Places in the list | Content |
| --- | --- | --- | --- |
| Chart 1 | 99 × 99 | 1 to 29,403 | A gradient |
| Chart 2 | 99 × 99 | 29,404 to 58,806 | A gradient |
| Chart 3 | 99 × 99 | 58,807 to 88,209 | The surface with the dark shape |
| Second list | 303,930 | 88,210 to 999,999, from 21:13 of FEND 1 | The surface again, in smaller squares |
| End | Unfinished | 1,000,000 | One corner of the next square |

FEND 0 holds chart 1 and most of chart 2. FEND 1 holds the rest of the charts, and with it the whole shape. The other eighteen continue the second list. What charts 1 and 2 are for is unknown.

Chart 2 is very likely chart 1, turned by 90.01 degrees, a quarter, about the blue axis. [[words#term-mnat|mnat]], a member of the community who works independently of this project, [published this](https://github.com/MaheshNat/unfavorable-semicircle) on December 25, 2026, with [details in a list of findings](https://github.com/MaheshNat/unfavorable-semicircle/blob/main/findings/findings.jsonl), and this project repeated it [@1]. The fit has an error of about one step of the net, more than the criterion set beforehand allowed, so the turn is not graded proven.

<span id="the-first-two-frames"></span>

<details class="data" markdown="1"><summary>Why the first two frames of each video are left out, and what this changes</summary>

In FEND 0 the surplus is seen in the rows of chart 1. One row takes 297 frames, and at its end the color jumps back. The first jump follows the 299th frame of the video, so the first row begins with the 3rd.

In the later videos it is seen in the rhythm of three. The change of color is larger between two squares than between the corners of one square. If the last two frames of a video belong to the list, the changes into them follow this rule; if the first two are surplus, the changes into them need not. Both were compared over FEND 2 to 19, with 2,000 random choices of frames from elsewhere in the same videos [@2]:

| Changes measured | Between squares, against inside a square |
| --- | --- |
| Random choices, middle value | 2.8 times as large |
| Into the last two frames | 2.5 times as large |
| Into the first two frames | 0.2 times as large, less than in any random choice |

Each number is the ratio of the averages of the squared changes, taken on a logarithmic scale. A further test compared both pairs of frames with the colors that the net of chart 2 requires at the join of FEND 0 and 1. It was inconclusive, because the errors of the video are as large as the difference looked for.

The effect on the results is small. Until December 25, 2026, this project joined the first 50,000 frames of each video. Three frames keep the same group in both ways of joining. Of the million entries 38 differ, two at each of the 19 joins: they belong to one square of chart 2 and 24 squares of the second list, and one more square is complete at the end. [The 21 programs behind the published figures](/wiki/file/analysis/fend-page/v2/runs.txt) were run again. Published counts change by at most 17 squares, and no conclusion and no visible part of a picture changes. The cause of the two frames is unknown; [[test-log-sizes#is-there-one-rule-for-how-the-videos-start|the test log]] compares them with the starts of other videos.

</details>

<details class="data" markdown="1"><summary>How the charts are built, and how the community explained them <span id="fold-the-colours-of-the-charts-the-turn-from-chart-1-to-chart-2-a"></span></summary>

- **Chart 1.** Red rises from top to bottom, green and blue fall from left to right.
- **Chart 2.** Green rises from top to bottom, red rises and blue falls from left to right.
- **The turn.** As points in space, both charts are flat sheets of the same size, and one step of the net is 2.57 levels long in both. A turn of 90.01 degrees, fitted on every second square, carries chart 1 to chart 2 in the order sent. On the other squares it misses by 2.4 levels, about one step of the net; the criterion set beforehand was 1.5. The error comes from small bumps in both sheets, of 1.1 and 1.2 levels, which differ from one chart to the other. A net of squares looks the same after a quarter turn, so the turn is seen in the slope of the sheets and not in the order.
- **Chart 3.** Red rises from left to right, green from top to bottom. The dark shape is in the blue. The last three squares are missing: their nine frames already have the color with which the second list begins.
- **tomasfra** [saw on the first day](https://www.reddit.com/r/UnfavorableSemicircle/comments/4l6mwk/) that the brightness changes in groups of three, measured the first gradient as 99 high, and asked whether a hidden 99 × 99 picture lay behind it.
- **N25_CT13** suggested by May 26, 2026, that the charts are 100 × 100 images "disguised as 3 interleaved 99x99 images in a trench coat." This is right: the first frames of all the squares form one 99 × 99 picture, and the second and third frames form two more, each moved by one step.

::image fend_sections.full.png | The community's explanation, drawn from chart 3. At the top is the chart in rows of 297 frames, and in the middle its first, second and third frames as three pictures of 99 × 99. At the bottom right the three are moved back by one step and joined, 100 × 100. The "9 pixels missing" are the frames of the last three squares

::image FEND_object_in_2-d_composite.full.png | The dark shape of chart 3 in the community's picture, in which red and blue are exchanged. The bands above and below belong to the neighboring parts

Laid out in rows, everything after the charts looks like plain stripes ([Tomas F's full composite](http://tomasf.se/projects/semi/FEND_composite.png), [[test-log-pictures#which-composites-on-the-wiki-differ-from-the-videos|with red and blue exchanged]]). No row length fits, because it is not a flat picture.

</details>

## From colors to squares <span id="from-colours-to-squares"></span>

Each frame is one point, for which red gives the distance across, green the distance down, and blue the depth. One step of a color number, from 0 to 255, is called a **level**, and is the unit of length on this page. Low blue is called "dark", and is drawn nearest to the viewer.

Three frames are one square. With the corners numbered from the top left, corners 2, 3 and 1 are sent, in that order, and corner 4 is left out:

::image analysis/dual-faces/fend-square.png | One square of chart 3, which is a net of such squares, drawn by this project. The colors and numbers on the right are three real frames. This square was chosen because the video has kept its red and green best

Each chart is a net, whose 99 × 99 squares join at their corners, which makes 100 × 100 points, and are sent row by row. In chart 3 red and green only repeat the place in the net. Blue lifts each point out of the plane, and so gives the surface its form.

The groups of three are seen in the changes from frame to frame. After the charts, 9,552 changes exceed 6 levels in at least one of the three numbers. Of these, 8,913 fall on the same place in a rhythm of three, where chance would put a third [@3]. The rhythm runs on from video to video without a break, which shows that they are one list.

The alternative explanation, that one color was held for three frames, predicts the same rhythm but no movement inside a group. In the charts there is movement, and it fits corners 2, 3 and 1 best, though less clearly than the criterion set beforehand required. The reading as corners of a square is therefore graded very likely and not proven. In the second list the squares are as small as the errors of the video, so there the corners show only [on average](#corners).

<details class="data" markdown="1"><summary>The corners in the charts: the measurement and its control</summary>

Brightness is the weighted sum of red, green and blue that a video stores. That of the second and third frame is given relative to the first, in levels, as an average over a chart. For the controls, this project sent nets with the same gradients through a video of the same quality, once for each of the 24 ways of taking three corners in order, and once with a held color.

| Chart, frame | FEND | Control with corners 2, 3, 1 | Control with a held color |
| --- | --- | --- | --- |
| Chart 1, second | 0.54 | 0.55 | −0.08 |
| Chart 1, third | 0.99 | 1.00 | −0.08 |
| Chart 2, second | 1.28 | 1.26 | −0.02 |
| Chart 2, third | −0.30 | −0.24 | −0.01 |
| Chart 3, second | 1.24 | 1.28 | 0.02 |
| Chart 3, third | −0.64 | −0.55 | 0.01 |

With color included, corners 2, 3 and 1 are the nearest of all, at 0.34 levels; the next choice is at 0.62 and the held color at 0.68. The criterion set beforehand, three times nearer than the next, was not met. These distances take brightness and the two color values of the video together. The table shows brightness alone, which the video keeps better, and there the agreement is closer. That restriction was made after looking.

</details>

## The second list <span id="the-shape"></span>

For comparison with chart 3, each square of the second list is reduced to the average of its three frames. Red and green then give a place in a picture, and blue the brightness there:

::image analysis/diagrams-sound/fend-key.png | The steps by which the second list becomes a picture. Each square gives one dot, and places to which no square was sent are black

The picture shows the shape of chart 3. Each square of the chart was compared with the average blue of all small squares within one level of its place. The picture reaches 5,627 of the 9,801 squares of chart 3, and there the [[words#term-match-correlation-or-likeness|likeness]] of the two blues is 0.966 [@4]. With the places shuffled, the best of 200 tries was 0.034.

The list goes through space box by box. If a cube around the surface is cut in half in all three directions, which gives eight boxes, the list finishes one box before it begins the next. In the names of the boxes, "dark" and "light" mean the near and the far half of the cube.

## The program: Blender's Remesh <span id="the-program"></span>

[Blender](https://www.blender.org/) is a free 3D program. Its tool **[Remesh](https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/remesh.html)** builds the surface of an object again from small squares. It encloses the object in a cube, halves the cube in each direction, then each box again, and so on, and makes one square wherever the surface crosses a side of one of the smallest boxes:

::image analysis/fend-page/walk/remesh.png | The method of Remesh. The upper part shows a real stretch of chart 3, 26 levels long, cut along one row of the net and drawn to scale. The lower part shows the order in which Remesh lists the eight large boxes, which is the same as in FEND. Inside each box the same rule applies again

This project gave chart 3 to Remesh, in Blender 2.79b ([why this version serves](#the-version)). The cube is 283 levels wide, because the object fills 0.9 of it at the usual value of the setting "scale". Eight halvings make the smallest boxes 1.1 levels wide. Only the number of halvings was chosen to fit. The result has 525,836 squares. FEND agrees with them in order and corners, and nearly in number, up to square 289,739. This is the last calculated square to which one of FEND's could be assigned [@5]. [Two of the criteria](#missed) set beforehand were not met, which is one reason why the tool is graded very likely and not proven.

::image analysis/fend-page/v2/order.png | Comparison of the calculated list with the sent one. The upper part shows each as a picture, in colors that were added by this project and show the place in the list. Where several squares lie behind one another, the first is drawn. The lower part shows the number of squares in each of the five boxes that FEND completes | 3D: models/fend-order@0,0,1.8

### How the two were compared

The first comparison concerns the number of squares. Up to its end FEND has 303,930 squares, and the calculation 289,739, or 4.7% fewer, where the limit was 3%. Seven or nine halvings would give about a fifth or four times as many. A second program without Blender counts by plain geometry how often the surface crosses the grid. In the five complete boxes it finds 303,496 crossings, where FEND has 299,470 squares.

In the second, on the order, squares of FEND were paired with calculated squares at most one step of the grid away. Each pair had to lie further on in both lists than the pair before. At most 41.7% of FEND's squares can be paired so. The errors of the video are as large as the squares, so even a part of Blender's own list, sent through a video made by this project, reaches only 52.5%. If the chart is first mirrored, turned by a quarter or reversed in brightness, only 1.3 to 2.1% can be paired.

<span id="corners"></span>The third comparison concerns the corners. In the paired squares, the three frames agree better with corners 2, 3 and 1 than with any of the 23 other choices, as in the charts. This supports the reading of a group as one of the calculated squares. The lead over the next choice is small, but the same in both halves of the list.

<details class="data" markdown="1"><summary>How the order and the corners of the second list were tested <span id="fold-the-eight-boxes-the-figures-for-order-and-corners-and-the-li"></span></summary>

| Box, in the order sent | Squares in FEND | Calculated |
| --- | --- | --- |
| Left, top, dark | 20,764 | 21,043 |
| Left, top, light | 102,252 | 98,262 |
| Left, bottom, dark | 46,247 | 45,721 |
| Left, bottom, light | 88,491 | 82,506 |
| Right, top, dark | 41,783 | 41,550 |
| Right, top, light | 4,290, then the series stops | 114,140 |
| Right, bottom, dark | None | 14,016 |
| Right, bottom, light | None | 108,598 |

- **Division of the boxes.** The middle of the cube is at red 127.7, green 127.4 and blue 98.2. The numbers of squares depend on it: with blue divided at 106, the first box would have about 23,900 squares.
- **All five complete boxes.** FEND has 299,537 squares and the calculation 289,082. Seven halvings would give 58,260, and nine 1,252,750.
- **The last box.** Up to square 289,739 the calculation has 4,284 squares in it, where FEND has 4,290. The two lists thus stop at nearly the same place. By then the calculation still lacks 3,628 squares of the first five boxes: they lie on the cuts and come later.
- **Strays.** Another 103 squares of FEND belong to earlier boxes. Errors of the video put them just across a middle line, into the last two.
- **Second program.** `lead_cross.py` finds 299,470 squares of FEND in the five boxes, and not 299,537, because it places the middle of the cube slightly differently.
- **Order.** The control used 20,000 squares. As many from the same parts of FEND reach 43.0%.
- **Order inside the boxes.** Blender holds back the squares that lie on the cuts between boxes and lists them later. The same boxes without this rule pair 29.3% of the squares.
- **Corners.** The places of the three corners around the middle of their square were compared with those calculated. The agreement (correlation) is 0.191, against 0.160 for the next choice, on a scale where 1 is exact. In the control, where corners 2, 3 and 1 were put in, it is 0.336 against 0.273.
- <span id="missed"></span>**Criteria.** Two criteria set beforehand were not met. One is the number, above. The other concerns the rule that holds back squares on the cuts. With it 41.7% of the squares can be paired, without it 29.3%. The difference was to be 15 points and is 12.4.

[[test-log-colours#are-dual-and-fend-lists-of-faces-from-blender|The test log]] has the whole test.

::image analysis/fend-page/v2/fend-order.png | The second list as a picture at four stages, in the order sent. The orange lines are the middle of the cube. The dark part of each quarter comes before the light part, because low blue comes before high blue

</details>

### The lid

Behind the dark shape the second list has another layer, which chart 3 does not contain. mnat [described it first](https://github.com/MaheshNat/unfavorable-semicircle), as the closing of an open surface, and this project confirmed it on December 25, 2026. Chart 3 is an open sheet, whereas Remesh makes closed surfaces and therefore covers parts of the back of the raised shape, at the height of the plate:

::image analysis/fend-page/v2/lid.png | The lid as sent and as calculated. The upper part shows the squares more than 8 levels away from chart 3, in orange, over chart 3 in gray. The lid ends at the middle because the light boxes to the right of it were hardly sent. The lower part shows a cut at green 214 from red 40 to 190, with the side of the viewer above. Heights are drawn at about a quarter of their scale | 3D: models/fend-lid@0,0,1.5 | Front @0,0,1.5 | From below @0,-1.25,1.5

Of the 2,183 such squares that Remesh makes up to the place where FEND stops, 98.7% have one of FEND's within 3 levels [@6]. In the other direction, 84.7% of FEND's 2,323 have a calculated one as near. If the calculated squares are mirrored, turned or moved first, at most 22% agree. This is further evidence for Remesh, because chart 3 itself has no lid. [[test-log-colours#what-is-the-lower-layer-in-fends-second-list|The test log]] excludes a second object, a second list and a shifted copy. The remaining 356 squares of FEND lie over the same places, mostly 3 to 5 levels lighter than the calculated lid.

### Certainty of the program

Another program with the same method would give the same list, and nothing in the videos could distinguish the two. None was tested, because PolyMender, by Tao Ju, who published the method, [could not be obtained](/wiki/file/analysis/blender-remesh/CHECKS.txt). A program that only sorts points into boxes would explain the order, but not the number of squares in each box.

The squares that the calculation lacks are [[test-log-colours#why-has-fend-more-squares-than-the-calculated-list|partly explained]]. Remesh removes pieces that are not joined to the rest, which leaves the black holes in the drawing above. With this option off, the calculation gives 297,860 squares in the five boxes instead of about 289,000, close to FEND's number, but no holes. Of the ten largest pieces that the calculation removes, FEND has two almost whole and lacks one almost completely. The option was therefore likely on, and slightly different pieces came loose for the maker than in the calculation. Small errors in the blue of chart 3 can cause this, but it is not shown that they cause the whole difference. [[test-log-colours#which-loose-pieces-are-in-fends-second-list|Which pieces were sent is not known]]: a method that uses the running numbers of the squares was right for 74.8% of the pieces on lists made for the test, where 80% was required, and was not applied to FEND. A second method, [[test-log-colours#can-the-colors-alone-show-which-loose-pieces-are-in-fends-second-list|by the colors alone]], was right for 91.2% of the pieces it decided, but called 21.6% of the absent pieces present, where at most 15% was allowed. It was not applied to FEND either.

The step by which three corners were selected is unknown. No tool tried by this project picks corners 2, 3 and 1, and Blender's own tool for cutting squares into triangles takes three others. The later series [[slim#the-surface|SLIM]], of October 2016, sends the same three corners of each square, also in the order of Remesh. The step was thus used at least twice.

### The version

The test used a version later than the videos. FEND is of May 2016, when 2.77a was current, and 2.79b was published in March 2018. It can stand for 2.77a because the program file that makes the squares and sets their order is [identical in 2.77a, 2.78c and 2.79b](/wiki/file/analysis/blender-versions/remesh_unsubdivide.txt). The second file, which passes the settings on, has no differences either. Version 2.77a was read as source code and not run. Version 4.2.23, of years later, was run and gives the same list, so the videos do not show the version ([[test-log-colours#which-versions-of-blender-can-stand-for-one-another|all comparisons of versions]]).

## The part that was not sent

The series stops at exactly one million frames, about 55% of the way through the calculated list. Most of the right half was still to come, since no point sent has a red above 176, although chart 3 goes to 253. The rest would have filled about thirteen or fourteen more videos.

The missing part can be calculated, because chart 3 is complete but for its last three squares. If the list was made from chart 3, it holds no more detail than the chart, although its squares are smaller.

<details class="data" markdown="1"><summary>Other views of the series in 3D <span id="fold-the-squares-as-dots-the-whole-series-with-its-first-two-char"></span></summary>

[[locus#comparison-with-blender|LOCUS]] and [[dual#the-triangles|DUAL]], two later series, are also 3D shapes sent box by box.

[The second list as dots](/3d#models/fend-complete@-0.2,0.12,1.35), with the squares that were not sent in yellow, shows the squares themselves: one in nine is drawn. With the charts included, there are three more sheets, which cut through the plate ([Tomas F's model](http://tomasf.se/projects/semi/stl.html?path=FEND_composite3D.stl)):

::cloud all/fend | The colors of all twenty videos as points in space, as posted

</details>

## Subject of the shape <span id="what-it-represents"></span>

What the shape represents is unknown. Its outline was compared with ready-made outlines, and no source was found:

| Collection | Best overlap | A true source would give |
| --- | --- | --- |
| [[test-log-pictures#fends-shape-among-real-islands|13,044 outlines from a public data set]] | 0.63 | Not measured |
| [[test-log-colours#are-dual-and-fend-made-from-drawings-in-the-free-collections|26,599 free drawings and 21,949 font characters]] from before May 2016 | 0.55 | Usually 0.88 or more |

An overlap of 1 means that two outlines cover the same area.

## The sound

| Sound | Videos | To the ear | Content |
|---|---|---|---|
| A | 0, 1, 3, 6, 8, 13, 15, 18, 19 | Faint scratching from 0:00.2 to 0:02.0, then silence | [Nearly nothing](#sound-a) |
| B | 2, 4, 10, 11, 16, 17 | A "heartbeat" to 1:27.3 | The alphabet from b to z and the digits ([[fond#the-alphabet-page|described with FOND]]) |
| C | 5, 7, 9, 12, 14 | A throb or rumble to 20:17.9 | [[poem|A poem]] of 19 lines, very likely [[poem#identity-with-the-poem-the-creator-mentioned|the one mentioned in 2022]] by an account that is likely the creator's |

Within each group the sound is identical, bit for bit [@7]. The order of the three among the videos follows no known pattern.

::sound analysis/fend-page/walk/heartbeat.mp3 | The first 15 seconds of sound B, which joeybug69 [likened to a heartbeat](https://www.reddit.com/r/UnfavorableSemicircle/comments/4lb0yt/) in May 2016. Each beat is one character, beginning with the rest of a and continuing with b to g

Each character is one height of the sound wave. A computer stores a character as a [number](https://en.wikipedia.org/wiki/ASCII): a blank is 32, a is 97, b is 98. In sounds B and C these numbers are the heights of the wave, 100 a second. Silence stands for 128, so the numbers of the letters lie below it, and that of a blank far below. Both pages are mostly blank, and the wave therefore rests [[dc-offset|far off center]], as unfavorablist [noticed in May 2016](https://www.reddit.com/r/UnfavorableSemicircle/comments/4lb0yt/): at −0.755 in B and −0.732 in C, on a scale from −1 to 1, where a blank belongs at −0.75. In C every character is [[poem-extraction#three-places|stored three places higher]], so its blank belongs at −0.727.

::image analysis/poem-page/wave.png | Twelve hundredths of a second of sound C, in FEND 12, with the dots one hundredth of a second apart. "Level" is here the height of the wave, on a scale where silence is 128. Neighbors disturb each other with ripples, called the "smear", and "byte" is the number of the character without them and without the three added places

The text runs down the page. In sound B a letter or digit comes only every 2.36 seconds, with 235 blanks before the next. If the page is written in rows of 236 characters, they therefore stand one below the other. In rows of the same width, the letters of the poem in sound C also run downward, in a winding column. This project read both sounds on December 23, 2026, and [[poem-extraction#extraction-procedure|the page on the poem's extraction]] has the full procedure with its checks. The other characters on the poem's page [[test-log-sound#what-are-the-characters-scattered-around-the-poem|behave like random filling]].

::image fend.peaks.full.webp | Sound B, with 26 large and 10 small peaks, which can also be seen [in the sound viewer](/wiki/sound-viewer#series/fend-2&t=76&s=14&f=0-1000). The first large one is what is left of the letter a, which is cut off. The other 25 are b to z, and the small ones the digits

<span id="earlier-work-on-the-sound"></span>

<details class="data" markdown="1"><summary>Earlier work on the sound by the community</summary>

- **unfavorablist** found the three groups in 2016, by mixing pairs of soundtracks with one turned upside down, so that identical sound cancels to nothing. The community wiki leaves out FEND 18 and 19, but unfavorablist's own [list on Reddit](https://www.reddit.com/r/UnfavorableSemicircle/comments/4m85ct/) has them.
- **ben's fractals** saw in February 2026 that the pulses in B and C are [sinc-shaped](https://en.wikipedia.org/wiki/Sinc_function), a peak with ripples on both sides, and worked out that the sound had been stretched up from a very low sample rate. This is correct: each pulse is one character. They also saw that the right channel of [[fond]] 5 moves from sound B to sound C.
- **N25_CT13** counted 25 or 26 big peaks and 10 small ones in B in the same month, and suggested A to Z and 0 to 9. This is also correct. On November 8, 2024, they had already written that the sound is probably ["encoded text using spike heights as an alphabet"](https://discord.com/channels/193619269794267137/201593678899314688/1304443554411577364). Dom had concluded on June 7, 2021, that the data under the same sound in MAX TEND "[is one-sample spikes](https://discord.com/channels/193619269794267137/201593678899314688/851514433754497045)."

::image fend.sinc.full.webp | One of the sinc-shaped pulses, in FEND 5
::image fend.fond.full.webp | The passage in FOND 5 from sound B to sound C, above the same sounds in FEND 5 and FEND 16

[[fond|FOND]] and [[max-tend|MAX TEND]] hold the same two pages of text. [[soundtracks]] lists which videos share a sound.

</details>

### Sound A

Sound A is almost silent. thisiss [found in May 2016](https://www.reddit.com/r/UnfavorableSemicircle/comments/4l6mwk/) that it is not entirely so. Its highest value is 1.1 steps of ordinary 16-bit sound, which has 32,768 steps up to full height, and nearly all of it is exactly zero. The rest resembles what the sound format makes of a few single values one step away from zero, each spread over its neighbors. A program that rounds a nearly silent sound to whole steps leaves such values. What the sound was before cannot be determined, because a remainder of some processing, or something put there on purpose and made too faint, would give the same result.

<details class="data" markdown="1"><summary>Measurements of sound A, and why parts of it seem to play backward</summary>

Measured from the decoded file of FEND 0:

- **Duration.** The sound lasts from 0.25 to 1.99 seconds. Within that time 65% of the samples are exactly zero, and after it all are, to the end of the video.
- **Strength.** The typical value is 0.03 of a step. Saved as 16-bit sound, only 107 of 73.5 million samples differ from zero, each by one step.
- **Purpose.** The measurement does not show whether the sound was intended. If it was, its content is lost, because hardly any of it reaches one step.
- **Pitch.** 71% of its energy lies between 5,000 and 10,000 Hz and none below 500. It is not a quiet copy of B or C, whose energy lies below 50 Hz.

The mirrored patterns come from the file format. ben's fractals noticed that FEND 1 seems to play forward, then backward, over and over. The drum program ReCycle, from the 1990s, did this to lengthen the end of a drum sound. N25_CT13 found a similar "flip" at the end of the scratching, and suspected an encoding artifact. In a test by this project, pieces of 1,024 samples do occur backward nearby in sound A, with a likeness of up to 0.996. For comparison, 40 single clicks of one step were placed in silence and saved in Vorbis, the format of this soundtrack. At three of four quality settings the result has the same mirrors, with a likeness of up to 0.984 to 0.997 [@8]. At the lowest setting nothing of the clicks was left. The format alone therefore makes such mirrors, and they do not indicate a sound played backward.

::image fend1.reversed.1.full.webp | Pitches in FEND 1, with arrows at places where the sound mirrors itself
::image fend1.reversed.2.full.webp | The wave of FEND 1 at a place where it reverses its direction

</details>

## Repeating the result

The program `fend_read.py` makes the shape and reads the beginning of the poem. It needs Python with numpy, and ffmpeg ([[repeat#requirements|installation]]), and takes about a minute.

1. Download the twenty videos, 95 MB, into an empty folder with `python3 get_files.py files.tsv "FEND *" --archive 2019`. This download program and its list are on the page [[downloading|Downloading the videos]]; `2019` picks one of two public archives.
2. Save the program below as `fend_read.py` and start it with `python3 fend_read.py FOLDER`, where `FOLDER` is the folder with the videos.
3. It writes `FEND.pgm`, a picture, and `FEND.obj`, the surface, which Blender and other 3D programs open. FEND 0 is not used, because it holds only the first two charts.

::data analysis/fend-page/v2/fend_read.py | The program `fend_read.py`

```
videos read: FEND 1 to 19
chart 3: likeness of red with the place across 0.9998
         likeness of green with the place down 0.9999
second list: 303930 squares
  squared step after the 1st, 2nd, 3rd frame: 1.8, 2.0, 11.9
  blue against chart 3, as sent: likeness 0.87, usual difference 7.2
  blue against chart 3, shuffled: likeness 0.00, usual difference 40.1
```

::image analysis/fend-page/walk/program-picture.png | The picture `FEND.pgm`, with chart 3 on the left, its blue as brightness, and the same from the second list on the right. Black places were not sent | 3D: models/fend-complete@-0.2,0.12,1.35

The step should be largest after every third frame, where a square ends, and the likeness should vanish when the squares are shuffled. It is 0.87 and not 0.966 because single squares are compared here and not averages.

The program also reads the beginning of the poem from FEND 12, and gets 50 of 58 letters right [@9].

<details class="data" markdown="1"><summary>How the program reads the beginning of the poem, and what it prints</summary>

The program is given no word of the poem. It knows that a blank is 32, that 100 characters are played a second, and that the first 25 characters of sound B stand for b to z. Two further rules are needed:

- A lone letter leaves ripples of about 6% of its height on its neighbors, alternately above and below. The program subtracts them, beginning with the highest character. Of the 441 samples that a character lasts, it uses the one at which the least remains unexplained.
- A symbol that cannot be identified is stored as two or three numbers of 128 or more, but takes only one place in its row. If each number is given a place of its own, the rows shift at the first symbol and the text is lost after two letters.

The program prints the page in rows of 236, of which the left edge is shown here. A `#` is a symbol that cannot be identified, and `//` ends a line of the poem:

```
  2  B
  3  z
  4
  5  t
  6  h
  7  e
  8
  9  s
 10  w                                   p
 11  i                      2
 12  m                                            #      .
 13  g           #
 14                           #
 15  o                                                       u
 16  f                                          -
 17
 18  t             w                                            ?
 19  h
 20  e
 21   square                                              _
 22         m
 23         a                               d  +
 24         n                             6   #
 25         //                                  #
 26          u            i                      #
```

The program begins at the capital B and goes on to the next character below or on the right; where there is none, it skips one blank. It prints what it finds in the first two and a half minutes, of which the rows above are the first minute:

```
Bz the swimg of the square man//uhe tidf of uif seawatfr//seeps beneath th
```

The words are "By the swing of the square man, the tide of the seawater, seeps beneath th…". Of the 58 letters, 50 are right, and the others are off by one place in the alphabet, as "swimg" for "swing". The compression of the sound causes this. The poem's page combines three copies, which removes nearly all errors. The marks further to the right belong to the page too, and are [[poem-extraction#symbols-of-more-than-one-byte|not explained]].

</details>

<details class="data" markdown="1"><summary>The surface in Blender: how to repeat the count of squares</summary>

1. `FEND.obj` is opened with File, Import, Wavefront (.obj), with "Forward" set to Y and "Up" to Z. The view from below (Ctrl and 7 on the number pad) shows it as in the picture.
2. The modifier Remesh is added, with the mode "Smooth", the [octree](https://en.wikipedia.org/wiki/Octree) depth 8 (the number of halvings) and the scale 0.9. "Remove Disconnected Pieces" stays on.
3. In [version 2.79b](#the-version) the result has 523,450 squares, of which 288,651 lie in the first five boxes ([counted by a script](/wiki/file/analysis/fend-page/walk/remesh_check.py)). Depth 7 gives 76,090 in all, 60,812 of them in the five boxes, and depth 9 2,277,396 and 1,252,351.

The small difference from the 525,836 above comes from another way of averaging the frames.

</details>

## Thumbnails

On June 5, 2016, Fiddlerblue reported that the thumbnails of downloaded copies changed each time the file was selected on a computer; on YouTube they stayed the same. tomasfra explained this as an accident: the picture is so small that the thumbnail program was [reading unused memory](https://www.reddit.com/r/UnfavorableSemicircle/comments/4mpx46/).

<details class="data" markdown="1"><summary>Corrections to this page</summary>

December 25, 2026:

- **The list begins two frames later in each video.** The page joined the first 50,000 frames of each video and counted 303,929 squares, with two corners left over. The first two frames are surplus: there are 303,930 squares and one corner.

December 23, 2026:

- **One frame is one point.** The page said that a color lasts three frames, and counted 333,334 colors. The three frames are three corners of a square and differ slightly.
- **The charts have 100 × 100 points.** The page gave 99 × 99 and rejected N25_CT13's reading, which was right. An earlier version also said that the three charts take turns. They follow one another.
- **The charts are not a key.** The page called chart 3 the key to the rest, and the rest a more detailed drawing. The rest is very likely calculated from chart 3.
- **The missing part** was said to be known only from the chart. It can be calculated in full.

</details>
