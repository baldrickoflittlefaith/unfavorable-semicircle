---
title: CULLET
family: The OT channel
families: [text-in-sound]
tags: [3D shape, text in the sound, Blender, found by this project, first published by mnat, in the 2022 answers]
summary: "A video of plain colors that draws a rough 3D object, as a list of 86,880 four-cornered faces. Its soundtrack is the same list, written out as numbers. The object was very likely made in the program Blender."
date: 2017-06-19
group: ot
state: partly solved
shows: "A 3D object built from several simple shapes, with a rough surface"
channel: "[[ot-channel|OT channel]]"
length: "4:49:36"
sources: [CULLET]
evidence:
  - analysis/cullet-page/walk/cullet_shape.py | the program on this page: the object from the video, and lines of the list from the sound
  - analysis/cullet-page/walk/output.txt | what it printed
  - analysis/cullet-page/walk/parts.txt | a second count of the parts, which did not confirm the number 36
  - analysis/cullet-page/walk/parts.py | the program for it
  - analysis/cullet-page/walk/figures.py | draws the order of the small faces and the three parts, and cuts two seconds of sound
  - analysis/cullet-page/walk/models.py | makes the views of the object and of one part of each kind
  - analysis/cullet-parts/CHECKS.txt | the drums, rods, open boxes and hollow body in Blender, with each change
  - analysis/cullet-page/figures.py | draws one face, one line of the sound and the order of the blocks
  - analysis/cullet-page/two_counts.txt | why two tests of Blender 4.2.23 gave 8 and 12 corners
  - analysis/cullet-shape/lead_check.txt | the faces, measured from the video alone
  - analysis/cullet-shape/shapes.txt | the 36 parts and their coarse faces
  - analysis/cullet-shape/noise.txt | how the roughness is spread
  - analysis/cullet-shape/smooth.txt | the smooth surface, and the controls for the roughness
  - analysis/cullet-blender/CHECKS.txt | the comparison with Blender, with the limits set beforehand and each change
  - analysis/dual-faces/claims.txt | the order of the small faces in Blender 2.79b and 4.2.23, both run
  - analysis/blender-versions/278.txt | the files of Blender 2.78, 2.78a and 2.78c
  - analysis/cullet-blender/results/triangles.txt | the repeated corners in the text and in the video
  - analysis/shapes-pages/measure.txt | the size, and the distances inside a group of six frames
---
CULLET is a video of 4 hours 49 minutes 36 seconds, posted on or around June 19, 2017. Each of its 521,284 frames is close to one plain color. A color is stored as three numbers, for red, green and blue, and three numbers can also give a [[3d-composites|position in space]]. Used in this way, the frames are the corners of a 3D object with a rough surface. The sound is the same list of positions, written out as text.

::cloud models/cullet-object@-0.62,0.42,1.7@turn | The object, with its roughness removed by calculation so that its separate parts can be seen. Each button shows or hides one or several parts. The colors and the shading were added by this project

::video one-offs/cullet | The video as posted. Its sound is a steady hum

