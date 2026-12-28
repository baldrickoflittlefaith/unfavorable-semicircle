---
title: NIL
family: One letter per clip
families: [brill-family]
tags: [BRILL picture, one pixel per clip, speech, voice says letters or numbers, chosen at random, in the 2022 answers, lost videos, found by the community, short clips]
summary: "The largest Twitter series, of 30,663 numbers over two months, about 30,000 of them posted. Each clip has one spoken character, selected by a random number generator, and the colors of the clips form almost the same picture as BRILL."
date: 2016-04-10
until: 2016-06-16
count: "30,663"
held: "4,282"
group: twitter
state: solved
shows: "The BRILL picture, with colored lines"
channel: "[[twitter|Twitter]]"
length: 3 seconds each
sources: [NIL]
evidence:
  - analysis/tweets/youtube_gaps.txt | pauses at the missing numbers
  - analysis/hunt/pictures/nil.py | NIL's colors and letters against BRILL's
  - transcripts/nil.txt | the characters read from the clips, in order
  - transcripts/generated/nil.txt | all 30,663 characters, calculated
  - analysis/generator-page/make.txt | the calculated characters against the measured ones
  - analysis/twitter-pages/counter.txt | the account's own count of its tweets
  - analysis/mnat-repo/first/april_cells.txt | the clips of April 10 placed in NIL
---

