---
title: LONE
family: Pulses, lines and noise
tags: [moving picture, handshake, sound not explained]
summary: "A video of 80 seconds with faint purple marks on black. Its sound consists of noise, a steady tone, a few short tones and a handshake at each end, distorted by overload. Some listeners hear a voice at 0:09; whether it is one is unknown."
date: 2016-03-26
group: second
state: open
shows: "Faint purple marks that brighten and fade"
channel: "[[second-channel|Second channel]]"
length: "1:20"
sources: [LONE]
evidence:
  - analysis/lone-page/CHECKS.txt | the marks for the tests on this page, set beforehand, and later additions
  - analysis/lone-page/measure.txt | the parts of the sound, their times and pitches, and the handshake rebuilt
  - analysis/lone-page/coordinator_check.txt | the overload checked with separate code
  - analysis/lone-page/repeats.txt | the search for stretches that return
  - analysis/lone-page/patches.txt | the passage that resembles a voice
  - analysis/lone-declip/CHECKS.txt | the attempt to undo the overload, and why the passage was not treated
  - analysis/lone-page/picture.txt | every change of the picture
  - analysis/lone-page/claims.tsv | every statement on this page, with its source and the check
  - analysis/second-pages/measure.txt | the file, its colors and its sound, measured
---
LONE is a single video of the second channel, posted on March 26, 2016. It shows a few faint purple marks on black. Its sound is harsh, stays almost equally loud until it stops five seconds before the picture, and consists of several layers that start and stop separately.

