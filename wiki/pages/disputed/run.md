---
title: RUN
family: "Third channel: pictures and shapes"
families: [hidden-text]
tags: [one pixel per frame, text in colors, handshake, sound not explained, found by the community, found by this project, first published by mnat, disputed author]
summary: "A video of over two hours with two minutes of sound. The first pixels of its picture say \"Did you hear my song\", and it is unknown which song is meant."
date: 2018-01-05
group: disputed
state: partly solved
shows: "Gray, hair-like lines and a dark ring, 449 × 449, with the words \"Did you hear my song\" in the corner"
channel: "[[third-channel|Third channel]] (disputed)"
length: "2:14:24"
sources: [RUN]
evidence:
  - analysis/run-page/walk/run_read.py | the program on this page
  - analysis/run-page/walk/check.txt | other readings; the pictures
  - analysis/run-page/walk/notes.txt | the notes and the key
  - analysis/run-song/chords4.txt | the chords, first program
  - analysis/run-song/coordinator_check.txt | the chords, third program
  - analysis/run-song/loop.txt | the noise, compared with itself
  - analysis/run-song/compare-songs.txt | the search among 20,167 songs
  - analysis/run-song/fuzzy.txt | the uncertainty of each chord, and the tolerant search
  - analysis/run-page/walk/coordinator_key.txt | the key, counted separately in three stretches
  - analysis/run-page/walk/song.txt | the search at other speeds
  - analysis/run-page/walk/CHECKS.txt | marks set beforehand, changes
  - analysis/reuse-source/hs_step.txt | handshake, first test
---

