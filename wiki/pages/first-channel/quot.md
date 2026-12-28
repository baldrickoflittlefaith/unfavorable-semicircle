---
title: QUOT
family: Other videos
families: [text-in-sound]
tags: [moving picture, text in the sound, found by this project, one pixel per frame]
summary: A video of ten seconds with purple frames, whose sound is a text file, "Estab Discon" about 300 times. It was posted between BRILL 24000 and 24001. Its 121 frames make a square of 11 × 11 with light edges and a dark middle.
date: 2016-02-21
group: first
state: partly solved
shows: "Light edges and a dark middle, if it is 11 × 11"
channel: "[[first-channel|First channel]]"
length: "0:10"
sources: [QUOT]
evidence:
  - analysis/quot-text/text.txt | the whole text as read
  - analysis/quot-text/lead_every_fourth.txt | the check with every fourth letter
  - analysis/quot-text/align.txt | the values laid along the text
  - analysis/sound-pages/facts.txt | the figures on this page, measured from the saved file
  - analysis/sound-pages/facts.py | the script for them
  - analysis/sound-pages/draw.py | the drawings on this page
---
QUOT is a video of ten seconds that shows purple frames with a few white dots. It interrupted [[brill|BRILL]], a series of thousands of short videos: it was posted at 05:46 UTC on February 21, 2016, 23 minutes after BRILL 24000 and 14 minutes before BRILL 24001. The break at a round number suggests that it was planned.

::video one-offs/quot

::image analysis/sound-pages/quot.png | Six of the 121 frames of QUOT, made 2.5 times brighter by this project. From frame to frame the color of the whole frame changes, and the dots move

The frames are 50 × 50 pixels, at 12 a second. The background is one nearly even color, which goes from brighter to darker and back. A typical frame has three near-white pixels, and none has more than eight. The community's old database describes "white dots on a pulsing purple background."

## Frames as a square

The video has 121 frames, exactly enough for a square of 11 × 11. As a [[composites|composite]], for which the average color of each frame is used, the square is light at the edges and dark in the middle.

::composite one-offs/quot@11 | The colors of QUOT as pixels, 11 to a row, which are light at the edges and dark in the middle

At the right width, neighboring rows are alike. tomasfra posted [the first known composite](https://www.reddit.com/r/UnfavorableSemicircle/comments/4i9iuh/) on May 7, 2016. Every width from 4 to 40 was tried, and 11 gives the highest [[words#term-match-correlation-or-likeness|likeness]], 0.86. The next are 10 (0.78) and 12 (0.77); widths close to the right one always score well in a smooth picture. With the frames in random order, 11 reached 0.36 at most in 2,000 tries[@1].

The brightness rises and falls every 11 frames, and is lower throughout in the middle of the video. The two outer rings average 39.8 and the middle nine pixels 25.6, on a scale of 0 to 255. A plain pulse of 11 frames would give upright stripes and not a dark center. That the number of frames is also 11 × 11 supports the reading as a square. What the square represents is unknown.

::cloud one-offs/quot | The same colors as points in space, with red, green and blue as the three directions

## Sound

::sound analysis/sound-pages/quot.mp3 | The whole soundtrack of QUOT, which lies so low that small loudspeakers reproduce little of it

The community compared the single-channel sound to data being sent. Its pitch is very low: 99.7% of the energy lies below 52 Hz.

The sound is text played at 100 values a second, the rate of [[poem|the poem]]. When the filter of the sound's encoder (Opus) is undone, the clipped tops of the wave lie flat at full scale, which fixes the scale without reference to any reading. The 1,038 values then gather at 13 heights. These are the codes of the line feed, the return, the space and the letters D, E, a, b, c, i, n, o, s and t.

::image analysis/quot-sound/quot-text.png | Two stretches of QUOT's sound with the encoder's filter undone, drawn by this project. Each dot is one of the 100 values a second, with the character it stands for. The flat tops are where the sound was clipped

The text is "Estab Discon", repeated about 300 times. This project read it on December 23, 2026. Most copies end with a return and a line feed, the usual end of a line in a Windows text file. Others are followed directly by the next copy. From 7.3 seconds almost to the end, lines of two, one and one copies alternate:

> Estab DisconEstab Discon<br>
> Estab Discon<br>
> Estab Discon<br>
> Estab DisconEstab Discon<br>
> and so on

::image analysis/quot-text/quot-estab-discon.png | Two stretches of the sound with the encoder's filter undone, drawn by this project. Each dot is one of the 100 values a second. Below it are the characters it covers, of which the one in orange sets the height and the gray ones do not. ␣ is a space, CR a return and LF a line feed

Only every fourth character is heard clearly. The letters read directly from the wave make no words: `tDoEbs`, then a return, or `ains c`, then a line feed. They are every fourth letter of the text. Counting in fours through `Estab Discon` gives the groups `Ebs`, `s c`, `tDo` and `ain`, and no others. This results when a text file is opened as 16-bit stereo sound and one side is kept, or as 32-bit sound. One value then covers four characters. The fourth sets the height, the third adds less than half a step, and the first two are lost.

The reading rests on four tests:

- Written out with two, one and one copies a line and reduced to every fourth character, the text gives 94.3% of the 265 letters read from the regular part before the text was known. Reduced to every second, third or fifth, it gives at most 19%[@2].
- All 13 returns that were read stand after `Ebs`, and all 39 line feeds after `s c`. The text requires both.
- The whole text explains 97.7% of the 1,038 values to within one step. The best of 200 random orders of the same letters fits about five times worse[@3].
- The third character of each four, which was not used for the reading, leaves the fraction it should: 0.90 ± 0.13 of the expected amount.

At 14 short places the text differs, and the characters there cannot be read. The source is unknown. The words resemble abbreviations of "established" and "disconnected", as in a record of connections, but five web searches found no document or program that uses the phrase. The test log describes [[test-log-soundtracks#what-does-the-text-in-quots-sound-say|how this was tested]] and [[test-log-soundtracks#is-quots-sound-a-file-or-text-played-as-sound|how the letters were found]].

The sound can be examined [in the sound viewer](/wiki/sound-viewer#one-offs/quot&f=0-4000&detail=4).
