---
title: SQEN and RESQEN
names: [resqen, resquen]
family: Pictures
tags: [still picture, sound used again, sound not explained, found by this project, in the 2022 answers]
summary: "Two still pictures of 32 × 32 pixels with one sound, treated in two ways. SQEN, whose picture is cut in half, was deleted, and RESQEN took its place eight days later."
date: 2016-05-04
until: 2016-05-12
count: "2"
held: "all"
group: second
state: partly solved
shows: "Two gray patterns, of which SQEN's is cut in half"
channel: "[[second-channel|Second channel]]"
length: "0:53 each"
sources: [SQEN, RESQEN]
evidence:
  - analysis/signals/sqen_pair.py | lines the two soundtracks up
  - analysis/sqen-halves/halves.py | tests where SQEN's picture breaks
  - analysis/sqen-halves/result.txt | the numbers
  - analysis/mnat-repo/pictures/levels.txt | the heights at which the wave rests
  - analysis/second-pages/measure.txt | the file, its colors and its sound, measured
---
SQEN and RESQEN are two videos of May 2016 on the [[second-channel|second channel]]. Each shows one still picture of 32 × 32 gray pixels for 53 seconds (1,325 frames at 25 a second), with a distorted buzz. The two pictures differ; the two sounds are one sound, treated differently. SQEN was deleted soon after it was posted, and RESQEN followed eight days later.

::video one-offs/sqen | SQEN, May 4, 2016
::video one-offs/resqen | RESQEN, May 12, 2016. [Original link](https://www.youtube.com/watch?v=GG5xjCIIaEE), [mirror](https://youtu.be/6PjVYMghyus)

## The pictures

The frame itself is the picture, so 32 × 32 is its full size and there is no [[composites|composite]] to make. The subject of either is unknown.

SQEN's picture is cut across the middle. [tomasfra saw](https://www.reddit.com/r/UnfavorableSemicircle/comments/4ht10w/) on the day it was posted, May 4, 2016, that exchanging the top and bottom halves gives a more natural picture. The measurement agrees[@1]. Each row was compared with the next, where 1 is identical and 0 unrelated:

| | Usual, between neighboring rows | Across the exact middle | Bottom row to top row |
| --- | --- | --- | --- |
| SQEN | 0.85 | −0.12, the lowest of all | 0.22 |
| RESQEN | 0.41 | 0.80 | 0.84 |

The bottom and top rows of SQEN would be neighbors after the exchange. They agree only at 0.22, because a gray line runs along the edge, so the break is certain and the exact repair is less so. RESQEN has no such break. In the picture as posted, Luminous_Phenomena saw an image of a brain, and beauejaculat was reminded of an MRI scan. The impression is weak evidence. In a test by mnat all five readers called SQEN a scan, but all five also said so of five ordinary gray photographs treated in the same way (December 25, 2026; not repeated here).

::image analysis/sqen-halves/halves.png | SQEN as posted and with its halves exchanged, followed by RESQEN in the same two ways

## One sound, treated twice

On May 12, 2016, a user whose account has since been deleted [reported](https://www.reddit.com/r/UnfavorableSemicircle/comments/4izj1u/) that SQEN had gone. [piecat noticed](https://www.reddit.com/r/UnfavorableSemicircle/comments/4j1s9e/) the same day that many of the clicks in the two videos line up. unfavorablist called it "the same underlying data." On May 13 thisiss [compared the spectrograms](https://www.reddit.com/r/UnfavorableSemicircle/comments/4j4beb/) and reported that a ringing layer behind the clicks is missing in RESQEN and that its clicks are more overdriven.

A comparison by this project confirmed this. The two run at the same speed and stay 0.036 seconds apart from start to end. RESQEN is close to SQEN with the lowest pitches cut, those around 190 Hz raised, and the volume turned up until the wave is clipped. A filter worked out from the first half of the pair turns SQEN's second half into RESQEN's at 0.91. With the sound shifted by three seconds the figure is 0.13. Combining the two therefore recovers little that SQEN does not already have.

::image analysis/signals/sqen_resqen.png | Spectrograms of the two soundtracks at two places, each with SQEN above RESQEN

In both videos the wave rests at the five heights −0.95, −0.47, 0, 0.47 and 0.95 on a scale from −1 to 1, as [mnat](https://github.com/MaheshNat/unfavorable-semicircle) published on December 25, 2026 ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl), `yt2_love_2bit_audio_split_and_cross_corpus_amplitude_lattice`) and this project confirmed[@2]. SQEN has two weaker ones at −0.29 and 0.65. Two sounds that were each made far too loud and then added give the heights −0.95, 0 and 0.95, as in [[jalvinsach#the-sound|JALVINSACH]], and the values between them where one of the two is silent. [[test-log-soundtracks#are-sqen-resqen-wingset-and-lanyard-sums-of-two-overloaded-sounds|A test of December 25, 2026]] finds such a sum very likely in SQEN and RESQEN. The two sounds could be told apart in 4.8 seconds of SQEN only, where one of them stands still, and are not identified. [[test-log-soundtracks#can-the-two-added-sounds-of-wingset-and-sqen-be-pulled-apart|A trained network]] could not separate such sums reliably: it passed 3 of 10 sums made from known sounds, where 8 were required, and was therefore not used on SQEN.

The loudness dips by 3 to 4.5 decibels every 87.06 milliseconds, in step from start to end, in both videos. [[test-log-soundtracks#which-soundtracks-were-changed-in-pitch-or-tempo-by-laying-short-pieces|The cause is unknown]].

The sound itself [[soundtracks#unidentified-sounds|has not been identified]]. Both copies were once [[soundtracks#which-were-once-mp3s|stored as MP3s]]. Fiddlerblue heard a "tink" near the end of RESQEN, at about 0:48.

A song proposed as the source does not match. In June 2022 the account @unfavorablesem linked to "[The Most Beautiful Day](https://youtu.be/68C1Gc4De7c)" by Professor Kliq, whose lyrics have UFOs arriving on Earth (see [[june-2022]]). ShadowMorphyn said it "is definitely the sound for SQEN." SQEN was compared with three versions of the song at speeds from an eighth to eight times, forward and backward. They score 0.25 to 0.27, and 26 other tracks by the same artist 0.23 to 0.34. The method is proven only at normal speed. mnat compared the version of 2009 independently, at speeds from 0.06 to 10 times, with the same result. The [[answers|2022 answers]] also say that the song has nothing to do with the videos.

## The names

unfavorablist read SQEN as "sequence" when it appeared, and Yam0048 read RESQEN as "resequence". The [[sequence|static in CAB and MUL]] spells the word "sequence", which supports this reading. If it is right, SQEN may have been a draft and RESQEN the corrected version. The cut picture would fit that, but no proof is known.

unfavorablist also found the games company Square Enix in a web search that day. Afraid Success suggested it too, on the community's Discord. Old threads sometimes spell the second name RESQUEN, a mistake from the community wiki.

## Dates

SQEN was posted on May 4, 2016, at 04:41 UTC, still May 3 in the United States, and RESQEN on May 12 at 17:14 UTC. Between and around them the channel posted nothing from March 29, the date of [[limit|LIMIT]], to May 16, when [[brine|BRINE]] began.
