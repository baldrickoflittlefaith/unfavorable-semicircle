---
title: Making a composite
names: [how to make a composite, creating a composite image, how to make pictures from the videos, how do you turn the videos into pictures, reverse engineering attempts]
tags: [one pixel per frame, copies and fakes, method]
order: 2
summary: "How to turn a video into its hidden picture with the tools on this site, with Dom's program, or by hand, and the videos that other people made in the same style."
sources: [Creating_a_Composite_Image, Reverse_Engineering_Attempts]
---

A [[composites|composite]] can be made with the tools on this site, with a program or by hand. This page describes the available tools, then the manual method.

## With the tools on this site <span id="the-quick-way"></span>

- **[Composite maker](/viewer#composites).** Open a video in the [player](/viewer) and choose "Open in the composite maker", or open the maker directly. Drag the width until the picture appears, or press "Calculate row length" ([explained below](#calculated-width)). Decimal widths are accepted, because [[composites#fractional-row-lengths|the true row is often a fraction of a frame longer or shorter than a whole number]], and the result can be saved as a PNG file.
- **[[composite-gallery|Gallery]].** Versions marked "any width" have the same control. Pressing a pixel gives its frame number, its color and a link to that moment of the video. Two versions can be placed side by side or one over the other.
- **[[clip-wall|Wall of clips]].** This tool is intended for series in which each short video is one pixel. "Clips in a row" changes the width ([season 4 at 68](/wiki/clip-wall#season-4&w=68), [at 69](/wiki/clip-wall#season-4&w=69)), and every square plays its clip.
- **[3D viewer](/3d).** The link "View its colors in 3D" beside a video in the player, and the button "3D" under a video on a page of this wiki, plot the same colors [[3d-composites|as positions]].

For a video that is not held here, Dom's [composite tool](https://github.com/applesdom/composite) is a Python program with a graphical interface, written for Python 3.6.9. [[tools|Tools]] lists the others.

## Finding the width

[[composites#how-do-you-find-the-width|Composites]] gives the general method. [[brine|BRINE]] is an example. Each of its 16 videos has 5,407 frames: 180.2333 seconds at 30 frames a second.

- At 540 the picture is slanted.
- At 541 a single video stands nearly upright, in ten rows. This is the best whole number.
- At 1,080, in five rows, the picture is doubled. Some of Tomas F's early versions show this.
- With fractional widths allowed, a row of a single video takes 540.54 frames (see [[shared-brill-picture|the BRILL family]]). The 16 videos joined need [[brine#place-in-the-picture|540.7]] [@brine-4], because each begins about 1.6 frames late.

None of these is the real width. BRINE was made at 55.5 pixels a second [@brine-3] and is [[true-sizes|1,000 wide]]. Saving it at 30 frames a second dropped nearly half of the pixels, which left rows of about 540.

### Calculating the width <span id="calculated-width"></span>

The button "Calculate row length" in the [composite maker](/viewer#composites/brine) finds the width from the colors. [A program](/wiki/file/tools/best_width.py) does the same outside the browser. For the 16 videos of BRINE it gives 540.699. The steps are:

1. **Neighbors are discounted.** Pixels that follow one another are often alike, whatever the width. This part of the likeness is removed first.
2. **The list is compared with itself** at every distance. In a picture, each pixel resembles the one a row above it, and also those two, three and more rows above.
3. **Near and far rows are judged together.** Neighboring rows of BRINE fit nearly equally well at 540 and 541. Rows 40 apart fit only close to 540.70, because an error of a tenth of a frame has grown to four frames there. Up to 512 rows are used.
4. **Shorter rows are tried.** Two rows side by side repeat as regularly as one. If half, a third or a fifth of the width fits as well, it is taken.
5. **The result is tested.** The calculation is repeated on each half of the list, and on copies in which short pieces of the list were put in random order. BRINE scores 102.8 and its scrambled copies at most 3.7 [@1].

::image analysis/best-width/rows-apart.png | Likeness of rows 1, 10 and 40 apart in BRINE's joined videos at each row length, and the score of all distances together. The further apart the rows, the narrower the peak

The answer comes with one of four words:

| Word | Meaning |
| --- | --- |
| Clear | A high score, and both halves of the list give the same width |
| Clear, but not to the last digits | A high score, but the halves differ slightly |
| Weak | Above every scrambled copy, but with a low score, or visible in one half only |
| No row length found | No better than a scrambled list |

"Straighten" looks only within one pixel of the width already set. Neither button changes the picture until one of the widths offered is pressed.

"Clear" means that rows line up. It does not prove that there is a picture: [[stem|STEM]], a list of points of a 3D shape, gives a clear 192. Lines that slant the same way all over a picture mislead the calculation. [[brother|BROTHER]] has many lines at 45 degrees, and the calculation gives 666.5 frames where 667.83 are right. Pictures of about 1,000 pixels, such as [[revi|REVI]], can be missed. [[test-log-sizes#can-the-row-length-be-calculated-from-the-colours-alone|The test]] lists every case.

The picture of each BRINE video continues directly below that of the one before.

::composite brine/0@541 | Picture reconstructed from BRINE 0, 541 frames to a row

A picture that appears twice is a sign that half of the pixels are missing. [[bring|BRING]] shows its picture twice at 147, because one row takes 73.5 frames [@bring-1]. With a width of 73.5 it appears once.

Videos of the [[third-channel|third channel]] made at 25 pixels a second need one step first: the removal of the repeated frames, one in six. The widths are then whole numbers, and small marks become readable. [[true-sizes#method|True sizes]] explains how to test for repeats. The switch "Leave out repeated frames" in the [composite maker](/viewer#composites/one-offs/port@332,norepeats) takes them out, as does `analysis/pictures-study/unrate.py`.

## By program

[[repeat#pictures-from-colours|Repeating the work]] has one program that does all of this: it finds the repeated frames and the row length, and draws the picture from any video file. The same page lists the public videos.

## By hand

The method requires ffmpeg, Python 3 and the Pillow library. Tomas F and piecat used it in 2016.

1. Make a folder with `videos`, `keyframes` and `output` inside it, and put the video in the first as `BRINE0.mp4`. Leave ♐ out of the name.
2. Save every frame as an image:

        ffmpeg -i videos/BRINE0.mp4 keyframes/output-%04d.png

3. Get [piecat's script](http://pastebin.com/WMkfkcRk). Set the input and output folders, `width = 541` and `height = int(5407/width)`.
4. Run it with `python3 composite.py` and look in `output`.

Empty `keyframes` before starting another video. For a whole series, join the videos into one first. The script makes one pixel per frame. Larger squares require the thumbnail size, the height and the step in both directions to be changed together. The saved community page listed below has those edits, and the original installation steps for a Mac.

## Exclusion composites

piecat suggested stacking every video of a series in Photoshop with the "exclusion" blend, which shows only where they differ, then saving that as a video and making a composite of it.

## People who made their own

The method can be tested in reverse, by starting with a picture and making a video in the same style.

Freezepond made [[bering|BERING]] in this way ([on YouTube](https://youtu.be/8MaRI8iq-iA)). Only part of the picture was used, to keep the video short.

::image Bering_original_picture.png | Freezepond's original picture, a map of the Bering Strait with three countries filled with their flags

::image Bering_composite.png | The composite of the finished video, which shows a strip of the same map

extra made [another](https://youtu.be/yIrgegcUugg). The method was to add noise to a picture in Photoshop, save each pixel as an image, scale each up to 50 by 50, scatter random dots on it, and join them with ffmpeg. The sound is [POCSAG](https://en.wikipedia.org/wiki/POCSAG), a pager signal, taken from YouTube.

::image Extra-composite.png | The composite of extra's video: blue and yellow dots with dark curves and straight edges
