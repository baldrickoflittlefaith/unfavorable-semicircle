---
title: RELOCK
family: LOCK and its relatives
families: [lock-family]
tags: [LOCK picture, one pixel per frame, computer file as sound, found by the community, in the 2022 answers]
summary: "The first video of the second Unfavorable Semicircle channel, posted on February 26, 2016. Its frames contain the same picture as those of LOCK, with the same pixels missing and with new dots. Its sound is a different one, into which silences were very likely inserted: 61 a second, and longer breaks that grow throughout the video. Without them 20 minutes and 51 seconds remain, very likely a computer file played as sound. The file is unknown."
date: 2016-02-26
group: second
state: solved
shows: "The picture of LOCK"
channel: "[[second-channel|Second channel]]"
length: "27:30"
sources: [RELOCK, Timeline]
evidence:
  - analysis/relock-page/coordinator_check.txt | the cuts and breaks found by separate code
  - analysis/relock-inside/mix.txt | the share of cuts at which the sound goes on where it stopped, with ten controls
  - analysis/relock-inside/coordinator_check2.txt | the same question answered by separate code
  - analysis/relock-inside/rule.txt | the rule of the breaks, found on one half and tested on the other
  - analysis/relock-inside/table.txt | the rate of values and the bands
  - analysis/relock-inside/run.sh | the commands that repeat all of it
  - analysis/relock-page/v2/claims.tsv | each statement of this page, with its source
  - analysis/relock-page/v2/draw.py | draws the difference between replaced and inserted sound
  - analysis/relock-page/figures.py | draws the two figures and cuts the two clips
  - analysis/audit/dates.txt | the upload time
  - analysis/june-2022/lock_missing.txt | LOCK and RELOCK compared frame by frame
