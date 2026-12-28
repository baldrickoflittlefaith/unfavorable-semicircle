---
title: LIMIT
tags: [sound not explained, still picture]
family: Pulses, lines and noise
summary: "A video of one hour whose picture lasts 3.3 seconds. The sound is mostly silence, interrupted by 27 sounds. The first six return at the end with the same notes and the same gaps, but with a different wave. Neither the picture nor the sounds have been identified."
date: 2016-03-29
group: second
state: open
picture: "one still picture, almost blank"
shows: "An almost blank picture, and 27 squealing sounds within an hour of silence"
channel: "[[second-channel|Second channel]]"
length: "59:44"
sources: [LIMIT]
evidence:
  - analysis/limit-page/CHECKS.txt | the marks for the tests on this page, set beforehand, and later additions
  - analysis/limit-page/measure.txt | the three copies, the picture, the sounds, the return and NODE's squeal, measured again; measure.py made it
  - analysis/limit-page/returns.txt | the sounds counted channel by channel, and every pair compared; returns.py made it
  - analysis/limit-page/course.txt | sound 12 against the left side of sound 16; course.py made it
  - analysis/limit-page/pairs.txt | the search for traces of a low sample rate, with its control; pairs.py made it
  - analysis/limit-page/pairs2.txt | the seven best rates of each sound; pairs2.py made it
  - analysis/limit-page/draw.py | the pictures and clips
  - analysis/limit-page/claims.tsv | every main statement on this page, with its source and the check
  - analysis/flash-timing/limit.txt | the first list of 24 sounds
  - analysis/flash-timing/limit-repeat.txt | the match of the first six with the last six
  - analysis/flash-timing/lead_check.txt | the same with a separate program
  - analysis/limit-copies/changes.txt | what was tried to turn the first set into the second
  - analysis/limit-copies/addition.txt | the slightly better match every 2,048 samples
  - analysis/mp3-survey/again.txt | the MP3 scores of both copies
  - analysis/least-known/measure.txt | the picture and the levels, first measured
  - analysis/node-page/extra.txt | the squeal of NODE, looked for in LIMIT
---
LIMIT is a video of one hour, posted on March 29, 2016, on the [[second-channel|second channel]]. The picture lasts 3.3 seconds, and the rest is sound, most of it silence. The subject of the picture, the source of the sounds and the reason why the video does not play normally are unknown.

