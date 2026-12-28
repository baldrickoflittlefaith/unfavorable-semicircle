---
title: BRILL
names: ["brill composite#the-picture", brill video, brill videos]
family: BRILL, also on the second channel
families: [brill-family]
tags: [BRILL picture, one pixel per clip, speech, voice says letters or numbers, found by the community, in the 2022 answers, lost videos, short clips]
summary: "About 40,000 numbered five-second videos from February and March 2016. Each shows one color with ten tiny dots, and nearly all have one spoken letter or digit. In the order of the numbers, 1,000 to a row, the colors form the upper edge of a picture. The letters and the dots look random. No message was found, but a short or encrypted one is not excluded."
date: 2016-02-14
until: 2016-03-09
count: "about 40,000"
held: "29,259"
group: first
state: solved
shows: "The [[brill-family|BRILL picture]]: a pale disc in a dark, grainy field"
channel: "[[first-channel|First]] and [[second-channel|second channel]]"
sources: [BRILL, BRILL_Composite]
was: [brill-second-channel]
evidence:
  - analysis/brill-page/v2/claims.tsv | each main statement of this page and its source
  - analysis/brill-page/v2/fresh.py | the main numbers, measured again by a second program
  - analysis/brill-page/v2/fresh.txt | its results
  - analysis/brill-page/v2/draw2.py | the pictures of this page
  - analysis/brill-page/v2/draw.py | the count of dots, and earlier pictures
  - analysis/brill-page/v2/reader.txt | how many videos would be copies without their dots, and the numbers heard live after 29273
  - analysis/brill-genuine/CHECKS.txt | the test of the 840 rows that no video shows, its failed marks included
  - analysis/lost-frames/recover.txt | how reliable the recovered colors and dots are
  - analysis/brill-page/measure.py | the numbers on this page (dates, pauses, colors against the picture, the last hundred, six lost videos)
  - analysis/brill-page/measure.txt | its results
  - analysis/brill-page/CHECKS.txt | the marks for the checks of December 25, 2026, set before they were run
  - analysis/brill-page/width.txt | the width of the picture, from the videos alone
  - analysis/brill-page/brill_b_dots.txt | the dots of BRILL B compared with those of BRILL
  - analysis/brill-page/clocks.txt | the two times stored in the files, and the videos posted out of order
  - analysis/brill-page/draw.py | the count of the sounds
  - analysis/brill-page/draw2.py | the width
  - analysis/brill-page/v2/pauses.py | the pauses before and after each character, and their picture
  - analysis/brill-page/v2/pauses.txt | its results
  - analysis/mnat-repo/first/seven_letters.txt | the same with older lengths, in BRILL and four seasons
  - analysis/mnat-round13/seven_youtube.txt | the length of each recording, down to 0.001 of full height
  - transcripts/retranscribed.csv | every first-channel video, retranscribed
  - transcripts/brill-second-channel.csv | BRILL 50000 to 50099, one row per video
  - analysis/hunt/tr2.py | matches each of those soundtracks to the known clips
  - analysis/letters-page/numbers.txt | how evenly BRILL uses its sounds
  - analysis/original-series/database_zone.txt | why the old database's times are UTC
  - analysis/brill-37067.py | matches the sound of the one recovered later video
  - sources/web-finds/reddit/lost_brill_transcripts_by_ear.tsv | what people heard in lost ones
