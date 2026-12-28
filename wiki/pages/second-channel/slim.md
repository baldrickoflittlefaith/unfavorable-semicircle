---
title: SLIM
family: 3D shapes
tags: [3D shape, computer file as sound, sound used again, Blender, found by this project, in the 2022 answers]
summary: Four twelve-minute videos, the first posted a day after HARVEST. Joined in order, they send one closed 3D surface of 4,710 squares about six times. The surface was recovered from the way its corners are connected, because the colors do not show it. The right side of the sound is very likely a computer file.
date: 2016-10-11
until: 2016-10-13
count: "4"
held: "all"
group: second
state: partly solved
shows: "A 3D surface of unknown subject, recovered from its connections"
channel: "[[second-channel|Second channel]]"
length: "12:00 each"
sources: [SLIM]
evidence:
  - analysis/mnat-repo/solids/slim_harvest.py | the stretch of sound shared with HARVEST
  - analysis/mnat-repo/solids/slim_harvest.txt | its results
  - analysis/slim-mesh/CHECKS.txt | the recovery of the surface and the tint, with all marks, misses and changes
  - analysis/slim-mesh/squares.csv | the 4,710 squares, in the order of the list
  - analysis/slim-mesh/corners.csv | the 4,035 corners
  - analysis/slim-mesh/lead_check.py | tests every corner by itself on the videos
  - analysis/slim-mesh/lead_check.txt | its results
  - analysis/slim-page/corner_count.txt | how many corners fail that test, and the colors of the worked example
  - analysis/slim-page/surface_example.py | finds the worked example, and tests whether the tint was added after the turn
  - analysis/slim-page/surface_example.txt | its results
  - analysis/slim-page/surface_figures.py | draws the worked example and the comparison of colors and surface
  - analysis/slim-page/round7.txt | the beginning of round 7 compared with rounds 1 to 5
  - analysis/slim-page/v2/start.txt | the first frames of each video, and what they show
  - analysis/slim-page/v2/more.txt | the last frames of each video, the tint as the cause of the slow wave, and the turn, measured again
  - analysis/slim-page/v2/again.txt | the main figures of this page, measured again with separate code and on YouTube's MP4 copies
  - analysis/slim-page/v2/sound.txt | the sound, measured again
  - analysis/slim-page/v2/loop.txt | how exactly the left side repeats, in pieces of ten seconds
  - analysis/slim-page/v2/claims.tsv | the statements of this page, each with its source
  - analysis/slim-page/measure.py | measures the files, the turn and the slow wave from the four saved videos
  - analysis/slim-page/measure.txt | its results
  - analysis/slim-page/CHECKS.txt | the test of the rounds, with what was seen before it and the marks set
  - analysis/slim-page/rounds.py | the test itself
  - analysis/slim-page/rounds.txt | its results
  - analysis/slim-page/lead_check.txt | the rounds found again by a second program, one pair of videos at a time
  - analysis/slim-page/clouds.txt | the cloud in each round, the start of the turn, and the turn against changes of color
  - analysis/slim-page/figures.py | draws the older figures
  - analysis/turned-shapes/slim_check.txt | the first comparison of the four videos at every offset
  - analysis/slim-order/clumps.txt | the clumps of the cloud, with two controls
---
SLIM is a series of four videos of twelve minutes, posted from October 11 to 13, 2016. They show 30 frames a second, each of them close to one plain color, which changes at almost every frame.

::video series/slim-0

