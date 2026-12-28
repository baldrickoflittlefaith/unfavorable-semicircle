---
title: ⊕RATE
names: [sn rate]
tags: [picture from bars, moving picture, computer file as sound, game file, sound used again, found by the community, in the 2022 answers]
summary: "The only single video of the channel Stabilitory Newing: nine minutes and exactly 16,384 frames, which is 128 × 128, the size of the picture inside it. The first 3 minutes and 24 seconds of its sound play the notes of ⊕BROTHER 16 again, lower and at a slower tempo, which is proven for the first 1:28. Some of its short sounds are pieces of a file of the Unreal Engine, a program for making games, and many more are very likely pieces of files."
date: 2017-05-17
group: stabilitory-newing
state: partly solved
shows: "A picture 128 × 128"
length: "9:06"
channel: "[[stabilitory-newing|Stabilitory Newing]]"
sources: [RATE]
evidence:
  - analysis/mnat-round16/rate16b.txt | the three parts of the sound
  - analysis/newing-page/measure.txt | the count of the bars and the likeness at each row length
  - analysis/sn-clock/lead_check_rate.txt | a separate check of 12 of its windows as files
  - analysis/sn-clock/verdict-RATE.tsv | every window of ⊕RATE examined for a steady rate
  - analysis/sn-bars/window.py | the rule behind the bars
---

⊕RATE is a video of white bars that jump to new heights in every frame. It is the only one of its channel, [[stabilitory-newing|Stabilitory Newing]], that holds a whole picture by itself.

::video one-offs/rate

::image rate.3.webp | Picture reconstructed from ⊕RATE by N25_CT13, a member of the community, using the height of the third bar over time, 128 to a row

