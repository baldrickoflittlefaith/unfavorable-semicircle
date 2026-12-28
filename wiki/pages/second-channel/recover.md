---
title: RECOVER
tags: [moving picture, sound not explained]
family: Pulses, lines and noise
summary: "A video of just under seven seconds with trembling stripes, posted after a silence of ten weeks. Six of its eight changes of picture are 20 frames apart, and one of the pictures, a flickering spot, returns in the video CRIMP. The two tones of the sound are very likely one wave at two speeds. What the stripes and the sound are is unknown."
date: 2016-09-23
group: second
state: partly solved
shows: "Striped pictures, most of them 20 frames long"
channel: "[[second-channel|Second channel]]"
length: "0:06"
sources: [RECOVER, CRIMP]
evidence:
  - analysis/recover-page/CHECKS.txt | the marks for the tests on this page, each written before its run, and the outcomes
  - analysis/recover-page/measure.txt | both copies, the parts, the turn, the sound; measure.py made it
  - analysis/recover-page/more.txt | the cuts counted a second way, and the starts of the tones; more.py made it
  - analysis/recover-page/tones.txt | the turns of the two tones; tones.py made it
  - analysis/recover-page/same_wave.txt | the two tones against each other and against the left channel; same_wave.py made it
  - analysis/recover-page/steps.txt | the second comparison of the tones, and a first search for steps; steps.py made it
  - analysis/recover-page/levels.txt | the whole steps of the left channel; levels.py made it
  - analysis/recover-page/copies.txt | the two copies frame by frame; copies.py made it
  - analysis/recover-wave/CHECKS.txt | the exact wave and the search for it in all soundtracks, with every mark and outcome
  - analysis/recover-page/draw.py | the drawings and the clip
  - analysis/recover-page/claims.tsv | every main statement on this page, with its source and the check
  - analysis/crimp-page/spot.txt | the flicker of RECOVER and that of CRIMP
  - analysis/second-pages/moments.txt | the first measurement of when picture and sound change
---
RECOVER is a video of 6.93 seconds, posted on September 23, 2016, on the [[second-channel|second channel]]. White stripes on black tremble and change, and the last picture is blue. Two tones sound on the right, and a slow, clicking sound repeats on the left. The subject of the stripes, the source of the sound and the meaning of either are unknown.

