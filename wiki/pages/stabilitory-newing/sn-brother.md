---
title: ⊕BROTHER
finds: [brother video, brother videos]
tags: [picture from bars, moving picture, computer file as sound, sound used again, found by the community, game file]
summary: "The first series of the channel Stabilitory Newing: 56 three-minute videos of jumping bars, with 11 soundtracks between them. Together they hold one picture of 100 × 100."
date: 2016-09-03
until: 2016-10-09
count: "56"
held: "all"
group: stabilitory-newing
state: partly solved
shows: "A picture 100 × 100"
length: "3:00 each"
channel: "[[stabilitory-newing|Stabilitory Newing]]"
sources: [Stabilitory_newing, BROTHER, "https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl | mnat's list of findings: the records stabilitory_newing_hides_dark_rectangles, stabilitory_newing_brother_red_picture and stabilitory_newing_brother_green_values"]
evidence:
  - analysis/newing-page/measure.txt | the count of the bars and the likeness at each row length
  - analysis/sn-clock/cross.txt | the samples of ⊕RATE compared with those of ⊕BELT
  - analysis/snb-overlay/confirm.txt | the shared samples, confirmed by a second program
  - analysis/mnat-repo/first/brother_levels.txt | which color levels the bars allow, and the test of green
  - analysis/sn-bars/boxes.c | reads the hidden numbers from the dark rectangles
  - analysis/sn-bars/colour_brother.txt | how often such a reading is right
  - analysis/sn-dithering/lead_check.py | the separate check of the two kinds of dots
  - viewer/build.py | compares the soundtracks, bit for bit
---

⊕BROTHER is a series of 56 videos, numbered 0 to 55, on the related channel [[stabilitory-newing|Stabilitory Newing]]. Each shows a row of white bars that change height once a second:

::video brother/0

