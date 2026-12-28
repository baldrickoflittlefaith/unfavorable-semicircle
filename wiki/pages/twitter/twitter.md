---
title: The Twitter account
names: [tweets, list of tweets, unfavorablesemi]
tags: [one pixel per clip, found by the community, lost videos, accounts, voice says letters or numbers, speech]
summary: "Between March 2016 and February 2017 @unfavorablesemi posted more than 90,000 short videos in the style of the YouTube channels, most of them one pixel of a larger picture. About a third are saved. The account is very likely the creator's. A second account took the same name in November 2017, and its authorship is disputed."
date: 2016-03-08
until: 2017-02-13
also_posted: {Second account: "November 25 to December 31, 2017. [Authorship disputed](#was-the-second-account-genuine)"}
order: 1
sources: [Twitter, "https://web.archive.org/web/20230605172601/https://www.reddit.com/r/UnfavorableSemicircle/comments/4dr4ir/partial_twitter_dump/ | Reddit: the end of RIA and the unnamed clips of March 13, archived copy", "https://web.archive.org/web/20230606130817/https://www.reddit.com/r/UnfavorableSemicircle/comments/4ae3kh/strange_garbled_text_on_ufsc_g/ | Reddit: the decoded Google+ post that names the account, archived copy"]
evidence:
  - analysis/twitter-page/walk/figures.py | draws the two charts
  - analysis/twitter-page/walk/claims.tsv | the main statements, each with its support
  - analysis/twitter-pages/measure.txt | times and file facts of every series
  - analysis/twitter-pages/draw.txt | the likeness at each row length
---
The anonymous project Unfavorable Semicircle posted videos on YouTube from 2015. In March 2016, twelve days after YouTube had suspended its [[first-channel|first channel]], it began to post on Twitter as well, as @unfavorablesemi. A typical clip lasts three seconds and has one plain color and one sound:

::video el@648 | EL 648, a clip of March 2016, in which the voice says one character and the gray is one pixel of a picture

Most clips belong to a **series**, a run of clips with one name and rising numbers. In the order of these numbers, the colors of a series form a picture, a [[composites|composite]]:

::image analysis/blends/el-70-wide.png | Picture reconstructed from EL, the first series, with one square for each clip and 70 to a row. The clips that are lost are red

Two accounts have used the name, one after the other.

