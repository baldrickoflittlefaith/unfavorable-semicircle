---
title: ROOT
family: "Third channel: pictures and shapes"
summary: "ROOT is LOCUS 12, a video from 2016, with the same picture and the same sound. The slight difference in color comes from a label in the file. It was the third channel's last video before the list of real accounts of March 2019 left the channel out."
date: 2019-01-01
group: disputed
state: solved
shows: "LOCUS 12 again, posted two years later"
channel: "[[third-channel|Third channel]] (disputed)"
tags: [3D shape, computer file as sound, sound used again, found by this project, first published by mnat, disputed author]
sources: [ROOT]
evidence:
  - analysis/shapes-pages/root_label.py | compares the stored picture of ROOT and LOCUS 12, and the two color rules
  - analysis/shapes-pages/root_label.txt | its results
  - analysis/file-habits/root_locus.txt | ROOT compared with all sixteen LOCUS videos
  - analysis/root-locus-sound/filter.txt | what was taken out of the bass
  - analysis/root-locus-sound/wave.txt | ROOT's sound against LOCUS 12's, over the whole length
  - analysis/root-source/root.txt | which of YouTube's two versions ROOT's sound came from
  - analysis/file-habits/root_sound.txt | ROOT's sound compared with all sixteen LOCUS videos
  - analysis/third-channel/widths.txt | which row widths fit the channel's videos
---

ROOT 0 is a video of 7 hours 16 minutes 45 seconds, posted on January 1, 2019, at 00:17 UTC on the [[third-channel|third channel]], whose authorship is disputed. It is a copy of [[locus|LOCUS]] 12, which had been posted on the second channel in November 2016. The picture and the sound are both those of LOCUS 12.

