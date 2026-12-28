---
title: The missing repeats
finds: [duplicate videos, identical videos, exact copies, repeated videos]
order: 5
was: [duplicates]
also: {first-channel: The numbered videos}
tags: [short clips, lost videos, found by the community, found by this project]
date: 2015-04-05
until: 2016-02-05
summary: "Unfavorable Semicircle's first YouTube channel began with about 48,000 one-color videos. Among those whose black dot can be seen, exact copies of earlier videos are almost absent, although random selection would have produced many. YouTube likely refused them, so that an unknown number of videos is missing."
sources: [Original_unnamed_series, "https://www.reddit.com/r/UnfavorableSemicircle/comments/4hyvgu/ | tomasfra on the purpose of the dots, May 5, 2016", "https://www.reddit.com/r/UnfavorableSemicircle/comments/4jomgl/ | Bacon__Waffles on dots in long videos, May 17, 2016"]
evidence:
  - checks/missing-repeats/missing_repeats.py | the black videos of season 11, season 9, and colors with their sounds, in one program that readers can run
  - analysis/dots-survey/pairs.txt | pairs with the same picture in every season, against shuffled sounds
  - analysis/log-checks/outputs/chk.txt | the 124 pairs of season 9
  - analysis/letters-page/copies.txt | the videos that are identical in picture and sound
  - analysis/videos.csv | every video with its color, its sound file and its file time
  - analysis/original-series-random/order_key.txt | both recorded times of every video
---

The [[original-series|original series]] of the YouTube channel Unfavorable Semicircle consists of about 48,000 short videos, posted between April 2015 and February 2016. Each shows one color, nearly always with one black dot, and most play one spoken letter or digit. Colors, dots and sounds combine as if at random, so that some videos should be exact copies of earlier ones. Wherever the dot can be seen, such copies are almost absent. YouTube likely refused them as duplicates.

The clearest case is season 9, one of the 26 runs, called seasons, in which the series was posted. Its videos say only "0" or "1". In 124 pairs of them the picture is the same, down to the place of the dot. The sound should then be the same in about 62 pairs, and it is the same in one[@1, 2].

::image analysis/diagrams-words/repeats.png | Pairs of videos with the same color, and how many of them also have the same sound, by chance (gray) and as found (colored). In the top row the dots stand at different places, in the middle row at the same place, and in the bottom row both videos are pure black. The orange circles were added by this project. Only seasons with the voice are counted. The exact numbers of the top row are 358,856 by chance and 358,892 as found

| Statement | Certainty |
| --- | --- |
| Exact repeats are nearly all missing among the videos whose dot can be seen, and among the black videos of season 11 | **Proven** |
| YouTube refused them | **Likely** |
| New videos were compared with those of earlier seasons as well | **Possible** |
| The dots were added so that YouTube would accept videos with the same color and sound | **Possible** |
| The number of missing repeats in the whole series, and their places in the order | **Unknown** |
| Why season 12 kept about half of the expected repeats | **Unknown** |