| Account | Posted (UTC) | Tweets | Authorship, with its [[how-this-project-works#degrees-of-certainty|certainty]] |
|---|---|---|---|
| First | March 8, 2016, to February 13, 2017 | About 94,800 | [Very likely the creator's](#authenticity-of-the-first-account) |
| Second | November 25 to December 31, 2017 | 6,030 | [Disputed](#was-the-second-account-genuine) |

## Series of the first account <span id="what-the-first-account-posted"></span><span id="the-series-in-order"></span><span id="first-account"></span>

The column "Numbers" counts the titles from 0 to the highest one known, some of which [were never seen online](#missing-numbers). Names in capitals are titles of videos or series.

| Series | Dates (UTC) | Numbers | Contents of the clips |
| --- | --- | --- | --- |
| [[el|EL]] | March 8 to 12, 2016 | 4,891 | Voice. Part of a gray picture, 70 wide |
| [[ria|RIA]] | March 12 and 13 | 625 | Voice. Part of a picture, very likely 25 × 25 |
| Unnamed | From March 13 | Unknown | Voice. Two titles are known, ♐909583 and ♐858944 |
| [[lee|LEE]] | First seen March 14, to March 24 | 16,384 | Voice. A picture of 128 × 128, partly without color |
| [[cab|CAB]] | March 26 and 27 | 1,024 | Sound: static that spells [[sequence|letters of "sequence"]]. Picture: nested black boxes, 32 × 32 |
| [[mul|MUL]] | March 27 to 29 | 4,096 | Sound: the same static. Picture: noise and three flat shapes, 64 × 64 |
| [[april-10|The April 10 series]] | April 10 | 932 clips | Voice. 930 of the first 949 pixels of NIL's picture |
| [[nil|NIL]] | April 10 to June 16 | 30,663 | Voice. The picture of YouTube's [[brill|BRILL]], 1,000 wide |
| [[depth|DEPTH]] | June 17 to July 14, November 14 to 23 | 30,001 | Pieces of a recording. The top of YouTube's [[harvest|HARVEST]], 700 × 172 |
| [[point|POINT]] | January 29 to February 13, 2017 | 5,819 | Voice. A 3D model |

Two clips belong to no series: [[574016]] and the lost ♐658427, both of June 16, 2016. What the pictures represent is unknown.

"Voice" means [[unknown-voice|the voice of the YouTube videos]], saying one letter or digit in each clip. The characters hold no message: [[posting-machine#random-numbers|a random number generator]] is proven to have selected them, and also the static of CAB and MUL and the pieces of DEPTH. Only the unnamed run of March 13 was not tested, because its numbers are unknown.

The clips were posted by a script, which uploaded one clip, waited and started the next, day and night. The usual distance between tweets was about 40 seconds up to NIL, 45.5 in DEPTH and 122 in POINT, as [[posting-machine|measured from the times of the tweets]].

## Saved and lost clips

::image analysis/twitter-page/walk/held.png | Number of clips held by this project, compared with the number posted. For EL, RIA and LEE every number is counted as posted, which is too many

This project holds 29,335 clips, of which DEPTH's 6,621 survive joined in one video, and about 62,000 to 64,000 are lost [@1]. The colors of nearly all lost clips of DEPTH and POINT, and the characters of nearly all of NIL, are known from the community's pictures and lists. The characters of all lost clips of EL, RIA, LEE, NIL and POINT [[posting-machine#random-numbers|can be calculated]], except at 154 numbers, 140 of EL and 14 of RIA, that belong to a sound file of unknown content. The [[clip-wall|wall of clips]] plays the held ones and shows the calculated characters of the others, and [[downloading#lists-and-download-program|a small program]] downloads them.

Few clips were saved at the time because Twitter showed only an account's latest 3,200 tweets, about a day and a half of posting. On July 24, 2016, a user whose account has since been deleted [pointed out that the advanced search went further back](https://www.reddit.com/r/UnfavorableSemicircle/comments/4uc6p8/).

<details class="data" markdown="1"><summary>The number of different clips, about 91,000 to 93,000, which is lower than that of the tweets because clips were repeated <span id="fold-how-many-different-clips-about-91-000-to-93-000-tweets-are-m"></span></summary>

- **Upper limit.** The numbers of all named series, less the 1,050 never seen online (in CAB, MUL, NIL, DEPTH and POINT), and the two single clips make 93,387. The two known clips of the unnamed run bring this to 93,389; the others of that run are not included.
- **Excess in this limit.** [A screenshot of March 19, 2016](#odd-tweets), shows "14.3K" tweets, and LEE 10800 as the latest clip. EL's 4,891 numbers, RIA's 625, the 10,801 of LEE from 0 to 10800 and two other tweets make 16,319. At least 1,920 of these were therefore not online.
- **Estimate from the tweets.** The account showed 89,039 tweets on December 8, 2016, and POINT added 5,804: 94,843. DEPTH repeated 360 clips, and LEE about 3,190, according to [[lee#numbering|reports of the time]]. About 91,300 remain.
- **End of RIA.** The series has 625 numbers. A list of tweets [quoted on Reddit](https://www.reddit.com/r/UnfavorableSemicircle/comments/4dr4ir/) ends with RIA 624, on March 13, 2016, at 08:00:05.

</details>

## From clips to a picture

In every series but DEPTH and POINT a clip keeps one color, which in the 19,463 held clips changes [[test-log-colours#do-other-short-clips-hold-several-colours-like-point|by less than 0.5]] from first frame to last, on the scale of 0 to 255. The picture is obtained in four steps:

1. **Color.** The middle value of one frame's 2,500 pixels is taken for red, green and blue. Stray dots do not affect it.
2. **Order.** The clips are sorted by number, or those of April 10 by time. A missing number keeps an empty place.
3. **Row length.** The number of clips to a row is not given anywhere. For every possible length, each clip is compared with the one directly above it.
4. **Check.** The right length should stand out and return at twice the length [@2]. A number of clips that fills whole rows, or a square, supports it independently.

::image analysis/twitter-page/walk/rows.png | Likeness of clips one row apart at each row length tried. In the upper chart, of EL, a peak stands out at 70. MUL, in the lower chart, is mostly noise and fails this test, because other peaks are nearly as high as that at 64. Its width rests on the count, since 4,096 is 64 × 64

RIA's 625 numbers, LEE's 16,384 and CAB's 1,024 are also exact squares. The best row lengths are their sides or, for CAB, multiples of it. EL's 4,891 fall nine short of 70 × 70. The widths of EL, LEE and CAB are proven, and so are those of NIL and DEPTH, whose pictures also appear on YouTube.

Three kinds of clip hold more than one color. A clip of [[depth|DEPTH]] shows four in turn, which are four neighboring pixels, and a clip of [[point|POINT]] has 44, each of which is [[3d-composites|a position in space]]. In [[574016]] each frame is a pixel of [[574016#the-picture|the first row of JALVINSACH]], a picture on YouTube.

::evidence analysis/twitter-pages/draw.txt | the likeness for every series

## Dots <span id="the-dots"></span>

Each clip of five series also has small dots, likely about ten, one pixel each, in other colors. Their places follow no pattern that returns in other clips, as mnat, [[investigation#mnat|a member of the community who works independently of this project]], [published](https://github.com/MaheshNat/unfavorable-semicircle) on December 25, 2026. This project repeated the test. No two clips of a series share four or more places, and pairs that share three are about as frequent as chance gives [@6]:

| Series | Clips tested | Pairs sharing three places | Expected by chance |
| --- | --- | --- | --- |
| [[el|EL]] | 400 | 7 | 8.2 |
| [[ria|RIA]] | 214, all | 1 | 4.3 |
| [[lee|LEE]] | 400 | 12 | 11.6 |
| [[cab|CAB]] | 400 | 25 | 22.8 |
| [[mul|MUL]] | 400 | 5 | 5.5 |

A place here is a block of 2 × 2 pixels, the unit in which the files store color. Counted by single pixels, one shared block can look like four shared places. The purpose of the dots is unknown. [[brill|BRILL]] has dots of the same kind, and the clips of [[april-10|April 10]] have none.


## Authenticity of the first account

The account very likely belonged to the creator. The alternative is an imitator, somebody else who had seen the public videos, and the table states for each piece of evidence whether an imitator would have produced it too.

| Evidence | Compatible with an imitator | Weight |
| --- | --- | --- |
| The Google+ post of March 14, 2016. The first YouTube channel had [[google-plus#link-to-the-first-channel|its own Google+ page]]. Enciphered text appeared there. Decoded, it was web page code [with the address of this account](https://www.reddit.com/r/UnfavorableSemicircle/comments/4ae3kh/) and of the [[second-channel|second YouTube channel]] | Only by taking over the page. No sign of that was found | Strong |
| The list of March 2019 [[google-plus#4-real-28-march-2019|on the same page]], headed "REAL", names the account | The same takeover would explain it, so it adds little to the first | Strong, not independent |
| DEPTH, which by July 2016 had posted 94% of [[depth#one-unpublished-source|the top 172 rows of HARVEST]], a picture first seen on the second YouTube channel in October | Only with the unpublished picture. Otherwise the second channel would have had to take an imitator's clips, fill their gaps and add 528 rows | Strong |
| The recording in DEPTH and 574016, which also lies [[brine#the-recording-under-the-hiss|under the hiss of BRINE]], a YouTube series of a month earlier | BRINE holds only 29 seconds of it, and DEPTH far more. An imitator would have needed the source | Moderate |
| The tweet "♐REDLOC", which came [at about the time](#odd-tweets) when [[redloc|the video]] appeared on YouTube | Yes, if it came after the video. The order is unknown | Weak |
| Voice, titles with ♐, one color a clip, the picture of BRILL | Yes, since all were public on YouTube | None |

::image analysis/diagrams-sound/depth-in-harvest.png | The picture of HARVEST, posted on YouTube in October 2016. The blue box marks the part that DEPTH had shown on Twitter

DEPTH and the recording cover 2016 only. For 2017 the list, which gives the account as valid "until 9/15/17", is the only evidence.

<span id="how-it-was-found"></span>The account was discovered through the Google+ page: greentomo noticed the enciphered text, rossreed88 found the cipher, and SuckItWhoville found the account from the decoded text. its_safer_indoors [announced it on March 14, 2016](https://www.reddit.com/r/UnfavorableSemicircle/comments/4af177/ufsc_is_back/), when it had more than 7,566 tweets.

<span id="deletion-and-return"></span>On September 15, 2017, the second YouTube channel, the channel [[stabilitory-newing|Stabilitory Newing]] and this account [[reset-strange-yd#how-the-accounts-went|were reportedly closed within minutes]], very likely by their owner, since a ban by one company would not reach the other's site.

## The second account <span id="second-account"></span>

Twitter let anybody take a deleted account's name after 30 days, and somebody did so on November 25, 2017, 71 days after the closure [@5]. By April 24, 2019, this account was gone too, as alexmagnus noticed.

| Series | Dates in 2017 (UTC) | Clips online | Held | Picture |
| --- | --- | --- | --- | --- |
| [[fmi|FMI]] | December 6 | 16 | 16 | 78 × 92, light and dark areas |
| [[ddr-done|DDR DONE]] | December 6 | 1 | 1 | None found |
| [[second|SECOND]] | December 9 to 13 | 5,812 | 5 copies | 2,999 wide, very detailed |
| [[strand|STRAND]] | December 23 and 24 | 198 | 2 copies | Pieces of two pictures, 599 and 2,999 wide |
| [[revi|REVI]] | December 28 | 1 | 1 | 32 × 32, colored bands |

In these videos each frame is one pixel, as in the long YouTube videos. The first and last tweets were [[tweets-2017|two coded texts]].

### Authenticity of the second account <span id="was-the-second-account-genuine"></span>

Whether the second account was the creator's is disputed. The evidence suggests that it was not, but does not settle the question.

| Evidence | Meaning | Weight |
| --- | --- | --- |
| The list of 2019 gives this name as `TW_@unfavorablesemiUNTL91517`, read as "until 9/15/17", the day of the closure | The creator's page excludes the second account, if the reading is right | Strong, against |
| Its stray dots [[third-channel#the-dots|differ]]: mostly none to five in a frame, nearly all light, where the accounts on the list have about ten of mixed shades | A new program would also explain it | Weak, against |
| FMI, SECOND, STRAND and REVI [[true-sizes|were made at 25 pictures a second]], and no picture from the accounts on the list is known to be | 25 is a common setting | [[third-channel#speed|Weak, against]] |
| Detailed pictures, one pixel for each frame | The method was public | None |
| Skipped numbers, and a clip every 39 seconds | Any simple script may skip. Twitter's limit of 2,400 tweets a day allows one every 36 seconds | None |
| DDR DONE has the [[handshake|handshake]], a loud buzz of one second that is also heard in [[zufcho|ZUFCHO]] and other videos on YouTube | It could be copied | None |

Forty-eight of its 6,030 tweets were saved with their data. All name the posting app as "foffy-cotton", as extra, a member of the community, noticed, with a placeholder link. The meaning of the name is unknown. The first account's apps [[posting-machine#three-posting-apps|had other names]].

## Missing numbers

Most series skip numbers. Either the clip never stayed online, or it was online and nobody saved it. The pause between posts cannot separate the two, because at a gap it is twice the usual, which both explanations predict.

The question can be decided by the account's own count of its tweets, which Twitter showed on each profile. It includes every clip that was online, even if nobody saved it. Five profile pages of the first account were saved [@3]. In the table, "Rise" is the increase since the page before, and "Known clips" are those saved or listed from that time, with repeats. "Difference" is the rise less the known clips, and thus the largest number of further clips that can have been online. "Missing numbers" are the numbers of that time for which no clip is known:

| Page saved (UTC) | Count | Rise | Known clips | Difference | Missing numbers |
| --- | --- | --- | --- | --- | --- |
| March 28, 2016 | 25,058 | – | – | – | – |
| April 11 | 30,207 | 5,149 | 5,146 | 3 | 107 |
| June 6 | 58,881 | 28,674 | 28,612 | 62 | 637[@7] |
| July 27 | 87,194 | 28,313 | 28,266 | 47 | 251 |
| December 8 | 89,039 | 1,845 | 1,844 | 1 | 3 |

If all missing clips had been online, the difference would equal the last column, but it is far smaller. At least 97%, 90% and 81% of the missing clips of the first three periods were therefore not online when the page was saved. Their posts had failed, or the clips had been deleted by then. The count cannot separate the two. Failure is the more likely: most gaps are single and scattered, and no deletion by the first account is known. The second account's series [[second#how-it-was-posted|SECOND]] shows how little time a deletion can have had: two missing numbers were already absent from counts saved within three minutes.

The first row of differences can be repeated with a short program [@4].

<details class="data" markdown="1"><summary>The program that repeats the first row: the files it needs, its text and what it prints</summary>

It needs only Python 3 and four files: the pages of [March 28](/wiki/file/sources/web-finds/twitter-wayback/20160328060001_unfavorablesemi.html) and [April 11](/wiki/file/sources/web-finds/twitter-wayback/20160411083711_unfavorablesemi.html), [the saved clips of MUL](/wiki/file/transcripts/twitter/mul-values.csv) and [the characters of NIL](/wiki/file/transcripts/nil.txt). On each of these pages, "Open the plain file" leads to the file to save.

::data analysis/twitter-page/walk/count_tweets.py | The program `count_tweets.py`

`python3 count_tweets.py` followed by the four file names in that order prints:

```
25058 tweets; newest MUL 1187, 28 March, 05:59:43
30207 tweets; newest NIL 1412, 11 April, 08:36:45
known clips: 2818 + 932 + 1396 = 5146
missing numbers: 107
the count rose by 5149
at most 3 of the 107 were online
```

</details>

## Time in a tweet's number <span id="exactly-when-each-account-was-made"></span>

The number in a tweet's address contains the time of posting. Divided by 4,194,304, without the remainder, and increased by 1,288,834,974,657, it gives the milliseconds since the start of 1970. For EL 0, number 707060725135646721, that is March 8, 2016, 04:29:48.082 UTC, still March 7 in the United States. Account numbers work in the same way:

| Account | Made (UTC) | Next event |
| --- | --- | --- |
| @unfavorablesemi, first | March 8, 2016, 03:32:32 | EL 0, 57 minutes later |
| @unfavorablesemi, second | November 25, 2017, 20:48:37 | Its first tweet, 2 minutes 16 seconds later |
| @unfavorablesem, a third account | March 27, 2019, 14:28:19 | Named in the list of real accounts very likely within 30 hours. Silent until [[june-2022|June 2022]] |

## Odd tweets

- **March 13, 2016, 18:45:48.** The tweet "626697", without the sign ♐, had the same video as ♐909583, 19 minutes later.
- **March 19, 2016.** The tweet "♐REDLOC" was a title without a video.
- **March 19, 2016, 02:59:47.** [A garbled text](https://twitter.com/unfavorablesemi/status/711024340754669568) was posted just after LEE, which had reached 10800, had [[lee#numbering|started again at 0]]. Its signs are moved three places along the computer's table of signs, as in the Google+ post. Decoded by [SuckItWhoville](https://www.reddit.com/r/UnfavorableSemicircle/comments/4b1ijr/) and [Tomas F](https://www.reddit.com/r/UnfavorableSemicircle/comments/4d3e29/) (tomasfra on Reddit), it is code from a YouTube page.

::image REDLOC_announcement.png | The REDLOC tweet above LEE 10800, with the count 14.3K, in a screenshot by SuckItWhoville
::image 2016-03-19_garbled_tweet.png | The garbled tweet above LEE 0, in a screenshot by SuckItWhoville. The newest tweet stands on top

## Pages on the Twitter accounts <span id="every-page-in-this-section"></span>

::list twitter
