---
title: BRING
family: Pictures
tags: [one pixel per frame, sound not explained, in the 2022 answers]
summary: "Six minutes of flashing frames that hold a picture of very likely 147 × 147 pixels, of which only every second one is kept. The picture is mixed with a copy of itself turned by a quarter. It has been called an aerial view of Canada, but a search of satellite pictures found no place. The sound is very loud tones and noise from an unknown source."
date: 2017-06-02
group: second
state: partly solved
shows: "A white block and streaks, very likely 147 × 147"
channel: "[[second-channel|Second channel]]"
length: "6:09"
sources: [BRING]
evidence:
  - analysis/second-pages/widths.txt | the search for a row length
  - analysis/second-pages/bring.py | lays the frames out at 147 × 147
  - analysis/bring-unmixed/CHECKS.txt | how the turned copy was mixed in: marks and results
  - analysis/second-pages/bring.txt | the counts
  - analysis/least-known/measure.txt | the colors and the sound, measured again
  - analysis/least-known/bring_dots.py | counts the stray dots in both copies
  - analysis/least-known/figures.py | the drawings and the clips
  - analysis/shared-sources/bring_broad.txt | BRING against a corner of BROAD
  - analysis/mnat-repo/pictures/small.txt | the line at 258.4 Hz, in 184 stretches of the sound
  - analysis/bring-place/CHECKS.txt | the search for BRING's place: marks and results
  - analysis/speed-matches/hits.txt | single sounds compared between soundtracks
---
::video one-offs/bring

