---
title: CRIMP
family: Pulses, lines and noise
tags: [stacked frames, moving picture, text in the sound, found by the community, found by this project, first published by mnat]
summary: "A video of 90 seconds: white shapes flicker on black, with five pauses. The right channel of its sound spells the word LIST four times, and all its frames added together show a square emblem."
date: 2016-11-25
group: second
state: partly solved
shows: "A square emblem"
channel: "[[second-channel|Second channel]]"
length: "1:30"
sources: [CRIMP]
evidence:
  - checks/crimp/read_crimp.py | the program described on this page, which prints the letters
  - analysis/crimp-page/read_crimp.txt | its output
  - analysis/crimp-page/pauses.txt | the place in the word at every stop and start
  - analysis/crimp-page/picture_pauses.txt | the same for the picture
  - analysis/crimp-page/spot.txt | the flicker of CRIMP and that of RECOVER
  - analysis/crimp-page/figures.py | draws most of the figures
  - analysis/crimp-page/walk/check.txt | frames, repeats, left channel and pitches, measured again
  - analysis/crimp-page/walk/check2.txt | the emblem, and the picture across the pauses, pixel by pixel
  - analysis/crimp-page/walk/pictures.py | draws the six stretches and the repeat, and cuts the clip of the left channel
  - analysis/resting-low/crimp_near.txt | known bytes, compressed here, against CRIMP's heights
  - analysis/resting-low/crimp_low.txt | what could lie between the letters
  - analysis/resting-low/lead_check.txt | the second check, by ratios
  - analysis/mnat-repo/words/crimp_base.py | the resting height in YouTube's MP4 and WebM, and in a conversion of the WebM made by this project
  - analysis/mnat-repo/words/crimp_base.txt | its output, by stretch of the video
  - analysis/mnat-repo/words/crimp_control.txt | the same measurement on pulses with known bytes between them
  - analysis/mnat-repo/words/crimp_left.txt | the tones of the left channel
  - analysis/family-pages/family_checks.txt | frames, sound and silence
  - analysis/families/lock-links/crimp.txt | the comparison with DELOCK
---
CRIMP is a video of 90 seconds, posted on November 25, 2016. White shapes flicker on black in six stretches, with five black and silent pauses between them. All the frames laid over each other show a square emblem. The right channel, one of the two separate sounds of a stereo recording, spells the word **LIST** four times and then begins it again.

