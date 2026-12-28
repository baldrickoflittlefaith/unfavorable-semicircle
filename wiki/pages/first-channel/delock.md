---
title: DELOCK
family: LOCK and its relatives
families: [lock-family]
tags: [moving picture, speech, voice says letters or numbers, known song, sound used again, found by the community, in the 2022 answers, spoken words]
summary: "A white grid covers a colored picture. The picture is overlaid with a sliding copy of itself, so that a place is bright only where both are bright. The music is a dance record of 1922, lowered in pitch, and the voice spells \"I am not H\", in which the \"I\" is not proven: it scores 0.60, where letters played backward reach 0.59."
date: 2015-12-28
group: first
state: partly solved
shows: "A white grid. The song is known, and the voice says \"(I) am not H\""
channel: "[[first-channel|First channel]]"
length: "2:52"
sources: [DELOCK]
evidence:
  - analysis/held-pictures/CHECKS.txt | the marks for the sliding copy
  - analysis/held-pictures/layers.txt | the still layer found in the moving one
  - analysis/widths-and-delock/delock.txt | the still picture under the grid, first half against second half
  - analysis/season20-odd-clip/lead_check.txt | the clip that holds a second of music from before DELOCK
  - analysis/hunt/audio/s20.py | places the season 20 clips inside DELOCK
  - analysis/original-series/database_zone.txt | why the old database's times are UTC
