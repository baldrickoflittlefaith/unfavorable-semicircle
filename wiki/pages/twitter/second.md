---
title: SECOND
family: Second account (disputed)
also: {disputed: The second Twitter account}
tags: [one pixel per frame, sound not explained, lost videos, disputed author]
summary: "Two runs under one name, 5,812 clips in four days, posted by the second, disputed Twitter account. The second run holds a very detailed picture, 2,999 pixels wide and about 2,941 high, which is known from a composite by extra, a member of the community. Five clips are held."
date: 2017-12-09
until: 2017-12-13
count: "5,812"
held: "5"
group: disputed
state: partly solved
shows: "A very detailed picture, 2,999 × 2,941"
channel: "[[twitter|Twitter]], second account"
length: "1:12 each"
sources: [SECOND, "https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl | mnat's list of findings: the records second_picture_lines_up_when_gaps_are_restored and strand_repeats_frames_of_second"]
evidence:
  - analysis/mnat-repo/first/second.py | finds the missing clips and draws the corrected picture
  - analysis/mnat-repo/first/second.txt | its results
  - analysis/mnat-repo/first/strand_in_second.txt | STRAND's clips inside SECOND, and the row length
  - analysis/mnat-repo/first/second_copies.txt | where the five saved clips stand in the picture
  - analysis/twitter-pages/counter.txt | the account's own count beside the numbers, tweet by tweet
  - analysis/twitter-pages/deletion_window.txt | the time between each skipped number and the next saved count
  - analysis/twitter-pages/measure.txt | times and lengths from the saved tweets
  - analysis/twitter-pages/later.txt | frames and repeats of the copies on YouTube
---
SECOND is the largest series of the [[twitter|second Twitter account]]. Each video lasts 72 seconds and gives 1,800 pixels of a picture, one in each frame.

::image analysis/mnat-repo/first/second-before-after.png | The picture of the second run. The left panel shows the version by extra, a member of the community, reduced in quality. The right panel shows the same pixels in their right places, by this project, with gray at the bottom for clips that extra's picture does not hold

