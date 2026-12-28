---
title: LANYARD
tags: [moving picture, sound not explained]
family: Pulses, lines and noise
summary: "A video of gray shapes over a grinding noise with a steady pulse of 90 a minute. The picture ends after 30 seconds, the sound after 89. The shapes show ten new pictures a second and run through a cycle of about 1.9 seconds with five faster swings in it. No link between picture and sound was found, and neither has been identified."
date: 2017-05-12
group: second
state: open
shows: "Gray shapes that stop after 30 seconds"
channel: "[[second-channel|Second channel]]"
length: "1:28"
sources: [LANYARD]
evidence:
  - analysis/lanyard-page/CHECKS.txt | the marks for the tests on this page, each written before its run, and the outcomes
  - analysis/lanyard-page/claims.tsv | every main statement on this page, with its source and the check
  - analysis/lanyard-page/loop.txt | the loop of 80 frames, the two periods, and whether the returning pictures are the same; loop.py made it
  - analysis/lanyard-page/phases.txt | the cycle in 20 steps, and how well it predicts a picture; phases.py made it and the drawings
  - analysis/lanyard-page/fives.txt | the period of five beats in the sound; fives.py made it
  - analysis/lanyard-page/second.txt | the same with separate code; second.py made it
  - analysis/lanyard-page/half.txt | where the full height of the wave ends; half.py made it
  - analysis/lanyard-page/shared.txt | periods, sounds and shapes of other videos, and the heights of the wave; shared.py made it
  - analysis/lanyard-page/measure.txt | both copies, the frames, the pulse to the end, the 68 pauses; measure.py made it
  - analysis/lanyard-page/more.txt | the two copies against each other; more.py made it
  - analysis/lanyard-page/thirds.txt | the changes by remainder of three, with three control videos; thirds.py made it
  - analysis/lanyard-page/tens.txt | the pictures against the sound, and their return; tens.py made it
  - analysis/lanyard-page/course.txt | the passages that return, and the two rhythms; course.py made it
  - analysis/lanyard-page/pixels.txt | the rhythm of each pixel by itself; pixels.py made it
  - analysis/lanyard-page/sway.txt | the displacement of the whole picture, and the pulse by pitch; sway.py made it
  - analysis/lanyard-page/coordinator_check.txt | a second program for the ten pictures a second and the return
  - analysis/lanyard-page/draw.py | the pictures and a clip
  - analysis/least-known/measure.txt | the first measurement of the file
  - analysis/least-known/pulse.txt | the first measurement of the pulse
  - analysis/mp3-survey/table.tsv | the MP3 scores of all soundtracks
  - analysis/slow-files/survey.tsv | the upper edge of the sound
  - analysis/video-structure/check.txt | the units of the video file
---
LANYARD is a video of 1 minute 28 seconds, posted on May 12, 2017, on the [[second-channel|second channel]]. Gray shapes tremble over a grinding noise, and at 0:30 the picture ends while the sound goes on. What the picture shows, what the sound is and why the picture ends early are unknown.

