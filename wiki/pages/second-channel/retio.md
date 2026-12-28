---
title: RETIO
family: Voices and songs
tags: [moving picture, known song, found by the community]
summary: "A grid of colored squares that changes 49 times, over distorted dance music. KomischerKauz recognized the music as a record of 1922, \"Away Down East in Maine\". The record is about a tenth of the sound. Among the rest are a lowered copy of it and falling notes of unknown source."
date: 2016-03-28
group: second
state: partly solved
shows: "Moving pixels, with a song that is known"
channel: "[[second-channel|Second channel]]"
length: "3:23"
sources: [RETIO, OR]
evidence:
  - analysis/retio-fall/CHECKS.txt | the course of the fall over the whole video, and the attempt to undo it
  - analysis/retio-page/check.txt | the picture, the record, the lowered copy and the falling notes, measured again by separate code; check.py made it
  - analysis/retio-page/coordinator_check.txt | the record found again by a third program
  - analysis/retio-page/band.txt | the sinking band of noise, and the test that could not decide; band.py made it
  - analysis/retio-page/draw.py | the figures and clips
  - analysis/retio-rest/CHECKS.txt | the test of what remains without the record, with its marks and results
  - analysis/hidden-pieces/CHECKS.txt | the search for joins in all soundtracks
  - analysis/piece-lengths/table.txt | the lengths of piece that each program lays
  - analysis/flash-timing/pictures.txt | the changes of the picture, and the comparison with tomasfra's list
  - analysis/flash-timing/retio-changes.tsv | all 50 grids, with their colors and times
  - analysis/flash-timing/sync.txt | the test of the picture against the sound
---
RETIO is a video of 3 minutes 23 seconds that shows a grid of 5 × 5 colored squares over distorted dance music. The music is a record of 1922, "Away Down East in Maine", which KomischerKauz recognized in 2017[@1]. The record accounts for about a tenth of the sound. The rest contains a weaker, lowered copy of the same record, notes that fall in pitch until the end, and a sound that was very likely changed by a program. The source of these notes and of that sound is unknown, and so is the meaning of the squares.

