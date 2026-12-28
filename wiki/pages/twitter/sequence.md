---
title: The static says "sequence"
family: Clips of static
also: {sound: }
tags: [text in the sound, handshake, static, sound used again, chosen at random, found by the community, found by this project]
date: 2016-03-26
summary: "CAB and MUL replaced the voice with bursts of static. Read as binary, the bursts are letters. In the order of the sound files they spell \"sequence\" twice, and a random number generator selected one file for each clip."
sources: [CAB, MUL]
evidence:
  - analysis/mnat-round3/order19.txt | the order of the 19 files, found without the letters
  - analysis/mnat-round3/seq19.txt | the starting number of CAB
  - analysis/nil-seed/label_check.txt | every clip of both series against the generator
  - analysis/cab-mul/2_sounds.py | groups the clips by sound and reads the bits
  - analysis/cab-mul/2c_sounds_in_order.py | draws the picture of the 19 sounds in the order of their files
  - analysis/cab-mul/2b_sound_sheet.py | the earlier sheet, in the order in which the sounds were first met
  - analysis/cab-mul/4_order_tests.py | the tests on their order
  - transcripts/twitter/cab-values.csv | every CAB clip with its sound, bits, letter and color
  - transcripts/twitter/mul-values.csv | the same for MUL
  - analysis/diagrams-words/clip_bits.py | draws CAB 0 as eight bits
---
In March 2016 the [[twitter|Twitter account]] stopped using [[unknown-voice|the voice]]. The clips of [[cab]] and [[mul]] play bursts of static instead:

::video cab@0 | CAB 0, the first of these clips

Except where the [[handshake|handshake]] plays, each clip has eight equal parts of about half a second, and each part is either static or quiet. In computing, eight ones or zeros can stand for a letter:

::image analysis/diagrams-words/clip-bits.png | The sound of CAB 0, read as eight ones and zeros. The height of the wave is its loudness, for high pitches only

## The 19 sounds

All 4,988 saved clips were grouped by their sound: 1,009 of CAB and 3,979 of MUL. Both series use exactly the same 19 recordings. One is the handshake, which holds no bits. In each of the other 18, eight equal slots were fitted to the loudness, and all 256 possible bytes were tried. The best fit is always a lowercase letter in ordinary computer text (ASCII):

| Letter | Bits | Recordings | Clips in CAB | Clips in MUL |
|---|---|---|---|---|
| e | 01100101 | 6 | 340 | 1,309 |
| s | 01110011 | 4 | 192 | 793 |
| q | 01110001 | 2 | 104 | 432 |
| u | 01110101 | 2 | 110 | 405 |
| n | 01101110 | 2 | 110 | 397 |
| c | 01100011 | 2 | 109 | 421 |

These are the letters of "sequence" twice over, with two extra s's. Nothing else appears. [The order of the files](#order) shows the word itself.

::image analysis/cab-mul/sounds.png | The 19 recordings in the order of their file numbers, as spectrograms, with time from left to right. Dark parts are static, read as 1, and light parts are quiet, read as 0. From top to bottom the letters spell "sequence" twice, with an s before and after, and the last row is the handshake

## Order of the files <span id="order"></span>

Eighteen of the 19 files are proven to spell "sequence" twice, with two extra s's. Their order was found from the order of the clips, because the program selected the files by number:

| File | 0 | 1 to 8 | 9 to 16 | 17 | 18 |
| --- | --- | --- | --- | --- | --- |
| Content | s | s e q u e n c e | s e q u e n c e | s | [[handshake|handshake]] |

For each clip a random number generator, a calculation whose results look irregular, [[posting-machine#random-numbers|`Random` of Microsoft's .NET]], gave a number from 0 to 18, and the clip plays the file with that number. In this generator each number follows from the numbers 55 and 34 places before it. The numbers of the 19 recordings were unknown, so an arrangement was sought in which this rule holds for all clips. It places the recordings on a circle, and the letters were not used. [[test-log-letters#in-which-order-were-the-19-sounds-of-cab-and-mul-filed|CAB alone and MUL alone]] give the same circle.

As a check, all 2,147,483,648 starting numbers of the generator were tried. One reproduces every clip held of CAB, 1,009 of 1,009, and another every clip of MUL, 3,979 of 3,979 [@1]. As a control, the row of numbers was moved by one place, and each number was given the recording that then occurs with it most often. Only 125 clips of CAB and 343 of MUL agree in that case.

The order in which the clips were posted is that of a random selection and holds no message. The word is the name or the content of the list of files, and the two extra s's stand before the first "sequence" and after the second. Why they are there, and why the handshake is among the files, is unknown. The sounds of the 15 numbers of CAB and 117 of MUL that are not held can be calculated in the same way.

<details class="data" markdown="1"><summary>Earlier tests of the order of the clips, which found nothing</summary>

The 19 sounds are used about equally often. Pairs, repeats, rows, columns and symmetry were each compared with 2,000 random orders, 100 tests for CAB and 104 for MUL. In that many tests a random order gives a result as strong as the best one found 12% of the time for CAB and 48% for MUL. In the order of the clips the longest piece of the word is "sequ", once in each series, which is about what chance gives.

</details>

## Certainty

The letters are proven for all 18 recordings. The program read 17 of them. The last is less clear and was read by eye as "s". It is file 9, where the second "sequence" needs its s.

The first bit is mostly assumed. It is always 0, which is silence, and at the start of a clip silence cannot be told from nothing. Every plain letter of ASCII begins with 0. In eight recordings something can be heard before it, so the 0 is audible. These eight are files 2 to 9, which follow one another.

The word is proven. Before the order was known it had been read from those eight recordings, which are one full set of its letters. The order was then found without the letters, and shows the word twice.

::evidence analysis/cab-mul/2_sounds.py | the readings can be repeated with this script

## Related titles

Two later videos are called [[sqen|SQEN]] and RESQEN, which look like the same word cut short. SQEN is dated May 4, 2016, less than two months after these clips. unfavorablist and Yam0048 read the titles as "sequence" and "resequence" that month, without knowing about the static. The link is plausible, but not proven.

## Earlier work

The community had most of the reading in March 2016:

- **piecat** saw that each clip ["looks like 8 bits of data"](https://www.reddit.com/r/UnfavorableSemicircle/comments/4c7822/), and read the first four as e, c, c, n.
- **Fiddlerblue** [wrote out the letters](https://www.reddit.com/r/UnfavorableSemicircle/comments/4c8jjk/) clip by clip, among them e, c, n, u and s.
- **mechaPantsu**, in the same thread, counted "19 different bit sequences/audio files" in CAB.
- **FesterCluck** [argued in 2019](https://www.reddit.com/r/UnfavorableSemicircle/comments/e1n50m/) that MUL is plain 7-bit ASCII. Every letter found here is.

As far as is known, nobody had named the word they spell.
