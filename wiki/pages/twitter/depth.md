---
title: DEPTH
family: Other pictures
families: [harvest-family]
tags: [HARVEST picture, one pixel per clip, handshake, sound used again, sound not explained, chosen at random, found by the community, in the 2022 answers, lost videos, short clips]
summary: "Nearly 30,000 two-second clips on Twitter. Each shows four colors, which are four pixels of a picture 700 wide, the top of HARVEST's. The sound of nearly every saved clip is one of 100 pieces of a recording that 574016 and seven BRINE videos also use. The order of all 100 is known."
date: 2016-06-17
until: 2016-11-23
count: "30,001 numbers"
held: "6,621 clips, joined in one video. The colors of 29,747"
group: twitter
state: solved
shows: "The top 172 rows of HARVEST, at its true width"
channel: "[[twitter|Twitter]]"
length: 2 seconds each
sources: [DEPTH]
evidence:
  - analysis/mnat-round3/depth_order.tsv | the order of the 101 sound files
  - analysis/mnat-round3/depth_101.txt | the generator against all 6,621 clips
  - analysis/generator-page/make.txt | the same for 7,184 clips of which only the length is known
  - analysis/generator-page/draw.py | draws the order
  - analysis/depth-page/clip.py | draws how one clip becomes four pixels
  - analysis/depth-page/check.txt | pieces 36 and 37, and the noise of all 100
  - analysis/depth-page/make.py | makes sounds and pictures
  - analysis/depth/lead_check.txt | earlier
  - analysis/depth/clips.txt | the clips in the two joined videos
  - analysis/depth/sounds_long.txt | the count of the 100 sounds
  - analysis/twitter-pages/counter.txt | the count of tweets
  - analysis/twitter-pages/later_half_again.txt | the test of the November clips
  - analysis/depth-bytes/CHECKS.txt | the tests for a file played as bytes
  - analysis/diagrams-sound/depth_in_harvest.py | draws the picture
  - analysis/diagrams-sound/depth_cuts.py | draws the cuts
---
DEPTH is a series of nearly 30,000 clips of about two seconds, posted on the [[twitter|Twitter account]] from June to November 2016. Each clip shows four plain colors, one after another. They are four neighboring pixels of a picture, the top part of the one in the later video [[harvest|HARVEST]]:

::image analysis/depth/DEPTH-172-rows-filled.png | The whole picture of DEPTH, 700 × 172 pixels, with its gaps filled in from HARVEST