---
BRILL is a series of about 40,000 very short YouTube videos, numbered from 0 and posted in February and March 2016. Each shows one still color while [[unknown-voice|a man's voice]] says one letter or digit. Together the colors form a [[composites|composite]]. In the order of the numbers, with 1,000 videos to a row, the series makes up the upper edge of this picture:

::image analysis/brill-page/v2/whole.jpg | The whole picture, 1,000 × 1,000 pixels, as a Twitter account posted it in 2022, with a scale added by this project. Blue marks the rows of the short videos held, 0 to 29273. (Held as well are 37067, in row 38, and 50000 to 50099, at the start of row 51.) Orange marks rows known in part from longer videos of 2016, and gray marks rows known only from the picture of 2022

::video brill@28550 | BRILL 28550. The playlist contains the other videos, except the short [[brill-49999|BRILL 49999]], which is on a page of its own

::image analysis/brill-page/v2/pixels.png | Eight videos in a row (top), and the same eight as pixels of the picture, much enlarged (bottom). The rows above them belong to earlier videos. The black pixel is a number without a video

This project holds 29,259 of the videos: 29,159 from the [[first-channel|first channel]] of Unfavorable Semicircle and 100 from the [[second-channel|second]]. Nearly all the others were lost when YouTube suspended the first channel on February 25, 2016.

| Statement | Certainty |
| --- | --- |
| The number of a video is its [place in a picture](#the-colours-make-a-picture), 1,000 pixels to a row | Proven for the videos held. Videos 1,000 numbers apart agree in brightness at 0.855, and those more than 50 numbers away from that at 0.10 at most |
| In the [version of 2022](#the-version-of-2022), the 840 rows that no video shows were enlarged by the same method as the rows above | Very likely |
| Those 840 rows already existed in 2016 | Likely, because an addition made in 2022 by the same method would look the same |
| The first channel [reached number 40220](#what-is-missing) | Proven. A database saved on February 26, 2016, lists it with its time, and two people named it then |
| About 10,850 of its videos are lost | Very likely, to within a few percent |
| The lost videos [continued the same picture](#what-survives-of-the-lost-ones) | Proven for four that can be compared one by one. Very likely for the rest |
| The [pause before a video](#pause) grows with the length of the character spoken in it | Proven. The correlation is 0.93, and for the pause after a video 0.00 |
| How the [letters](#what-the-voice-says) were selected | Unknown. They look like random selections, and so would a well-encrypted message |
| The [dots](#the-dots) are random | Very likely |
| The dots were added to make every file different | Possible |
| What the picture shows | Unknown |

## The picture <span id="the-colours-make-a-picture"></span>

Every video lasts five seconds and shows one still frame of 50 × 50 pixels: a single color with ten dots of one pixel each. Its main color (the median) becomes one pixel. Video 0 is the first pixel of the first row, video 999 the last, and video 1000 begins the second row. Tomas F (tomasfra) [published this picture](https://www.reddit.com/r/UnfavorableSemicircle/comments/4fb78z/) on April 18, 2016. rossreed88 [had asked for such a mosaic](https://www.reddit.com/r/UnfavorableSemicircle/comments/4ajzlq/) in March.

The width of 1,000 [[composites#finding-the-width|follows from the videos alone]]. The brightness of each video was compared with that of the video 2 to 5,000 numbers later. Of all distances from 100 to 1,900 the best is 1,000, with a [[words#term-match-correlation-or-likeness|likeness]] of 0.855 [@1]. At 999 and 1,001 it is 0.82, and more than 50 numbers away at most 0.10.

::image analysis/brill-page/width.png | Likeness of videos at each distance in number. The peak at 1,000 is the row above, and those at 2,000, 3,000 and 4,000 are the rows above that

Just before BRILL 0 the channel had posted [[brill-b|BRILL B]], 50 seconds of silent blue-green with the description "1000". Yam0048 [suggested in May 2016](https://www.reddit.com/r/UnfavorableSemicircle/comments/4i61uk/) that this was the size of an image. No statement of the creator confirms it.

### The version posted in 2022 <span id="the-version-of-2022"></span>

[[june-2022|A Twitter account that is likely the creator's]] posted the whole picture in June 2022. Its upper edge can be checked without relying on the account. The brightness of 29,158 videos, numbers 0 to 29273, was compared with the pixels of the same numbers. The likeness is 0.984 [@2]. Moved by one place it is 0.868, by five 0.635, and by 500 0.027. [[brine|BRINE]], sixteen longer videos of May 2016, [[brill-family|agrees with the picture down to row 160]], as far as it shows its pixels.

The other 840 rows are in no video. The evidence for them is a regular pattern of small patches of gray, whose borders do not fall evenly but crowd together at every 4.411th column and every 4.419th row on average. Patches of 4 × 4 pixels would have this spacing after an enlargement by about a tenth. The picture was therefore very likely [[test-log-pictures#was-brills-picture-enlarged-from-a-smaller-one|enlarged from 907 × 905 to 1,000 × 1,000 pixels]]. [[test-log-pictures#are-the-840-rows-of-brill-that-only-the-2022-copy-shows-genuine|A test]] compared the pattern above and below row 160:

- The columns crowd at the same places in the videos of 2016 and in the 840 rows, to within 2 degrees, where 360 degrees are one period. The rows agree within 7 degrees. The pattern is in place in all 24 parts of 140 × 250 pixels into which the 840 rows were divided.
- Rows that were painted after the enlargement without knowledge of the pattern, or patched together from the videos, are excluded, because they would break it. Twenty patchworks made by this project have none, and rows copied straight down lose that of the rows. An enlargement of the whole only in 2022 is excluded as well, because the videos of 2016 already have the pattern at the same places.
- Several possibilities are not excluded. The picture may have been assembled from several sources, or altered, before it was enlarged. The maker may have added the lower rows only in 2022, enlarged in the same way. A forger who knew the pattern, that is both distances of 4.4 pixels, could have imitated it, though no report of it before December 2026 is known. An alteration smaller than the 24 parts could be missed.

The lower rows were very likely enlarged by the same method as the upper ones, whether together with them or later [@3]. This is not proven, because a first test of the rows had failed and the test above was added after it. That the lower rows existed when the videos were made is only likely, since an addition in 2022 would look the same.

### The subject of the picture <span id="what-the-picture-may-show"></span>

The picture has a pale disc near the top, in a dark, grainy field that becomes paler downward, and is crossed by thin colored lines. At the lower right is a small black spot in a yellow area. The account of 2022 called it a "heavily modified picture of the sun." The account is [[answers|likely the creator's]], but nothing in the videos confirms the statement. Two searches among 5,925 public pictures and video frames found no original.

<details class="data" markdown="1"><summary>How the original of the picture was searched for <span id="fold-the-two-searches-their-controls-and-what-they-could-not-find"></span></summary>

- The picture without its colored lines was [[test-log-pictures#brill-among-public-pictures-of-the-sun|compared]] with 1,171 photographs of the sun, eclipses and sky, and with 630 unrelated pictures as a control. The score adds two likenesses, so an identical picture has 2. The best of the first group scored 1.51 and the best of the second 1.41.
- The places of its main shapes were [[test-log-pictures#brill-and-the-black-sun|compared]] with 5,925 stills and video frames, the 1,801 pictures of the first search among them. Of these 2,582 were unrelated. On a scale where BRILL itself has 0.73, the best unrelated image reached 0.73 and the best candidate only 0.67.

An original that was cropped below 35%, bent or painted over would not have been found.

</details>

## Course of the series <span id="what-happened"></span>

BRILL 0 was posted on February 14, 2016, at 02:12 UTC. The rest followed day and night, usually about 21 seconds apart. Between 24000 and 24001 the channel paused for 37 minutes and posted [[quot|QUOT]], ten seconds of flickering purple. The last one known is BRILL 40220, on February 25 at 15:49 UTC. RazzarPG noticed that [the uploads had stopped](https://www.reddit.com/r/UnfavorableSemicircle/comments/47jjg1/), and at 18:54 UTC several people reported [[history|the suspension]].

The uploads continued on the second channel about seven hours later ([that night in the timeline viewer](/wiki/timeline-viewer#2016-02-25T14:30/2016-02-26T05:00)). On February 26 it posted the long [[brill-49999|BRILL 49999]], a video of 22 minutes that shows the top 50 rows of the picture at one pixel for each frame. It ran too fast for its 30 frames a second, and [[true-sizes|about one pixel in five]] was lost. On March 9 [[n-brill|N* BRILL]] followed, which joins BRILL 0 to 5000, then a second, short BRILL 49999, and [BRILL 50000 to 50099](/wiki/brill?video=50000).

### The jump from 40220 to 49999 <span id="why-the-numbers-jump-to-49999"></span>

Counted from 0, pixel 49,999 is the last one in row 50. The long BRILL 49999 has the number of its last pixel, the short one is that same pixel, and BRILL 50000 starts row 51. No single video is known with a number from 40221 to 49998, likely because the long video had already covered them.

The posting of single videos resumed on March 9, but the short BRILL 49999 was not new. It is proven to be the last frame of the long video, [[test-log-dots#which-lost-clips-survive-inside-longer-videos-by-their-dots|with the same dots]], and was therefore finished 12 days before. When 50000 to 50099 were made is not known.

<details class="data" markdown="1"><summary>The test of the last hundred videos</summary>

Of BRILL 50000 to 50099 all but 50088 are held. Their brightness was compared with all 901,000 runs of 100 pixels inside a row of the 2022 picture. The best place, with 0.98, is the start of row 51, where their numbers put them. The neighboring rows reach 0.88, and no place more than ten rows away exceeds 0.72.

</details>

## Missing videos <span id="what-is-missing"></span>

In this section, "missing" refers to a number without a video, and "lost" to a video that was posted and of which no copy is known.

| Numbers | Videos | Colors known from videos of 2016 |
| --- | --- | --- |
| 0 to 29273 | 29,158 held, 116 missing | All but 12 |
| 29274 to 40220 | About 10,850 posted. One, 37067, is held in somebody's recording. The others are lost | [9,887 of 10,947 numbers](#what-survives-of-the-lost-ones), and 37067 |
| 40221 to 49998 | None known | About 8,832 of 9,778 numbers |
| 49999 to 50099 | 100 held, 50088 lost | 100 of 101 |

::image analysis/brill-page/v2/rows.png | Rows 1 to 50 of the picture, columns 401 to 700, with each pixel drawn twice as high as wide. The upper panel shows the short videos held. For the middle panel this project filled in the colors from the long BRILL 49999 and from BRINE, and black pixels are in no video. The lower panel shows the picture of 2022, which was not used for the middle one. Where the two overlap they agree

The [wall of clips](/wiki/clip-wall#brill&w=1000&cell=2) shows the numbers up to 40220 with one square for each video, and [the same with the colors from the longer videos](/wiki/clip-wall#brill&w=1000&made=1).

Nearly every copy of the first channel comes from one big download, which stopped at BRILL 29273 on February 22. A database kept by people who followed the channel, [saved on February 26, 2016](https://web.archive.org/web/20160226003608/http://unfavorablesemicircle.com/database), counts 88,282 videos and lists BRILL 40202 to 40220 with their times. Without the videos of other names 40,010 are left for BRILL, and 10,851 of them are not held [@4].

The database may be incomplete, or may list videos that were never public. The first error can add at most 95, because there are no more numbers. The second is likely small, because a listener, jegeizuaou, heard 146 of the 149 numbers in two runs near the end live.

<details class="data" markdown="1"><summary>How the number of lost videos was calculated <span id="fold-the-116-early-gaps-the-witnesses-for-40220-and-the-arithmeti"></span></summary>

jegeizuaou wrote down live what the videos said, in two runs: 39448 to 39548, without 39489 and 39528, and 40173 to 40220, without 40201. A number that was not heard may still have been posted.

The 116 numbers up to 29273 were likely [[posting-machine|failed uploads]], after which the script went on to the next number. RazzarPG [saw it](https://www.reddit.com/r/UnfavorableSemicircle/comments/47jjg1/) "sometimes skipping 1." The usual pause across a single missing number is 32 or 33 seconds, depending on which gaps are counted, instead of 21. A video that was posted and later removed would also leave a longer pause. Two collections at archive.org [[test-log-files#brills-116-gaps|lack the same 116]]. At least 94 of the 116 had been made: 18 are in [[n-brill#it-contains-lost-videos|N* BRILL]], with their characters, and 76 more in the long BRILL 49999, [[test-log-dots#which-lost-clips-survive-inside-longer-videos-by-their-dots|each with dots of its own]] (proven). BRINE has the color of 10 others.

Two people named the last number:

- TheAmazombie, who was watching when the channel was closed, [wrote on the same evening](https://www.reddit.com/r/UnfavorableSemicircle/comments/47lyk9/) that the last video was BRILL 40220.
- In March 2016 Yam0048 [put the last one at "40220?"](https://www.reddit.com/r/UnfavorableSemicircle/comments/4aq0qa/).

The numbers from 0 to 40220 are 40,221, so 211 of them had no video: the 116 up to 29273 (0.4%), and 95 of the 10,947 after it (0.9%). Of the 40,010 videos 29,158 come from the big download and one, 37067, from a recording, which leaves 10,851. The rate of failures would thus have doubled at the end. If the database missed videos, more are lost.

The database labels its times as New York time, but [[history#when-was-the-ban|they are UTC]].

</details>

### What survives of the lost videos <span id="what-survives-of-the-lost-ones"></span>

The long BRILL 49999 is [[test-log-dots#does-the-long-brill-49999-show-the-dots-of-the-lost-brill-videos|proven]] to have been put together from the finished frames of the series, with their dots. For 399 held videos, the dots agree with those in the frame of the same number at 0.707, and with those of other numbers at 0.00 [@5]. The long video has 8,643 of the 10,947 numbers from 29274 to 40220 (79%); the rest fell to its loss of one pixel in five. BRINE has the colors of 1,244 more, but other dots. Videos of 2016 thus give the colors of 9,887 numbers (90%) [@9]. About a hundred of these numbers never had a video, and which ones is unknown.

This project [[test-log-dots#can-the-frames-of-the-lost-brill-videos-be-put-together-again|put the frames together again]] in [a table](/wiki/file/analysis/lost-frames/lost-frames.tsv.gz) with 45,827 dots. In a test on 200 held videos the method found 59% of the dots, and 9% of those it gave were false. Sound and character are not recovered.

Material saved in February 2016 shows whether the frames of the long video equal the videos that were posted. [Two](http://i.imgur.com/N2AraFz.jpg) [screenshots](http://i.imgur.com/Rlmh9gG.jpg), by a user whose account has since been deleted, show the small pictures of five lost videos. One of the five, 40183, was dropped by the long video. Each of the other four is proven to [[test-log-dots#can-the-frames-of-the-lost-brill-videos-be-put-together-again|fit the frame of its own number]] better than any other of the long video's 39,474 frames.

::image analysis/brill-page/v2/witnesses.png | Two lost videos, brightened by this project. The upper row shows the small pictures in the screenshots, whose black parts were cut off or covered. The lower row shows the frames of the same numbers in the long BRILL 49999, blurred by compression. Orange circles mark dots found at the same place in both, 6 of 8 and 5 of 6

Two further sources agree. A picture by MWire shows the dots of about 276 videos laid over each other. Their places agree with those in the long video at 0.367, and thirty other blocks of numbers give at most 0.048. Delix72 [called](https://www.reddit.com/r/UnfavorableSemicircle/comments/47musf/) BRILL 39517 to 39600 and an earlier batch white, orange and bright yellow, and [[test-log-original#did-the-lost-brill-videos-have-the-colours-of-the-2022-picture|these stretches are among the brightest and yellowest]] of the picture of 2022. For the rest of the lost videos the same is inferred, because the long video fits wherever it can be tested.

A recording of 37067, which [somebody posted](https://www.youtube.com/watch?v=nTceMc5r1Jw) on the day of the suspension, [[test-log-letters#the-lost-brill-37067|says 8]]. The characters of 148 others were written down by ear at the time, all but two by jegeizuaou, and cannot be checked.

<details class="data" markdown="1"><summary>Brightness of six lost videos compared with the picture of 2022 <span id="fold-brightness-of-six-videos-against-the-picture-of-2022-the-fiv"></span></summary>

::image sources/web-finds/imgur/N2AraFz.png | One of the screenshots, in which BRILL 40182 stands between 40208 and 40210. The colored strip at the right edge of the first is a fault in YouTube's small pictures. The length 0:06 is likely rounded up

| Video | Brightness seen, 0 to 255 | In the 2022 picture | In the long BRILL 49999 |
| --- | --- | --- | --- |
| 37067 | 24 | 33 | Dropped |
| 40181 | 24 | 18 | 25 |
| 40182 | 25 | 24 | 26 |
| 40183 | 48 | 50 | Dropped |
| 40208 | 12 | 14 | 14 |
| 40210 | 25 | 28 | 27 |

The mean difference from the 2022 picture is 4 levels. Six places picked at random from its dark parts typically differ by 19, and came this close in 4 of 10,000 tries. Five of the six stand close together, so this check alone would miss a different picture in part of the gap.

</details>

<details class="data" markdown="1"><summary>MWire's picture: the 1,045 places that could be read from it</summary>

On February 24, 2016, MWire [laid the dots of a block of videos over each other](https://www.reddit.com/r/UnfavorableSemicircle/comments/47da3u). MWire described the block as BRILL 31089 to 32084, but the comparison with the long video shows that the picture holds only about 31810 to 32085.

::image analysis/reddit-reading/lost-dots-two-witnesses.png | The dots of about 276 lost BRILL videos, as placed in MWire's picture of February 24, 2016 (left), as placed in the long BRILL 49999 (middle), and both together (right). On the right, white dots are in both, orange ones only in MWire's picture, and blue ones only in the long video, which leaves out one number in five

MWire downloaded these videos and removed the background of each. The videos are not held here, and no link to MWire's files was found. MWire warned that the dot sizes are unreliable; in the videos held every dot is a single pixel.

[[test-log-dots#the-dots-in-mwires-picture-of-lost-brill-videos|1,045 dot places]] could be read. They lie on the same 50 × 50 grid as those of the surviving videos and are spread in much the same way. The picture fills fewer than half of the 2,500 places, because it holds about 276 videos and not 996.

</details>

## The voice <span id="what-the-voice-says"></span>

There are 37 different sounds, all cut from [[unknown-voice|one recording]] of a man reading: the 26 letters, the 10 digits, and "A, B, C" ([BRILL 10](/wiki/brill?video=10) is an example), which is [[test-log-letters#how-the-clips-were-cut-from-the-reading|the first five seconds of the whole recording]], cut off by the length of the video. BarnardsLoop [reported it](https://www.reddit.com/r/UnfavorableSemicircle/comments/47hyk8/) on February 25, 2016, and Tomas F [gave the number 37](https://www.reddit.com/r/UnfavorableSemicircle/comments/4fv0l8/) on April 21.

No meaning has been shown in the order of the letters. Each sound is used about equally often [@6], whereas a text in English would use E over a hundred times as often as Z:

::image analysis/brill-page/sounds.png | Number of videos that use each sound. The star is "A, B, C". If each sound is picked at random, the rarest and commonest usually stay between the dashed lines

The same sound comes twice in a row 758 times, and chance would give about 785, give or take 28. The letters [[letters#characters-and-pictures|are also unrelated]] to those of [[nil|NIL]], a series on Twitter that shows the same picture. This excludes plain English, and English with its letters exchanged for others, but not good encryption, which would look just as even.

"A, B, C" is as frequent as each letter, which fits a program that picks any of 37 files, one of them the whole recording. This leaves open how the letters were picked, and TheAmazombie [suggested](https://www.reddit.com/r/UnfavorableSemicircle/comments/47hyk8/) that it might separate words. NIL's letters are proven to have been [[posting-machine#random-numbers|selected by a random number generator]]. The simple forms of that generator [[test-log-letters#did-one-running-generator-pick-brills-letters-or-the-original-series|do not fit BRILL's letters]], so how these were selected is open. The largest search for hidden messages covered only the [[original-series|original series]], the older numbered videos of the first channel. [[letters|The spoken letters]] has the full argument.

### The pause before each video <span id="pause"></span>

The program waited longer before a video with a long recording:

::image analysis/brill-page/v2/pauses.png | Pause and length of recording for each of the 36 characters. A point shows the length of the recording of one character, and the mean pause between the previous upload and the videos that contain it. Eight are named

The correlation between the length of the pause before a video and the length of the recording is 0.93 [@7]. For the pause after a video it is 0.00, and chance alone stays within 0.33 in 95 of 100 cases. The community member [[investigation#mnat|mnat]] found this dependence and [published it on December 25, 2026](https://github.com/MaheshNat/unfavorable-semicircle). The length is very likely the cause, because the same holds in [[season-17|season 17]], half a year earlier. The pauses follow the characters and add no information of their own.

<details class="data" markdown="1"><summary>How the pauses were measured <span id="fold-how-the-pauses-were-measured-and-mnat-s-seven-characters"></span></summary>

1. The test uses the upload times of the videos, and the length of each character's recording before the silence that fills the video to five seconds.
2. For each character, the pauses between its videos and the number before were averaged, without pauses over a minute and without the longest tenth.
3. The pause is 16.7 seconds before an 8, whose recording lasts 1.48 seconds, and 22.5 before a Y, which lasts 2.20. One more second of recording adds about 6.8 seconds, more than playing the sound would take. The program thus likely made or sent the file during the pause. In season 17 the correlation is 0.90 before a video and 0.28 after it, among only ten digits.

mnat also stated that seven characters, 1, 4, 8, 9, F, V and X, have the shortest recordings, and that length explains 84.2% of the differences between the pauses. [[test-log-files#do-seven-short-recordings-change-the-pause-before-nils-tweets|This project confirms both]]; its own share is 84 to 87%, depending on the kind of average. In BRILL the pause grows evenly with the length. In NIL these seven characters stand apart: the pause before them is longer by 49 to 105 thousandths of a second.

</details>

<details class="data" markdown="1"><summary>What the voice says in the last hundred videos, and where the other transcripts are <span id="fold-transcripts-the-last-hundred-videos-and-the-source-for-the-o"></span></summary>

These are BRILL 50000 to 50099, transcribed here for the first time [@10]. `*` is "A, B, C", and `.` is the missing 50088:

```
50000 6BEU0Z0VKAKU3524Z5Q4DP7T4
50025 I6EBAXSIOMQMZJ2UYPD7EQB2X
50050 *5EROWIBUPR3*URBB6ZBPA*PF
50075 Y0ND921W5ICO9.HR37RG6PJXC
```

Tomas F's [older transcript](http://tomasf.se/projects/semi/transcription.html) of the other videos confused some letters that sound alike. This project [[unknown-voice#which-sound-is-which|corrected it]].

::evidence transcripts/retranscribed.csv | what each video says

</details>

## The dots

::image analysis/brill-page/v2/frames.png | Single frames of three videos. Dots close to the background color are hard to see

Each video was drawn with ten dots of one pixel, of which those close to the background cannot be seen. [[test-log-dots#what-are-the-dots-in-brill-videos|A test of all 29,158 videos]] found every place in the frame used about equally often, and the red, green and blue of each dot like three separate random numbers. No link was found to the number, the letter, the color or place in the picture, or the next video [@8]. Well-encrypted data would look random as well, so a hidden message cannot be excluded.

::image analysis/brill-page/v2/dots.png | Number of dots found by the program in the 8,238 videos from 21002 on, whose files are the better copies, and in 1,500 frames that this project drew with ten random dots and compressed. Fewer than ten are found where a dot is close to the background. More than ten are traces of compression counted as dots

Tomas F [suggested in May 2016](https://www.reddit.com/r/UnfavorableSemicircle/comments/4hyvgu/) that the dots make every file different, because YouTube does not accept the same video twice. The alternative explanation is that the program drew dots on every plain picture, whether or not they were needed.

- The suggestion is supported by the small number of combinations. The 29,158 videos have only about 3,490 different pairs of color and sound, so that without dots 88% would have repeated an earlier video. In the original series [[missing-repeats|exact copies are missing]], as the suggestion requires.
- It is weakened by videos that did not need the dots. [[test-log-dots#which-videos-have-dots-and-were-they-there-to-make-files-differ|Long videos have dots too]], 22 of 24 with a plain color, although no two of them would have been alike. So have [[cab|CAB]], [[el|EL]], [[ria|RIA]] and [[lee|LEE]] on Twitter, which accepted exact copies. The copies missing from the original series may also have been skipped by the script.

Neither explanation has been confirmed.

<span id="comparison-with-brill-b"></span>[[brill-b|BRILL B]] has ten dots as well, each in a ring that BRILL's dots lack. Their places and colors [[test-log-dots#do-brill-bs-dots-follow-the-rule-of-brills-dots-and-is-brills-width-visible-without-the-2022-picture|fit the same random rule]], as far as ten dots can show.

## The files

<details class="data" markdown="1"><summary>What the files show about their format and the order of posting <span id="fold-the-change-of-format-at-21002-the-two-times-stored-in-the-fi"></span></summary>

<span id="our-copies-change-at-21002"></span>YouTube keeps several copies of every video, some better than others. The BRILL files held here up to 21001 are one kind of copy (format 18, picture and sound in one file), and those from 21002 on are a better kind. [[test-log-files#why-do-the-brill-files-change-at-21002|The videos themselves do not seem to have changed there]]: 100 videos of March 9, 2016, that somebody saved as the first kind look and sound just like the early ones. Why the person who saved the series received another copy from that point on is unknown. The main color of each video is the same in both kinds, so the picture is not affected. The dots are: before 21002 most of them have lost their color.

Every file has a time of its own, and the 20,920 files up to 21001 also carry one in their header. The later format has none. The numbers give the true order, so the two can be compared. Among neighboring numbers the header time puts [[test-log-original#does-a-second-clock-in-the-video-files-give-a-better-order|896 pairs in the wrong order]], and the file time 1,076. The header time is thus somewhat better, though not reliable. This page uses the file time, which all videos have. The header time gives the same relation of pause and recording (0.905 against 0.907, with an older measure of the lengths), and it confirms that the latest videos were late: BRILL 9540 is 84 places behind in both.

By the times stored with the files, some videos came late: 114 of the 29,158 stand five or more places behind their number, and eight stand 20 or more. The latest, [BRILL 9540](/wiki/brill?video=9540), came 84 places late. On the last day RazzarPG and a user whose account has since been deleted saw the same happen: BRILL 40182 was absent after 40181 and appeared after 40208. A repeated attempt and a delay at YouTube would look alike.

</details>

## Open questions <span id="what-we-still-dont-know"></span>

- Whether anybody else saved videos after 29273. A copy would give the lost letters.
- Whether the lower 840 rows existed in 2016, and which photograph the picture was made from, if it was one.
- Whether the letters or the dots hold a message that looks random because it is encrypted.
- What the name means. Nothing favors any of the suggestions.

<details class="data" markdown="1"><summary>Suggestions for the name</summary>

People have suggested *brilliant*, Braille, the German *Brille* (glasses), and the [fish](https://en.wikipedia.org/wiki/Brill_(fish)), since a later series is called [[brine|BRINE]]. Others are a town in the game world of Warcraft, which [[references#hearthstone|Hearthstone]] shares, the [Brill tagger](https://en.wikipedia.org/wiki/Brill_tagger) that labels words by computer, the [Brill Building](https://www.reddit.com/r/UnfavorableSemicircle/comments/4bpzpl/the_brill_building_sound_by_1962_the_brill/) in New York, and the publisher [Brill](https://brill.com).

</details>

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- The seven characters 1, 4, 8, 9, F, V and X were said not to form a group. They are the seven shortest recordings; the older measure had cut off the quiet end of the A. With the better lengths the correlation of pause and length is 0.93, not 0.91.
- The long BRILL 49999 was said to show the dots of 8,643 lost videos. It shows those of 8,643 numbers. About a hundred of the 10,947 numbers after 29273 likely never had a video.
- The number of 37 sounds was dated to May 2016. Tomas F had given it on April 21.
- The 840 rows known only from the picture of 2022 were said to belong very likely to the same picture. The test shows that they were enlarged together with the upper rows, or in exactly the same way. That they existed in 2016 is likely.
- The purpose of the dots was given as likely. It is possible: long videos and series on Twitter, which did not need it, have dots too.
- The scale beside the whole picture left out the held videos below row 30.

</details>