::video one-offs/lone | LONE, a video with a loud sound ([original link](https://youtu.be/k_HC_6gdnxk), [mirror](https://www.youtube.com/watch?v=z5tEB24D4Lc))

::image analysis/lone-page/map.png | The whole sound as a spectrogram in three rows of 26 seconds, with time from left to right, pitch from bottom to top, and louder parts brighter. The bright lines above 1,294 Hz in the pauses are overtones of the steady tone, at 3 and 5 times its pitch. The orange labels mark the events listed below

The words of certainty are [[how-this-project-works#degrees-of-certainty|defined here]].

| Result | Certainty |
| --- | --- |
| The [[handshake|handshake]] stands at the start and at the end, at its normal speed | Proven. Both copies score 0.89 against the handshake of ZUFCHO, and 60 unrelated sounds 0.32 at most |
| The steady tone was laid over the handshake, and the sum was then overloaded | Proven. With these two steps the score rises from 0.89 to 0.99, and with another tone or only one step to 0.91 at most |
| Apart from the handshake, no stretch of the noise or of the passage at 0:09 returns | No repeat was found. A copy as loud as the noise around it would have been. The short tones, which recur in pitch, were not compared |
| The passage at 0:09 to 0:11 is a voice | Possible. Listeners hear one, and no measurement confirms or excludes it |
| What the passage says | Unknown |
| What the marks in the picture represent, and the purpose of the video | Unknown |

## Contents by time

| Time | Sound |
| --- | --- |
| 0:00.03 to 0:01.01 | The handshake |
| 0:00 to 1:15.1 | A steady tone of 1,294.000 Hz. From 1:11.96 to 1:12.36 it drops to about 1,100 Hz |
| 0:01.0 to 1:14.0 | Noise, strongest between about 200 and 1,600 Hz |
| 0:09.12 to 0:11.18 | Short bursts, in three groups, of another sound, which some hear as a voice |
| 0:14.56 to 0:16.34 | The noise pauses, and the tone is almost alone |
| 0:25.51 to 0:26.89 | A short tone of about 2,000 Hz |
| 0:33.82 to 0:34.06 | The noise pauses |
| 0:34.99 to 0:36.30 | Short tones of about 2,000 and then 3,170 Hz. The noise pauses from 0:35.25 to 0:35.53 |
| 0:43.35 to 0:43.92 | The noise pauses |
| 0:49.62 to 0:50.85 | Short tones of about 2,000, 3,170, 5,070 and again 3,170 Hz |
| 1:14.07 to 1:15.05 | The handshake |
| 1:15.1 to 1:20.4 | Silence |

::sound analysis/lone-page/pause.mp3 | LONE from 0:13.5 to 0:17.5, with the first pause of the noise, made 12 decibels quieter by this project

::sound analysis/lone-page/tones.mp3 | The second and third groups of short tones, from 0:34.5 and from 0:49.1, made 12 decibels quieter by this project

::image analysis/lone-page/tones.png | Spectrograms of the same two groups. In the first, the short tone runs on while the noise pauses at 0:35.3. The steady tone runs through both

Between the two handshakes, the layers start and stop at different times[@1], which indicates that the parts were separate sounds, or separate sources in one recording. On the [day of posting](https://www.reddit.com/r/UnfavorableSemicircle/comments/4c22g1/) unfavorablist had already heard "six sounds at once" and noticed that the high tone is almost alone 15 seconds in. This project has not established where the noise and the tones come from. On the day of posting, Cyrus_Kriticos was reminded of an amateur radio channel with interference, an impression that has not been tested.

## The handshake and the overload

The handshake is the community's name for a buzz of one second that occurs in 14 videos and series, usually at the start or the end. Risto, on the community's Discord, described "a nice and clear handshake at 490 Hz, both at the beginning and end."

::image LONE_handshake.png | Spectrogram of the handshake in LONE from 1 to about 580 Hz. The bright bars are its tones, one of them near 490 Hz. Drawn by Risto

This project compares two sounds by their [[words#term-match-correlation-or-likeness|likeness]]. Both copies in LONE score 0.89[@1] against the handshake of [[zufcho|ZUFCHO]], posted 13 hours earlier. In [[handshake#where-it-is|two sets of 60 unrelated sounds]] the best score is 0.32, and in the same places the handshake played backward 0.24. Its speed is that of ZUFCHO's to within 0.002%, so the handshake was neither slowed nor raised in pitch, and it does not run backward.

The copies in [[cab|CAB]] and [[mul|MUL]] score 1.00. The lower score of LONE can be reproduced by the following steps:

1. The input is ZUFCHO's handshake, right channel, 2.81 to 3.79 seconds.
2. A tone of 1,294 Hz is added, with a wave half as tall as the largest value that the file format can hold (the limit).
3. The sum is made 3.8 times louder, and everything beyond the limit is cut off, which is called overload here.
4. The likeness to LONE's first second rises from 0.89 to 0.99[@1]. With the same settings, the second copy scores 0.99 as well.

::image analysis/lone-page/overload.png | A hundredth of a second of the handshake in three versions. The waves in LONE rise and fall more steeply than ZUFCHO's, and the two on the right are broader at the top. The version made by this project has the same shape

::sound analysis/lone-page/handshake-pair.mp3 | The handshake of LONE and, after half a second, that of ZUFCHO with tone and overload added by this project. Both are quieter than the video

A fit with adjustable settings can improve by chance. Three alternatives with the same freedom reached 0.91 at most ([figures](#rival-fits)). In [[test-log-sound#how-is-lones-sound-built|a second check]] the settings were found on the first half of the opening handshake only. They predict the second half and the closing handshake at 0.99, which a chance improvement would not do. The tone was therefore present under the handshake before the overload.

<details class="data" markdown="1"><summary>The three alternatives to tone and overload together <span id="rival-fits"></span></summary>

The overload alone reaches 0.90, the tone alone 0.91, and both steps with a tone of 1,194 Hz, in place of 1,294 Hz, 0.90.

</details>

Noise and tone were very likely overloaded together as well. In [[test-log-files#which-soundtracks-play-values-at-a-steady-rate|an earlier test]], a mixture of noise and tone made by this project kept a regular beat at twice the tone's pitch, as LONE does after the tone itself is removed, only when the mixture had been overloaded. The overload therefore came after the mixing, which explains why the sound is almost equally loud for 73 seconds, within 1.1 decibels, whether the noise plays or not. The file was also [[soundtracks#which-were-once-mp3s|stored as an MP3]] before it was uploaded.

## The passage that resembles a voice <span id="the-sound"></span>

On March 26, 2016, two and a half hours after LONE was posted, unfavorablist took the noise at 0:15 as a sample, removed it from the whole sound with the program Audacity, and found the result "much more like a voice, but with some sort of super-phasey effect on it" ([video](https://www.youtube.com/watch?v=zl5K7Xs9jtA)). On March 27 piecat wrote: "At 0:09 to 0:13 it sounds like talking." Risto noted "a fragment of what could be a voice, but that would require denoising." No listener quoted in the sources proposed words.

::image analysis/lone-page/patches.png | Spectrogram of LONE from 0:08.3 to 0:12.3. The brighter patches under the orange bars are louder than the noise around them, mainly between 1,800 and 3,000 Hz

::sound analysis/lone-page/patches-posted.mp3 | The same four seconds as posted, made 12 decibels quieter

::sound analysis/lone-page/patches-filtered.mp3 | The same four seconds with the steady tone subtracted and only 1,700 to 4,000 Hz kept. The copy sounds thin because everything lower is missing

::sound analysis/voice-hunt/clips/06-LONE-0m08-cleaned.mp3 | The same passage with the noise reduced twice by a program. This version is loud

In the filtered copy the bursts stand 4.1 decibels above their surroundings, against 0.1 decibels as posted. The copy with reduced noise reaches 19 decibels, but such programs can shape plain noise into sounds that resemble speech. The overload could not be undone: [[test-log-sound#can-the-overload-in-lone-be-undone-to-hear-the-passage-at-009|an estimate of the parts that were cut off]] did not improve recorded speech in similar noise.

The passage was tested in five ways.

- **Place.** Between 1,800 and 3,500 Hz, bursts occur at 9.12 to 9.46, 10.30 to 10.92 and 11.04 to 11.18 seconds, and otherwise, outside the listed events, only three single steps of 0.02 seconds are as loud. The steady tone weakens during them. This is expected if the bursts were mixed in before the overload, but an automatic volume control would have the same effect.
- **The usual voice.** None of the [[unknown-voice|36 characters]] of the short videos was found in LONE.
- **Words.** Two speech programs were given the passage in 30 versions each. One wrote down words in 4 of its versions and the other in none, so nothing was established.
- **Other videos.** Two pieces of the passage were [[test-log-sound#is-there-speech-that-everyone-missed|compared with 315 soundtracks]], and no other copy was found at normal speed. In May 2016 piecat thought that [[brine|BRINE]] 0 to 3, played together, sound similar to LONE. Of these four, only BRINE 0 was among the soundtracks compared.
- **Buzz.** The vocal cords open and close at a steady rate, so the loudness of a voice pulses 70 to 400 times a second. In 8 of 13 overlapping stretches of 0.2 seconds, the bursts pulse more regularly than any of 200 stretches of LONE's noise[@2]. However, more than half of the artificial bursts of noise passed as well, between 22 and 32 of 40 in different runs, so the result is no evidence of a voice.

## Repetition, speed and direction <span id="repeats"></span>

Pieces of 0.25 seconds were compared with the rest of the sound. The handshake's return is found, with a likeness of 0.53 to 0.62. All other pieces score 0.26 at most, and the pieces played backward 0.30[@3]. As a control, one second of LONE was laid over another place. It was found, with a likeness of 0.52 to 0.55, when it was as loud as the noise there. At half that height it scored 0.33, below the limit of 0.5 set beforehand. At 24 other speeds, from half to double, no piece scored above 0.17. The noise therefore shows no sign of being a short recording played in a loop, and there are no copies that could be averaged to make the passage clearer.

No part of the passage at 0:09 repeats another part. Whether its bursts come from one recording is not known.

The file has one channel, so there is no difference between left and right to examine. LONE was likely uploaded with one channel, because YouTube's copy of another video, the [[nameless|nameless one]] of January 2016, keeps two equal channels.

Of speed and direction, only the handshake's are known. The steady tone lies within 0.001 Hz of a whole number, as a tone made by a computer program at this speed would. A change to double or half speed would also leave a whole number, so this does not settle the speed. For the direction of the passage at 0:09, a test based on speech growing loud faster than it fades named the direction of artificial speech correctly in only 67% of cases, and was not used.

## The picture

The video has 2,412 frames of 16 × 16 pixels at 30 frames a second, 80.4 seconds. The frame is almost black, with about five faint purple marks that brighten and fade in fixed places. The purple tint does not belong to the marks. Both color values are equal in every pixel of every frame, 128 to 135 where 128 is gray, and slightly lower in the marks than in the black around them. [[test-log-single-videos#is-a-picture-or-text-drawn-under-black-or-over-white-in-any-video|The black ground itself]] is about 2 levels darker than players can show, and holds no drawing. Only 18 of the 256 pixels ever rise above 20 of 255 in brightness, and the brightest reaches 57.

::image analysis/second-pages/lone.png | Fourteen frames, 1.7 seconds apart, made four times brighter by this project

In YouTube's copy the picture does not change smoothly. Only 76 frames differ from the one before, and a picture is held for up to 3.8 seconds[@4]. Compression may have removed smaller changes. The changes do not follow the sound: 5 of 27 starts and ends of sounds lie within 0.15 seconds of a change, whereas 7 would be expected by chance.

A [[composites|composite]] shows nothing here, because the average color changes by less than 5 levels of 255 from one frame to the next. The same frame size occurs in [[wingset|WINGSET]] and [[retio|RETIO]], posted on the following days.

## Date

LONE was posted on March 26, 2016, at 17:20 UTC, about 13 hours after ZUFCHO. It is the second of [[zufcho#date|five single videos]] posted from March 26 to 29. The [[answers|2022 answers]] do not mention it. The Reddit thread is [♐LONE](https://www.reddit.com/r/UnfavorableSemicircle/comments/4c22g1/lone/).

<details class="data" markdown="1"><summary>How to repeat the measurements</summary>

The scripts are in `analysis/lone-page/` and require Python with numpy, scipy and matplotlib, ffmpeg, and for one control espeak-ng. They are run from the project folder. `FOLDER` is an empty folder for temporary files.

    python3 -B analysis/lone-page/measure.py
    python3 -B analysis/lone-page/repeats.py FOLDER
    python3 -B analysis/lone-page/patches.py
    python3 -B analysis/lone-page/picture.py FOLDER
    python3 -B analysis/lone-page/draw.py FOLDER

1. The input is YouTube's WebM file, `LONE-k_HC_6gdnxk.webm`, with Vorbis sound at 44,100 samples a second. Likeness is the normalized correlation of two waves at the best place, from 60 to 3,500 Hz for the handshake.
2. A pause is counted where 300 to 1,100 Hz falls below half its usual height, and a short tone where its height is above half its maximum. The noise makes the ends uncertain by a few hundredths of a second, and the pitches of the short tones by up to 20 Hz.
3. For repeats, the band is 200 to 4,000 Hz, the steady tone is cut out, and all pitches are made equally loud. Pieces that touch a short tone are left out, because a steady tone resembles itself.
4. The handshake alone does not fix how strong the overload was. If the tone, after the sum has been made louder, is 1.5 to 3.2 times as tall as the limit, the likeness is 0.988 to 0.990. An overload also adds overtones to a tone, at 3 and 5 times its pitch. In the pause at 0:14.6 they lie 12.1 and 22.9 decibels below it, which fits 2.27 times the limit. The setting found first, 1.9 times, had missed the higher overtone by 8 decibels, so this value was chosen afterward.
5. The phase of the steady tone, its position within a vibration, stays constant from the first second to 1:11.9. It is therefore likely one unbroken tone, although a tone restarted exactly in step would look the same. After the drop it continues with another phase.

The expected output is in the `.txt` file of the same name.

</details>

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **The voice.** Earlier statement: Risto heard what "could be a voice" in unfavorablist's version. Corrected: Risto wrote that the fragment would need its noise removed. unfavorablist reported a voice on the day of posting, and piecat on the next day.
- **The clearest handshake.** Earlier statement: ZUFCHO has the clearest copy. Corrected: ZUFCHO's is the copy used as reference, and no measurement shows that it is clearer than those in CAB and MUL.
- **The steady tone.** Earlier statement: one steady tone lies under the noise. Corrected: it also lies under both handshakes, and it drops in pitch for 0.4 seconds at 1:12.

</details>
