---
title: CAB
family: Clips of static
tags: [one pixel per clip, text in the sound, handshake, static, sound used again, chosen at random, found by the community, found by this project, lost videos, short clips]
summary: "The first Twitter series without the voice. Most clips are divided into eight parts, each static or quiet, which read as one letter of the word \"sequence\". Its colors form nested black boxes, 32 × 32."
date: 2016-03-26
until: 2016-03-27
count: "1,024 numbers"
held: "1,009"
group: twitter
state: solved
shows: "Nested black boxes, 32 × 32. The static spells \"sequence\""
channel: "[[twitter|Twitter]]"
length: 3 to 6 seconds each
evidence:
  - analysis/nil-seed/label_check.txt | every clip against the generator that selected the sounds
  - transcripts/twitter/cab-values.csv | the byte, letter and color of each saved clip
  - analysis/twitter-pages/measure.txt | posting times, pauses at missing numbers, row lengths
  - analysis/twitter-pages/lengths.txt | the length of every clip
  - analysis/cab-mul/7d_cab_boxes_and_formulas.py | the search for boxes, symmetry and formulas
sources: [CAB]
---
CAB is the fourth named series of the [[twitter|Twitter account]]. In place of the [[unknown-voice|spoken letter]] of the earlier series, each clip plays bursts of static:

::video cab@0 | CAB 0, whose bursts read 01100101, the letter "e"

The numbers run from 0 to 1023. The clips were posted from March 26, 2016, 17:23:04 UTC, to March 27, 04:38:17, one every 39.6 seconds. [[zufcho|ZUFCHO]] had appeared on YouTube 13 hours before the first.

## Static as letters

Each clip of static has eight equal parts, and each part is either static or quiet. Read as ones and zeros, the eight parts make one byte, which can stand for a letter. its_safer_indoors supposed in March 2016 that each video might hold one byte. On March 28, in the same thread, piecat, a member of the community, [saw the eight bits](https://www.reddit.com/r/UnfavorableSemicircle/comments/4c7822/) in the spectrogram, and Fiddlerblue [wrote out the first letters](https://www.reddit.com/r/UnfavorableSemicircle/comments/4c8jjk/its_binary/). A day later mechaPantsu counted 19 different sounds in the series. mechaPantsu's [spreadsheet](https://docs.google.com/spreadsheets/d/1FllOeyy1GVwHB6AXcAHcHV5RTWfzRmc9wmlYG0BEa5E/edit#gid=0) has since been deleted.

::image CAB_spectrograph.png | Spectrogram of one CAB clip with its eight bits marked as 0 1 1 0 0 1 0 1. Pitch runs upward and time to the right

This project read all the saved clips. In 965 of them the byte is one of the letters s, e, q, u, n and c, which spell "sequence". Together with the handshake below there are 19 sound files, and in the order of their numbers the other 18 are proven to [[sequence#order|read "sequence" twice]], with two extra s's. [[posting-machine#random-numbers|A random number generator]] selected one of them for each clip. Its results can be calculated again, and they agree with all 1,009 clips held [@posting-machine-6]. The order of the clips therefore holds no message.

The other 44 clips, such as CAB 267, play the [[handshake|handshake]] instead. They are also shorter: 3.1 seconds, where the clips of static last 4.9 or 6.0.

## The picture

::image cab.n25.png | Picture reconstructed from CAB by N25_CT13, with one square for each clip, 32 to a row. Gray squares are numbers that are not held

Every clip is black or white: 554 of those held are black and 455 white. The black squares form long straight lines, and the lines close into boxes, one inside the other.

The size is 32 × 32. The 1,024 numbers fill that square exactly. Clips 32 apart also resemble each other more than clips 31 or 33 apart: the [[words#term-match-correlation-or-likeness|likeness]] is 0.11, against −0.11 and −0.10. That is a weak score, and 64 and 96, which are two and three rows, reach 0.19 and 0.18 [@twitter-2]. The width therefore rests on the count, on these multiples and on the boxes, which exist only at this width. [[twitter#from-clips-to-a-picture|The method]] is the same for all series.

The boxes are not a result of chance. The largest closed box runs around rows and columns 1 to 30, counted from 0, and has a perimeter of 116 squares. Several smaller ones lie inside it. In random arrangements of the same squares the largest closed box had a perimeter of 26, and most had none.

What the boxes represent is unknown. The picture has no exact symmetry: 61% of the squares equal their mirror image, where about 50% is expected by chance. None of 177,773 simple formulas of row and column gives the pattern. It resembles no common barcode.

A second community picture uses every frame of every clip in place of one color for each:

::image CAB393.png | Every frame of every CAB clip, with one pixel for each, which gives level stripes in black and white

With only black and white there is nothing to see in [[3d-composites|3D]].

Each clip also has about ten dots, one pixel each, in other colors. [[twitter#the-dots|Their places follow no pattern]], and their purpose is unknown.

## The 15 missing numbers

Missing are 33, 97, 100, 107, 118, 129, 164, 166, 209, 210, 550, 734, 791, 965 and 1018. At each the time between the neighbors is twice the usual, and three times at the pair 209 and 210 [@1]. The script had therefore reached them. That alone does not show whether the posts failed or the clips were lost afterward. For the later part of [[mul|MUL]], posted by the same script a day later, the account's own count shows that [[twitter#missing-numbers|the missing clips were not online two weeks later]], most likely because their posts failed. The same is probable here, but no count from the time of CAB survives.

The pauses contain nothing else of note except one of 11 minutes after CAB 38.

## The name

CAB is also a [Windows archive format](https://en.wikipedia.org/wiki/Cabinet_%28file_format%29). The bytes do not fit it: they are only the letters of one word, [[sequence#order|selected by a random number generator]].
