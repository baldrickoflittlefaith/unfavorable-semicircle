---
title: WINGSET
tags: [moving picture, sound not explained]
family: Pulses, lines and noise
summary: "A still pattern of pale blocks in which one patch switches between dim and bright 42 times, over a scratchy noise that pauses every 1.91 seconds. A tone of 215 Hz sounds from 0:46 to 1:01. Neither the picture nor the sound has been identified."
date: 2016-03-27
group: second
state: open
shows: "A grid of pale squares, one blinking"
channel: "[[second-channel|Second channel]]"
length: "2:22"
sources: [WINGSET]
evidence:
  - analysis/wingset-page/CHECKS.txt | the marks for the tests on this page, set beforehand, and later additions
  - analysis/wingset-page/measure.txt | the picture, the pauses, the tone, and the search for LONE's tones; measure.py made it
  - analysis/wingset-page/beat2.txt | the regular pauses in three parts of the sound; beat2.py made it
  - analysis/wingset-page/pairs.txt | the faint lines beside the tone, in two copies and in a tone made by this project; pairs.py made it
  - analysis/wingset-page/coordinator_check.txt | the beat and the lines looked for by separate code
  - analysis/wingset-page/draw.py | the pictures of the frames and of the sound, and two clips
  - analysis/wingset-page/claims.tsv | every main statement on this page, with its source and the check
  - analysis/least-known/measure.txt | the five videos of the comparison, measured
  - analysis/least-known/beat.txt | the first measurement of the beat, and the square against it
  - analysis/least-known/figures.py | the first drawing and the clip of the tone
  - analysis/flash-timing/pictures.txt | the 43 stretches
  - analysis/flash-timing/sync.txt | the comparison with the sound
  - analysis/mp3-survey/table.tsv | the MP3 scores of all soundtracks
  - analysis/slow-files/judge.txt | the steady rates found in the sound
---
WINGSET is a video of 2 minutes 22 seconds, posted on March 27, 2016, on the [[second-channel|second channel]]. One patch of a still pattern switches between dim and bright, over a scratchy noise with regular pauses. The subject of the pattern, the meaning of the switching and the source of the noise are unknown.

