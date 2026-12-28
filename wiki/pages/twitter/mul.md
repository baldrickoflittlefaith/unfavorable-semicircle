---
title: MUL
family: Clips of static
tags: [one pixel per clip, text in the sound, handshake, static, sound used again, chosen at random, found by the community, found by this project, lost videos, short clips]
summary: "The second series of static on the first Twitter account: numbers 0 to 4095 in two days, with the same 19 sounds as CAB. The picture, 64 × 64, is noise under a flat orange layer, with three plain shapes."
date: 2016-03-27
until: 2016-03-29
count: "4,096 numbers"
held: "3,979"
group: twitter
state: solved
shows: "Orange and blue shapes, 64 × 64. The same word"
channel: "[[twitter|Twitter]]"
length: 3 to 6 seconds each
sources: [MUL]
evidence:
  - analysis/nil-seed/label_check.txt | every clip against the generator that selected the sounds
  - transcripts/twitter/mul-values.csv | the byte, letter and color of each saved clip
  - analysis/twitter-pages/measure.txt | posting times, pauses at missing numbers, row lengths
  - analysis/twitter-pages/lengths.txt | the length of every clip
  - analysis/twitter-pages/counter.txt | the account's own count of its tweets
  - analysis/cab-mul/7a_difference_blend.py | the test of the orange layer
  - analysis/blends/4_mul_figures.py | the four possible originals of the shapes
---
MUL continues [[cab|CAB]]: each clip is one color and plays bursts of static in place of [[unknown-voice|the voice]].

::video mul@0

It ran from March 27, 2016, 16:57:00 UTC, two minutes after [[wingset|WINGSET]] went up on YouTube, to March 29, 13:59:41. One clip was posted every 39.7 seconds. [[retio|RETIO]] appeared while it was running and [[limit|LIMIT]] about six hours after its end.

## Static as letters

On March 28, 2016, Fiddlerblue was ["99.99% sure"](https://www.reddit.com/r/UnfavorableSemicircle/comments/4c8jjk/its_binary/) that MUL holds binary as CAB does. This project compared all 3,979 saved clips, and it does: the 19 recordings are identical. In 3,757 clips the sound is one of the letters of "sequence". The 18 recordings of letters are proven to [[sequence#order|spell the word twice]], with two extra s's. The other recording is the handshake described below. [[posting-machine#random-numbers|A random number generator]] selected one recording for each clip. Its results, calculated again, agree with all 3,979 clips held [@posting-machine-6], so the order of the clips holds no message.

The other 222 clips play the [[handshake|handshake]] and last 3.1 seconds. The clips of static last 4.9 or 6.0.

## The picture

::image MUL_composite.png | One square for each clip, 64 to a row

The size is 64 × 64. The numbers 0 to 4095 fill that square exactly. The [[words#term-match-correlation-or-likeness|likeness]] of neighboring rows supports it only weakly, because most of the picture is noise: 0.08 at 64, and nearly as much at some other lengths [@twitter-2]. The flat shapes and the straight line at the lower left hold together only at this width. [[twitter#from-clips-to-a-picture|The method]] is the same for all series.

A flat orange lies over a noisy picture. Of the saved clips, 1,392 are plain orange. The others fit a standard blend of image editors called "difference", in which each value is replaced by its distance from the value of the layer above. Under a flat layer, a dark spot keeps the layer's color and a bright spot nearly reverses it.

The test uses the green channel. If the noise below is roughly gray, its brightness can be calculated from red and blue, and green should then be the distance between that brightness and 155, the orange's own green. In the noisy clips the average error is 27 levels of 255. When the green values are exchanged at random among the clips it is 45, and never below 42 in 2,000 trials. The rule therefore holds, although the noise is not purely gray.

Undoing the blend leaves mostly gray noise and three flat shapes down the middle:

::image analysis/cab-mul/mul-orange-difference-removed.png | The same picture with the orange taken out

Two of the shapes have bars that rise in steps to the right and appear to be one design drawn twice. What they represent is unknown.

The original colors cannot be recovered fully. The distance between two values does not say which of them was larger, so the picture below the orange could equally be its own negative. The outlines are the same in every case:

::image analysis/blends/mul-figures-five-readings.png | The shapes as posted, then four possible originals

::cloud clips/mul | The colors as points in space

Each clip also has about ten dots, one pixel each, in other colors. [[twitter#the-dots|Their places follow no pattern]], and their purpose is unknown.

## The 117 missing numbers

The community page gives two totals, 3,979 and 4,096. The first is the number of clips saved, the second the number of titles from 0 to 4095. Of the 117 numbers between them, 101 are single, and the rest are a pair, a run of four and a run of ten. At each gap the time between the neighbors grows by one usual step for every missing number.

Most of the 117 were not online two weeks later. The account's own count of its tweets, saved on March 28 at MUL 1187 and again on April 11, rose by 5,149. The clips saved from that period number 5,146. Ninety numbers of MUL are missing after 1187, and at most three of them can have been online on April 11 [@twitter-4]. Either their posts failed, which is the more likely, or the clips were deleted by that day. The count cannot separate the two. [[twitter#missing-numbers|The calculation]] is on the page of the account. The 27 missing numbers up to 1187 were posted before the first count and cannot be tested.

## The name

its_safer_indoors pointed out on March 27, 2016, that MUL is [Sumerian for "star"](https://www.reddit.com/r/UnfavorableSemicircle/comments/4c6sct/new_series_mul_has_no_more_spoken_letters/), as used in [Babylonian star catalogs](https://en.wikipedia.org/wiki/Babylonian_star_catalogues). Whether this was intended is unknown.

## Links

- [[archives#public-archives|Archives]]: the clips are in the large archive. The separate file of all MUL videos is gone
- [Twitter search for the series](https://twitter.com/search?q=%E2%99%90mul%20from%3Aunfavorablesemi&src=typd)
