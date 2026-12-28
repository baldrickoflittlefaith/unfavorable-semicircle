---
title: SLIM's soundtrack
family: 3D shapes
also: {sound: }
tags: [computer file as sound, sound used again, found by this project, method]
summary: "The sound of the four SLIM videos: a repeating noise on the left, and on the right very likely a computer file of 16-bit numbers, opened as VOX, an old telephone sound code. The page describes, step by step, the tone by which it was recognized."
date: 2016-10-11
channel: "[[second-channel|Second channel]]"
length: "12:00 each"
sources: [SLIM]
evidence:
  - analysis/slim-right/CHECKS.txt | the reading of the right side of the sound, with marks set beforehand
  - analysis/slim-page/measure.py | measures the files and the sound from the four saved videos
  - analysis/slim-page/measure.txt | its results
  - analysis/slim-page/figures.py | draws the figures and cuts the sounds
  - viewer/build.py | compares the soundtracks, bit for bit
---
[[slim|SLIM]] is a series of four videos of twelve minutes, posted from October 11 to 13, 2016, whose frames send a 3D surface. They have two soundtracks: SLIM 0 and 2 share one, and SLIM 1 and 3 the other, equal bit for bit on both sides[@1]. The sound, unlike the picture, therefore does not run through the four videos in order. In each video the left and the right side are different sounds:

::sound analysis/slim-page/left-slim-0.mp3 | Sound 1, the left side of SLIM 0, 8 seconds from 1:00
::sound analysis/slim-page/left-slim-1.mp3 | Sound 2, the left side of SLIM 1, 12 seconds from 1:00
::sound analysis/slim-page/right-slim-0.mp3 | Sound 3, the right side of SLIM 0, 12 seconds from 0:04
::image analysis/slim-page/sound.png | The wave of SLIM 0. The left side (top) repeats itself every 1.9 seconds. The right side (bottom) changes between three states

