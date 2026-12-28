---
title: UPRIGHT
family: LOCK and its relatives
families: [lock-family]
tags: [moving picture, sound not explained, found by the community]
summary: A video of twelve seconds with moving gray lines, which are DELOCK's grid, shrunk and repeated like a tile. The sound, overloaded tones and rumble, has not been identified.
date: 2017-01-06
group: second
state: partly solved
shows: "DELOCK's grid, shrunk and repeated"
channel: "[[second-channel|Second channel]]"
length: "0:12"
sources: [UPRIGHT, DELOCK]
evidence:
  - analysis/families/lock-links/upright3.txt | DELOCK's grid in UPRIGHT
  - analysis/least-known/steps.txt | the speed of the movement, the gray stretch and the blue spot
  - analysis/least-known/measure.txt | the file and its sound, measured again
  - analysis/least-known/figures.py | the drawings and the clip
  - analysis/mnat-round12/moments.txt | which moment of DELOCK stands between the bars
  - analysis/mnat-repo/pictures/speckle.txt | an earlier test of this, with too few pixels
  - analysis/handshake-page/spans.txt | the end of the sound against the handshake
  - analysis/audit/dates.txt | the saved channel page
  - analysis/second-channel-page/measure.txt | the first Reddit thread about it
---
::video one-offs/upright

UPRIGHT is a video of 12 seconds, posted on January 6, 2017, on the [[second-channel|second channel]]. Gray lines, upright and level, move about on it. They are the grid of an earlier video, [[delock|DELOCK]]. The origin of that grid and the source of the sound are unknown.

::image analysis/least-known/upright.png | Six of the 362 frames, enlarged. At 4.40 seconds the picture is lost. Parts of it return over a second, and at 5.50 seconds the whole picture is back

## What is known