::image analysis/slim-page/frames.png | The first eight frames of SLIM 0, which last a quarter of a second, enlarged from 50 × 50 pixels. The small dots occur in most videos of the channel and are not part of the list. Frames 2 and 3 are alike [in all four videos](#start-of-each-video)

The video is a list of the corners of small squares. Each frame names one corner by a color. Because the same corner has the same color whenever it returns within one passage through the list, equal colors show where squares meet. Three successive frames give three corners of a square, and 4,710 such squares join into one closed surface:

::cloud models/slim-surface | The surface as calculated, in small steps, and as smoothed by this project. It can be turned. The colors of the video do not give the positions

The four videos, joined in order, send this list about six times. One passage through it is called a **round** here. The connections are the same in every round, whereas the colors change. Drawn as points in space, with red, green and blue as the three distances, the colors of a round form a **cloud**.

The three corners sent of each square, and the way in which the squares join, can be seen in four neighboring squares:<span id="four-squares"></span>

::image analysis/slim-page/corner-example.png | Four neighboring squares in rounds 1 and 2, with the frames that send them and the real colors of their corners. Each square is sent in three successive frames. The first is the bend of the orange line, the other two are its ends. The tint is absent from all six frames, which is why this corner was chosen

The words of certainty are [[how-this-project-works#degrees-of-certainty|defined on a page of their own]].

| Result | Certainty |
| --- | --- |
| The four videos send one list about six times. A round has 14,130 frames | Proven. Frames that are equal are equal again one to five rounds later, 21 to 52 times as often as by chance |
| The list is one closed surface of 4,710 squares. Three corners of each square are sent | Proven. Frames said to show one corner are 8.6 levels apart, and random ones 40.8 |
| The squares are in the order in which Remesh, a tool of the 3D program Blender, writes them ([step 4](#the-whole-surface)) | Proven. Made with Blender: very likely |
| The colors are not positions on the surface. In rounds 1 to 5 a corner has another color each time, without any relation that was found, while the cloud stays the same | Proven. What the colors are is unknown |
| Round 6 has the colors of round 1 again, turned by 51 to 53 degrees and partly changed. The beginning of round 7 repeats round 2 in the same way | Proven for the return, likely for a turn in space |
| In about 60% of every 11.4 seconds, most frames are tinted: one or two of their three colors are lowered by 11 to 13% | Proven. Added after the turn: very likely |
| Each video begins with two additional frames, and then carries 7,200 squares of the list, with one wrong frame at the start | Proven for the two frames, by the places of all later ones. Which corners the first frames show: very likely, because the pattern was seen before it was tested. Cause unknown. [[test-log-sizes#is-there-one-rule-for-how-the-videos-start|YouTube is excluded, and FEND begins in a similar way]] |
| The right side of the sound is a computer file, opened as VOX | Very likely |
| What the surface represents, what the colors are, and which file is heard | Unknown |

## The surface <span id="the-surface"></span>

In the other 3D shapes of the channel, the red, green and blue of a frame [[3d-composites#from-colours-to-points|are a position in space]]. In SLIM they are not the position on this surface, which was read from the connections alone, that is, from the frames that show the same corner:

::image analysis/slim-page/colours-surface.png | The cloud of round 1, one point for each of the 4,009 corners that are sent (left), and the surface, smoothed (right). The added colors show how high a corner lies on the surface. In the cloud they are mixed, because neighbors on the surface are not neighbors in color | 3D: models/slim-colours-surface@0,0,1.8

### One corner as an example

A corner belongs to several squares, so it is sent several times, and within a round always in the same basic color. YouTube's compression changes the color by a few levels, and [a tint](#the-slow-wave) lowers some frames by about 12. Frames are counted from 0, and a level is one step of a color from 0 to 255. Three frames of SLIM 0 serve as the example:

| Round 1 | Red, green, blue | Round 2 | Red, green, blue |
| --- | --- | --- | --- |
| Frame 1,372 | 121, 103, 59 | Frame 15,502 | 109, 97, 103 |
| Frame 1,374 | 121, 103, 63 | Frame 15,504 | 109, 97, 103 |
| Frame 1,385 | 121, 103, 63 | Frame 15,515 | 109, 97, 103 |

Three nearly equal colors could be chance. However, 14,130 frames later, in round 2, the frames at the same three places of the list are equal again, in another color, and therefore show one corner, the ringed one in the drawing [near the top](#four-squares).

The three successive frames of a square are one corner and its two neighbors. The fourth corner, opposite the first, is left out, as in [[fend|FEND]], and is supplied by the neighboring squares. The square at the upper left, frames 1,325 to 1,327, does not send the ringed corner, while the other three do, so that its missing corner can only be the ringed one.

### The whole surface <span id="the-whole-surface"></span>

Joined in the same way, all 4,710 squares form one surface without an open side [@1]. The steps were:

1. Places that show one corner were identified. Every pair of the 14,130 places in a round was given a score for how well its colors agree in all six rounds, and 22,610 pairs passed. As a control, each round was shifted by a different number of frames, after which 234 passed [@2].
2. The squares were shown to lie on a grid, like the outside of a pile of equal dice. On such a grid every path along the edges that returns to its start has an even number of steps. In SLIM only 3.3% of the closed paths are odd, because of a few false pairs. When corners were exchanged between squares at random, over 50% were.
3. The squares were laid down one after another, each only if one position fitted the corners already there clearly better than all others. Their order in the list was not used. The largest piece had 2,256 squares. In 6,661 cases a corner was reached by a second route, and it always came to the same place. With corners exchanged, no piece grew past 3 corners.
4. The order was compared with that of [[3d-composites#order-by-boxes|Remesh]], which sorts squares by their place on the grid, box by box, so that it can be tested on a part of a surface. None of the 2,148 pairs of squares that follow each other in the list breaks this order, whereas about half of random pairs do in a shuffled list [@3].
5. The remaining squares were placed. Each must lie, in that order, between its neighbors in the list, and among the places left the best fit was taken. This placed 4,708 of the 4,710 squares, and the last two had one possible place each. As a test, 300 of them were removed one at a time, and all returned.
6. The resulting surface is closed. It has 4,710 squares and 4,035 corners, in one piece. Of the corners, 26 are never sent and are known only from the squares around them.

A separate test took the 3,232 corners that are sent three times or more, each by itself. The frames said to show one corner are typically 8.6 levels apart, mostly because of the tint, against 40.8 with the list moved by some hundreds of frames, which is the distance of two random frames[@10]. All corners but one pass, so no larger part of the surface is wrongly filled. The program `slim_surface.py` in the box "Check this page" sets its own criterion, and there two of the 3,232 fail. The 777 corners sent only once or twice were not tested in this way. Separate code gave the same three figures (8.6 and 41.0 levels, one corner). In a second copy of SLIM 0, 2 and 3, YouTube's MP4 files, which were compressed separately, the two distances are 7.9 and 42.0 levels.

Other software with the same order as Remesh would give the same list, and none was tested. Remesh uses a method published by Tao Ju, whose own program PolyMender [could not be obtained](/wiki/file/analysis/blender-remesh/CHECKS.txt). Because Remesh places each corner somewhere inside a box of its grid and only the box is known, fine detail is lost.

<details class="data" markdown="1"><summary>How well the surface and its grid were checked <span id="fold-further-checks-limits-that-were-not-met-and-the-size-of-the"></span><span id="fold-further-checks-missed-limits-and-the-size-of-the-grid"></span></summary>

- **Squares and triangles.** Taken as triangles, the groups of three join only at two of their three sides. The side from the second to the third corner never meets another. In a square with one corner left out, that line is the diagonal, which no neighbor shares.
- **Choice of the three corners.** There are 24 ways to send three corners of four in some order. The one described gives 7.2 levels between the frames of a corner, and the next best 17.1. This was measured by a third program, which counts all pairs of frames together, so its figure differs from the 8.6 above.
- **Other arrangements.** The rule of Remesh takes the directions of the grid in a fixed order. With the directions exchanged or reversed, in 11 other arrangements, at least 2.1% of random pairs of squares break the order.
- **FEND.** Its squares, which very likely come from Remesh, also lack one corner, which suggested the comparison.
- **Criteria.** Criteria for each step were written down beforehand. Five were not met and three were changed after the results had been seen, one of them the choice of the three corners sent in the comparison with Remesh. The surface is graded proven because of a later test with a criterion of its own, that of each corner by itself, described above. The figure of 3.3% in step 2 belongs to a stricter score than planned; with the planned one it was 12.5%, where 5% was allowed. The test of each corner by itself was made afterward, with its criterion fixed before the run. [[test-log-colours#are-slims-points-the-corners-of-one-joined-surface|The test log]] and [the list of checks](/wiki/file/analysis/slim-mesh/CHECKS.txt) give them all, with two further checks of the order and of the corner left out.
- **Size.** The surface fills 25 × 27 × 25 boxes. Remesh lays a cube of boxes around an object. The number of boxes depends on two settings, "Octree Depth" and "Scale". A cube of 32 boxes a side, Octree Depth 5, fits. A finer cube, of which the object fills a smaller part, would look the same.

</details>

### Compared with known models

The surface matches none of 4,333 freely available 3D models. [[test-log-colours#is-slims-surface-a-known-3d-model-and-does-it-hold-a-sphere-in-a-sphere|Each was given the same grid]] and laid over SLIM at the best turn, size and place. The best shares 45% of its points with SLIM, whereas known models treated in this way share about 90% with themselves, and 33 of 36 were found again [@4]. The surface is thus very likely none of these models as a whole. A model of which Remesh kept only a part could have been missed.

::image analysis/slim-model/overlap.png | Overlap of SLIM and of known models with the models compared. The upper graph shows SLIM with each of 4,224 models; the other 109 were compared separately, with 0.45 at best. The lower graphs show known models remeshed by this project, against themselves and against the best wrong model

The surface is one piece with 59 tunnels, no mirror symmetry, no large flat side, and three full lumps that are close to ellipsoids. Remesh puts the middle of the model in the middle of its grid, whereas the surface lies to one side of it. If Remesh made it, the model therefore extended at least 3 boxes further on that side. The missing parts were thinner than one square, or were removed by Remesh or afterward.

## The rounds <span id="rounds"></span>

The connections return every 14,130 frames, or 471 seconds, which is 4,710 squares of three frames. For this the videos are joined in the order 0, 1, 2, 3, each from frame 2 to its last frame, 21,601, which is exactly twelve minutes a video:

| Round | Begins at | Colors |
| --- | --- | --- |
| 1 | SLIM 0, frame 2 (0:00) | The first set |
| 2 | SLIM 0, frame 14,132 (7:51) | The second set |
| 3 | SLIM 1, frame 6,662 (3:42) | The third set |
| 4 | SLIM 1, frame 20,792 (11:33) | The fourth set |
| 5 | SLIM 2, frame 13,322 (7:24) | The fifth set |
| 6 | SLIM 3, frame 5,852 (3:15) | The first set, turned |
| 7, first 1,620 frames | SLIM 3, frame 19,982 (11:06) | The second set, turned |

::image analysis/slim-page/rounds.png | The four videos and the rounds (top), and how often the same pairs of frames are equal again, for every distance from 1,000 to 85,000 frames (bottom). Only whole numbers of rounds stand out

Where two frames close together are equal, the same two places are equal again one to five rounds later, 21 to 52 times as often as by chance [@5]. No other distance and no other order of the videos comes near this.

<details class="data" markdown="1"><summary>How the length of the round was measured <span id="fold-the-measurement-of-the-round-and-two-further-checks"></span></summary>

1. The first 21,600 frames of each video were joined, which differs from the joining above only in the two frames at each border. Some frames are equal, to within 2 levels, to one that follows 7 to 40 frames later. The test asks whether the same two places are equal again further on.
2. At one to five rounds, 174 to 686 pairs return, where chance would give 4 to 20. At 300 other distances, drawn at random, the number is at most 1.9 times chance.
3. Of all distances from 1,000 to 85,000 frames, tried with pairs 1 to 6 frames apart, the best six are 1 to 6 rounds exactly.
4. For the order of the videos, the height of a peak is measured in units of the usual scatter at wrong distances. The first five peaks of the drawing add up to 255. When the videos are joined in any of the 23 other orders, the sum is at most 158.

A second program compared each two of the videos without joining them, and found all four related at the offsets that a round of 14,130 frames predicts and at no others. The test log describes [[test-log-colours#do-the-four-slim-videos-send-one-list-again-and-again|how this was tested]].

A third check counted pairs 3 to 30 frames apart that are equal to within 1.5 levels. The five best distances are one to five rounds exactly.

</details>

### Start of each video <span id="start-of-each-video"></span>

All four videos begin with the same irregularity. The list sends the three corners of a square in a fixed order, here called a, b and c. The first five frames of each video show c, a, b, b, c of its first square:

::image analysis/slim-page/v2/start.png | The first six frames of each video, enlarged. Frames 0 and 4 show the same corner; in SLIM 0 and 1 their tint differs. The dots also differ between frames 2 and 3

Of the twelve frames 0 to 2, eleven can be compared with other frames of the same corner in the same round. All eleven agree, to within 6 levels and with the tint allowed for. Their typical distance is 2.8 levels, and for the best of 4,000 other squares it is 10.9 [@6]. The program `first_frames.py` in the box "Check this page" does not allow for the tint and takes the nearest frame of each corner. It gives 3 levels, and 5 for the best of 3,995 other squares. The pattern was noticed first and tested afterward. The list should begin at frame 2 with corner a, but this frame shows b, while a is in frame 1.

From frame 3 to the last, 21,601, every frame is at its place, and the next video continues where the last one stopped. This was tested on the last two frames of SLIM 0, 1 and 2, six frames in all, which show the corners that the list requires there. Of 14,000 shifts of the list, none fits them as well as the right one.

Each file thus has room for 21,600 frames of the list, or 7,200 squares, and two additional frames at the start. The repeated corners carry different dots and are therefore not copies of finished frames, so the irregularity arose before the dots were added. If one finished film had been cut into four, each part would begin with the frames that stood there, and not with a corner that is due four frames later. The four files were thus likely exported one by one from a single list. The program that begins in this way is unknown. [[test-log-sizes#is-there-one-rule-for-how-the-videos-start|FEND's twenty videos]] also have two additional frames at the start, and from frame 1 on the same order. YouTube is excluded as the cause, because the repeated corner has new dots.

## The colors <span id="the-order-of-the-points"></span><span id="the-shape-and-its-noise"></span><span id="the-colours"></span>

In rounds 1 to 5 the cloud is the same, but each corner has another place in it every time:

::cloud models/slim-rounds@-0.62,0.42,2.8 | The colors of SLIM in parts of 14,130 frames, with every second frame drawn. This is the cloud, not the surface. It opens with round 1 (orange) and round 6 as posted (white). The buttons show the other rounds, and round 6 turned back. The colors were added by this project

The number of points in each part of space agrees between round 1 and rounds 2 to 5 at 0.98 or 0.99, where 1 is identical. A plain cloud of the same spread gives 0.72. The places of the corners in round 2, 3, 4 or 5, however, agree with those in round 1 at 0.02 at most even after the best turn.

The colors show no sign of the surface. Two corners that are neighbors on the surface are about 40 levels apart in color, like any two corners. The cloud as a whole does not have the form of the surface either, not even turned or stretched.

The rule that gives a corner its color is unknown. The same 4,035 colors could have been dealt to other corners in every round. New colors each time are much more probable, but this is not settled, because the control of the test did not meet its criterion.

<details class="data" markdown="1"><summary>How the colors were compared with the surface and between the rounds <span id="fold-the-surface-laid-on-the-cloud-the-clumps-and-whether-the-fiv"></span></summary>

For the comparison of clouds, space was divided into boxes of 12 levels, and the points in each were counted. Two halves of round 1 agree at 0.99, as the rounds do.

Within a round a corner keeps its color. Two frames of one corner without tint are typically 3.5 levels apart, whether 50 or 14,000 frames lie between them.

The surface was turned and stretched until its density agreed best with that of the cloud. It reaches 0.937, which is no sign of a match, since the mirror image of the surface, which should fit worse, reaches 0.949, and a plain cloud of the same spread 0.911. When the cloud was replaced by a copy of the surface, as a control, the same search gave 0.998.

The cloud has several dense places. When rounds 1 and 6 are averaged, round 6 turned back, four of them stand out, with 59%, 28%, 8% and 5% of the points. With stronger smoothing three remain, so the number four is likely and not proven. The method found one clump in a plain cloud and seven in a cloud made of seven. The clumps are places where many colors lie, and are not parts of the surface.

::image analysis/slim-page/average.png | The cloud of colors of round 1 (left), and of the average of rounds 1 and 6, after round 6 was turned back (right) | 3D: models/slim-averaged@-0.62,0.42,2.2

If each round gave the same 4,035 colors to other corners, every color of one round would return in the next. The test looks for such a partner within 2.5 levels. It uses only colors in the thin outer part of the cloud, where a partner is seldom found by chance.

| Where a partner was looked for | Share that has one |
| --- | --- |
| In another round of SLIM | 25.6% |
| Among the other corners of the same round, which is chance | 21.5% |
| In one set dealt out again, calculated | 43.6% |

SLIM is close to chance, so new colors from the same cloud are much more probable. The test does not count as settled, because its control failed: when colors known to be the same were measured twice, from different frames of one round, at most 45% of them found themselves again, where the criterion set beforehand was 65%.

</details>

## The turn of round 6 <span id="one-shape-in-two-videos"></span>

In round 6 each corner has its color of round 1 again, but the whole cloud is turned by 51 to 53 degrees. Frame 2 of SLIM 0 corresponds to frame 5,852 of SLIM 3. From there the two run together to the end of SLIM 3, for 15,750 frames:

::image analysis/slim-page/clouds.png | The cloud in rounds 1 to 4 and 6, seen from one fixed direction. Round 6 is turned, and has the same outline once the turn is undone. The colors were added by this project

The angle was measured from corners seen without tint in both rounds: 52.5 degrees (50.7 to 54.1). Separate code with 2,197 such corners gives 51.1 degrees (50.2 to 52.0). The turn found from half of them agrees with the other half at 0.88 [@7].

Round 7 begins in the same way, so the turn is not limited to round 6. With the turn taken from rounds 1 and 6 alone, its frames (1,618 of the 1,620 were compared) agree with round 2 at 0.81, and with rounds 1, 3, 4 and 5 at 0.10 at most [@8].

Round 6 is not an exact copy. After the turn is undone, a corner is still 14.3 levels from its place in round 1, although one such color is known to about 2. Stretching the cloud freely does not reduce this. YouTube's compression is not the cause, since a second copy of the videos, compressed separately, has the same differences (correlation 0.98). The cause is unknown.

The alternative explanation is a change of hue, from red toward green, for example, which also turns the cloud. A pure one fits less well. One combined with other changes of color is not excluded, so a turn in space is called likely.

mnat, [[investigation#mnat|a member of the community who works independently of this project]], [published](https://github.com/MaheshNat/unfavorable-semicircle/blob/main/findings/findings.jsonl) on December 24 and 25, 2026, that SLIM 3 repeats SLIM 0, turned by about 51 degrees. This project had found it on December 24.

<details class="data" markdown="1"><summary>How the turn of round 6 was found and compared with other explanations <span id="fold-how-the-return-was-found-and-turn-mirror-image-and-change-of"></span></summary>

A turn moves every point but keeps the distance between two points. The return was found by comparing the distances between frames 1 to 40 places apart between the videos, at every offset. At 5,850 frames the agreement of SLIM 0 and 3 lies 225 times as far from zero as is usual for wrong offsets. With one video played backward no pair exceeds 4.1.

Judged by which cloud each frame of SLIM 3 fits better, the turn sets in at frame 5,852 (5,844 to 5,853), which is exactly the start of round 6.

All shared frames, tinted ones included, give a turn of 51.2 degrees (50.6 to 51.8) and an agreement of 0.80. With the videos laid one frame wrongly on each other it is 0.02 at most. The best mirror image gives 0.74.

A change of hue moves all colors around the line from black through gray to white. The best turn has an axis 22 to 24 degrees from that line, where a pure change of hue would give 0. Each explanation was fitted to one half of the shared frames and tested on the other half, tint included. HSV and HLS are two ways in which picture editors describe a color by its hue, strength and brightness:

| Explanation | Correlation | Typical distance left |
| --- | --- | --- |
| Any mixture of the three colors | 0.818 | 18.9 levels |
| Turn about any axis | 0.809 | 19.4 levels |
| Turn about the gray line as axis | 0.783 | 20.5 levels |
| Change of hue as in a picture editor (HSV or HLS) | 0.737 | 22.3 levels |
| No change | 0.556 | 27.3 levels |

The 3D viewer shows [the two videos side by side](/3d#series/slim-0@-0.62,0.42,1.2@beside=series/slim-3), as posted. [[stem|STEM]] and [[locus|LOCUS]] also send one shape more than once. STEM's third round is turned by about the same angle, but about a different axis, so the angles alone [[3d-composites#turns-and-mirrors|do not connect the two]].

</details>

## The tint and the slow wave <span id="the-slow-wave"></span>

For about 60% of every 342.5 frames, or 11.4 seconds, most frames are tinted. One or two of red, green and blue are multiplied by 0.87 to 0.89, which lowers them by 11 to 13% [@2]. Of two neighboring tinted frames, 69% have different colors lowered, where independent choices would give 81%.

::image analysis/slim-mesh/tint.png | Distance of a frame from the other frames of its corner, in the course of 11.4 seconds, as an average over all four videos. It is about 12 levels in the tinted part, and 5 in the rest, where some of the other frames are tinted

In the same rhythm the brightness of the video falls and rises by about 2.5 levels, which is called the slow wave here. The tint alone causes it: when the lowered colors are raised again by calculation, 93% of the wave is gone, and frames without a lowered color are not darker than others.

The wave runs on from each video to the next without a break. The list and the tint were therefore very likely calculated over one series of 48 minutes, even if [the files were exported one by one](#start-of-each-video). The sound was not, since [SLIM 2 and 3 repeat that of SLIM 0 and 1](#sound).

The tint is in the uploaded video, because a second copy, compressed separately by YouTube, has the same tint in the same frames (correlation 0.94, and 0.19 with the next frame). It was very likely added after the turn. A tint that was there before would have been turned with the colors, and would no longer lie along red, green and blue. In round 6 it still lies along them[@11].

The purpose of the tint is unknown.

<details class="data" markdown="1"><summary>How the tint and its order in time were measured <span id="fold-the-measurements-the-second-copy-the-wave-as-an-effect-of-th"></span></summary>

YouTube's encoder explains differences up to about 2 levels here. The second copies are YouTube's MP4 files of SLIM 0, 2 and 3 in the [[archives|2023 archive]]. They lack 94 of the 21,602 frames. 99.6% of the WebM's frames were found again in them, typically 2.4 levels away.

In the tinted part 39% of the frames have no lowered color, 23% have one, 37% have two and 0.4% have three. The brightness wave is 2.7 levels strong in the frames used for this test, and 0.2 levels once the lowered colors are raised. The criterion set beforehand was 80%, and 93% was reached.

A video stores a color as brightness and two color differences. The wave is a change of brightness, 2.5 levels strong, against 0.3 and 0.4 in the color differences. The position of each video within the wave was measured, where 360 degrees are a full wave. One wave through the joined videos agrees with all four to within 2 degrees. Four waves that begin at random would do so in 0.03% of cases.

To compare tint and turn, a tinted frame of each corner was compared with an undisturbed one. The table gives the share of these differences that lie along red, green or blue, or two of them together. The remaining differences have other errors mixed in.

| Colors | Share |
| --- | --- |
| Rounds 1 to 5 | 53 to 65% |
| Round 6 as posted | 61% |
| Round 6 with its turn undone | 37% |

The table gives the share of the differences that lies along red, green or blue. The program `tint_after_turn.py` in the box "Check this page" counts instead the pairs of frames that a tint of about 12% explains: 24 to 27% in rounds 1 to 5, 24% in round 6 as posted, and 9% with its turn undone.

Had the tint been added before the turn, the values for round 6 as posted and with its turn undone would be exchanged.

</details>

## Sound

<span id="the-file-on-the-right-side"></span>SLIM has two soundtracks: SLIM 2 repeats the sound of SLIM 0, and SLIM 3 that of SLIM 1. The left side is a loud and distorted noise of unknown source, which repeats every 1.9 seconds, with a [[words#term-match-correlation-or-likeness|likeness]] of 0.998 or more in all four videos. In SLIM 1 and 3 it stops for 3 minutes 42 seconds, and [quiet sound from HARVEST](#sound-from-harvest) is heard instead.

The right side is very likely a computer file of 16-bit numbers, whose bytes were played as if they were sound in the format **VOX**, an old telephone sound code. The file is likely itself a recording that was made too loud. A steady tone in it has exactly the form that VOX gives to the highest 16-bit number. [[harvest-sound#the-slowest-layer|HARVEST]], posted a day earlier, very likely has a file opened in the same way. [[slim-sound|The page on SLIM's soundtrack]] gives the evidence for the right side, with further sounds.

::sound analysis/slim-page/right-slim-0.mp3 | The right side of SLIM 0, 12 seconds from 0:04

### Sound from HARVEST <span id="sound-from-harvest"></span>

From about 6:14 to 9:56, the left side of SLIM 1 and SLIM 3 holds the same sound as [[harvest-sound|HARVEST]] from about 6:44:33 to 6:48:16. N25_CT13 [found this in SLIM 3](https://discord.com/channels/193619269794267137/193619269794267137/1469765464111452232) on February 7, 2026, and gave the times in both videos: "starting ~6:13 and ending at ~9:56" in SLIM, "~6:44:32" to "~6:48:16" in HARVEST. mnat [published it](https://github.com/MaheshNat/unfavorable-semicircle) for SLIM 3 on December 25, 2026 ([details](https://github.com/MaheshNat/unfavorable-semicircle/blob/main/findings/findings.jsonl)), and this project confirmed it for both videos. In 55 successive blocks of four seconds the likeness is 0.986 or more, at one constant shift, and outside the stretch it is 0.20 at most. Over 100 seconds it is 0.9996, and 0.77 at any other shift up to 40 seconds [@9].

In both videos the stretch is a gap in a loud layer: it is about 20 times quieter than the sound before and after it. In HARVEST the [[harvest-sound|slowest layer]] is absent there. The two soundtracks were therefore very likely made from shared material. Which was made first is unknown.

## The 2022 description

The 2022 [[answers|answers]], likely from the creator, call SLIM a "3D scene of eyeball shaped object/half sphere within a sphere," with additional "2D layering." The surface supports "3D", one part of this description. It does not help to show that the answers are the creator's, because Tomas F [[test-log-letters#which-true-claims-of-2022-were-already-public|had published a 3D drawing of SLIM's colors]], dated February 4, 2017.

Whether the surface shows an eyeball or half sphere [[test-log-colours#is-slims-surface-a-known-3d-model-and-does-it-hold-a-sphere-in-a-sphere|cannot be determined]]. As a whole it is not a sphere within a sphere. One small place passes a test for such a form, but so do 35% of the other models that are pierced by as many holes, so this is no evidence. Remesh, as set by default, would also have deleted a ball lying loose inside a hollow sphere.

As to "2D layering," the surface is [[test-log-colours#six-tests-of-shapes-and-pixel-orders-with-present-inputs|not built in flat layers]] as DUAL is. 12.9% of it faces its best direction, and 12.4% and 11.8% the two directions square to it.

## Open questions <span id="what-is-unknown"></span>

| Unknown | Step that would settle it |
| --- | --- |
| What the surface represents | A model not among the 4,333 tried. The script `analysis/slim-model/compare.py` scores any file |
| What the colors are, and why a corner has five unrelated ones, one in each of rounds 1 to 5 | A rule that leads from a corner, or from its color in one round, to its color in the next |
| Why round 6 differs from round 1 by more than a turn | The same rule |
| The purpose of the tint | Not known. The same tint in another video would help |
| Why each video begins with corners c, a, b, b, c | A program that begins a list of frames in this way |
| Which recording is heard | [[slim-sound#what-is-unknown|See the page on the sound]] |

## Community work

By June 11, 2022, inkfish had made a [3D composite as a video](https://www.unfavorablesemicircle.com/slim_3d.mp4), which, like Tomas F's, shows the cloud of colors.

Copies on YouTube: [0](https://youtu.be/PJytKvfLxaM), [1](https://youtu.be/7Knjl2jj7Z8), [2](https://youtu.be/2a7TcwUAMOY), [3](https://youtu.be/OY-ZJCHmgas)

<details class="data" markdown="1"><summary>Other facts about SLIM: flat composite, copies and name <span id="fold-the-flat-composite-the-copies-of-slim-1-ideas-about-the-name"></span></summary>

::image SLIM_composite.full.png | Flat [[composites|composite]] of the four videos by the community member Tomas F. [Its file](/wiki/file/sources/web-finds/tomasf.se/20201111205059_index.html) is dated October 13, 2016, the day of SLIM 3. A list of corners gives no picture in rows

Amazing Doctor suggested, by February 7, 2026, that [[harvest]], posted the day before SLIM 0, was a teaser for it. The community wiki's page on BREADTH suggests that SLIM, with [[depth]] and [[breadth]], stands for the third dimension; its author is not named there, and nothing in the videos confirms it. After SLIM 3 nothing was posted for nearly a month, until [[rapid]].

<span id="copies-of-slim-1"></span>The [[archives|2023 archive]] holds no SLIM 1: its file of that name is the same as its SLIM 2, bit for bit. The WebM of the older archive is the right one. Its identifier, 7aTUD2s0lDA, stands beside "SLIM 1" on a copy of the channel page saved on October 21, 2016.

</details>

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **Triangles.** Earlier statement: the groups of three are likely triangles, and a joined surface has not been shown. Corrected: they are three corners of a square. The search for a surface failed because the fourth corner was not taken into account.
- **Order.** Earlier statement: no order inside a round is known, and no program that writes such a list. Corrected: the order is that of Blender's Remesh. The earlier search looked for it in the colors, which do not follow the surface.
- **The shape.** Earlier statement: the cloud of colors, with four clumps, is SLIM's shape under noise. Corrected: the cloud is not the surface, and averaging rounds does not bring it out.
- **Noise.** Earlier statement: each video has noise of 6 to 11 levels. Corrected: part of it is a tint. The larger part is a real difference between rounds 1 and 6.
- **The repeat.** Earlier statement: the points of SLIM 0 are sent again, turned. Corrected: only approximately. 14.3 levels of difference remain. The turn sets in at frame 5,852, not 5,850.
- **Return of the colors.** Earlier statement: it is seen only once. Corrected: the beginning of round 7 repeats round 2 in the same way.
- **The slow wave.** Earlier statement: brightness changes in the same rhythm as the tint, as a second effect. Corrected: the tint causes the change.
- **The first frames.** Earlier statement: frames 0 and 1 of SLIM 0 are the last two corners of a round that was not sent. Corrected: every video begins with two additional frames, and these belong to its own first square. The videos had been joined from frame 0.
- **SLIM 1 and 2.** Earlier statement: they match neither each other nor the other two. Corrected: all four send one list. The first search asked for a turn that relates single points, and only rounds five apart have one.
- **The left side of the sound.** Earlier statement: it repeats less exactly in SLIM 1 and 3. Corrected: it repeats as exactly as in SLIM 0. The earlier figure of 0.93 included the 222 seconds of HARVEST's sound.
- **The file in the sound.** Earlier statement: in SLIM 0 and 1. Corrected: in all four, since 2 and 3 repeat the sound of 0 and 1.

</details>