The height of one bar, followed through all the videos, gives a picture. [[stabilitory-newing#from-one-bar-to-a-picture|The method]] is the same for all three sets of the channel.

::image SN.brother.png | Picture obtained by N25_CT13, a member of the community, in 2025 from the height of the third bar over time, 100 to a row

The series ran from September 3 to October 9, 2016. A separate [[brother|♐BROTHER]] began on the main channel on September 23, nearly three weeks after it. The two may be meant as brothers, but the link has never been explained. The pictures are not the same: a comparison found that unrelated pictures match as well.

## The picture

The size is 100 × 100. The first 55 videos have 180 sets of bars each, and the last has 100. The sum is 10,000, exactly 100 × 100[@1]. The [[words#term-match-correlation-or-likeness|likeness]] of heights 100 apart is 0.22 and of heights 200 apart, which is two rows, 0.28. At 99 and 101 it is 0.11 and 0.14[@1]. Two rows score higher than one, which agrees with a weak link between dots two rows apart that is itself unexplained.

The last video stops early. The bars of ⊕BROTHER 55 stop at 1:40, although its sound lasts three minutes. Its 100th height is the last one the picture needs, so this is very likely not a fault.

::video brother/55

::image analysis/sn-bars/pictures/brother-colour-filled-large.png | The picture in color, in which 63% of the pixels are partly estimated

[[stabilitory-newing#in-colour|How the color was worked out]] is explained on the page of the channel.

The picture has four levels a color. Each of red, green and blue is 0, 128 or 255, and one gray has 192 in all three. With these levels the bars rule out none of the 10,000 pixels. With the 16 standard colors of Windows they rule out 1,237, so that palette is excluded. [mnat](https://github.com/MaheshNat/unfavorable-semicircle) published both numbers on December 25, 2026, and this project's program gives the same[@2].

### The dark area above the bars <span id="dark-area"></span>

The black above the white bars is proven not to be plain. It is a stack of nearly black rectangles, one for each hidden number, each in its own shade and drawn over the one before. The upper edge of a rectangle shows a number even where [[stabilitory-newing#where-the-other-23-come-from|a smaller one in the same run]] holds the white bar down. Compression blurs the edges, so they can be read only with errors.

This project had used the edges for the picture in color above, without describing them here. On pixels whose color is known otherwise, they give the half value of blue rightly in 73% and the full value in 77%. Green is worse: its half value is found in 49% and its full value in 93%.

mnat described the rectangles in [a list of findings](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl) on December 25, 2026, with further tests, which this project has not repeated unless stated:

- The two copies agree. The edge of the last rectangle lies in the same row, to within one, at 73% of 2,012 places in two different copies of the videos. With the places shuffled it is 11%.
- Compression does not make the rectangles. When the same bars are drawn over pure black and compressed, no such steps appear.
- The hidden values read from the edges are right in 73 to 78% of cases on videos made for the test. mnat's red is this page's blue, because the order of the colors is assumed in both.

Green needs no dark area. In 1,981 pixels the white bars alone decide whether the green is above 128. Neighbors above one another agree there more often than in any of 1,000 shuffled copies: 6.1 standard errors, against 3.4 at most. Six filler numbers treated in the same way stay under 1.9. mnat found the same with another measure, and concluded that green shows the same diagonal pale band as red and blue. It is therefore the third color of one picture and not a second picture.

The top and bottom edges [[test-log-pictures#do-other-flat-pictures-join-up-with-copies-of-themselves-at-the-edges|continue one another]]: their bar heights are alike by 0.43, where neighboring rows inside reach 0.24 and none of 2,550 pairs of distant rows does as well. The left and right edges do not. The subject is not recognized. The community member tukkek thought it looked like a ♐ pointing north-west. N25_CT13 saw perhaps two semicircles. The 2022 [[answers|answers]] do not describe it.

### A wedge visible only in two colors together <span id="a-wedge-that-red-alone-doesnt-show"></span><span id="a-wedge-visible-only-in-two-colours-together"></span>

Each pixel's color is a mix of red, green and blue. In the dotted parts of this picture two facts are certain for every pixel: whether its red is full or half, and whether its blue is zero. Together they show that the dots are of two kinds. In most of the dotted area, a pixel with half red also has no blue. In a large wedge at the upper right the relation is reversed: a pixel with half red has some blue, and a pixel with full red has none.

::image analysis/sn-dithering/fig-brother-kinds.png | Four combinations of red and blue in the picture (left), and the same, smoothed (right). The colors are labels, not the real ones: orange is full red without blue, blue is half red with some blue, olive is half red without blue, and pale is full red with some blue

The red picture hides this, because about half the pixels are dark in both areas.

The division is not due to chance. The two facts were compared in squares of 10 × 10 pixels, on a scale from 1, always together, to −1, never together. In 35 squares the value is above 0.8 and in 7 below −0.8. When the blue values were slid to 63 wrong places, no square anywhere exceeded 0.51[@3]. The two kinds were noticed first and measured afterward. The program `two_kinds.py` repeats the measurement from the 56 videos.

What the wedge represents is unknown. The dots look nearly random, and [[test-log-dots#are-the-dots-in-stabilitory-newings-hidden-pictures-dithering|the method that made them could not be identified]].

## The sound

The 56 videos have 11 soundtracks. YouTube's automatic subtitles tried to read the sound as French or English, which gave the community a way to sort the videos. The community member beasterbrook noticed the subtitles in January 2017, and ShadowMorphyn [collected them](https://www.reddit.com/r/UnfavorableSemicircle/comments/5p8tkc/). KCat156 reported in the same thread on March 5, 2017, that the uploader had set the language of the videos to French. The words are guesses of the software and no speech. A comparison of the files confirms the sorting: the videos in each row have the same sound bit for bit, and no two rows do.

| Subtitle | Videos |
|---|---|
| au retour… | [0](/viewer#brother/0) · [3](/viewer#brother/3) · [6](/viewer#brother/6) · [11](/viewer#brother/11) · [20](/viewer#brother/20) · [28](/viewer#brother/28) |
| all roar oh | [1](/viewer#brother/1) · [10](/viewer#brother/10) |
| oh (twice) | [2](/viewer#brother/2) · [8](/viewer#brother/8) · [19](/viewer#brother/19) · [25](/viewer#brother/25) · [49](/viewer#brother/49) · [52](/viewer#brother/52) |
| pour un oui | [4](/viewer#brother/4) · [12](/viewer#brother/12) · [14](/viewer#brother/14) · [33](/viewer#brother/33) · [40](/viewer#brother/40) |
| oh (three times) | [5](/viewer#brother/5) · [7](/viewer#brother/7) · [18](/viewer#brother/18) · [26](/viewer#brother/26) · [41](/viewer#brother/41) · [46](/viewer#brother/46) · [47](/viewer#brother/47) |
| no subtitles | [9](/viewer#brother/9) · [16](/viewer#brother/16) · [22](/viewer#brother/22) · [30](/viewer#brother/30) · [34](/viewer#brother/34) |
| public le rens | [13](/viewer#brother/13) · [24](/viewer#brother/24) · [27](/viewer#brother/27) · [29](/viewer#brother/29) · [42](/viewer#brother/42) · [43](/viewer#brother/43) · [44](/viewer#brother/44) |
| vie pour perdre | [15](/viewer#brother/15) · [17](/viewer#brother/17) · [21](/viewer#brother/21) · [23](/viewer#brother/23) · [31](/viewer#brother/31) · [36](/viewer#brother/36) · [51](/viewer#brother/51) |
| no subtitles, second kind | [32](/viewer#brother/32) · [35](/viewer#brother/35) · [37](/viewer#brother/37) · [38](/viewer#brother/38) · [39](/viewer#brother/39) · [50](/viewer#brother/50) |
| rien pour un oui | [45](/viewer#brother/45) · [55](/viewer#brother/55) |
| Oh 400 | [48](/viewer#brother/48) · [53](/viewer#brother/53) · [54](/viewer#brother/54) |

Ten of the 11 soundtracks [[test-log-soundtracks#is-the-music-of-brother-one-score|are cuts from three longer pieces]], in which each continues exactly where the one before stops at 180 seconds. The pieces consist of 32, 16 and 13 (9 minutes), of 0, 48, 2, 5 and 4 (15 minutes), and of 15 and 45 (6 minutes), and the videos were posted in another order. The joins from 5 to 4 and from 15 to 45 are proven, that from 2 to 5 is likely, and the other four are very likely[@4]. The place of ⊕BROTHER 1 and the order of the three pieces are unknown.

::image analysis/brother-notes/votes.png | Result of 15 tests for each pair of soundtracks, which ask whether the second begins where the first ends. Seven pairs pass

::sound analysis/brother-notes/brother-5-then-4-and-15-then-45.mp3 | The last 7 seconds of ⊕BROTHER 5 and the first 7 of 4, then the same for 15 and 45, set together by this project at exactly 180 seconds

The sound is built from short recordings played at different speeds, like that of [[belt#the-sound|⊕BELT]]. One comes back five semitones lower in ⊕BROTHER 32 and 16. [[test-log-soundtracks#do-belt-and-brother-use-the-same-samples-at-different-speeds|At least one is shared between the two series]]: a fifth of a second of ⊕BROTHER 32 is in five of ⊕BELT's soundtracks, slowed down. The sound of ⊕BROTHER 16 [[test-log-soundtracks#which-soundtracks-share-a-recording-at-another-speed|returns in ⊕RATE]] with its samples 1.132 times slower. It is [[test-log-soundtracks#is-the-music-of-brother-one-score|not a slowed copy]]: up to 1:28 the same notes are played again, at a tempo 1.144 times slower.

One filter lies over the whole sound. All 11 soundtracks are weakened by almost 20 decibels at about 455 Hz and at 1,150 Hz, strengthened at about 1,050 Hz, and end at about 2,350 Hz, whichever sample plays. [[test-log-soundtracks#is-the-low-band-of-brothers-sound-a-row-of-stored-values|On the left side of ⊕BROTHER 16 this is proven to be a filter]][@5], because ⊕RATE holds the same recording without it. For the others it is very likely. The program `one_filter.py`, in the box "Check this page", finds the same two gaps in all 56 videos, at the half tones of 449 and 1,199 Hz.

::image analysis/sn-low-band/filter.png | The filter over the soundtracks. The upper graph shows the filter itself, from ⊕BROTHER 16 and the same recording in ⊕RATE. The lower graph shows the loudness by pitch of the 11 soundtracks (gray) and of ⊕RATE (orange)

Some of the samples are computer files. ⊕BROTHER 16 has the recording that opens [[rate|⊕RATE]], whose samples [[test-log-files#are-the-other-samples-of-belt-brother-and-rate-computer-files|are very likely pieces of computer files]] in part, so the same is very likely true of ⊕BROTHER 16. Those recognized [[test-log-files#what-are-the-sounds-of-belt-and-rate-in-which-every-second-value-is-constant|come from the Unreal Engine]], a program for making games. All 11 soundtracks hold nothing above about 2.4 kHz, so they cannot be tested as ⊕RATE was. The samples of [[belt|⊕BELT]] and ⊕RATE were laid over them instead. [[test-log-files#do-the-other-soundtracks-of-brother-play-the-samples-of-belt-and-rate|Two of the ten are proven to play the same samples]]: ⊕BROTHER 13 and 32, and the videos that share their sound. Samples that are very likely computer files fill at least 45% of ⊕BROTHER 32 and 10% of ⊕BROTHER 13. In the other eight no match was found, but most of their sound could not be judged.

::image analysis/snb-overlay/overlay.png | Samples shared with other series. The two upper graphs show the waves of ⊕BROTHER 13 and 32 with the matching samples of ⊕RATE and ⊕BELT laid over them. The lowest graph shows the speeds of the matched samples, measured from the nearest quarter semitone under 44,100 values a second

⊕BROTHER 5 and 4 play a list of numbers. From 1:00 to 1:50 the right side of ⊕BROTHER 5 plays one sample of 0.9 seconds 43 times, and ⊕BROTHER 4 plays it 15 times from 0:37 to 0:52. With the filter undone [[test-log-files#what-are-the-samples-of-brother-when-its-filter-is-undone|it is very likely a piece of a computer file]]: rows of 8 values in which numbers climb, jump from the highest to the lowest value of a byte, and climb on. ⊕BELT 0 and 14 hold lists of the same form. The file is unknown. Samples as slow as this one, with fewer than about 4,600 values a second, can be read in spite of the filter.

::image analysis/sn-restored/rows.png | The sample of ⊕BROTHER 5 and 4 in rows of 8 values (left), and a list of the same form in ⊕BELT 0 (right). Below each are the two numbers that move
::sound analysis/sn-restored/brother5-right-1m02-posted-then-restored.mp3 | ⊕BROTHER 5, right side, 9 seconds from 1:02: as posted, then with the filter undone by this project
::sound analysis/sn-restored/brother4-right-0m39-posted-then-restored.mp3 | ⊕BROTHER 4, right side, 9 seconds from 0:39: as posted, then with the filter undone by this project

The soundtracks of ⊕BROTHER 0, 2, 4, 5, 15, 45 and 48 very likely share one set of samples, and those of 13, 16 and 32 share another. No speech was found in any of the 11 with the filter undone, at speeds from a quarter to eight times.

ben's fractals thinks that the whole sound was slowed down 20 times, because it cuts off at exactly 2.4 kHz, one twentieth of the usual 48 kHz sample rate. The figure does not follow from this: a sound of 48,000 samples a second reaches only to 24 kHz, half its rate, so slowed 20 times it would end at 1.2 kHz. A cut at 2.4 kHz would fit a slowing of ten times. However, the end at about 2.4 kHz belongs to the filter described above, so it is no sign that the sound was slowed. In ⊕BROTHER 13 and 32 the shared samples run at quarter semitones under 44,100 values a second, as in ⊕BELT. Slowing the whole sound 10 or 20 times would have moved them off these steps, so neither is likely for these two. Slowing by 8 or 16 times would not show.

In November 2026 Lukidot reported hearing [[crimp|CRIMP]], slowed down, from about 2:30 in ⊕BROTHER 2. A search at up to 64 times slower did not find it. CRIMP fits no better than unrelated soundtracks: the middle best score is 0.36, against 0.31 to 0.38, where 1 is identical. A copy slowed by about 20 times or more with its pitch kept could have been missed. The test log describes [[test-log-soundtracks#is-crimp-slowed-down-in-brother-2|how this was tested]].
