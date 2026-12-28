---
title: N* BRILL
names: ["n* brill"]
family: The BRILL picture again
families: [brill-family]
also: {first-channel: "BRILL, also on the second channel"}
tags: [BRILL picture, one pixel per clip, speech, voice says letters or numbers, found by the community, lost videos]
summary: "A video of nearly seven hours that is proven to replay BRILL 0 to 5000, the first 5,001 videos of that series, end to end. It includes 18 of which no other copy is known."
date: 2016-03-09
group: second
state: solved
shows: "BRILL 0 to 5000, joined"
channel: "[[second-channel|Second channel]]"
length: "6:56:47"
sources: [N*_BRILL]
evidence:
  - analysis/family-pages/family_checks.txt | the colors against BRILL's, number by number
  - analysis/family-pages/n_brill_5000.txt | all 5,001 places, the last one included, against BRILL 0 to 5000 in color and character
  - analysis/speech/nbrill2.py | the characters against BRILL's
  - transcripts/brill-recovered.csv | the 18 recovered characters
---
N* BRILL is a video of nearly seven hours. It shows one color for five seconds, then the next, while [[unknown-voice|the usual voice]] says one character for each. The video is proven to consist of the first 5,001 videos of the series [[brill|BRILL]], numbers 0 to 5000, joined in order. Tomas F described it as "basically just the first 5,000 frames of BRILL." It came out twelve days after the long [[brill-49999]], on the same day as the short one, and around the time the [[twitter|Twitter account]] opened.

::video one-offs/n-brill

## Comparison with BRILL

BRILL's videos are numbered, so every five-second place in N* BRILL can be compared with one video.

1. **Length.** 25,007 seconds is 5,001 places of five seconds, one for each number from 0 to 5000, as tomasfra [calculated](https://www.reddit.com/r/UnfavorableSemicircle/comments/4fqjrp/) on April 21, 2016. The video has 625,197 frames at 25 a second, 125 for each place[@1].
2. **Color.** The middle frame of each place was compared with the BRILL video of the same number. Of BRILL 0 to 4999, 4,982 are held, and the [[words#term-match-correlation-or-likeness|likeness]] is 1.000. Moved by one place it is 0.866[@1]. With BRILL 5000, which fills the last place, 4,983 are held, and each has the color of its place to within 3 of 255 levels.
3. **Voice.** A program looked for each of the 36 known characters at every five-second step. All 4,983 videos held from BRILL 0 to 5000 agree, in order. Moved by one place only 140 do[@2]. The later program `voice_in_video.py` leaves out the last place and counts the others apart[@3]. Of the places with one character it compares 4,747, and all agree; moved by one place 141 do. At 119 places the voice says "A, B, C". At the 116 places after those that can be compared the C of the video before may still sound: 97 agree, and 19 are heard as B or C, with the right character close behind, at 0.976 or more, where all others stay at 0.78 or less. The first program also uses the moment at which each character begins, and has the right character at those 19 places as well.

::image analysis/family-pages/n-brill-rows.png | Pixels 600 to 849 of the first five rows, in BRILL, in N* BRILL and in the picture of 2022. Three missing BRILL videos are present in N* BRILL

At 1,000 pixels to a row the video fills the first five rows of the picture and one pixel of the sixth, so it is one more part of the [[shared-brill-picture|shared BRILL picture]].

::cloud one-offs/n-brill | The colors of the frames as [[3d-composites|points in space]]. Each pixel of the flat picture is shown for about 125 frames, so the cloud shows which colors occur, and not an object

Its only [[test-log-files#which-tags-did-the-videos-have|tag]], or hidden keyword, was "unfavorablesemi", by a list that dances-with-shills published in 2017. The BRILL clips posted half an hour later had their own title as the tag.

Like many of the videos it contains encoding errors that stop some players. Whether they are intended is unknown.

In March 2016 the Reddit user Cybernetic_Overlord sped it up and heard a [repeating rhythm](https://www.reddit.com/r/UnfavorableSemicircle/comments/4akyno/n_brill_rhythmic_beats/), argued that it [contains the beats of every BRILL video](https://www.reddit.com/r/UnfavorableSemicircle/comments/4aq0qa/n_brill_is_all_the_brill_videos_combined/), and concluded that the whole project is [one big encrypted song](https://www.reddit.com/r/UnfavorableSemicircle/comments/4b3y3r/its_all_one_big_song/). The second claim is right only for BRILL 0 to 5000, because N* BRILL holds no later ones. kissingforcompany had already [matched BRILL 0 to 30](https://www.reddit.com/r/UnfavorableSemicircle/comments/4af177/) with its beginning.

## Recovered videos <span id="it-contains-lost-videos"></span>

hellajt [proposed the method](https://www.reddit.com/r/UnfavorableSemicircle/comments/4fv0l8/) in April 2016: take a recording of each character and have a program find them in N* BRILL. This project applied the method, as step 3 above describes. Of the 116 BRILL videos missing up to number 29273, 18 fall within the first 5,000. N* BRILL holds the character and the color of all 18, so those videos had been made, although no copy of them is known:

| Number | Character | Brightness | In the 2022 picture |
| --- | --- | --- | --- |
| 679 | D | 49 | 52 |
| 1255 | S | 49 | 48 |
| 1462 | Q | 82 | 70 |
| 1551 | N | 113 | 111 |
| 1690 | B | 54 | 41 |
| 1921 | R | 25 | 20 |
| 3160 | K | 49 | 42 |
| 3183 | L | 82 | 84 |
| 3254 | 3 | 82 | 81 |
| 3309 | 2 | 13 | 22 |
| 3399 | Z | 49 | 52 |
| 3594 | U | 85 | 84 |
| 3778 | 9 | 66 | 55 |
| 3876 | 6 | 6 | 11 |
| 3972 | K | 33 | 34 |
| 4059 | F | 26 | 30 |
| 4269 | P | 82 | 79 |
| 4326 | 3 | 26 | 33 |

Brightness is from 0 to 255. The 2022 picture is a JPEG file, so its values are not exact. All 18 differ from it by 13 at most[@1].

The voice agrees with the recording of each character at 0.98 or more, and the next best character reaches 0.88 at most. The one exception is 3309, where C reaches 0.99 beside the 2. BRILL 3308 says "A, B, C", and its C still sounds there.

::evidence transcripts/brill-recovered.csv | the 18 recovered characters
::evidence analysis/speech/nbrill2.py | the matching
