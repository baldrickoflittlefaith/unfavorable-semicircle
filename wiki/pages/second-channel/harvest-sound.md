---
title: HARVEST's soundtrack
family: Pictures
also: {sound: }
tags: [speech, voice says letters or numbers, known song, computer file as sound, handshake, sound used again, found by this project, first published by mnat]
summary: "The sound of the 9-hour video HARVEST is a mixture of two recordings, played again and again, a voice and a short signal. One recording contains the sound of an earlier video, REDLOC. The other consists of low tones of unknown origin. It also runs underneath, 70.56 times slower, very likely as a sound file opened in the wrong format."
date: 2016-10-10
channel: "[[second-channel|Second channel]]"
length: "9:43:20"
sources: [HARVEST]
evidence:
  - analysis/harvest-sound-page/v3/claims.tsv | each statement of this page and how it was checked, December 25, 2026
  - analysis/harvest-sound-page/v3/voice.py | compares each place of the voice with the 36 known clips
  - analysis/harvest-sound-page/v3/voice.txt | its results
  - analysis/harvest-sound-page/v3/quiet_gap.py | measures the gap in the slowest layer near 6:44
  - analysis/harvest-sound-page/v3/quiet_gap.txt | its result
  - analysis/fresh-reader/harvest_sound_by_hand.py | the main statements repeated by separate code from the words of this page
  - analysis/fresh-reader/harvest_sound_by_hand.txt | its results
  - analysis/vox-search/second.txt | the height of the peaks by a third program, beside test files
  - analysis/harvest-sound-page/walk/harvest_slow_short.py | the program on this page: undoes the slowing and tests it
  - analysis/harvest-sound-page/walk/harvest_slow_short.txt | what it prints
  - analysis/harvest-sound-page/walk/figures.py | draws the time line, one play beside the average, and the points of the number 32,767
  - analysis/harvest-sound-page/walk/figures.txt | its results
  - analysis/harvest-sound-page/harvest_layers.py | finds REDLOC and the slowed tones
  - analysis/harvest-sound-page/harvest_layers.txt
  - analysis/harvest-sound-page/harvest_vox.txt | output of the second program for readers
  - analysis/harvest-sound-page/drawings.py | time line, REDLOC, heights
  - analysis/harvest-sound-page/drawings.txt
  - analysis/harvest-sound-page/clips.sh | cuts the clips
  - analysis/harvest-sound-page/figure.py | the 20 seconds in three forms
  - analysis/harvest-sound-page/figure.txt
  - analysis/harvest-sound-page/tones_drawing.py | draws the tones
  - analysis/harvest-map/CHECKS.txt | separating the recordings, tests on the tones
  - analysis/harvest-elsewhere/CHECKS.txt | the search in other videos
  - analysis/harvest-elsewhere/plays.tsv | every play
  - analysis/harvest-page/sound.py | the layers again, by separate code
  - analysis/harvest-page/sound.txt
  - analysis/harvest-page/ends.txt | ends of the slowed copies
  - analysis/harvest-middle/CHECKS.txt | middle of the slowest layer
  - analysis/harvest-bytes/CHECKS.txt | the number format
  - analysis/harvest-bytes/lead_step.py | the largest jump, by separate code
  - analysis/harvest-bytes/lead_step.txt
  - analysis/harvest-shapes/CHECKS.txt | the four-pointed shapes
  - analysis/harvest-shapes/shapes_low.py | calculates them
  - analysis/harvest-shapes/shapes_low.txt
  - analysis/harvest-shapes/slide.txt | their 86 places
  - analysis/hunt/audio/h4.py | one value per cycle of the buzz
  - analysis/hunt/audio/h3.py | row length of the shapes
---
[[harvest|HARVEST]] is a video of 9 hours 43 minutes, posted on October 10, 2016, whose frames are the pixels of a picture. Its soundtrack is a loud, harsh mixture that stops at 9:24:14, so that the last 19 minutes are silent. The mixture is made mainly of two recordings, a voice and a short signal.

- The **long recording**, 549 seconds, contains the sound of [[redloc|REDLOC]], an earlier video of the same channel.
- The **tone recording**, about 480 seconds, consists of low tones of unknown origin. It has three parts: the **first tones**, a tone of 200 hertz (Hz, vibrations a second), and the **second tones**. It is heard in excerpts at normal speed, and once nearly whole, 70.56 times too slow, underneath everything else. This slow copy is called the **slowest layer**.

::sound analysis/harvest-sound-page/0-beginning.mp3 | The first 22 seconds of HARVEST. The short buzz at the start is the end of the [[handshake|handshake]], a signal of one second found in 14 videos and series, after which [[unknown-voice|the voice]] heard in many of the videos says "G". The long recording enters at 12 seconds. The clips on this page were made quieter by this project

::image analysis/harvest-sound-page/walk/timeline.png | Plan of the soundtrack, whose layers sound together. Neighboring short plays run together at this scale. Every mark of the voice without a letter is also a "C", but the outlined one, at 0:17:05, is uncertain

<span id="certainty"></span>

