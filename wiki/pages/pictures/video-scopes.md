---
title: Video scopes
tags: [text in colors, found by the community, method]
order: 5
summary: "A video scope is a graph of how bright a picture is. In 2021 TaranLMG drew one for many of the pictures hidden in these videos. The graphs show which videos hold text and which drift slowly from color to color."
sources: [Video_scopes]
evidence:
  - analysis/widths-and-delock/texts/neo.txt | the text of NEO, for the share of letters on each line
  - analysis/blacker-than-black/range.py | the check on 38 videos
  - analysis/blacker-than-black/result.txt | the numbers
---

A video scope is a graph that video editors use to check exposure. It takes a picture column by column, and in each column puts a mark for every pixel, high up for a bright one and low down for a dark one. The height of the pixel in the picture is lost. In October 2021 TaranLMG applied it to the [[composites|composites]]. The reason was that a scope can show writing that is hard to see in the picture:

<div class="tiles big drawn" markdown="1">

::image scopes/example1.png | A test picture that appears to consist of scraps
::image scopes/example2.png | The scope of the test picture, which reads "SECRET MESSAGE"

</div>

No such message has been found in the videos. The scopes do show two things about how some of them were made: level lines where the colors stand for text, and narrow curves where the colors follow an order.

## Lines: colors that are text <span id="lines-colours-that-are-text"></span>

The scope of [[neo|NEO]] was listed in 2021 among those without interest. It is a set of level lines: about 15 heights for green, and a few for red.

::image scopes/neo.png | Scope of NEO, with the composite, which looks like static, at the far right

The cause is now known. NEO is [[hidden-text|a whole book]], one letter per frame. Each letter's number is split into two halves from 0 to 15, one shown as red and the other as green. Red and green can therefore have only 16 brightnesses each, and each brightness is a line. The two strong red lines are the 6 and the 7, which between them cover all the small letters, three quarters of the book's characters. The red line lower down is the 2, mostly spaces.

[[azo|AZO]], five more books, uses blue in place of green:

::image scopes/azorgb.png | Scope of AZO 0, with the composite at the right

## Curves: colors that drift <span id="curves-colours-that-drift"></span>

[[dual|DUAL]], [[locus|LOCUS]], [[diagonal|DIAGONAL]], [[point|POINT]] and [[april-10|the April 10 series]] give narrow curves that climb and fall. Their composites were turned on their side first, so that left to right is roughly the order of the frames. The curve then shows how the brightness changes as the video plays. It is narrow because frames close together have nearly the same color. The pixels of an ordinary photograph would be spread over the whole graph.

::image scopes/dualluma90.png | Scope of DUAL's brightness. The colored square at the right is the composite, on its side

In DUAL and LOCUS this fits what the [[3d-composites|3D shapes]] show. Each color is a point in space, and the points were [[dual#how-it-is-built|posted box by box]]: all of one small region, then the next. The jumps in the curve come where the video moves to another region.

A curve of this kind shows that the colors are in some order, but not what they draw. In [[diagonal|DIAGONAL]] the colors are also positions in a 3D shape, and every three frames are very likely the corners of one triangle.

## All the graphs

As described above, level lines appear where the colors stand for text, and narrow curves where they follow an order. LUMA is brightness, RGB is red, green and blue drawn separately, and YC is brightness with color on top.

<details class="data" markdown="1"><summary>All the graphs: DUAL, DIAGONAL, LOCUS, POINT, the April 10 series, GOLDEN, SLIM, CFO and BREADTH <span id="fold-all-the-graphs-dual-diagonal-locus-point-the-10-april-series"></span></summary>

<div class="tiles big drawn" markdown="1">

::image scopes/dualrgb.png | DUAL in RGB
::image scopes/dualyc.png | DUAL in YC
::image scopes/diagonalluma.png | DIAGONAL in LUMA
::image scopes/diagonalrgb.png | DIAGONAL in RGB
::image scopes/diagonalyc.png | DIAGONAL in YC
::image scopes/locusluma.png | LOCUS in LUMA
::image scopes/locusrgb.png | LOCUS in RGB
::image scopes/pointluma.png | POINT in LUMA
::image scopes/pointrgb.png | POINT in RGB
::image scopes/pointyc.png | POINT in YC
::image scopes/april10luma.png | The April 10 series in LUMA
::image scopes/april10rgb.png | The April 10 series in RGB
::image scopes/golden90.png | [[golden|GOLDEN]], whose separate panels show no more
::image scopes/slim.png | [[slim|SLIM]]
::image scopes/slim90.png | SLIM, turned
::image scopes/cforgb.png | [[cfo|CFO]] in RGB
::image scopes/breadthyuv.png | [[breadth|BREADTH]] on an ordinary scope (left) and on a vectorscope, which plots color (middle). The ring is also in its 3D shape

</div>

</details>

The programs DaVinci Resolve (free), Premiere and After Effects can draw such graphs.

## Blacker than black

TaranLMG also described a different way to hide a picture. Web video normally uses brightness from 16 to 235, not the full 0 to 255, and the player stretches it so that 16 is black and 235 is white. Anything darker than 16 or brighter than 235 is still in the file but looks plain black or white. When the contrast is lowered by 20, it appears.

::image scopes/darkerthanblack1.png | A test image that looks ordinary

::image scopes/darkerthanblack2.png | The same image with less contrast, in which two messages become visible

Such a picture survives H.264 compression and, in 2021, survived uploading to YouTube. A screen recording loses it, so the test needs the original file.

No hidden picture was found in this way. This project read 1,705 videos, among them all long ones held in full or for at least 20 minutes, and up to 80 clips of each series of short ones. In [[test-log-single-videos#is-a-picture-or-text-drawn-under-black-or-over-white-in-any-video|387 of them some brightness lies under 16]], and in 430 over 235, counting every video with at least one such pixel. Drawn at strong contrast, these levels are fringes beside visible edges, stars around [[test-log-dots#which-videos-have-dots-and-were-they-there-to-make-files-differ|stray dots]] and squares 1 to 3 levels too dark or too bright, as compression makes them. A drawing planted by this project 2 levels under black was found in black frames, and one sent one place a frame at 1 level. In moving pictures such as [[upright|UPRIGHT]] a faint one could be missed. [[test-log-single-videos#is-a-picture-hidden-in-blacker-than-black|An earlier test]] had read 40 frames from each of 38 videos [@1].
