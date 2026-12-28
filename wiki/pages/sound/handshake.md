---
title: The handshake, a loud buzz
names: [the handshake]
order: 10
tags: [handshake, found by the community]
summary: "The handshake is a loud buzz of one second, found whole or in part in 14 Unfavorable Semicircle videos and series, most often at the start or the end. At least one copy in each of them is proven. Its purpose and its origin are unknown."
sources: [Handshake, https://www.reddit.com/r/UnfavorableSemicircle/comments/4c8jjk/, https://www.reddit.com/r/UnfavorableSemicircle/comments/4i7rgh/, https://www.reddit.com/r/UnfavorableSemicircle/comments/4ogyhc/, "https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl | mnat's list of findings: the record one_sound_opens_eight_videos, whose name counts openings only"]
evidence:
  - analysis/handshake-page/check.py | measures the main numbers of this page again, with separate code
  - analysis/handshake-page/check.txt | its results
  - analysis/handshake-page/claims.tsv | each statement of this page, its source and how it was checked
  - analysis/handshake-page/draw_page.py | the pictures on this page and three of the sounds
  - analysis/handshake-page/spans.py | lines up every copy, and shows which part of the sound it holds
  - analysis/handshake-page/spans.txt | its results, with the scores of unrelated sounds
  - analysis/handshake-page/search.py | looks for the sound in every different soundtrack held
  - analysis/handshake-page/search.tsv | its results
  - analysis/handshake-page/shape.txt | stretched and sliding copies
  - analysis/handshake-page/phone.txt | the tones beside telephone and modem standards
  - analysis/data-signals/handshake.tsv | the handshake beside real modem and fax recordings
  - analysis/jalvinsach-layers/handshake.txt | the two slowed copies in JALVINSACH
  - analysis/overloaded-layers/under_handshake.txt | the handshake and a second sound in RAPID and FOLD
  - analysis/sound-pages/facts.txt | ten of the copies and two unrelated sounds, measured by another program
  - analysis/sound-pages/level.txt | the loudness through the handshake
  - analysis/signals/hs_ladder.py | measures the tones
  - analysis/signals/part2/hs_free.txt | how many tones there are, with the distortion undone
  - analysis/signals/part2/hs_glyphs.txt | the comparison with 5,144 letters and symbols
  - analysis/reuse-source/hs_step.txt | whether later copies were made from ZUFCHO's YouTube video
---
"The handshake" is the community's name for a loud, rough buzz of one second. The same buzz occurs in 14 videos and series, most often at the very start or the very end:

::sound analysis/handshake-page/handshake.mp3 | The handshake, from the right channel of ZUFCHO, made quieter

The earliest video known to contain it is [[zufcho|ZUFCHO]], posted at 04:31 UTC on March 26, 2016, which lasts under four seconds. Two voices speak, one in each channel, and the handshake follows in the right channel at 2.81 seconds. It is much louder there than in the clip above.

::video one-offs/zufcho | ZUFCHO, in which the handshake starts at 2.8 seconds

| Statement | Certainty | Main reason |
| --- | --- | --- |
| The other 13 videos and series each hold a copy of the sound in ZUFCHO, whole or in part | Proven | [The waves agree](#where-it-is) far better than those of unrelated sounds |
| The start of RAPID holds a copy too, beside the proven copy at its end | Very likely | [Badly distorted](#low-scores) |
| The end of FOLD holds a copy too, beside the proven copy at its start | Likely | [A tenth of a second only](#low-scores) |
| The copies come from a saved sound, and were not made anew each time | Proven for CAB and MUL, likely for the others | [In those two it is one of 19 sound files; three others cut it at the same moment](#it-is-one-recording) |
| Five of its tones are evenly spaced, each 1.63 times as high as the one below | Proven | [Measured](#what-it-is-made-of) |
| Most of what lies above these tones is distortion | Very likely | It returns when the tones alone are overloaded |
| It is a telephone, modem or fax signal | Excluded for the standards tried | [No standard has such tones](#modem) |
| Its purpose and origin | Unknown | [Four ideas](#what-it-may-be), none shown |

## Appearance <span id="what-it-looks-like"></span>

The [spectrogram](https://en.wikipedia.org/wiki/Spectrogram) below shows which pitches the sound contains at each moment. Time runs from left to right, pitch from bottom to top, and brighter means louder. Pitch is measured in hertz (Hz), the number of vibrations a second.

::image analysis/handshake-page/page-look.png | Spectrogram of the handshake. The bright bars are steady tones that start and stop. The dashed line at 0.41 seconds marks the place at which several videos cut the sound in two. The two rings mark dark gaps, [discussed below](#the-symbol-in-the-picture). [The same second in the sound viewer](/wiki/sound-viewer#one-offs/zufcho&t=2.7&s=1.08&ch=r&f=0-4000)

The tone at 492 Hz, close to the first B above middle C on a piano, is prominent in the second half. This may explain why some listeners hear the sound rise.

## Discovery and name <span id="who-noticed-it"></span>

- **March 28, 2016.** Fiddlerblue, like all persons named here a member of the community, [described the first clips](https://www.reddit.com/r/UnfavorableSemicircle/comments/4c8jjk/) of the Twitter series [[cab|CAB]], most of which play bursts of static that [[sequence|stand for a letter]]. Beside numbers 22 and 28 they wrote "there is nothing here." Those two play the handshake.
- **May 6, 2016.** [A post that has since been deleted](https://www.reddit.com/r/UnfavorableSemicircle/comments/4i7rgh/) set the first and last two seconds of [[lone|LONE]] beside the end of ZUFCHO's right channel, and called them exactly the same sound. This is the earliest known statement that a sound is shared. ShadowMorphyn replied that they had noticed it too, and Fiddlerblue that CAB has it.
- **The name.** In the same thread unfavorablist wondered whether it was "some sort of handshake or message header." In computing, a handshake is the exchange that opens a connection between two machines. No earlier use of the name has been found. "Sign-off" and "log-off" are also used.
- **June 17, 2016.** ShadowMorphyn [found it "cut in half"](https://www.reddit.com/r/UnfavorableSemicircle/comments/4ogyhc/) over two clips of the Twitter series [[depth|DEPTH]].

## Copies <span id="where-it-is"></span>

Seven copies follow one after another in the recording below, of which the third to the fifth hold only a part of the sound:

::sound analysis/handshake-page/page-copies.mp3 | The handshake in ZUFCHO, CAB 267, 574016, HARVEST, DUAL, DDR DONE and RUN, set to one loudness, with pauses added by this project

Each copy was laid on ZUFCHO's and moved until the two waves agreed best. The result is a likeness, or correlation [@1]. Unrelated sounds also agree a little at their best place. The same was therefore done with 120 stretches of them, and the best score found there is given as **chance**. It is higher for short pieces than for long ones, because a short piece fits more easily.

::image analysis/handshake-page/page-wave.png | Fifteen thousandths of a second from the second part, in five videos, and at the bottom the place in an unrelated video, LOVE, that fits best. The first five agree in every bend

::image analysis/handshake-page/page-where.png | The part of the handshake that each video holds, from its start (left) to its end (right). White means that the copy agrees almost exactly, blue that it agrees less well, and black that this part is missing or covered by other noise. In the row HARVEST, 0:57:04, only the last 0.3 seconds are clear enough to be scored in the table. JALVINSACH's copies were measured in another way and have one shade

"First part" means the handshake before 0.41 seconds, and "second part" what comes after. The links open the place in the sound viewer.

| Video | Posted | Part and place | Likeness | Chance |
| --- | --- | --- | --- | --- |
| [[zufcho|ZUFCHO]] | March 26, 2016, 04:31 | All, [at 0:02.8](/wiki/sound-viewer#one-offs/zufcho&t=2.7&s=1.08&ch=r&f=0-4000), right channel | the reference | |
| [[lone|LONE]] | March 26, 17:20 | All, [at the start](/wiki/sound-viewer#one-offs/lone&t=0&s=1.2&f=0-4000) and [at 1:14](/wiki/sound-viewer#one-offs/lone&t=74&s=1.2&f=0-4000), where its sound ends | 0.89, 0.89 | 0.32 |
| [[cab|CAB]] | from March 26, 17:23 | All, at the end of 44 of the 1,009 clips held ([CAB 267](/wiki/sound-viewer#clip/cab/267&t=2.4&s=1.2&f=0-4000)) | 1.00 | 0.32 |
| [[mul|MUL]] | from March 27, 2016 | All, at the end of 222 of the 3,979 clips held ([MUL 32](/wiki/sound-viewer#clip/mul/32&t=2.4&s=1.2&f=0-4000)) | 1.00 | 0.32 |
| [[574016]] | June 16, 2016 | From 0.28 to 0.53 s of the handshake, [at the start](/wiki/sound-viewer#one-offs/574016&t=0&s=1&f=0-4000) | 0.98 | 0.56 |
| [[depth|DEPTH]] | from June 17, 2016 | Up to 0.25 s, at the end of piece 37 of its 100 sounds; from 0.28 to 0.53 s, at the start of piece 36. The [[depth#the-handshake-in-it|0.03 s between them is missing]] | 0.99, 0.98 | 0.68, 0.56 |
| [[jalvinsach|JALVINSACH]] | July 12, 2016 | From 0.51 s on, [at the start](/wiki/sound-viewer#one-offs/jalvinsach&t=0&s=26&f=0-400); up to 0.49 s, [at 2:18:20](/wiki/sound-viewer#one-offs/jalvinsach&t=8299&s=28&f=0-400). Both slowed 51.4 times, with another sound over them | 0.93, 0.93 | 0.50, 0.49 |
| [[harvest|HARVEST]] | October 10, 2016 | Second part, [at the start](/wiki/sound-viewer#one-offs/harvest&t=0&s=1.2&f=0-4000) | 0.99 | 0.32 |
| HARVEST, under noise | | Last 0.3 s, [at 57:04](/wiki/sound-viewer#one-offs/harvest&t=3424&s=2&f=0-4000), 2:12:37 and 2:55:43 | 0.80 to 0.82 | 0.36 |
| HARVEST, later | | First part, [at 6:44:32](/wiki/sound-viewer#one-offs/harvest&t=24271.8&s=1.6&f=0-4000) | 0.83 | 0.54 |
| [[rapid|RAPID]] | November 12, 2016 | First part [at the start](/wiki/sound-viewer#one-offs/rapid&t=0&s=1&f=0-4000), second part [at 0:51](/wiki/sound-viewer#one-offs/rapid&t=50.6&s=1.6&f=0-4000), where its sound ends | 0.68, 0.76 | 0.55, 0.32 |
| [[fold|FOLD]] | December 4, 2016 | First part [at the start](/wiki/sound-viewer#one-offs/fold&t=0&s=1&f=0-4000); a tenth of a second at the end | 0.73, 0.80 | 0.55, 0.51 |
| [[moth|MOTH]] | from January 28, 2017 | Up to 0.45 s, [at the start](/wiki/sound-viewer#series/moth-0&t=0&s=1&f=0-4000), at 92% of the speed; then other noise covers it | 0.86 | 0.45 |
| [[dual|DUAL]] | from March 19, 2017 | From about 0.50 s on, [at the start](/wiki/sound-viewer#series/dual-0&t=0&s=1.2&f=0-4000) and [at 1:06:00](/wiki/sound-viewer#series/dual-0&t=3959.6&s=1.4&f=0-4000), where its sound ends | 0.98, 0.99 | 0.28, 0.29 |
| [[ddr-done|DDR DONE]] | December 6, 2017 | All, [at the start](/wiki/sound-viewer#one-offs/ddr-done&t=0&s=1.4&f=0-4000); a [changed copy](#changed-copies) at the end | 0.99 | 0.32 |
| [[run|RUN]] | January 5, 2018 | All, [at the start](/wiki/sound-viewer#one-offs/run&t=0&s=1.4&f=0-4000) | 1.00 | 0.32 |

DDR DONE and RUN come from accounts that [[third-channel|may not belong to the original creator]].

<span id="low-scores"></span>The low scores of LONE, RAPID and FOLD have a known cause: another sound was added to the handshake, and the sum was made so loud that it was distorted.

- **LONE.** The other sound is a [[lone#the-handshake-and-the-overload|steady tone]]. When this tone is added to ZUFCHO's handshake and the sum is distorted in the same way, the [[words#term-match-correlation-or-likeness|likeness]] rises to 0.99.
- **RAPID.** A sum of two such sounds cannot be at its highest while one of them is at its lowest. At the end of RAPID 1.3% of the samples break this rule, and at the start 2.6%, where the criterion set beforehand was 2% at most. With the handshake laid 5 to 50 thousandths of a second wrong, 39% or more do ([[test-log-soundtracks#are-rapid-fold-harvest-and-dual-overloaded-sounds-laid-over-each-other|the test]]). The copy at the end is therefore proven, and that at the start very likely.
- **FOLD.** The start passes a similar test. The piece at the end is too short for one. Its clearest 0.08 seconds score 0.92, but the same 0.08 seconds of the handshake played backward score 0.81, and unrelated sounds 0.51. The copy there is therefore only likely.

::sound analysis/handshake-page/page-distorted.mp3 | Six distorted copies, 0.7 seconds apart and set to one loudness: LONE; HARVEST at 6:44:32; RAPID, start; RAPID, end; FOLD, start; MOTH, slow as it is in the video. Only LONE has the whole sound

::sound analysis/handshake-page/page-jalvinsach.mp3 | The start and the end of JALVINSACH, played 51.4 times as fast by this project. The two pieces of half a second are the second part and then the first, each mixed with another sound

<details class="data" markdown="1"><summary>How the copies were compared <span id="fold-method-of-comparing-the-copies-and-three-further-checks"></span><span id="fold-how-the-copies-were-compared-and-three-further-checks"></span></summary>

1. The reference is the right channel of ZUFCHO from 2.81 to 3.79 seconds, 0.98 seconds long. Pitches outside 60 to 3,500 Hz are removed from it and from every sound compared with it.
2. The reference is slid along the other sound in steps of 1/44,100 of a second, and placed where the two waves agree best.
3. With the position fixed, the two are compared in windows of 0.04 seconds. The longest run of windows that score over 0.5 is the part that the video holds.
4. That part is compared as one piece. This is the likeness in the table.
5. The same piece is slid along two sets of 60 unrelated stretches, 13 and 20 minutes long. The higher of the two best scores is the chance in the table. For JALVINSACH, one value was read for each step of its slowed sound, and chance is the best score at another position or backward.

- **Second program.** `check.py`, which shares no code with the first, measured every row again except JALVINSACH's. The rows that score 0.98 or more agree within 0.02, and the others within 0.03, except FOLD's end (0.92 on a shorter piece). It also searched every clip of CAB and MUL: the 266 with the handshake score 0.997 or more, and the best of the others 0.15.
- **JALVINSACH.** The wave there rests at three heights only. Where it stands at the highest or lowest, the side agrees with ZUFCHO at all of 19,190 values.
- **mnat's search.** Working separately, mnat [reports](https://github.com/MaheshNat/unfavorable-semicircle) the sound in ten of the videos and series and graded the start of RAPID as probable on December 25, 2026. 2,994 other titles reached 0.244 at most.

</details>

### Reports and limits

The community's page lists ten of these videos and series, and other pages of its wiki name HARVEST and RUN. It does not list MUL or JALVINSACH. In those two, and in HARVEST under noise, no earlier report than this project's has been found.

Two reported copies are not copies. The community also lists [[upright|UPRIGHT]] and [[nil|NIL]]. UPRIGHT has a tone near 490 Hz close to its end, but the tones around it differ, as Risto also said. Its best likeness is 0.54, on a piece so short that chance gives 0.66. Every one of the 4,282 NIL clips held is a spoken letter or digit.

Every different soundtrack held, 233 hours with silence included, was searched at normal speed [@2]. Outside the videos above, the best score was 0.44. A copy that was slowed, badly distorted or under loud noise could have been missed: JALVINSACH's [[test-log-soundtracks#what-lies-under-jalvinsachs-grinding-noise|was found only later]], by another method. No earlier video is known to have the sound, but about 10,850 videos of February 2016 [[brill#what-is-missing|are lost]].

## Evidence for a single source <span id="it-is-one-recording"></span>

The copies agree wave for wave. Three explanations were compared:

- A new performance of the sound would differ in small details, and would not score 0.98. The same holds for a program that uses chance. Eight videos and series besides ZUFCHO score 0.98 or more, so this is excluded for them.
- A program without chance in it would give the same wave on every run, which the likeness does not exclude.
- A saved sound, used again and again, also fits, and explains two more facts. In CAB and MUL the handshake is one of [[sequence#order|19 sound files]] from which a program selected at random. In HARVEST, RAPID and FOLD it is cut at the same moment.

HARVEST opens 0.41 seconds into the handshake, and its piece at 6:44:32 fades out between 0.39 and 0.43 seconds. The first piece in RAPID ends there and the second begins there. FOLD's first piece ends there as well. A pause in the sound would explain a cut, but there is none: from 0.05 to 0.93 seconds the loudness never falls below 0.80 on a scale that ends at 1, and at 0.41 seconds it is about 0.9. Either the two parts were kept as separate sounds, or the cut was made at the same place each time. The alternative explanation, a program that makes the two parts one after the other, predicts the same cut. Outside CAB and MUL a saved sound is therefore only likely.

::sound analysis/handshake-page/parts.mp3 | The two parts, with 0.8 seconds of silence added by this project

The sound was also cut at other places. DUAL and JALVINSACH are cut at about 0.50 seconds, and 574016 holds the stretch from 0.28 to 0.53.

### Changed copies

Three copies differ in speed or pitch. MOTH plays at 92% of the speed, which also lowers the pitch, and JALVINSACH's are slowed 51.4 times. The copy at the end of DDR DONE lasts about two thirds as long, while its pitch slides down from 5% below normal to about a third below:

::image analysis/handshake-page/page-slid.png | Spectrograms of the handshake (left) and of the end of DDR DONE (right). The same bars and dark gaps are in both, but on the right they are closer together and slope downward

::sound analysis/handshake-page/ddr-end.mp3 | The end of DDR DONE, made quieter

Playing a sound slower makes it lower and longer. This copy is lower and shorter, so its length and its pitch were changed separately, as sound editors can do. To compare them, the spectrogram of the handshake was shortened and its pitch slid, with many settings, until it fitted best. It then scores 0.80. Thirty unrelated sounds, tried with the same settings, reach 0.52 at most. A search for copies played backward found none.

### Meaning of a shared copy <span id="what-a-shared-copy-means"></span>

A shared copy shows that both videos drew on one sound, but not that one person made them, because anybody could take the sound from a public video or from its unknown first source. The channel [[copycats|biomass]], an imitator, is reported to have used a handshake too.

RUN's copy was very likely taken from YouTube: it has the same small errors that compression left in ZUFCHO's, while the copies in CAB and DUAL do not ([[test-log-soundtracks#were-runs-handshake-ddr-dones-and-twitters-voice-clips-made-from-youtube-copies|the test]]) [@3]. The handshake is therefore no evidence that RUN is genuine. For DDR DONE the same test gave no answer.

Since the copies are one sound, no text or number that differs from video to video is stored in it. The videos differ only in its place, in the part used, and in three cases in its speed or pitch.

## Composition <span id="what-it-is-made-of"></span>

The sound consists of at least five steady tones, and likely of ten. Five can be measured directly: 70.1, 114.0, 186.1, 302.3 and 491.6 Hz [@4]. Each is 1.627 times as high as the one below, and none lies more than 0.21% from the place that an exactly equal ratio would give it. A second program gives the same pitches within 0.2 Hz, except 186.7 Hz for the third, which is then 0.44% off. Chance does not explain the equal ratios: with the lowest and highest tones fixed, the three between them were picked at random 400,000 times, and no set was as even as either measurement. About five more tones, calculated from the distorted wave, continue the same series downward to 6 Hz, which is too low to hear. The lowest is doubtful. mnat counts eight tones, down to 16.4 Hz.

The rest is very likely distortion. The sound was made so loud that the tops of its waves were cut off flat, which adds many new pitches. In ZUFCHO the tops are cut cleanly enough for the missing parts, and so the tones underneath, to be calculated. This project rebuilt the sound from the ten tones, once with the tops cut off and once without:

::image analysis/handshake-page/page-tones.png | Spectrogram of the real sound (top), and of two versions rebuilt by this project from ten tones, with the tops of the wave cut off (middle) and without (bottom). The pattern above 492 Hz appears only when the tops are cut off

::sound analysis/handshake-page/tones-only.mp3 | The version rebuilt without the distortion, as in the bottom picture. It is an estimate by this project, not a recording

Between 600 and 3,000 Hz the picture of the real sound and that of the rebuilding with cut tops score 0.79, where 1 is the same. The rebuilding shifted in time scores 0.42 at most. Without cut tops there is nothing in this range to compare.

The ten tones were calculated from ZUFCHO's wave on the assumption that its tops were cut off, so some agreement was to be expected. The test therefore shows that ten tones and cut tops are enough, without excluding that something else was added. The cut itself is visible: 46% of the samples lie within 2% of the highest possible value.

### The symbol in the spectrogram <span id="the-symbol-in-the-picture"></span>

The community member alexbassguy, on Discord, noticed a symmetrical shape around the 492 Hz tone and wrote: "You NEVER see symmetrical frequency patterns like that in audio, it's just not how audio works." It is formed by the two gaps ringed in the first picture. The tone is a line between two rounded gaps. Turned on its side it resembles ♓, the sign for Pisces. ShadowMorphyn saw a bow instead, and with one more line ♐, the sign for Sagittarius, with which many of the videos' titles begin.

The symbol is very likely a by-product of the distortion. The lower gap is a moment when the tones below 492 Hz are quiet, and it is present without distortion. The upper gap is its mirror image, and in the rebuilding it exists only when the tops are cut off. The alternative explanation is a picture of a symbol turned into sound. alexbassguy tried both: a plain tone with heavy distortion came close to the shape, and a picture of ♓, turned into sound and distorted, looked "very, very similar." These experiments fit both explanations. The rebuilding above favors distortion, because the upper gap appears in it although no symbol was put in. A picture that held only the lower gap would give the same result and is not excluded.

::image HANDSHAKE_RECREATED.png | Spectrogram of alexbassguy's version, made from a plain tone and distortion. Pitch runs across and time runs up. The tone is the bright upright line near the middle, and the gaps lie to its left and right

## Possible origins <span id="what-it-may-be"></span>

| Explanation | For | Against or missing | Result |
| --- | --- | --- | --- |
| [Modem, fax or telephone signal](#modem) | The name; the rough sound | None of 32 standard tone pairs has the ratio 1.627, and no real modem or fax recording resembles it | Excluded for the standards tried |
| [A picture turned into sound](#picture) | Evenly spaced tones, switched on and off | Other sound programs space tones so; no symbol fits | Possible |
| [A marker of start or end](#marker) | At both ends of LONE, JALVINSACH and DUAL (proven), RAPID (very likely) and FOLD (likely), and, changed at the end, of DDR DONE | Also inside HARVEST, a video of almost ten hours; no fixed part for start and end | Possible |
| [A notification sound](#notification) | Suggested on the community's page | No sound library has been searched | Possible, not examined |

<span id="modem"></span>Modems, fax machines and telephones use fixed pairs of tones. A change of speed moves both tones of a pair together and leaves their ratio unchanged. The closest of the 32 pairs, from the V.23 modem, has a ratio of 1.615, which is 0.72% away, more than either measurement of the tones allows. At normal speed a telephone line also carries next to nothing below 300 Hz, where most of these tones are. A [[test-log-sound#standard-signals-with-detectors-tried-on-real-recordings|comparison with seven real modem and fax recordings]], at 1/16 to 16 times the speed, gave 0.67 at best [@5]. This test compares pictures of the sound and has a scale of its own: unrelated sounds reach 0.74 in it, and the two true copies tried gave 0.86 and 0.94.

<span id="picture"></span>Some programs that turn a picture into sound give each row of a picture a steady tone, and make the tone louder where the picture is brighter. Their tones are often spaced by an equal ratio, as here. Synthesizers and other sound programs space tones in this way too, so the spacing fits both. Read as a picture, the tones give this:

::image analysis/handshake-page/page-rows.png | The ten calculated tones, drawn by this project with one row for each, the highest at the top. Bright means loud

It was compared with 5,144 letters and symbols. The best scored 0.51, for a wavy line and the typical symbol gets 0.23. Among so many symbols some agreement is expected by chance. ♓ and ♐ both score 0.23, no better than the typical symbol. A search of 2,376 round-number settings of such a program found one that gives these tones, but it also finds one for 31% of invented sets of tones, so the result carries no weight.

<span id="marker"></span>As a possible marker of start or end, the handshake is proven to stand at both ends of LONE, JALVINSACH and DUAL. It does so very likely in RAPID, whose first copy is badly distorted, and likely in FOLD, whose last copy is only a tenth of a second long. DDR DONE has a changed copy at its end. A marker explains this, but so does a habit of the maker, or a piece of sound left over at both ends of a recording. The part used is not fixed: RAPID opens with the first part and closes with the second, and JALVINSACH does the reverse. In CAB and MUL a random number generator [[sequence#order|selected the sound of each clip]] from 19 files, so there the handshake marks neither the start nor the end of anything in the series. The other 18 are the bursts of static, and each occurs about as often.

<span id="notification"></span>If the handshake is a notification sound that entered a recording, the original should exist in some program or sound library.

Finding the original sound, or a program that produces exactly these tones, would settle the question.

## Other observations <span id="other-things-people-noticed"></span>

- alexbassguy noted that DDR DONE uses "absolutely the same sample as heard in DEPTH and ZUFCHO." The measurements confirm this.
- Risto proposed naming the pitch of a handshake after the line through the middle of the symbol, and put the usual one at exactly 490 Hz. This project measures 491.6. Risto also pointed out weaker tones at multiples of that pitch, which alexbassguy put down to distortion.
- Risto observed that the noise that fills the rest of DUAL lies [[dc-offset|off center]] and the handshake does not. This fits a separate sound placed in front of the noise.
- 574016 has a low noise that recurs, and DDR DONE has a burst like microphone static 11 seconds in. The community's page finds both similar to the handshake. Neither is a copy at normal speed.
- N25_CT13 drew the wave as [[audio-composites|rows of gray dots]], one dot for each value of the sound, a way to look for pictures in it. The result shows blobs in rows, as any steady tones would.

<details class="data" markdown="1"><summary>N25_CT13's picture of the handshake</summary>

::image audio_composites_hsh1.png | The wave of the handshake as a picture, by N25_CT13, in which time runs along each row and then to the next. Bright and dark dots are the high and low points of the wave

</details>

The other kinds of sound, and the videos that share one, are listed in [[soundtracks#the-handshake|The soundtracks]].

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **Chance.** Earlier statement: 0.22 for the whole sound and 0.27 to 0.51 for parts. Corrected: 0.32, and 0.28 to 0.68. A second set of unrelated sounds gave higher scores. No copy is affected, but the margins of the short and distorted ones are smaller.
- **First report of a shared sound.** Earlier statement: a post about a sound that repeats. Corrected: the post already named LONE and ZUFCHO and called the sound the same.
- **DEPTH.** ShadowMorphyn's report of June 2016 was missing.
- **CAB.** Earlier statement: posted directly after ZUFCHO. Corrected: 13 hours later, and three minutes after LONE.
- **The rebuilding.** Earlier statement: judged by eye. It has now been scored, and the limit of the test is stated.
- **The end of FOLD.** Earlier statement: a copy, though the least certain. Corrected: likely, because the piece fits almost as well backward.

</details>
