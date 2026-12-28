---
title: DIAGONAL
family: 3D shapes
tags: [3D shape, sound not explained, found by the community, in the 2022 answers]
summary: "Yellow and crimson colors that form a hollow body with two lobes when they are used as positions in space. They are the corners of 14,700 triangles, which very likely join to one surface."
date: 2017-01-28
group: second
state: partly solved
shows: "A hollow 3D body with two lobes"
channel: "[[second-channel|Second channel]]"
length: "24:30"
sources: [DIAGONAL]
evidence:
  - analysis/mnat-repo/solids/diagonal_clock.py | the steady rate in the sound
  - analysis/mnat-repo/solids/diagonal_clock.txt | its results
  - analysis/second-pages/measure.txt | the file, its colors and its sound, measured
  - analysis/second-pages/widths.txt | the search for a row length
  - analysis/second-pages/diagonal.txt | where the color changes fall, counted in threes and other groups
  - analysis/diagonal-faces/CHECKS.txt | the test of the larger faces: criteria written first, and the results of both tests on made lists
  - analysis/diagonal-faces/gate-2.txt | the results of the second test on made lists
---
DIAGONAL is a video of 24 minutes 30 seconds on the [[second-channel|second channel]], posted on January 28, 2017. It has 44,100 frames of 50 × 50 pixels at 30 a second, each of one plain color, from yellow to crimson. When the red, green and blue of each color are [[3d-composites|used as a position in space]], the colors form a smooth, hollow body with two long lobes, one up to the right and one down to the left. What the body represents is unknown.

::cloud one-offs/diagonal@-0.62,0.42@solid | The shape of DIAGONAL, with lighting that this project added and that "Solid" switches on and off | Near side @3.14,0@solid | Far side @0,0@solid | From red 0 @1.57,0@solid | From above @0,1.57@solid