BRING is a video of 6 minutes 9 seconds, posted on June 2, 2017, on the [[second-channel|second channel]]. It has 10,806 frames of 50 × 50 pixels at 30 a second, and each is one plain color with a few [stray dots](#dots). The colors form a picture, a [[composites|composite]], of which the video likely shows only half the pixels. The subject of the picture and the source of the sound are unknown.

::image analysis/least-known/bring.png | The frames of BRING, each at its place in a square of 147 × 147 (left), and the same picture smoothed (right). Every second pixel is missing from the video and is filled here with the average of its neighbors, which leaves a fine checked pattern

## What is known

| Subject | Known | Certainty |
| --- | --- | --- |
| Row | The picture repeats its lines every 73.5 frames | [Proven](#row) |
| Copy of itself | The picture is averaged with itself, turned by a quarter to the left about its middle | [Proven](#quarter-turn) |
| Size | 147 × 147 pixels. The video keeps every second one | [Very likely](#quarter-turn), because the copy fits at this size only |
| Colors | 22% of the frames are white and 36% black. The rest is gray or strongly colored | Measured |
| [Stray dots](#dots) | Up to ten single pixels a frame, at new places in every frame | Proven in the WebM |
| Subject | An aerial view of terrain in Canada, according to the 2022 answers | Not confirmed. [No place was found](#place) |
| Sound | One channel. Tones and noise, with 69% of the samples at the limit of the scale | Measured. Source unknown |

A white block, lines at the left edge and slanted streaks can be seen in the picture.

## Size of the picture <span id="the-size-147-147-very-likely"></span>

The size of 147 × 147 pixels is very likely, and rests on the following steps.

1. <span id="row"></span>**Row length.** A row lasts 73.5 frames. The brightness of each frame was compared with that of a frame some distance later. The result is a [[words#term-match-correlation-or-likeness|likeness]], in which 1 is identical and 0 unrelated. The highest is 0.31, at 147 frames, whereas the median of all distances is −0.001. At 73 and 74 frames it is nearly as high, with 0.27 and 0.31. This is expected of a row that ends in the middle of a frame, because two rows then make 147 whole frames and one row falls between 73 and 74. The same was measured over 2, 4, 6 and up to 40 rows, and each distance gives 73.500 frames a row; 40 rows are 2,940 frames[@1]. A chance likeness would not return at each of these distances.
2. **Number of rows.** The video has 10,806 ÷ 73.5 = 147.02 rows. The number of rows is therefore twice the number of frames in a row.
3. **Speed.** If the picture is a square, a row has 147 pixels but only 73.5 frames. The video was then made with 60 pixels a second and [[true-sizes#when-pixels-were-lost|saved with 30 frames a second]], and every second pixel was lost.
4. **Remainder.** A square of 147 × 147 has 21,609 pixels and needs 10,804.5 frames. The file has 1.5 more. This follows from step 2 and is no further proof. The [quarter turn](#quarter-turn) shows that the surplus stands at the beginning, and each video of [[brine|BRINE]] has the same remainder.

Because 147 is odd, the kept pixels alternate: the 1st, 3rd, 5th of one row, then the 2nd, 4th, 6th of the next. The kept pixels can also be set side by side without gaps, which makes a [[composites|composite]]. At 73.5 to a line the picture is half as wide as it should be. At 147 to a line, two rows stand on each line, and the picture appears twice:

::composite one-offs/bring@73.5 | The frames of BRING with one row to a line, as they were saved
::composite one-offs/bring@147 | The same frames with two rows to a line

The row of 73.5 frames is measured, and the square is confirmed by the [quarter turn](#quarter-turn) of the picture itself. [[words#term-mnat|mnat]], who published [separate measurements](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl "Entry bring_is_one_picture") on December 25, 2026, finds 73.502 frames in three copies and leaves the width open between 147 and 148. That work also searched maps of northern Quebec for the picture, but the search found only 3 of 30 test pictures and so says nothing about the place. A width of 147 has in its favor that it makes the speed 60.0, exactly twice 30. No complete copy is known that could confirm it.

extra, a member of the community, made composites at the same two widths. Plotted as points in 3D, the colors make no clear shape.

## The copy turned by a quarter <span id="quarter-turn"></span>

BRING is [[test-log-pictures#which-other-flat-pictures-hold-a-copied-part-of-themselves|proven]] to be mixed with a copy of itself, turned by 90 degrees about its own middle. If the picture is laid over itself after a quarter turn, the brightness of the two agrees at 0.115[@6]. After a half turn it is 0.023. If only lit and dark are distinguished, the quarter turn gives 0.185, the half turn 0.007, and 36 other moves at most 0.038. The likeness holds in each of four separate quarters of the picture, in one of them narrowly (0.066, where 0.057 was needed), and in the inner 87 × 87 pixels alone, so it is no effect of the frame.

The turn fits only if the picture has 147 × 147 pixels and the first three pixels, which are the 1.5 surplus frames, are left out. The next best of 169 layouts reaches 0.033. The filling of the missing pixels cannot cause the likeness: a half turn leaves the pattern of filled pixels unchanged as well, and gives none.

::image analysis/copied-parts/bring-turned.png | Comparison of BRING (left) with the same picture turned by a quarter (middle). The right panel is bright where the two agree and dark where they disagree

The grade rests on a later test with criteria of its own, which asked how the copy was mixed in, and was applied once, to a half of the pixels that had been kept aside for it.

The copy cannot be seen by eye. It is [[test-log-pictures#how-is-bring-mixed-with-its-quarter-turn-and-what-is-left-without-the-copy|proven]] to have been mixed in by averaging[@2]. Each color channel has six steps, about 0, 48, 107, 148, 207 and 255. Step 48 stands almost only where the turned pixel is bright, and step 207 where it is dark. A mixed black or white pixel therefore consists of 0.81 of itself and 0.19 of the turned one. In colored pixels the shares are about 0.42 and 0.58. The copy is turned to the left. Only some pixels are mixed. Colored ones are mixed [[test-log-pictures#what-makes-locks-grain-return-after-a-quarter-turn-and-is-it-the-cause-in-bring|at about the same share everywhere]], 34% in the white block and 38% outside, and nothing held predicts which. Black and white ones are mixed in zones: 45% outside the block and the band left of it, 8% inside, so these areas were very likely laid on later. No single operation was found that gives both shares, although 62,470 settings of blend modes and averages were tried.

::image analysis/bring-unmixed/bring-unmixed.png | BRING (left), and the same with 1,631 mixed pixels, 15% of those held, set back to their own color (right). In both, missing pixels are filled with the average of their neighbors

Without the copy the likeness with the quarter turn falls from 0.115 to 0.048, where the half turn gives 0.030. The pixels set back fit their neighbors better than before (0.19 instead of 0.10). The picture as a whole looks much the same. The grain of [[lock#lock-size|LOCK]] returns after a quarter turn too, but there the copy was not averaged into the finished picture, and a common cause has not been shown. [[brother|BROTHER]] and [[harvest|HARVEST]] also hold turned copies, of a part of themselves.

## Search for the place <span id="the-place-not-found"></span><span id="place"></span>

The bottom panel of [[harvest#the-reservoir|HARVEST]] was placed on the map by laying it over satellite pictures. The same was tried with BRING, at every position, turn and size, mirrored and not, and no place stands out[@3]. In each trial one half of the picture was fitted and the other half scored at the same place. In the 300 × 300 km around HARVEST's reservoir the best area scores 0.211 and the next 0.202, on a scale where 1 is identical. HARVEST's panel, searched in the same way, scores 0.369 at its true place and 0.162 at the next.

The search would have seen plain terrain in this area. Satellite pictures of another year were hidden under BRING's own noise and patterns, with every second pixel removed. Where the terrain held a tenth of the brightness variance, at least 8 of 10 were found. At most about 35% of BRING's variance can be terrain, because the rest is noise that changes from pixel to pixel. A picture mixed in as a difference, or blurred, could have been missed. The rest of northern Canada was searched only at 90 to 250 m to a pixel.

::image analysis/bring-place/made.png | Tests made by this project, with BRING at the right. The top row shows terrain alone, then the same terrain holding 35%, 10% and 5% of the variance under BRING's noise. The bottom row shows the same pictures as the search compares them

## The stray dots <span id="dots"></span>

::image analysis/least-known/bring-dots.png | Six frames of the WebM, enlarged. The small marks are the dots, with smudges from compression around them

Most long videos of 2016 and 2017 have about ten small dots on each plain frame. BRING was listed as an exception until December 2026. This project [counted them in the WebM and in one MP4](/wiki/file/analysis/least-known/bring_dots.txt). In the WebM a typical frame has 4 clear dots and the fullest has 10, usually one pixel each[@4]. They are spread evenly, and only 0.2% of them stay in place in the next frame. The MP4 has nearly none (0.02 a frame), although it shows the same video. Its compression removed them, so the number in the original was likely higher than 4. The purpose of the dots is unknown in every video.

## The sound

::sound analysis/least-known/bring.mp3 | BRING from 0:08 to 0:24, at an eighth of its volume. The original is as loud as a file can be
::image analysis/least-known/bring-sound.png | Spectrogram of the same 16 seconds ([in the sound viewer](/wiki/sound-viewer#one-offs/bring&t=8&s=16&f=0-2000)). At 0:21 one tone stands alone, with overtones at three, five and seven times its pitch

The sound lasts 6:09.8, about ten seconds longer than the picture. On July 18, 2017, [4of92000 reported](https://www.reddit.com/r/UnfavorableSemicircle/comments/6o22ce/) that vantjac had worked out how such a file can be made, and in August [added](https://www.reddit.com/r/UnfavorableSemicircle/comments/6uze1i/) that extra had done so independently. It has three parts. "At the limit" means that a sample has the largest value a file can hold, as happens when a sound is too loud:

::image analysis/least-known/bring-limit.png | Share of each second of the sound that lies at the limit of the scale, with the middle part in orange

| Part | Character | Samples at the limit, usual range |
| --- | --- | --- |
| 0:00 to about 1:23 | Long tones, some of them sliding, over noise | 43 to 60% |
| About 1:23 to 4:17 | A dense crackle without clear tones | 76 to 95% |
| About 4:17 to the end | Long tones again | 42 to 53% |

::sound analysis/least-known/bring-middle.mp3 | The middle part of the sound, from 2:40 to 2:50, at an eighth of its volume

- **Overloaded tones.** At 0:21 the tone is at 263.7 Hz, and the strongest others are at 791.3, 1,319.2 and 1,847.3 Hz: 3, 5 and 7 times as high. At 0:10 a tone of 229.6 Hz has the same series. This is the series that a pure tone gives when it is made so loud that both ends of the wave are cut off. A synthesizer's square wave has it too, so the series alone does not prove a mistake or an effect. The noise around the tones is at the limit too, which makes overloading likely.
- **A line at 258.4 Hz.** mnat traced this line, which is no part of the sound, to the compression: it is the sixth multiple of the 43.07 blocks a second in which such a file is stored, and appears where the wave stays at the limit. This project finds it more than 20 decibels above its surroundings in 7 of 184 stretches of two seconds[@5], and strongest in one that is entirely at the limit.
- **Off-center.** The wave's average is −0.21 on a scale from −1 to 1. In [[dc-offset|other videos]] such a shift belongs to text or files played as sound. It can also come from overloading a wave whose two halves are unlike. No text or file was found in BRING, and the cause of its shift is unknown.
- **Excess.** According to the community wiki, the wave goes 5.736 dB beyond the limit, which a compressed file can store.

## Tests of BRING alone <span id="tests"></span>

<details class="data" markdown="1"><summary>The tests, their results and what they could not detect</summary>

| Test | Result | What it could not see |
| --- | --- | --- |
| [[test-log-pictures#which-pictures-share-a-source-at-their-true-sizes|The same picture elsewhere]], at 147 × 147 against 59 other pictures and parts | No match. One lead, a corner of [[broad|BROAD]], failed. BRING was cut into quarters, and each was laid on BROAD by itself. At most 2 of 4 landed where they should, and 3 were needed | Overlaps of about a quarter of the picture are found in only a third of tries |
| [[test-log-pictures#undoing-a-colour-blend|A flat color mixed in]] | None | A blend with a picture |
| [[test-log-pictures#which-other-pictures-were-sharpened-several-times|Repeated sharpening]] | Not tested, because too many pixels are lost | |
| [[test-log-colours#six-tests-of-shapes-and-pixel-orders-with-present-inputs|Other orders of the pixels]] | No other picture | An order that bends, because half of the pixels are lost |
| [[test-log-colours#are-any-videos-colours-text-at-one-value-for-each-true-pixel|Text in the colors]] | None | Text under about 400 characters, or text cut up by the missing pixels |
| [[test-log-soundtracks#which-soundtracks-share-a-recording-at-another-speed|Single sounds in other videos]] | None. Two pairs of sounds in BRING and [[second|SECOND]] are alike, but with SECOND played backward there are five, so this is chance | Sounds changed in tempo only |
| [The short sounds of ⊕BELT](/wiki/file/analysis/belt-sound/pairs.txt) | None: the best likeness is 0.18, and 0.19 with the sound backward | Other speeds, which the search in the row above covered |
| [[test-log-soundtracks#which-soundtracks-were-once-mp3s|Traces of an MP3]] | Cannot be decided: 3.7, where 6 is needed | Anything, because the sound has too little treble |
| [[test-log-pictures#can-brings-place-be-found-on-a-map-and-does-another-picture-show-the-country-round-la-grande-4|Satellite pictures and water maps]] | No place found in 300 × 300 km around La Grande 4, nor in a coarser search of Canada from 50 to 70° N and 60 to 120° W | Terrain mixed in as a difference, blurred, or holding under a tenth of the variance; finer scales in the wider search |
| [[test-log-files#is-a-better-copy-of-any-video-already-held|Other copies]] | A WebM and two MP4s are held. All have 30 frames a second, so none shows the missing pixels. The WebM keeps the dots and reaches higher pitches. One MP4 is slightly closer to the lost original in sound, by an estimated 2 dB | An original file |

The program `bring_picture.py` in the box "Check this page" measures the [quarter turn](#quarter-turn) with the brightest of red, green and blue, less the surroundings. It gives 0.108 for the quarter turn, 0.020 for the half turn, and 0.039 once the copy is removed.

In the first test of the quarter turn, one secondary criterion, for one of two color differences, was not met.

</details>

[[wingset#searches|Fifteen wider searches]] took in the sound as well: speech, signals, computer files and shared recordings. None of them recognized it. [[wingset#comparison|A table]] sets BRING beside four other videos of unknown source.

## Open questions <span id="what-would-settle-it"></span>

- The size would be confirmed by a complete copy, or by a public picture that fits. The known half shows the large shapes, which may be enough to recognize a source.
- The subject would be settled by the source picture itself, or by a search at finer scales outside the 300 × 300 km around La Grande 4. That region [was searched](#place) without a result.
- The source of the sound might be found if the pitches of the long tones in the first and third parts were written down as notes. If they form a tune, it can be searched for.

## Origin, date and name

The [[answers|2022 answers]], a set of written replies that likely come from the creator, call BRING "layered noise/patterns, started from image of aerial terrain (Canadian)." Nothing in the picture confirms or excludes this, a [search of satellite pictures](#place) found no place, and no source image is known. They use nearly the same words, "Canadian north I believe," for the bottom panel of [[harvest|HARVEST]], where [[harvest#the-reservoir|they are right]].

BRING was posted on June 2, 2017, by the community's date, which no saved page confirms. It came 21 days after [[lanyard|LANYARD]] and one day after the end of [[belt|⊕BELT]] on [[stabilitory-newing|Stabilitory Newing]]. Its length is nearly that of the BELT videos: 369.8 seconds against 370.5.

[[brill|BRILL]], [[brine|BRINE]], [[brother|BROTHER]], [[breadth|BREADTH]] and [[broad|BROAD]] also begin with BR. [Erland Samuel Bring](http://www-history.mcs.st-and.ac.uk/Biographies/Bring.html) was a Swedish mathematician and astronomer, known for the [Bring radical](https://en.wikipedia.org/wiki/Bring_radical) in algebra. The meaning of the name is unknown.