::video one-offs/wingset | The video WINGSET ([original link](https://youtu.be/AFsdkATR-Jk), [mirror](https://youtu.be/fglkUHqc35Y))

::image analysis/least-known/wingset.png | Two real frames, enlarged 30 times (top), and all 43 stretches, 30 seconds to a line (bottom). The orange outline, added by this project, marks the patch that switches

## What is known

The words of certainty are [[how-this-project-works#degrees-of-certainty|defined here]].

| Result | Certainty |
| --- | --- |
| One patch of the picture switches 42 times, which gives 43 stretches of 4 to 410 frames | Proven. Three counts agree |
| The noise [pauses every 1.911 seconds](#beat) | Proven to 2:02, very likely from there to the end, where a criterion set beforehand was not met |
| A tone of about 215 Hz sounds from 0:46 to 1:01 | Proven. It was measured in every second of the stretch, at 213.4 to 216.1 Hz |
| The tone was once stored at 2,400 values a second | Very likely |
| The sound was once an MP3 | Proven. The traces score 18.6, and sounds that were never MP3s 6 at most |
| The switching follows the sound | No link found, within [limits](#tests) |
| The [[handshake|handshake]] or the short tones of [[lone|LONE]] occur in it | [Not found](#tests) |
| Subject and source of the picture, source of the noise, meaning | Unknown |

## The picture

The video has 4,281 frames of 16 × 16 pixels, 30 a second. The frame is a coarse pattern of pale blocks with soft edges. A second bright block, at the upper right, stays bright throughout.

::image analysis/wingset-page/frames.png | One real frame from the middle of each of the 43 stretches, in order, with the time at which the stretch begins, in orange where the patch is bright and in gray where it is dim

The patch covers columns 4 to 6 from the left and rows 10 to 13 from the top. In rows 10 to 12 a pixel is on average 40 to 59 of 255 levels brighter in the bright state, in row 13 about 26, and the pixels around the patch rise by up to 24 levels. The patch has only these two states: its brightness, averaged over rows 10 to 12, is 195 to 214 when dim and 234 to 254 when bright[@1].

The picture changes at 132 of its 4,280 steps, and 42 of these are the switches. At the other 90 the whole pattern shifts slightly, by 5.4 levels on average at most, and its tint moves between gray and purple. symstym suggested on April 23, 2016, that slight changes in the rest of the picture are traces of compression.

On the day of posting a user whose account has since been deleted [saw](https://www.reddit.com/r/UnfavorableSemicircle/comments/4c6k88/) "four pixels alternating." symstym [counted the frames](https://www.reddit.com/r/UnfavorableSemicircle/comments/4g5bpp/has_anyone_done_analysis_on_wingset_yet_some/) of each stretch on April 23[@2], and tomasfra had the same numbers. This project measured the saved copy, and all 43 agree[@1]. The patch starts and ends dim, and is bright for 2,377 frames (55.5%).

<details class="data" markdown="1"><summary>The 43 lengths in frames, beginning with dim</summary>

46, 90, 68, 142, 285, 54, 6, 225, 5, 116, 166, 319, 130, 162, 6, 174, 177, 39, 257, 410, 44, 85, 10, 101, 90, 14, 26, 12, 47, 4, 90, 8, 15, 4, 32, 111, 91, 131, 139, 118, 86, 58, 88

</details>

No attempt to read the switching has succeeded. tomasfra tried Morse code without success, as did mnat [independently](https://github.com/MaheshNat/unfavorable-semicircle) in December 2026, and symstym reported no luck with other decoding. The lengths have no common divisor above 1, so they are not exact multiples of a longer unit, as the dots and dashes of a code made by a program would be. A code tapped by hand, or one in which each length stands for a number, is not excluded. With 43 numbers and no known key, many readings could be made to fit.

## The sound

The sound has one channel and is low in pitch. Half of its power lies below 54 Hz, and 99% below 2,200 to 2,400 Hz, depending on the method.

::image analysis/wingset-page/map.png | Spectrogram of the whole sound, 30 seconds to a row, up to 1,500 Hz, in which brighter means louder. The white marks above each row were added by this project and stand 1.911 seconds apart. The numbers are those of the table

| Part | Time | Contents |
| --- | --- | --- |
| 1 | 0:00 to 1:15 | Noise broken by pauses. Those at the marks last about 0.2 seconds, and shorter ones lie between them |
| 2 | 0:46 to 1:01 | A tone of about 215 Hz over the noise. It is weak in its first second |
| 3 | 1:15 to 2:02 | The noise with fewer pauses, most of them shorter than 0.1 seconds. They still fall at the marks |
| 4 | 2:02 to 2:21.5 | The noise with longer pauses again |
| 5 | 2:21.5 to 2:22.7 | Silence |

::sound analysis/wingset-page/start.mp3 | Part 1, from 0:00 to 0:10, at 0.4 of its volume

### Noise and beat <span id="beat"></span>

The pauses are gaps in the higher pitches. This project counted 168 pauses of at least 0.06 seconds. In them the sound between 1,000 and 3,000 Hz falls by 40 decibels, and the rumble below 100 Hz by only 1.4.

The beat is proven to 2:02 and very likely runs on to the end. To measure it, marks at equal distances were laid over the loudness from 300 to 3,000 Hz, and the distance at which it is lowest at the marks was sought from 1.2 to 3.2 seconds, in each part separately:

| Part | Best distance | Marks that fall in a pause | Pauses fill |
| --- | --- | --- | --- |
| 0:00 to 1:15 | 1.911 s | 37 of 39 | 38% of the time |
| 1:15 to 2:02 | 1.911 s | 20 of 24 | 13% |
| 2:02 to 2:21 | 1.894 s | 10 of 10 | 32% |

Here a pause is any moment 10 decibels or more below the usual loudness. Such marks fit best at 1.911 seconds in the first two parts[@3]. In the middle part no distance more than 0.02 seconds from the best comes near it, since the loudness at the marks is 30 decibels below the usual, against 18 for the next best. The value for the last part is less exact, because it rests on ten pauses, but its first pause lies 63.04 beats of 1.911 seconds after the one at 0:02, so the beat very likely does not restart. A turning machine or a regular rhythm would give such a beat.

The sound is not a plain loop of long pieces, because no piece of 8.2 seconds [[test-log-soundtracks#which-soundtracks-play-a-passage-again-and-is-fonds-passage-in-any-of-them|returns as the same wave]]. The return of shorter pieces was not tested.

::sound analysis/wingset-page/end.mp3 | Part 4, from 2:04 to 2:14, at 0.4 of its volume

### Tone at 0:46 <span id="tone"></span>

::sound analysis/least-known/wingset.mp3 | WINGSET from 0:44 to 1:04, at 0.4 of its volume ([in the sound viewer](/wiki/sound-viewer#one-offs/wingset&t=44&s=20&f=0-1500))

On the day of posting unfavorablist noted "one tone-burst from 0:46 to 1:01." On April 23 symstym [measured](https://www.reddit.com/r/UnfavorableSemicircle/comments/4g5wos/) "around 216-217hz." Fiddlerblue answered that it is "a generated tone." This project measures 215.4 Hz over the whole tone, and 213.4 to 216.1 Hz in single seconds, where the noise disturbs the measurement.

::image analysis/wingset-page/lines.png | Spectrogram from 0:49.4 to 0:52.8, up to 5,600 Hz, with faint sounds made visible. In the pauses, lines run at the pitches named on the left. The orange marks show the three short tones of LONE, where nothing stands

The tone was [[test-log-soundtracks#does-wingset-hold-lones-short-tones-and-how-was-its-own-tone-made|very likely once stored at 2,400 values a second]][@4, 5]. In the pauses, faint lines accompany it in pairs, 215 Hz below and above each multiple of 2,400 Hz: at 2,188 and 2,618, 4,585 and 5,016, 6,983 and 7,413 Hz, and further up. YouTube's MP4 copy has them as well. Such pairs arise when a sound with few values a second is brought to a higher rate by drawing straight lines between the values. In such a tone made by this project the lines lie at the same pitches, and from the first pair to the fifth they weaken by 30 decibels, against 31 in WINGSET. In WINGSET all of them are 6 to 8 decibels weaker against the tone, which is unexplained. Values held constant instead of joined would give much stronger lines, with the first only 20 decibels below the tone and not 46. Whether the noise was stored in the same way is not known.

### Traces of an MP3 <span id="mp3"></span>

The traces of [[soundtracks#which-were-once-mp3s|MP3 compression]] score 18.6. In a WebM file, the kind saved here, sounds that were never MP3s reach at most 6.

The wave rests at the five heights −0.96, −0.48, 0, 0.48 and 0.96. [[test-log-files#do-mnats-remaining-findings-on-sounds-and-signs-hold|The same five]] occur in [[sqen|SQEN]], RESQEN, HARVEST and LANYARD. Two sounds that were each overloaded and then added can give such heights. In LANYARD [[lanyard#five-beats|0 is silence, and the full height occurs only on beats up to 0:40]]. In WINGSET [[test-log-soundtracks#are-sqen-resqen-wingset-and-lanyard-sums-of-two-overloaded-sounds|such a sum is very likely]] from 1:16 to 2:08; before and after, for most of the time, one sound plays alone. The two have not been separated. [[test-log-soundtracks#can-the-two-added-sounds-of-wingset-and-sqen-be-pulled-apart|A network trained to do so]] passed 3 of 10 sums made from known sounds, where 8 were required, and was therefore not used on WINGSET.

Some videos of the channels hold [[soundtracks|computer files played as sound]], in which values follow each other at a steady rate. A search found such rates in WINGSET, at 765.6, 1,531.2, 2,296.9 and 3,062.5 a second. These are 20, 40, 60 and 80 times 38.28, the number of blocks that an MP3 plays each second. They therefore very likely come from the MP3 and are no sign of a file.

### Listeners' impressions <span id="impressions"></span>

On March 27, 2016, Cyrus_Kriticos was reminded of wind in a microphone, and joeybug69 of a fax or card machine, with parts like speech. On April 23 symstym also thought of wind in a microphone, on someone's swing set. In a thread of May 1, 2016, Divine_Chaos100 [spoke of](https://www.reddit.com/r/UnfavorableSemicircle/comments/4h7s54/artistic_inspiration/) a "crackling loop." unfavorablist made a [version with less noise](https://youtu.be/0NEhcw6xe_g). The searches for [standard signals and speech](#searches) found neither.

## Tests of WINGSET alone <span id="tests"></span>

| Test | Result | What it could not see |
| --- | --- | --- |
| [[test-log-soundtracks#do-wingset-and-retio-change-in-time-with-their-sound-and-what-is-in-limit|Switches against the starts of sounds]], the two strongest rises of each second | No link. On average a switch is 217 milliseconds from the nearest. When the whole row of switches is moved along the sound, 67% of the wrong positions fit as well or better. A link required under 5% | A link in only a few switches, or a delay that varies |
| Switches against the loudest moments | No link: 25.6% of the wrong positions fit as well | The same |
| [Switches against the beat](/wiki/file/analysis/least-known/beat.txt) | No link: they fall anywhere in the 1.91 seconds (chance does as well in 36% of cases, and under 5% was required) | A link in only a few switches |
| [Short tones of LONE](/wiki/file/analysis/wingset-page/measure.txt), 2,000, 3,170 and 5,070 Hz for 0.12 to 1.4 seconds | Not present from 0:46 to 1:01, nor elsewhere | Tones weaker than a quarter of their height in LONE |
| [The handshake](/wiki/file/analysis/wingset-page/measure.txt) | Not present. The best [[words#term-match-correlation-or-likeness|likeness]] is 0.15. The copies in LONE score 0.89, unrelated sounds 0.32 at most | A slowed copy |
| [[test-log-files#is-a-better-copy-of-any-video-already-held|Other copies]] | An MP4 from the 2023 archive has the same sound and picture. The WebM used here keeps higher pitches, so it is the better copy | An original file, which nobody holds |

The test for LONE's tones looked for a sound at least 10 decibels above its neighbors in pitch for 0.08 seconds. It finds all of them in LONE. In WINGSET it responded only at 5,070 Hz, in seven pauses. The cause is the line at 5,016 Hz, which is 54 Hz lower, belongs to the tone of 215 Hz and is about 65 decibels weaker than LONE's. As a control, LONE's tones were added to WINGSET at 40 places. At a quarter of their height in LONE, 38 to 40 of 40 were found.

## Open questions <span id="what-would-settle-it"></span>

- The source of the sound would be settled by a recording with the same pauses. A candidate, played at the right speed, must have pauses 1.911 seconds apart.
- The switching would require a key, or a second video with the same row of lengths, neither of which is known.
- The source of the picture would have to contain this pattern of blocks. With only 16 × 16 pixels, many different pictures would look like this one, so a match would prove little.

## Name and date

WINGSET was posted on March 27, 2016, at 16:54 UTC, the third of [[zufcho#date|five single videos posted from March 26 to 29]]. The day before came [[lone|LONE]] and the day after [[retio|RETIO]]. These three have frames of 16 × 16 pixels, which no other video of the channel has. RETIO shows a grid whose cells switch, and its changes [[retio#picture-and-song|do not follow its sound]] either. Its sound contains [[retio#song|a record of 1922]], which was compared with WINGSET at many pitches and speeds [[test-log-soundtracks#which-soundtracks-were-changed-in-pitch-or-tempo-by-laying-short-pieces|without a match]].

RETIO has [[retio#breaks-every-1853-samples|small breaks every 1,853 samples]], which a change of speed or pitch very likely left. One program found the same length in WINGSET, but two others did not, so the breaks are not confirmed here.

Cyrus_Kriticos read the name as a set of wings. The [[answers|2022 answers]], written by someone who is likely the creator, do not mention the video.

## The five least-known single videos compared <span id="comparison"></span>

For [[compared|ten entries]] neither the source of the picture nor that of the sound is known. Five of them are single videos of the second channel. No measurement joins the five to one another.

| Measured | WINGSET | [[limit|LIMIT]] | [[upright|UPRIGHT]] | [[lanyard|LANYARD]] | [[bring|BRING]] |
| --- | --- | --- | --- | --- | --- |
| Posted | March 27, 2016 | March 29, 2016 | January 6, 2017 | May 12, 2017 | June 2, 2017, unconfirmed |
| Frame, pixels | 16 × 16 | 32 × 32 | 50 × 50 | 50 × 50 | 50 × 50 |
| Frames | 4,281 | 100 | 362 | 450 | 10,806 |
| Picture | One square blinks | Still | Lines move 15 times a second | Shapes tremble, ten new pictures a second | One color a frame, with stray dots |
| Length of picture, of sound | 2:22, 2:22 | 0:03, 59:44 | 0:12, 0:12 | 0:30, 1:28 | 6:00, 6:09 |
| Sound channels | 1 | 2, different | 2, alike | 1 | 1 |
| Samples at the limit | 1.2% | None | 47% | 0.1% | 69% |
| Average of the wave | 0.00 | 0.00 | −0.01 | 0.00 | −0.21 |
| 99% of the power below, Hz | 2,200 | 3,300 | 5,100 | 3,800 | 5,900 |
| Once an MP3 | Yes | Yes | Cannot be decided | Yes | Cannot be decided |
| Distinctive features of the sound | A beat of 1.91 s | Six sounds return | Tones near 242 Hz and its multiples | A pulse of 0.667 s | Overloaded tones |

"At the limit" means at 0.99 of the loudest possible value or more. The row on power is copied from [[compared|the table of all series]]. UPRIGHT shows 15 new pictures a second and LANYARD ten.

### Searches that covered all five <span id="searches"></span>

<span id="fold-the-15-searches-with-their-results-for-the-five-videos"></span>Fifteen [[sound-searches|searches for voices, signals, computer files and shared recordings]] took in all or most of the soundtracks held, and recognized nothing in these five. What each could not see is given in that table. Two points concern the five alone. UPRIGHT's sound uses some values far more often than others, as a file does, but shows no steady rate. In the search for telephone formats a shorter copy of LIMIT was used, so its sounds 4 to 24 were not covered.

The searches for [[test-log-colours#are-any-videos-colours-text-at-one-value-for-each-true-pixel|text in the colors]] read one color for each frame. They cover BRING, but for the other four, whose frames are pictures, they prove nothing.

<details class="data" markdown="1"><summary>How to repeat the measurements</summary>

The scripts are in `analysis/wingset-page/` and require Python with numpy, scipy, matplotlib and Pillow, and ffmpeg. They are run from the project folder. `MP4` is the file `♐WINGSET.mp4` from the [[downloading|archive of 2023]].

    python3 -B analysis/wingset-page/measure.py
    python3 -B analysis/wingset-page/beat2.py
    python3 -B analysis/wingset-page/pairs.py MP4
    python3 -B analysis/wingset-page/draw.py

The expected output is in the `.txt` file of the same name. In a first test of the beat, the marks of part 1 were carried on unchanged to the end. In part 4, 7.3% of the wrong positions were as good, where under 5% was required. The wrong positions included those inside the same pauses, which had not been foreseen. The test by parts, given above, was added afterward.

</details>

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- Earlier statement: the beat of 1.91 seconds occurs in the first two thirds of the sound. Corrected: it very likely runs to the end. The first measurement used the loudness of all pitches together, in which the rumble covers the short pauses after 1:15.

</details>
