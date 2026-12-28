---
title: How the Twitter clips were posted
names: [bot, is it a bot, how were the videos posted, how the machine posted]
tags: [chosen at random, found by this project, dates]
order: 7
summary: "The times stored in old tweet numbers show one script that posted one clip at a time, in strict order, and passed over failed posts. In eight Twitter series a random number generator of .NET, started once from the computer's clock, selected the sound of every clip. Their order holds no message, and the characters of lost clips can be calculated."
finds: [random number generator, .net, seed, starting number]
sources: [Twitter, NIL, DEPTH]
evidence:
  - analysis/posting-page/v2/claims.tsv | each statement of this page and how it was checked, December 25, 2026
  - analysis/fresh-reader/posting_by_hand.py | times, pauses, generator and starting numbers, repeated from the words of this page
  - analysis/fresh-reader/posting_by_hand.txt | its results
  - analysis/fresh-reader/posting_waits.py | the waits of the script, and the time that a missing number took
  - analysis/fresh-reader/posting_waits.txt | its results
  - analysis/posting-page/v2/waits.py | draws the waits
  - analysis/generator-page/make.py | calculates the characters of five series, tests DEPTH's list on clips that are not held, and works out the clock
  - analysis/generator-page/make.txt | its results
  - analysis/generator-page/draw.py | draws the example on this page
  - analysis/nil-seed/label_check.txt | all eight series against the generator
  - analysis/mnat-round3/ticks.txt | the starting numbers as steps of the Windows clock
  - analysis/tweets/timing.py | reads the times out of the tweet numbers
  - analysis/tweets/timing.txt | its results
  - analysis/tweets/gaps.py | what happens at missing numbers
  - analysis/tweets/gaps.txt | its results
  - analysis/tweets/youtube_gaps.py | the same test on BRILL
  - analysis/posting-page/v2/pauses.py | draws the pauses, and counts them again
  - analysis/twitter-pages/counter.txt | the account's own count of its tweets
  - analysis/history-pages/tweet_times.py | works out the example on this page
  - analysis/history-pages/tweet_times.txt | its result