::video one-offs/retio | [Original link](https://youtu.be/80pIrtSdFsU), [mirror](https://youtu.be/XSKlVpNPDho)

| Result | Certainty |
| --- | --- |
| The sound contains the recording in the public video of the record, at its own speed and pitch | Proven. 343 of 396 pieces of one second match at one constant distance, and 2 of 364 for another band's record |
| A copy of the record at 0.80 of its pitch lies under it | Proven. How it was made is unknown |
| Notes on two pitches, heard from 1:36 to the end, fall by almost two octaves | Proven. The fall is measured from 1:38, and is 23.4 semitones. The source of the notes is unknown |
| The layer of these notes falls from 0:32 at the latest, at first as a band of noise | Likely |
| Another part of the sound was changed in speed or pitch by laying short pieces | Very likely. Which part is unknown |
| The picture changes in time with the sound | No link found |
| Meaning of the squares | Unknown |

## Picture <span id="the-grid"></span>

The video has 6,090 frames of 16 × 16 pixels, 30 a second. On April 25, 2016, tomasfra [described the grid](https://www.reddit.com/r/UnfavorableSemicircle/comments/4gcizc/observations_about_retio/): each cell is black or a full mix of red, green and blue, which allows eight colors. tomasfra also listed the frames at which the cells change.

::image analysis/retio-page/grids.png | All 50 grids in order, as real frames, enlarged, with the time at which each begins. The edges are soft because 16 pixels do not divide into five cells

- **Changes.** The copy held changes 49 times[@2]. A change was counted where the average pixel moves by more than 25 of 255 levels from one frame to the next. The smallest change moves it by 36.5, and no other step by more than 18.9.
- **tomasfra's list.** It has 56 changes. All 49 are among them, at the same frames, and at the other seven the frame in this copy is identical to the one before.
- **Cells.** Between 8 and 15 cells change each time. Of the 50 grids, 38 are different, and eleven of these return later. The one at 2:52 is black. By tomasfra's table, 12 cells use one of the three colors, six use two, one uses all three and six are always black. The colors were read here with this table as a guide, and it fits the frames. A few red and blue cells remain less certain, because the file stores color at half the resolution.
- **Time.** A grid stays for 3 to 257 frames (0.1 to 8.6 seconds). Eight stay for fewer than 10 frames. The median is 137 frames, or 4.6 seconds.

tomasfra read the colors as bits, in two orders of the cells, and obtained nothing. tomasfra also noted that the durations run from 2 to 257 frames, which gives 0 to 255, the range of a byte, when 2 is subtracted. The only stretch of 2 frames in the list ends at one of the seven changes that this copy does not have. Here the shortest stretch is 3 frames.

### Picture and song

The community wiki links [a video](https://youtu.be/I2jpT_bQmC8), without its maker's name, that asks whether the picture follows the song. No sign of this was found. On average a change is 0.161 seconds from the nearest start of a sound. For comparison, the row of 49 changes was moved along the video by every other number of frames. Of these 6,089 positions, 16.5% fit as well or better, where under 5% was required[@3]. The loudest moments (98.5%) and the beat (77.4%) gave no link either. A link in only a few of the changes, or one with a varying delay, could have been missed. The test log describes [[test-log-soundtracks#do-wingset-and-retio-change-in-time-with-their-sound-and-what-is-in-limit|the test]]. [[wingset|WINGSET]], posted the day before, gave the same answer.

## Sound

The sound has one channel. More than 95% of its power lies between 100 and 700 Hz.

::image analysis/retio-page/sound.png | Comparison of the whole sound with the record. The upper chart shows the part of the power at 100 to 700 Hz that the record accounts for, in steps of 10 seconds. The lower drawing is the spectrogram, in which brighter means louder. The numbers are those of the table. The dashed lines were added by this project and run beside the sounds, not on them

| Part | Time | Contents |
| --- | --- | --- |
| 1 | Throughout | The record of 1922 |
| 2 | Throughout | A weaker copy of it at 0.80 of the pitch. It cannot be told apart by eye here |
| 3 | 1:36 to the end | Notes that fall, on two pitches and their octaves |
| 4 | From the start to about 2:05 | A broad band of noise that sinks from 570 to about 250 Hz |
| 5 | Throughout | Small breaks every 1,853 samples. They are too faint to be seen here |

::sound analysis/retio-page/retio-0m28.mp3 | RETIO from 0:28 to 0:48, made quieter

### Song

In a [Reddit thread](https://www.reddit.com/r/UnfavorableSemicircle/comments/4cbcc5/retio/) opened on the day of the video, rossreed88 heard music in it, and unfavorablist called it "a ragtime-type tune." On July 25, 2017, KomischerKauz [named it](https://www.reddit.com/r/UnfavorableSemicircle/comments/6pffi9/ive_found_the_name_of_the_song_in_retio/): "Away Down East in Maine" by Miss Patricola, in [a public video](https://www.youtube.com/watch?v=Zx_GpFDoYp4) of the record. The community wiki adds that Walter Donaldson wrote the song and that Miss Patricola recorded it in 1922 with the Virginians (Victor 18976, the B-side of "Lovin' Sam (The Sheik of Alabam')").

::sound analysis/retio-page/record-same-passage.mp3 | The same 20 seconds of the record, cut to 100 to 700 Hz by this project
::image analysis/retio-page/match.png | Ten seconds of RETIO (top) and of the record (bottom). The long notes near 420, 360 and 600 Hz begin and end at the same moments. RETIO has a layer of noise in addition

On August 7, 2017, Babokon applied one filter to both and reported them identical. The community wiki links [a video](https://youtu.be/h-SqOvY2A7Y) that plays them side by side. This project compared the waves:

| Comparison | Pieces of 1 second that match at one constant distance |
| --- | --- |
| RETIO and the public video of the record | 343 of 396[@4] |
| RETIO and another band's record of the tune | 2 of 364 |
| Expected by chance | Fewer than one |

The two are the same recording. The record begins 0.086 seconds after the start of RETIO, and this distance changes by less than one sample over the whole video, so the song was neither slowed nor lowered.
They are very likely also the same digital copy. Two separate transfers of a disc would drift apart, because no two turntables run at exactly the same speed. RETIO was therefore very likely made from the sound of that public video, or from the file behind it.
One steady filter turns the record into the part of RETIO that it explains. This part is 11% of the power at 100 to 700 Hz: 18 to 42% in the steps of 10 seconds up to 1:40, and 3 to 9% after that[@4]. The same filter explains nothing when the record is laid 10 seconds wrong. Distortion is not the reason for the small share: the record alone, distorted in the same way by this project, is explained to 94%.

flashydinopants_ slowed and cleaned the sound and [heard some singing](https://www.reddit.com/r/UnfavorableSemicircle/comments/4cbcc5/) on March 29, 2016. In July 2017 KomischerKauz heard no voice and thought of an instrumental version. Divine_Chaos100 heard the singer, muffled, around 0:30. Because the recording is the one with the singer, the voice is in the mixture.

### Lowered copy

When the explained part is subtracted, the remainder still resembles the record at two pitches: the record's own, which distortion leaves behind, and 0.80 of it, which is 3.9 semitones lower.

::image analysis/retio-page/copies.png | The remainder compared with the record at every pitch (top), and the distance in time (bottom). A spread is the ordinary variation of the score between unrelated sounds. The song keeps step with the record, and the lowered copy falls behind

The [[words#term-match-correlation-or-likeness|likeness]] at 0.80 is 20.3 spreads[@5]. Another band's record reaches at most 4.6 at any pitch, and the record distorted by this project 4.0 at 0.80, so distortion does not produce the copy. The copy is 1.0018 times as long as the record and is 0.36 seconds late at the end, which explains why RETIO is loud until 3:22.06, although the record ends at 3:21.69. A separate program found the copy again, 0.06 seconds late in the first quarter and 0.30 in the last. The peak at 0.4, an octave below, may be an echo of the one at 0.8 or a further copy.

### Falling notes

::sound analysis/retio-rest/remainder.mp3 | RETIO from 1:44 to 2:04 with the record subtracted as far as possible, made quieter
::sound analysis/retio-page/falling-notes.mp3 | The same 20 seconds with only the falling notes, isolated with a filter by this project

::image analysis/retio-page/falling.png | RETIO from 1:28 to the end (top), and the same with the fall undone by this project (bottom), so that the notes lie on level lines. The pitches at the left are those at 2:30

The notes can be followed from 1:36. From 1:38, where the measurement begins, to 3:22 they fall by 23.4 semitones, almost two octaves: the higher of the two from about 740 to 190 Hz. The fall becomes faster, from 0.18 to 0.25 semitones a second. [[test-log-soundtracks#what-is-retios-falling-layer-when-its-fall-is-undone|Followed over the whole video]], the course is one smooth curve of 33.8 semitones from 0:14 to 3:22, which begins at about 0.05 semitones a second[@6]. Before 1:36 this course is likely, not proven. A fall that is straight in semitones or in Hz does not fit it. With the fall undone, long notes stand on two pitches about a whole tone apart, and again in higher octaves. A separate program, which looked for the brightest sloping line in stretches of 20 seconds, found the same fall in seven of the ten stretches centered on 1:40 to 3:10, and in the other three a steeper line or a rising one.

The notes are not a product of distortion. In a [thread of May 2016](https://www.reddit.com/r/UnfavorableSemicircle/comments/4ksbid/crem_audio/) joeybug69 attributed the "flutey tones" in RETIO to the music itself, overloaded. The record distorted by this project shows no fall.

They are not the record either. They were compared with it at 0.4 to 4 times its length, forward and backward, also as a tape that slows down. A falling copy of the record, mixed in by this project, was found; RETIO's notes gave no match.

Their source is unknown. Ten other soundtracks and two other records of the tune did not match. With the fall undone no speech was shown, but [[test-log-soundtracks#what-is-retios-falling-layer-when-its-fall-is-undone|the test]] could not have shown it: a control reading as loud as the noise did not pass either. Whether the layer was slowed down or only lowered in pitch is undecided.

The band of noise (part 4) appears to belong to the same layer. From 0:05 to 1:15 its strongest pitch sinks from 570 to 406 Hz, which is 5.9 semitones. The course of the notes, measured only after 1:38 and carried back, predicts 6.0, and none of the eight measured points is more than 0.3 semitones from it. A second such band, below the notes from 1:25 to 2:15, sinks by 8.4 semitones, where the course predicts 9.7. The strongest pitch of the record alone does not sink in this way. The likeness was noticed in the picture and calculated afterward. [[test-log-soundtracks#does-retios-falling-layer-begin-at-the-start-of-the-video|A further test]], with its criterion set beforehand, could not decide, because the filter on the whole sound outweighs what moves. [[test-log-soundtracks#what-is-retios-falling-layer-when-its-fall-is-undone|A later test]] allows for this filter, and met its criterion: from 0:02 to 1:34 the course of the notes fits better than any other multiple of it, and the record alone shows no such fall. A simpler second program could not confirm it. The layer therefore likely falls from 0:32 at the latest, and possibly from the start; the first 14 seconds are not known. Its notes were likely at first too high to pass the filter.

### Breaks every 1,853 samples

The sound has small breaks every 1,853 samples, or 42 milliseconds. A program that changes the speed or pitch of a sound by laying short pieces leaves such joins.

::image analysis/retio-page/joins.png | Agreement of the four quarters of the sound, cut into pieces of every length from 1,833 to 1,873 samples. They agree only at 1,853.0. On this scale 1 is identical and 0 is chance

A second program compared the two halves of the sound at 2,623 lengths, and 1,853.0 was the best of all[@7]. In eight other soundtracks this length was at best the 366th.

Several programs leave such joins. [SoundTouch](https://www.surina.net/soundtouch/) 1.4 to 1.9.2, the part of [[programs|Audacity]] that changes tempo, lays pieces of exactly this length [[test-log-soundtracks#which-programs-lay-pieces-of-exactly-these-lengths|when a sound is made about twice as fast, or more, or lowered by an octave or more]]. The amount cannot be read from the length. [SoX](https://en.wikipedia.org/wiki/SoX), another program, gives the same length at 1.67 times the speed.

The part that was changed is unknown. The record and the falling notes run through the breaks unbroken. No such pieces were found in the lowered copy of the record that the sound also contains, although they were found in a test copy of the same strength made by this project. In mixtures made for comparison, noise laid in such pieces left breaks like RETIO's, and music did not. The changed sound is therefore likely noisy, or louder than the record. Whether it is the band of noise was not tested.

### Final steps

The mixture was cut to about 100 to 700 Hz and then made so loud that its peaks were flattened. The order is known because the flattening adds overtones above 700 Hz, and these are present. The sound was [[soundtracks#which-were-once-mp3s|stored as an MP3]] afterward. The edges of the MP3's blocks are clear at one place in both halves of the sound (`mp3_blocks.py`). A second, weaker method, which looks for rounded values, could not confirm it.

A cleaned-up version by [piecat](https://soundcloud.com/piecat/delock-cleaned-up) carries the wrong name DELOCK. An earlier one, whose maker is not named, was [linked by StrugLove](https://www.reddit.com/r/UnfavorableSemicircle/comments/4fzitw/we_need_help_adding_on_the_wiki/) on April 23, 2016.

The test log describes [[test-log-soundtracks#what-is-left-of-retios-sound-without-the-record-of-1922|the test of the remainder]] and [[test-log-soundtracks#which-soundtracks-were-changed-in-pitch-or-tempo-by-laying-short-pieces|the search for joins]] in full.

## Related videos

[[delock]] and [[redloc]] use another record of the same year, "Homesick". On July 28, 2017, FesterCluck saw RETIO's record as support for the idea that the creator chose music out of copyright. In 2017, 1922 was the last year whose works were in the US public domain; [[delock]] has more on that.

## Playback faults

In December 2021 Stekapinko saw something different on a phone than on a PC. [[or#odd-playback|The same happened with OR]], where a recording shows it. FesterCluck reported that a phone showed many changed bits of memory after RETIO and two other videos had been loaded; [[exploits|Exploits and glitches]] gives the report and the reasons for doubt.

## Name and date

RETIO is in neither of the two [[test-log-letters#how-were-the-title-words-chosen|lists of English words]] used here. In the thread named above unfavorablist connected it with the Latin "ratio" and with a Portuguese word for "retreat", and mechaPantsu read it as "RET I/O". Neither reading is supported by evidence. The first post about the video on Reddit is of 17:20 UTC on March 28, 2016, so it was online by then.

## Repeating the measurements

The scripts require Python with numpy, scipy, matplotlib, Pillow, numba and torch, and ffmpeg. RECORD is the sound of the public video of the record, and OTHER another band's record of the tune. Neither is kept in this archive.

    python3 -B analysis/retio-page/check.py RECORD OTHER
    python3 -B analysis/retio-page/band.py RECORD
    python3 -B analysis/retio-page/draw.py RECORD
    python3 -B analysis/retio-fall/rest.py RECORD SCRATCH
    python3 -B analysis/retio-fall/course.py SCRATCH
