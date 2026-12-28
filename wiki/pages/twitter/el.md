---
title: EL
family: One letter per clip
tags: [one pixel per clip, speech, voice says letters or numbers, chosen at random, lost videos, short clips]
summary: "The first series on Twitter: 4,891 three-second clips, each one color and one spoken character. About 29% are saved, enough to show a gray picture 70 clips wide."
date: 2016-03-08
until: 2016-03-12
count: "4,891"
held: "1,394"
group: twitter
state: partly solved
shows: "Part of a gray picture, 70 wide"
channel: "[[twitter|Twitter]]"
length: 3 seconds each
sources: [EL]
evidence:
  - transcripts/generated/el.txt | all 4,891 characters, calculated
  - analysis/generator-page/make.txt | the calculated characters against the measured ones
  - analysis/twitter-pages/measure.txt | clips held, longest unbroken stretch, row lengths, match scores
  - analysis/twitter-pages/counter.txt | first and last tweet, and the pauses across gaps
  - analysis/blends/8_width.py | an earlier test of every width, by another measure
---
Each clip of EL is one shade of gray, while the [[unknown-voice|unknown voice]] says one letter or digit, as in the [[original-series|first YouTube series]]. The numbers run from 0 to 4890.

::video el@648 | EL 648 opens the longest stretch without a gap

[♐EL 0](https://twitter.com/unfavorablesemi/status/707060725135646721) was posted on March 8, 2016, at 04:29:48 UTC and is the first known tweet from the account. EL 4890 followed on March 12 at 05:12:37.

## The picture

::image analysis/blends/el-70-wide.png | Part of a picture reconstructed from the clips of EL, with one square for each clip, 70 to a row. Red marks clips that are not held

Laid out in number order, the 1,394 saved clips give bands of a picture in gray, black and white. A dark line stands upright a little right of the middle, and the first and last rows are smooth gray, like a border. The subject is unknown. Most of the picture is missing.

The row length is 70. Clips 70 apart have a [[words#term-match-correlation-or-likeness|likeness]] of 0.43. At 69 it is 0.25 and at 71 it is 0.18 [@1]. The second-best distance above two is 140, which is two rows. The count supports this independently: 70 × 70 is 4,900, and EL has 4,891 numbers. The nine places left over are unexplained.

The community's [version](https://www.unfavorablesemicircle.com/El_partial_composite.png) is 71 wide, and in it the dark line slants. [[twitter#from-clips-to-a-picture|The method and the curves for all series]] are on the page of the account.

::cloud clips/el | The colors of EL as points in space. Because grays have equal red, green and blue, the points form one line

Each clip also has about ten dots, one pixel each, in other colors. [[twitter#the-dots|Their places follow no pattern]], and their purpose is unknown.

## What survives

The account was found on March 14, 2016, two days after the series had ended. [♐EL 311](http://twitter.com/unfavorablesemi/status/707115890362490880) was the first tweet anyone recorded. SaintNewts later wrote a script that slowly recovered more, and found the tweets of the lost EL [75](https://www.reddit.com/r/UnfavorableSemicircle/comments/6wsl7g/), [76](https://www.reddit.com/r/UnfavorableSemicircle/comments/6j2d54/) and 77 by guessing their numbers. By those numbers they were sent at 05:22:31, 05:23:14 and 05:23:56 UTC on March 8, 2016. On August 29, 2017, about 3,495 clips were still missing, and the number has hardly changed since: 3,497 are not held here.

The known tweets are in a [spreadsheet](https://docs.google.com/spreadsheets/d/1ybo7GoWaon-CBw5lc54KZdvnplkk22WStMeeRolJx4Y/edit#gid=0), with the time of each. In all 1,394 rows the order of the times is the order of the numbers. There is a [partial archive](https://mega.nz/#!Uv4zGbQC!2aRS3oh4KSQE4RfeP8jvJaOxju92kms_JRNZur0FEY4). How many of the absent clips were posted at all is unknown. The [[twitter#missing-numbers|counts that settle this for later series]] begin after EL.

## The letters

Each clip's sound was compared with the voice's 36 known sounds, all cut from [[unknown-voice#why-we-say-it-is-one-recording|one recording of the alphabet]]. Every clip matches one of them at 0.995 or more, and no other place of the recording reaches more than 0.881 [@2].

The characters are proven to have been selected by a random number generator, and therefore hold no message. [[posting-machine#random-numbers|`Random`, the generator of Microsoft's .NET]], was started once, with the number 292334500. It gives all 1,394 characters that are held [@posting-machine-6]. If the series is shifted by one place, only 35 agree. For 3,357 of the 3,497 clips not held, the character was calculated from the same starting number.

The generator selected from 37 sounds, not 36. The files stand in the order 0 to 9 and A to Z, with one more between P and Q. This extra sound falls on the other 140 numbers, marked "?" in the calculated list. About 38 of the clips held would be expected to play it, and none does, so the clips with this sound were likely never online. The extra sound is likely the reading of the whole alphabet, which is [[letters#the-37th-sound|the 37th sound of the first channel]] and lasts 67 seconds. This is an inference.

::evidence transcripts/generated/el.txt | all 4,891 characters, calculated

The longest stretch with nothing missing is EL 648 to 723:

```
FWLAOLGP5N80WV57YP14RGEK5KSL7PTFR9X7OH2OOMQZSZV0T9ZBQYYZI053SUIGTT9OYXJIMDH5
```

::evidence transcripts/twitter/el.csv | each clip's number, character and match score, by the earlier program, which measures in another way
::evidence tools/transcribe.py | the script that made it
