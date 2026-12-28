---
title: LOCK's soundtrack
names: ["hearthstone#the-hearthstone-icon", "doom 3#the-program-of-doom-3", "doom#the-program-of-doom-3"]
finds: [hearthstone, doom 3, doom]
family: LOCK and its relatives
also: {sound: }
tags: [speech, voice says letters or numbers, computer file as sound, game file, found by the community, found by this project, first published by mnat]
summary: "The sound of the video LOCK in detail. The left channel is very likely two program files, `Hearthstone.exe` and `DOOM3.exe`, played backward at the same time. The right channel is very likely a third file, not identified. A voice spells the title from 0:27, over another sound of unknown source."
date: 2015-07-18
channel: "[[first-channel|First channel]]"
length: "27:24"
sources: [LOCK, Hearthstone]
evidence:
  - analysis/lock-sound-page/second | the piece at 2:10, the loudness of both sides, the places of Doom 3's pictures
  - analysis/lock-sound-page/walk | the icon's colors, the break at the voice, the experiment on compression
  - analysis/lock-page/icon.txt | the icon in the sound compared with the real one and 121 others
  - analysis/lock-ico | the search for the version of Hearthstone's program, with addresses and checksums
  - analysis/lock-icons | the search for the cube, wheel and star, and for Doom 3's program
  - analysis/family-pages/read_lock_icon.py | draws the nine icons from the video alone
  - analysis/lock-under-voice | the sound between the letters, against 30 controls
  - analysis/lock-under-speed | the tone beneath the voice, and the search at all speeds
  - analysis/lock-right/CHECKS.txt | the first search for the file on the right
  - analysis/lock-right2/CHECKS.txt | the second
  - analysis/mnat-repo/files/font.txt | the table of letters at 25:20
  - analysis/mnat-repo/files/end.txt | where the right channel stops
  - analysis/fresh-reader/lock_right_quiet.txt | the silent stretches of the right channel (program beside it)
  - analysis/fresh-reader/lock_by_hand.txt | figures of this page repeated from its words alone (program beside it)
---
[[lock|LOCK]] is a video whose frames are the pixels of a picture. Its sound is stereo. Only the voice is on both sides. Hearthstone and Doom 3, whose programs are very likely heard on the left, are computer games.

::sound analysis/lock-sound-page/walk/voice.mp3 | Both sides from 0:24 to 0:36, with the voice from 0:27 on. All clips on this page were made quieter by this project
::sound analysis/lock-sound-page/walk/left.mp3 | The left side, 10 seconds from 15:29, with both programs
::sound analysis/lock-sound-page/walk/right.mp3 | The right side, 15 seconds from 17:24, in which one short block of sound is repeated and now and then replaced. It is 18 decibels quieter here than in the video

