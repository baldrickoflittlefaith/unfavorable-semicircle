---
title: RIA
family: One letter per clip
tags: [one pixel per clip, speech, voice says letters or numbers, chosen at random, lost videos, short clips]
summary: "The second Twitter series: 625 three-second clips over two days, about a third of them saved. They give the top of a picture that is very likely 25 clips wide."
date: 2016-03-12
until: 2016-03-13
count: "625"
held: "214"
group: twitter
state: partly solved
shows: "Part of a picture, very likely 25 × 25"
channel: "[[twitter|Twitter]]"
length: 3 seconds each
sources: [RIA]
evidence:
  - transcripts/generated/ria.txt | all 625 characters, calculated
  - analysis/generator-page/make.txt | the calculated characters against the measured ones
  - analysis/twitter-pages/measure.txt | clips held, row lengths, match scores
---
RIA followed [[el]] on March 12 and 13, 2016, in the same style: one color, and the [[unknown-voice|unknown voice]] saying one letter or digit. Of 625 clips, 214 are [archived](https://mega.nz/#!lnh0jQ6A!L22kcSuCJDYV4vuL0btcdjsNP7BHdCcibLUgNwxYAv4).

::video ria@0

## The picture

::image analysis/blends/ria-25-wide.png | One square for each saved clip, 25 to a row. Red marks clips that are not held

The top five rows are nearly complete. They show black, dark red and gray areas with a patch of magenta. Below them only single clips survive, so the subject cannot be judged.

The row length is very likely 25. Clips 25 apart have a [[words#term-match-correlation-or-likeness|likeness]] of 0.48. The next best lengths of 10 or more, 26 and 27, score 0.33 and 0.32 [@twitter-2]. The result rests on only 124 pairs of clips, most of them in the top rows. The count agrees: the numbers run from 0 to 624, which are 625, or 25 × 25. A list of tweets [quoted on Reddit](https://www.reddit.com/r/UnfavorableSemicircle/comments/4dr4ir/) shows RIA 624 as the last, on March 13, 2016, at 08:00:05 UTC. The community's [[composites|composite]] is 26 wide. In its corrected version each row is shifted by 0.04 pixels and the rows were aligned by hand:

::image RIA_shift.png | The community's corrected version, with a bright band near the top and scattered light squares below it

::cloud clips/ria | The colors as points in space

Each clip also has about ten dots, one pixel each, in other colors. [[twitter#the-dots|Their places follow no pattern]], and their purpose is unknown.

## The letters

All 214 clips match one of the voice's 36 known sounds at 0.995 or more, and no other place of the recording reaches more than 0.881 [@1].

The characters are proven to be numbers of a random number generator, so they hold no message. [[posting-machine#random-numbers|`Random`, the generator of Microsoft's .NET]], was started once, with the number 194592234, and selected from 37 files. Its output matches 213 of the 214 characters that are held [@posting-machine-6]. If the output is shifted by one place, only 10 match. The characters of 397 of the 411 clips not held were calculated with the generator.

One clip differs. RIA 0 says Q. The generator gives file 26, which stands between P and Q and is not among the 36 sounds. It gives the same file for the other 14 clips not held. [[el#the-letters|EL]] drew from the same 37 files. What file 26 holds, and why Q is heard here, is unknown.

::evidence transcripts/generated/ria.txt | all 625 characters, calculated

RIA 0 to 49 all survive:

```
Q4D9X1N535LHXK2FE4NEPWJ4FEYRI0OFAN281TVILXEZNCUXAE
```

::evidence transcripts/twitter/ria.csv | each clip's number, character and match score, by the earlier program, which measures in another way
::evidence tools/transcribe.py | the script that made it

The method is described under [[twitter#from-clips-to-a-picture]] and [[unknown-voice]], and the tests of the letters under [[letters]].