The words of certainty are [[how-this-project-works#degrees-of-certainty|defined here]].

| Result | Certainty |
| --- | --- |
| SLIM 2 repeats the sound of SLIM 0, and SLIM 3 that of SLIM 1 | Proven |
| The right side is a list of 16-bit numbers, opened as VOX, an old telephone sound code | Very likely |
| The list is a sound recording that was made too loud | Likely |
| Identity of the recording, and source of the left side | Unknown |

## The two sides

The left side is loud, distorted noise. It repeats every 1.9 seconds, with a [[words#term-match-correlation-or-likeness|likeness]] of 0.998 in SLIM 0 and 2 and 0.999 in SLIM 1 and 3[@1]. In SLIM 0 and 2 it does so for all 12 minutes, in SLIM 1 and 3 outside the stretch shared with HARVEST. N25_CT13 found the repetition on March 1, 2024: "[the left channel almost exactly repeats the noise every ~91k samples](https://discord.com/channels/193619269794267137/193619269794267137/1213140426358525952) (which is around 2 seconds)." Its source is unknown. From about 6:14 to 9:56 the left side of SLIM 1 and 3 is [[slim#sound-from-harvest|proven]] to hold the same sound as HARVEST from about 6:44:33 to 6:48:16, as N25_CT13 [found](https://discord.com/channels/193619269794267137/193619269794267137/1469765464111452232) for SLIM 3 on February 7, 2026, and mnat [published](https://github.com/MaheshNat/unfavorable-semicircle) on December 25, 2026.

The right side is very likely a computer file, in all four videos. The [sound viewer](/wiki/sound-viewer#series/slim-0&t=4&s=12&ch=r&f=0-400) shows its steady tone as lines at 71.25 Hz and multiples of it.

## The file on the right side

Any file can be opened as sound. **VOX** is an old telephone sound code that turns each half byte of a file into one movement of the wave. The right side follows a steady clock of 285 movements a second, [[test-log-files#what-are-the-values-in-the-soundtracks-of-locus-and-slim|measured before the code was known]]. Two half bytes are one byte, and a common kind of sound file stores each height as a 16-bit number, which takes two bytes or four half bytes. At 285 half bytes a second, 285 ÷ 4 = 71.25 numbers are played each second, and each soundtrack holds about 51,300 of them. [[harvest-sound#the-slowest-layer|HARVEST]], a video of nearly ten hours posted a day before SLIM 0, very likely has a file read in the same way.

1. **Prediction.** If the highest 16-bit number, 32,767, is repeated, VOX must give the same four movements again and again, which is a steady tone of 71.25 Hz with one wave for each number. The height of the wave is fixed by the rules of the code, with nothing to adjust.
2. **Measurement.** Such a tone is heard for long stretches on the right side of all four videos, and never on the left. Its height was compared with VOX and with **IMA**, a similar sound code whose steps are larger, as the nearest alternative:

::image analysis/slim-page/tone.png | The tone in SLIM 0 lies on the curve calculated for VOX, not on that for IMA. Only the time was lined up, not the height

| Reading | Distance in SLIM 0 | Distance in SLIM 1 |
| --- | --- | --- |
| VOX, highest number | 1.04 | 0.56 |
| IMA, highest number | 24.5 | 24.5 |
| VOX, half the highest number | 40.7 | 40.7 |

The distance is the typical gap between the measured and the calculated wave. The full height of the sound is 128 on the same scale, so a gap of about 1 is very small[@2]. SLIM 2 and 3 have the sound of 0 and 1.

3. **Slow rises.** The slow rises of the wave, the third part of the right side in the picture above, are very likely the lowest numbers. They carry a faint ripple of 71.25 Hz, which silence would not give. [Its form](/wiki/file/analysis/slim-right/vox.png) lies between those calculated for the two lowest numbers.
4. **Whole file.** All numbers were calculated back and sorted into three states:

| State of the numbers | SLIM 0 and 2 | SLIM 1 and 3 |
| --- | --- | --- |
| Highest value (steady tone) | 28% | 38% |
| Lowest value (slow rise) | 42% | 32% |
| Between (busy) | 30% | 31% |

## Certainty

The whole sound was also rebuilt from the calculated numbers. VOX comes closest, but not by the margin required. Its distance from the real sound is 0.58 of that of the next best reading in one soundtrack and 0.59 in the other, where the criterion set beforehand was 0.5 at most[@2]. The format is therefore very likely and not proven. The test log describes [[test-log-files#what-is-the-data-in-the-right-channel-of-slim-0-and-1|how this was tested]].

## Kind of file

A sound recording made too loud is cut off at both ends, and then stands at the highest and lowest value for long stretches. HARVEST's file, which is a recording, has this form as well. SLIM's file is therefore likely a recording. Any other list of numbers cut off at both ends would look the same, so this is not proven. The original speed is unknown. At 8,000 numbers a second, a common rate for speech, the whole file would last only 6.4 seconds:

::sound analysis/slim-page/right-slim-0-at-8000.mp3 | Sound 4, the whole right side of SLIM 0, 112 times as fast. The speed was chosen by this project, and the true one is unknown. The sound is the video's own wave, played faster, and was not calculated from the numbers of the file
::sound analysis/slim-page/right-slim-1-at-8000.mp3 | Sound 5, the whole right side of SLIM 1, treated in the same way

## Search in other videos

The recording was not found elsewhere. A search of [[test-log-files#which-other-soundtracks-are-files-opened-as-vox-and-does-slims-file-hold-harvests-recording|581 soundtracks]] found the same kind of tone only in [[harvest-sound|HARVEST]][@3]. SLIM's recording was found neither in HARVEST's file nor in any other soundtrack. The middle of HARVEST's file, about 134 of its roughly 480 seconds, cannot be read reliably and is not covered.

The two soundtracks are not one slowed sound cut in two. They share no passage of 2,000 numbers or more, and the steady tone of one does not continue in step in the other. Whether both come from the same file is not known. [[audio-composites#other-videos|Files and pictures in sound]] lists the other videos with files.

## Open questions <span id="what-is-unknown"></span>

| Unknown | Step that would settle it |
| --- | --- |
| Identity of the recording or file | The file itself, in a public collection or in another soundtrack |
| Its original speed | The same |
| The source of the left side | Not examined beyond its repeats. The left sides of the two soundtracks are [[soundtracks#one-recording-in-different-files|partly alike]] |

The community noted that the two sides of SLIM 0's sound differ, and called the left "possibly in a loop." [[slim|SLIM's page]] describes the picture.