---
DELOCK is a video of nearly three minutes on the [[first-channel|first channel]]. It shows a white, maze-like grid over a colored picture that changes 86 times, while distorted music plays and a voice spells a phrase. It was posted on December 28, 2015, at 23:28 UTC, three days into a new group of [[original-series#seasons|numbered videos]], and was the first video with a name since [[or|OR]] in August 2015. Most lists give December 29.

::video one-offs/delock

<span id="certainty"></span>

| Statement | Certainty |
| --- | --- |
| The [music](#the-music-is-homesick) is the recording of "Homesick" by Bailey's Lucky Seven, of 1922, lowered in pitch | Proven. Freezepond recognized it by ear, mnat first identified it by comparison with the record, and [[test-log-soundtracks#do-delock-and-redloc-play-this-recording-of-homesick-or-only-the-same-song|a later test by this project]] found the same: 11 of 13 pieces lie within 0.15 seconds of one line, and none for 20 other candidates |
| The same recording is in REDLOC and HARVEST, slower each time | Proven. Eight of eight pieces of DELOCK lie on one line in REDLOC, at 1.524 times the length, and all 27 pieces of REDLOC's sound agree on one place in HARVEST |
| The 173 clips of season 20 are [pieces of DELOCK's sound](#it-was-cut-up-for-the-numbered-videos) | Proven. 26 of its 27 sounds are cut from DELOCK, with a [[words#term-match-correlation-or-likeness|likeness]] of 0.90 to 1.00. The other begins 1.1 seconds before DELOCK does and runs on into it |
| The three sounds of season 21 are [[test-log-soundtracks#are-season-21s-three-tones-a-stretched-piece-of-delock|a fifth of a second of DELOCK]], stretched | Proven for the place, very likely for the stretching. They fit at 0.97 to 0.98 there, and at 0.90 at most elsewhere in DELOCK |
| The voice spells ["I am not H"](#i-am-not-h) | Proven for "am not H", whose letters match the voice at 0.83 to 0.99. Not proven for the opening "I", which a second program finds at 0.60, where [letters played backward](#i-am-not-h) reach 0.59 |
| Under the grid lies [one picture, multiplied by a copy of itself](#the-grid) that slides by one cell at each of 86 steps | Proven. The subject of the picture is unknown |
| What the grid represents, and what H stands for | Unknown |

## Music <span id="the-music-is-homesick"></span>

The music under the distortion is a record of 1922, "[Homesick](https://youtu.be/Mw6n1LuMaBQ)" by Bailey's Lucky Seven ([Gennett 4979](https://archive.org/details/78_homesick_baileys-lucky-seven-cliff-edwards-ukulele-ike-berlin_gbia0198919b), the B-side of "Carolina in the Morning"). Freezepond recognized it by ear on June 19, 2020. The identification also explains a line in the last [[google-plus|Google+ post]], "HOMESICKDELOCK".

[[words#term-mnat|mnat]], a community member who works separately, compared DELOCK with the record and published the result on December 24, 2026, and [the details](https://github.com/MaheshNat/unfavorable-semicircle/blob/main/findings/findings.jsonl) in a [repository](https://github.com/MaheshNat/unfavorable-semicircle) a day later[@1]. Among 3,767 old recordings, the two transfers of this performance held by the Internet Archive ranked first and second, at 0.146 and 0.115, whereas the third had 0.049. Other bands' recordings of the same song were not among the first 16. DELOCK is 4.33 to 4.40 semitones lower than the record at the same tempo, so by this result it was lowered in pitch and not only slowed. The part of DELOCK from 1:06 to 2:48, which had not been used to set the pitch, agreed with it at 0.33, against at most 0.26 at wrong places.

This project repeated mnat's comparison on December 26, 2026, [[test-log-soundtracks#do-delock-and-redloc-play-this-recording-of-homesick-or-only-the-same-song|with another method]] and one transfer of the record. Pitch and time were fitted on the first 100 seconds of DELOCK. In the rest, 11 of 13 pieces of 10 seconds have their best place in the whole record within 0.15 seconds of the calculated one; the shorter program in the box, which compares the pitches in another way, finds 10 of 13 within 0.2 seconds. For the same song played by three other bands, 16 other records and the record played backward, no piece does. As mnat had found, the tempo is practically that of the record, and the pitch is lower, by 4.35 semitones in this measurement. DELOCK plays nearly the whole record.

The recording was used in three videos, more slowly each time. (The 173 clips of [[original-series#season-20-is-delock-in-pieces|season 20]] play pieces of DELOCK's own version.) [[redloc|REDLOC]] has it 1.52 times slower than DELOCK. [[harvest|HARVEST]] has REDLOC's version, slowed a further 2.05 times and heavily overloaded. The page on the LOCK family describes [[lock-family#one-recording-three-speeds|how this was measured]]. The clips give the same passage from each:

::sound analysis/harvest-elsewhere/harvest-then-redloc-then-delock-same-passage.mp3 | One passage from HARVEST, then REDLOC, then DELOCK

[[retio|RETIO]] uses another record of 1922.

On February 19, 2016, Thick-McRunFast posted [a copy sped up and changed in pitch](https://www.reddit.com/r/UnfavorableSemicircle/comments/46lbvl/), the first known attempt to bring out the music. Later that month FesterCluck [suggested](https://www.reddit.com/r/UnfavorableSemicircle/comments/47z68w/content_id_penetration_testing) that the music came from the cartoon *[Steamboat Willie](https://youtu.be/BBgghnQF6E4)*, and a user whose account has since been deleted found no matching melody. alexbassguy doubted that it was that film but thought it was early cartoon music, and showed that a snippet of it could be [processed into something very close](https://www.unfavorablesemicircle.com/DELOCK_-_RECONSTRUCTED.mp3).

Unfavorablist pointed out that the year 1922 is significant in US copyright: after the extension of 1998, [nothing newer entered the public domain until 2019](https://www.smithsonianmag.com/arts-culture/first-time-20-years-copyrighted-works-enter-public-domain-180971016/).

## The spelled phrase <span id="i-am-not-h"></span>

[Near the start](/wiki/sound-viewer#one-offs/delock&t=19&s=19&f=0-8000) [[unknown-voice|the voice]] spells a phrase. It was first heard as "IANNOP6". The letters are cut from [[unknown-voice#why-we-say-it-is-one-recording|the same recording]] as those of every numbered video. In May 2021 Dom compared each letter with the full reading of the alphabet and read "I AM NOT H", with gaps where the spaces should be. This project's own matching agrees on "am not H", at 0.83 to 0.99, whereas the opening "I" reaches only 0.53[@2]. It is the best of the 36 characters at its place, where the next reaches 0.32, but wrong letters score as high elsewhere in the sound. The meaning of H is unknown. [[max-tend|MAX TEND]] spells a word in the same way.

::image DELOCK_I_am_not_H.png | Sound wave of the spelled phrase in DELOCK (top), and the seven letters cut from the full reading of the alphabet, each at its place, with gaps between the words (bottom). Drawn by Dom in May 2021
::image DELOCK_Dom_analysis.png | Sound waves of the last letter in DELOCK, of H and of 8. The first two rise and fall together, and the third does not. Drawn by Dom in May 2021

<details class="data" markdown="1"><summary>Why a second program gives other figures for the letters</summary>

The program `spelled_words.py`, in the box "Check this page", finds the same letters at 0.96 to 0.99. The "I" is again the weakest, at 0.60, barely above the 0.59 that letters played backward reach. This program cuts the letters from the reading at the pauses, whereas the first keeps a short margin before and after each. With such a margin it also gives lower figures for the two letters that differ most, 0.86 for "M" and 0.56 for "I".

</details>

## Reuse in the numbered videos <span id="it-was-cut-up-for-the-numbered-videos"></span>

McSweepyPants noticed in February 2016 that [numbered videos from December 26, 2015](https://www.reddit.com/r/UnfavorableSemicircle/comments/46ypm7/videos_from_dec_26th_2015_are_made_up_of_portions/), were pieces of DELOCK, posted two days before DELOCK itself. All 173 videos of [[original-series#season-20-is-delock-in-pieces|season 20]] were checked: they are DELOCK cut into slices of four seconds, in an order that appears random[@3]. One slice holds [[test-log-soundtracks#where-season-20s-27th-sound-comes-from|about a second of music]] from before DELOCK begins.

The three sounds of [[original-series#season-21|season 21]] are [[test-log-soundtracks#are-season-21s-three-tones-a-stretched-piece-of-delock|stretched from 0:10.7 to 0:10.9 of DELOCK]], as mnat found in December 2026. Clips of another series that also have the numbers 201540 and 480501 do not fit there.

::image Delock_audio_fragment_in_903_+_5967_+_6101.png | Sound waves of the numbered videos ♐903, ♐5967 and ♐6101, each a piece of four seconds, placed above the part of DELOCK (bottom) from which it was cut. Drawn by Unfavorablist

## The grid

DELOCK begins with a still picture: frames 0 to 90, or three seconds, do not change. [[upright|UPRIGHT]] was made from this picture.

Two layers lie under the grid, and they are proven to be the same picture. One stands still. The other is a displaced copy that moves by one cell of the picture at each of 86 steps, 51 times to the right and then 35 times down. The two are multiplied, so a place is bright only where both are. [[test-log-single-videos#what-moves-under-delocks-grid|The test]] rests on three measurements:

- At all 86 steps the state before fits best when it is moved by 2 or 3 pixels, the width of one cell. A second copy of the video, compressed separately, shows the same.
- Of the states left out of the calculation, all 17 are predicted better by multiplying the layers than by adding them. The error is 86 against 200.
- The still layer is found in the moving one at one place, with a likeness of 0.842. Turned or mirrored versions reach 0.143[@4].

With the two layers separated, 3,730 cells of the picture can be read. The subject is unknown. The picture likely has streaks that rise to the right.

::image analysis/held-pictures/delock-picture.png | Left: one frame of DELOCK, four times brighter. Right: the picture under the grid, put together by this project from all 87 states and two copies, one square for each cell. Gray was never seen

The movement was described by the community in 2016. tomasfra [timed the 86 changes](https://www.reddit.com/r/UnfavorableSemicircle/comments/48gv41/) on March 1 and noted a switch to vertical scrolling. piecat compared the effect four days later to [paper with holes moving over a picture](https://www.reddit.com/r/UnfavorableSemicircle/comments/490f0m). Fiddlerblue counted 50 steps to the right and 35 down in [a thread of May 22](https://www.reddit.com/r/UnfavorableSemicircle/comments/4kgnas/). This project counts 51 and 35; the difference is not explained.

The still layer was found first, and can be shown by itself in three steps:

1. Divide the 5,189 frames of 100 × 100 pixels into two halves, and average each half.
2. Keep only the 1,633 pixels that lie at least 4 pixels from any that is ever white, so that light spilled from the lines cannot matter.
3. Compare the two averages, once as they are and once with one half slid out of place, in the 1,657 positions that leave at least 60 pixels to compare[@5]:

| Compared <!--table--> | In place | Best elsewhere |
| --- | --- | --- |
| Brightness | 0.97 | 0.80 |
| Blue against yellow | 0.96 | 0.89 |
| Red against green | 0.94 | 0.68 |

The two halves therefore hold the same still picture. It consists of soft blotches of red, green and blue, with no recognizable object. The likeness does not fall with distance from the lines, as that of spilled light would.

::image analysis/widths-and-delock/pictures/delock-still-colour.png | The average of all frames, enlarged: the still layer, blurred by the moving one. Gray marks the places hidden by the white lines

In March 2016 the Reddit user piecat had noticed that [the colors stay in place while the brightness moves](https://www.reddit.com/r/UnfavorableSemicircle/comments/490f0m). melezov posted a "static background picture," which matches the green part of the one above at 0.96.

::image sources/web-finds/imgur-delock-background/tRGUVfx.png | Soft green blotches beneath the white grid of DELOCK, the part of the picture that stays in place. Made by melezov in March 2016, who called it the "static background picture"

- [[upright|UPRIGHT]] shows this grid again, shrunk and repeated like a tile. Kai45 saw DELOCK's center square in its lower left, and tukkek [rebuilt DELOCK out of UPRIGHT](https://www.unfavorablesemicircle.com/UPRIGHT.puzzle.mp4) on August 5, 2021. A [[lock-family#one-grid-twice|measurement]] supports this.
- [[crimp|CRIMP]] overlaid on itself makes a square that Lukidot laid over the middle of DELOCK. By measurement, [[crimp#comparison-with-delock|the fit is no better than chance]].
- Daxterapid tracked the color of pixel (50, 50) through the video in July 2021. It changes, though perhaps only from compression. tukkek made [a video of every color change](https://www.unfavorablesemicircle.com/DELOCK.delta.mp4).
- The video has been run as [Piet code](https://www.reddit.com/r/UnfavorableSemicircle/comments/48n3p0/ufsc_attempting_to_run_delock_as_a_piet_code/), a programming language made of colored blocks, and [each image has been timed](https://www.reddit.com/r/UnfavorableSemicircle/comments/48gv41/analysis_of_delock_image_durations/). Neither gave a result.

::image delock_color_map.jpeg | The white grid of DELOCK over blocks of strong color. Made by Daxterapid in July 2021 and called a color map on the community wiki

## The name

The 2022 [[answers|answers]] call DELOCK "a counterpoint" to LOCK, "designed to have more definable human detail." They say the song came from imagining "a homesick intelligence longing for wherever it came from/was used to."

Because of the name, many people thought that DELOCK was the key to [[lock|LOCK]]. No picture or sound common to the two has been found. AvarisX31 suggested [deadlock](https://en.wikipedia.org/wiki/Deadlock) instead, the state in which every part of a program waits for another. The [picture in that article](https://commons.wikimedia.org/w/index.php?curid=47970297), a jammed crossroads, resembles the grid.

## Earlier discussions <span id="old-threads"></span>

The discussions on Reddit in which DELOCK was examined are listed here for reference. The results that came from them are given above.

<details class="data" markdown="1"><summary>Links to 17 discussions of DELOCK's sound, picture and name <span id="fold-links-to-18-discussions-of-delock-s-sound-picture-and-name"></span></summary>

- Sound: [sped up](https://www.reddit.com/r/UnfavorableSemicircle/comments/46lbvl/delock_sped_up_and_slightly_pitch_adjusted/), [speed-adjusted music](https://www.reddit.com/r/UnfavorableSemicircle/comments/47hbqk/more_thoughts_on_speedadjusted_delock_music/), [double speed](https://www.reddit.com/r/UnfavorableSemicircle/comments/481bpi/delock_at_2_speed/), [about 160% speed](https://www.reddit.com/r/UnfavorableSemicircle/comments/48dwik/delock_music_160_speed/), [PSK](https://www.reddit.com/r/UnfavorableSemicircle/comments/47y433/psk_and_lock/)
- Picture: [an early find](https://www.reddit.com/r/UnfavorableSemicircle/comments/46s7d7/pretty_interesting_find_by_uthickmcrunfast/), [combined with LOCK](https://www.reddit.com/r/UnfavorableSemicircle/comments/47h4lj/has_anyone_tried_combining_the_delock_and_lock/), [Piet](https://www.reddit.com/r/UnfavorableSemicircle/comments/486taw/piet/), [does the frame move?](https://www.reddit.com/r/UnfavorableSemicircle/comments/490f0m/delock_frame_movement/), [GIF of the keyframes](https://www.reddit.com/r/UnfavorableSemicircle/comments/4ggc55/gif_of_delock_keyframes/), [an object that looks like it](https://www.reddit.com/r/UnfavorableSemicircle/comments/5ldzj7/so_this_thing_i_bought_awhile_ago_looks_like/)
- Ideas: [the titles are not by a native English speaker](https://www.reddit.com/r/UnfavorableSemicircle/comments/47k97y/theoryobservation_who_ever_is_titling_the_videos/), [a test of Content ID](https://www.reddit.com/r/UnfavorableSemicircle/comments/47z68w/content_id_penetration_testing/), [a pattern-recognition copycat?](https://www.reddit.com/r/UnfavorableSemicircle/comments/480q8o/a_pattern_recognition_copycat_vanity_project/), [DELOCK](https://www.reddit.com/r/UnfavorableSemicircle/comments/4fvflf/delock/), [Delock means Deadlock](https://www.reddit.com/r/UnfavorableSemicircle/comments/85ihof/delock_means_deadlock/), [DELOCK and REDLOC](https://www.reddit.com/r/UnfavorableSemicircle/comments/89c4ey/delock_and_redloc_similarity/)

</details>