| Statement | Certainty |
| --- | --- |
| The long recording [contains REDLOC's sound](#the-long-recording), slowed 2.0503 times | Proven. All 27 pieces are found within 0.1 second of the calculated place |
| Whether that sound was taken from the video REDLOC or from a common source | Unknown |
| [The slowest layer](#the-slowest-layer) is the tone recording, slowed 70.56 times | Proven. Played 70.56 times as fast it gives the same tones, at the calculated places |
| That layer was a sound file [opened as if it were in a telephone format](#the-format) | Very likely |
| What made [the tones](#the-two-tone-recordings) | Unknown |
| [The four-pointed shapes](#the-four-pointed-shapes) in the layer come from a tone read in this way and are not a drawing | Proven. One row of the shapes is exactly one cycle of the tone |
| [The voice](#the-voice-and-other-sounds) says "G", twelve times "C", and once the alphabet and digits | Proven. A thirteenth "C" is uncertain |
| [[slim#sound-from-harvest|SLIM 1 and 3]], posted a day later, hold 3 minutes 42 seconds of this soundtrack | Proven. The [[words#term-match-correlation-or-likeness|likeness]] is 0.986 or more in 55 blocks in a row, and 0.20 at most outside the stretch |

The words of certainty are [[how-this-project-works#degrees-of-certainty|defined on a page of their own]].

## Layers and their times

The soundtrack has one channel, so the layers cannot be separated by left and right. They were told apart by their repetition:

1. Copies were found by comparing every 8 seconds of the soundtrack with every other 8 seconds. Likeness, here and below, is 1 for two identical waves and 0 for unrelated ones; −1 is the same wave upside down, which sounds the same. Each match was followed in both directions.
2. Matches of 20 seconds or more that overlap were joined into one recording. This gave three: the long recording, the first tones and the second tones. The 200 Hz tone was recognized as the part between the last two only [in the slowest layer](#the-slowest-layer).
3. All plays of a recording were laid exactly on each other and averaged. What they share stays, whereas what differs from play to play becomes weaker.
4. The whole video was played faster. The slowest layer occurs once, so steps 1 to 3 cannot find it, but it appears in this way.
5. The voice and the handshake were recognized by clips of them from other videos.

<span id="equal-pitches"></span>Two settings apply to the searches for REDLOC and for the slowest layer, described below. The sound is reduced to 2,205 values a second. Every pitch from 40 to 950 Hz is then given the same strength, by dividing it by the average strength (root mean square) of the pitches within 5 Hz of it, because a few loud tones would otherwise decide the result. The whole soundtrack has 1.54 billion values, which take 6 to 12 GB of memory, so it is read in parts of some minutes.

Of the 33,854 seconds with sound, 10,304 (30.4%) occur again elsewhere in the video, in 1,059 matching stretches [@1]. Chance is excluded, because the same comparisons, repeated as a control 11.3 seconds away from each match, give only 18 stretches, none longer than 6.5 seconds.

::image analysis/harvest-sound-page/walk/separate.png | Averaging (step 3), applied to 29 seconds of the first tones, with time from left to right and pitch in Hz from bottom to top. The upper picture shows one play of the first tones, with the long recording over it as a broad band near 150 Hz. The lower picture shows the average, in which the band is gone and tones that it covered appear, with a double thump as pairs of short upright marks

::sound analysis/harvest-sound-page/walk/one-play.mp3 | The play shown in the upper picture, 29 seconds from 4:14:21
::sound analysis/harvest-sound-page/tones-29-seconds.mp3 | The average shown in the lower picture. The lowest tones need headphones

<details class="data" markdown="1"><summary>The times of every layer</summary>

| Layer | Times |
| --- | --- |
| Long recording, 549 seconds | 31 plays, 0:00:12 to 5:44:28 |
| First tones, 175 seconds | 11 stretches, 0:10:18 to 7:21:12 |
| Second tones, 175 seconds | 29 stretches, 0:13:00 to 9:23:25 |
| Slowest layer, first tones | 0:00:00 to about 3:24:00 |
| Slowest layer, 200 Hz tone | About 3:24:00 to 6:01:00 |
| Slowest layer, second tones | About 6:01:00 to 9:24:14, absent from 6:44:33 to 6:48:16 |
| Voice | 15 places, 0:00:01 to 6:38:52, [listed below](#the-voice-and-other-sounds) |

A table gives [all plays in seconds](/wiki/file/analysis/harvest-elsewhere/plays.tsv). Its short entries of 3.3 seconds, five in number, repeat a passage inside a longer play and are not counted here. The soundtrack was once [[soundtracks#which-were-once-mp3s|stored as an MP3]].

</details>

A part of this sound is also in SLIM. From 6:44:33 to 6:48:16 the slowest layer is absent, and quiet thumps are heard, about 20 times weaker than the sound before and after. Between 6:45:20 and 6:47:10 they are interrupted by 11 louder passages, 64 seconds in all, in which most of the power lies below 20 Hz and the hiss of the slowest layer does not return [@2]. The left side of [[slim#sound-from-harvest|SLIM 1 and 3]] holds the same passage, as [[words#term-mnat|mnat]], a community member who works separately, [published](https://github.com/MaheshNat/unfavorable-semicircle) on December 25, 2026. [[test-log-colours#do-mnats-findings-on-the-3d-shapes-hold|This project confirmed it]] [@slim-9].

## The long recording

The long recording is always played from its beginning, and each time further: 15 plays, of which the shortest has 7 seconds of sound and the last 547. The whole series comes again 3 hours 35 minutes 45 seconds after the first. One more play of 7 seconds stands before both.

It contains REDLOC's sound, slowed 2.0503 times. One play was cut into 27 pieces of 20 seconds, and each was searched for in the whole of REDLOC. The likeness alone could not decide, because it is low, but the places could. If the recording is REDLOC slowed 2.0503 times, a piece that starts at second s of the recording must be found at second (s + 1.03) ÷ 2.0503 of REDLOC. The play that begins at 1:59:33.1 serves as the example. The moment 2:01:22.1 is second 109 of this play, so in REDLOC it should lie at 110.03 ÷ 2.0503 = 53.67 seconds. The clips below begin at these two moments.

All 27 pieces are found within 0.1 second of the calculated place. At 2.00, 2.04 and 2.06 times, at most 1, 2 and 3 pieces agree on any one beginning, where 1 is the least possible [@3]. The [equal strength of all pitches](#equal-pitches) is needed: a second program finds 26 of the 27 places with it, and 8 without it.

::image analysis/harvest-sound-page/redloc-line.png | A second test, with 68 pieces of 8 seconds. Each dot is one piece, placed where it fits best in the other video. In REDLOC (top) 64 of 68 lie within 0.15 second of one line, and the other four within a second, whereas in DELOCK (bottom) they are scattered

The harsh hiss in clip 2 comes from **overloading**: the sound was made so loud that the tops of its wave were cut off, and the wave jumps between two levels.

::sound analysis/harvest-sound-page/1-harvest-unchanged.mp3 | Clip 1: HARVEST, 24 seconds from 2:01:22, at unchanged speed
::sound analysis/harvest-sound-page/1-harvest-2.05-times-as-fast.mp3 | Clip 2: the same passage, played 2.0503 times as fast
::sound analysis/harvest-sound-page/1-redloc-unchanged.mp3 | Clip 3: REDLOC, the matching 11.7 seconds from 0:53.67, at unchanged speed

The likeness of the single pieces is about 0.12, against at most 0.03 for pieces played backward. Only about 2% of the recording's power can be calculated from REDLOC; the rest was changed by the overloading or is other sound. The music has been [[redloc|identified by the community]] by ear as the dance record "Homesick" of 1922. mnat first confirmed this for REDLOC in December 2026, by comparison with the record, and [[test-log-soundtracks#do-delock-and-redloc-play-this-recording-of-homesick-or-only-the-same-song|a test by this project]] agrees. HARVEST itself was not compared with the record.

<details class="data" markdown="1"><summary>How the plays of the long recording differ <span id="fold-the-lengths-of-the-plays-their-loudness-and-the-five-heights"></span></summary>

- **Lengths.** The first series begins at 0:09:44 and the second at 3:45:30, which is 12,945.367 seconds later. The plays last 7, 13, 23, 39, 77, 105, 175, 227, 241, 289, 348, 393, 439, 508 and 547 seconds, counted from the first audible sound, 2.89 seconds into the recording.
- **Lengths and gaps.** No rule was found for them, and [[test-log-soundtracks#are-harvests-three-recordings-used-anywhere-else|58 tests fixed beforehand]] showed no connection with [[harvest#the-picture|the picture]] or round numbers of seconds.
- **Loudness.** The median level is −3.2 decibels (dB) in the plays and −8.8 dB elsewhere, counted from the loudest possible. The plays are likely the "spikes" that the community likened to [[limit|LIMIT]].
- **Five heights.** While the long recording plays, the wave rests mainly at ±0.95 and ±0.48 of full height. A fifth height, 0, holds [[test-log-files#do-mnats-remaining-findings-on-sounds-and-signs-hold|4.6% of the resting samples]] in the first 25 minutes. mnat found the same five heights in [[wingset|WINGSET]], [[lanyard|LANYARD]] and [[sqen|SQEN]]. The long recording very likely decides the side, and the slowest layer the height. [[test-log-soundtracks#are-rapid-fold-harvest-and-dual-overloaded-sounds-laid-over-each-other|The long recording can be read off alone in this way]], but not the slowest layer.

</details>

## The tones

<span id="the-two-tone-recordings"></span>In the first and second tones, long low tones follow one another under hiss, with a double thump, mostly every 5.57 seconds. The first tones end with the handshake. The first part contains 28 long tones and the second 38, of 1.1 to 8.9 seconds and 50 to 473 Hz; 54 of the 66 are certain. A pitch near 123 Hz, the second B below middle C, comes 14 times.

No sign of a tune was found. The pitches of a tune played on a piano are evenly spaced steps, even at a wrong speed. These tones fit such steps no better than chance allows: 5 of 100 random sets of pitches fit as well, and the criterion set beforehand was 1 of 100. The tones follow no beat either. Because music can lack both, it is not excluded.

The origin of the tones was not found. [[test-log-soundtracks#how-do-harvests-tones-go-on-and-what-makes-them|Four explanations were tested]], and none could be confirmed or excluded ([table below](#rival-explanations)). The tones are in none of the 585 other soundtracks compared.

<details class="data" markdown="1"><summary>What the two recordings of tones contain <span id="fold-the-whole-recordings-a-passage-that-occurs-seven-times-and-d"></span></summary>

::image analysis/harvest-sound-page/tones-29-seconds.png | The averaged passage of 29 seconds, with orange lines and pitches added by this project. Bars without a line did not meet the rule used. The pairs of short upright marks near 136 Hz are the double thump

- **Averages of 175 seconds:** [first tones](/wiki/file/analysis/harvest-map/harvest-tone-recording-first-averaged.mp3) ([picture](/wiki/file/analysis/harvest-map/tones-first.png)) and [second tones](/wiki/file/analysis/harvest-map/harvest-tone-recording-second-averaged.mp3). [The 66 tones as plain ones](/wiki/file/analysis/harvest-map/harvest-tones-as-plain-tones-made-by-us.mp3), made by this project.
- **The passage of 29 seconds** is second 145 to 174 of the first tones. It starts at 0:10:18, 0:56:36, 1:01:06, 2:12:09, 2:55:15, 4:14:21 and 4:57:26. [[test-log-soundtracks#which-notes-are-buried-in-harvest-and-are-they-a-tune|A closer study]] found eleven tones in it, which match no melody of the channel that was compared. [Average of the seven](/wiki/file/analysis/harvest-notes/harvest-average-of-seven.mp3), [picture](/wiki/file/analysis/harvest-notes/notes.png), [the eleven as plain tones](/wiki/file/analysis/harvest-notes/harvest-notes-as-plain-tones-made-by-us.mp3), made by this project.
- **The handshake.** At 0:57:04, 2:12:37 and 2:55:43 its last third of a second can be heard, the rest being covered by noise. The play at 2:12:37 goes on into the 200 Hz tone. The one at 0:57:04 agrees with it for a further 21 seconds.
- **Hiss and thumps.** Most of the hiss is the same in every play and remains in the averages. The double thumps come about every 2.5 seconds up to second 52 of the first tones, and every 5.57 seconds in most of the rest. They occur nowhere else in the video, and the tones do not start in time with them. [[brother#sound|BROTHER]] 9 and 3, posted by October 5, 2016, have a pulse at nearly the same distance, 5.5786 seconds, but [[test-log-soundtracks#do-the-steps-at-equal-distances-in-brother-brill-49999-and-harvest-come-from-the-sound|this recording was not found in them]].

</details>

## The slowest layer

Under everything else is a steady buzz of 625 Hz, which is the sign of a slowed sound. A sound stored at only 625 values a second buzzes in this way, because its wave has corners. If it first had the usual 44,100 values a second, it was slowed 44,100 ÷ 625 = 70.56 times. This is an assumption until it is tested.

When the whole video is played 70.56 times as fast, 9 hours 24 minutes become 480 seconds, the louder layers shrink to short bursts of noise, and the tones appear:

::sound analysis/harvest-sound-page/2-harvest-unchanged.mp3 | Clip 1: HARVEST, 10 seconds from 8:01:28, at unchanged speed. Only the buzz is heard, because no other recording is playing here
::sound analysis/harvest-sound-page/2-harvest-70.56-times-as-fast.mp3 | Clip 2: HARVEST from 8:01:28 to 8:24:59, played 70.56 times as fast
::sound analysis/harvest-sound-page/2-decoded.mp3 | Clip 3: the same 23½ minutes, [decoded](#the-recovered-sound) by this project. Parts that could not be decoded are silent
::sound analysis/harvest-sound-page/2-normal-speed-play.mp3 | Clip 4: HARVEST, 20 seconds from 5:56:04.5, with the same passage of the second tones at normal speed. The speed is unchanged
::image analysis/harvest-sound-page/same-tones.png | Clips 2, 3 and 4 as pictures, from top to bottom. The same tones stand at the same places, among them a long one near 90 Hz that begins after about 2 seconds. The likeness with clip 4 is −0.50 for clip 2 and 0.69 for clip 3, and played backward neither exceeds 0.04. The minus sign means that the slow copy is upside down, [an effect of the format](#the-format)

The place of the passage can be calculated. Clip 4 begins at 5:56:04.5, or 21,364.5 seconds. It belongs to a play of the second tones that starts at 21,261.9 seconds, so it begins with second 102.6 of the second tones. In the slowest layer their second 0 lies at 21,646.7 seconds, as the part after 6:48 shows. Second 102.6 should therefore lie at 21,646.7 + 102.6 × 70.56 = 28,886 seconds, or 8:01:26. Clip 2 begins at 8:01:28. The difference of 2 seconds is 0.03 second at the original speed, less than the accuracy of the comparison.

For the test, the play of the first tones that begins at 2:52:48.9, at normal speed, was cut into 17 pieces of 10 seconds, and each was searched for in the whole soundtrack, played faster. At 70.56 times, 16 of 17 fall on one line within 0.01 second, whereas at 70.2 or 72 times 1 of 17 does, the least possible [@4]. Of the second tones 14 of 16 pieces fit: all ten from seconds 71 to 171, taken from the play that starts at 5:54:21.9, and four of six from the first 60 seconds, taken from the play at 2:14:51. The two groups lie on [two lines](#two-lines).

The three parts are one recording. The 200 Hz tone, too, is played at normal speed, at four places. The longest excerpt, 2:12:09 to 2:15:29, runs without a break from the first tones through this part into the second tones. Of 27 pieces of the 200 Hz tone, taken from the slowest layer, 18 have a higher likeness at their predicted place in this excerpt than at 99% of 2,000 random places of the video, where chance would give none or one [@5]. The part was [[test-log-soundtracks#what-is-the-middle-of-harvests-slowed-sound|not found in any other soundtrack]].

<span id="repeating-it"></span><span id="repeating-two-of-the-measurements"></span>A short program undoes the slowing and repeats the test. It needs Python with numpy, and ffmpeg ([[repeat#requirements|how to install them]]). HARVEST, 389 MB, comes from [[downloading|Downloading the videos]].

::data analysis/harvest-sound-page/walk/harvest_slow_short.py | The program `harvest_slow_short.py`

`python3 harvest_slow_short.py ♐HARVEST-Zi0Xvn2AeFc.webm` takes about 30 seconds, writes the tone recording as the sound `harvest-fast.wav`, and prints the test above; the likeness is the median of the 17 pieces:

```
70.56 times as fast: 16 of 17 in line, likeness -0.30; backwards at most 0.04
70.2 times as fast: 1 of 17 in line, likeness -0.04; backwards at most 0.05
72 times as fast: 1 of 17 in line, likeness -0.03; backwards at most 0.04
```

<details class="data" markdown="1"><summary>How the slowest layer runs through the video <span id="fold-the-whole-video-in-8-minutes-where-the-parts-begin-and-end-a"></span></summary>

::sound analysis/harvest-elsewhere/harvest-sped-up-70.56-times.mp3 | The whole of HARVEST, played 70.56 times as fast, which takes 496 seconds, of which the last 16 are silent. Slow swings of the wave were removed and the loudness evened out

- **Joins.** <span id="two-lines"></span>The video starts 0.7 seconds into the first tones, whose end, the handshake, falls at about 3:24:00. The second tones begin at about 6:01:00. From 6:44:33 to 6:48:16 the layer is absent, and afterward it is 7 seconds ahead, or 0.1 second at its original speed. The pieces of the second tones therefore lie on two lines.
- **Excerpts with the 200 Hz tone at normal speed** begin at 1:15:17, 2:12:09, 2:52:49 and 3:09:20. In seconds of the tone recording they run from about 185 to 265, 145 to 345, 0 to 184 and 180 to 292.
- **First noticed.** N25_CT13 described a "recursive" sound "being played at multiple speeds," [on the community's wiki by May 26, 2026](https://github.com/ufscwiki/Unfavorable-Semicircle-Wiki/commit/2037384), and cut two examples from the soundtrack played faster: 5 times, [from 34:55 to 35:09](https://www.unfavorablesemicircle.com/harvest_5x_3455_to_3509.wav), and 500 times, [from 14 to 23 seconds](https://www.unfavorablesemicircle.com/harvest_500x_14_to_23.wav). These times count in the faster versions. The first comes from the play of the first tones that begins at 2:52:49, the second from their slowed copy.
- **mnat's count.** mnat published on December 25, 2026, that the slow sound and 36 pieces at normal speed come from one recording of about 480 seconds. No piece at normal speed confirms seconds 174 to 309 there; the four excerpts named above fill this part.

</details>

## The format of the slowest layer <span id="the-format"></span>

A sound file is a list of numbers from −32,768 to 32,767, the heights of the wave. In stereo a left and a right number alternate, and one such pair is called a **sample** here. Each number is stored as 16 binary digits, or bits. Cut into groups of four, they are four **codes**, each from 0 to 15. The last two hold the small differences, up to 255, and are called the **low byte**, which a sound file stores before the first two.

**VOX ADPCM**, a telephone format, also consists of 4-bit codes, but there each code is a movement: codes 0 to 7 move the wave up from where it is, and 8 to 15 down. The unit of movement grows after large movements, up to a greatest unit, and shrinks after small ones. A program that opens an ordinary file as VOX therefore turns each number into four movements, and each sample into eight **points** of a new, harsh wave. Because their average still depends on the numbers, the original sound stays recognizable.

When an ordinary sound file is opened in this telephone format, its loudest passages turn into one repeated shape: one high point among three low ones. The height of the high point is fixed by the format: it is 71.0% of the full range in VOX, and 93.7% in IMA ADPCM, a similar 4-bit format and the main alternative.

<details class="data" markdown="1"><summary>The calculation of the two heights from the largest number, 32,767</summary>

The number 32,767 consists of the codes 7, 15, 15 and 15, which with the low byte first are stored as 15, 15, 7, 15. As VOX they mean down, down, up, down, each by the largest movement. Where this number is repeated, the wave is soon at its lowest position, the unit is at its greatest, and only the 7 lifts the wave. The greatest unit is 1,552, the code 7 moves the wave by 15/8 of a unit, and the full range is 4,096, so that the height of this point is 1,552 × 15 ÷ 8 ÷ 4,096 = 71.0%. IMA has a larger greatest unit, which gives 93.7%.

</details>

::image analysis/harvest-sound-page/walk/points.png | The points of the slowest layer. The upper part shows three samples of eight points each, in which the blue points belong to other numbers, which move the wave differently. The lower part shows the four points of 32,767, calculated for both formats and measured. The measured value is the median from 8:02 to 8:04, where no louder recording plays

An overloaded recording contains the largest number, 32,767, very often. Heights are given in percent of the range from the most frequent low value of the wave to the most frequent high one, not from its lowest to its highest value, which gives heights that are too small. A point is read every 8.82 values of the soundtrack, and counts as low within 4% of the bottom. In the two minutes from 8:02 one high point stands among three low ones 24,594 times. Of these points 91.6% are at 65 to 75% of the range, and 0.02% above 80%. The same height and two further figures were measured in other parts of the layer [@6][@12]:

| Prediction | VOX | IMA | Measured |
| --- | --- | --- | --- |
| Height of the point that 32,767 gives, where the plays at normal speed are loudest | 71.0% | 93.7% | 70.0 to 71.1% |
| Distance between the eight heights that the point after 32,767 can take, one for each size of a code | 9.47% | 12.50% | 9.26 to 9.53% |
| Limit of a jump between two points | 71.0% | 93.7% | 11.6 million jumps over 20% were counted. Above 40% the most frequent height is 70%, and 0.4% exceed 85% |

The jumps over 85% come mostly from louder sounds on top; where there are none, almost no jump is so large [@11]. Of 581 soundtracks searched, [[test-log-files#which-other-soundtracks-are-files-opened-as-vox-and-does-slims-file-hold-harvests-recording|only HARVEST and SLIM]] have the pattern of 32,767.

The speed fits as well. A stereo file of 44,100 samples a second has 352,800 codes a second. The layer has 625 samples of eight points, or 5,000 points a second, so it is slowed 70.56 times, as measured. Any other format that makes eight points of a sample would give the same figure, so this alone is no evidence for VOX.

mnat [published](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl) the same factor of 70.56 on December 24, 2026, and a day later the eight values for each moment and the reading as a 4-bit format [@7]. mnat also compared VOX with another format, Yamaha ADPCM: VOX fits better in 10 of 10 quiet stretches, while the test of loud stretches could not decide.

<span id="the-recovered-sound"></span><span id="the-decoded-sound"></span>The format is not proven, because two criteria were not met. The points were also converted back into the numbers of the file. This decoded sound was to reach a likeness of 0.9 with the plays at normal speed, and has a median of 0.74 and 0.75 in the first and second tones. Its likeness was also to be 1.5 times that of the sound decoded as IMA, but in an earlier trial, on other stretches, it was 0.88 as VOX and 0.87 as IMA.

If the format is right, a file with the tone recording at normal speed existed before the slow layer. How it came to be opened as VOX is unknown. [[slim-sound|SLIM]] very likely has a file read as VOX as well. SLIM's recording was not found in HARVEST's file, but [[test-log-files#which-other-soundtracks-are-files-opened-as-vox-and-does-slims-file-hold-harvests-recording|the middle of that file cannot be read]] well enough to exclude it there. [[audio-composites#the-program-that-may-have-been-used|A page of its own]] compares all files played as sound.

<details class="data" markdown="1"><summary>How the telephone format was recognized <span id="fold-the-decoded-sound-the-heights-of-the-next-point-why-the-slow"></span></summary>

::sound analysis/harvest-bytes/harvest-layer-decoded.mp3 | The layer as decoded by this project, in stereo, with 20 seconds each of the first tones, the 200 Hz part (**not reliable**) and the second tones. Seconds that could not be read are silent

::image analysis/harvest-sound-page/heights.png | Frequency of each height in the point that follows the number 32,767, from 8:00 to 8:10, as in the second line of the table. The seven tops of the blue area stand up to 4 points of percentage lower than the VOX marks, with nearly the same spacing, which is 9.25% in these ten minutes

- **A third program,** which uses neither the decoded codes nor a spectrum, puts the peaks at 68.1% of the range between the lowest and highest height. Test files made by this project give 67.8% as VOX and 88.6% as IMA. Both lie below the calculated heights, because the peaks are blunted when the points are joined.
- **Upside down.** Three of the four codes of the largest number move the wave down, so it stays mostly at its lowest position.
- **Regular place.** The eight points keep their place in all 1,392 blocks of 10 seconds measured before 6:48.
- **Overloading.** About half of the readable numbers are near the largest or smallest possible, so the recording was overloaded before it was stored.
- **The 200 Hz part, read by another program** that learned the code from the second tones: [50 seconds](/wiki/file/analysis/harvest-middle/middle-sped-up.mp3), in which the part begins after 9 seconds. As speech it [[test-log-sound#letters-in-harvests-slowed-down-pattern-or-in-brine|matches none of the voice's 36 characters]] (0.44 at best; a clip without noise exceeds 0.8).
- **The whole mixture** [[test-log-soundtracks#how-were-neo-form-harvest-limit-and-clean-stretched|has a sharp bend in its wave every 8.82 values]], or 5,000 a second, and may have been made at that rate. But all 22 moments measured lie outside the plays of the long recording, and there the slowest layer alone could cause the bends.

The test log gives the [[test-log-soundtracks#in-what-number-format-is-harvests-slowed-sound-file|comparisons and failed checks]], and there is [a drawing](/wiki/file/analysis/harvest-bytes/format.png).

</details>

## The four-pointed shapes

<span id="a-pattern-that-draws-itself"></span>The middle of the layer, played 70.56 times as fast, is a tone of 200 Hz that swells and fades about once a second:

::sound analysis/harvest-sound-page/3-middle-70.56-times-as-fast.mp3 | HARVEST from 5:45:00 to 5:55:00, played 70.56 times as fast and not decoded

[[test-log-soundtracks#do-the-steps-at-equal-distances-in-brother-brill-49999-and-harvest-come-from-the-sound|It changes in the same way every second]]: the 20 strongest rates in a stretch of 25 minutes are all whole numbers of vibrations a second, among them 399, 400 and 401. In the video this gives a step of loudness every 0.1764 seconds, half a wave of 200 Hz slowed 70.56 times.

Drawn as a picture, it shows columns of four-pointed shapes. Each sample of the file becomes one pixel, light where its points are high on average. A row is 220.5 pixels long, so the picture is cut after 220 and 221 in turn. [[sound-viewer#one-offs/harvest&t=12600&s=60&view=rows&px=70.56&w=220.5|The sound viewer shows one minute of it]].

::image analysis/harvest-shapes/shapes.png | Two of the shapes as measured in HARVEST (left) and as calculated by this project from the tone, read as VOX codes (right). The calculation was fitted to the upper shape only. The lower one, 45 minutes earlier, was predicted, with a likeness of 0.62, and is one of 86 places found

The shapes are contour lines of the tone. One row is 220.5 ÷ 44,100 = 1/200 second at the original speed, exactly one cycle of the tone, and the next row is the next cycle, a little louder or softer. As a number rises, its last code counts from 0 to 15 and starts again at 0, like the last digit of a price. In each such around it moves the wave up for eight steps and down for eight, which gives one light and one dark line. Only the tops of the tone show, about 100 units high in the middle of a shape, so the lines are few. They work as on a map where a line marks every 10 meters of height.

This was calculated for a tone fitted to one shape, at 5:45:48. Three shapes 1, 2 and 3 seconds of the original sound later were then predicted with nothing changed [@8]:

| Calculation | Likeness with the three shapes |
| --- | --- |
| The tone as numbers, read as VOX | 0.61 to 0.62 |
| The same, moved by 7 rows | 0.10 to 0.14 |
| The tone without any new start | −0.02 |

About 0.66 is the most that a perfect calculation could reach, because noise covers the measured shapes. According to the test 4-bit codes were played, but it does not show which kind, since IMA gives 0.60 to 0.61.

<details class="data" markdown="1"><summary>What the calculation of the shapes assumes and leaves open <span id="fold-assumptions-of-the-calculation-where-the-shapes-stand-and-wh"></span></summary>

::image analysis/harvest-shapes/tone.png | One row from the middle of a shape, calculated by this project. The upper part shows the tone above the lowest number, with a gray line every 16 units. The lower part shows the last four bits of the same number, which start again at each gray line

- **Assumptions,** read from averaged points: in the left channel the wave is stuck at the lowest number, −32,768, and only the tops of the tone rise above it, by 104 units in the middle of a shape and 175 units 30 rows earlier and later; a silent right channel; hiss of about 1 unit. So small a rise changes only the last two codes of a number, its **low byte**. The right channel makes no difference to the likeness, so its silence is not confirmed.
- **Limit of the likeness.** The limit of 0.66 follows from two measured shapes, which agree with each other at only 0.43 to 0.45.
- **86 places.** The calculated shape was found at 86 places from 3:24:46 to 6:05:37, at up to 0.65. The last ones overlap the start of the second tones. Before 4:52:58 and after 5:00:56 they stand at two different moments of a second, each exact to one sample, so that the swelling was repeated exactly, and shifted once.
- **Left open.** Whether the left channel is stuck, since a tone around 0 does as well in the bright half of the rows, though worse over whole rows. 

[[test-log-soundtracks#do-harvests-four-pointed-shapes-follow-from-the-telephone-format|The test log]] has the exact figures, the parts of a number that draw the shapes, the other explanations tested and the first calculation, which failed. [Seven stretches of the pattern](/wiki/file/findings/harvest_sheet.png) show how louder sounds interrupt it.

</details>

## The voice and other sounds

[[unknown-voice|The voice]] says "G" at 0:00:01, reads the whole alphabet and the digits from 4:42:10, part of which mbowl10 [heard in October 2016](https://www.reddit.com/r/UnfavorableSemicircle/comments/56s10e/) [@10], and says one letter alone at twelve other places. The community found ten of the twelve and heard the letter as B or E. This project compared each with the 36 known clips of the voice, which are cut from video 100453 of the [[original-series|original series]], where the whole alphabet and the digits are read. C scores highest every time, with 0.59 to 0.82 against 0.38 to 0.56 for the next character [@9]. A second program also finds C first at all twelve, and at none of 100 random places; at the uncertain thirteenth place it does not.

::sound analysis/harvest-sound-page/0-voice-c.mp3 | HARVEST, 5 seconds from 1:08:47, in which the voice says "C" about 2 seconds after the start

The times of the C [[test-log-sound#where-harvests-13-cs-fall|were compared with ten properties]] of picture and sound. No connection was found; with 13 places, the uncertain one included, only a strong one would show.

<details class="data" markdown="1"><summary>Every place of the voice, the handshake and three other sounds</summary>

| Time | Sound |
| --- | --- |
| 0:00:00 | The handshake, from 0.41 seconds after its beginning to its end, as in [[zufcho|ZUFCHO]] |
| 0:00:01 | "G" (0.90, next character 0.63) |
| 0:00:13 | A noise like a steam organ, called a "DELOCK type noise" on the community's wiki, within the first play of the long recording |
| 0:06:57, 0:12:18, 0:35:08, 1:08:49, 3:21:16, 4:20:06, 4:44:33, 6:13:34, 6:20:32, 6:25:38, 6:33:05, 6:38:52 | "C". 0:12:18 and 0:35:08 were added by this project |
| 0:17:05 | Perhaps "C" (0.24, next character 0.20) |
| 0:57:04, 2:12:37, 2:55:43 | The last third of a second of the handshake, at the end of the first tones |
| 4:42:10 | A to Z and 0 to 9. The long recording covers it until 4:42:57, so only the digits are easy to hear |
| 5:44:33 | The steam organ noise again, reported by the community, 5 seconds after the long recording last ends |
| 6:06:45 | Ticks like a data transmission, reported by the community |
| 6:44:32 | The first 0.41 seconds of the handshake, then quiet thumps until 6:48:16, interrupted by louder passages of very low pitch between 6:45:20 and 6:47:10 |

The numbers are the likeness to the clip of that character and to the next best one.

</details>

## Alternative explanations <span id="rival-explanations"></span>

| Result | Alternative explanation | Reason for exclusion, or what remains |
| --- | --- | --- |
| The long recording contains REDLOC's sound | Another performance of the same music | Excluded: the players would have to keep time to 0.1 second over 9 minutes |
| The long recording contains REDLOC's sound | [[delock|DELOCK]], an earlier video with the same music | Excluded: at its own best speed, 3.1236 times slower, only the rise and fall in loudness fits, and not the wave |
| The slowest layer is the tone recording | A different sound with similar tones | Excluded: single pieces could fit, but not 16 of 17 in one line |
| It was opened as VOX | IMA ADPCM | Its calculated heights are a third too large, but the decoded sound fits almost as well |
| It was opened as VOX | Yamaha ADPCM | Less good in quiet stretches according to mnat; not tested by this project |
| It was opened as VOX | Bytes played directly as heights | Excluded: test files played in this way lack the tone that 32,767 makes in VOX |
| The shapes come from a steady tone | A tone whose pitch swings 200 times a second | Would draw similar shapes; not compared with the calculation |
| The tones | Slowed recording, slowed speech, modem or fax, synthesizer | None confirmed, none excluded |

## Open questions <span id="what-remains-open"></span><span id="what-is-unexplained"></span>

- The origin of the tone recording.
- Further evidence for the telephone format, since the choice of VOX over IMA rests on the heights of the points alone.
- How its file came to be opened in a telephone format, and whether on purpose.
- The reason why the long recording is played further each time, and why the series comes twice.
- Whether REDLOC's sound was taken from the video or from a common source.

## Repeating the measurements

Two longer programs repeat other results. The first searches for REDLOC and the first tones, in 89 seconds here; the second checks the format and the shapes, in 30.

::data analysis/harvest-sound-page/harvest_layers.py | The program `harvest_layers.py`
::data analysis/harvest-shapes/harvest_vox.py | The program `harvest_vox.py`

<details class="data" markdown="1"><summary>The commands, the expected output, and the tests without a short program</summary>

```
python3 get_files.py files.tsv HARVEST --archive 2019
python3 get_files.py files.tsv REDLOC --archive 2019
python3 harvest_layers.py ♐HARVEST-Zi0Xvn2AeFc.webm REDLOC-xYmtkMeqjxk.webm
python3 harvest_vox.py ♐HARVEST-Zi0Xvn2AeFc.webm
```

- **Files.** The program and the list are [[downloading|`get_files.py` and `files.tsv`]]; `--archive 2019` chooses the older of two public copies. [[repeat#first-program|Repeating the work]] explains how to run a program.
- **Expected output:** [first program](/wiki/file/analysis/harvest-sound-page/harvest_layers.txt), [second program](/wiki/file/analysis/harvest-sound-page/harvest_vox.txt). "Middle likeness" is the median.
- **Taken as known:** results found earlier by this project, listed at the top of each program. The second program averages 5 calculations, not 20, so its likeness is slightly lower than in the table.
- **Clips.** A script contains [all commands](/wiki/file/analysis/harvest-sound-page/clips.sh). The following one makes clip 2 of the slowest layer; `asetrate` is 44,100 × 70.56, and for REDLOC 44,100 × 2.0503 = 90,418:

```
ffmpeg -ss 8:01:28 -t 1411.2 -i ♐HARVEST-Zi0Xvn2AeFc.webm -vn -af "asetrate=3111696,aresample=44100" layer-fast.wav
```

The other tests are in the test log entries linked above, each with its script. The decoding takes about 2.5 hours.

</details>

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **The gap in the slowest layer:** its length was given as 3 minutes 45 seconds, as on the community's wiki. Measured by loudness it is 3 minutes 44 seconds, from 6:44:33 to 6:48:16.5.
- **Three recordings:** the page once counted the first and second tones as two recordings. They are the two ends of one.
- **Length of the slowest layer:** given as 496 seconds, the length of the whole video at that speed. It is 480, without the silence at the end.
- **The shapes:** first explained as ripples, then as numbers restarting every 256 units, one byte a point. They restart every 16 units, and a point is 4 bits. Their first and last times were given as 3:26:14 and 6:06:29; the search for the calculated shape gives 3:24:46 and 6:05:37.
- **5,000 values a second in the whole mixture:** called probable. The slowest layer alone can explain it.
- **The middle of the decoded sound:** counted as 54.3% readable. Its numbers are not reliable.

</details>
