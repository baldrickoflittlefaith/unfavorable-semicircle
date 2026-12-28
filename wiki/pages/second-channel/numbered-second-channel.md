---
title: Ten numbered videos
names: ["numbered videos (2nd channel)", "numbered videos (new channel)"]
family: The BRILL picture again
families: [brill-family]
tags: [BRILL picture, one pixel per frame, computer file as sound, sound used again, found by the community, found by this project, first published by mnat]
summary: Ten videos of July 2016 with six-digit names, like those of the original series. They are copies of ten BRINE videos, posted a second time.
date: 2016-07-12
until: 2016-07-13
count: "10"
held: "all"
group: second
state: solved
shows: "BRINE again, under new names"
channel: "[[second-channel|Second channel]]"
length: "3:00 each"
sources: [Numbered_videos_(2nd_channel)]
evidence:
  - analysis/numbered-brine/streams.py | compares the recordings inside the files
  - analysis/numbered-brine/streams.txt | the result, video by video
  - analysis/numbered-brine/compare.py | compares every frame with all 16 BRINE videos
  - analysis/numbered-brine/community_colours.py | where the flipped colors come from
---
::video series/numbered-260265 | The first of the ten to be posted, which is also BRINE 0. The player lists the ten by number

The ten videos were posted over July 12 and 13, 2016. Their names recall the [[original-series|original numbered series]], but they are ten [[brine|BRINE]] videos posted a second time, two months later[@1].

| Posted as | BRINE video |
| --- | --- |
| 260265 | BRINE 0 |
| 673624 | BRINE 1 |
| 160096 | BRINE 2 |
| 629096 | BRINE 3 |
| 544105 | BRINE 4 |
| 537539 | BRINE 6 |
| 953125 | BRINE 7 |
| 254167 | BRINE 8 |
| 347862 | BRINE 9 |
| 113450 | BRINE 10 |

## Evidence

The saved files were compared byte by byte. Each pair has the same length, about 1.3 million bytes, and differs in only 16 bytes, in the part that labels the file. The picture and sound data are identical. A new recording or a fresh compression of the same material would differ throughout, so both uploads came from the same file[@1].

::evidence analysis/numbered-brine/streams.txt | the comparison, video by video

On July 13, 2016, Tomas F joined the first five into a picture. Three minutes later Cyrus_Kriticos likened it to [[brill-49999|BRILL 49999]], and after 13 more Tomas F wrote that it [looks "a lot like the five or six previous map-like things"](https://www.reddit.com/r/UnfavorableSemicircle/comments/4sn4je/). Nobody is recorded as noticing then that the videos were the same. mnat first published it, on December 25, 2026.

The ten follow BRINE's own order. BRINE 5 was skipped, and 11 to 15 never followed. The reason is unknown. The program behind the tweets [[posting-machine|skipped any post that failed and never went back]], so a failed upload is one possibility for BRINE 5.

## The picture

The size and the rows are BRINE's: 1,000 pixels to a row, [[true-sizes|sent at 55.5 pixels a second and saved at 30 frames a second]], ten rows to a video. The ten videos hold rows 1 to 50 and 61 to 110 of the BRILL picture. The small jump halfway down is where BRINE 5 is missing.

The colors of the videos are not flipped. tomasfra's [[composites|composite]] of July 2016 has its hues mirrored around green and magenta, which was taken for a change made by the creator. It is present only in that composite, and the videos have BRINE's normal colors. Exchanging red and blue while making the picture gives the same result, and some image tools do that by accident[@2].

::image analysis/numbered-brine/four-pictures.png | The videos as they are match the community's "corrected" picture. With red and blue exchanged, they match the one it was corrected from

::cloud all/numbered | All ten in 3D

## The sound

The sound is [[brine|BRINE]]'s. The hiss is [[brine#a-windows-program-as-sound|a computer file played as sound]]. It plays [[brine#a-part-of-qt5webkitdll|two Windows libraries]], one from the video editor Shotcut. 260265, which has the sound of BRINE 0, and 629096, which has that of BRINE 3, also hold [[brine#the-table-of-a-64-bit-program|the table of a 64-bit Windows program]]. In some of the videos there is [[brine#the-recording-under-the-hiss|another recording under it]].