The words of certainty are [[words#term-proven-very-likely-likely-possible-unknown|defined in the glossary]].

## Exact repeats

Two videos are exact repeats if they agree in color, in the place of the dot and in sound. The [[original-series#dots|dot]] is a single pixel at one of 2,500 places, and was found in 91% of the videos[@14]. The titles are left out of the comparison, because they are random numbers.

These pairs from season 9 show what is found instead of repeats. In each, both videos are white and have the dot at the same place[@2]:

| First video | <!--table-->Says | Second video | Says |
| --- | --- | --- | --- |
| ♐38931 | 1 | ♐553680 | 0 |
| ♐662548 | 1 | ♐866926 | 0 |
| ♐694117 | 1 | ♐113722 | 0 |

The season has 1,300 different pictures, and none occurs more than twice[@2]. This is what remains if each picture is kept once with "0" and once with "1".

::composite clips/season-9@64 | The colors of season 9 in the order of the file times, 64 to a row. White fills most of the picture, because 1,088 of the 1,424 videos are pure white and differ only in the place of the dot and in the sound

## Videos with a visible dot

The same comparison was made for every season in which the voice speaks. Seasons without a pair of this kind are left out of the table. The last column gives the average of 1,000 trials in which the sounds of a season were exchanged at random[@1].

| Season | <!--table-->Pairs with the same picture | Same sound | Expected by chance |
| --- | --- | --- | --- |
| 9 | 124 | 1 | 62.0 |
| 6 | 11 | 0 | 5.6 |
| 7 | 121 | 0 | 3.4 |
| 16 | 109 | 0 | 2.9 |
| 10 | 3 | 1 | 1.5 |
| 4 | 41 | 0 | 1.1 |
| 2, 5, 11, 13, 14 and 17 | 21 | 0 | 1.0 |
| All | 430 | 2 | 77.3 |

Chance does not explain the result of season 9. A fair coin thrown 124 times gives at most one head with a probability of about 1 in 10<sup>35</sup>[@2]. Season 6, which also has only "0" and "1", shows the same absence on a smaller scale, and none of its 1,000 trials gave so few repeats.

No other season is conclusive alone, because fewer than four repeats are expected in each. Taken together, the ten seasons other than 9 and 6 have one repeat where about ten are expected, which chance would give in fewer than 1 of 1,000 cases.

Only the pair of season 9 is identical in every frame and in its sound track. The pair of season 10 agrees in color, dot and character, but is [[test-log-letters#exact-copies-in-the-whole-channel|not among the videos found identical]][@5].

The absence concerns whole videos only. If the place of the dot is disregarded, color and sound repeat together in 358,892 pairs, where chance gives 358,856[@11]. Repeats were therefore not avoided when colors and sounds were combined.

## Black videos

A black dot does not change a pure black picture, so that two black videos with the same sound are exact repeats. Season 11, posted on June 12, 2015, has 35 pure black videos. It uses 37 sounds, which are the 36 letters and digits and a reading of all of them. Random picks would give about 23 different sounds among 35 videos, and about 16 pairs with the same sound. All 35 sounds are different[@3], whereas 10,000 random trials never gave more than 31 different ones[@4].

The two sounds that are absent from these videos are "0" and "1". They are also the only two that had already been posted in pure black, two months earlier in season 6: ♐810388 says "1" and ♐249444 says "0"[@3]. Each of the 36 characters thus occurs exactly once in pure black in the whole series. If two of the 37 sounds were absent by chance, they would be these two in 1 of 666 cases, a comparison that was made after the result was known.

This suggests that new videos were compared with those of earlier seasons as well. The saved files cannot confirm it, because the sound tracks for "0" and "1" are not the same in the two seasons[@20]. If they already differed when they were sent, a black "0" or "1" in season 11 would not have been an exact repeat. Seasons 9 and 10 also have two versions of these sounds, which [[test-log-letters#two-versions-of-the-0-and-1-sounds|a change in YouTube's own processing]] explains best.

## Repeats that remain

Of the videos held, 5,732 pairs are [[test-log-letters#exact-copies-in-the-whole-channel|identical in picture and sound]][@5]. Apart from the pair of season 9, all are black or very dark:

| Season | <!--table-->Identical pairs | Kind of picture |
| --- | --- | --- |
| 7 | 2,910 | Dark, no dot visible |
| 17 | 2,754 | Dark, no dot visible |
| 6 | 41 | Dark, no dot visible |
| 12 | 20 | Pure black |
| 22 | 5 | Black or nearly black, silent |
| 9 | 1 | White, dot visible |
| 16 | 1 | Dark, no dot visible |

### Dark colors

The copies on dark colors do not contradict the absence elsewhere. On most dark colors no dot can be found in the saved videos[@14], likely because YouTube's compression removes it. Two videos that differed when they were sent can therefore be identical as saved.

The hidden dots likely stood at different places, as they do in the brighter videos. In that case only about two true repeats would be expected in each of seasons [[season-7|7]] and [[season-17#exact-copies|17]][@13], and their removal could not be noticed.

### Season 12 <span id="reasons-for-doubt"></span>

Within the series, season 12 is the strongest objection to a general refusal of repeats. It was posted on the same day as season 11 and has 33 knocks and scrapes in place of the voice. Its 51 pure black videos contain 20 identical pairs, although a black dot cannot have made pure black videos different when they were sent. Repeats are nevertheless too few here: chance gives 39 pairs, and none of 50,000 random trials gave as few as 20[@6].

::composite clips/season-12@38 | The colors of season 12 in the order of the file times, 38 to a row. The first 50 videos are black or nearly black, and most of the later ones are a dull yellow-brown

The repeats do not begin at once. The first 30 black videos, posted within 13 minutes, all have different sounds[@7]. The division is the same by the file times, by the listed upload times and in the [[words#term-combined-order|combined order]] of both[@24].

| Pure black videos | <!--table-->Number | Different sounds | Expected |
| --- | --- | --- | --- |
| First 30 | 30 | 30 | 20 |
| Last 21 | 21 | 19 | 16 |
| All | 51 | 32 | 26 |

The season also has videos that are almost black and show no dot. In the two commonest of these colors, given here as red, green and blue on a scale of 0 to 255, repeats of the sound are nearly absent:

| Color | <!--table-->Videos | Different sounds | Expected | Pairs with the same sound | Expected |
| --- | --- | --- | --- | --- | --- |
| (1, 1, 1)[@8] | 28 | 27 | 19 | 1 | 11 |
| (0, 0, 2)[@21] | 18 | 18 | 14 | 0 | 5 |

A refusal of exact repeats does not explain this. If the dots stood at different places, as in the brighter videos, two videos with the same sound were not exact repeats, and about 11 and 5 such pairs should have remained. The dots may already have been lost when the videos were compared, but this has not been tested.

The late repeats among the pure black videos have a possible explanation. The first 30 may have been sent in one color and the last 21 in another, one of them pure black and the other nearly black, which YouTube's conversion made equal. A video of the second group could then have the sound of one in the first without being an exact repeat. This would explain why the repeats begin so late, and why nearly every sound occurs at most twice. It does not explain two sounds that occur twice among the last 21 videos. The pattern was noticed in the finished list, and the explanation has not been tested.

### Season 22

Season 22, posted in December 2015, lasted only 138 seconds, and five pairs of its silent videos are identical[@5, 25]. One of these pairs is pure black, so that at least this repeat was neither refused nor left out. The other four could have had different dots that are no longer visible.

## Cause

Three explanations have been considered:

| Explanation | In its favor | Against it |
| --- | --- | --- |
| YouTube refused the repeats | Only complete repeats are missing, and a member of the community described such a rule of YouTube in 2016 | The repeats of seasons 12 and 22. In July 2016 YouTube accepted [[numbered-second-channel|ten videos of the second channel]] whose picture and sound are identical to those of earlier ones[@30] |
| The creator, or the program that made the videos, left them out | It would also remove only complete repeats | The repeats of seasons 12 and 22 |
| They were posted and later lost | None | A list of February 23, 2016, names 48,262 videos, and [[test-log-files#the-february-2016-list|all but three are held]][@15]. An earlier loss would have had to affect exact repeats alone |

The first is likely, mainly because tomasfra, a member of the community, [described such a rule](#earlier-work) in 2016. The tests themselves cannot distinguish it from the second, which remains possible. The ten videos of July 2016 do not refute a refusal in 2015, because they were posted more than a year after seasons 9 and 11, and on another channel. No record of a refused upload was found, and no statement by the creator on the matter.

### Purpose of the dots

The dots may have been added to make videos with the same color and sound different, as tomasfra also proposed. Without them, about 15,600 videos, a third of the series, would have repeated an earlier video of the same season[@18].

Later series fit this explanation. In [[brill|BRILL]] each video has about ten dots in several colors, which according to tomasfra was a remedy for dots that could not be seen on dark colors. None of its 29,158 saved videos is an exact copy of another[@5]. tomasfra supposed that Twitter accepted identical videos. The [[april-10|April 10 series]] on Twitter has no such dots, and all 1,100 pairs with the same color and sound [[test-log-dots#which-videos-have-dots-and-were-they-there-to-make-files-differ|are identical]][@16].

The purpose nevertheless remains only possible, because long videos have dots too, although they needed no such protection.

## Number of missing videos

The number can be estimated only where one color was used very often. Both estimates assume that repeats were the only videos lost:

| Videos | <!--table-->Held | Possible different videos | Estimated missing |
| --- | --- | --- | --- |
| Season 9, pure white[@28] | 1,088 | 5,000 | About 139 |
| Season 11, pure black[@17] | 35 | 37 | Very roughly 65 to 85 |

In season 9 the possible videos are 2,500 places of the dot with two sounds each. About 1,227 random picks are needed to obtain 1,088 different ones, and chance can move the estimate by about 25 in either direction. In season 11, 100 random picks reach 34.6 different sounds on average, and 120 reach 35.6[@17]. This estimate is much less certain, because chance alone can move it by 20 or more. If "0" and "1" were refused because of season 6, more black videos are likely missing.

Each missing video moves all later ones by one place, which distorts any picture that the season may contain. The places of the missing repeats are unknown. The article on [[missing-videos|missing videos]] describes the search for such gaps.

## Earlier work

That repeats would arise and be refused was [suggested by tomasfra](https://www.reddit.com/r/UnfavorableSemicircle/comments/4hyvgu/) on May 5, 2016: "at some point, there would be videos that match previous ones exactly, and YouTube doesn't allow you to re-upload identical videos." Fiddlerblue replied that this made sense, but recalled having uploaded identical videos to YouTube by mistake, which would speak against such a rule. On May 17, 2016, Bacon__Waffles [called the idea plausible, but objected](https://www.reddit.com/r/UnfavorableSemicircle/comments/4jomgl/) that dots should not be necessary in videos such as [[brine|BRINE]] 0 and 1.

This project measured the absence of the repeats on December 23, 2026. The order of the black videos in season 12, two of its colors close to black and the times between the remaining copies were examined later that month.

<details class="data" markdown="1"><summary>The 35 pure black videos of season 11, in the order of the file times</summary>

The order runs down each pair of columns. "All" stands for the reading of all 36 characters[@23].

| Sound | <!--table-->Video | Sound | Video | Sound | Video | Sound | Video |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | ♐218549 | Z | ♐19578 | X | ♐20901 | W | ♐452638 |
| 8 | ♐972532 | O | ♐855219 | S | ♐301301 | 6 | ♐934311 |
| M | ♐864477 | L | ♐356032 | I | ♐736432 | 4 | ♐271254 |
| U | ♐818576 | A | ♐191409 | 9 | ♐709484 | 2 | ♐380571 |
| F | ♐14073 | All | ♐119472 | J | ♐52370 | Y | ♐355973 |
| Q | ♐628459 | T | ♐381103 | 7 | ♐344683 | P | ♐49562 |
| H | ♐981655 | K | ♐229330 | R | ♐405343 | E | ♐180409 |
| D | ♐322693 | 3 | ♐971859 | B | ♐200845 | C | ♐473884 |
| N | ♐704514 | G | ♐709578 | V | ♐945872 | | |

</details>

<details class="data" markdown="1"><summary>The sounds of the 51 pure black videos of season 12, in the order of the file times, and the one pair of the color (1, 1, 1)</summary>

Each video is represented by its sound, and the sounds are numbered by their first appearance[@7].

| Black videos | Sounds |
| --- | --- |
| 1 to 30 | 1, 2, 3 and so on to 30, without a repeat |
| 31 to 51 | 29, 26, 31, 32, 22, 5, 23, 10, 17, 6, 32, 21, 20, 11, 24, 18, 12, 13, 2, 28, 26 |

The first repeat is the 31st video, ♐335098, at 14:23 UTC. It has the sound of ♐728797, whose file time is 54 seconds earlier. Among the last 21, only sounds 26 and 32 occur twice, where six such pairs are expected.

In the color (1, 1, 1), only ♐489344 and ♐689001 have the same sound. They are not identical, because their first frames differ[@26].

</details>

<details class="data" markdown="1"><summary>The times between the remaining copies</summary>

A service that needs time to examine an upload could miss a copy that arrives soon after, whereas a program that checks its own list would not. Short times between the remaining copies would therefore favor a refusal by YouTube. The table gives the times by the saved files. It leaves out seasons 6, 7, 16 and 17, whose copies likely had different dots when they were sent[@7, 9, 25].

| Season | <!--table-->Identical pairs | Time between the two videos |
| --- | --- | --- |
| 22 | 5 | 2 to 105 seconds |
| 9 | 1 | 51 seconds |
| 12 | 20 | 54 seconds to 4 hours 20 minutes |

In season 9 the surviving pair, ♐662055 and ♐458615, is the closest in time of all 124, whose median is 2 hours 10 minutes[@2]. If the surviving pair were any one of the 124 at random, it would be the closest in 1 of 124 cases.

Season 12 does not fit. Most of its repeats lie far apart, and its first 30 black videos, posted within 13 minutes, contain no repeat, although about 13 pairs are expected[@7]. The comparison was also made after the results were known, so that it does not decide between the explanations.

</details>

<details class="data" markdown="1"><summary>The five identical pairs of season 22</summary>

All videos of the season have the same silent sound track. The seconds are counted from the first video of the season by the file times[@25].

| Color | <!--table-->Videos | Seconds |
| --- | --- | --- |
| (2, 0, 0) | ♐905697, ♐265635 | 13, 15 |
| (2, 0, 1) | ♐477170, ♐303092, ♐720058 | 61, 65, 76 |
| (0, 0, 0) | ♐367018, ♐832854 | 33, 138 |

The three videos of the second line form three pairs. Two more pairs have a common color in the list of videos: ♐743327 and ♐528196 in (0, 0, 18), and ♐464056 and ♐275037 in (6, 1, 0). Neither is among the videos found identical[@5]. The comparison of pairs, for which the colors were read again from the videos, counts six pairs with a common color instead of seven[@27].

</details>

<details class="data" markdown="1"><summary>Tests that show no missing repeats, and seasons that could not be tested</summary>

- **Dark colors.** Among the videos with a voice and a dark color without a visible dot, 9,729 pairs agree in color and sound, where 9,851 are expected. In 97 of 1,000 random trials there were as few[@12]. No removal is visible in this group, for the reason given above.
- **Season 1.** All 1,247 videos have the same silent sound track, so that color and dot place alone decide. Two pairs agree in both, where 1.7 are expected[@19], and neither is among the videos found identical[@5]. The numbers are too small for a conclusion.
- **Seasons 22 and 23.** Neither has a pair with visible dots at the same place[@19].
- **Seasons 15, 20 and 21.** They have noises, music and tones, and hardly any video repeats the color and sound of an earlier one[@18].
- **Copies across seasons.** The comparison of whole files was made within each season. Apart from the black videos, it was not tested whether copies from different seasons are missing.

</details>

<details class="data" markdown="1"><summary>Method, and how to repeat it</summary>

1. Take the 31st frame of every video, or the last if the video is shorter. Its median color is the color of the video. The darkest pixel is the dot, and counts as visible if it is more than 12 levels darker than the median brightness[@29]. For season 9, the whole first frames were also compared, which also gives 124 pairs[@2].
2. Within each season, list all pairs of videos with the same color and dot place. For the black videos, list all pairs.
3. Count the pairs with the same sound.
4. Exchange the sounds of the season at random, count again, and repeat this 1,000 times. The average is the number expected by chance. For the comparison without the place of the dot, 200 times were used.

`missing_repeats.py` performs the test of season 11 from the list `videos.csv` alone, and that of season 9 from the 1,424 videos. It should report 35 different sounds, against 23 for random picks, and one pair of 124 with the same sound. Its saved output covers the list only, so that the result given here for season 9 comes from an earlier program, `chk.py`[@2]. `missing_repeats.py` also counts pairs by color and sound alone, among all videos with the voice, including those without a visible dot: 369,198 pairs, where 369,278 are expected[@4].

The order of the black videos in season 12, two of its colors close to black and the times between the remaining copies were counted by hand from the list of videos, and have not been confirmed by a program.

The other expected values and the estimates were calculated by hand from random picks among equally likely sounds or videos:

- **Ten seasons together.** Without seasons 9 and 6, 77.3 − 62.0 − 5.6 = 9.7 repeats are expected. If their number varies as that of rare independent events does (a Poisson distribution), at most one occurs in about 1 of 1,500 cases.
- **Season 11.** 35 videos form 595 pairs, of which one in 37, or 16, should have the same sound. The diagram gives 17, because it adds the two black videos of season 6 and uses the actual sounds of the season.
- **Season 12, parts of the black videos.** Among 33 sounds, 30 picks give 33 × (1 − (32 ÷ 33)<sup>30</sup>) = 20 different ones, and 21 picks give 16.
- **Color (1, 1, 1).** 28 picks give 28 × 27 ÷ 2 ÷ 33 = 11.5 pairs and 19 different sounds.
- **Color (0, 0, 2).** 18 picks give 4.6 pairs and 14 different sounds. All 18 are different in about 3 of 1,000 cases.
- **Missing videos of season 9.** The number of picks that gives 1,088 different videos of 5,000 is ln(1 − 1,088 ÷ 5,000) ÷ ln(1 − 1 ÷ 5,000) = 1,227, which is 139 more than are held. In 95% of cases chance moves this by at most 25. The test log gives [[test-log-letters#same-picture-different-letters|158, with a range of 131 to 185]], because it counts 65 nearly white videos as pure white[@10, 22].
- **Missing videos of season 11.** The number of picks needed for 35 different sounds of 37 has a standard deviation of about 20.

</details>