| Subject | Known | Certainty |
| --- | --- | --- |
| Lines | DELOCK's grid, reduced to 0.39 and repeated like a tile | Proven. An early check of the line ends [failed](#it-is-delocks-grid). In a later one the opening of DELOCK agreed best of 170 passages, in both halves of UPRIGHT and in both copies |
| Pattern between the bars | The background of DELOCK's still opening, its first three seconds | Proven. It fits at 0.49 to 0.61, and the next best three seconds of DELOCK at 0.19 |
| Picture | 362 frames of 50 × 50 pixels, 30 a second. The picture moves on every second frame, so 15 times a second | Measured |
| Gray stretch | From 4.40 to 5.50 seconds | Measured |
| Sound | Two channels, alike ([[words#term-match-correlation-or-likeness|likeness]] 0.9995). 47% of the samples are at the limit of the scale[@4] | Measured |
| Tones | About 242 Hz and whole multiples of it, in short held notes | Measured in one note. What makes them is unknown |
| Handshake | Not present | Tested |
| Person in the picture | Seen by some | Not needed to explain the lines |

## The picture

### DELOCK's grid <span id="it-is-delocks-grid"></span><span id="delocks-grid"></span>

ShadowMorphyn wrote on January 7, 2017, that ["the beginning of UPRIGHT is DELOCK"](https://discord.com/channels/193619269794267137/193619269794267137/267148961528283138), without saying whether the picture or the sound was meant. Kai45 saw that the lower left holds the center of DELOCK, and tukkek [rebuilt DELOCK from it](https://www.unfavorablesemicircle.com/UPRIGHT.puzzle.mp4) on August 5, 2021.

::image analysis/least-known/upright-delock.png | DELOCK, DELOCK reduced and repeated, and the average of UPRIGHT's frames. The orange box is the same square in each

This project [[test-log-pictures#is-delock-in-upright|measured the fit]]. UPRIGHT's frames were lined up and averaged, and DELOCK was reduced, repeated and slid under them. The likeness is 0.73[@1]. DELOCK turned or mirrored gives at most 0.47, and the best of 70 other pictures 0.30. This fit shows the grid only: by the program in the box, DELOCK reaches 0.75 and its bars alone, white on black, reach 0.72. One pixel of UPRIGHT covers 2.58 of DELOCK. [mnat](https://github.com/MaheshNat/unfavorable-semicircle) found the same independently, published on December 25, 2026 ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl), `upright_is_delock_tiled`), and showed the repeat in UPRIGHT alone: moved by 39 pixels the average picture resembles itself. This project measures 0.96 down and 0.91 across, against 0.77 and 0.27 at most from 36 to 42 pixels otherwise. The program `upright_tile.py` finds the size of the repeated part and its place in DELOCK from the two videos.

The link is proven by [[test-log-pictures#which-part-of-delock-is-in-upright-and-what-is-left-without-it|a test of the pattern between the bars]], described in the next paragraph. The uneven stripes can also be matched by eye, in all four quarters of the picture. [[lock-family#how-we-know|The LOCK family]] sets it beside the other links between these videos.

The pattern between the bars is proven to be the background of DELOCK's opening. mnat published this on December 25, 2026 (`upright_speckle_is_delocks_opening`), and [[test-log-pictures#which-part-of-delock-is-in-upright-and-what-is-left-without-it|a test by this project]] confirms it. DELOCK begins with a still picture of three seconds, frames 0 to 90. Between the bars this still fits UPRIGHT best of all 170 windows of three seconds, in both halves of the frames and in both copies (0.49 to 0.61, where 1 is identical; the next best has 0.19)[@2]. The simpler program in the box finds the same window first, at 0.33 and 0.41 in the two halves, against 0.18 at most for later ones.

::image analysis/mnat-round12/upright-moments.png | How well each three seconds of DELOCK fit UPRIGHT between the bars

DELOCK does not explain everything. The still, reduced, sharpened and repeated, accounts for 75 to 79% of UPRIGHT's average picture. The rest is not compression noise, because it is 16 times as large as in a film made from DELOCK alone. It repeats every 39 pixels like the grid, and changes with time. Its origin is unknown. The sliding layer of DELOCK is [[test-log-pictures#is-the-rest-of-upright-delocks-sliding-layer|not the main source]], but could supply half of it or less.

::image analysis/mnat-round12/upright-remainder.png | UPRIGHT, DELOCK's opening fitted to it, and what is left, as it is and three times stronger. Below right: the same for a film made from DELOCK alone

StrugLove and ShadowMorphyn see a person from the shoulders up, like a newsreader. The match with DELOCK explains the lines without a person.

### Movement and the gray stretch <span id="movement-and-the-grey-stretch"></span>

On arriving at an even frame, counted from 0, a pixel changes by 4.6 levels of 255 in the median, and at an odd frame by 0.2. Of the 102 larger changes, 97 fall on even frames[@3]. The picture was therefore likely made at 15 frames a second and saved at 30. After 11.7 seconds it hardly moves.

At frame 132 the whole picture turns to plain gray. Lines and specks return where something moves, and at frame 165 the full picture is there again. A video stores a few [full frames](https://en.wikipedia.org/wiki/Video_compression_picture_types) and, between them, only what changes. A lost full frame has this effect, as the community noted. Whether the damage was deliberate cannot be seen. The [[answers|2022 answers]] speak of "a bit of datamoshing/encoding errors thrown in," without naming UPRIGHT.

The picture is gray, except at the right edge from 9.9 to 11.0 seconds. There a few pixels in row 39 are strongly blue, with faint tints around them. The spot is not explained.

The frames are not single colors, so there is no [[composites|composite]] and no [[true-sizes|true size]].

::image Upright.gif | The whole video as a moving picture: white bars at right angles on a dark ground. Made by parsec

## The sound

::sound analysis/least-known/upright.mp3 | The whole sound, at a fifth of its volume. The original is very loud
::image analysis/least-known/upright-sound.png | The same 12 seconds ([in the sound viewer](/wiki/sound-viewer#one-offs/upright&t=0&s=12&f=0-3000)). Short bright lines are tones. The band at the bottom is the rumble

The rumble below 45 Hz has half of the power. It pushes the wave to the limit of the scale, so everything else is chopped by it. Between the rumble stand short notes. The one at 7.5 seconds has tones at 242, 483, 1,208, 1,450, 1,690 and 2,417 Hz: 1, 2, 5, 6, 7 and 10 times 242. A pipe, a reed, a voice and an electronic tone can all have such a series.

The community lists UPRIGHT among the videos with the [[handshake|handshake]], but no copy of it was found. The end of the sound has a tone near 490 Hz, but the tones around it differ, as Risto had also said. The best match is 0.54, on a piece so short that unrelated sounds reach 0.66.

Listeners reported the following:

- Lukidot noted that the start is like sounds in DELOCK.
- Risto called the high noise "a really bad flute, or a Floppy Disk Drive." With the noise removed, Risto heard a mouse click at the very end, which the program Audacity can record when it is stopped. This would suggest a live recording. This project has not checked it.
- alexbassguy found no voice behind the distortion, but thought the spectrogram looked like a converted image.

::image UPRIGHT_SPECTRO.png | Spectrogram of the sound, in which most of the strength lies in the low pitches. Drawn by alexbassguy
::image Upright_incomplete_handshake.png | Spectrogram of a short stretch, with green lines by Risto around a structure that resembles part of a handshake

## Tests of the sound <span id="tests"></span>

| Test | Result | What it could not see |
| --- | --- | --- |
| [[test-log-soundtracks#is-roots-sound-made-from-locuss|DELOCK's sound in UPRIGHT]] | Not found | Badly distorted copies. The same search missed REDLOC in DELOCK, a known case. [[test-log-soundtracks#which-soundtracks-share-a-recording-at-another-speed|A later search]] finds that case, but it needs sounds of 15 seconds or more. [[test-log-soundtracks#is-uprights-sound-taken-from-delock-redloc-or-relock|A third]] places 12 seconds of REDLOC correctly and finds nothing of DELOCK, REDLOC or RELOCK in UPRIGHT. A copy as distorted as REDLOC could still be missed, so Lukidot's remark is not refuted |
| [[test-log-soundtracks#every-copy-of-the-handshake-and-which-part-it-holds|The handshake]] | Not a copy | A copy slowed or bent beyond the places tried |
| [[test-log-soundtracks#which-soundtracks-were-once-mp3s|Traces of an MP3]] | Cannot be decided: 3.8, where 6 is needed | Anything, because the sound has too little treble |
| [[test-log-files#which-other-soundtracks-are-files-played-slowly|A file played slowly]] | Not shown. The values crowd at a few heights, as text would make them, but the rate differs in each stretch (81 to 89 a second) | Overloading makes values crowd as well |
| [[test-log-soundtracks#is-crimp-slowed-down-in-brother-2|⊕BROTHER 2]] | No shared sound. UPRIGHT served as a comparison | |
| [[test-log-files#is-a-better-copy-of-any-video-already-held|Other copies]] | The 2023 archive has an MP4 with the same picture and sound, but its sound ends at a lower pitch | An original file |

[[wingset#searches|Fifteen wider searches]] covered UPRIGHT as well, and [[wingset#comparison|a table]] sets it beside four other videos of unknown source. At 12 seconds it is too short for the search for repeated passages.

## Open questions <span id="what-would-settle-it"></span>

- Whether DELOCK's sound occurs in UPRIGHT is not settled for a badly distorted copy. [[test-log-soundtracks#is-uprights-sound-taken-from-delock-redloc-or-relock|A search proven on 12 seconds of REDLOC]] did not find it. A cleaner copy of either sound would help.
- The mouse click could be checked by comparing the last 0.2 seconds with the end of a recording stopped in Audacity.
- The source of the grid would settle DELOCK and UPRIGHT together.

## Date

UPRIGHT was posted on January 6, 2017. [A link on Reddit](https://www.reddit.com/r/UnfavorableSemicircle/comments/5mfqdr/upright/) dates from that day at 19:50 UTC, so the community's date of January 7 is a day late. Its DIAGONAL page says January 21, but a copy of the channel saved that day already calls the video two weeks old.

It stands alone, a month after [[stem|STEM]] and three weeks before [[diagonal|DIAGONAL]], and no series followed. The community found it similar in its pulsing look to [[lanyard|LANYARD]], but UPRIGHT shows 15 new pictures a second and LANYARD [[test-log-pictures#do-lanyards-pictures-change-at-a-fixed-distance-return-or-follow-the-sound|ten]]. The 2022 answers do not mention it.