NIL is a series of about 30,000 clips on Twitter, numbered 0 to 30662. Each lasts three seconds and shows one color while the [[unknown-voice|usual voice]] says one letter or digit. The series started on April 10, 2016, at 17:09 UTC, directly after an [[april-10|unnamed series]] that had posted [[april-10#order|nearly all of its first 949 pixels]] under random numbers, and it was interrupted several times, first for hours and then for days. ♐NIL 30661 was posted on May 15, shortly before [[brine]] began on YouTube. The last one, [♐NIL 30662](https://twitter.com/unfavorablesemi/status/743498928180563968), followed only on June 16, with two stray numbered videos, ♐658427 and [[574016]].

::video nil | The clips of NIL held by this project, any of which can be selected

All the letters are known, although only 4,282 clips are held. A member of the community transcribed 30,009 of them in 2016, and the others can be calculated, because [a random number generator selected them](#the-letters).

NIL skips 102 numbers in the first 6,322 tweets, whose times are known. These gaps are likely failed posts. In 95 places a single number is missing, and at 93 of these the pause was twice the usual one [@posting-machine-3], as would result if the posting program had tried, failed and gone on ([[posting-machine]]). Clips that were posted and lost would leave the same pause, but the account's own count of its tweets excludes that for most gaps. Between April 11 and June 6, 2016, it rose by 28,674, while NIL went through 29,249 numbers, 1413 to 30661, so that 575 of them were not online on June 6 [@1, twitter-7]. The transcript has no letter for 637 numbers in that range. About 62 clips were therefore online and not transcribed, whereas the other 575 had failed or been deleted by then, [[twitter#missing-numbers|two cases that the count cannot separate]].

Before seven of the characters, 1, 4, 8, 9, F, V and X, the program waited 49 to 105 thousandths of a second longer than usual, and before the other 29 at most 5 longer. The community member mnat [published this](https://github.com/MaheshNat/unfavorable-semicircle) on December 25, 2026, and [[test-log-files#do-seven-short-recordings-change-the-pause-before-nils-tweets|this project confirmed it]] on 6,322 clips. The seven have the shortest recordings, 1.48 to 1.67 seconds against 1.71 and more. The cause is unknown.

::image analysis/mnat-round13/seven.png | Length of the recording of each character, one point each, against the pause before its upload, compared with the usual pause

## The picture

::image NIL_composite_combined.png | [[composites|Composite]] of all of NIL, with 1,000 clips to a row

NIL shows the same picture as [[brill|BRILL]]. The color of each clip was compared with that of the BRILL video of the same number, and over the first 6,322 clips that could be compared the [[words#term-match-correlation-or-likeness|likeness]] is 0.998[@2]. The clips after 6,321 were not compared by number. The visible difference is a set of colored lines that divide NIL into sections. [[brill-family|The BRILL family]] compares all the videos that show this picture. According to the 2022 [[answers|answers]], likely from the creator, it is a "heavily modified picture of the sun," which [[shared-brill-picture#what-it-shows|could not be confirmed]]. On Reddit it was [suggested](https://www.reddit.com/r/UnfavorableSemicircle/comments/4hw7q0/end_of_nil/) that [[n-brill]] and [[brill-49999]] show it too, at different zoom levels.

::cloud clips/nil | The colors of NIL as points in space, in which, as Lukidot, a member of the community, noticed, the colored lines trace the outline of a cube

Four versions of the composite were made by Tomas F (tomasfra), a member of the community: [unaltered](http://tomasf.se/projects/semi/nil/composite.png), [brightness](http://tomasf.se/projects/semi/nil/NIL_composite_brightness.png), [hue](http://tomasf.se/projects/semi/nil/NIL_composite_hue.png) and [combined](http://i.imgur.com/AbJboYf.png).

## The letters

The characters are proven to be the results of a random number generator, and therefore hold no message. Each was selected from 36 sound files, in the order 0 to 9 and A to Z, by `Random`, the generator of Microsoft's .NET. Started once, with the number 205360484, the generator gives all 30,009 characters of the transcript [@posting-machine-6]; with its results moved by one place 814 agree, about the 1 in 36 that chance gives. [[posting-machine#random-numbers|The page on the posting program]] explains the generator with the first 60 characters of NIL as the example, how the starting number was found, and [[posting-machine#nil-list|when the list was drawn]].

The transcript, which tomasfra made in 2016 from the sound of the clips, has 654 blanks. The generator gives a character for each, whether the clip was lost or never online. On the [wall of clips](/wiki/clip-wall#nil&w=1000) a square without a clip shows its calculated character when pressed.

::evidence transcripts/generated/nil.txt | all 30,663 characters, calculated
::evidence transcripts/nil.txt | tomasfra's transcript, read from the clips

The calculation can be checked at 19 of the blanks, and agrees at all of them. Five are filled by saved clips: numbers 5259 to 5263 are D, 9, 5, X and 9. Fourteen are filled by the [[april-10|April 10 series]], which has NIL's characters in the same places:

| 142 | 144 | 193 | 206 | 218 | 251 | 259 | 410 | 421 | 451 | 525 | 622 | 675 | 727 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 3 | W | 4 | J | Y | P | 7 | U | Z | 0 | I | 6 | X | P |

NIL 218, for example, was never online as such, but the same clip had been posted that morning under another number.

This project also [[test-log-letters#nil-and-point-against-the-communitys-transcripts|compared the transcript]] with the 4,282 clips held. Apart from the five blanks it agrees with all but one, the saved clip of NIL 1, which says F where the transcript has 5. The generator gives 5 as well, and so does the clip of April 10 for the same place. Why the saved clip says F is unknown.

::evidence transcripts/twitter/nil.csv | each saved clip's character and match score

The letters of NIL and BRILL are unrelated, although the picture is the same. At the same number they agree in 163 of 6,159 places, where chance gives about 171 with 36 characters used equally often, and moving one series along the other does no better. [[letters#why-random-picks-and-not-a-good-cipher|How BRILL's were selected]] is not known.

<details class="data" markdown="1"><summary>Earlier searches for a message in NIL</summary>

A [cipher comparison tool](http://bionsgadgets.appspot.com/gadget_forms/refscore_extended.html) rated the text as close to a [Bifid cipher](https://en.wikipedia.org/wiki/Bifid_cipher) on a 6 by 6 square, by accident, as random characters resemble one cipher or another. [CryptoCrack](https://sites.google.com/site/cryptocrackprogram/home) was suggested for a brute-force or dictionary attack. This project [[letters#the-search-for-a-message|tried other series as the key]], and then [[test-log-letters#do-nils-letters-hold-a-text-in-a-fixed-public-form|396 readings in fixed public forms]], such as shifted, reversed or as bytes. Both searches found nothing, as is to be expected of characters from a random number generator.

</details>

## Smaller details

- The community page says nearly all the files are "3134 bytes", likely through a mix-up with 3,134 milliseconds, the length given for the [[april-10|April 10 series]].
- A [Twitter search for NIL](https://twitter.com/search?q=%E2%99%90nil%20from%3Aunfavorablesemi&src=typd) returned only the last tweet.
- The transcription was first published on [Tomas's site](http://tomasf.se/projects/semi/nil/).