RUN is a video of 2 hours 14 minutes 24 seconds, posted on January 5, 2018, at 05:51 UTC (the community wiki says January 4). It shows one nearly plain color after another, each a pixel of a [[composites|composite]]. The first 180 pixels spell the sentence "Did you hear my song". It is still at [youtube.com/watch?v=6fcBC3ULi8g](https://www.youtube.com/watch?v=6fcBC3ULi8g).

::image analysis/run-page/walk/message.png | The first 180 pixels of RUN, in four lines, in which eight black or white pixels form one letter and are followed by a gray one. The letters and orange lines were added by this project

RUN's channel is [[third-channel#authorship|disputed]]: the list of real accounts of March 2019 omits it. It was likely made by somebody else, and that the creator made it remains possible.

::video one-offs/run

| Statement | Certainty |
| --- | --- |
| The marks say ["Did you hear my song"](#did-you-hear-my-song) | Proven. All 160 pixels are pure black or white, and none was corrected |
| The colors are [one picture of 449 × 449 pixels](#the-picture) | Proven. The colors repeat most clearly after 449 frames, and 201,601 frames are exactly 449 × 449 |
| RUN's sound [holds 24 chords in one key](#chords), in two parts that repeat | Very likely |
| Its first second [was taken from YouTube's copy](#source-of-the-handshake) of another video | Very likely |
| Which song is meant, and what the picture shows | Unknown |

## "Did you hear my song"

1. The 50 × 50 points of each frame are averaged to one color.
2. One frame in six is a repeat and is left out: frames 4, 10, 16 and so on, with the first frame counted as 0.
3. Pixels are taken in 20 groups of nine: eight black (0) or white (1), then a gray one, which is skipped. The first group is the binary number 01000100, or 64 + 4 = 68.
4. In ASCII, the common code for letters, 68 is D.

::data analysis/run-page/walk/run_read.py | The program `run_read.py`. It needs numpy and ffmpeg

`python3 run_read.py ♐RUN.mp4` ([[downloading#lists-and-download-program|download]]) prints the message in about 20 seconds and writes the picture.

All 20 characters are certain, because the 160 black and white pixels are pure and none was corrected[@1]. Exchanging black and white, reversing the digits or starting elsewhere gives no words. By chance all 20 would be letters, digits or signs about once in 400 million tries.

The marks were noticed by Rutabaga. ShadowMorphyn tried Morse code, and NKC1982 computer text, which was the right method but included the repeats. mnat and this project read them separately, and mnat published the reading first, on December 24, 2026.

## The song in question <span id="which-song"></span>

It is unknown which song is meant. [[port|PORT]], five days earlier, says "help me", and [[node|NODE]], 18 days later, "help song". Two candidates are the chords in RUN itself and NODE's melody.

### Chords

From 0:48.7 to the end of the sound, 24 chords of 4.03 seconds very likely follow one another, in D flat major or B flat minor. Their order has two parts:

| Time | Chords |
| --- | --- |
| 0:48.7 to 1:04.8 | G♭maj7, A♭7, G♭maj7, Fm7 |
| 1:04.8 to 1:37.0 | D♭maj7, E♭m7, four times |
| 1:37.0 to 2:25.4 | The first four chords, three times |

::sound analysis/run-song/cleaned.mp3 | RUN from 0:48 to 2:25 with the noise reduced by this project. Only pitches that persist for about a second were kept, which softens the beginning of each note and may leave false tones
::sound analysis/run-song/before.mp3 | RUN from 1:37 to 1:53, unprocessed except for the volume
::sound analysis/run-song/chords-ours.mp3 | The chords and the upper line as measured, played by this project as plain tones
::image analysis/run-song/chords-map.png | The chords under the noise, with one bright bar for each held note. The dashed lines mark the changes, every 4.03 seconds

The reading rests on three programs that share no code. The first two agree on the root and kind of all 24 chords, where chance gives five[@2]. [[test-log-soundtracks#which-chords-lie-under-runs-noise-and-which-song-are-they|The third]] finds the same chord in 17 of 24 places, and the listed order fits better than each of 10,000 shuffled orders. Each chord can also be read from its repetitions alone. The sevenths are less certain, and graded likely. The least certain chord is D♭maj7: the third program prefers F minor, which shares three of its four notes, in 61% of its redraws. In a control, random chords added by this project were recovered less often than the criterion required, so a single chord would not be reliable without the repetitions.

From about 1:40 a second line, A♭, G♭, F, lies above the chords. It repeats every 7.5 seconds, while a pair of chords takes 8.1 seconds, so the line and the chords drift apart.

The song was not found. None of the 20,167 songs in the public chord collection ChoCo has the turn from the first part to the second[@3]. A second search weighted each chord by its uncertainty and allowed for a chord more or fewer. Its best song fits no better than invented progressions do. The music may also be unpublished, for example the maker's own. The community wiki names an "organ-like chord" here.

### Comparison with the channel's other sounds

::sound analysis/node-page/melody.mp3 | NODE's melody

| Test | Result |
| --- | --- |
| One recording, at 1/4 to 4 times the speed, forward or backward | Not found. NODE's sounds, and those of PORT, COEF, DIFF, GEN, NEO and FORM, reach a [[words#term-match-correlation-or-likeness|likeness]] of 0.19 at most, no more than unrelated sounds (0.19 to 0.26) |
| Common notes | None at the same speed, because NODE is tuned a third of a semitone lower. Shared notes would prove little: two major keys in one tuning share two or more, on average four |
| Common beat | Undecided. NODE's beat was measured only as 0.31 to 0.41 seconds |

The comparison has limits. NODE's melody, laid into RUN by this project as a control, was found at equal loudness and missed at half. A fainter copy, or another performance, would be missed. Of long videos, 7 to 12 minutes were compared. [[sern|SERN]] and [[zoro|ZORO]] are lost.

## The picture

::image analysis/widths-and-delock/pictures/run-449.png | Picture reconstructed from RUN without the repeated frames, at its true size of 449 × 449

Without the repeats, a pixel most resembles the one 449 places later (correlation 0.46; at a typical distance 0.07), and 201,601 pixels fill 449 rows exactly. extra, of the community, had found 539 with the repeats.

Fine, hair-like lines cover a gray ground with a dark ring. What this represents is unknown.

::composite one-offs/run@538.8 | RUN with the repeats, 538.8 frames to a row. At 539, the nearest whole number, the picture leans by 90 columns from top to bottom

::cloud one-offs/run | The colors of RUN as points in space, in views chosen by Lukidot. The community wiki compares the tip to [[lock|LOCK's]] | From the side @2.36,0.96 | From the end @2.36,-0.615

<details class="data" markdown="1"><summary>A comparison with a crater</summary>

The community wiki compares it with a gravity map of the Chicxulub crater, and takes the title as a warning. No measurement supports this.

::image Panhandles.png | RUN, widened by its repeated frames (top), and the crater with north to the right (bottom)

</details>

## The sound

| Time | Content |
|---|---|
| [0:00.2 to 0:01.2](/wiki/sound-viewer#one-offs/run&t=0&s=1.4&f=0-4000) | The [[handshake|handshake]], a buzz found in many of the videos |
| [0:10.0 to 2:25.4](/wiki/sound-viewer#one-offs/run&t=10&s=136&f=0-12000) | Loud noise: [[test-log-soundtracks#do-run-port-and-node-hold-an-inverted-echo|an overloaded echo, inverted at each return]] (proven)[@4]. It returns inverted after 0.376 to 0.378 seconds, and the right way up after about 0.75. mnat found the inversion and its rule: the sound is held in steps whose rate changes, and the delay is always rounded up to whole steps. [Chords](#chords) from 0:48.7 to the end |
| Rest | Silence |

### Source of the handshake

The handshake was very likely taken from YouTube's copy of [[zufcho|ZUFCHO]], a video of March 2016. YouTube's compression rounds sounds to fixed steps, and sounds made from the compressed file lie on them.

::image analysis/run-page/walk/steps.png | Four handshakes against ZUFCHO's rounding steps, with an even spread as a dashed line. RUN's values gather on the steps, as in a copy that this project made from that file and compressed again

The first test, judged by the threshold set beforehand, could not decide. That threshold had been set with an undamaged copy. A comparison with copies damaged as much as RUN's, and a second test, were added afterward. Both point to ZUFCHO, and the certainty rests on them ([[test-log-soundtracks#were-runs-handshake-ddr-dones-and-twitters-voice-clips-made-from-youtube-copies|figures]])[@5]. Anyone could have saved ZUFCHO, so this does not show RUN's maker.