::video one-offs/limit | [Original link](https://youtu.be/lWOQ1qEzM0c). The first sound begins at 12:54

::sound analysis/limit-page/pair.mp3 | Sound 5, from 17:53, and then its return, sound 23, from 56:30

## What is known

The words of certainty are [[how-this-project-works#degrees-of-certainty|defined here]].

| Result | Certainty |
| --- | --- |
| The best copy has 100 identical frames of 32 × 32 pixels, 30 a second | Proven. No value of any pixel changes in the WebM copy |
| The sound track holds 27 sounds, 8 minutes 12 seconds in all; 86% of it is digital silence | Proven. Counted in each channel, joining what is less than two seconds apart |
| Sounds 1 to 6 come back 2,317.2 seconds later, in the same order and with the same gaps | Proven. The six distances agree within 0.005 seconds, and the spectrograms at 0.86 to 0.94. By a second measure two of the six pairs reach 0.83, under its criterion of 0.85 |
| The second set is not a copy of the first: the wave differs | Proven. After subtraction 99.5% or more of the energy is left |
| The second set was made by running an effect a second time | Possible |
| Sound 12 also comes back, changed, 8 minutes 6 seconds later on the left side only | Likely |
| The last of the three sounds on the right of sound 16 [[test-log-soundtracks#does-a-passage-of-limits-sound-16-return-and-can-paulstretch-be-told-apart|repeats the one before it]], 35.63 seconds later, with another wave. First published by mnat | Likely |
| The sound was once an MP3 | Proven. The traces score 61.1, and sounds that were never MP3s 6 at most |
| The sounds were once stored at a low sample rate, as [[wingset#tone|WINGSET's tone]] was | [Not found](#low-rate) for rates near 2,400 a second. Not decided for higher rates, nor for sounds 13 to 18 |
| Subject and source of the picture, source of the sounds, meaning | Unknown |

## The picture <span id="picture"></span>

::image analysis/least-known/limit.png | Left: the frame, enlarged 15 times. Right: the part in the orange outline, brightened by this project so that the strongest value is full

Forty-one pixels are brighter than 40 of 255 in one of their colors. They lie in an area of 12 × 12 near the middle of a black frame, and blue is the strongest color in all. Three are paler single points. So few pixels do not identify a subject.

On the day of posting a user whose account has since been deleted wrote that the picture "seems to darken every second or so." In the WebM copy no value of any pixel changes. In the MP4 copy 43 of the 99 steps change something: three in the first half second, one at 2.0 seconds, and all later ones by at most 2 levels[@1]. At 2.0 seconds the average brightness falls from 2.6 to 2.4 of 255, which may be the darkening reported. The MP4 stores a whole picture anew there, so compression is very likely the cause. The changes do not come every few frames, as those of [[hull#the-frames-as-a-solid|HULL]] do. A change removed by YouTube's compression in both copies cannot be excluded.

## Playback and copies <span id="playback"></span>

On March 29, 2016, Alan229 saw three lengths: 59:45, 16:40, and a playback of three seconds. The three copies held here have the same lengths, all with 100 frames.

| Copy | Length of the sound | Contents |
| --- | --- | --- |
| WebM | 59:44 | All sounds. The copy used here |
| MP4 | 16:40 (1,000.0 seconds) | Sounds 1 to 3 only |
| MP4 from the [[archives|2023 archive]] | 3.3 seconds | Silence. The picture is that of the other MP4 |

When sounds 1 to 3 of the MP4 are subtracted from those of the WebM, only 1.2 to 2.4% of the energy is left. Measurements of these three therefore do not depend on the copy. The others are only in the WebM.

Whether the fault was made on purpose is unknown. [[love]] and [[lanyard]] also run out of picture early.

## The sounds <span id="sounds"></span>

On the day of posting unfavorablist [found the first sounds](https://www.reddit.com/r/UnfavorableSemicircle/comments/4chcot/), from the 13th to the 15th minute, in a copy that ended at 16 minutes. On April 2 joeybug69 played all 59:44 on a phone and reported more bursts throughout. On April 24 Fiddlerblue [published a repaired copy](https://www.reddit.com/r/UnfavorableSemicircle/comments/4g6yks/there_was_a_lot_more_in_limit/) and counted 14 bursts and two other sounds.

This project counts 27, each channel by itself, joining what is less than two seconds apart[@2]. Counted together the channels give 24, and those numbers are kept here, so that number 16 stands for four sounds: three on the right, and one on the left that runs across their gaps.

::image analysis/limit-page/map-1.png | Sounds 1 to 15, without the silence between them. Brighter means louder; 12 is drawn 10 decibels fainter. Orange: sounds that come twice, 12 in a changed form
::image analysis/limit-page/map-2.png | Sounds 16 to 24, drawn in the same way

| Sounds | Channel | Length of each | Contents |
| --- | --- | --- | --- |
| 1 to 6, again 19 to 24 | Left | 15 to 18 s | Noise with tones, many of which slide |
| 7 to 11 | Left | 5 to 15 s | Noise with level bands, cut by short gaps |
| 12, from 36:21 | Both alike | 60 s | A steady tone of 100 Hz and five bursts of noise, strongest from 200 to 600 Hz |
| 13 to 15 | Right | 4 to 30 s | A tone with its multiples, broken by gaps. In 13 it is at 384 Hz |
| 16, right side, from 44:17 | Right | 19 to 33 s | Three sounds with a tone of 388 Hz and at least seven multiples |
| 16, left side, from 44:27 | Left | 60 s | A tone of 94 to 95 Hz with multiples, and five bursts of noise |
| 17, 18 | Right | 66 and 9 s | The tone near 388 Hz again. It bends in places, and in 18 it falls |

Sound 12 is by far the loudest. Each other sound is at least 11.6 decibels weaker in one channel.

::sound analysis/limit-page/sixteen-right.mp3 | The right side of sound 16, from 44:50 to 45:02

The sound was once [[soundtracks#which-were-once-mp3s|stored as an MP3]]. The traces score 61.1 in the WebM, where sounds that were never MP3s reach at most 6, and 118.4 in the MP4, where they reach at most 10.3[@3].

### Listeners' impressions <span id="impressions"></span>

On March 29, 2016, joeybug69 [compared the noises](https://www.reddit.com/r/UnfavorableSemicircle/comments/4chcot/) with a subway train braking, and Alan229 with metal scraped in a tunnel. On April 24 Fiddlerblue heard a flanger, an effect that adds a slightly delayed copy of a sound to itself, and also a stretching in time. phobius noted that flanging can arise by accident. ShadowMorphyn thought of speech played too fast and [lowered the pitch](https://www.reddit.com/r/UnfavorableSemicircle/comments/4ggyqp/spectrographs_and_extended_limit_audio_wip/). ShadowMorphyn, joeybug69, unfavorablist and tomasfra then heard something close to speech, without agreeing on words. The [[wingset#searches|search for speech]], at nine speeds, found none.

## Return of the first six sounds

Sounds 1 to 6 run from 12:54 to 21:07, and return from 51:32.

::image analysis/limit-page/return.png | Both sets at their true distances. The sound viewer [plays them side by side](/wiki/sound-viewer#one-offs/limit&t=770&s=500&f=0-8000|one-offs/limit&t=3088&s=500&f=0-8000|together)

The timing is the same in both sets. Each sound of the second set follows its partner by 2,317.214 to 2,317.219 seconds (38 minutes 37.2 seconds)[@1], so the gaps agree within 5 thousandths of a second. A separate program finds the same distance for all six[@4].

The notes and the loudness are the same as well. The spectrograms of the pairs score 0.86 to 0.94, where 1 is identical. The middle score of all 276 pairs of the 24 sounds is 0.44, and no other pair exceeds 0.79. The loudness agrees within 0.12 decibels.

The wave is different. If the first is subtracted from the second after the best alignment, 99.5% or more of the energy is left.

::image analysis/limit-page/pair.png | Sound 5 and its return. The spectrograms have the same lines and gaps. The waves, taken at the same moment, differ

| Explanation | Test | Result |
| --- | --- | --- |
| Compression by YouTube | The WebM against the MP4, sounds 1 to 3, from 40 to 4,000 Hz | Leaves 1.0 to 1.5%, not 99.5%. Excluded |
| A change of speed, tone or volume, or a short echo | One change fitted on three of the pairs and tried on the other three | Explains 0.4% at most. Excluded as a single change, within the ranges tried |
| An effect that adds some chance on each run | Ordinary sounds [[test-log-soundtracks#how-were-neo-form-harvest-limit-and-clean-stretched|put twice through Paulstretch]], a program that slows sound in blocks and scrambles each block at random | The copies differ in much the same way, and both agree slightly better every 2,048 samples. Two of five measures do not fit, also [[test-log-soundtracks#do-two-paulstretch-runs-on-limits-own-sounds-give-its-returns|with LIMIT's own sounds as material]], where only processes with a step of 2,048 samples give this beat. Possible, not proven |

The second set was therefore likely made again and not copied. The test log lists [[test-log-soundtracks#what-was-done-to-limits-second-copies|the criteria that were not met]].

## Return of sound 12 <span id="sound-12"></span>

The left side of sound 16 lasts 60.1 seconds, and sound 12 lasts 60.0. Both have a low tone from beginning to end and five bursts of noise at the same places:

::image analysis/limit-page/twelve.png | Sound 12 and the left side of sound 16. The orange marks stand at the same five moments in both. [In the sound viewer](/wiki/sound-viewer#one-offs/limit&t=2181&s=61&ch=l&f=0-2000|one-offs/limit&t=2667&s=61&ch=l&f=0-2000|together)
::sound analysis/limit-page/twelve.mp3 | Sound 12, from 36:48 to 36:55, at 0.22 of its volume
::sound analysis/limit-page/sixteen-left.mp3 | The same burst on the left side of sound 16, from 44:53 to 45:02

In favor of one source, the middles of the five bursts agree within 0.2 seconds, and in the second burst both begin high and then drop[@5].

The two also differ. The low tone is at 99.9 Hz in sound 12 and at 94 to 95 Hz in the other. There it has strong odd multiples, and the quiet parts are nearly as loud as the bursts: 1 decibel apart, against 29 in sound 12. The bursts begin and end up to 1.7 seconds further out, and the waves do not agree.
The [[words#term-match-correlation-or-likeness|likeness]] was first seen in a picture. The rule then set for the edges of the bursts was not met, and the middles were compared afterward. As whole spectrograms the two score 0.69, less than the six known pairs (0.83 or more by the same method). A common source is therefore likely, not proven.

## Traces of a low sample rate <span id="low-rate"></span>

WINGSET's tone has faint copies on both sides of the multiples of 2,400 Hz, a sign that it was very likely once stored with 2,400 values a second. In LIMIT copies of the low pitches were looked for around every rate from 1,700 to 16,000 a second. A perfect copy would score 1.

In sounds 1 to 12 and 19 to 24 none were found[@6]. The best rates differ, and the scores are 0.01 to 0.04, with two exceptions. Sounds 7 and 8 reach 0.19 and 0.10, and in 7 the best rates lie about 600 Hz apart, as overtones do. As a control, this project added copies to eight sounds and compressed them again. With 2,400 a second, six were recognized, at 0.14 to 0.62. With 5,000 and 8,000 a second only two of eight passed the test, where six were required, so such rates are not excluded.

For sounds 13 to 18 the test gives no answer. Here the best rates are neighboring multiples of the sounds' own tone, because a row of overtones looks alike around each of its lines, and a stored rate would be hidden.

Copies that had been filtered out would also be missed.

<details class="data" markdown="1"><summary>The rule set beforehand, which overtones met as well</summary>

A rate counted as found if it was the best, and better than chance, in at least three sounds. Sounds 13, 14, 16 and 17 meet this at about 1,950, five times their own tone. Sounds 2 and 6 and their returns meet it at 1,712, with 0.03 to 0.04. The rule therefore does not separate a stored rate from overtones, and the comparison with the planted copies was used in its place.

</details>

## Other tests <span id="tests"></span>

[[node#the-sound|NODE's squeal]] is similar to the sounds of LIMIT according to the community's page on NODE. It was not found in any of them: the best likeness is 0.05, no more than backward. Planted by this project in each sound, it gives 0.70 or more. A squeal at another speed or with a changed wave, such as LIMIT's own second set, would be missed. NODE is on the [[third-channel|third channel]], likely another maker's.

<details class="data" markdown="1"><summary>Five further tests, two of which left out most or all of the sounds</summary>

| Test | Result | What it could not see |
| --- | --- | --- |
| [[test-log-soundtracks#what-lies-under-jalvinsachs-grinding-noise|JALVINSACH's two sounds]] | Not found. LIMIT gave the highest score by loudness (0.14), but backward sounds reach nearly as much (0.12) | |
| [[test-log-soundtracks#do-other-soundtracks-hide-something-under-the-hiss-as-brine-does|One channel taken from the other]] | Nothing hidden. The channels hold separate sounds, except during sound 12 | A sound in one channel only |
| [[test-log-soundtracks#which-soundtracks-play-a-passage-again-and-is-fonds-passage-in-any-of-them|A passage played again]] | None, although the first six sounds do return | Any repeat with a changed wave |
| [[test-log-files#which-other-soundtracks-are-files-opened-in-a-telephone-format|Files in a telephone format]] | None | It used the MP4, so sounds 4 to 24 were not tested |
| [[test-log-files#which-other-soundtracks-hide-files-read-as-locus-is-read|Files read as LOCUS is read]] | Not tested: LIMIT was left out as "silent or short" | Everything |

</details>

[[wingset#searches|Fifteen wide searches]] recognized nothing in LIMIT. Many of them sample long soundtracks, so LIMIT's few sounds are less well covered. [[wingset#comparison|A table]] sets it beside four other videos of unknown source.

## Open questions <span id="what-is-unknown"></span><span id="what-would-settle-it"></span>

- The subject of the picture is unknown.
- The source of the sounds is unknown. If they were slowed, sounds 1 to 6 played faster may be recognizable, but by how much is unknown.
- The process behind the second set is unknown. The same sound could be put twice through other programs with some chance in them, and one that meets all five measures would be very likely.
- It is unknown how sound 12 and the left side of 16 became one from the other.
- The two [tests for files](#tests) that left out most of the sounds could be repeated on the sounds of the WebM without the silence.

## Date and versions by others

LIMIT was posted on March 29, 2016, the last of [[zufcho#date|five single videos posted from March 26 to 29]]. A link on Reddit dates from 20:29 UTC. The [[answers|2022 answers]] do not mention it.

By others: [extracted](https://www.youtube.com/watch?v=xK1ykxOfP00) by unfavorablist, [repaired](https://www.youtube.com/watch?v=vhUJlyOLkqo) and [cut to the sounds](https://www.youtube.com/watch?v=Sp_-EsuBbVE) by Fiddlerblue, [pitch-shifted by ShadowMorphyn](https://soundcloud.com/shadowmorphyn/limit-pitch-shift/s-eKOFF?in=shadowmorphyn/sets/limit/s-T7OJJ), [de-noised](https://www.dropbox.com/s/qcyyqa4ofdokj4e/LIMIT%20filtered.wav?dl=0) by Fiddlerblue.

<details class="data" markdown="1"><summary>Repeating the measurements, and corrections to this page</summary>

The scripts require Python with numpy, scipy, matplotlib and Pillow, and ffmpeg. They run from the project folder. `MP4` is the file `♐LIMIT.mp4` from the [[downloading|archive of 2023]], and `WORK` an empty folder. The first must run before the others. The expected output is in the `.txt` file of the same name.

    python3 -B analysis/limit-page/measure.py MP4 WORK
    python3 -B analysis/limit-page/returns.py WORK
    python3 -B analysis/limit-page/course.py WORK
    python3 -B analysis/limit-page/pairs.py WORK
    python3 -B analysis/limit-page/pairs2.py WORK
    python3 -B analysis/limit-page/draw.py WORK

Corrections:
- **Number of sounds.** The page gave 24. There are 27, counted channel by channel. One of 60 seconds on the left lay behind number 16.
- **Loudness of sound 12.** The page called it at least 17 decibels louder than any other. In its own channel it is 11.6 decibels louder. The first figure averaged both channels, one of which is silent in the others.
- **The tone near 388 Hz.** The page placed it in sounds 16, 17 and 18. It is present from sound 13 on.
- **The picture.** The page said that all frames are identical. This holds for the WebM, whereas the MP4 has small changes.
- **The whole hour.** The page said that Fiddlerblue was the first to get it to play. joeybug69 had played it on April 2, 2016, three weeks before.

</details>