::video one-offs/crimp | The video CRIMP ([original link](https://youtu.be/Oh5MZWl2S8o)), whose sound is loud and harsh

::image crimp.n25.png | All frames of CRIMP laid over each other, by N25_CT13, a member of the community that studies these videos

## What is known

| Subject | Finding | Certainty |
| --- | --- | --- |
| Emblem | The frames added together show it | Proven. Meaning unknown[@1] |
| Right channel | 823 pulses at four heights, those of the letters L, I, S and T. Each letter lasts 50 pulses, the last one 23[@2] | Proven |
| Between the pulses | [Line ends](#between-the-pulses), the bytes 13 and 10 by turns, as after a line of text | Very likely[@5] |
| Source of the pulses | A text file, played at about 10,000 characters a second | Very likely |
| Pauses | After each pause the word and the picture continue from the point at which they stopped | Proven. Cause unknown[@8][@9][@12] |
| Left channel | A loud noise, cut off at the ends of the scale because it was [[dc-offset|made much too loud]] | Likely. Source unknown[@6] |
| First 19 frames | A flickering spot, which [[recover|RECOVER]] has too, in the same order of bright and dim | Proven. One shared source: very likely[@10] |
| Emblem as the middle of [[delock|DELOCK]] | The fit is no better than chance | Not supported[@11] |
| Meaning of the word | No statement by the creator is known | Unknown |

## The picture

This project works from a saved copy of YouTube's compressed video, which has 2,700 frames of 50 × 50 pixels, 30 a second. A single frame shows a few lines or dots.

The emblem, first obtained by N25_CT13, is a thick square outline with a slanting band inside it and an upright bar at the right. To check it, this project added all the frames at 0.2 of their brightness, with sums above full white set to white, which gives a [[words#term-match-correlation-or-likeness|likeness]] of 0.87 to N25_CT13's picture[@1]. The same method later gave N25_CT13 a picture from [[rate|RATE]].

The six stretches show different amounts of the same figure:

::image analysis/crimp-page/walk/crimp-stretches.png | The frames of each of the six stretches laid over each other. The fourth stretch holds little more than one dot

Within a stretch the picture repeats every 42 frames, or 1.4 seconds. When each stretch is compared with itself, moved by 5 to 99 frames, the likeness is 0.92 to 0.998 at 42 frames, and at most 0.60 at delays that are not multiples of 42.

::image analysis/crimp-page/walk/crimp-42.png | Five frames of the first stretch (top row), and the same five one and two rounds of 42 later (below). The numbers count the frames from 1

<details class="data" markdown="1"><summary>The community's sheet of all frames</summary>

The sheet has 42 frames to a row, so that equal frames stand below each other. It agrees with the saved video frame by frame, and has 11 more at the end, which are identical copies of the sheet's own first frame. Whether they come from the video or from the program that made the sheet is unknown.

::image Crimp_patterns.png | Sheet of all frames in order, from the community's page

</details>

## The word in the right channel <span id="the-word-list"></span>

::sound analysis/crimp-page/change-of-letter.mp3 | The right channel alone, from 0:04.7 to 0:08.7, made quieter by this project. After two seconds the letter changes from I to S. The pulses, measured from their low part, then become one sixth higher, a slight increase in loudness

### From pulse to letter

A computer stores each letter as a number from 0 to 255, called a **byte**. In ASCII, the common code for letters, I is 73, L is 76, S is 83 and T is 84. A sound can be stored in the same way, with one byte for each height of the wave and silence at 128. [[text-in-sound|Text opened as sound]] therefore becomes a wave at the heights of its letters. If heights are given from −1 to 1, the rule is:

> byte = height × 128 + 128

CRIMP's right channel is a row of pulses. One begins every 60 milliseconds, stays high for 20 and low for 40. Both parts lie below silence, the low part at about 11 on the scale of bytes and the high part at 73 to 84:

::image analysis/crimp-page/crimp-pulses.png | Three pulses of I and two of S. The dashed lines mark the numbers of the two letters. [The same moment in the sound viewer](/wiki/sound-viewer#one-offs/crimp&t=6.485&s=0.28&ch=r&f=0-8000)

As a worked example, the first three pulses in the drawing belong to the second group of 50 in the video. The middle height of the group is −0.431, and −0.431 × 128 + 128 = 72.8, which is nearest to 73, the letter I. The next group is at −0.353, which gives 82.8, nearest to 83, the letter S.

### All 823 pulses

A short program does this for the whole channel without being told the word, the number of letters, or how long a letter lasts:

1. The right channel is taken alone, at 44,100 heights a second, and changed to the scale of bytes.
2. Silence is cut out: every part that stays within 30 of the value 128 for more than 10 milliseconds.
3. Every part above 45 that lasts more than 10 milliseconds is a pulse. Its height is the median, or middle value, of its central half.
4. Every group length from 10 to 100 pulses is tried. The groups are counted from the first pulse, and the last one may be shorter. In groups of 50 a pulse differs from the median of its group by 0.19 on average. In groups of 49 or 51 it differs by 1.08, and with the pulses in random order by at least 3.58.
5. The middle height of each group is rounded and looked up in ASCII.

The result is `LISTLISTLISTLISTL`[@2]:

::image analysis/crimp-page/crimp-word.png | The word in the right channel, with one dot for each pulse and the pauses taken out. The orange lines are the numbers of the letters. Most dots lie slightly below them, because the sound is compressed

The command is `python3 read_crimp.py ♐CRIMP-Oh5MZWl2S8o.webm`. It needs ffmpeg, numpy and [[downloading|a copy of the video]].

::evidence checks/crimp/read_crimp.py | the program

<details class="data" markdown="1"><summary>The program's output: height and letter of all 17 groups</summary>

```
823 pulses; from one to the next 59.95 to 60.02 ms, middle 60.00
pulses to a letter: 50 | mean distance from the middle: {49: 1.08, 50: 0.19, 51: 1.08}
CONTROL, the same pulses in random order: 3.58 at the best of all lengths
letter  1: 50 pulses, height 75.77, byte 76, L
letter  2: 50 pulses, height 72.79, byte 73, I
letter  3: 50 pulses, height 82.78, byte 83, S
letter  4: 50 pulses, height 83.71, byte 84, T
letter  5: 50 pulses, height 75.76, byte 76, L
letter  6: 50 pulses, height 72.71, byte 73, I
letter  7: 50 pulses, height 82.85, byte 83, S
letter  8: 50 pulses, height 83.83, byte 84, T
letter  9: 50 pulses, height 75.80, byte 76, L
letter 10: 50 pulses, height 72.94, byte 73, I
letter 11: 50 pulses, height 82.63, byte 83, S
letter 12: 50 pulses, height 83.88, byte 84, T
letter 13: 50 pulses, height 75.78, byte 76, L
letter 14: 50 pulses, height 72.96, byte 73, I
letter 15: 50 pulses, height 82.63, byte 83, S
letter 16: 50 pulses, height 83.88, byte 84, T
letter 17: 23 pulses, height 75.78, byte 76, L
in order: LISTLISTLISTLISTL
```

</details>

The sound begins with the first pulse of an L, so the word is LIST and not ISTL, STLI or TLIS.

### Why the heights are slightly low

The groups are up to 0.4 below the whole numbers, because compression shifts the heights. To test this, [a program](/wiki/file/analysis/resting-low/crimp_near.py) made pulses from known bytes and compressed them in the format of the saved copy, Vorbis. The bytes of LIST then came out within 0.05 of CRIMP's heights, whereas every byte one higher or lower missed by at least 0.69[@3]. The four heights are therefore those of L, I, S and T, and of no neighboring byte, provided that the volume was not changed after the pulses were made. With a changed volume 52 strings of four capitals would fit, of which LIST is the one that needs no change.

<details class="data" markdown="1"><summary>How the four letters were tested <span id="fold-the-heights-after-compression-a-test-by-ratios-and-the-compa"></span></summary>

The column for CRIMP gives the middle height of all pulses of a letter.

| Letter | Byte | In CRIMP | Same byte, compressed here | One byte lower | One byte higher |
| --- | --- | --- | --- | --- | --- |
| L | 76 | 75.80 | 75.81 | 74.33 | 76.54 |
| I | 73 | 72.90 | 72.95 | 71.54 | 73.68 |
| S | 83 | 82.66 | 82.62 | 81.97 | 83.88 |
| T | 84 | 83.84 | 83.89 | 82.62 | 84.65 |

[A second program](/wiki/file/analysis/resting-low/lead_check.py) used only ratios, which no change of volume can alter: the distances of I and S from L, each divided by the distance from L to T. For the bytes of LIST these are −3 ÷ 8 = −0.375 and 7 ÷ 8 = 0.875, and the measured values are −0.370 and 0.861. By the ratios alone, 52 of the 439,400 strings of four capitals whose first and last letters differ fit as well, so that the heights themselves are needed to single out LIST.

Of 2,916 words of four letters in an English spelling dictionary, LIST is the nearest. Its worst letter is 0.34 from the measured height, against 0.84 for the next word, KISS. The random heights of the test described below lay between 65 and 90.

</details>

### Alternative explanations <span id="rival-explanation"></span>

A tone generator set to four loudnesses could make the same kind of pulse, but its heights need not be whole bytes, capital letters or a word. Four heights drawn at random come as near to some English word as these do in 0.4% of tries, or once in 250. The word was first noticed by eye, and this test was made afterward. The agreement of the heights with whole bytes does not depend on it.

A generator set on purpose to the numbers of the letters would give the same sound as a list of bytes. The word would then be the same and only its source would differ, although the [height between the pulses](#between-the-pulses) speaks against a generator.

### Contents of the gaps between the pulses <span id="what-lies-between-the-pulses"></span><span id="between-the-pulses"></span>

The wave rests half way between two whole numbers, at 11.5[@5]. A single repeated byte cannot give that height, but the bytes 13 and 10 by turns, with which Windows ends a line of text, have the average 11.5. [mnat](https://github.com/MaheshNat/unfavorable-semicircle) published this reading on December 25, 2026 ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/main/findings/findings.jsonl), entry `crimp_repeats_list`)[@4], together with the word LIST, which this project had read on December 24. This project checked it on another copy of the video, an MP4 file from the Internet Archive's RAR collection:

| Sound | Letters L, I, S, T (76, 73, 83, 84) | Height between the pulses |
| --- | --- | --- |
| CRIMP, last stretch, MP4 copy | 76.06, 72.99, 83.03, 84.01 | 11.48 |
| Made here with 13 and 10 by turns | 76.06, 73.00, 83.03, 84.01 | 11.52 to 11.57 |
| Made here with 11 | 76.02, 73.00, 83.00, 84.01 | 11.02 |
| Made here with 12 | 76.02, 73.00, 83.00, 84.01 | 12.01 |

The three sounds made here were stored in the same format, AAC at 96 kbit/s, beside CRIMP's own left channel. In the last four of the six stretches CRIMP rests at 11.47 to 11.49[@5]. In the first two it rests at 11.32 to 11.33, where the letters are up to 0.6 off as well.

Any two numbers with the average 11.5 fit equally, 11 and 12 among them. Line ends are the only such pair known from other videos, since [[clean#the-left-channel|CLEAN]], posted the day after, has them behind every character of a list. The order of the two bytes cannot be measured. The WebM copy used in the rest of this page rests at 10.8 to 10.9 and cannot distinguish 11, 11.5 and 12, because its compression moves low heights.

Two observations suggest that the pulses were a list of about 10,000 numbers a second. The heights are those of whole bytes, and the sound has a sharp upper limit of pitch, as a list of numbers does: its highest pitch is slightly under half its rate. In the right channel the power falls to about a fiftieth (17 decibels) at 4,800 Hz (vibrations a second)[@1]. Because the left channel has no such step there, the compression of the file did not cause it. A generator set to these heights, with a filter on the right channel, would give the same, but would have no reason to rest at 11.5. The list is therefore very likely and not proven. At this rate each pulse is one letter written 200 times, followed by 200 line ends.

Two other videos from the same YouTube channel, [[second-channel|the second]], play computer files at a steady rate. [[hull|HULL]] plays a file of the Unreal Engine 4 at 1,829.73 values a second, and [[broad|BROAD]] plays 4,419.19 a second, 64.8% of them from files of Microsoft Silverlight. CRIMP holds one repeated word, and whether somebody typed the text or a program wrote it is unknown.

<details class="data" markdown="1"><summary>The contents tried for the low part, in the WebM copy</summary>

The compression moves low heights in steps of about 1.5, so neighboring contents can give the same height. A content agrees if both halves of the low part, of 20 milliseconds each, come within 0.15 of CRIMP's.

| Content of the low part | Height after compression, first and second half | Agrees with 10.80 and 10.91 |
| --- | --- | --- |
| 13 and 10 by turns, 10,000 values a second | 10.83 and 10.85 | Yes |
| A constant 11, 11.5 or 12 | 10.82 to 10.86 | Yes |
| 13 for 20 milliseconds, then 10 for 20 | 12.39 and 9.28 | No |
| A constant 10 or 13 | 9.28 and 12.40 | No |

The four letters LIST are also the label of a section inside WAV sound files. No evidence connects that with CRIMP.

</details>

## The left channel

::sound analysis/crimp-page/walk/left-channel.mp3 | The left channel alone, from 0:10 to 0:16, made quieter by this project. It stops at the first pause, after 4.2 seconds

The community describes a noise like a motor, with a click several times a second. While it sounds, the wave is near the lowest value 81% of the time and near the highest 16%. A sound made much too loud is cut off flat in this way at both ends of the scale. If it was centered on silence, both ends are usually reached about equally often, so this one was likely off-center as well. A computer file played much too loud would look the same.

The channel contains three steady rates. The noise has a tone of 45.2 Hz with its multiples[@6]. A knock returns every 526 milliseconds, 1.9 times a second, and from 1:16 on little else is left. A weaker rhythm of 16.68 a second is that of the right channel's pulses, one every 60 milliseconds[@6]. mnat published the same three rates and holds the channel to be a wave of pulses of changing width, without text. This project [measured the rates](/wiki/file/analysis/mnat-repo/words/crimp_left.txt), and did not test the explanation.

## Sound and picture together

In most videos of [[what-is-this|Unfavorable Semicircle]] the sound continues whatever the picture does, whereas in CRIMP both stop together, as the community had noted. All 861 frames that are not black lie inside the six stretches of sound[@7]. mnat published this on December 25, 2026, and [[test-log-files#do-the-entries-of-mnats-list-that-nobody-had-looked-at-hold|this project confirmed it]]:

::image analysis/crimp-page/crimp-together.png | Change of the picture from frame to frame (top), and the left and right channels of the sound (below). In the third, fourth and last stretch the picture is almost black

The word continues where it stopped. The first pause cuts a pulse in two, which is 12 milliseconds old at the stop, and the missing 8 follow nine seconds later:

::image analysis/crimp-page/crimp-pause.png | The right channel at the end of the first stretch (left) and at the start of the second (right). Silence is at 128

The word lasts 200 pulses. At all five pauses its place at the new start equals its place at the stop, within 0.001 of a pulse[@8]. If the sound had run on unheard, the place would have moved by 59 to 151 pulses. If it had begun again, each stretch would start with a new L.

The picture does the same. The round of 42 frames in one stretch was compared with the round in the next, at each of the 42 possible delays[@9]. With the pauses taken out, a delay of zero fits best at all five pauses[@9]. If every delay were equally probable, this would happen once in 42 tries for one pause, and once in about 131 million for all five. The result is the same for [the amount of change](/wiki/file/analysis/crimp-page/picture_pauses.py) from frame to frame and for [the pixels themselves](/wiki/file/analysis/crimp-page/walk/check2.py). By the pixels the fourth pause is nearly a tie, because the stretch before it is almost black.

The pauses last 271, 271, 114, 107 and 263 frames of the picture, to within a hundredth of a frame. Two explanations predict this, and the saved copy cannot decide between them:

- A continuous film with its sound was cut at five places afterward, and black silence was put in.
- The program that produced sound and picture was halted and started again, while the recording of its output ran on in black and silence.

A film that ran on while sound and picture were switched off is excluded. The loss of a piece of film during a pause is excluded as well, unless the piece lasted a multiple of 84 seconds, since only then are the word, which lasts 12 seconds, and the picture, which repeats after 1.4, both back at the same place.

<details class="data" markdown="1"><summary>The six stretches: times, and the place in the word at each start and stop</summary>

The place counts pulses from the start of an L: L is 0 to 50, I 50 to 100, S 100 to 150 and T 150 to 200. [A second program](/wiki/file/analysis/crimp-page/lead_check.py), which fits each stretch by itself, gives the same places within 0.1 of a pulse.

| Stretch | Sound, seconds | Place at start | Place at stop | Place at the next start if the sound had run on |
| --- | --- | --- | --- | --- |
| 1 | 0.676 to 14.188 | 0.001, L | 25.200, L | 175.757 |
| 2 | 23.221 to 33.221 | 25.201, L | 191.867, T | 142.423 |
| 3 | 42.255 to 46.188 | 191.867, T | 57.423, I | 120.756 |
| 4 | 49.988 to 55.788 | 57.423, I | 154.089, T | 13.534 |
| 5 | 59.355 to 66.721 | 154.090, T | 76.867, I | 22.978 |
| 6 | 75.488 to 84.255 | 76.867, I | 22.978, L | |

</details>

## Relation to RECOVER <span id="a-pair-with-recover"></span>

[[recover|RECOVER]], posted on September 23, 2016, contains the flickering spot with which CRIMP begins. N25_CT13 noticed the flicker and that the same pixels light up. This project compared the frames:

::image analysis/crimp-page/flicker.png | Six of the frames of CRIMP (top) and of RECOVER (bottom), enlarged. The numbers count the frames of each video from 1. The outermost pixels of RECOVER, whose frame is 52 × 52, are left out

CRIMP's first 20 frames, 19 with the spot and one black, where RECOVER still has the spot, were laid over every run of 20 frames in RECOVER. At 4.00 seconds [the likeness is 0.905](/wiki/file/analysis/crimp-page/spot.py), and at any other start at most 0.314[@10]. The bright and dim frames follow in the same order, which a similar effect made separately would hardly repeat. The spot very likely has one source: the same piece of film, or the same program run twice. Its origin is unknown.

::image analysis/flicker/left-channel.png | The left channel under the flicker in CRIMP and RECOVER. The steps come at the same moments

The quiet sound under the spot is shared too: in both videos the left channel rises in the same unequal steps, at the same volume. From 0.10 to 0.63 seconds [[test-log-pictures#is-the-flicker-of-crimp-and-recover-in-any-other-video|the likeness is 0.915]], and played backward or upside down at most 0.47. No other soundtrack held has these steps in a quiet part, and none of 338 other long videos and 22,732 Twitter clips has the spot.

To crimp is to squeeze, and to recover is to return to normal. The community suggested that the names are a pair, like [[lock]], [[delock]] and [[relock]]. No statement by the creator says so.

## Comparison with DELOCK

Lukidot, another member of the community, placed the emblem over the center of [[delock]]'s grid, where it appears to fit:

::image crimp_delock.webp | The emblem of CRIMP laid on the middle of a frame of DELOCK, between the white lines of its grid. Made by Lukidot

This project measured the fit, with rules written beforehand. At Lukidot's place and size the likeness is 0.105, and the best place and size anywhere give 0.403[@11]. In the same search with 70 other pictures, 23 fitted DELOCK at least as well as CRIMP's best[@11]. CRIMP is not counted in the [[lock-family|LOCK family]]. A match of only a few chosen lines would escape [[test-log-pictures#does-crimp-fit-the-middle-of-delock|this test]].

## Other observations of the community

- Lukidot heard a slowed copy of CRIMP's sound in [[sn-brother|⊕BROTHER]] 2, from about 2:30. [[test-log-soundtracks#is-crimp-slowed-down-in-brother-2|A search at up to 64 times slower]] did not find one. A copy slowed by about 20 times or more with its pitch kept could have been missed.
- Lukidot plotted the colors of the frames in 3D. Because they are nearly all gray, they form a line:

::cloud one-offs/crimp

## Open questions <span id="what-is-unknown"></span>

- The source of the left channel is unknown. Its first 0.6 seconds, before the loud noise, [[test-log-pictures#is-the-flicker-of-crimp-and-recover-in-any-other-video|are also in RECOVER]]. Whether it continues after a pause as the right one does was not examined.
- The cause of the pauses is unknown. A version without pauses would decide it.
- The meaning of the word and of the emblem is unknown, and no source picture has been found.

The test log has the full record of [[test-log-files#are-the-sounds-that-rest-at-the-lowest-value-computer-files|the tests on the right channel]] and of [[test-log-files#does-crimps-word-go-on-after-a-pause-and-is-its-flicker-in-recover|those on the pauses and the flicker]].

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- The page said until December 25, 2026, that the saved copy cannot show whether a constant value or line ends lie between the pulses. This holds for the WebM copy, whereas the MP4 copy shows a height of 11.5.
- The source was at first called likely a text with one letter to a line. The simplest text of that form does not fit: each letter is written 200 times, and the line ends follow together.
- RECOVER's flicker was placed at about three seconds. It is at 4.00 seconds.
- The picture was called still during the pauses. It is black.
- The page said that 576 frames differ from the frame before. In 1,340 frames at least one pixel changes. In 576 the average change of all pixels is more than one step of 255.
- The community's sheet was said to show all the frames. It has 11 more than the saved video.
- The community's page gives a length of 1:34. The saved video lasts 1:30.

</details>