vantjac and Tomas F made the first known 3D versions, vantjac with [a viewer of their own](http://vanjac.github.io/sketches/ufsc3d/). Tomas F's [model](http://tomasf.se/projects/semi/stl.html?path=DIAGONAL_composite3D.stl) is dated March 1, 2017, 11:29. vantjac's was on the community wiki by 01:32 that day, and is the first known[@6].

::video one-offs/diagonal | [Original link](https://youtu.be/9m3XuGbURi4), [mirror](https://youtu.be/B9z2XBC9N-E)

| Statement | Certainty |
| --- | --- |
| The frames come in 14,700 [groups of three](#flat-layout-and-groups-of-three) | Proven. 74% of the clear changes of color fall on every third frame, where chance gives 33% |
| Each group is a triangle, and the triangles join to one surface | Very likely |
| The list runs over the surface twice in the same order | Proven by a second test: the order in the two halves agrees at 0.895, above 0.6 required, where 1 is the same order. A first test did not meet its criterion |
| The surface was made of about 2,613 larger faces, cut into triangles | Likely |
| Which program made it, and what the body represents | Unknown |

## Flat layout and groups of three

As a [[composites|composite]], the frames give only bands:

::composite one-offs/diagonal@210 | The frames of DIAGONAL as a flat picture, 210 to a row

The number of frames suggests a square, but no row was found. 44,100 is exactly 210 × 210, and about one number of this size in 420 comes so close to a square. However, frames 210 apart, with slow drifts removed, are not alike at all (0.000, where 1 is identical), and no other distance stands out. 44,100 is also the usual number of sound samples in a second, and 24:30 is a round length. The count is explained equally well by 3 × 14,700, as described below.

The colors come in threes. Of the 2,028 clear changes of color, 74% fall on every third frame, counted from the start[@1]. Chance would give 33%, and that is what [[jalvinsach|JALVINSACH]], [[rapid|RAPID]], [[golden|GOLDEN]] and BROAD 0 give. The preference holds in each tenth of the video (57 to 81%), so the video is made of 14,700 groups of three frames.

Each group is very likely a triangle. The three frames of a group are different points, not one held color: frames 2 and 3 differ by more than 6 levels in 4.2% of the groups, against 0.1 to 0.3% in test videos made by this project with held colors. In a 3D model whose triangles are all listed the same way around, two neighbors run along their shared edge in opposite directions. Of 65 shared edges found, 56 do so, where chance gives half. If the groups are counted from the second or third frame, the effect disappears, and a separate program gives the same result[@2]. The video is therefore very likely a list of 14,700 triangles, as in [[cullet|CULLET]].

::image analysis/diagonal-shape/diagonal-triangles.png | DIAGONAL as 44,100 points (top) and as 14,700 triangles (middle), from three sides, drawn by this project with colors brightened. The lower left panel shows two neighboring triangles whose shared edge runs in opposite directions, with small differences that come from the video. The lower right panel shows the share of shared edges that run in opposite directions, for DIAGONAL, four controls and CULLET | 3D: models/diagonal-triangles@0,0,1.7

The triangles very likely join to one surface. For each side of a triangle the list was searched for a partner running the opposite way. After the number expected by chance is subtracted, there are 0.63 partners for each side, against 0.62 and 0.68 in closed surfaces that this project sent through the same video compression. Three corners of squares, as in [[slim#the-surface|SLIM]], would give 0.23 at most. The surface is therefore very likely joined throughout, though small openings are not excluded. The test log describes [[test-log-colours#do-diagonals-triangles-join-or-are-they-corners-of-squares-as-in-slim|how this was tested]].

The list runs over the surface twice. The first 2,613 triangles or so and the other 12,087 follow the same order, which is [[test-log-colours#do-diagonals-triangles-join-or-are-they-corners-of-squares-as-in-slim|proven]][@3]. Blender's tool [Triangulate](https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/triangulate.html) writes such a list when it cuts up larger faces: one triangle stays in the place of each face, and the others follow behind all faces. In a test by this project, Blender 2.79b also wrote faces of 3 to 92 corners in this order, once the joined mesh had been written and read again. Whether each of DIAGONAL's first triangles belongs to one unbroken run of the others is [[test-log-colours#can-diagonals-larger-faces-be-put-together-again|not decided]]: on lists made to be as hard as DIAGONAL, the method found the right run for only 7 to 8% of the hidden triangles, where 50% was required, so DIAGONAL was not judged. DIAGONAL was therefore likely made of about 2,613 faces with 7.6 corners on average, cut into triangles.

::image analysis/diagonal-mesh/two-passes.png | Two passes through the shape. The upper chart shows pairs of triangles that share a side and stand more than 60 places apart in the list. Its rising orange line shows that the first 2,613 triangles and the rest follow the same order. The lower chart shows the partners found for each side, less chance, in DIAGONAL and in lists made by this project

The tool that made the larger faces is not known. The list is not made of turned or mirrored copies, does not run in rows of a grid, and neither pass follows the order of Blender's Remesh. Lists of these kinds made by this project were recognized after the same video compression. The triangles come in small, compact patches of irregular length. The test log describes [[test-log-colours#which-tools-order-do-diagonals-and-slims-triangles-follow|how this was tested]].

::evidence analysis/second-pages/diagonal.py | the count, for this video and eight others

Its [[video-scopes|video scope]] is a narrow curve, which shows that the colors follow an order.

## The 2022 answers

The [[answers|2022 answers]], likely from the creator, call DIAGONAL "moth-shaped I think," and add "I think this & ♐MOTH were reversed, purposefully." The second statement fits: [[moth|MOTH]] is a flat, diagonal sheet, so the two names may have been exchanged. MOTH is very likely not a flattened copy of DIAGONAL, as mnat published on December 25, 2026. Flattening keeps the share that a shape fills of the smallest parallelogram around it. MOTH fills 99%, and DIAGONAL at most 91% from any of 2,000 directions[@7]. The first statement is undecided. The body might be a moth, but a folded leaf fits as well.

## The sound

It is mono, [[soundtracks#unidentified-sounds|unidentified]], and lasts 210.0 seconds, one seventh of the video. It stands at its highest or lowest value nearly all the time, as an overloaded sound does. [[test-log-soundtracks#is-diagonals-sound-a-known-soundtrack-or-a-file-played-more-slowly|It is likely a computer file]] played slowly and made much too loud. Because of the overload only the side of each value, high or low, can be read. In 22 groups of 130 to 1,275 values the sides go high, high, low, which four overloaded recordings treated in the same way never do. Rows of up to 204 values return exactly, but [[test-log-soundtracks#do-the-exact-returns-in-diagonals-sound-show-a-file-or-music-with-a-beat|chance gives as many returns]]. [[test-log-soundtracks#which-kind-of-file-could-diagonals-sound-be-and-is-it-one-of-the-files-held|The kind of file is unknown]]: it is not a plain picture with 24 bits a pixel, and no match was found among 10,213 files and 580 soundtracks. Music is not excluded. [[test-log-files#are-the-sounds-that-rest-at-the-lowest-value-computer-files|An earlier test]] had found no sign of a file, but it could not see files made much too loud. The rest is [[soundtracks#silence|silent]].

The sound changes in step with a clock of 802.109 ticks a second. mnat, [[investigation#mnat|a member of the community who works independently of this project]], [published this](https://github.com/MaheshNat/unfavorable-semicircle) on December 25, 2026 ([details](https://github.com/MaheshNat/unfavorable-semicircle/blob/main/findings/findings.jsonl))[@5]. This project measured the size of every step of the wave and searched for a regular rate between 300 and 6,000 a second. The strongest is 802.1087 in the first half of the sound and again in the second, at 37 and 50 times the usual level[@4]. Twice this rate follows. Such a clock is left when a list of values is played much more slowly than it was recorded. If the sound had the usual 44,100 values a second, it was slowed 55 times, and the 210 seconds were 3.8 seconds long. That original rate is an assumption, and what the values are is unknown.

The community isolated [the part with sound](https://clyp.it/b5lzfn11) and compared it to a file that is not audio opened in the program Audacity, or to several loud, off-center tracks added together. Sped up to about 15 seconds, the length of [[moth|MOTH]]'s opening sound, it [sounds like this](https://clyp.it/bxdllqad).

## Date

DIAGONAL was posted on January 28, 2017, three weeks after [[upright|UPRIGHT]]. (The community's DIAGONAL page says one week.) MOTH began a few hours later, and [[point|POINT]] began on Twitter the next day. The community wiki finds the look similar to that of [[recover|RECOVER]], which was also posted after a pause.