[[stabilitory-newing#from-one-bar-to-a-picture|The method]] is explained with this video on the page of the channel: the height of one bar in one frame is the brightness of one pixel.

⊕RATE appeared on May 17, 2017, at youtu.be/2cdAoVyvphk, after seven months without a video since the end of [[sn-brother]] on October 9, 2016. [[lanyard]] had appeared on the main channel five days before, and [[belt]] began later the same day, by the community's list. The hours are not known.

## The picture

The size is 128 × 128. The video has 16,384 frames, which is exactly that square. Independently, heights 128 frames apart have a [[words#term-match-correlation-or-likeness|likeness]] of 0.45, the best of all lengths from 20 to 600. At 127 and 129 it is 0.40 and 0.39[@1]. The second bar, treated in the same way, never exceeds 0.02.

The bars hold [[stabilitory-newing#in-colour|three values for each pixel]], very likely red, green and blue:

::image analysis/sn-bars/pictures/rate-colour-filled-large.png | The same picture in color. The green is in the data, whereas bright areas are only assumed to be near white

All three values are certain in 14% of the pixels, and the others were estimated from their surroundings. The assignment of the values to the colors is an assumption. With the usual order, parts of the picture are yellow-green.

The subject is not recognized. The 2022 [[answers|answers]], likely from the creator, say that RATE "started from image of large text (yes, there are Stabilitory Newing composites)." The second part proved right [[stabilitory-newing#how-the-pictures-were-found|three years later]]. No text can be made out. mnat, another member of the community, tested a capital letter that some thought to see in it: it fits with 0.12 (published on December 24, 2026), where letters hidden for the test fit with 0.38 to 0.45 (a day later, at [mnat](https://github.com/MaheshNat/unfavorable-semicircle)). [[test-log-colours#are-the-marks-under-stabilitory-newings-bars-text|This project's test]] recognized no letter either: 18 of 37 other pictures fit a letter at least as well. Only a very strong letter would have been noticed.

N25_CT13 also laid all the frames over each other, as was done for [[crimp]]. This shows how the bars are spread and not the hidden picture:

::image rate.n25.png | All frames of ⊕RATE laid over each other, by N25_CT13

## The sound

The sound chirps and buzzes like [[sn-brother|⊕BROTHER]]. The right channel appears to be a limited or filtered copy of the left; this was judged by ear only.

The first 3 minutes and 24 seconds play the notes of ⊕BROTHER 16 again at a slower tempo, which is proven for the first 1:28[@2]. The samples run 1.132 times slower, which makes them 2.15 semitones lower, but the notes follow each other 1.144 times slower. ⊕RATE is therefore not a slowed copy, and [[test-log-soundtracks#is-the-music-of-brother-one-score|the same notes were played at two tempos]].

::image analysis/brother-notes/same-score.png | Notes of one round of 35 beats in ⊕BROTHER 16 and in ⊕RATE, read by this project, with those found in both in blue

::sound analysis/brother-notes/same-round-brother-16-then-rate.mp3 | The same round of 35 beats, first in ⊕BROTHER 16 and then in ⊕RATE

Of 400 pieces of 0.45 seconds from the first 200 seconds of the left channel, [[test-log-soundtracks#which-soundtracks-share-a-recording-at-another-speed|396 were found in ⊕BROTHER 16]][@3]. A second program found 36 of 40 at this speed, and none at 1.128 or 1.136 times, backward, or in three other ⊕BROTHER videos.

::image analysis/speed-matches/rate-brother16.png | Comparison of ⊕RATE with ⊕BROTHER 16. The upper spectrogram shows ⊕RATE, and the middle one ⊕BROTHER 16, slowed 1.132 times by this project, with the same bright lines at the same places. The lower chart shows where each piece of ⊕RATE was found. The repeated slanting lines show a loop

::sound analysis/speed-matches/rate-then-brother16-slowed-1.132.mp3 | ⊕RATE, followed by the same place in ⊕BROTHER 16, slowed 1.132 times

- **Loop.** It lasts 17.60 seconds in ⊕RATE and 15.40 in ⊕BROTHER 16, a ratio of 1.143. This is slightly more than the change of pitch explains, because the loop was played again at a new tempo and not slowed as a whole. It is a round of 35 beats, in which the main sample falls at distances of 4, 4, 5, 4, 4, 4, 5 and 5 beats.
- **Two further parts.** [[test-log-soundtracks#what-does-rate-play-after-the-sound-of-brother-16|After the sound of ⊕BROTHER 16]] a second part follows until about 6:40, and a third from between 6:40 and 7:00 to the end. In the second the sound returns after 4, 9, 13 and 17 times 1.00267 seconds, a bar that mnat published on December 25, 2026, for 3:22 to 4:12. In the third it returns after the same multiples of 0.8102 seconds. Both parts, and the notes of ⊕BROTHER 16 before them, are played with one main sample. In the two later parts its notes fall on beats 4, 4, 4 and 5 apart. [[test-log-soundtracks#are-rates-second-and-third-parts-one-melody-and-do-they-stand-in-another-video|One phrase of 39 beats]] very likely stands in both parts, at the same pitch and at the two tempos. Whether the whole parts are one melody is undecided. The main sample is also in ⊕BROTHER 13. The two passages were found in no other soundtrack held.

::image analysis/rate-parts/phrase.png | Notes of the main sample in the second part (top) and the third (bottom), aligned at the common phrase

::sound analysis/rate-parts/part2-as-posted-then-main-sample.mp3 | The phrase in the second part, from 4:47.7, followed by the main sample alone, put together again by this project

::sound analysis/rate-parts/part3-as-posted-then-main-sample.mp3 | The same phrase in the third part, from 8:23.4, followed by the main sample alone

::image analysis/mnat-round16/rate-parts.png | Likeness of the left side of ⊕RATE to itself a fixed time later, for three distances. Each distance fits one part only

- **Order.** ⊕BROTHER 16 was posted eight months earlier. ⊕RATE has the recording [[test-log-soundtracks#is-the-low-band-of-brothers-sound-a-row-of-stored-values|without the filter]] that lies over ⊕BROTHER 16. It is therefore not a slowed copy of the posted ⊕BROTHER 16, and both very likely come from an original without the filter.
- **Computer files.** In [[test-log-files#are-the-other-samples-of-belt-brother-and-rate-computer-files|482 of 1,812 windows]] of a quarter of a second the wave is a row of separate values played at a steady rate, and the same values return at other rates. About half of these windows also show the numbers of 2, 4 or 8 bytes that are usual in files. Many of the samples are therefore very likely pieces of computer files, and part of them has been recognized (next point). Of 161 such sounds, 41 hold the same values as a sound in ⊕BELT.
- **Unreal Engine.** An index of this engine is proven to be played. In 92 of the windows the wave [[test-log-files#what-are-the-sounds-of-belt-and-rate-in-which-every-second-value-is-constant|spells `FindInBlueprintManager`]], a name that the engine writes into the search index of a Blueprint, a program drawn as boxes and lines[@4]. The same index is played in ⊕BELT, and an index of this kind very likely [[holdout#the-file-behind-the-noises|lies behind the noises of HOLDOUT]]. In 29 of 179 windows half or more of the pieces [[test-log-files#does-a-search-with-short-pieces-name-the-file-behind-another-sound|agree with contents of public Unreal packages]], very likely best with those of versions 4.8 to 4.10.
- **⊕BELT 12.** One sound of 0.3 seconds, at 3:31 in ⊕RATE, is very likely also in ⊕BELT 12, one semitone higher.

## The name

Its meaning is unknown. [Rate limiting](https://en.wikipedia.org/wiki/Rate_limiting) has been suggested.