The first run began on December 9, 2017, at 19:27 UTC and counted up to [♐SECOND 926](https://twitter.com/unfavorablesemi/status/939728823721000960), at 05:29:45 the next morning. Less than two minutes later a new run started [from 0](https://twitter.com/unfavorablesemi/status/939729238529323009). It is known as SECOND II, has different content, and ended with number 4899 on December 13 at 22:24:43.

## The picture

The richest part is the square near the top:

::image Second_center_detail.png | The square near the top, from an earlier version of the [[composites|composite]]

It has a scatter of red dots that some compare to the stars of Sagittarius. With the colors inverted they turn blue and are easier to see.

::image Second_vibrancy_.png | The dots in the square, in an edit by ShadowMorphyn with inverted colors

### The picture put right <span id="put-right"></span>

::image analysis/mnat-repo/first/second-2999.webp | The corrected picture in full size, 2,999 wide, with missing clips in gray

Two faults of the community's picture were removed. [mnat](https://github.com/MaheshNat/unfavorable-semicircle) published the first on December 25, 2026. This project found the second while repeating it.

<span id="missing-clips"></span>The first fault is proven: missing clips had been closed up. A skipped number left no empty place, so everything after it moved. mnat measured the slips at the ten numbers the community had listed. This project compared, at the start of each of 4,640 clips, two answers: the row above lies where it should, or one clip nearer. Without being given the list, the program puts all ten skipped numbers among its 12 strongest places. The [[words#term-match-correlation-or-likeness|likeness]] there rises from between 0.03 and 0.23 to between 0.25 and 0.85. The other two places are new:

- Clip 3585 or 3586 (0.03 without a gap, 0.63 with one; very likely). This is the fifteenth skip that [the account's own count](#how-it-was-posted) places between 3541 and 3602.
- Clip 2474 (0.08 and 0.41; likely). mnat also suspected a gap near 2475. The count does not fall behind there, so this clip was likely online and is only absent from extra's picture.

The five clips that survive on YouTube confirm the places. They stand in extra's picture with a likeness of 0.89 to 0.98, and elsewhere 0.44 at most. Clip 737 stands four places early, and 2054, 2055, 2057 and 2106 stand ten places early, exactly as many as the skips before them.

The second fault, also proven, is that the repeated frames are still in the picture, whose true width is 2,999 [@1]. The clips were made at 25 frames a second and saved at 30, so every sixth frame repeats the one before. extra's rows of 3,598 pixels contain these repeats. A clip fills 2,159.5 pixels there and not 1,800. The width was measured on pixels that are free of repeats: 98 of STRAND's clips [are cut from this series](#strand). Set 1,800 pixels apart, they line up at 2,999, with a likeness of 0.46 to 0.56, against 0.29 to 0.32 at 3,000 and 0.23 to 0.28 at 2,998.

The height agrees with this width. With 2,999 to a row, the numbers 0 to 4899 give 2,941 rows. extra's picture ends inside clip 4655, so the last 244 clips are not in it.

### STRAND is cut from the same clips <span id="strand"></span>

[[strand|STRAND]] 100 to 198 show the first 60 of the 72 seconds of the SECOND clips with the same numbers, as mnat published on December 25, 2026. In this project's repetition 98 of the 99 clips stand at their own number, with a middle likeness of 0.97. Read backward they reach 0.42 at most.

The exception is number 117, which SECOND skipped. STRAND 117 fits the gap [@1]. Its likeness is 0.85 with the row above and 0.79 with the row below, against at most 0.16 with the rows above 963 other clips. The clip that failed in SECOND was therefore posted about two weeks later in STRAND, and is included in the corrected picture. Both series very likely come from one hand with the same files.

::image SECOND.composite.reduced.jpg | The picture of SECOND as published by extra

::image SECOND_3d.png | The colors of SECOND as points in space, a loose cloud without a clear outline. Drawn by Lukidot, a member of the community

::cloud picture/second-composite-reduced@-0.62,0.42,0.7 | The same method applied to the reduced composite above. Its shape differs from Lukidot's. The smaller size and the JPEG compression change the colors, which may be the reason

What the first run shows is not known here. No composite of it is held.

[[test-log-pictures#does-any-other-flat-picture-hold-drawn-letters|A search for drawn letters]] found none 40 pixels high or more at full contrast. Smaller or fainter ones could have been missed.

## The sound

A small number of soundtracks are used over and over. Heraclitus Akimbo counted [four sound files in the first 18 clips](https://discord.com/channels/193619269794267137/193619269794267137/389142561370931211) on December 9, 2017, and showed a day later, at tukkek's suggestion, that some clips have [the same audio at different speeds](https://discord.com/channels/193619269794267137/193619269794267137/389491668023377920). They are louder and harsher than anything before [[reset-strange-yd|the closure of the accounts on September 15, 2017]]. A high "alarm" repeats, for example in [503](https://twitter.com/unfavorablesemi/status/939659564466786304) and [506](https://twitter.com/unfavorablesemi/status/939660051660328960). In 246 and 247 the sound seems to stop before the picture does. These are reports by the community.

Five soundtracks are held, of 5,812. Those of 2054 and 2057 consist of short tones placed on the sixteenth notes of 124 beats a minute. The five share no passage. [[test-log-sound#do-the-soundtracks-of-second-and-strand-hold-text-the-handshake-or-a-file|No text, no handshake and no steady rate of values]] was found in them.

## How it was posted

One clip was posted about every 39 seconds, day and night, which indicates a script. There were pauses, including one of more than 18 hours after [♐SECOND 1980](https://twitter.com/unfavorablesemi/status/940075767521669120), at 04:28 UTC on December 11.

Many saved tweets of this series include the account's own count of its tweets at that moment. Before SECOND the account had posted 18: one text, 16 of [[fmi]], and [[ddr-done]].

| Run | Numbers | Skipped | Clips |
| --- | --- | --- | --- |
| First | 0 to 926 | 4: 82, 249, 623 and 847 | 923 |
| Second | 0 to 4899 | 11: 38, 48, 117, 218, 981, 1060, 1191, 1608, 1749, 1873 and [3585 or 3586](#missing-clips) | 4,889 |
| Both | | 15 | 5,812 |

The community had listed 14 skipped numbers. In every saved tweet the count falls behind the title by exactly the number of skips up to there, so none of the skipped clips was online when the next tweet was saved [@2]. A clip that was online but not kept by anybody would have been counted. The count falls behind once more between SECOND 3540 and 3603, which reveals a fifteenth skip. [The picture](#missing-clips) shows a missing clip at 3585 or 3586. With all 15 the sum reaches 5,830, exactly the count on the profile after the last clip.

A clip that was posted and deleted at once would give the same count. The saved tweets come from a sample of Twitter's live stream, and each holds the count at the moment it was posted. That limits the time for a deletion. After the turn of number 981 it was two minutes, after 1191 less than three, and for the others from about half an hour to five and a half hours. Failed posts are therefore by far the likelier cause for those two, and likely for the rest. The account did delete a clip once, as follows.

After [♐SECOND 1807](https://twitter.com/unfavorablesemi/status/940026397648711680) at 01:12 UTC on December 11, an extra ♐SECOND 771 appeared two minutes later and was soon deleted. Later counts do not include it.

## Authenticity

The skipped numbers were once read as a sign of a new author. The first account skipped numbers too, and often: [[brill]] 116, [[nil]] at least 575 in the numbers after 1412 alone, and [[depth]] 254. [[posting-machine]] compares the scripts. The skips are therefore no evidence against the account, and as any simple script may skip after a failure, little evidence for it.

The length of the clips proves nothing either: Twitter had raised its limit from 30 to 140 seconds on June 21, 2016.

Many people still found this series more convincing than the ones around it. [[twitter#was-the-second-account-genuine|The arguments for and against the account]] are on its page.

## The name

The name might mean the second series after the closure of the accounts on September 15, 2017, following [[fmi]], or a second author. The second run may also correct the first, as RESQEN replaced [[sqen|SQEN]], or only share its name, as [[brother|BROTHER]] and [[sn-brother|⊕BROTHER]] do. None of these can be tested.

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **Width and repeats, December 25, 2026.** This page gave the width as 3,598 and said that extra had taken the repeated frames out. They are still in that picture, and without them a row has 2,999 pixels.
- **Height, December 25, 2026.** This page called the size of extra's picture unexplained, and said that the saved clips could not be located in it. Both followed from the same mistake.

</details>