The words of certainty have [[how-this-project-works#degrees-of-certainty|fixed meanings]].

<span id="certainty"></span><span id="how-sure-each-conclusion-is"></span>

| Statement | Certainty |
| --- | --- |
| Six frames draw [one four-cornered face](#the-object), and the faces join into surfaces | Proven. Frames sent for one corner differ by 0.22 to 0.30 levels, and other neighbors by 2.3[@1] |
| The sound is [the same list, as numbers](#sound) | Proven. The heights of the wave are the codes of digits and commas, and the first nine lines read are the colors of the first face and its neighbor[@1][@4] |
| Each face is sent as [two triangles](#what-the-text-proves) | Very likely[@1][@3] |
| The object has [36 parts](#its-parts) | Likely[@5] |
| It was made in [the program Blender](#it-was-very-probably-made-in-blender) | Very likely[@7][@9] |
| The version was [2.78](#the-version) | Likely |
| The surface was [roughened with a pattern](#how-it-was-made) and not corner by corner | Very likely |
| The video is [by the creator of Unfavorable Semicircle](#the-channel) | Likely |
| What the object represents | Unknown |

## The channel <span id="the-video-and-its-channel"></span>

Unfavorable Semicircle posted mainly on two YouTube channels, called the first and the second channel here, but CULLET appeared on neither. It is one of two original videos on a third account, the [[ot-channel|OT channel]]; the other is [[loyal|LOYAL]]. Most videos there were reposts, and the community long took the channel for an imitator's.

The attribution to the creator rests on one post. In March 2019 the [[google-plus|Google+ page]] of the first channel named the OT channel in a list of its real accounts. Whoever wrote the list could log in to the first channel's account. If the post is the creator's, so is CULLET, whereas the list would prove nothing if somebody else had gained access to the account.

The video itself does not decide the matter. Its frames carry the same kind of small stray dots as those of the second channel, [[ot-channel#from-fake-to-real|in number and shade]], and its way of storing a shape is that of [[stem|STEM]], a video posted there six months earlier, in which [[stem#the-discs-and-blender|some of the faces]] come in the same order. An imitator could have copied both from the public videos, and Blender is free and widely used.

## From colors to faces <span id="the-object"></span><span id="from-colours-to-faces"></span>

Red gives the distance across, green the height and blue the depth. The unit of length is the **level**, one step of a color number, which runs from 0 to 255.

A 3D model is stored as a list of **faces**, small flat pieces with three or more corners. Here every six frames give the corners 1, 2, 3, 3, 4 and 1 of one face:

::image analysis/cullet-page/six-frames.png | One face, from frames 184,320 to 184,325 (1:42:24). The table gives for each frame its color, its numbers in the video, the numbers in the soundtrack, and the corner. The drawing below shows the four corners joined, seen at right angles to the face. Compression has moved some of the video's numbers by one or two levels

Corner 3 is sent twice in a row, and corner 1 at the start and the end. The measured distances agree with this, since frames 3 and 4 of a group differ by 0.22 levels on average, frames 1 and 6 by 0.30, and other neighbors by 2.3[@1].

The faces join. In the video, 99.9% of faces 1 to 3 of every four in the list have a side in common with the next face, but only 0.2% of the fourth ones do, so the list consists of short rows of four[@2]. In this way the faces build surfaces, some closed and some open[@3]:

::cloud models/cullet-drum@-0.62,0.42,1.3 | One part of the object, from 55,296 frames. It is shown first as points, with the first 64 faces outlined. "All faces, as sent" fills its 9,216 faces, and "Smoothed" removes the roughness. The colors and the shading were added by this project. The viewer can also [play the faces in the order sent](/3d#models/cullet-surface-smooth@-0.62,0.42,1.1@fit=1@order=48416,9216), from 2:41:23 to 3:12:06

[The whole object as sent](/3d#models/cullet-surface@-0.62,0.42,1.8), without smoothing, is in the 3D viewer. The middle 98% of its points fill a box of 185 levels in red, 45 in green and 128 in blue. A longer walk through these steps is in [[decoding#faces-1|Decoding, step by step]].

## The soundtrack: the same list as numbers <span id="sound"></span><span id="the-sound-is-the-picture-written-out-as-numbers"></span>

The hum is [[text-in-sound|text played as sound]][@4]. A computer stores each character of a text as a number, for example the digit 1 as 49 and the comma as 44. In CULLET these numbers are the heights of the sound wave, 300 characters a second. Each line of the text gives one color, as red, green and blue:

::image analysis/cullet-page/one-line.png | The first line of the face above as text in the sound wave. The wave passes near the number of each character. CR and LF, 13 and 10, are the two characters that end a line

::sound analysis/cullet-page/walk/two-seconds.mp3 | Two seconds of the soundtrack from 1:52:03.9, made quieter. They begin with this line and hold 54 whole lines

The first nine are 181,11,46 – 187,11,46 – 187,11,51 – 187,11,51 – 181,12,50 – 181,11,46 – 181,12,50 – 187,11,51 – 186,14,54. The first six are the face above, and the next three begin its neighbor.

<details class="data" markdown="1"><summary>All 54 lines of the two seconds, and a longer clip</summary>

181,11,46 – 187,11,46 – 187,11,51 – 187,11,51 – 181,12,50 – 181,11,46 – 181,12,50 – 187,11,51 – 186,14,54 – 196,14,54 – 181,13,54 – 181,12,50 – 181,13,54 – 186,14,54 – 186,15,56 – 186,15,56 – 181,15,56 – 181,13,54 – 181,15,56 – 186,15,56 – 186,18,55 – 196,18,55 – 181,18,56 – 181,15,56 – 187,11,46 – 192,18,48 – 191,20,49 – 191,20,49 – 187,11,51 – 187,11,46 – 187,11,51 – 191,20,49 – 191,19,50 – 191,19,50 – 186,14,54 – 187,11,51 – 186,14,54 – 191,19,50 – 191,20,49 – 191,20,49 – 186,15,56 – 186,14,54 – 186,15,56 – 191,20,49 – 190,21,49 – 190,21,49 – 186,18,55 – 186,15,56 – 192,18,48 – 197,17,48 – 197,16,50 – 197,16,50 – 191,20,49 – 192,18,48

Of these lines, 52 lie within 3 levels of the frame with the same number. The two others, the tenth and the twenty-second, are misread and have 196 where the line before and its neighbors suggest 186.

::sound analysis/cullet-page/cullet-from-6723-s.mp3 | Fifteen seconds from 1:52:03, at the original loudness. They contain about 414 lines

</details>

The text, which was read without use of the video, has 478,881 whole lines[@4]. When line 1 is compared with frame 1, line 2 with frame 2, and so on, 96.1% of the lines lie within 3 levels of their frame, in all three colors, against 0.5% with the lines in random order[@1]. The other lines are likely misread, because YouTube's compression blurred the sound.

The text falls behind the video, since about 27.6 lines are read out in a second, against 30 frames. The face above is therefore seen at 1:42:24 and heard at 1:52:03. The sound ends at 4 hours 49 minutes exactly, partway through a line, and the last 36 seconds [are silent](/wiki/sound-viewer#one-offs/cullet&t=17300&s=60&f=0-4000). By then 91.9% of the frames have been written out[@1]. The whole number of minutes suggests a length set by hand. The text holds no title or other content.

### Evidence from the text <span id="what-the-second-copy-proves"></span><span id="what-the-text-proves"></span>

In the video, compression changes the colors, so two equal frames might be its product. The text has not been through video compression, and apart from misread digits, colors that were equal in the list are exactly equal in it[@1]:

| Compared in the text | Exactly equal | Control |
| --- | --- | --- |
| Lines 3 and 4 of a group of six | 87.2% | Other neighboring lines: 16 to 17% |
| Lines 1 and 6 | 86.6% | The same |
| The common side of a face and the next in its row, two corners | 91.1% | Across the end of a row: 1.0%. A face picked at random: 0.008% |

Misread digits explain at least half of the missing 13%, because the first two shares rise to 94.1% and 93.7% where a line agrees with the video[@1]. The rest is unexplained. The third row counts only lines that agree with the video.

The repeats were in the list before the upload. If compression had made them, the video would have more of them than the text, but it has fewer: 79.7% for places 3 and 4, against 87.2%[@1]. The text was therefore not made from YouTube's version, but from the list or from the video before its upload. That neighbors share whole sides, to the exact number, shows that the groups are faces, since a flat picture, or a color held for several frames, does not predict it.

Corners 1, 2, 3 and 3, 4, 1 are the two triangles into which 3D programs commonly cut a four-cornered face. One alternative is not fully excluded, namely outlines of five corners, 1, 2, 3, 4, 1, in which a change of speed repeated one frame in six. The faces are the same in either case.

<details class="data" markdown="1"><summary>The alternative explanation for the repeated corner <span id="fold-the-rival-explanation-for-the-repeated-corner"></span></summary>

- A video of 25 frames a second that is saved at 30 shows one frame in every six twice. With outlines of five frames this would be corner 3.
- [[test-log-files#which-repeats-are-a-change-of-speed|The stray dots]] differ between the two frames of corner 3. The change would thus have come before the dots were drawn, and also before the text was written.
- [[point|POINT]], a series of 2017 on Twitter, has the same repeat at corner 3, but holds each color for three frames, and its list runs on from clip to clip. A change of speed would repeat single frames and not whole entries of a list ([[test-log-colours#which-object-did-blenders-remesh-turn-into-point|test]]). This supports triangles in POINT, and in CULLET only by analogy.
- [[stem|STEM]] and [[locus|LOCUS]] have [[3d-composites#groups-of-five-or-six-frames|the same pattern of six]].

</details>

## Repeating the result <span id="procedure"></span>

The program below makes the object from the video, and reads ten seconds of the sound. It needs Python with numpy, and ffmpeg ([[repeat#requirements|how to install them]]). A run takes about a minute and 1.5 GB of memory.

1. The video, 236 MB, is downloaded with `python3 get_files.py files.tsv CULLET`. The program and the list named here are on the page [[downloading|Downloading the videos]].
2. The program is saved as `cullet_shape.py` and started with `python3 cullet_shape.py` and the name of the video.
3. It writes `CULLET.obj`, the list of faces, which Blender and other 3D programs open, and `CULLET.pgm`, a shaded picture.

::data analysis/cullet-page/walk/cullet_shape.py | The program `cullet_shape.py`

It prints, with nine more lines of the same kind at the end:

```
521284 frames, 86880 faces
average distance, places 1-2, 2-3, 3-4, 4-5, 5-6, 6-1 of a group: 2.32 2.3 0.26 2.29 2.29 0.35
272 lines read; they fit best from frame 184297 on: 65.4% within 3 levels, typical place 0.0%
sound 181 18 40 | frame 184297 180 18 38
sound 186 19 42 | frame 184298 184 19 41
sound 186 19 42 | frame 184299 184 19 41
```

::image analysis/cullet-page/walk/program-picture.png | The picture `CULLET.pgm`, which shows the faces as sent, still rough. Each run of 16 faces has one shade | 3D: models/cullet-surface@-0.62,0.42,1.7

The result is correct if steps 3-4 and 6-1 are far smaller than the others, and if the lines from the sound fit the frames at one place and at a typical place not at all. The distances of 0.26 and 0.35 are slightly larger than the 0.22 and 0.30 above, because the program shrinks each frame before it averages the color. The program takes each height for the nearest character, and so misreads about a third of these lines. The [full reader](/wiki/file/analysis/sound-files/cullet_read.py) corrects the blur, and uses the rule that every line has three numbers. Another program, [[repeat#a-shape-from-colours|`shape.py`]], tests how the faces join.

## The 36 parts <span id="its-parts"></span>

Each part began with far fewer faces. The small faces come in groups, 16 for each corner of a larger face, so that a larger face with four corners gives 64. The 86,880 faces go back to 1,318 larger ones, and those that share sides form one part[@5].

::cloud models/cullet-kinds@0.2,0.35,1.75 | One part of each kind, smoothed, all at the same scale. A number tells how many parts there are of a kind with more than one. Two scraps and two loose faces are not shown. The names describe the shape and do not state a meaning

Four modeling steps occur in the table. To **extrude** a face is to pull it outward so that it leaves sides behind, to **bevel** an edge is to replace it by a narrow band of faces, to **mirror** is to add a reflected copy, and to **subdivide** is to cut each face into smaller ones and round the result.

| Part | Larger faces | Made from | Same list in Blender |
| --- | --- | --- | --- |
| 20 blocks | 14 each | A square, extruded three times | Yes, with some data taken from CULLET |
| Cube | 6 | Blender's ready-made cube | Yes |
| 3 drums | 130 each | A cylinder of 32 sides, or a cut-off cone, with a beveled bottom edge | Yes |
| 3 rods | 40 each | A square, mirrored and extruded, then subdivided once | Yes |
| 2 open boxes | 128 each | A quarter of a square, extruded twice, with one long side deleted, then subdivided twice | Yes |
| Hollow body | 78 | One end: a side of a subdivided cube, extruded three times | 28 of 78 |
| Sleeve | 108 | Likely a floor of eight faces, extruded and removed | No |
| Plate with openings | 75 | Unknown | Not tested |
| 2 scraps, 2 loose faces | 1 or 2 each | Unknown | Not found |

The parts of one kind have the same list of faces. They are therefore likely copies, stretched to different sizes.

The two open boxes are one shape, turned. This was [published](https://github.com/MaheshNat/unfavorable-semicircle) on December 25, 2026 ([details](https://github.com/MaheshNat/unfavorable-semicircle/blob/main/findings/findings.jsonl)) by mnat, [[investigation#mnat|a member of the community who works independently of this project]]. This project fitted a turn on the first half of the 8,192 faces of each box and tested it on the second half. The second box is the first, turned by 171.3 degrees about the green axis and 0.96 times as large[@6]. The error is 2.2 levels, where the shape is about 17 levels wide, against 21 for a mirrored copy[@6].

The number 36 comes from one count. [[test-log-colours#does-a-second-count-give-cullet-36-parts-too|A second count]], by a program written separately ([output](/wiki/file/analysis/cullet-page/walk/parts.txt)), joined groups of 8 or 16 small faces by their borders alone, without the larger faces. It gave 33 parts, and 49 to 51 with a stricter rule, so it did not confirm the number, although no group lay in two of the 36 parts. The differences arise where two parts touch, and at open rims. The first 29 parts of the table have other support, because Blender gives the same faces as complete parts, so the uncertainty lies in the other seven.

<details class="data" markdown="1"><summary>How the parts were found, and how many faces each has <span id="fold-the-number-of-small-faces-in-each-part-and-how-the-parts-wer"></span></summary>

| Part | Small faces in each | Color in the first view |
| --- | --- | --- |
| Block | 896 | Blue |
| Cube | 384 | Orange |
| Drum | 9,216 | Purple (large), pink (two small) |
| Rod | 2,560 | Yellow |
| Open box | 8,192 | Teal |
| Hollow body | 5,040 | Green |
| Sleeve | 6,720 | Red |
| Plate | 4,800 | Light green |
| Scraps, beside the hollow body | 112 and 64 | Green |
| Loose faces | 64 | White |

- **Drum:** the two round lids have 32 corners and give 512 small faces each; the other 128 larger faces give 64.
- **Hollow body:** one larger face has five corners and one has six.
- **Sleeve:** 192 small faces are missing. They are the two outermost rows at one rim, which were likely deleted after the last subdivision.
- The test log describes [[test-log-colours#what-is-cullet-built-from|how the parts were found]].

</details>

## The program: Blender <span id="it-was-very-probably-made-in-blender"></span>

A list of faces keeps traces of the program that made it, in the order of the faces and in the corner at which each face begins. This project made the same shapes in the free 3D program Blender and compared the lists[@7].

### Small faces, cube and blocks

In CULLET the 64 small faces of a larger face are listed corner by corner, in four squares of 16. Blender [2.79b](#the-version) lists them in the same way, but the later version [4.2.23](#the-version) does not:

::image analysis/cullet-page/walk/small-faces.png | One larger face, cut into 64, in the order of CULLET and Blender 2.79b (left) and in that of Blender 4.2.23 (right). The numbers show the first 16 in the list, and the color goes on from blue to orange

The 64 faces have 256 corners, all of which stand at the same places in the lists of CULLET and 2.79b[@7]. Blender 4.2.23 gives 12, and OpenSubdiv, a library used by several other programs, 14. A second test, which uses the video alone, finds the order of 2.79b as well[@8].

All 24 corners of the cube's six faces stand where Blender's ready-made cube has them. If all orders were equally likely, this would happen once in 122,880 lists.

In the blocks, Blender lists the sides of extruded faces in an irregular order, which depends on the order of the edges and on where the data lie in the computer's memory. CULLET has the same irregular order:

::image analysis/cullet-page/block-order.png | The order of the 280 larger faces of the 20 blocks in CULLET (top) and in Blender 4.2.23 (bottom), which [extrudes in the same way](#the-version) although it subdivides differently. The place in the list runs from left to right, and the blocks are numbered upward from 1 to 20. The two lists are identical, corner for corner

The order of the four edges of each starting square, and which way it faces, were taken from the 80 lower sides in CULLET. The other 160 sides and the 20 lids, which were not used, agreed as well. Memory differs from run to run, and decides which side comes first in each set of 80. Counted round from that side, the order was CULLET's in all 6,000 runs. The first sides agreed as well in 17 of 3,000 runs of 2.79b, and in 2 of 6,000 of 4.2.23. As a control, the edges of every square were listed in the same order, and the order round was then CULLET's in none of 1,000 runs.

### Drums, rods and open boxes

These parts were compared face by face, by the place in the list, the first corner and the direction around the face[@9]. Because the irregular order again differs from run to run, each shape was built many times.

::image analysis/cullet-page/walk/parts-match.png | Shapes made by this project in Blender 2.79b (left) and the same faces in CULLET, still rough, turned to match and scaled to fit (right). Color and number give the place in the list. The rod is shown before its last subdivision, and the open box before its last two. No 3D view of this comparison is offered, because the shapes calculated in Blender were not kept

| Part | Same as CULLET | Control | Certainty |
| --- | --- | --- | --- |
| Drum | All 130 faces | The best of 96 other ways to build it: 32 faces | Very likely |
| Rod | All 10 faces, in 38 of 400 runs | 213 ways tried: no other | Likely |
| Open box | All 8 faces, in 31 of 150 runs | 8,045 ways tried: the same route only | Likely |
| One end of the hollow body | The order of 24 of its 28 faces, in 100 of 100 runs | The three other sides of the cube: 0 of 100 | Very likely |

For rods and open boxes, the steps were chosen after looking at the list, and many were tried. The result is therefore graded only as likely.

Another program that copies Blender's orders would leave the same traces. No such program is known, but closed programs were not tested.

<details class="data" markdown="1"><summary>How CULLET's faces were checked further <span id="fold-further-measurements-chance-and-searches-the-cube-in-the-vid"></span></summary>

- **The corners in the video.** Of the 40,571 faces larger than 1.5 levels, the last corner sent lies within 1.8 levels of the first in 99.7%. The third corner lies as near to the first in at most 3%.
- **The rounding.** It is likely that of Catmull–Clark, the usual method of subdivision: a surface calculated in this way misses the points by 1.25 levels, and one whose faces are only cut, by 1.41.
- **The cube.** Six faces, in any order and each begun at any of its four corners, can be listed in 122,880 ways that differ by more than a turn of the cube.
- **The cube in the video.** The list of 2.79b, laid on every place in the video, [fits best](/wiki/file/analysis/dual-faces/claims.txt) at CULLET's cube, where it explains 0.907 of the spread of the points, that is, of their squared distances from their middle. A perfect 1 is not expected, because the video's cube is roughened. The best other place gives 0.656, and the same list moved by one face 0.777. The list of 4.2.23, which has the same cube but other small faces, reaches 0.602 at most, at a wrong place.
- **The rod.** The order of its sides in CULLET was used to find the step with the mirror. The order round was the same in all 400 runs, and a [[test-log-colours#from-which-shapes-and-steps-do-cullets-other-parts-come|random search]] of other sequences led to the same steps.
- **The open box.** A given order of its faces agrees with one of the tried lists by chance in about 0.35%.
- **The sleeve.** [[test-log-colours#from-which-shapes-and-steps-do-cullets-other-parts-come|4,448 starting shapes]] were tried. The steps fit: a floor of eight faces extruded four times and removed, and the last ring extruded twice. The order of its later rounds never agreed.
- **Triangles.** Blender 2.78's export to STL, a common file format for 3D models, writes a four-cornered face as corners 1, 2, 3 and 3, 4, 1. This agrees with CULLET, but the file format is not known.
- **Two counts for 4.2.23.** An earlier test reported 8 corners of 256 and a later one 12, because [the two programs count in different ways](/wiki/file/analysis/cullet-page/two_counts.txt). For the order of 2.78 both counts give 256.
- **Another rule.** Cutting every face into four, three times over, and listing the results in that order gives 4 of 256.
- **Records.** The test log has separate entries for [[test-log-colours#does-blender-give-cullets-list-of-faces|the small faces, the cube and the blocks]], and for [[test-log-colours#from-which-shapes-and-steps-do-cullets-other-parts-come|the other parts]].

</details>

### The version <span id="the-version"></span>

The version was likely 2.78. Blender lists the faces of a new cube in CULLET's order [from 2.78 on](/wiki/file/analysis/breadth-steps/versions.txt), and in another order up to 2.77a. Version 2.78 appeared in September 2016. The next, 2.79, has the same lists, but appeared in September 2017, three months after the video. A test version of 2.79 is not excluded.

The tests were run in the later versions 2.79b and 4.2.23, and 2.78 was only read as source code. The extent to which they can stand for 2.78 differs:

- **Small faces:** the function that writes them [is the same](/wiki/file/analysis/blender-versions/subdivision.txt) from 2.76b to 2.79b. Its files [are identical](/wiki/file/analysis/blender-versions/278.txt) in 2.78, 2.78a and 2.78c.
- **Cube:** the order is the same from 2.78 to 4.2.
- **Extruded sides:** the source of 2.78 also orders them by memory address, but [[test-log-colours#which-versions-of-blender-can-stand-for-one-another|was not compared line by line]].
- **Bevel and mirror:** not compared. For drums and rods it is an assumption that 2.78 gives the list of 2.79b.

## The order of the work <span id="how-it-was-made"></span>

1. A coarse model, the larger faces, was built from simple shapes.
2. It was subdivided three times.
3. The surface was roughened. The corners were moved mostly at right angles to the surface, which accounts for 71% of the squared displacement, where equal movement in all directions gives 33%[@5]. Neighboring corners were moved alike, with a correlation of 0.47, against −0.02 when this project moved each corner by its own random step. The roughness is therefore very likely a pattern wider than one small face. The smooth surface was calculated by this project, by fitting a coarse model and subdividing it again. An error in it would also make neighbors alike, and was not measured separately.
4. The list was cut off. The last four frames begin another face, which fits an opening in the plate to within 2.8 levels. The number of frames is exactly 722 × 722[@1]. About one number in 1,400 of this size is a square, so the list was likely cut to fill a square picture, as in [[dual|DUAL]].

An account that spoke as the creator [[answers|in 2022]] called CULLET "various built up shapes, distorted with displacement noise," which is the usual name for step 3.

## Open points <span id="not-explained"></span>

- **The object.** Nothing in the video or its sound states what it represents.
- **The start of seven parts:** the plate, the scraps, the loose faces, the sleeve and most of the hollow body. mnat [reports](https://github.com/MaheshNat/unfavorable-semicircle/blob/main/findings/findings.jsonl) a rebuilding of 1,299 of the 1,318 larger faces in Blender 2.78c and 2.79b, by their joins and first corners, though the order in the list for only about half of them. mnat explains the hollow body by two loop cuts, a tool that divides a ring of faces into strips, with 2 and then 4 cuts. By mnat's own account the plate is the weakest match. This project has not repeated these results.
- **The noise.** None of Blender's ten textures, at their default settings, matched it. The size of the pattern was assumed, so Blender's tool for this is not excluded.
- **The missing end.** How many faces were cut off is unknown.

## As a flat picture

::composite one-offs/cullet@1152 | CULLET at 1,152 frames to a row, three larger faces, where its blocks of color stand upright. The bands are parts of the list of faces

Before the object was found, CULLET was mostly treated as a flat picture, a [[composites|composite]]. AgreeableFrigde [posted a "3D Composition"](https://www.reddit.com/r/UnfavorableSemicircle/comments/n13tx7/) on April 29, 2021. No separate flat picture is known.

<details class="data" markdown="1"><summary>What the community found in the flat picture <span id="fold-the-community-s-work-on-the-flat-picture-a-second-drawing-an"></span></summary>

The flat picture on the community wiki was made by Mark The Third. At 722 colors to a row the areas of color are smeared, whereas they [[true-sizes|stand upright]] at 1,152, the length of three larger faces of 64 × 6 frames.

ShadowMorphyn thought that CULLET was made from a video of [[moth|MOTH]], a series on the second channel. [[test-log-colours#was-cullet-made-from-a-moth-video|A search]] of the whole MOTH series found no match, and CULLET fits MOTH no better than unrelated videos do.

::image analysis/true-sizes-page/cullet-960.png | CULLET without one of the repeated frames in each six, which makes the row 960. The upright edges between its colored areas fall every 160 pixels

[CULLET as separate points](/3d#one-offs/cullet), one for each frame, does not show the parts.

</details>

## Discovery and name <span id="the-name"></span>

The community member N25_CT13 suspected in November 2025 that the sound held some kind of data. It was read by this project on December 23, 2026, and [[test-log-colours#is-cullet-a-surface-of-faces|the object was found]] on the same day. [[season-15-files|Season 15]] of the first channel also holds computer files as sound. [[3d-composites#the-shapes-compared|3D composites]] compares CULLET with the other shapes.

Cullet is broken glass [ready to be melted down](https://en.wikipedia.org/wiki/Glass_recycling) and used again. The 2022 answers give the original title as "Allen", which cannot be checked from the video.

::evidence analysis/cullet-shape/cullet.obj | the object as sent, with its corners joined and its 36 parts named, for any 3D program
::evidence analysis/sound-files/cullet_read.txt | measurements of the whole text, from start to end
::evidence analysis/sound-files/check/cullet_check.py | reads the sound as text and compares it with the picture
::evidence analysis/cullet-shape/lead_check_order.py | checks the order of the faces from the video alone
::evidence analysis/cullet-blender/triangles.py | compares the six places, in the sound and in the picture

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **The repeated corners, December 23, 2026.** They were explained as the result of saving a video of 25 frames a second at 30. The numbers in the soundtrack repeat in the same places, so the repeat was there before the upload. A change of speed before the text was written remains possible, but less likely.
- **The drum, December 23, 2026.** It was described as cut into four rings. Three of the four are the bevel of its bottom edge.
- **The number of pieces.** The table of parts listed the hollow body and its two scraps as one piece, so that the pieces added up to 34 and not to 36.
- **The state** was given as solved. The faces are read in full, but the object, the start of several parts and the noise are unexplained.
- **The version, December 24, 2026.** Blender 2.79b was said to stand for 2.78 in the tests of drums, rods and open boxes. This was compared only for the small faces and the cube.
- **The roughness, December 24, 2026.** That neighboring corners were moved together was graded proven. It is very likely, because an error in the smooth surface would have a similar effect.

</details>