::video one-offs/lanyard | LANYARD, in [the better of two copies](#copies), that of the 2023 archive ([original link](https://youtu.be/s-H9-8YWU9c), [mirror](https://www.youtube.com/watch?v=smLdTcvkvAw))

::image analysis/lanyard-page/loop.webp | The motion at its true speed. The left panel shows 7.7 seconds of the 2023 copy, from 0:10.7, and the middle panel the same cycle, cleaned by this project by averaging. The right panel shows only what changes in the middle one, four times as strong, with gray for no change

## Summary of results <span id="what-is-known"></span>

The words of certainty are [[how-this-project-works#degrees-of-certainty|defined here]].

| Result | Certainty |
| --- | --- |
| The file has 450 frames of 50 × 50 pixels in gray, 15 a second. They end at 30.0 seconds, the sound at 88.9 | Proven |
| The first 14 frames are black. The other 436 hold 291 pictures, [ten a second](#ten-a-second) | Proven, in the 2023 copy |
| The pictures run through [a cycle of about 1.9 seconds](#return) | Proven for a return after about 1.9 seconds; the period grows slowly. Two criteria for a constant period were not met |
| Each cycle holds five faster swings of about 0.38 seconds | Proven from 0:10.7 to 0:26.6, likely before |
| The pictures that return are the same pictures | [Undecided](#same-pictures) |
| The changes of the picture follow the sound | [No link found](#picture-and-sound) |
| A bass beat sounds every 0.6666 seconds, 90 a minute, to the end. Up to 0:32 [two of every five beats](#five-beats) are louder | Proven |
| A second layer of the sound ends at 0:40 | [Likely](#five-beats) |
| Subject and source of the picture, source of the sound, meaning | Unknown |

## The picture <span id="picture"></span>

From 0.93 seconds gray and white shapes stand on black: two slanted white lines, and a bright area under the lower one. The community's page compares them with a close view of an X-ray or MRI scan. On July 23, 2017, Imaginewattsreal [saw](https://www.reddit.com/r/UnfavorableSemicircle/comments/6atyre/) a skull in the middle.

::image analysis/lanyard-page/average.png | The average of the 436 frames, made by this project, in which parts that change are blurred (left), and one picture as it is (right)

The shapes keep their places to the end. As a whole the picture shifts by about a tenth of a pixel, and the changes are in the edges and in the gray areas.

### The two copies <span id="copies"></span>

Two copies are held, both MP4 files with 450 frames and the same sound, one from the [[archives|archive of 2019]] and one from that of 2023. The 2023 copy is the better one for the picture, and is used by the player and for the measurements below. Compression, which leaves out detail to save space, made the 2019 copy hold a picture for several frames where the 2023 copy goes on to new ones[@2]. Single frames of the two differ by 17.8 of 255 levels on average.

### Ten pictures a second <span id="ten-a-second"></span>

::image analysis/lanyard-page/frames.png | Frames 66 to 71 of the 2023 copy (top) and the 2019 copy (bottom). In the 2023 copy every third frame repeats the one before

This project measured by how much each frame differs from the one before. In the 2023 copy the frames follow a fixed rule: two new pictures, then one repeat[@3].

| Frame number divided by 3 leaves | Average change on arriving, of 255 | Steps with a change of 4 or more |
| --- | --- | --- |
| 0 | 16.3 | 145 of 145 |
| 1 | 0.7 | 9 of 145 |
| 2 | 16.2 | 145 of 145 |

This is what results when a film of ten pictures a second is stored at 15 frames a second. The source therefore very likely had ten a second. The compression of the 2023 archive does not cause the rule, since [[hull|HULL]], [[upright|UPRIGHT]] and [[love|LOVE]] from the same archive lack it.

The repeated frames were then taken out, so that 10 pictures last 1 second.

### The cycle of 1.9 seconds <span id="return"></span>

The cycle was found by comparison. Each of the 291 pictures was compared with every other:

::image analysis/lanyard-page/matrix.png | Likeness of each picture to every other, with time running to the right and downward. The bright diagonal is each picture beside itself. Every line parallel to it is a stretch of pictures that is followed later by similar ones in the same order. The orange rings mark the ends of the clearest

The lines lie 19, 38, 58, 77, 96 and 115 pictures from the diagonal, which are multiples of about 19.2. The clearest joins the 83 pictures from 10.7 to 19.0 seconds with those that come 7.7 seconds later. Their order matters: ten pictures in a row are up to 8.9 levels more alike than expected, and at most 2.7 if the second passage is reversed.

For the measurement, the slow and the fast period were each fitted to the [[words#term-match-correlation-or-likeness|likeness]] at every distance. The ranges in parentheses hold 95% of 300 repeats with blocks of pictures drawn at random[@4].

| Part | Slow cycle | Fast swing | Slow divided by fast |
| --- | --- | --- | --- |
| 0:00.9 to 0:10.6 | 1.79 s (1.77 to 1.79) | 0.353 s (0.352 to 0.354) | 5.07 (5.01 to 5.09) |
| 0:10.7 to 0:26.6 | 1.925 s (1.916 to 1.940) | 0.384 s (0.384 to 0.385) | 5.01 (4.99 to 5.04) |
| 0:20.3 to 0:29.9 | 2.04 s (1.99 to 2.09; an earlier calculation gave 1.97) | Not measurable | – |

The fast rhythm therefore exists beside the slow one and is a part of it, since five swings make a cycle and both become longer together. In the first two parts it is stronger than in all of 500 random orders that keep the slow cycle.

One cycle can be cleaned by averaging. From 0:10.7 to 0:26.6 the period is constant, and these 160 pictures hold 8.3 cycles. A period of 19.25 pictures does not end on a whole picture, so each cycle shows slightly different moments, 77 in all, before the same moment comes again after 7.7 seconds. The pictures of each twentieth of the cycle were averaged:

::image analysis/lanyard-page/phases.png | The cycle in 20 steps, each the average of six to nine pictures. Every row is one of the five fast swings, and the gray patch left of the middle is darkest in the second picture of each row

The result was checked by prediction. A picture is predicted from the other cycles with an error of 12.3 levels. The average of all pictures gives 14.8, and the best of the wrong periods 14.9[@5]. Averages from odd and from even cycles agree at 0.57.

::image analysis/lanyard-page/swings.png | Strength with which each pixel swings with the slow rhythm (left) and the fast one (right), bright for strong. The slow one lies mostly in the edges and in the area at the bottom, the fast one also in the patch left of the middle

The cycle is neither a flicker nor a shaking of the frame, because the lines remain when all pictures are brought to one brightness and contrast, and the displacement of the whole frame does not follow it. The change is within the shapes. A thing that turns or swings, a repeating effect of a program, and a film of something that moves regularly would all give such an order. The test does not separate them. At ten pictures a second, 2.6 swings a second also look exactly like 7.4.

### A loop of 80 frames <span id="eighty-frames"></span>

On December 25, 2026, mnat [published](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl) that LANYARD "loops an 80-frame" motif (`yt2_recover_hull_lanyard_crimp_and_wingset_signal_anatomy`, marked as proposed, without a method)[@6]. Eighty frames are 5.33 seconds. This project compared all frames at every distance from 5 to 300, with the repeats left in:

::image analysis/lanyard-page/distances.png | Likeness of the frames by their distance in frames, where higher means more alike. The orange lines mark multiples of 1.925 seconds, and the blue lines 80 and 160 frames

A loop of 80 frames would give peaks at 80, 160 and 240. At distances of 160 and 240, however, the frames are less alike than average[@7]. The peak nearest to 80 is at 81 frames, or 54 pictures, which is 14 fast swings, and is weaker than those at 28 and 115. The 2019 copy shows no such loop either. The return after about 1.9 seconds is therefore right, and 80 frames is likely a side effect of the fast rhythm.

### Whether the same pictures return <span id="same-pictures"></span>

Whether the returning pictures are the same is undecided. Pictures 7.7 seconds apart differ by 13.6 levels in the middle case. The same picture, stored in both copies, differs by 10.5 to 13.6, through compression alone. Half of the pairs are thus within what compression explains, and half are over it. One clip repeated without change through the whole film is excluded, because the period grows.

### Picture and sound <span id="picture-and-sound"></span>

No link was found. The strength of each change was compared with the loudness of all pitches, of the bass and of the noise, and with the rise of each. When the changes are moved along the sound, 81% of the wrong positions fit as well or better[@8]. A link required under 1%. In a control, 5% of the changes were moved to the sharpest rises of the bass, and the test found them in 20 of 20 trials.

The cycle of the picture is not three beats of the sound either. These last 2.00 seconds and do not change, while the cycle grows. A link with the content of a picture, instead of the strength of its change, could be missed.

## The end at 0:30 <span id="the-end"></span>

On YouTube the picture stopped at 0:30, and the controls with it. On May 13, 2017, Richard_MF_Nixon [reported](https://www.reddit.com/r/UnfavorableSemicircle/comments/6atyre/) that the bar fills at 33 seconds[@9]. ShadowMorphyn answered that BROTHER 55 on [[stabilitory-newing|Stabilitory Newing]] did the same, and koopinator2 named [[limit|LIMIT]] on May 24. SaintNewts [measured](https://www.reddit.com/r/UnfavorableSemicircle/comments/6efhdi/) 30.00 seconds of picture and 88.91 of sound. Both copies held here agree and contain no further frames[@1]. [[love|LOVE]] and [[bring|BRING]] also have more sound than picture.

Such a file is simple to make. On July 18, 2017, 4of92000 [reported](https://www.reddit.com/r/UnfavorableSemicircle/comments/6o22ce/) that vantjac had made one, apparently by joining a short video and a longer sound with the program ffmpeg[@10]. On August 21, 4of92000 [added](https://www.reddit.com/r/UnfavorableSemicircle/comments/6uze1i/) that extra had found the method independently. No damage is therefore needed for such a difference, but how LANYARD was made, and whether the difference was intended, remain unknown. Three other explanations were given:

- A fault of the upload was suggested by aa2244 on May 13, 2017.
- Altered data on size and length, meant to attack players, were suggested by FesterCluck from [May 31, 2017](https://www.reddit.com/r/UnfavorableSemicircle/comments/6efhdi/), on. The saved file [[test-log-files#do-the-videos-state-two-different-picture-sizes|states one size throughout]] and [[test-log-files#is-there-data-in-the-videos-that-players-skip|has no hidden units]]. YouTube converted every upload, however, so this says nothing certain about the file that was sent. [[exploits|No attack has been shown]] in any video of the channels, and the [[answers|2022 answers]] deny hacking.
- Errors made for their look are named in the 2022 answers, which speak of "a bit of datamoshing/encoding errors thrown in" but do not mention LANYARD.

## The sound <span id="the-sound"></span>

The sound has one channel in both copies.

::sound analysis/least-known/lanyard.mp3 | LANYARD from 0:10 to 0:30, at 0.6 of its volume ([in the sound viewer](/wiki/sound-viewer#one-offs/lanyard&t=10&s=20&f=0-5000))

::image analysis/lanyard-page/map.png | The whole sound as a spectrogram, 30 seconds to a row. Brighter means louder. The white marks stand 0.6666 seconds apart, and the dark upright lines are the pauses

- **Pulse.** The community noted a bass sound about every two thirds of a second, and this project measured 0.6666 seconds. In each of nine pieces of 9.8 seconds the beats fall at the same moments within 0.04 seconds, so the pulse neither drifts nor restarts[@11].
- **Bands.** The grinding noise is strongest near 2,740 and 2,500 Hz, and these pitches do not move. It is slightly louder between the beats than on them. The band at 2,733 Hz is 29 Hz wide and [[test-log-soundtracks#is-there-a-whistle-in-lanyard-and-does-another-soundtrack-have-it|is noise, not a tone]][@12]. mnat calls it a whistle of 2,735 Hz. Its loudness follows the beat, and none of 140 other soundtracks has it.
- **Pauses.** The noise from 2,000 to 3,800 Hz stops 68 times, for 0.04 to 0.71 seconds. The longest are at 0:58 to 1:01. They do not follow the pulse: 95% of other lengths fit their starts as well.
- **Upper limit.** The level falls by 21 decibels between 3,750 and 3,950 Hz. This fits a sound once stored with some 7,700 to 8,000 values a second, or one that was filtered. No [[test-log-files#which-other-soundtracks-are-files-played-slowly|steady clock of values]] was found.
- **MP3.** The traces of [[soundtracks#which-were-once-mp3s|MP3 compression]] score 98.6. Sounds that were never MP3s reach at most 10.3 in an MP4 file.
- **Not a plain loop.** No piece of 8.2 seconds [[test-log-soundtracks#which-soundtracks-play-a-passage-again-and-is-fonds-passage-in-any-of-them|returns as the same wave]]. A loop under a changing noise could be missed.

::image analysis/mnat-round12/lanyard-band.png | The band in the mean spectrum (left), and how much its loudness resembles itself some time later (right)

::sound analysis/lanyard-page/pauses.mp3 | The longest pauses, from 0:57 to 1:09, at 0.6 of the original volume

### Groups of five beats and two heights <span id="five-beats"></span>

::image analysis/lanyard-page/beats.png | The two heights of the pulse. The upper graph shows how high the wave rises on each beat, where 1 is about full height. The lower graphs show 0.07 seconds of two beats, whose tops are cut flat at full height (left) and at half height (right)

Up to 0:32 the full height is reached on the first and third of every five beats, and 99.8% of the flat tops at full height lie there. None of 10,000 random orders of the beats does as well[@13]. The wave below 150 Hz shows it separately: it resembles itself most after five beats (0.44) and ten (0.50), and at most 0.39 after any other number up to twelve. From 0:45 on this is gone. mnat [published](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl) this period of 3.33326 seconds on December 25, 2026 (`lanyard_two_thirds_second_beat`)[@14], and it is confirmed here for the first 32 seconds. According to mnat the period is lost between 44.5 and 66.7 seconds and then returns in step. A test by this project did not find it again after 66.7 seconds, but that test is weak: in the second quarter of the sound it finds the known period only barely.

The wave rests at five heights, 0, ±0.48 and ±0.95[@15]. A flat top arises when a sound is overloaded, that is, louder than its limit. The heights have three different causes here:

| Height | Where it occurs |
| --- | --- |
| 0 | In the pauses, 52% of their time, against 1% elsewhere. It is silence |
| ±0.48 | On the beats, 11% of the time within 0.1 seconds of a beat, against 0.5% far from one |
| ±0.95 | Only on beats, and last at 0:40.5 |

The bass beat is therefore overloaded at half of the full height, and up to 0:40 something doubles it[@16]. After 0:40 the noise is no weaker. The maker thus did not simply lower the volume, and a second layer that ends there is likely. The two layers are not two unrelated overloaded sounds, which would cancel one another to 0 as often as they add up, whereas on the loud beats 0 is eleven times rarer than ±0.95. The same sound laid twice in step would fit.

[[sqen|SQEN]], [[harvest-sound|HARVEST]] and [[wingset|WINGSET]] [[test-log-files#do-mnats-remaining-findings-on-sounds-and-signs-hold|rest at the same heights]]. The same way of mixing could have been used in all of them. A common recording does not follow, because any overloaded sounds mixed in this way give these heights.

## Similar periods in other videos <span id="other-periods"></span>

| Video | What returns | Period |
| --- | --- | --- |
| LANYARD | The picture, from 0:10.7 to 0:26.6 | 1.925 s (1.916 to 1.940) |
| [[slim-sound|SLIM 0 and 2]] | The left side of the sound | 1.9000 s |
| [[wingset|WINGSET]] | The pauses of the sound | 1.911 s, at the end 1.894 |
| HULL, LOVE, UPRIGHT | [No return of pictures found](/wiki/file/analysis/held-pictures/order.txt) | – |

The other two periods lie outside the range of LANYARD's. They also belong to sounds, while LANYARD's own sound has no such period. A search at 1,008 speeds found no shared recording, and no shared shape was found with HULL, LOVE or UPRIGHT, <span id="fold-the-two-comparisons-with-their-controls"></span>whose look the community had compared ([[test-log-pictures#is-lanyards-picture-a-loop-of-80-frames-and-does-its-sound-have-groups-of-five-beats|figures and controls]]).

## Other tests of LANYARD <span id="tests"></span>

<span id="fold-four-searches-that-found-nothing-certain"></span>Four searches found nothing certain: for [[test-log-soundtracks#which-soundtracks-are-others-at-a-different-speed|the same recording elsewhere]], for a shared sound with [[test-log-soundtracks#is-crimp-slowed-down-in-brother-2|⊕BROTHER 2]] and with [[test-log-soundtracks#is-fonds-left-channel-data-on-a-clock|FOND's left channel]], and for [[test-log-sound#on-off-bytes-in-other-sounds|letters in bursts of static]]. [[sound-searches|Wider searches]] for speech, signals, computer files and shared recordings covered LANYARD as well, and recognized nothing. [[wingset#comparison|A table]] sets it beside four other videos of unknown source.

## Open questions <span id="what-would-settle-it"></span><span id="what-is-unknown"></span>

- **The subject of the picture** is unknown. A source must have the same two slanted lines above a bright area. The [cleaned cycle](#return) is the clearest version available to search with.
- **The cause of the two rhythms** is unknown, as is the reason why both slow down.
- **The source of the sound** is unknown. It must have a pulse of 90 a minute and bands at 2,500 and 2,740 Hz, or the same proportions at another speed.
- **The layer that ends at 0:40** has not been separated.
- **The missing minute of picture** may or may not have existed.

## Date and name

ZUSCO_ [linked LANYARD on Reddit](https://www.reddit.com/r/UnfavorableSemicircle/comments/6atyre/) on May 12, 2017, at 20:58 UTC. It came 38 days after [[broad|BROAD]] ended, and no series followed on this channel. Five days later [[rate|⊕RATE]] appeared on Stabilitory Newing.

A lanyard is a cord for keys or a badge, and on a ship a rope for securing things, which would suit HULL. [KH-6 Lanyard](https://en.wikipedia.org/wiki/KH-6_Lanyard) was a US spy satellite program. No evidence favors any of these.

<details class="data" markdown="1"><summary>Two more drawings of the return <span id="fold-three-more-drawings-of-the-return"></span></summary>

::image analysis/lanyard-page/return.png | Five successive pictures (top) and the five that follow 7.7 seconds after them (bottom)

::image analysis/lanyard-page/course.png | Strength of two patterns of light and dark in each picture. The first swings about every 1.9 seconds, the other about every 0.38

</details>

<details class="data" markdown="1"><summary>How to repeat the measurements</summary>

The scripts require Python with numpy, scipy, matplotlib and Pillow, and ffmpeg. They run from the project folder. `MP4` is the file `♐LANYARD.mp4` from the [[downloading|archive of 2023]], and `FOLDER` holds it with `♐HULL.mp4`, `♐UPRIGHT.mp4` and `♐LOVE.mp4` from the same archive. `SLIM0` is the file of SLIM 0.

    python3 -B analysis/lanyard-page/measure.py MP4
    python3 -B analysis/lanyard-page/more.py MP4
    python3 -B analysis/lanyard-page/thirds.py FOLDER
    python3 -B analysis/lanyard-page/tens.py MP4
    python3 -B analysis/lanyard-page/course.py MP4
    python3 -B analysis/lanyard-page/sway.py MP4
    python3 -B analysis/lanyard-page/pixels.py MP4
    python3 -B analysis/lanyard-page/loop.py MP4
    python3 -B analysis/lanyard-page/phases.py MP4
    python3 -B analysis/lanyard-page/shared.py MP4 SLIM0
    python3 -B analysis/lanyard-page/fives.py
    python3 -B analysis/lanyard-page/second.py MP4
    python3 -B analysis/lanyard-page/half.py
    python3 -B analysis/lanyard-page/beats.py
    python3 -B analysis/lanyard-page/draw.py MP4

The expected output is in the `.txt` file of the same name. Pictures are counted from 0, the first at 0.9 seconds.

The nine exceptions to the rule of three are small, at most 6.1 levels, and stand exactly 48 frames apart, from frame 64 to frame 448. Their cause is unknown.

Each pixel by itself gives the slow cycle as well. In 19 to 25% of the changing pixels the strongest rhythm is within 5% of it. In 200 random orders of the pictures at most 4% are.

The criteria that were not met stand in the test log, under [[test-log-pictures#do-lanyards-pictures-change-at-a-fixed-distance-return-or-follow-the-sound|the return of the pictures]] and [[test-log-pictures#is-lanyards-picture-a-loop-of-80-frames-and-does-its-sound-have-groups-of-five-beats|the loop of 80 frames]].

</details>

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **Five beats.** Earlier statement: they do not stand out, against mnat's result. Corrected: they do, up to 0:32. The first test took the whole sound, in which they are diluted.
- **The fast rhythm.** Earlier statement: likely a part of the slow one. Corrected: five swings to a cycle, measured from 0:10.7 to 0:26.6.
- **The two copies.** Earlier statement: the 2023 copy has the same picture as the 2019 copy. Corrected: the sound is the same, but the 2023 copy holds many pictures that the 2019 copy lacks.
- **The changes.** Earlier statement: they are irregular. Corrected: ten pictures a second, with a cycle of about 1.9 seconds.
- **The end of the picture.** Earlier statement: Richard_MF_Nixon reported a stop at 0:30. Corrected: he wrote of 33 seconds; 0:30 is the figure of the community's page. The way to make such a file, published in July 2017, was missing.
- **Length of the pulse.** Earlier statement: steady for at least 53 seconds. Corrected: to the end.

</details>
