---
title: "♐ (nameless)"
names: [nameless video]
family: The numbered videos
tags: [speech, voice says letters or numbers, spoken words]
summary: "A video of 8.5 seconds titled only with the symbol ♐, in which the voice says \"1 0 X 1 0\". It likely gives the size of the 100 videos posted less than six hours later."
date: 2016-01-05
group: first
state: partly solved
picture: "black with a few dots"
shows: "Says \"10 x 10\", likely the size of the next picture"
channel: "[[first-channel|First channel]]"
length: "0:08"
sources: [nameless_video]
evidence:
  - analysis/voice-page/words.txt | the five characters, with their times and scores
  - analysis/original-series/upload_times.txt | when the next 100 videos went up
  - analysis/original-series/parts/widths.txt | the test for a row width in season 23
  - analysis/video-order/results.txt | the same test in the combined order, under NEW
  - analysis/original-series/draw.py | draws the picture
---
The title of this video is the symbol ♐ and nothing else. On a black background with a few scattered dots, [[unknown-voice|the usual voice]] says "1 0 X 1 0". The description under the video was "10 x 10".

::video one-offs/nameless

The video was posted on January 5, 2016, and was the first of that year. The saved file carries the time it was encoded, 18:41 UTC. [McSweepyPants reported it](https://www.reddit.com/r/UnfavorableSemicircle/comments/46r1hm/) on February 20, 2016.

## Reading of the five characters

The sound was compared with the 36 characters of [[unknown-voice|the full reading]], on a scale where 1 is identical and 0 unrelated. The five clips score 0.97 to 0.99 for 1, 0, X, 1 and 0, at 0.5, 2.3, 4.2, 5.7 and 7.5 seconds. The best wrong character scores between 0.31 and 0.76 at those places[@1]. The description gives the same text independently.

## Likely meaning <span id="probable-meaning"></span>

The phrase is likely the size of the next picture. At 00:27:56 UTC on January 6, less than six hours later, [[original-series#every-season|season 23]] began: exactly 100 silent videos in 3 minutes and 9 seconds[@2]. Laid out ten to a row, their colors run from blue and purple at the top, through red, to green.

::composite clips/season-23@10 | The colors of season 23, ten videos to a row, also available [with a picture of each clip](/wiki/clip-wall#season-23&w=10&cell=25)

Three facts support this reading:

- The count is exact: 10 × 10 is 100. No other season has 100 videos.
- No video that is held was posted between the two.
- [[brill-b|BRILL B]], the only other video of the channel known to have a description of this kind, says "1000", and the series that follows it makes its picture at 1,000 to a row.

<details class="data" markdown="1"><summary>A second time in the files, and the order it gives</summary>

::image analysis/mnat-round2/links/season23-order.png | Season 23, ten to a row, in the order of the file times (left) and in the order of a second time, stored in the headers of the files (right)

The video files of seasons 19 to 25 carry a second time in their headers. Ordered by it, [[test-log-original#does-a-second-clock-in-the-video-files-give-a-better-order|seven of the 100 clips change place]], and the colors of videos one to nine places apart become more alike. One of 20,000 random changes does as well over these distances, but 8% do between direct neighbors, so this order is likely right[@3]. mnat [published it](https://github.com/MaheshNat/unfavorable-semicircle) on December 25, 2026. The players on this wiki still use the earlier order.

</details>

The colors do not confirm the width. A test for the distance at which the videos of season 23 resemble each other finds none better than chance, and the expected 10 ranks only 22nd of the 48 distances tried in [[original-series#order|the combined order]]. With only 100 pixels the test had little to work with.

In May 2016 unfavorablist asked in [a thread called "10x10"](https://www.reddit.com/r/UnfavorableSemicircle/comments/4i61uk/) whether the phrase applied to the videos that came after. Yam0048 suggested that 10x10 and 1000 could be image sizes. Neither named the 100 videos. Both descriptions were published before the community began to make [[composites]] in April 2016.