---
The numbered clips of 2015 to 2017 were posted by a script, a program that repeats the same steps without a person. This page describes what the script did on the [[twitter|Twitter account]], and [how the sound of each clip was selected](#random-numbers). A series is a run of clips with one name and running numbers, such as [[nil|NIL]] 0 to NIL 30662. In most series each clip shows one plain color for two to five seconds, while a voice says one letter or digit.

The times come from the numbers that Twitter gives to its tweets. The Internet Archive kept those of 13,805 clips of [[depth|DEPTH]], from June 17 to July 1, 2016, and of the first 6,322 clips of NIL, from April 10 to 15, 2016.

## Summary of results

| Statement | Main evidence | Certainty |
| --- | --- | --- |
| [One script posted the clips one at a time](#what-the-clock-shows), in the order of their numbers | No upload began before the last post had finished, in 20,127 tweets | Very likely |
| [It waited a fixed number of whole seconds](#what-the-clock-shows) between two clips | The wait stays the same to a fraction of a second for thousands of clips | Fixed: proven. Whole seconds: likely |
| [The script also spent time on the missing numbers](#why-videos-are-missing) | At 210 of 212 places with one missing number the pause is doubled | Proven for DEPTH, and for 96 of 102 numbers of NIL |
| [Most missing clips are failed posts](#why-videos-are-missing) | The doubled pauses, and the account's own count of its tweets | Very likely. Deletion soon after posting is not excluded |
| [A random number generator of .NET selected the sounds](#random-numbers) of eight series | 56,682 of 56,683 entries in the lists of sounds agree with the calculation. [Two saved clips](#open-points) do not, RIA 0 and NIL 1 | Proven |
| [The generator was started from the computer's clock](#starting-numbers) | All eight starting numbers are steps of the Windows clock | Proven |
| [NIL's list was drawn before April 8, 2016, 18:28 UTC](#nil-list) | The running time of the computer | Likely. Before April 10, 04:18: proven |
| Why posts failed, and how the sounds on YouTube were selected | | Unknown |

The words of certainty are [[how-this-project-works#degrees-of-certainty|defined here]].

## Times in the tweet numbers <span id="a-clock-inside-every-tweet"></span>

Twitter gives each tweet a number that contains the moment of posting, to a thousandth of a second. The attached video has a number of its own, issued when its upload began. Either is read in two steps:

1. The number is divided by 4,194,304 (2 to the power 22), and the remainder is dropped.
2. 1,288,834,974,657 is added. The result is the time in milliseconds since the start of 1970, UTC.

The tweet of NIL 215 serves as an example. It has the number 719246207382634497. Divided, this is 171,481,658,788; the sum is 1,460,316,633,445, or April 10, 2016, 19:30:33.445. The clips around it are:

| NIL | Upload began | Posted | Seconds since the last post |
| --- | --- | --- | --- |
| 215 | 19:30:32.121 | 19:30:33.445 | |
| 216 | 19:31:11.414 | 19:31:12.655 | 39.2 |
| 217 | 19:31:50.474 | 19:31:51.703 | 39.0 |
| 218, no tweet | – | – | |
| 219 | 19:33:08.128 | 19:33:10.893 | **79.2** |
| 220 | 19:33:49.168 | 19:33:50.818 | 39.9 |
| 221 | 19:34:28.989 | 19:34:30.620 | 39.8 |

At the missing number 218 the pause is twice as long as usual. The script therefore reached that clip and spent its normal time on it, although no tweet appeared.

<details class="data" markdown="1"><summary>The two saved lists, and how to read them</summary>

- **DEPTH.** The file `depth.json`, for which [Check this page](#check-this-page) links the copy at the Internet Archive, holds one entry for each tweet. The number of the tweet is `id_str`, that of the video is `id_str` under `media`, the number of the clip stands in `text`, and the length of the clip is `duration_millis`.
- **NIL.** The file `nil.html` in `analysis/tweets/` is a page by tomasfra, saved by the Wayback Machine. Each row of its table has the address of the video, which contains the video's number, the number of the clip, its character, and the address of the tweet, which ends with the tweet's number.
- **Repetition.** [A program](/wiki/file/analysis/fresh-reader/posting_by_hand.py) written from this page alone gives the same times, pauses and generator results ([output](/wiki/file/analysis/fresh-reader/posting_by_hand.txt)).

</details>

## Intervals, order and rate <span id="what-the-clock-shows"></span><span id="what-the-times-show"></span>

- **Order.** In both lists the numbers only rise, and none is posted late or twice.
- **One at a time.** In 20,127 tweets, no upload began before the last post had finished[@1]. An upload and its post took 1.4 seconds in DEPTH and 1.6 in NIL, as the middle value.
- **Rate.** The middle distance between two posts is 45.5 seconds in DEPTH and 39.8 in NIL, which is about 1,900 and 2,170 clips in a day without a stop.
- **Day and night.** Posts fall into all 24 hours of the day. Longer stops are few: 23 of over 250 seconds, of which the longest lasted 4.4 days.

The script waited for a fixed time after each post. The wait from the end of one post to the beginning of the next upload was the same for hundreds or thousands of clips, and then changed at once to another value[@2]:

::image analysis/posting-page/v2/waits.png | Waits before each clip of DEPTH (top) and NIL (bottom), by the number of the clip. The labels give the middle value of each stretch in seconds. Stops of over 125 seconds and missing numbers are left out

<details class="data" markdown="1"><summary>The eleven stretches: first number, wait, and the stop before it</summary>

| Series | First number | Wait in seconds | Stop just before |
| --- | --- | --- | --- |
| DEPTH | 0 | 108.7 | Beginning of the series |
| DEPTH | 2383 | 43.7 | 4.7 minutes |
| DEPTH | 8746 | 50.5 | 2 hours 45 minutes |
| DEPTH | 9700 | 108.6 | 1 hour 39 minutes |
| DEPTH | 9914 | 60.6 | None |
| DEPTH | 11209 | 43.8 | 13 hours 5 minutes |
| NIL | 0 | 37.7 | Beginning of the list |
| NIL | 2541 | 60.7 | 19 minutes |
| NIL | 3035 | 40.7 | 4 hours 24 minutes |
| NIL | 5264 | 0.6 | 9 hours 48 minutes |
| NIL | 5301 | 37.7 | None |

In nine of the eleven stretches the middle nine tenths of the waits differ by 0.7 seconds at most. The exceptions are the stretch from DEPTH 9700, whose last waits, from 9895 to 9913, rose to about 110 seconds, and the 37 waits from NIL 5264, which spread over 10.5 seconds. A few dozen single waits are about three seconds longer, which is unexplained. With these runs and the last waits before DEPTH 9914 counted separately, the program in the box finds 18 stretches.

</details>

Seven of the nine changes follow directly after a stop. The script was therefore likely stopped and started again with another setting. In every stretch the wait lies 0.5 to 0.8 seconds above a whole number, and from NIL 5264 to 5300 only about 0.6 seconds are left. The setting was therefore likely a whole number of seconds, 37, 40, 43, 50, 60 or 108, and in one stretch zero, while the script itself needed about 0.6 seconds. Both points were noticed in the finished measurements and were not predicted.

## Missing numbers <span id="why-videos-are-missing"></span>

NIL skips 102 numbers in the saved stretch and DEPTH 171. For each place, the pause was divided by the middle value of the 31 pauses around it[@3]:

::image analysis/posting-page/v2/pauses.png | Pauses at skipped numbers. The upper drawing shows one skipped number, NIL 218, and the lower one every pause in relation to its usual length

| Series | Places with one number missing | Pause twice the usual (1.9 to 2.2) | Pause longer still | Pause doubled without a missing number |
| --- | --- | --- | --- | --- |
| DEPTH | 117 | 117 | 0 | 0 |
| NIL | 95 | 93 | 2 | 0 |

The other missing numbers of DEPTH stand in groups of 2 to 36, and there the pause grows in step: at 36 missing numbers it is 37.7 times the usual, where 37 is expected. All 171 therefore had their turn. In NIL this holds for 96 of 102. The remaining six, 3033 and 5259 to 5263, stand at long stops, where nothing can be measured. The script never went back to a missing number.

The turn of a missing number took as long as a post ([[test-log-files#how-long-did-the-script-wait-between-two-clips|log entry]]). Without two waits, the middle value of what is left is 1.61 seconds in DEPTH and 1.48 in NIL. If a clip that was posted is left out by calculation, the same measure gives 1.47 and 1.62. At none of the 211 single places measured (all but NIL 3033, beside a stop) was it less than 0.6 seconds. A clip whose file was absent or could not be opened would have taken almost no time. The script therefore likely sent these clips as usual, and the failure came during or after the transfer.

Four explanations can be compared:

| Explanation | Doubled pause | Time of a post | Account's count | Verdict |
| --- | --- | --- | --- | --- |
| Numbers left out on purpose | No, they take no time | No | Fits | Excluded for the numbers that had a turn |
| Clips online, saved by nobody | Fits | Fits | [[twitter#missing-numbers|Contradicts it for most gaps]]: the missing clips were not online when the profile was saved | Excluded for most |
| Clips posted and deleted later | Fits | Fits | Fits | Not excluded. No report of single deleted tweets was found |
| Failed posts | Fits | Fits | Fits | Most likely |

A deletion must be old: the transcript of NIL that tomasfra had online by June 26, 2016, has blanks at the same 102 numbers. If the posts failed, no archive can hold them. The cause of the failures is unknown. piecat [had guessed on March 24, 2016](https://www.reddit.com/r/UnfavorableSemicircle/comments/4bsrhm/), that "the script might not check to see if the upload is successful."

[[brill|BRILL]], on YouTube, gives a less certain picture. Its gaps are likely failed uploads too, but a long pause alone proves nothing there[@4].

<details class="data" markdown="1"><summary>How the posting times of BRILL were measured <span id="fold-the-times-of-brill-pauses-late-videos-and-the-length-of-the"></span></summary>

The usual pause is 21 seconds, whereas at 108 single gaps the middle value is 33, or 1.48 times the pause nearby. Unlike on Twitter, some videos came late: 114 of 29,158 stand five or more places behind their number, and BRILL 9540 stands 84. A second attempt and a delay at YouTube would look alike. However, 1,413 pauses are longer than 2.2 times the usual, and only 19 of them are at a missing number. This limits the use of pauses for [[missing-videos|finding missing videos]] in series without running numbers.

[[brill#pause|The pause before a BRILL video]] also grows with the length of the character spoken in it, from 16.8 to 22.6 seconds. The program therefore likely made or sent each file during the pause.

</details>

## Random selection of the sounds <span id="random-numbers"></span><span id="dotnet"></span>

In eight Twitter series a random number generator is proven to have selected the sounds. The calculation agrees with 56,682 of 56,683 entries in the lists of their sounds. [Two saved clips](#open-points) are exceptions: RIA 0, and NIL 1, whose entry in the transcript of 2016 agrees. The generator is [`Random` in .NET](https://learn.microsoft.com/en-us/dotnet/api/system.random?view=netframework-4.8), Microsoft's platform for Windows programs. In NIL, [[point|POINT]], [[lee|LEE]], [[el|EL]] and [[ria|RIA]] the sound is a spoken letter or digit, in [[cab|CAB]] and [[mul|MUL]] a burst pattern of static, and in DEPTH a piece of a recording. The same generator, started anew for each clip instead of once for the series, gave [[april-10#the-numbers|the titles of April 10, 2016]].

### The rule

A random number generator of this kind is a calculation whose results look irregular. It begins with one whole number, the **starting number** or seed. The same starting number always gives the same row of results, so the row can be calculated again years later.

.NET's `Random` keeps 55 numbers between 0 and 1, which it works out from the starting number. Each further number is the one 55 places back minus the one 34 places back, and 1 is added if the result is below 0. To select one of 36 sound files, numbered 0 to 35, a program multiplies the number by 36 and drops the fraction.

::image analysis/generator-page/nil-rule.png | The first 60 characters of NIL, counted from 0, with places 0 and 21, which give place 55. The files are numbered 0 to 9, then A to Z, so A is file 10

<details class="data" markdown="1"><summary>How the first 55 numbers follow from the starting number</summary>

The calculation uses whole numbers. M is 2,147,483,647, and a result below 0 is raised by M.

1. Place 55 receives 161,803,398 minus the starting number. This one result may stay below 0. The number after it is 1.
2. For *i* = 1 to 54, place 21 × *i* (less 55 as often as possible) receives the current number, and the next number is the one before the current number minus the current one.
3. Four times over, for *i* = 1 to 55, the number at place 1 + (*i* + 30, less 55 as often as possible) is subtracted from that at place *i*.
4. The row then continues with the rule above: place 1 minus place 22 gives the first result, place 2 minus place 23 the second. Each is divided by M.

As in .NET, the numbers have 32 bits: a result under −2,147,483,648 or over 2,147,483,647 runs over to the other end, before M is added. Without this step only 897 of LEE's 7,653 clips agree. The starting number 1 must give 534011718, 237820880 and 1002897798 as its first three results before division.

</details>

### Test without the starting number

A clip shows only the number of its file, not the fraction that was dropped. The rule therefore predicts that the file number is the difference of the two earlier ones, or one less, with 36 added if it is below 0. In the example, places 0 and 21 have files 3 and, for the S, 28. The difference is −25, which becomes 11, and the file is number 10, one less. Characters in an unrelated order obey this in 2 of 36 cases, or 5.6%. In NIL all three characters are known at 28,744 places, and the rule holds at all 28,744[@5].

### Starting numbers

A starting number is one of 2,147,483,648. All of them were tried on the first 14 characters of NIL, and one fitted, 205360484. A chance fit would be expected in fewer than one of a trillion such searches. The row that begins there was then compared with every known entry[@6]:

| Series | Starting number | As hours | Files | Entries that agree |
| --- | --- | --- | --- | --- |
| EL | 292334500 | 81.2 | 37 | 1,394 of 1,394 |
| RIA | 194592234 | 54.1 | 37 | 213 of 214 |
| LEE | 260636531 | 72.4 | 36 | 7,653 of 7,653 |
| CAB | 223081250 | 62.0 | 19 | 1,009 of 1,009 |
| MUL | 306479546 | 85.1 | 19 | 3,979 of 3,979 |
| NIL | 205360484 | 57.0 | 36 | 30,009 of 30,009 |
| DEPTH | 27353390 | 7.6 | 101 | 6,621 of 6,621 |
| POINT | 74861000 | 20.8 | 36 | 5,804 of 5,804 |

For NIL and POINT the entries are those of tomasfra's transcripts, saved in 2016 (NIL) and 2017 (POINT), and for the other series each is a saved clip. In CAB, MUL and DEPTH the sounds have no names, and "agree" means that each file number always goes with one and the same recording. As a control, the row was moved by one place. NIL then agrees at 814 of 30,009 entries, about the 1 in 36 that chance gives, and MUL at 343 of 3,979. Four separately written programs agree ([[test-log-letters#did-a-random-number-generator-pick-the-characters-of-nil-point-lee-el-and-ria|test log]]).

The starting numbers are times. If a program gives no starting number, .NET takes the milliseconds since the computer was switched on. Windows advances this count in steps of 15.625 milliseconds. All eight starting numbers are whole steps, rounded down, whereas an arbitrary number is one in 6.4% of cases. The third column gives the same count in hours: the computer had been running for 57.0 hours when NIL's row was begun.

### Consequences

- **No message in the order.** One number fixes the whole order of a series. The characters of the five spoken series, and the order of the sounds in the other three, therefore carry no text.
- **The lost characters are known.** The generator gives a sound file for every number, including those that nobody saved. Only at 140 numbers of EL and 15 of RIA is it a file whose content is unknown, marked "?". [Complete transcripts](/wiki/file/transcripts/generated/README.txt) are kept apart from the measured ones: [NIL](/wiki/file/transcripts/generated/nil.txt), [POINT](/wiki/file/transcripts/generated/point.txt), [LEE](/wiki/file/transcripts/generated/lee.txt), [EL](/wiki/file/transcripts/generated/el.txt) and [RIA](/wiki/file/transcripts/generated/ria.txt).
- **A prediction for lost clips holds.** <span id="still-a-puzzle"></span><span id="clips-of-two-lengths"></span>The saved DEPTH tweets give the length of 13,805 clips: 13,681 last 2,301 milliseconds and 124 last 2,000. DEPTH's row was found from clips up to number 6709, where the 58 short ones are silent and play file 11 of the 101. For 7,184 later clips only the tweets are saved. The row gives file 11 at 66 of them, and exactly these 66 are short[@7]. Why a silent file was among them is unknown.
- **Each list was fixed by number, not by posting.** A failed post used up its place in the row like any other. LEE was [[lee#numbering|restarted at 0 and later jumped to 11123]], and all its held clips still stand in one row.
- **The order of the files can be recovered.** The files of CAB and MUL [[sequence#order|spell "sequence" twice]], and those of DEPTH [[depth#order-of-the-sounds|give the order of its 100 pieces]].

### Date of NIL's list <span id="nil-list"></span>

NIL's list is proven to have existed before 04:18 UTC on April 10, 2016. The clips posted from that moment under random titles [[april-10#order|already have its characters]], 13 hours before NIL 0.

It was likely drawn before 18:28 UTC on April 8. The titles of April 10 show the count of the computer that posted them: 33.8 hours at 04:18:07, so the count was zero at 18:28 on April 8[@8]. It would have reached NIL's 57.0 hours only at 03:30 on April 11, ten hours after NIL 0. If one computer did both, the list comes from an earlier count, before a restart. [[test-log-letters#when-was-nils-list-of-characters-drawn|The calculation]] is in the test log.

<details class="data" markdown="1"><summary>Which other explanations were considered <span id="fold-alternative-explanations-and-a-second-pair-of-dates"></span><span id="fold-the-rival-explanations-and-a-second-pair-of-dates"></span></summary>

Two alternative explanations remain, namely that the list was drawn on a second computer or that its starting number was set in another way. The second is the less likely, because all eight starting numbers are steps of the clock.

The starting numbers of CAB and MUL are 23.2 hours apart, and their first clips 23.6 hours. This fits two lists drawn on one computer without a restart between them, but was noticed afterward.

</details>

### Credits <span id="earlier-suggestions-and-publications"></span>

Fiddlerblue [suggested on February 26, 2016](https://www.reddit.com/r/UnfavorableSemicircle/comments/47rsc9/), for BRILL, a program that would "apply audio file at random from folder X"[@9]. mnat, [[investigation#mnat|a member of the community who works independently of this project]], [published on December 25, 2026](https://github.com/MaheshNat/unfavorable-semicircle), that a generator started from the clock gave the titles of April 10[@10]. This project identified the generator and applied the idea to the eight series.

## Three posting apps

Every tweet records the app that sent it. Whoever registers an app chooses its name. The account used at least three, one after another:

| App name | Used for |
|---|---|
| erased12066105 | EL, including the first known tweet |
| unfavorable semicircle | LEE up to NIL 30661 |
| SU Cluster | From NIL 30662, and all 13,805 saved DEPTH tweets |

its_safer_indoors [found the second and third](https://www.reddit.com/r/UnfavorableSemicircle/comments/4ql0qk/) on June 30, 2016, with the exact switch at NIL 30661, and concluded that a script was posting[@11]. The switch came after a long gap in NIL. Both apps link only to Google's home page. The same post reports an exception: [[zufcho|ZUFCHO]] was sent from Twitter's website. Its tweet is not held here.

<details class="data" markdown="1"><summary>The two unusual names</summary>

- **"erased12066105"** is likely the label that Twitter puts on an app that has since been deleted, followed by the app's number. The tweets of an unrelated person from 2010 say "erased42750" in the same place. The first app was therefore likely deleted and replaced.
- **"SU Cluster"** is unexplained. On the Discord, SU was read as "semicircle unfavorable", the initials reversed. The owner of the second channel had typed the words in this order [[test-log-files#which-tags-did-the-videos-have|as its keywords]] in March 2016, which supports the reading. A cluster suggests many machines, but the times show a single queue.

</details>

## Open questions <span id="open-points"></span>

- **The cause of the failed posts** is unknown. The saved tweets show only that a failed turn took as long as a successful one.
- **BRILL and the original series on YouTube** have no known method of selection. [[test-log-letters#did-one-running-generator-pick-brills-letters-or-the-original-series|The simple forms of the same rule]] do not fit them.
- **The extra file of EL and RIA** has not been identified. The generator shows a 37th file between P and Q. No clip of EL that is held plays it, where about 38 are expected. It is likely the recording of the whole alphabet, which is [[letters#the-37th-sound|the 37th sound of the first channel]].
- **Two saved clips** differ. RIA 0 says Q where the generator gives the extra file. NIL 1 says F, where the generator, the transcript of 2016 and the clip of April 10 for the same place have 5. Neither is explained.

[[how-it-was-made|How the videos were made]] covers the steps before posting.

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **Turns of the missing numbers, December 25, 2026.** The page said that the script had a turn for every missing number. For six numbers of NIL, at long stops, this cannot be measured.
- **Waits, December 25, 2026.** The page gave about 38 seconds for NIL, and about 44 or 109 for DEPTH. There were eleven stretches with seven different waits, from 0.6 to 108.7 seconds.

</details>