<span id="certainty"></span>The table gives the main results, with the words of certainty used in [[how-this-project-works#degrees-of-certainty|their defined sense]].

| Statement | Certainty |
| --- | --- |
| The left side holds [Hearthstone's icon](#the-hearthstone-icon), at nine sizes | Proven. The large icon, 256 pixels wide, repeats every 256 places at a likeness of 0.83, and at 0.06 at most at other lengths. Each of the nine sizes lies at the time calculated[@2] from the first and [scores higher there than at any wrong place](#fold-the-time-and-score-of-each-size-and-two-facts-on-the-source) |
| It holds a part of [`Hearthstone.exe`](#the-program-of-hearthstone) | Very likely. The place of the icon in the file predicts which part of the program is heard at any other time. A later test missed both criteria set beforehand. [A joint test](#joint-test) met its criteria, but on passages that earlier tests had used[@3][@4] |
| The version is that of [May or June 2015](#the-version) | Very likely. The two cannot be told apart[@6] |
| It holds a part of [`DOOM3.exe`](#the-program-of-doom-3) | Very likely. The pictures in it give the time of every other part. The later test missed the same criteria. [A joint test](#joint-test) met its criteria, but its passages were not wholly unused. The exact version is open[@4][@7] |
| The voice was [cut into the finished sound](#the-shift) | Very likely[@10][@11] |
| [Another sound](#beneath-the-letters) lies beneath the letters | Proven. Its source is unknown[@12][@19] |
| The right side is [a file opened as telephone sound](#the-right-channel) (GSM) | Very likely[@13] |
| It is none of the [files compared](#files-compared) | Very likely. No match was found in four searches, the largest of 4,274 files[@13]. A mixture of two files would have been missed |
| Reason for playing files, and for the choice of these | Unknown |

## Contents from beginning to end <span id="what-is-heard-from-beginning-to-end"></span>

::image analysis/lock-sound-page/second/layers.png | Plan of the soundtrack. The address table is a list that a program needs when it is loaded

<span id="every-picture-reported"></span>

| Time | Left | Right |
| --- | --- | --- |
| 0:00 | Hearthstone's program: a buzz of 375 peaks a second, which is its icon, 256 pixels wide | Silent until 1.9 seconds, then a throbbing |
| 0:26.2 to 0:33.9 | The voice over a quieter sound | The voice over a pulsing tone |
| 0:33.9 | The icon again, to 2:56 | The throbbing again, with [13 silent stretches](#silent-stretches) |
| 1:36.9 | Doom 3's program joins in | |
| 2:59 to 6:11 | Eight smaller icons, 192 to 16 pixels | |
| 4:30.8, 5:17.7, 9:03.0 | Doom 3's icon at 16, 32 and 48 pixels, ten seconds each time | |
| 6:14.6 | Doom 3's color cube, 190 pixels | |
| 7:28.6 to 8:51.9 | Doom 3's color wheel, 202 pixels | |
| 8:52 to the end | Mostly tables and data, among them [a table of letters](#the-table-of-letters) at 25:19.9; code from about 27:05 | |
| 26:30.7 | | Silent from here on |
| 27:22.6 | Doom 3's program stops | |
| 27:23.9 | Hearthstone's program stops, 0.9 seconds before the video ends | |

::sound analysis/lock-sound-page/second/doom-begins.mp3 | The left side from 1:31. Doom 3's program is added to the buzz of the icon after six seconds
::sound analysis/lock-sound-page/second/end.mp3 | The left side from 27:16. Doom 3's program stops after 6.6 seconds, and Hearthstone's 1.3 seconds later

## From a file to a sound

A file is a list of **bytes**, numbers from 0 to 255. A digital sound is a list of heights of a wave, called **samples**. A sound program can [[audio-composites#how-a-file-becomes-sound|take each byte of any file for one height]]. The left side of LOCK is made in this way and then slowed, so that one byte is spread over 32 or more of the 48,000 samples in a second.

<span id="speeds"></span>

| | Hearthstone | Doom 3 |
| --- | --- | --- |
| Samples for each byte | 32 | 32.698 |
| Bytes a second | 1,500 | 1,468 |
| Size of the file, in bytes | 11,631,664 | 5,836,800 |
| Part played | 2.47 million, 21% | 2.41 million, 41% |
| Skipped at the end of the file | 395,000 bytes (3%) | None |

::image analysis/lock-sound-page/walk/share.png | The parts of the two files that are heard, drawn to scale. LOCK ends long before either is finished. In both, about 11,000 bytes of the part marked as heard are covered by the voice

The different speeds show that the two were prepared separately and then mixed. [[audio-composites#the-program-that-may-have-been-used|The program used]] is unknown. The pitch at which Hearthstone's part ends, 712 Hz, very likely [[test-log-files#do-brine-lock-and-the-fire-effect-end-where-audacitys-resampler-ends|identifies the method of slowing]] as that of the library libsoxr, which Audacity and other programs use. Doom 3's part ends lower than any of the 13 methods compared would give, for an unknown reason.

<span id="compression"></span>The bytes can be read only approximately, because slowing and YouTube's compression both change them. In [[test-log-files#how-much-of-a-file-survives-being-played-as-sound-and-compressed|an experiment of this project]], bytes made into sound at 32 samples each and compressed at LOCK's rate were read back with a [[words#term-match-correlation-or-likeness|likeness]] (here and below the correlation) of 0.98, but only 7% were exact. A program is therefore recognized by laying a genuine copy beside the sound, and cannot be restored from the video. Much of the loss comes from the slowing: with another program file, `jfxwebkit.dll`, 22% of the bytes were exact, and only 37% before any compression.

## The Hearthstone icon

[[lock#a-picture-in-the-left-channel|LOCK's page]] draws the icon in gray from the peaks of the wave, but its colors can be read as well. In a Windows icon each pixel is four bytes, for blue, green, red and opacity (called alpha), the last of which is 255 where the picture is solid, and the rows are stored from the bottom up. Played backward, the opacity comes first and blue last, and the rows run from the top down, but each from right to left.

1. **Take the average of every 32 samples.** Each average is one byte, and four are one pixel. The start, sample 58,480 (1.218 seconds), was found by laying the genuine icon along the sound. It holds for everything after the voice; the rows before it [come slightly late](#the-shift).
2. **Subtract the opacity from the three colors of its pixel.** The soundtrack has lost its very low tones, so its middle line wanders. The opacity, known to be 255, serves as the level from which the colors are measured.
3. **Put 256 pixels in a row, and exchange left and right.** The row length is measured from the sound alone: the highest of every 128 samples resembles the one 256 places later [at 0.83](/wiki/file/analysis/fresh-reader/lock_by_hand.txt), and at lengths more than ten away the best is 0.06.

::image analysis/lock-sound-page/walk/wave-to-pixels.png | The steps on real sound, for five pixels at 1:09.976, from row 100 of the icon. The white line is the wave, and the orange frame marks the five pixels in their row

::image analysis/lock-sound-page/walk/icon-parts.png | The icon as read from the first 176 seconds of the sound. The colors are too red, because each byte is blurred into its neighbors and green suffers most

The clear part, rows 70 to 144, identifies the icon. Compared with the genuine one, as used on the iPhone in 2015, red, green and blue agree at 0.87, 0.86 and 0.91, and the three together at 0.83, against at most 0.30 in 208 wrong places[@1].

`python3 lock_icon_short.py ♐LOCK.mkv` draws this picture. It needs [[repeat#requirements|Python with numpy, and ffmpeg]], and [[downloading|LOCK as a file]] of 43 MB.

::data analysis/lock-sound-page/walk/lock_icon_short.py | The program `lock_icon_short.py`

<span id="nine-sizes"></span>A Windows icon holds the same picture at several sizes, one after another, so that the time of each can be calculated from the first. Nine were found at the calculated times, down to 16 × 16 pixels at 6:10[@2]. [[repeat#an-icon-from-sound|A longer program]] draws them all:

::image analysis/repeat/icons.png | The nine sizes of the icon at the calculated places. The bands and streaks are the two programs' other contents

<details class="data" markdown="1"><summary>How well each size of the icon fits, and where the icon comes from <span id="fold-the-time-and-score-of-each-size-and-two-facts-on-the-source"></span><span id="the-reading-in-colour"></span></summary>

| Pixels | Starts, seconds | Ends, seconds | Likeness to the real icon | Best score at a wrong place |
| --- | --- | --- | --- | --- |
| 256 × 256 | 1.22 | 175.98 | 0.69 | 0.62 |
| 192 × 192 | 179.08 | 277.38 | 0.80 | 0.71 |
| 128 × 128 | 278.78 | 322.47 | 0.58 | 0.47 |
| 96 × 96 | 323.26 | 347.84 | 0.55 | 0.41 |
| 64 × 64 | 348.20 | 359.13 | 0.67 | 0.45 |
| 48 × 48 | 359.41 | 365.55 | 0.75 | 0.44 |
| 32 × 32 | 365.67 | 368.40 | 0.75 | 0.57 |
| 24 × 24 | 368.49 | 370.02 | 0.83 | 0.63 |
| 16 × 16 | 370.09 | 370.78 | 0.86 | 0.54 |

The likeness is that of the difference between red and blue over the whole picture, and is therefore lower than the 0.83 above. Wrong places lie up to 40 pixels to either side. They score well too, because the icon looks much the same when it is moved a little, so the place is stronger evidence than the score. For the four small sizes, seven sizes were tried at each step; the wrong ones scored at most 0.11.

::image analysis/lock-page/hearthstone-icons.png | Three of the nine icons as read from LOCK's sound, after Doom 3's program was subtracted (top), and the same icons in `Hearthstone.exe` (bottom)

[[test-log-files#can-locks-hearthstone-icon-be-read-in-colour|The icon is not stored as a negative]], although the first pictures from the sound looked like one.

The source is not the iPhone picture itself, which has dark brown corners. In LOCK the corners are fully transparent, as they are in `Hearthstone.exe`, which holds exactly these nine sizes, uncompressed and in the same order.

</details>

## The program of Hearthstone

An icon could have been a file of its own. If the whole program is played, however, the place of the icon determines the byte heard at any other time. <span id="worked-example"></span>For the four seconds from 15:29 (929 seconds):

- The icon ends at byte 11,234,624 of the program. Played backward, this byte comes first, at sample 58,480, which is 58,480 ÷ 32 = 1,827 bytes after the start of LOCK. So 0:00 would be byte 11,234,624 + 1,827 = 11,236,451[@3].
- In 929 seconds 929 × 1,500 = 1,393,500 bytes go by, and four seconds hold 6,000. Played backward, the piece must begin at byte 11,236,451 − 1,393,500 − 6,000 = **9,836,951**.
- The bytes of the sound are averages of 32 samples, counted from sample 58,480, so the first one begins at sample 44,592,016 and not at 929 seconds exactly. From sound and program alike, the slow changes are removed: each value is reduced by the average of the nine around it.
- The 6,000 averages were compared with every place in the program. The best is byte **9,836,951**, at 0.88[@3], and the best anywhere else is 0.21. With the piece not reversed the best is 0.08[@3]. Half a byte off, the piece scores 0.59 at the same place.

This part of the program is a table without pictures, so that nothing would be found if only the icon were played.

<span id="pieces-from-the-whole-video"></span>The same holds for the whole video. Of [[test-log-files#do-pieces-of-locks-sound-lie-where-they-should-in-both-programs|40 such pieces]], one every 40 seconds from 0:50, 38 fit best within one byte of the calculated place[@4]. The two others lie inside the largest icon, where neighboring rows are so alike that many places fit equally well. The direction is shown by the 31 pieces after the icons, each of which fits better reversed than not. Inside the icons both ways fit about equally.

::image analysis/lock-page/places.png | The place where each of the 40 pieces fits best in each program. The gray line was calculated beforehand

The alternative explanation is another program with the same data. `Hearthstone.exe` is the standard player of the game engine Unity under another name, so other games share much of it, but they would not hold Hearthstone's icon at the right distance from the rest. [[words#term-mnat|mnat]], a community member who works separately, [compared the plain player](https://github.com/MaheshNat/unfavorable-semicircle) and published the result on December 24, 2026, with the counts a day later. Version 4.6.5f1 fits in 438 of 442 pieces, and other versions in 259 at most[@5]. This project holds only version 4.6.5f1, and [[test-log-files#is-unitys-player-in-locks-left-side|confirmed its fit]] with 457 of 465 pieces between 6:12 and 27:23.

### The version

This project rebuilt the versions of 2013 to 2015 from the publisher's updates. The part in LOCK was cut into 602 pieces of 4,096 bytes, and each was sought up to 400 bytes to either side of its calculated place. In the versions of May 13 and June 12, 2015, 598 were found, 586 of them (98%) exactly there[@6]. In the versions before and after, only 29% and 32% of the pieces found lie at the calculated place, because parts of the program had moved[@6]. The next update came on July 22, four days after LOCK, so this was very likely the current program.

<details class="data" markdown="1"><summary>How the version of the program was determined <span id="fold-the-comparison-of-versions-as-a-drawing-a-second-search-and"></span></summary>

::image analysis/lock-page/hearthstone-places.png | Distance of each piece of the program from its calculated place, in three versions. Only that of May and June 2015 (blue) stays at zero to the end. Its first points lie before [the break at the voice](#the-shift), and two near minute 9 lie in a table that repeats itself

[[test-log-files#which-file-is-the-hearthstone-icon-in-locks-sound|A second search]] did not use the icon. All of its 20 pieces lie backward on one line, exact to the byte. In one control, which failed, the icon was laid on the sound upside down and still scored two thirds of the true value, so that the score of the icon alone is weak evidence.

</details>

## The program of Doom 3

Doom 3's program was found through three other pictures in the sound: a color cube, a color wheel and the game's icon, a star in a ring. [[lock#the-program-of-doom-3|LOCK's page]] shows them beside the originals. They give the speed: a row of the cube has 190 pixels of 3 bytes, filled up by Windows to a multiple of 4, which makes 572 bytes, and lasts 18,703 samples, so that a byte lasts 32.70. The wheel gives 32.70 as well, and the star 32.69.

From the pictures, the last byte of the program falls at 2.64 seconds. A stretch of *L* bytes beginning at byte *p* must then be heard at 2.64 + (5,836,800 − *p* − *L*) × 32.698 ÷ 48,000 seconds. For an accuracy of one byte the exact length of 32.697826 samples is needed; the rounded one is 13 bytes off after 27 minutes.

::image analysis/lock-page/lock-bytes-to-wave.png | 60 bytes of `DOOM3.exe` (top), the same without their slow changes (middle), and LOCK's sound at the calculated time (bottom). The whole stretch of 20,000 bytes matches at 0.84, and at most 0.09 anywhere else

- **From the program to the sound.** Of 40 stretches of 20,000 bytes, each compared with the whole of LOCK, 33 fit best within a second of the calculated time, where chance would place about one in 800[@7].
- **From the sound to the program.** Of the 40 pieces of sound used for Hearthstone, 29 fit best, reversed, within one byte of the calculated place[@4].
- <span id="pieces-not-found"></span><span id="seven-not-found"></span>**Pieces not found.** Of the 7 stretches and 11 pieces that failed, 14 consist mostly of zeros, which make almost no sound, and three lie in the cube or the wheel, whose rows are nearly alike. The last, at 2:10, was covered by Hearthstone's icon. [[test-log-files#is-doom-3s-program-under-hearthstones-icon-at-210-in-lock|With Hearthstone's program subtracted from the sound]], it fits best at exactly the calculated byte, at 0.27, and at most 0.13 elsewhere[@8].
- **The beginning.** The last 138,322 bytes of the program are zeros, so it should be silent until 1:36.9[@3]. The left side changes at 1:36.8[@3].
- **The end.** [[test-log-files#where-does-doom-3s-program-end-in-lock|The program stops]] in the middle of its code[@9].

[[test-log-files#where-do-locks-cube-ball-and-star-come-from|The first search]], by another method, gave the same result: 81% of the expected slices lay on one line, and none from the part that is not played. The alternative explanation is the game's separate server program, `DOOM3Ded.exe`, which shares data with `DOOM3.exe`. Eight of its stretches were sought, and none lay at its calculated time. The copy of `DOOM3.exe` used is version 1.3.1. Versions 1.1 and 1.3 could not be opened, and may be nearly identical.

### A later test of both programs <span id="random-passages"></span>

In [[test-log-files#do-seven-main-results-survive-an-attempt-to-refute-them|a later test with 80 passages of each program at random places]], neither of the two criteria set beforehand was met:

- **Passages on one line.** At least 70% was required of the passages that are not nearly constant. The result was 66% for Doom 3, and 63% and 77% for Hearthstone in two draws. Of the 21 passages of Doom 3 off the line, 19 fit on it as well, because they repeat within the file. Those of Hearthstone are not all explained.
- **Other programs and versions.** Under 5% was required, and 12 to 31% was found.

<span id="joint-test"></span>[[test-log-files#are-both-programs-in-locks-left-side-when-they-are-tested-together|A joint test]] of December 26, 2026 removed the main weakness of that test, which had taken each program alone although the two sounds overlap. It asked how much of the sound each program explains beyond the other, in 80 passages of one second. The criterion, 90% of the passages in which the program should supply at least 5% of the power, was set from mixtures of other programs made for the purpose. `DOOM3.exe` was found in 50 of 50 passages and `Hearthstone.exe` in 80 of 80. Seven other programs together were found in 1 of 453 and 2 of 479 comparisons.

Both programs remain graded very likely, because [[how-this-project-works#degrees-of-certainty|the grade proven]] requires data not used before, and almost none is left. Every passage had already been compared with `Hearthstone.exe`, and nearly all had entered an average over the whole sound for `DOOM3.exe`. After 6:11 the joint test cannot tell `Hearthstone.exe` from the plain player of its engine, because the two files are almost identical there. In 28 passages before that time, all used by earlier tests, `Hearthstone.exe` was found 28 times and the player twice.

<span id="no-others"></span>While the nine icons play, the two programs together explain 83 to 94% of the variation of the sound. The rest was not examined, and a weak third sound could hide there.

## The voice and the sound beneath it <span id="the-shift"></span><span id="the-shift-near-the-voice"></span>

[[unknown-voice|The usual voice]] says L, O, C and K at about 27.3, 29.3, 31.2 and 33.2 seconds. The letters are the L, O, C and K clips of the [[original-series|original series]], laid end to end: they agree with those clips at 0.92 to 0.94, and with the best other character at 0.62 to 0.71.

The voice was very likely cut into the finished sound. [[test-log-files#was-the-voice-in-lock-cut-into-the-finished-sound|Both sides break off together]] at 26.2 seconds and return at about 33.9[@10]. In between, neither Hearthstone's icon nor the throbbing on the right is found, not even in the pauses between the letters. If the voice had been laid over a sound that went on, both would return there.

Before the break the program on the left runs 223 bytes, or 0.149 seconds, later than after it[@11]. The first byte of the icon is therefore really heard at 1.37 seconds, not at 1.22, and in the picture above the top of the icon is moved sideways by nearly 56 pixels and has wrong colors[@11].

The voice very likely took the place of an equal length of sound: the four clips last 7.830 seconds, and the break of 7.680 seconds with the 0.149 by which the program jumps ahead makes 7.829. About 0.15 seconds of the voice were therefore lost, likely at the end of the K clip.

### The sound beneath the letters <span id="beneath-the-letters"></span>

[[test-log-files#what-lies-beneath-the-voice-in-lock|Another sound]] is proven to lie beneath the letters, on both sides[@12]:

::sound analysis/lock-sound-page/second/pauses.mp3 | The four pauses of the voice, both sides, joined by this project: 4 seconds from between 0:26 and 0:33

::image analysis/lock-under-voice/beneath-the-letters.png | Loudness of both sides from 0:25 to 0:35, for LOCK (orange) and for the same voice clips alone (blue). Between the letters LOCK does not fall silent

- **Background of the clips.** This is excluded. When the clips were laid into LOCK's own sound at 30 other places and compressed again, their background was at least 27 decibels quieter in every range below 700 Hz.
- **Right side.** The sound is proven to be a steady tone of 58.1 Hz, switched on and off about four times a second. The switching lasts about 11,817 samples, and one block of the throbbing outside the break 11,815.4, so a connection is possible, although the content differs from those blocks.
- **Left side.** The sound has a rhythm of 385.7 Hz, where the icon has 375.
- **Source.** [[test-log-files#is-the-sound-beneath-the-voice-in-lock-another-held-sound-at-another-speed|None was found]] in LOCK, in the two programs or in the searched part of the other held sounds, at any speed from one eighth to eight times, forward or backward. The best score was 0.63, where 0.7 was needed. The search is not complete, since it found only 15 of 20 known pieces hidden under the voice on each side.

::image analysis/lock-under-speed/pulses.png | The pulses beneath the voice compared with LOCK's own right side. Beneath the voice (top) they are 0.2409 or 0.2581 seconds apart, which is 14 or 15 waves. LOCK's own right side (middle) repeats every 0.2462 seconds. At the bottom the 13 whole pulses beneath the voice are laid on one another

## The right channel

The right side is a low, throbbing noise. It repeats every 0.246 seconds (11,815.4 samples) without any change, until another pattern or silence replaces the first at once:

::image analysis/lock-page/lock-right-blocks.png | Nine repeats from 20:53, in a row (top) and one below another (bottom). The new shape appears in the third

A file opened as GSM, a mobile-phone sound format, behaves in this way. GSM turns each 33 bytes into a block of 160 samples, and a valid piece of 33 bytes begins with the four bits 1101. libsndfile, a common library for reading sound files, plays the last valid block again when the next piece is not valid. In a file that is not sound, few pieces are valid:

::image analysis/lock-sound-page/walk/gsm-hold.png | The way in which GSM holds a block, drawn by this project and not measured from the video. [[lock#the-right-channel|LOCK's page]] shows 700 real blocks beside a known file treated in this way

- **Length.** If one repeat is one block, the sound was slowed to 160 ÷ 0.246 = 650 samples a second, and can hold no tone above 325 Hz. The right side does fade out there: against 280 to 300 Hz, it is 9 decibels weaker at 310 Hz, 15 at 320 and 19 at 330[@1].
- **Changes.** The file is likely not compressed. From 0:34 on the pattern changes 123 times in 6,541 blocks, or in 1.9% of them, whereas random or compressed bytes would give about 6.3% by chance. Stretches of known programs give 2.2% in the middle, though some almost 0 and some over 6%. A block counts as different if its likeness to the one before is under 0.7, or if sound begins or ends there; two silent blocks count as equal. This holds for 147 blocks, and where several in a row differ, they are counted as one change.
- <span id="silent-stretches"></span>**Silences.** The right side falls silent 13 times for a second or more between 4:52 and 25:03[@13]. These silences last 1.2 to 85.3 seconds, the longest from 6:31.5 to 7:56.8, and 274 seconds in all[@13]. [[test-log-files#do-the-silences-of-locks-right-channel-identify-the-file|The cause is very likely]] a valid piece that gives one unchanging height, held until the next valid piece. All 13 stand at the lowest height GSM can give[@13]. Such a height is inaudible, because the soundtrack has lost its very low tones. In `DOOM3.exe`, opened in the same way, 424 silences arise like this.
- **Click.** A regular click [[test-log-soundtracks#were-other-soundtracks-or-pictures-joined-from-numbered-files-in-the-wrong-order|returns every 3.2 seconds]], nearly always between 13:20 and 17:30. It does not come from the file, since it continues while one block of the file is held unchanged. Its source is unknown.
- **End.** After 26:30.7 the right side is silent for the last 54.0 seconds[@18]. This silence, like the first 1.9 seconds, stands at true zero and not at the lowest height as the other 13 do. The file therefore likely begins and ends there. Played forward it has about 213,250 bytes, 33 for each of 6,462 blocks. Played backward it has about 213,000 and up to 7,227 more, or more still if the sound was cut at its end. mnat [published this silence](https://github.com/MaheshNat/unfavorable-semicircle/blob/main/findings/findings.jsonl) on December 25, 2026, with 54.3 seconds and a file of 210,600 to 213,200 bytes, and this project measured it again.

<span id="fold-the-repeat-other-forms-of-gsm-and-season-15"></span>Other explanations are less likely. An ordinary loop would not change at irregular times and only at the edges of blocks. A program that switches between loops there, or another format with blocks of 160 samples, would look the same. A file is likelier, because the left side consists of files, and because a clip of [[season-15-files#one-file-both-ways|season 15]], posted a few weeks after LOCK, holds patterns in the same way and is proven to be a file. ([[test-log-files#are-forty-season-15-videos-locks-right-channel-at-full-speed|None of forty such clips]] holds the content of LOCK's right side.) GSM stored [[test-log-files#is-locks-right-channel-another-file-of-the-hearthstone-folder|in a WAV file]] is excluded, because it does not hold patterns. Proof would require the file itself.

### The search for the file <span id="files-compared"></span>

The places of the changes identify a file as a fingerprint would. Four searches of this project compared them with files, among them both games' programs and the larger files of the Hearthstone folder, and none matches. The score is 1 for a complete match.

| Search | Files | Best score | For comparison |
| --- | --- | --- | --- |
| [[test-log-files#which-file-is-locks-right-channel|First]][@14] | 2,748 | 0.27 | 0.5 had been set as the criterion |
| [[test-log-files#is-locks-right-channel-another-file-of-the-hearthstone-folder|Second]][@15] | 146 more | 0.19 | Files with their blocks shuffled reached 0.17. Of 30 stretches of known files, 28 were found, at 0.72 or more |
| [[test-log-files#do-other-sounds-play-files-of-shotcut-blui-or-epics-library|Third]] | 1,326 | 0.22 | |
| [[test-log-files#do-the-silences-of-locks-right-channel-identify-the-file|Fourth]], which compared the silences as well[@13] | 4,274, of 150,000 bytes and more | 0.49 | Shifted copies of LOCK's own list reached 0.54 |

Files under about 72,000 bytes, and in the fourth search under 150,000, were not tested, and two files mixed together, as on the left, would have been missed. mnat reports further searches without a match, one of them of 3,857 files (published on December 25, 2026; not checked here).

The citation of the first search does not name the program with its version or the checksums of the files, so its result rests on [[test-log-files#which-file-is-locks-right-channel|the test log]] alone.

## The order of discovery

| Date | Finding | By |
| --- | --- | --- |
| December 2023 | The first pictures made from soundtracks, beginning with LOCK's right side | N25_CT13 |
| February 2024 | The large icon named as Hearthstone's, and traced to the iPhone picture of April 2015 | Piecat, ShinyQuagsire |
| February 22, 2024 | The icon at two sizes, 128 and 64 pixels, with [the bytes at which they start and end](https://discord.com/channels/193619269794267137/1208897501101293589/1210160556325994506) | ShinyQuagsire |
| February 10, 2024 | The idea that the pictures lie in a program file | noxxy |
| Not recorded | The icon at 192 pixels | Dom |
| Not recorded | The cube and the wheel, which the community calls the ball | N25_CT13 |
| Not recorded | The star, and a gradient at 25:20 | N25_CT13, Dom |
| March 19, 2024 | That the Hearthstone picture is an icon embedded in the game's program files, and that others could be icons at several sizes | tukkek |
| June 2024 | The star named as Doom 3's icon | Fufeng Industries |
| November 2024 | GSM suggested for the right side | N25_CT13 |
| January 2025 | A small program opened as GSM and slowed sounds like the right side | Fufeng Industries |
| December 23, 2026 | Both programs identified, with the icon in color and at seven more sizes | This project |
| December 24, 2026 | Doom 3's program, Unity's or Hearthstone's icons and the table of letters, published | mnat |
| December 25, 2026 | The silence at the end of the right side, published | mnat |

Who first drew the left side so that the large icon appeared is not recorded.

<details class="data" markdown="1"><summary>The table of letters, and what the community drew from the sound <span id="fold-the-table-of-letters-the-first-drawings-and-the-community-s"></span></summary>

::image audio_composites_wave.png | The first picture from a soundtrack, made by N25_CT13 from LOCK's right side with one repeat to a row. Each band is one block of sound, repeated until the next

<span id="the-table-of-letters"></span>The gradient at 25:20 is a table from which Doom 3 draws letters (proven). mnat [published this](https://github.com/MaheshNat/unfavorable-semicircle/blob/main/findings/findings.jsonl), and separate code of this project confirms it[@16]. The table holds the 95 letters, digits and signs of an English keyboard as strokes: for each sign 112 numbers of four bytes, which give the points a pen would visit.

The table begins at byte 3,566,968 of `DOOM3.exe` and should be heard at 25:19.88. It fits the sound best at 25:19.87, at 0.59, and at most 0.22 elsewhere[@16]. Read forward it reaches 0.08[@16]. Another table with rows of 448 bytes would have the same rhythm, but the same 95 signs in another order reach only 0.18[@16].

::image analysis/lock-sound-page/second/letters-dark.png | The table of letters. The upper part shows it with one sign to a row, in LOCK's sound and in the file, and only the first 240 of 448 bytes are included. The lower part shows letters that this project drew from the table in the file. They cannot be seen in LOCK

::image audio_composites_doom.png | A comparison by tukkek. The upper row shows the star in LOCK's sound, which N25_CT13 took for an icon file because it repeats at several sizes. The lower row shows a more detailed Doom 3 emblem than the one in the program

::image audio_composites_LOCK_star_clean.png | The upper part of the Hearthstone icon as Dom cleaned it up, with the two halves lined up by hand

Dom noticed that the spikes of the left side point only upward, and that the line between them sinks as they grow. Other videos also have [[dc-offset|off-center sound]].

tukkek also saw letters in LOCK: As and Ds, a C and an F. The place is not recorded, so this could not be checked. The table above holds coordinates, not shapes, and does not explain them.

<span id="file-marks"></span>In April 2024 tukkek turned the left side into bits, one for every 100 samples, and found the marks with which files of six types begin, that of a UTF-32 text 65 times. [[test-log-files#do-the-file-marks-in-locks-sound-show-hidden-files|A repetition]] finds 75 of the 80 marks at the same place. They are no sign of files (proven for the marks), because patterns without a meaning are as frequent, a pure tone gives the same mark, and no mark lies at a file of its kind[@17].

::image audio_composites_text.png | The possible letters, as tukkek posted them

</details>

[[audio-composites|The page on files and pictures in sound]] lists all videos with files as sound.

## Open questions <span id="what-is-unknown"></span><span id="unknown-points"></span>

- **The file on the right.** It likely has [about 213,000 to 220,000 bytes](#silent-stretches), and its changes of block should agree with LOCK's at 0.5 or more.
- **The direction in which that file is played.** This project's test for it failed on a known file as well. mnat reports signs of forward (not checked here).
- **A third sound on the left.** Whether the left side holds [anything besides the two programs](#no-others) was not tested, and a weak sound is not excluded.

## Scripts

For the comparison with `Hearthstone.exe`, the program must be put together from four parts of the publisher's archives. Three checks need less: the program that [[repeat#an-icon-from-sound|draws the icon]] needs only LOCK (43 MB), and `lock_doom3.py` and `lock_letters.py` need LOCK and `DOOM3.exe` (5.8 MB), which one free installer contains.

The checks need `Hearthstone.exe` in build 9166 of June 12, 2015, and `DOOM3.exe` from id Software's official patch 1.3.1. The programs are only read, never run, and are not kept by this project. The [[test-log-files#which-file-is-the-hearthstone-icon-in-locks-sound|test log]] records each check.

<details class="data" markdown="1"><summary>Why the programs in the box give slightly different figures</summary>

- **The byte at 0:00.** The calculation above, like that of mnat, gives byte 11,236,451. `lock_hearthstone.py` gives 11,236,452, because it counts from 0 and names the end of the piece.
- **Doom 3.** The text above counts [29 of 40 pieces](#the-program-of-doom-3) in their places. `lock_shares.py` finds 28 of 40 pieces of its own choice on one line, and `lock_doom3.py`, which compares pairs of neighboring pieces, finds 14 of 20 pairs in their places.

</details>

<details class="data" markdown="1"><summary>How to obtain the two program files</summary>

**`DOOM3.exe`.** The installer `DOOM3-1.3.1.exe` is at [archive.org](https://archive.org/details/Doom_3_1.3.1). The free program [7-Zip](https://www.7-zip.org) unpacks it without running it:

```
7z e DOOM3-1.3.1.exe DOOM3.exe
```

**`Hearthstone.exe`.** The publisher's update server holds the program of an older build and three updates, each of which stores only the changes. `mpq_member.py` and `mpq_patch.py`, offered in the box "Check this page", take the four parts out of the archives, without fetching the rest, and put them together. The first needs `curl`:

```
A=http://dist.blizzard.com.edgesuite.net/hs-pod/beta/NA/4944.direct
python3 mpq_member.py $A/base-Win.MPQ Hearthstone.exe 4944.exe
python3 mpq_member.py $A/Updates/hs-0-8416-Win-final.MPQ Hearthstone.exe 8416.ptch
python3 mpq_member.py $A/Updates/hs-8416-8834-Win-final.MPQ Hearthstone.exe 8834.ptch
python3 mpq_member.py $A/Updates/hs-8834-9166-Win-final.MPQ Hearthstone.exe 9166.ptch
python3 mpq_patch.py 4944.exe 8416.ptch 8416.exe
python3 mpq_patch.py 8416.exe 8834.ptch 8834.exe
python3 mpq_patch.py 8834.exe 9166.ptch Hearthstone.exe
```

Each update carries the MD5 sums of the file before and after it, and `mpq_patch.py` stops if one of them differs. The result has 11,631,664 bytes, and its SHA-256 is given in the box.

</details>

<details class="data" markdown="1"><summary>Corrections to this page</summary>

All were made on December 25, 2026.

- **The certainty of the two programs.** They were graded proven, although [a later test](#random-passages) had missed both of its criteria. They are now graded very likely.

- **Pieces not found in Doom 3's program.** The page placed two pieces in the cube, of which one, at 7:30, lies in the wheel, and gave the piece at 2:10 as unexplained.
- **The file on the right.** The page required at least 220,000 bytes, because it overlooked the silence at the end, and later gave about 213,000 without mentioning the 13 earlier silences. The heights of the silences show that these belong to the file, and that the last likely does not.

</details>