::video one-offs/recover | RECOVER ([original link](https://youtu.be/On5s_K6u104), [mirror](https://youtu.be/bA3et1jJVuM))

::image analysis/recover-page/parts.png | One frame of each part of the video except the last, which is blue and still. The numbers are the frames of the part, counted from 0

## What is known

The words of certainty are [[how-this-project-works#degrees-of-certainty|defined here]]. Frames are counted from 0, and 30 pass in a second.

| Result | Certainty |
| --- | --- |
| The picture is replaced at frames 40, 60, 80, 100, 120 and 140, and also at 17 and 154 | Proven. At these eight places the [[words#term-match-correlation-or-likeness|likeness]] of neighboring frames falls below 0.6 |
| The still stripes at the start are the first sloping ones, turned by 45 degrees | Proven. They agree at 0.980 at the same size and without a shift. The best of the other parts reaches 0.82 |
| The sloping stripes are pieces of one picture | Not supported |
| Frames 120 to 138 show [the flicker](#the-flicker-shared-with-crimp) with which [[crimp|CRIMP]] begins | Proven. They agree with CRIMP's at 0.905, and at any other place at 0.314 at most |
| Each tone is one short piece of sound, repeated without a gap | Proven. Moved by one repeat, the wave agrees with itself at 0.9997 and 0.9999 |
| Both tones are the same piece at two speeds | Very likely |
| The left channel is one sound of 1.729 seconds, played four times | Proven. Neighboring rounds agree at 0.9999 |
| Its first slope rises in equal steps | Very likely. None of 3,000 sets of random heights lies as near to whole steps, but the test was written after the steps had been seen in a drawing |
| Each tone begins together with a round of the left channel | Proven. Both begin within 2.5 milliseconds of a round. A random time would do so for the second tone in 0.2% of cases |
| The changes of the picture near the tones were intended | [Unknown](#picture-and-sound) |
| Subject of the stripes, source of the sound, meaning | Unknown |

## The picture

The video has 208 frames of 52 × 52 pixels. It is the only video of the second channel with a frame of that size; most have 50 × 50.

### A new picture every 20 frames <span id="parts"></span>

::image analysis/recover-page/cuts.png | The changes of the picture and the course of the sound, with upright lines 20 frames apart. The upper graph shows how much each frame differs from the one before, where 0 is no change and 1 no likeness. The lower graph shows the right channel in orange, and the left in blue and enlarged five times

This project compared each frame with the one before. At eight places the likeness, a correlation that is 1 for identical pictures, falls below 0.6. Six of them, from frame 40 to frame 140, are proven to stand exactly 20 frames, or two thirds of a second, apart. The other two are at frames 17 and 154[@1]. The equal distance is very likely a rule and not chance, because none of 100,000 random orders of the same frames did as well in [[test-log-single-videos#how-are-recovers-picture-and-sound-built|a test written before it was run]], after a first one had failed.

| Frames | Contents |
| --- | --- |
| 0 to 16 | Level stripes, still |
| 17 to 19, 20 to 39 | Sloping stripes that tremble. The two parts are alike, and the change at frame 20 is weak (likeness 0.76) |
| 40 to 59, 60 to 79, 80 to 99 | Three other sets of sloping stripes |
| 100 to 119 | One line |
| 120 to 139 | A small flickering spot |
| 140 to 153 | Sloping stripes |
| 154 to 207 | A blue and cyan picture, still |

When six changes were placed at random among the same frames 100,000 times, they never all stood at multiples of one distance of 15 frames or more. Video compression stores whole pictures at intervals, which can cause a jump. The WebM copy held here stores them at frames 0, 120 and 140 only, so they cannot explain the other six changes. An MP4 copy stores them at other places as well, and the eight changes are the same in both.

The trembling moves the edges of the stripes and opens small gaps in them. No common order was found in it: the parts do not tremble in the same rhythm, and within a part the changes keep no fixed distance.

### The first stripes, turned <span id="the-turn"></span>

::image analysis/recover-page/turn.png | Comparison of the still picture at the start with two later parts. The upper row shows the still picture, and the same turned by 45 degrees by this project. The lower row shows the middle picture of each of the two parts. The narrow dark lines match in frames 17 to 19, and not in frames 140 to 153

At frame 17 the level stripes become sloping ones, and the two pictures have the same stripes. To show this, the still picture was reduced to one row of 52 values, from top to bottom, and laid across the slope of each later part. Every size from 0.6 to 1.6 was tried, in both directions. Frames 17 to 19 fit best, at 0.980, at a size of exactly 1.00 and without any shift[@2]. Frames 20 to 39, which look nearly the same, reach 0.81. The best of the others is 0.82, but only if the stripes are reduced to 0.6 of their size.

The match was noticed before it was measured. The stripes reach the rim of the frame in both positions, whereas a picture of 52 × 52 pixels turned by 45 degrees would leave the corners empty. The turned picture was therefore not made from the frame alone, and the stripes were either longer than the frame or drawn anew.

### The stripes as pieces of one picture <span id="whether-the-stripes-form-one-picture"></span><span id="one-picture"></span>

The community's page shows selected frames, turned and set side by side, to illustrate "how the lines are continuous with each other." The maker of the drawing is not recorded. Salo had proposed this on September 30, 2016: they saw "[different still images that could piece together](https://discord.com/channels/193619269794267137/193619269794267137/231255772942565393)," counted nine, and [turned them by 45 degrees](https://discord.com/channels/193619269794267137/193619269794267137/231256241257709569) so that the lines lie level.

::image Recover-still-frames-horizontal.png | Selected frames, turned and placed in a row, from the community wiki. They are not in the order of the video

If all were pieces of one striped picture, light and dark would lie at the same places across the slope in every part. In a test the parts were compared in place, and then with some of them turned end for end. Turning keeps the width and the middle of the stripes and destroys only their order. Of the 64 possible combinations eight fit better than the true one[@2], so the test does not support one picture. The drawing shows that the parts have a similar width and the same middle. A picture that itself changes along its length was not tested.

<details class="data" markdown="1"><summary>How the two copies differ, and further views <span id="fold-the-two-copies-the-3d-view-and-the-colour-of-the-last-pictur"></span></summary>

The player uses the WebM copy of 2019. The [[downloading|2023 archive]] has an MP4 copy, whose file states that it was made on September 23, 2016, at 21:31 UTC, eleven minutes before the first post about the video. Both have 208 frames, and differ by 3.9 of 255 levels on average. Unlike the two copies of [[lanyard#copies|LANYARD]], they show the same pictures at the same frames. No statement on this page depends on the choice.

RECOVER is not one pixel per frame, so it has no [[true-sizes|true size]]. The average colors of its frames form little more than a line in 3D, because nearly all of them are gray:

::cloud one-offs/recover

The blue picture has stripes at places of its own. Its blue part is most like frames 17 to 19 (0.82) and 20 to 39 (0.68). No criterion was set for this comparison, and it proves no relation.

</details>

## The flicker shared with CRIMP

N25_CT13 noticed that RECOVER and [[crimp|CRIMP]], posted two months later, have "the same flickering thing," with a match of the pixels. The remark is quoted without a date on the community's page. The comparison of all frames confirms it:

::image analysis/crimp-page/flicker.png | Six of the frames in CRIMP (top) and in RECOVER (bottom), enlarged. This drawing counts the frames of each video from 1. The outermost pixels of RECOVER are left out

CRIMP begins with 19 frames of a small spot that changes in size and brightness. Its first 20 frames were laid over every run of 20 frames of RECOVER, without RECOVER's outermost pixels. From frame 120, at 4.00 seconds, the likeness is 0.905[@3], and 0.926 in the archive's copies. At every other frame it is at most 0.314. The brightness follows the same order, at 0.944; the same frames in 10,000 random orders reach 0.769 at most.

The spot fills exactly one of RECOVER's parts of 20 frames. CRIMP shows 19 of these frames and is black at the twentieth, where RECOVER still has the spot. A similar effect made separately would hardly repeat the order of bright and dim frames. The spot therefore very likely has one source in both videos: the same piece of film, or the same program run twice. [[crimp#a-pair-with-recover|CRIMP's page]] compares the names.

The sound under the spot is shared too. From 0.10 to 0.63 seconds of CRIMP the left channel [[test-log-pictures#is-the-flicker-of-crimp-and-recover-in-any-other-video|has the same steps in both videos]], with a likeness of 0.915. This favors a piece of one finished film without proving it.

::image CRIMP-sync.png | N25_CT13's comparison of RECOVER (left) and CRIMP (right)

## The sound

The two channels are almost unrelated: their likeness is 0.11. Neither [[soundtracks#unidentified-sounds|has been identified]]. [The whole sound can be seen in the sound viewer](/wiki/sound-viewer#one-offs/recover&t=0&s=6.9&f=0-5000).

### The two tones on the right <span id="tones"></span>

::sound analysis/recover-page/tones.mp3 | The first tone, then the second, and after a pause the first again, then the second slowed by this project to the length of the first. The volumes were made alike

| | First tone | Second tone |
| --- | --- | --- |
| Sounds from | 0.010 to 0.524 seconds | 5.200 to 5.815 seconds |
| Repeats after | 110 samples (400.9 times a second) | 54 samples (816.7 times a second) |
| Strongest pitch | 1,202.7 Hz | 2,450.0 Hz |
| Average height, of 1 | 0.00 | 0.63 |

The first tone is not a repeated text of 3 to 60 evenly held characters: [[test-log-sound#do-other-soundtracks-hold-held-letters-or-short-looped-words|its overtones fit no such number of steps]], and they reach too high for a smooth wave of so few values. The second tone was not read as text either.

A sample is one of the 44,100 heights that make up a second of the sound. An average height of 0 is usual; the second tone is [[dc-offset|off-center]]. The community's page calls the tones "pure", but each is a jagged wave, repeated 206 times in the first tone and about 502 times in the second. Moved by one repeat, the wave agrees with itself at 0.9997 and 0.9999[@4]. The strongest pitch is in both cases the third overtone, which is three times the rate of the repeat.

::image analysis/recover-page/one-turn.png | One repeat of each tone, with the same order of slopes, drops and peaks in both

The two tones are very likely one wave at two speeds. Brought to the same length, the two waves agree at 0.924[@5]. The criterion set beforehand, 0.95, was not met. The compression removes the highest overtones of the second tone, and with only the first 18 overtones of both the likeness is 0.953. The rest of the difference was in the upload, since each tone is the same in both copies. Waves with the strengths of the second tone's overtones and random shapes reach at most 0.941 in 20,000 tries, and the second tone reversed 0.49. The identity is therefore not proven. In [[test-log-soundtracks#is-recovers-short-wave-in-any-other-soundtrack|a search of 581 soundtracks]] no other tone came as near to the first as the second does: 0.902, where the best of the others has 0.875[@6]. An instrument that plays two notes would give such a pair, and so would a short piece of any recording played at two speeds.

The repeat is a whole number of samples in both tones, which suggests that they were made by a program which repeats a short piece at 44,100 samples a second, or at a whole fraction of that rate. The two copies differ by 2 to 5 of 256 steps in the heights of the wave, so that a text or a computer file could not be read from it, even if the wave were made from one.

The wave consists of sudden jumps joined by one constant slope. Twelve jumps explain 99% of its power, which excludes a sine, a saw, a pulse and the common waves of sound chips, but does not name a source. A list of 110 numbers with few jumps would look like this. Waves with jumps at other places fit nearly as well.

::image analysis/recover-wave/wave.png | Comparison of the two tones with each other and with other soundtracks. The upper graph shows one repeat of the first tone (orange) and of the second (blue), brought to one length. The lower graph shows the best agreement in each of the other soundtracks, in gray, and that of RECOVER's own tones. The dashed line is the bound for a candidate

### The steps on the left <span id="steps"></span>

::image analysis/recover-page/stairs.png | One round of the left channel, and its first 0.4 seconds enlarged. Each flat piece lies on a whole step. The tenth step is absent

One sound of 1.7294 seconds is played four times. Two neighboring rounds agree at 0.9999, and the file ends 0.015 seconds after the fourth. The community's page counts three and two thirds rounds, and compares the sound to a needle in the closed groove of a record. Since a record at 33⅓ turns a minute needs 1.80 seconds for a turn and one at 45 needs 1.33, the round fits neither unless the speed was altered.

Most of the sound is a curve too slow to be heard, and the clicks are its sudden drops. The curve rises in steps. The 25 flat pieces of the first slope lie at 4, 5, 6, 7, 8, 9, 11, 12 and so on to 29 times a height of 0.00215, where 1 is full scale. Of 3,000 sets of random heights none lay as near to whole steps[@7]. The second slope appears to continue on the same scale from −45 to −36, but by itself it has too few steps to prove it.

Two explanations predict equal steps, and the test does not separate them:

- The first is a smooth curve stored coarsely. The step is 0.28 of the smallest step of an 8-bit sound, so the volume must have been lowered afterward. This does not explain why step 10 is absent.
- The second is a list of rising whole numbers, held for unequal times from 18 to 80 milliseconds. No clock between 0.4 and 60 milliseconds was found in them.

The left round is not the wave of the tones played more slowly. Their likeness is 0.49, which random shapes also reach.

## Picture and sound <span id="picture-and-sound"></span>

The tones and the left channel start together. The left round begins with a jump. The first tone begins 2.5 milliseconds before the jump of the first round, and the second tone 2.0 milliseconds before that of the fourth[@1]. In the archive's copy the distances are 1.9 and 0.3 milliseconds. A second tone at a random time would come so near to a round in 0.2% of cases, which means that the two channels were put together as one soundtrack.

The picture also changes near the tones. The first tone ends at 0.524 seconds, and the level stripes turn at 0.567. The blue picture appears at 5.133 seconds, and the second tone begins at 5.200. Several facts weaken this as evidence for a link:

- The picture has eight sudden changes. Any moment of the video is within 0.1 seconds of one of them in 23% of cases.
- The second tone also starts with a round of the left channel, so its time may have been set by the sound alone.
In favor of a link, the changes at frames 17 and 154 are the only two that do not follow the distance of 20 frames. Because this was noticed after the times were known, no chance can be stated. The picture is still during both tones and trembles only while the right channel is silent, although it also remains still for 1.1 seconds after the second tone.

## Other tests of RECOVER <span id="tests"></span>

| Test | Result |
| --- | --- |
| [[test-log-files#which-other-soundtracks-are-computer-files|Sound files opened in the wrong format]] | Near the criterion, on the one pitch of 2,450 Hz only |
| [[soundtracks#which-were-once-mp3s|Traces of MP3 compression]] | Cannot be told, because the sound is too short |
| The [[answers|2022 answers]] | Do not mention RECOVER |
| [[test-log-soundtracks#is-recovers-short-wave-in-any-other-soundtrack|The wave in other soundtracks]] | In none of 580, at 0.7 to 2,200 repeats a second |

## Open questions <span id="what-is-unknown"></span><span id="unknown"></span>

- The subject of the stripes and the reason why they tremble. The same stripes occur level and still in one part and sloping in the next, and a source must explain both.
- The source of the wave in the tones. It is [[test-log-soundtracks#is-recovers-short-wave-in-any-other-soundtrack|in none of the 580 other soundtracks held]], and it is none of 13,761 standard waves of synthesizers and sound chips.
- The left channel: why its first slope leaves out one step, and whether it was ever a list of numbers. A copy without compression would show it.
- The source of the spot. [[test-log-pictures#is-the-flicker-of-crimp-and-recover-in-any-other-video|It is in no third video held]], as far as the search can see.
- The meaning. No statement by the creator is known.

## Date and name

On September 23, 2016, at 21:42 UTC a user whose account has since been deleted [linked the video on Reddit](https://www.reddit.com/r/UnfavorableSemicircle/comments/5475mq/), and kissingforcompany [did so](https://www.reddit.com/r/UnfavorableSemicircle/comments/5477pl/) at 21:54. The video ended ten weeks without a new one, since the previous was [[max-tend|MAX TEND]], on July 14. The first [[brother|BROTHER]] followed on the same day.

Around that time MAX TEND was renamed MAX_TEND MALFORM. On September 24 Yam0048 [suggested](https://www.reddit.com/r/UnfavorableSemicircle/comments/54827l/) "a very loose interpretation": a result had turned out malformed, and the system was restarted, or recovered. No evidence tests this.

The community found the sloping stripes similar to [[diagonal|DIAGONAL]] and to one line in [[harvest|HARVEST]]. No measurement connects them.

<details class="data" markdown="1"><summary>How to repeat the measurements</summary>

The scripts require Python with numpy, scipy and matplotlib, and ffmpeg. They run from the project folder. `WEBM` is RECOVER from the archive of 2019 and `MP4` that from the archive of 2023, and `CRIMP` is the MP4 of CRIMP. [[downloading|Downloading the videos]] tells where they are.

    python3 -B analysis/recover-page/measure.py WEBM MP4 CRIMP
    python3 -B analysis/recover-page/more.py WEBM MP4
    python3 -B analysis/recover-page/tones.py WEBM MP4 tones.npz
    python3 -B analysis/recover-page/same_wave.py tones.npz WEBM
    python3 -B analysis/recover-page/steps.py tones.npz WEBM MP4
    python3 -B analysis/recover-page/levels.py WEBM MP4
    python3 -B analysis/recover-page/draw.py WEBM MP4 tones.npz FOLDER

The expected output is in the `.txt` file of the same name. Times are those of the WebM copy. In the MP4 copy the sound begins 0.036 seconds later, an effect of its format.

Several criteria were not met. The first test for the distance of 20 frames failed, because 55% of random orders did as well. It allowed long distances with only three changes, which chance easily meets. The second test, which counts the sudden changes, was written before it was run. "One striped picture", a common timing of the parts, a fixed distance within a part, and the first comparison of the two tones also failed to meet theirs. The second comparison of the tones was made after the first had failed. The first search for steps in the left channel took ripples of the compression for steps; the second was written after the steps had been seen in a drawing. Several tests used 300 to 3,000 random trials where 2,000 to 10,000 had been announced.

</details>

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **Relation to CRIMP.** Earlier statement: no measurement connects the two. Corrected: the flicker does.
- **The flicker.** Earlier statement: CRIMP's first 20 frames show the same. Corrected: 19 do; in the twentieth CRIMP is black, and RECOVER is not.
- **The stripes.** Earlier statement: most run on from one frame to the next, and may be pieces of one picture. Corrected: a test does not support this.
- **Picture and tones.** Earlier statement: the picture has two large changes, both beside a tone. Corrected: it has eight.
- **The tones.** Earlier statement: steady tones of 1,202.7 and 2,450.0 Hz. Corrected: these are the strongest overtones of waves that repeat 400.9 and 816.7 times a second.

</details>