::video one-offs/root | ROOT 0 ([on YouTube](https://youtu.be/qKuxiiVUB4Y))

The frames are mostly green, and about one in 63 is black. The sound is a low rumble, in one channel, from start to finish. As in LOCUS 12, it is [[locus#files-in-the-sound|a piece of `libcef.dll`]], the library of a browser engine, played at 180 bytes a second.

## The picture is LOCUS 12's

This project found the match on December 23, 2026, and [mnat](https://github.com/MaheshNat/unfavorable-semicircle) published it first, two days later. Three measurements support it:

1. Both videos have exactly 786,151 frames, which alone proves little, because all sixteen LOCUS videos have that number.
2. ROOT has 12,493 near-black frames. All of them fall at the same places as those of LOCUS 12, which has the same number. Chance would give about 200 shared frames, and the fifteen other LOCUS videos share 174 to 293.
3. The stored pictures agree. A video file holds the brightness of a frame and two color differences, not red, green and blue. These numbers were read from both files at three places, 40,000 frames each. Frame for frame, they differ by 0.2 to 0.3 on average, while they vary by 3 to 6.5 within LOCUS 12 itself. The difference is about what saving a video again would cause.

ROOT therefore holds no other picture. LOCUS's colors are [[locus#from-frames-to-points|places on a 3D shape]], and those of LOCUS 12 are half of one of its eight copies.

::cloud one-offs/root | ROOT as points. The black frames sit apart from the green cloud

::cloud series/locus-12 | LOCUS 12 as points, for comparison

### The colors were not changed <span id="the-colours-were-not-changed"></span>

A player that follows the label in ROOT's file shows slightly different colors. On average ROOT then has less green than LOCUS 12: 171 against 184 in the last stretch measured. The label is the whole cause:

- The stored numbers can be turned into red, green and blue by one of two standard rules, called BT.601 and BT.709. A file can carry a label that names its rule.
- ROOT's file is labeled BT.709. The saved copy of LOCUS 12 has no label, and the software used here then applies BT.601.
- When ROOT's stored numbers are read by BT.601 as well, the result is LOCUS 12's colors, to within 1.4 levels out of 255. Read by BT.709, as the label says, they are 9 to 17 levels away.

| ROOT's stored numbers read by | Distance to the colors of LOCUS 12, at three places | Average green in the last stretch (LOCUS 12: 184.0) |
| --- | --- | --- |
| BT.601, as LOCUS 12 | 1.4 | 183.9 |
| BT.709, as the label says | 9.5 to 16.6 | 171.0 |

The pictures of ROOT on this wiki are read by BT.601, like those of all other videos.

The label may have been added by YouTube or by the program that saved the video. It does not show an intention to change the colors.

## The sound is LOCUS 12's

ROOT's sound is [[test-log-soundtracks#is-roots-sound-made-from-locuss|the same recording from start to finish]], at the same speed. In 2,620 blocks of ten seconds the two agree at 0.966 on average, where 1 is identical; 99.9% of the blocks are at 0.9 or more. In four one-minute pieces, the soundtracks of the fourteen LOCUS videos with another sound reach at most 0.04. ROOT's sound comes 0.039 seconds later and has lost some bass below about 6 Hz, which ordinary saving can cause. When that is allowed for, LOCUS 12 explains 99.96% of it [@1].

[[locus#sound|LOCUS 7]] has the same soundtrack as LOCUS 12, so the sound alone could have come from either. The picture is that of LOCUS 12.

::sound analysis/root-locus-sound/ROOT-8-times-as-fast.mp3 | ROOT from 3:53:20, eight times as fast
::sound analysis/root-locus-sound/LOCUS-12-8-times-as-fast.mp3 | LOCUS 12 from the same moment

## Made from a YouTube copy

ROOT's sound was made from a copy of LOCUS 12 downloaded from YouTube, [[test-log-soundtracks#was-roots-sound-made-from-a-youtube-copy-of-locus-12|not from the creator's own file]] [@third-channel-8]. YouTube compresses every video that it receives, which leaves small rounding errors in the sound. It makes several versions of each video, each with its own errors. Two versions of LOCUS 12 are held here, a WebM and an MP4.

The test measures how much of the difference between the two versions is present in ROOT. A sound made from the WebM version gives 1, and one made from the MP4 version gives 0. ROOT gives 0.99 at 20 to 170 Hz. The WebM version's rounding errors did not exist until YouTube made that version. The program `which_copy.py` repeats the test on four pieces from 500 to 3,000 Hz: 0.94 to 0.97 of the WebM version and at most 0.02 of the MP4 version. Below 400 Hz its shares are unsteady, because the two versions are nearly the same there and a filter changed ROOT's lowest pitches.

One check failed at first: ROOT holds more change than a single conversion would leave. A stricter test was therefore added, with its criteria written before it was run. It compares ROOT with the rounding steps stated in the WebM file, and gave the same answer in all 40 pieces.

::image analysis/root-source/steps.png | How close each sound's values lie to the rounding steps of YouTube's copy. A sound made from an original spreads evenly. One made from the YouTube copy heaps up on the steps, and so does ROOT

LOCUS 12 had been public since November 2016, so making ROOT required nothing that the public did not have. This does not show who made it, because the creator could download the video too. ROOT is no evidence for the creator. That its source was a public copy is at most [[third-channel#youtube-copies-as-raw-material|weak evidence against]].

## Publication

ROOT 0 was posted 79 days after [[gen]]. The number in the title suggests a series, but no ROOT 1 followed. It was the channel's last video before the [[google-plus|Google+ list]] of real accounts, of March 2019, left the channel out. The channel then posted nothing until [[form]], exactly a year after ROOT.

## Earlier work

On January 1, 2019, Heraclitus Akimbo opened the sound of ROOT 0 beside that of LOCUS 0 on the Discord, found the waves "similar, but not the same," and thought that they might be two chunks from one source. ben's fractals also wrote on the community wiki that LOCUS's sound "is also present on ROOT." The link between the two series was thus first noticed in the sound. LOCUS 0 has a different recording from LOCUS 12.

ungato counted 765 black pixels among 47,906, which is the same share, one in 63. The whole video has 786,151 frames, so the count likely used a sample.

N25_CT13 laid the frames out in a square and plotted them in 3D. The square shows only bands of green that change with time, as this project's drawing does:

::composite one-offs/root@887 | ROOT, 887 frames to a row, nearly a square

In N25_CT13's flat picture [[test-log-pictures#which-composites-on-the-wiki-differ-from-the-videos|red and blue are exchanged]]. With them put back it agrees with LOCUS 12 to 1.45 levels on average.

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **Colors, December 23, 2026.** This page stated that ROOT is LOCUS 12 "with its colors changed" to green. LOCUS 12 is as green as ROOT, and the difference between them is not in the picture.

</details>