Nearly every saved clip also plays one of 100 pieces of a sound, called [the recording](#the-recording) here. No letters are spoken.

## The picture

A clip has 30 frames a second, of which the first three colors last 15 frames each and the fourth 24 or 25. Each frame also has about ten stray dots in random places, so the middle value of the frame is taken as its color. The four colors are laid from left to right, and the clips follow in the order of their numbers. After 175 clips, or 700 pixels, a new row begins.

::image analysis/depth-page/clip-to-picture.png | The four colors of DEPTH 6567, with stray dots (top), and a part of the picture, enlarged, in which a blue frame marks the same four pixels (bottom)

The 30,001 numbers, 0 to 30000, make 171.4 rows, so the last row is not full. HARVEST confirms the width of 700.

DEPTH is proven to be the top 172 rows of HARVEST, as a Discord user whose account has since been deleted [noticed](https://discord.com/channels/193619269794267137/193619269794267137/235257014610165762) on October 11, 2016, and Yam0048 [on Reddit](https://www.reddit.com/r/UnfavorableSemicircle/comments/571uqs/) a day later. HARVEST was posted on YouTube on October 10. It shows one pixel in each frame, and [[harvest|every 15th frame is a repeat]]. Without the repeats its picture is 700 × 700, and all 118,988 pixels known of DEPTH agree with it to within 13 levels of 255. Black pixels often agree by chance, so the control uses only the 35,339 others. When DEPTH is laid on 200 wrong places of HARVEST, at most 8.7% of these agree [@1]. The procedure is given in [[harvest-family]].

::image analysis/diagrams-sound/depth-in-harvest.png | The whole of HARVEST, without its repeated columns. The box marks the part that DEPTH contains

::cloud picture/depth-composite | The pixels of DEPTH as points in space, each placed by its amounts of red, green and blue. They form folded sheets

### One unpublished source

Both very likely came from one picture that was never published, because neither can be a plain copy of the other's public version. HARVEST has fitting colors where clips of DEPTH are absent, and 528 further rows, so it was not made from the clips alone. DEPTH was not made from HARVEST, because its numbers 0 to 28512 were posted three months earlier.

The first Twitter account and the second YouTube channel would then have shared a private file. It is not excluded that somebody saved DEPTH's clips, invented the absent pixels to fit, and added the lower rows. The [[answers|answers of 2022]], likely the creator's, speak of DEPTH and HARVEST together, as several ideas in one image.

<details class="data" markdown="1"><summary>How the November clips compare with HARVEST, and what the answers of 2022 say <span id="fold-the-november-clips-tested-as-a-copy-of-harvest-and-the-2022"></span></summary>

The November clips came after HARVEST. If they had been copied from it, they should be closer to it than those of June and July, which is not the case [@2]. Without black pixels, 74% of the November color values lie within 3 levels of HARVEST's, against 77% in June and July and, in [[test-log-pictures#was-harvest-made-from-depths-public-clips-or-depth-from-harvest|copies of HARVEST made by this project]], 88% or more. The November part has only 1,610 such pixels, so the test is weak.

The answers of 2022 name terrain at the bottom of the image, perhaps northern Canada, and more in the picture's 3D form. The terrain is [[harvest#the-reservoir|a reservoir in northern Quebec]]. It lies in the part of HARVEST below DEPTH's 172 rows. The 3D form has not been checked.

hellajt and thomasf each made a [[composites|composite]] of HARVEST in October 2016.

</details>

## Dates and gaps

| Time (UTC) | Event |
| --- | --- |
| June 17, 2016, 01:33:21 | First clip. It was still June 16 in the United States |
| To July 14 | Numbers 0 to 28512. Tweets usually came 45.5 seconds apart, but about 110 in a fifth of the known cases, numbers 0 to 2382 and 9700 to 9913 |
| July 14, 21:04:30 | DEPTH 28153 a second time, alone, 16 hours after 28512 |
| November 14 to 23 | Numbers 28154 to 28512 a second time, then on to [♐DEPTH 30000](https://twitter.com/unfavorablesemi/status/801263953015881728) |

Of the 30,001 numbers 254 are absent from the picture, and the colors of the other 29,747 are known [@1]. Most of the absent clips were likely never online, because their posts failed. The reason for the pause from July to November, and for the repeat of 359 numbers, is unknown. The program `depth_again.py`, in the box "Check this page", repeats the count from the two saved pages and the composite.

Only 6,621 clips survive with their sound, DEPTH 0 to 6709, joined in [one video](https://youtu.be/k77jUxAMAo0). It is on the YouTube channel of Hamish JT, and [a link to it](https://discord.com/channels/193619269794267137/193619269794267137/198654764865683457) was posted on the community's Discord on July 2, 2016. For the rest only the colors are known, from the composite by Tomas F (tomasfra), and for 7,184 of them the length.

<details class="data" markdown="1"><summary>How the repeat and the absent numbers were established <span id="fold-evidence-for-the-repeat-and-the-absent-numbers-and-the-copie"></span><span id="fold-how-the-repeat-and-the-absent-numbers-are-known-and-the-copi"></span></summary>

The repeat is known from the account's own count of its tweets. From July 27 to December 8 it rose by 1,845, which fits the 1,844 known clips from 28154 to 30000 and not the 1,485 from 28513 on. A [tweet of November 14](https://twitter.com/unfavorablesemi/status/798269210875097089) and a Reddit post naming DEPTH 28189 agree.

Of the 254 absent numbers, 251 are 28512 or lower. thisiss and its_safer_indoors [suspected missing clips](https://www.reddit.com/r/UnfavorableSemicircle/comments/4qnde9/) in June 2016. On July 27 [[twitter#missing-numbers|the account's count]] exceeded the known clips by 47, so at most 47 of the 251 were online and at least 204 were not [@twitter-7]. Failed posts and deleted clips would give the same count, but failure is the more likely, because no report of deleted clips is known. Of the 254 numbers 196 stand alone, and 36 are one block, 11332 to 11367. The [[posting-machine|program that posted the clips]] spent the usual time on each number of that block, 45.8 seconds.

The community wiki says that all clips were saved, but only two joined videos have been found: the one named above, and [one](https://youtu.be/EZjXKBDxSE0) with 661 clips, DEPTH 662 to 0, backward, on the same channel. Of Tomas F's composite there are also [alternate](http://tomasf.se/projects/semi/DEPTH_composite_alt.png) and [flipped](http://tomasf.se/projects/semi/DEPTH_composite_flipped.png) versions.

</details>

## The recording <span id="the-sound"></span>

The 100 pieces are cuts from one longer sound, or from several with the same kind of events and noise. Parts of it were used in two other places, [[574016]] and, under a loud hiss, seven videos of the series [[brine|BRINE]]. limeblossomtea and Deathnotronic89 [heard 574016 in DEPTH](https://www.reddit.com/r/UnfavorableSemicircle/comments/4ogyhc/) in June 2016. In the same thread Fiddlerblue wrote on June 17 that the clips "seem to be fractures of a larger video but sections are missing between them," and are "possibly out of order." On January 17, 2018, inactive [wrote](https://discord.com/channels/193619269794267137/201593678899314688/403307929299714059) of "the 'deep thumping voice' in videos like 574016, the DEPTH series, and BRINE series."

::sound analysis/depth-page/three-pieces.mp3 | Pieces 52, 39 and 82 as DEPTH plays them. This project only set the level and added pauses

### Description

Each piece has one or two loud events over a low hum. A typical event is a gliding tone near 440 Hz, the A above middle C, and then a short burst near 185 Hz. The tone resembles a muffled voice. In its true order the recording has [[test-log-soundtracks#what-kind-of-sound-is-depths-recording-measured-in-order|141 events]] [@6]. They begin 1.59 seconds apart in the middle, and 1.21 to 2.11 seconds apart in 80% of the cases. They rise faster than they fall, as natural sounds do when played forward.

::image analysis/soundtracks-page/recording.png | The first ten seconds of 574016, with pitch running upward and louder sounds drawn brighter. Each event is a stack of lines (the tone and its overtones), followed by a short column (the burst). The columns at the far left are [[handshake|the handshake]]

### The 100 pieces

The saved clips have exactly 100 different sounds, as tomasfra [counted in 2016](https://www.reddit.com/r/UnfavorableSemicircle/comments/4oimt8/). This project compared the middle 1.8 seconds of the 6,563 saved clips that have sound. The scale is the [[words#term-match-correlation-or-likeness|likeness]], or correlation. Clips with the same sound score 0.97 or more, and the two most similar different sounds 0.60. Each is used 51 to 96 times. The other 58 saved clips are silent.

The sound of each clip is proven to have been selected by [[posting-machine#random-numbers|a random number generator]] from 101 files, the 100 pieces and a silent one, so the order of the clips holds no message. The generator also gives the pieces of the 23,000 clips after DEPTH 6709, whose sound is not held. This was checked on the 7,184 of them whose length is known, up to DEPTH 13975. A silent clip lasts 2,000 milliseconds and any other 2,301, and exactly the 66 clips for which the generator gives the silent file are short.

The pieces are numbered here in the order in which DEPTH first plays them. "Piece 37" is a sound, "DEPTH 37" a clip, and "file 37" a place in [the order of the files](#order-of-the-sounds).

::sound analysis/depth/DEPTH-100-sounds.mp3 | A second of each of the 100 pieces, in this numbering

The pieces were cut at a fixed step. A cut begins every 2.3022 seconds (101,528 samples) and keeps 2.252, while the other 0.050 are lost [@3].

<details class="data" markdown="1"><summary>The cuts as a drawing, and the likely reason for the loss <span id="fold-the-cuts-as-a-drawing-and-the-probable-reason-for-the-loss"></span></summary>

574016 and BRINE contain the lost parts, so they were not joined from DEPTH's pieces. The loss may come from the way in which the clips store sound, in blocks of 1,024 samples, and not from a choice: the length kept is 97 such blocks at 44,100 samples a second.

::image analysis/diagrams-sound/depth-cuts.png | The recording, taken from under the hiss of BRINE 8 (white), and the DEPTH clips with the same sounds, pieces 54, 39 and 34 (blue). The parts that are in no DEPTH clip are orange. The highest and lowest pitches were left out

</details>

### Places where it occurs <span id="where-it-occurs"></span>

| Upload | Posted | Part of the recording |
| --- | --- | --- |
| [[brine#the-recording-under-the-hiss|BRINE]] 0, 2, 3, 7, 8, 9 and 14 | May 16 to about May 23, 2016 | Eight stretches of 1.5 to 6.7 seconds, 29 in all. BRINE 14 has the same soundtrack as BRINE 8 |
| [[574016]] | June 16, 2016 | 21 seconds without a break |
| DEPTH | from June 17, 2016 | 100 pieces of 2.25 seconds |

574016 and BRINE share pieces with DEPTH, but not with each other. A [[test-log-soundtracks#is-depths-recording-anywhere-else|search of all 579 different soundtracks held]] found no other place. [[test-log-soundtracks#is-depths-recording-in-order-in-another-soundtrack-at-another-speed|A search with the ordered recording]] recognized none either, but its control failed, so a copy at another speed is not excluded.

::image analysis/depth-page/same-moment.png | Two pieces in DEPTH, each compared with the other upload that contains it. [[brine#the-recording-under-the-hiss|The hiss is removed]] by subtracting left from right

::sound analysis/depth-page/52-in-DEPTH-then-574016.mp3 | Piece 52 from DEPTH, then from 574016 (likeness 1.000), with the level set by this project
::sound analysis/depth-page/39-in-BRINE-hiss-removed-DEPTH.mp3 | Piece 39 three times: from the right side of BRINE 8 as posted, from the same with the hiss and all above 1,200 Hz removed by this project, and from DEPTH (likeness 0.97)

### Order of the pieces <span id="order-of-the-sounds"></span>

The order of all 100 pieces is known from the numbers of their files, and these numbers are proven.

::image analysis/generator-page/depth-order.png | The pieces in the order of the numbers of their files, ten to a row. The number of the first file in each row stands at the left, and the numbers in the squares are those of the pieces

::sound analysis/depth-order/DEPTH-recording-continuous.mp3 | The recording in the order of its files, lasting 3 minutes 52 seconds. Of the 98 gaps between two sounding files, 22 are filled from 574016 and BRINE and 76 by calculation, which only avoids clicks

The numbers were found by calculation. The program that made the clips selected a file by its number, with [[posting-machine#random-numbers|a random number generator]] in which each number follows from the numbers 55 and 34 places before it. The numbers of the pieces were unknown, so an arrangement was sought in which this rule holds for all clips.

1. The rule was applied to groups of three clips: a clip and those 55 and 34 places before it. It concerns only the differences between numbers, and therefore placed the 100 pieces on a circle, without a beginning.
2. With 100 files the rule failed in 889 of 6,230 groups. The failures pointed to an empty place after piece 37.
3. A 101st file, silence, was supposed there. The rule then holds in all 6,230 groups, and in all 164 that contain a silent clip.
4. All 2,147,483,648 starting numbers of the generator were tried. One, 27353390, gives the right file for all 6,621 clips held, and shows which piece is file 0 [@4]. With the generator's results moved by one place 60 clips agree, where chance gives about 66.

The numbers also follow the course of the recording. The videos [[574016]] and [[brine|BRINE]] play it across the cuts, and so show for 22 pairs of pieces that one follows the other. These pairs were not used in the calculation, and all 22 are one file apart, in the right direction. For the other 76 joins the same order is very likely. [[test-log-soundtracks#is-depths-recording-continuous-in-its-true-order|The sound runs on]] across them as well as across the known ones (score 0.128 and 0.132; wrong joins −0.17). This result concerns the joins as a whole, since no single one could be confirmed, and a few breaks are not excluded.

The video 574016 plays files 0 to 8 and the beginning of file 9. The stretches in BRINE are files 30 to 33, 51 to 56, 75 and 76, and 89 to 93.

<details class="data" markdown="1"><summary>The order as a table: 101 files</summary>

| Files | Pieces |
| --- | --- |
| 0 to 9 | 36, 45, 51, 52, 95, 26, 71, 48, 6, 1 |
| 10 to 19 | 37, silence, 59, 9, 93, 98, 12, 90, 42, 73 |
| 20 to 29 | 22, 20, 40, 67, 75, 23, 91, 44, 4, 24 |
| 30 to 39 | 76, 54, 39, 34, 84, 25, 83, 53, 79, 17 |
| 40 to 49 | 70, 14, 41, 32, 72, 16, 65, 19, 99, 74 |
| 50 to 59 | 7, 18, 82, 30, 97, 13, 68, 8, 57, 81 |
| 60 to 69 | 35, 89, 85, 55, 49, 96, 33, 15, 86, 63 |
| 70 to 79 | 2, 88, 31, 5, 46, 11, 47, 87, 58, 43 |
| 80 to 89 | 69, 100, 61, 66, 62, 94, 10, 78, 3, 56 |
| 90 to 99 | 64, 38, 60, 50, 27, 77, 21, 80, 29, 28 |
| 100 | 92 |

</details>

<details class="data" markdown="1"><summary>How the order of the pieces was checked <span id="fold-the-22-known-neighbours-how-each-was-matched-and-separate-cl"></span></summary>

| Files | Pieces | Known from |
| --- | --- | --- |
| 0 to 9 | 36, 45, 51, 52, 95, 26, 71, 48, 6, 1 | 574016. Of piece 1 it holds only the first 0.27 seconds |
| 30 to 33 | 76, 54, 39, 34 | BRINE 8 |
| 51 to 56 | 18, 82, 30, 97, 13, 68 | BRINE 2, then 7 |
| 75, 76 | 11, 47 | BRINE 9 |
| 89 to 93 | 56, 64, 38, 60, 50 | BRINE 3, then 0 |

All 100 pieces were compared at each place. In 574016 the nine whole pieces score 0.995 to 1.000, and the best other 0.56. The start of piece 1 scores 1.00, and the next best 0.51. In BRINE, with the hiss removed, the right piece scores 0.97 to 0.99, or from 0.89 where only its edge is heard, and the next best at most 0.54. The weakest joins are 18 to 82 and 56 to 64, with little but hum. In [[test-log-soundtracks#do-brines-mp4-copies-change-the-order-of-depths-pieces-or-the-pauses|two copies of BRINE joined]], the right pieces score 0.98 and 0.99 there, and the best control 0.75 and 0.50. With the hum removed, 18 no longer stands clear of the others. The join 64 to 38 rests on 0.06 seconds (0.98, next best 0.67). The order of the files confirms all three.

::sound analysis/depth-page/27-pieces-joined.mp3 | These 27 pieces joined, lasting 64 seconds. This project filled the cuts from 574016 and BRINE, put 0.6 seconds of silence between the stretches, and lowered the harsh start to a third
::sound analysis/depth-order/DEPTH-ten-in-order-left-cleaned.mp3 | Files 0 to 9, with the noise reduced
::sound analysis/depth-elsewhere/clips/76-54-39-34-joined-cleaned.mp3 | Files 30 to 33, with the noise reduced
::sound analysis/depth-elsewhere/clips/18-82-30-97-13-68-joined-cleaned.mp3 | Files 51 to 56, with the noise reduced
::sound analysis/depth-order2/56-64-38-60-50-joined.mp3 | Files 89 to 93

</details>

<details class="data" markdown="1"><summary>Three earlier attempts to order the pieces by their sound, without success</summary>

The end of each piece was matched to the start of another, [[test-log-soundtracks#putting-depths-100-sounds-in-order|once]] and then [[test-log-soundtracks#putting-depths-sounds-in-order-second-try|by a better method]], which put the right piece first in only 2 of the 10 joins kept for the test. [[test-log-soundtracks#can-depths-pieces-be-ordered-by-their-background-noise|Comparing the background noise]] put the right piece at a median place of 47.5 to 63.5 in a list of 99, where chance gives 50.

</details>

### Pieces 36 and 37 <span id="the-handshake-in-it"></span>

[[handshake|The handshake]], a loud buzz of one second in many Unfavorable Semicircle videos, is divided between these two. Piece 37 ([example](https://twitter.com/unfavorablesemi/status/743637589274464261), DEPTH 40) ends with its first quarter. Piece 36 begins with the second.

::sound analysis/depth-page/sound-37.mp3 | Piece 37, in which this project lowered the handshake at the end to a third of its level

The two are the ends of the first part of the list, since piece 36 is file 0, and piece 37 is file 10, which the silent file follows. 574016 begins at the same instant as piece 36, to within 0.001 seconds, as it would if the recording itself starts there. [[test-log-soundtracks#does-depths-piece-37-come-directly-before-piece-36|The two do not join]]. Why this part begins and ends inside the handshake is unknown.

<details class="data" markdown="1"><summary>Reason why pieces 37 and 36 do not join <span id="fold-why-pieces-37-and-36-do-not-join"></span></summary>

Between them 0.027 seconds of the handshake are absent: piece 37 stops 0.248 seconds after its start, and piece 36 resumes at 0.275. The usual cut of 0.050 seconds, with the silent edges of these two pieces, would leave 0.071.

</details>

### One recording or several

The numbering shows one list of files, 0 to 100, but not whether one recording or two were cut to make it. The silent file 11 divides the list into a part of 25 seconds and one of 3 minutes 25 seconds. Whether the silence belongs to the recording or was put between two is unknown. [[test-log-soundtracks#what-kind-of-sound-is-depths-recording-measured-in-order|In six measures]] the two parts do not differ [@6]. The first begins and ends inside the handshake, so it may have been a sound file of its own, which has not been tested.

<details class="data" markdown="1"><summary>Two measurements that leave this open, of the rhythm and of the background noise <span id="fold-two-measurements-that-do-not-decide-it-the-rhythm-and-the-ba"></span></summary>

- **Rhythm.** Joined in this order, files 12 to 100 have a loudness that repeats best after 1.60 seconds, with a likeness of 0.417. The same pieces in 200 random orders reach at most 0.199. This was noticed afterward. It agrees with the order, but does not test each join.
- **Background noise.** Its median level in the 27 pieces first placed, those known from 574016 and BRINE, and in the others differs by at most 0.8 decibels, but several recordings made with the same equipment would agree as well. [[test-log-soundtracks#can-depths-pieces-be-ordered-by-their-background-noise|No break was found]] inside any piece. The test noticed 66% of 300 straight cuts made for comparison, but 1% of joins with a fade of 5 milliseconds.

</details>

### Kind of sound

[[test-log-soundtracks#is-the-recording-under-brines-hiss-also-a-computer-file|Three tests]] were made:

- The recording is very likely not a computer file played as bytes, as [[brine#a-windows-program-as-sound|BRINE's hiss]] is. Such a sound changes at a fixed rate, 5,000 times a second in the hiss, whereas in the recording no rate was found from 500 to 12,000 [@5].
- It is not one short sound pasted again and again. No two of the 42 loud events in the 27 pieces first placed are more than 0.93 alike. Two copies of one event score 0.99 or more.
- In BRINE it is likely one track with pauses. After 28 to 154 seconds of hiss it resumes close to the point where it stopped, in all four cases that can be measured.

<details class="data" markdown="1"><summary>How the recording was tested as a file and as speech <span id="fold-the-test-for-a-file-and-the-test-for-pauses-in-detail-with-a"></span></summary>

When a file is played as bytes, each byte sets the height of the wave for a moment, at a fixed rate, and the rate can be detected.

The recording resumes [[test-log-soundtracks#do-brines-mp4-copies-change-the-order-of-depths-pieces-or-the-pauses|within 0.001 seconds of the point in the WebM copies and 0.009 in the MP4 copies]]. The criterion set before the test was not met, because the MP4 copies decided. One track split into parts would give the same result. The recording passes from BRINE 3 into BRINE 0, although BRINE 0 was posted first.

::image analysis/depth-bytes/recording-not-file.png | Comparison of the recording with BRINE's hiss. The top left panel shows the loudness at each pitch. The top right panel shows that only the hiss has a clock. The bottom panel shows the four stretches in BRINE 3 and BRINE 0, laid on files 89 to 93

</details>

### Open questions on the sound <span id="undecided-points"></span><span id="content"></span>

- **Presence of a voice.** One listener hears a voice that says one word again and again, spoken afresh each time. This is an impression. [[test-log-sound#is-depth-one-word-over-and-over|A test of the 88 events]] that are not divided by a cut could settle neither whether they are speech nor whether they are one word: the method, tried on ordinary recorded talk, did not separate same from different words well enough. [[test-log-soundtracks#do-the-events-of-depth-share-one-shape|A later test]] with a better method compared the events in groups of twelve [@7]. They are about as alike as one man's repetitions of one word (0.785 and 0.800), and more alike than 95% of the groups of different words. A stricter run did not meet this criterion (0.760, limit 0.768). No two events are copies. Another sound repeated by one source would give the same result, and a speech detector did not favor speech. [[test-log-soundtracks#do-the-events-of-depth-resemble-each-other-at-a-fixed-distance|The events do not resemble each other at any fixed distance]] from 2 to 70 events, as the words of a list that repeats would. The highest score is 1.98, where 3.71 was needed, and the same method recognized 79 of 80 such lists made for the test. One word said again, unrelated words and ordinary speech would all give this result. No word from speech-recognition programs was accepted, because the recording played backward also gave one.
- **The usual voice.** [[test-log-letters#is-the-voice-in-depth-574016-or-rapid|None of the 100 pieces matches]] the 36 letters and digits spoken by [[unknown-voice|the voice of many other series]] at normal speed. The best scores 0.43, and a match needs 0.85.
- **Origin.** These tests cannot tell an ordinary sound file, played correctly, or an artificial voice from a recording. Whether the speed was changed is also unknown. mnat's program gives 1.55 as a speed for playing DEPTH, without a reason. The pitch is about 112 to 125 Hz, or 174 to 194 at that speed; both occur in human voices, so [[test-log-sound#were-crem-and-depth-slowed|this does not decide it]].

<details class="data" markdown="1"><summary>What the events in the recording have in common <span id="fold-the-events-averaged-one-after-another-and-a-control"></span></summary>

::sound analysis/depth-order/DEPTH-event-averaged.mp3 | One event with its color averaged over the 28 most typical, made by this project and played four times
::sound analysis/depth-order/DEPTH-event-averaged-control.mp3 | The result of the same procedure on 28 moments chosen at random
::sound analysis/depth-order/DEPTH-event-12-in-a-row.mp3 | The twelve most typical events, one after another and not averaged

::sound analysis/depth-order/DEPTH-word-averaged-left-cleaned.mp3 | The average of all 88, played three times, and then the most typical real one, with the noise reduced. No conclusion was drawn from it

</details>

### Certainty

The table concerns the sound only.

| Conclusion | Comparison | Alternative explanation | Certainty |
| --- | --- | --- | --- |
| 574016 and BRINE hold parts of DEPTH's recording | Whole pieces 0.97 or more, others at most 0.56, pieces played backward 0.40 | A new performance. It would not agree wave for wave | Proven |
| Numbers of all 101 files | One starting number gives 6,621 of 6,621 clips | Chance. It would agree with about 66 clips | Proven |
| The numbers follow the recording | All 22 neighbors known from 574016 and BRINE are one file apart | Pieces filed in another order. The 22 pairs would be scattered | Proven for the 22 joins, very likely for the others |
| Not a file played as bytes | 16 of 20 files made for the test were found, after two repairs of the test | A file played correctly. This predicts the same result | Very likely |
| One track with pauses in BRINE | Resumes within 0.009 seconds. A muted track that runs on would have moved by 28 seconds or more | Separate cuts, laid end to end. This predicts the same steps | Likely |

## The top row

The first row of the picture is all pure black or white, in groups of irregular length, and HARVEST has the same marks. They are not letters in the usual computer code, and [[harvest#marks-in-the-top-row|have not been read]].

::evidence analysis/widths-and-delock/harvest_top_row.txt | the row, and the attempts

<details class="data" markdown="1"><summary>Commands that repeat the measurements, and the expected output <span id="fold-repeating-the-measurements-the-commands-and-what-they-should"></span></summary>

The commands are run in the project folder. `PYTHON` has numpy, scipy and Pillow; `WORK` is an empty folder; ffmpeg is needed.

```
PYTHON -I -B analysis/depth-page/counts.py
PYTHON -B analysis/depth-page/pieces.py
PYTHON -B analysis/depth-page/check.py
D="one-offs/twitter/depth-joined/DEPTH concat-EZjXKBDxSE0.mp4"
PYTHON -I -B analysis/depth/read_pictures.py "$D" WORK/p.npz
PYTHON -I -B analysis/depth/clips.py WORK/p.npz WORK/c.npz
PYTHON -I -B analysis/depth/sounds.py "$D" WORK/c.npz WORK/s.npz
```

- `counts.py`: 29,747 clips, 254 absent; 118,988 pixels, largest difference 12 by the average color of each frame (13 by the middle value used above); at most 0.087 in wrong places.
- `pieces.py`: nine pieces in 574016, a middle step of 2.302 seconds; pieces 54 and 39 in BRINE 8.
- `check.py`: the handshake at 0.989 in piece 37, 0.988 in piece 36.
- The last three, on the shorter joined video: 661 clips, 8 of them silent, and 100 different sounds.

</details>

## Links

- [DEPTH audio, incomplete](https://www.dropbox.com/s/q9ah64v8rszhz3t/DEPTH_Audio.7z?dl=0)
- [Twitter search for the series](https://twitter.com/search?q=%E2%99%90DEPTH%20from%3Aunfavorablesemi&src=typd)

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **Wrong places in HARVEST.** Earlier statement: at most 7% of pixels agree. Corrected: 8.7% of those not black, 64.5% of all.
- **Background noise.** Earlier statement: all 100 pieces agree within 0.8 decibels. Corrected: two group medians do.
- **Absent numbers.** Earlier statement: scattered singly. Corrected: 196 of 254 are.

</details>