---
RELOCK is a video of 27 minutes and 30 seconds in which every frame has one flat color. It is the first video of the [[second-channel|second channel]] and was posted within hours of the suspension of the first. Together the frames form a [[composites|composite]], the picture of a swirling disc that is also contained in [[lock]], a video of July 2015. What the disc represents [[lock#what-does-it-show|is unknown]].

::composite one-offs/relock@197.368 | Composite of the 49,342 frames of RELOCK, 197.368 to a row, which Tomas F (tomasfra) first [posted](https://www.reddit.com/r/UnfavorableSemicircle/comments/4g0gwt/) on April 22, 2016

::cloud one-offs/relock | The same pixels placed by their red, green and blue. From one side the cloud resembles an arrowhead, as [tukkek's plot](https://github.com/ufscwiki/Unfavorable-Semicircle-Wiki/blob/11faeac78f2c42f5e60aa6acdebf613c1cdb5f5e/docs/relock.3D.arrow.full.png) shows. LOCK contains the same picture, and [[3d-composites#arrows|its cloud has the same shape]] | Arrowhead @2.36,0.96 | Along the grays @-0.785,0.615

::sound analysis/relock-page/breaks.mp3 | RELOCK for 20 seconds from 16:42, made quieter, with the buzz and a break at 16:43, 16:51 and 17:00

::video one-offs/relock

## State of knowledge <span id="what-is-known"></span><span id="what-is-not-known"></span>

| Statement | Certainty |
| --- | --- |
| RELOCK contains [LOCK's picture](#comparison-with-lock), and leaves out the same pixels | Proven. The colors agree frame by frame at 0.998, and the pattern of the missing pixels fits only one of its 15 possible beginnings, that of LOCK[@1][@2] |
| The picture has 250 rows and 250 columns | Between 249.7 and 250.0 rows: proven. Exactly 250 × 250: very likely[@15] |
| The [dots](#dots) in its frames were drawn anew, so RELOCK is not a plain copy of LOCK's video | Proven. In 874 frames in which both dots are clear, they are never in the same place[@3] |
| Its [sound](#sound) is interrupted by a short silence 61.0 times a second from beginning to end | Proven. The silences keep one beat through the whole video, to within 0.01 milliseconds[@4] |
| The sound has breaks every 8.0 to 8.7 seconds, which grow steadily longer | Proven. The silence in 142 breaks grows along a straight line (correlation 0.988)[@6] |
| The silences were [inserted into the sound](#inserted-silences) and did not replace parts of it | Very likely. Four measurements agree with inserted silences and not with replaced ones, but none of the three with criteria set beforehand met them in full. After one cut a tone is delayed by 56.6 to 57.3 values, where insertion predicts 57[@5][@7][@14] |
| The sound shares a recording with LOCK, DELOCK or RETIO | None was found. A strongly changed copy could be missed[@10] |
| The sound is made from a computer file, as in LOCK | Very likely. The file is not identified[@17] |
| [Two passages](#restored-sound) of the sound occur twice | Proven. The [[words#term-match-correlation-or-likeness|likeness]] is 0.65 and 0.73, and at other distances 0.29 at most[@9] |
| Before the silences were inserted, the sound was [changed in tempo or pitch](#restored-sound) | Very likely |

## The picture <span id="comparison-with-lock"></span>

| | LOCK | RELOCK |
| --- | --- | --- |
| Posted (UTC) | July 18, 2015 | February 26, 2016, 01:46 |
| [[test-log-files#which-tags-did-the-videos-have|Tags]] | Unknown | unfavorablesemi, relock |
| Frames | 49,342, 30 a second | 49,342, 30 a second |
| Size of a frame | 50 × 50 | 50 × 50 |
| [[true-sizes|True size]] of the picture (very likely) | 250 × 250 | 250 × 250 |
| Pixels never shown, at this size | 13,158 | The same 13,158 |
| Different colors in the saved copy, by the median color of each frame (the 3D drawing uses the average color and has more) | 13,829 | 14,817 |
| Dots clear enough to measure | 11,390 | 881 |
| Compression of the saved copy | H.264 | VP8 |
| Sound | [[lock-sound|Very likely two program files and a third file]], and the voice | A sound with silences, very likely inserted, and very likely a computer file; no voice reported |

For the comparison each frame was reduced to its middle color, the median of its 2,500 pixels, on which the dot has no influence. The colors of the two videos, compared frame by frame, have a likeness of 0.998[@1]. If one video is moved by a single frame, the likeness of the brightness falls from 1.000 to 0.73[@1]. The brightness differs by more than 3 levels of 255 in 972 frames, and by 5.7 at most[@1]. Differences of this size are expected, because the two saved copies are compressed in different formats, and they are too small to be seen at normal contrast.

In the discussion of tomasfra's picture beauejaculat [suggested](https://www.reddit.com/r/UnfavorableSemicircle/comments/4g0gwt/) that the creator had made RELOCK to obtain a crisper picture than LOCK's[@12]. The saved copies do not show this. Compared with the 250 × 250 copy of LOCK [[lock#what-does-it-show|posted in 2022]], RELOCK's frames reach a likeness of 0.9984 and LOCK's 0.9999[@2].

::image lock-relock-diff-highlight.png | The pixels that differ between LOCK and RELOCK, with the differences made visible, from the community wiki, which names no maker. symstym first [compared the two pictures in this way](https://www.reddit.com/r/UnfavorableSemicircle/comments/4g2hti/) on April 23, 2016

The size of the picture follows from the row length. The brightness was compared with that of the frames a fixed distance earlier, for all distances from 60 to 399. It agrees best at 197 frames (0.72; the middle value of all distances is 0.06), and frames 5 to 30 rows apart give 197.4 to 197.6, which makes 250 rows[@2]. That a row originally had 250 pixels, of which about one in five was left out, is very likely; [[lock#lock-size|the page on LOCK]] gives the reasons. The 250 columns are supported by the picture's grain, the fine irregularity in its colors, which [[test-log-pictures#what-makes-locks-grain-return-after-a-quarter-turn-and-is-it-the-cause-in-bring|returns after a quarter turn]] about the middle of 250 × 250 pixels, with a likeness of 0.076 here and 0.079 in LOCK, where 0.027 is the highest value of other moves. The two files were compressed separately, so compression is not the cause.

### The missing pixels

The two videos show the same pixels in the same order, and leave out the same ones. In 17,203 frames LOCK's color is more than 25 levels away from that of both neighboring frames, and in all of them RELOCK's color is nearest to the LOCK frame of the same number[@1].

A second test does not use LOCK's video. If 38 pixels were sent for every 30 frames shown, as the size suggests, the pattern of the missing pixels repeats every 15 frames and can begin in 15 ways. When each was laid on the copy of 2022, RELOCK's frames fitted one of them at 0.9984 and the next best at 0.972[@2]. LOCK's frames fit the same one best[@2].

Three explanations predict this result, and the videos cannot decide between them:

1. The same 62,500 pixels were uploaded twice at 38 a second, and YouTube left out the same ones each time. That YouTube did this [[true-sizes#why-the-number-of-frames-misleads|is likely]].
2. A program of the creator left them out, and was run twice with the same settings.
3. RELOCK was made from LOCK's finished frames: their colors were taken over and new dots were added.

### Dots

Each frame that is bright enough has one dark dot, a single pixel. The dots were drawn anew for RELOCK: in the 874 frames in which the dot is clear in both videos it is never in the same place[@3], where chance would give 0.3 agreements, and RELOCK is no darker than its surroundings at the places of LOCK's dots.

::image analysis/relock-page/dots.png | Two frames of LOCK (left) and the same two of RELOCK (right), counted from 0. The colors agree and the dots, ringed by this project, do not. The patches in RELOCK are effects of compression

In RELOCK's copy the compression has blurred most dots and left traces of earlier ones, so that only 881 are clear among 11,525 bright frames. These [[test-log-single-videos#is-anything-left-in-locks-frames-besides-the-picture|are spread evenly]] over the frame and follow no pattern that the tests could see.

## Sound

The stereo soundtrack is heard as a loud, rough buzz whose character changes from one part of the video to another. The picture ends at 27:24, and the sound continues to 27:30. ahiddenwaffle noted that it comes in sections, with a silent gap about every eight seconds. The buzz is very likely a shorter sound that was divided into small pieces, with silence inserted between them.

::sound analysis/relock-page/start.mp3 | The first 14 seconds of RELOCK, made quieter. The community wiki reports faint music here, similar by ear to that in DELOCK and RETIO

### Cuts and breaks

A short silence comes 61 times a second. To measure it, the sound was divided into periods of 1/61 second, or 16.4 milliseconds, and the middle loudness was taken for each of 48 parts of the period. In every stretch of 10 seconds the same part of the period is nearly silent. It takes up about one sixth of the period (2.7 milliseconds)[@16], and its loudness is typically 0.08 of the rest[@4]. These cuts keep one beat through the whole video, to within 0.01 milliseconds, which gives a rate of 61.0 a second[@4].

In addition, 9,033 of the 100,650 periods are silent throughout[@5]. They occur in two forms:

- **Single silent periods.** There are about 4,140. From one to the next there are 22 sounding periods in the median and 14 to 28 in 80% of cases. No exact rule was found.
- **Breaks.** A break consists of some silent periods, one sounding period, which is heard as a short burst, and about as many silent periods again. The breaks match the gaps that ahiddenwaffle noted.

::image analysis/relock-page/breaks.png | Silences in the left side of the sound. The upper drawing shows the wave, which falls to zero at each cut, with one whole period silent as well. The middle one shows a break, with one short burst in its center. In the lower chart each point is one break, placed by its time and the number of its silent periods

The breaks grow at a steady rate. The table gives middle values from 142 breaks that a program read automatically[@6]. The first of them, at 0:41, has one silent period on each side of the burst, and the last, at 27:26, has 25 and 26. The number grows by 1.7 a minute, and the points lie close to a straight line (correlation 0.988)[@6].

| Part of the video | From break to break | Silent in each break |
| --- | --- | --- |
| 0:00 to 5:00 | 8.07 s | 0.10 s |
| 5:00 to 10:00 | 8.18 s | 0.23 s |
| 10:00 to 15:00 | 8.33 s | 0.37 s |
| 15:00 to 20:00 | 8.43 s | 0.51 s |
| 20:00 to 25:00 | 8.61 s | 0.66 s |
| 25:00 to 27:30 | 8.69 s | 0.72 s |

The breaks are spaced by the amount of sound and not by time: the distance from break to break grows only because the breaks themselves do. The stretch between two breaks keeps its length of about 7.93 seconds[@6]. It contains 464 sounding periods, varying by about 1.5, which hold 6.34 seconds of sound when the cuts are left out. The silence of a break grows by about a quarter of a period from one break to the next.

This rule was found on the first half of the video and tested on the second, where each break was predicted from the one before. It finds 91% of the silent periods in the breaks, and 88% of those that it predicts are right[@5]. The criterion set beforehand was 90% for both, so it was narrowly not met. The rule is not exact: run on from the middle of the video without correction, it is wrong by 132 periods, or 2.2 seconds, at the end. What the pattern means is unknown. The [[test-log-sound#how-often-is-relocks-sound-switched-off|log entry on the cuts]] gives the method and a second check.

### The silences were inserted <span id="inserted-silences"></span>

Silences can enter a sound in two ways. A switch, such as an effect that makes a sound tremble, replaces short pieces of it with silence, and these pieces are lost. Alternatively, silence is inserted between pieces, and the sound goes on afterward where it stopped.

::image analysis/relock-page/v2/two-ways.png | The two ways in which silences can enter a sound, drawn by this project with an invented wave. The pieces between two silences are colored in turn

The two differ at the end of each silence. The soundtrack consists of 44,100 values a second, and a silence lasts about 120 of them. If sound was replaced, the wave has moved on by 120 values; if silence was inserted, it has not moved. In RELOCK it has not moved, according to four measurements, each given beside what the two explanations predict:

| Measurement | RELOCK | If inserted | If replaced |
| --- | --- | --- | --- |
| **1.** Share of 92,512 cuts between two sounding periods at which the wave goes on where it stopped, left and right | 0.79 and 0.76[@5] | 0.68 to 0.94 in five other sounds | 0.00 to 0.06 in the same sounds |
| **2.** Delay of a steady tone of 694 hertz after one cut, in values. A cycle of the tone has 63.5 values, so a delay of 120 is seen as 57 | 56.6 to 57.3 | 56.9 to 57.0 | 0, or a full cycle of 63.5 |
| The same after a whole silent period | 15.6 to 19.7 | 16.8 to 18.0 | 0, or 63.5 |
| **3.** Number of values missing between the two sides of a cut, found by comparing the step of the wave with steps over known gaps inside the sound. Compression blurs four values on each side; these are left out, so that at least 8 are always missing | 8 in 18 parts and 32 in two[@14]. Two further parts could not be judged | 8 | 128 |
| **4.** Error when the values after a cut are calculated from those before it, as if nothing were missing. The unit is the spread of the values | 0.07 to 0.55[@7] | 0.05 to 0.49 | 0.14 to 0.70 |

For the third measurement the video was divided into 11 parts of 150 seconds on each side, and for the fourth, which was made with separate code, into 15 parts of 150 or 30 seconds. The calculation of the fourth is learned only from places inside the sound, where nothing is missing. Its predictions differ from one part of the video to another, so each part has its own pair, and in 28 of the 30 parts RELOCK's error is nearer to that for inserted silence[@7]. The other two are the left and the right side from 12:30 to 15:00, the same two parts that the third measurement could not judge, where the two predictions lie close together (0.23 and 0.32 on the left). The second measurement decides for this stretch: three of the four places at which the tone was read, near 12:34, 14:00 and 14:34, lie in it, and at each the tone stands still during the silence.

::image analysis/relock-inside/restored.png | Removal of the silences from the sound. The upper drawing shows the wave as posted, with the silences in orange, and the middle one the same wave with the silences taken out, in which the pieces join. The lower one is a spectrogram of the whole sound without silences

The same holds for the single silent periods and for the breaks. The short burst in the middle of a break is the next piece of the sound, in its proper place.

The evidence is weakest from 15:00 to 17:30, where the sound is nearly empty and the result rests on a control. The program `relock_silences.py`, in the box "Check this page", makes a measurement like the third. It finds a gap of 8 values in 17 of the 20 stretches that can be judged[@16]. From 15:00 to 17:30 it gives 48 on both sides, so there the exact place is not settled[@16].

<details class="data" markdown="1"><summary>The stretch from 15:00 to 17:30 and its control</summary>

In this stretch the third measurement read 32, and only 0.09 and 0.07 of the cuts go on exactly where the wave stopped, 0.001 and 0.000 fit a replaced sound, and the rest fit neither. A control explains the failure. In two pieces of 30 seconds from this stretch, from 15:05 and 16:05, the silences were taken out and put back in both ways, and the sound was stored as MP3 and then in the format of YouTube's copy, Vorbis. The error of the fourth measurement is 0.061 to 0.066 with inserted and 0.169 to 0.193 with replaced sound, and in RELOCK it is 0.075 to 0.083[@8]. The exact place at which the wave goes on cannot be found there, in RELOCK or in the control with inserted silences, since gaps of 0 to 96 values fit almost equally well. For this stretch the result therefore rests on the control and on the size of the error, not on an exact fit.

</details>

Three of the tests, among them the first measurement, had criteria that were written down before they were run, and none met them in full, so the result is graded very likely. It rests on the agreement of the measurements, some of which were added after the first results. In all ten controls of the first row, five sounds treated in both ways, the share of cuts that fit the true answer was over five times the share that fit the other. The [[test-log-sound#were-relocks-silences-inserted-into-its-sound|log entry on the inserted silences]] lists the tests of December 24, including those that failed.

A program or an editor that inserts silence at slightly irregular distances would produce such a pattern. Which one was used is unknown.

### The sound without the silences <span id="restored-sound"></span>

With all silences taken out, the sound lasts 20 minutes and 51 seconds[@5]. All times in this section are those of the shortened sound. In place of an even buzz it has sections with sharp borders, some of them with level bands, as [[lock-sound|LOCK's sound]] has where it plays computer programs.

It is very likely a computer file played as sound. The level bands are steady tones, which any sound with a repeating pattern has. A computer file has them where it contains a table, a list whose entries all have the same number of bytes, because every entry then begins in the same way:

- **Entries of eight values.** Bands lie at about 347, 694 and 1,040 hertz, which are one, two and three times the same tone. If the tone is 1/8 of a rate of values, this rate is 2,773 to 2,776 values a second[@17].
- **Entries of three values.** In other sections a band lies at 924 hertz. If this is 1/3 of the rate, the rate is 2,771.

The two kinds of section thus give one rate to within 0.2%[@5]. A sound with two unrelated tones would do this only by chance, but the agreement is a single one. In addition, rows of 3, 8, 16 or 32 values repeat with a likeness of 0.45 to 0.87, kinds of sound change at sharp borders, and one stretch is nearly empty, all of which is usual in program files. This is not proven, because the file has not been identified and a planned test for an exact rate failed, as the bands waver. The sound ends at about 1,250 Hz, 0.90 of half that rate; as posted, with the silences, [[test-log-soundtracks#is-the-low-band-of-brothers-sound-a-row-of-stored-values|it measures 1,199 Hz]].

This project [[test-log-sound#which-file-is-relocks-sound-and-does-it-hold-pictures|laid the sound out in rows]] and measured each section:

::image analysis/relock-file/map.png | Plan of the whole sound without silences, colored by kind. Tables with short rows alternate with even noise, and one stretch is nearly empty

Left and right change their kind at the same moments, which suggests that they take turns within one file. Two files of the same structure would look alike, and this was not tested. No picture was recognized, which is weak evidence, because a picture known to be in LOCK did not pass the same test.

Two passages occur twice. The one from 0:07 to 1:18 returns at 3:58, and the one from 9:00 to 10:30 at 18:17. A second program confirmed both: the likeness is 0.65 and 0.73, and at other distances at most 0.29[@9]. The two clips are the second passage at its two places:

::sound analysis/relock-inside/restored-9m40.mp3 | The sound without the silences, 30 seconds from 9:40, made quieter. The hum under 40 hertz was removed
::sound analysis/relock-inside/restored-18m56.mp3 | The same passage where it returns, 30 seconds from 18:56

The sound was very likely changed in tempo or pitch. Between the two copies of a passage the distance jumps about every 0.14 seconds, by whole steps of 1/3,050 second[@9]. Programs that change the tempo without the pitch, or the reverse, cut a sound into such short pieces. The change came before the silences, because made afterward it would have disturbed their steady beat. The second program found the jumps in both passages, but could confirm the size of the step only in the longer one. This step is 1/50 of the period of the cuts (61 × 50 = 3,050), which suggests that both belong to one clock; this was not tested. Which program was used, and by how much it changed the sound, is unknown.

The [whole sound without the silences](/wiki/file/analysis/relock-inside/restored-whole.mp3) can also be played (20:51, 7.5 MB).

### Tones at multiples of 61 hertz

A sound that is cut 61 times a second can have tones at 61, 122, 183 hertz and so on. In RELOCK they stand out by 20 decibels or more in 630 of the 1,650 seconds, for example from 1:20 to 3:40[@13]. In other parts they are absent although the cuts continue. The tones have the exact rate of the cuts, so they are very likely an effect of them and not a separate signal.

In a [[test-log-sound#standard-signals-with-detectors-tried-on-real-recordings|search for data signals]], parts of the sound passed the first check for PSK31, a method of sending text by radio at 31.25 steps a second. The rate of the cuts explains why: the search also reads each sound at half its speed, where the 61 cuts become 30.5 a second. The signs read in this way [are not text](/wiki/file/analysis/data-signals/relock-psk31.txt). Between 53% and 81% of them are spaces, against 17% in English text, and the longest passage begins "etttetse a io tei".

### Source of the sound

A search of this project [[test-log-soundtracks#which-soundtracks-share-a-recording-at-another-speed|laid 588 soundtracks over one another]] at 1 to 20 times the speed, forward and backward. It found the known copies, such as [[redloc|REDLOC]] with [[delock|DELOCK]], and the 21 usable control copies, but for RELOCK no recording shared with LOCK, DELOCK, [[retio|RETIO]] or any other video[@10]. It could miss a copy in which only the pitch or only the tempo was changed, and it could not have found a recording cut as RELOCK's is: three other soundtracks, cut in the same way, [[test-log-sound#were-relocks-silences-inserted-into-its-sound|were missed]]. After the silences had been taken out, these three were found, one of them at the second attempt, and RELOCK still matched no other soundtrack of 20 seconds to 40 minutes[@5]. Because RELOCK's sound was itself very likely changed in tempo or pitch, a shared recording could still have been missed. The likeness of the faint music to DELOCK and RETIO is a judgment by ear, and no measurement supports it. Whether it is a known record is unknown.

The computer file that the sound very likely plays was sought in two ways. An earlier [[test-log-files#which-other-soundtracks-are-files-played-slowly|search for files played slowly]] found only the 61 cuts, because the silences hid the rate of the values. [[test-log-sound#which-file-is-relocks-sound-and-does-it-hold-pictures|A later search]] compared pieces of the restored sound with 10.0 GB of files, among them the programs found in other videos. None matches: the best likeness is 0.41, against 0.38 by chance, where two known programs sent through the same steps reach 0.87 to 0.95[@9]. The files were read as numbers of 16 bits; how RELOCK's file was read is not known. The library of JavaFX in [[brill-49999|BRILL 49999]], posted two hours after RELOCK, [[test-log-files#is-javafxs-web-library-played-in-brill-49999|does not fit either]].

The sound [[soundtracks#soundtracks-once-stored-as-mp3|was stored as an MP3]] before it was uploaded, which gives no information about its content.

## Relation to LOCK and DELOCK

RELOCK shares the picture with LOCK and a part of its name with DELOCK, which shows a white grid in frames of 100 × 100 pixels. No picture or sound common to RELOCK and DELOCK was found. [[lock-family|The LOCK family]] compares the related videos.

The 2022 [[answers|answers]], likely from the creator, call RELOCK "same as LOCK" and say that it was posted "as a way of saying that the channel will continue and pickup where we left off"[@11]. The first part agrees with the measurement of the picture, but not with the sound. The second is a statement about intent, which cannot be tested.

## Date and links

RELOCK was posted on February 26, 2016, at 01:46 UTC, according to the community's old video database. In New York it was still the evening of the 25th, the day of the suspension ([both in the timeline viewer](/wiki/timeline-viewer#2016-02-25T14:30/2016-02-26T05:00)). The community's page on RELOCK gives February 21, which is wrong, and a length of 27:25, which is that of the picture alone.

On March 14, 2016, a [[google-plus|Google+ post in cipher]] contained the code of RELOCK's YouTube page. greentomo noticed the post, and rossreed88 decoded it and [found the link](https://www.reddit.com/r/UnfavorableSemicircle/comments/4ae3kh/), which led the community to the second channel.

The [original](https://www.youtube.com/watch?v=9pV9mwnaeVA) is deleted. The community wiki links a [mirror](https://goblinrefuge.com/mediagoblin/u/dances-with-shills/m/relock/).

<details class="data" markdown="1"><summary>Repeating the measurements, and corrections to this page</summary>

The programs run from the project folder with Python, numpy and ffmpeg. `gate.py` must run before `breaks.py`, which leaves out four of the 146 breaks found: the start of the video, one pair between two breaks, and two breaks read only in part.

Two limits for silence were used. The table of the breaks comes from the first reading, in which a period counted as silent if its loudness was under 0.01 on both sides, where 1 is the largest possible value. 142 breaks were read in this way, and about 193 would fit the rhythm from the first to the last. A second reading used the limit 0.026, which lies in the gap between the silent and the sounding periods. The totals of 9,033 silent and about 4,140 single silent periods, and the rule, come from it ([results](/wiki/file/analysis/relock-inside/rule.txt)). It places 197 breaks, of which 190 have silence on both sides. The first is at 0:08.

The fourth measurement and its controls[@7, 8] were made on December 25, 2026, with separate code, which calculates the values after each cut from 14 values before it, and no criteria were set beforehand. The calculation was also learned for other gaps. In 17 of the 30 parts a gap of 0 fits best. In the others, from 7:30 on the right, 12:30 and 15:00 to 17:30 on both sides, it is a gap of 8 to 96 values, by a small margin, and in none the full 120. The same controls were made for three further places. From 5:10 and 12:45 they favor insertion on both sides, and from 13:50 on the right only; on the left they cannot decide.

The following statements of this page have been corrected:

- **The breaks.** The page gave a typical distance of 8.05 and a typical length of 0.15 seconds, because the halves of each break had been counted separately. The distance grows from 8.0 to 8.7 seconds, and the silence from 0.03 to 0.84. The breaks were also said to be missing in the first three minutes, where they are present but short.
- **Single silent periods.** The page gave 1,929, because the first limit for silence was too low. There are about 4,140.
- **Origin of the silences.** The page left open whether sound was lost. The silences were very likely inserted, so that nothing was lost.
- **Differences in brightness.** The page gave 1,081 frames and 6.3 levels, measured on the average color of each frame, which includes the dot. The middle color gives 972 and 5.7.

Four more were made on December 25, 2026:

- **The steady tone.** The table gave 0 as the prediction for replaced sound without saying that this equals a full cycle of 63.5. The two predictions are 6.5 values apart, not 57.
- **The rate of values.** The page counted four bands as four agreements. Three of them are multiples of one tone, so there is one agreement between two kinds of table.
- **The stretch from 15:00 to 17:30.** The page left it as a weakness without a reason. The control reproduces it.
- **Length without silences.** The page gave 20:52. The length is 1,251.6 seconds, which is 20:51 when cut off to whole seconds.

</details>
