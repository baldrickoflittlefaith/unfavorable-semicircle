---
title: LEE
family: One letter per clip
tags: [one pixel per clip, speech, voice says letters or numbers, chosen at random, lost videos, short clips]
summary: "The third Twitter series: numbers 0 to 16383, which fill a picture of 128 × 128. Its color has been removed in tall rectangles. Some numbers were posted more than once."
date: 2016-03-14
until: 2016-03-24
count: "16,384 numbers"
held: "7,653"
group: twitter
state: partly solved
shows: "128 × 128, with its color removed in tall rectangles"
channel: "[[twitter|Twitter]]"
length: 3 seconds each
sources: [LEE, "https://web.archive.org/web/20240617201050/https://www.reddit.com/r/UnfavorableSemicircle/comments/4af177/ufsc_is_back/ | Reddit: LEE on March 14, 2016, archived copy", "https://web.archive.org/web/20230605130613/https://www.reddit.com/r/UnfavorableSemicircle/comments/4bazlv/keep_an_eye_on_the_twitter_account_its_been_20/ | Reddit: the stops at LEE 2400 and 16383, archived copy", "https://web.archive.org/web/20230606041331/https://www.reddit.com/r/UnfavorableSemicircle/comments/4bcpvc/strange_jump_to_lee_11123_after_the_upload_gap/ | Reddit: the jump to LEE 11123, and the numbers posted again, archived copy", "https://web.archive.org/web/20230605091445/https://www.reddit.com/r/UnfavorableSemicircle/comments/4b1ijr/as_of_an_hour_ago_the_uploads_stopped_10_minutes/ | Reddit: the new start at LEE 0 on March 19, archived copy"]
evidence:
  - transcripts/generated/lee.txt | all 16,384 characters, calculated
  - analysis/generator-page/make.txt | the calculated characters against the measured ones
  - analysis/twitter-pages/measure.txt | clips held, row lengths, match scores
  - analysis/twitter-pages/counter.txt | how many LEE tweets the account's own count allows
  - analysis/audit/dates.txt | the last dots in each picture
---
LEE continues the style of [[el]] and [[ria]]: one color, and one letter or digit spoken by the [[unknown-voice|unknown voice]]. It was [first seen](#numbering) on March 14, 2016, and ended on March 24.

::video lee@1946 | LEE 1946 opens the longest stretch without a gap, up to 2999

## The picture

::image analysis/blends/lee-128-wide.png | The 7,653 clips held, 128 to a row. Red marks places that are not held
::image Lee_combined.png | The fuller picture by the community, which adds 1,862 places, 979 of them also in an older [[composites|composite]] by Tomas F (tomasfra)

The size is 128 × 128. Clips 128 apart have a [[words#term-match-correlation-or-likeness|likeness]] of 0.35, and clips 256 apart, which is two rows, 0.35 as well. At 127 and 129 it is about 0.25 [@twitter-2]. The numbers 0 to 16383 fill 128 rows of 128 exactly. The [[twitter#from-clips-to-a-picture|method]] is the same for all series.

Color was removed in rectangles. Parts of the picture are in full color and parts are pure gray, divided by the straight edges of tall rectangles. When all of it is turned gray, most of those edges vanish. It is therefore likely one picture that had its color removed in patches. The reason is unknown. The rectangles are judged by eye: two tests of their outlines gave no verdict. [[test-log-pictures#what-outlines-do-lees-gray-areas-form|The first]] also accepted 3 of 10 made masks of ellipses, and [[test-log-pictures#are-lees-gray-areas-made-of-rectangles-or-of-ellipses|the second]] recognized 17 of 20 where 18 were required. Neither was applied to LEE itself.

::image analysis/blends/lee-grey-areas.png | Left: the saved clips. Middle: pink marks color, gray marks its absence. Right: everything turned gray

::evidence analysis/blends/10_lee_desaturate.py | tests ways the color could have been removed

::cloud clips/lee | The gray half makes a line through the middle. The colored half runs along the edges of the cube

Each clip also has about ten dots, one pixel each, in other colors. [[twitter#the-dots|Their places follow no pattern]], and their purpose is unknown.

## Numbering

LEE did not run straight through its numbers. The dates come from Reddit posts of the time and from tweet numbers:

| Time (UTC) | Event | Source |
| --- | --- | --- |
| March 14, 2016, 20:49 | Titles read "♐LEE" and a number. The account has more than 7,566 tweets | [its_safer_indoors](https://www.reddit.com/r/UnfavorableSemicircle/comments/4af177/ufsc_is_back/) |
| March 16 | Numbers have passed 6257, which is reported missing | [TheTigglion](https://www.reddit.com/r/UnfavorableSemicircle/comments/4apqs2/) |
| March 19, before 03:00 | Uploads stop for about an hour. The last clip before the stop was LEE 10800, by a screenshot | [SuckItWhoville](https://www.reddit.com/r/UnfavorableSemicircle/comments/4b1ijr/) |
| March 19, about 02:59 | A new start at LEE 0. A garbled tweet followed within a minute | SuckItWhoville |
| March 19, 05:22 | LEE 217, the oldest tweet in the community's database and the lowest number held here | [Database](https://www.reddit.com/r/UnfavorableSemicircle/comments/4bgra9/) |
| March 21, about 04:35 | LEE 2400, then a pause of about 10 hours. The same stop at 2400 had happened the night before, and numbers 1612 to 2400 were posted again in between | [Fiddlerblue](https://www.reddit.com/r/UnfavorableSemicircle/comments/4bazlv/), [ShadowMorphyn](https://www.reddit.com/r/UnfavorableSemicircle/comments/4bcpvc/) |
| March 21, 14:48:56 | [LEE 11123](https://twitter.com/unfavorablesemi/status/711927578450202624) | The tweet's number; noticed by [aceoyame](https://www.reddit.com/r/UnfavorableSemicircle/comments/4bcpvc/) |
| March 24 | LEE 16383, the last | Two people, below |

The first run fits the account's usual pace. At 40 seconds a clip, 10,801 clips take five days, which leads back from about 01:30 on March 19 to about the same time on March 14. An [[twitter#first-account|unnamed run of clips]], begun at 19:04 on March 13, came between RIA and LEE. The order of the events between March 19 and 21 rests on comments and is not certain.

The account's own count agrees that numbers were repeated. On March 28, 2016, it stood at 25,058 [@1]. Without the other series, whose sizes are known, at least 17,371 tweets are left for LEE, about a thousand more than it has numbers. [[twitter#missing-numbers|The count]] cannot show which ones were repeated. The clips held have each number once.

aceoyame, who noticed the jump, [wrote in the same thread](https://www.reddit.com/r/UnfavorableSemicircle/comments/4bcpvc/strange_jump_to_lee_11123_after_the_upload_gap/) that the clips from 11123 onward had brighter and more colorful backgrounds. In the picture above, the bands of color below the large gap begin near there.

### The last clip <span id="where-did-it-end"></span>

The community wiki gives LEE 16323 as the last, and the clips held stop there. The fuller picture above has two more dots, at 16,327 and 16,352. Two people named the last clip while the account was being watched: Fiddlerblue wrote "Last video uploaded is ♐LEE 16383", and Cyrus_Kriticos [wrote on March 24](https://www.reddit.com/r/UnfavorableSemicircle/comments/4bsrhm/) "The last video uploaded was LEE16383". That number also completes the square. The series therefore ran to 16383, and the 60 numbers after 16,323 are nearly all lost.

## The letters

The characters are proven to be numbers of a random number generator, so they hold no message. [[posting-machine#random-numbers|`Random`, the generator of Microsoft's .NET]], was started once, with the number 260636531, and selected each clip's sound from 36 files. Its output matches all 7,653 characters that are held [@posting-machine-6]. If the output is shifted by one place, only 220 match. The other 8,731 characters were calculated with the generator.

The list runs through the whole series. The clips held come from after the new start at 0 on March 19, and from both sides of the jump to 11123, and all agree with it at the place of their number. The list was therefore fixed before the numbers were posted out of order.

Each of the 7,653 clips matches one of the voice's 36 known sounds with a likeness of 0.995 or more, and no other place of the recording exceeds 0.881 [@2]. Before the generator was found, their counts and repeats had shown no sign of a text ([[letters]]).

::evidence transcripts/generated/lee.txt | all 16,384 characters, calculated
::evidence transcripts/twitter/lee.csv | each clip's number, character and match score, by the earlier program, which measures in another way

## Claims of decoded clips

Two Reddit threads claimed to have found [encrypted text in LEE 16380](https://www.reddit.com/r/UnfavorableSemicircle/comments/4buoyx/found_some_encrypted_text_in_lee_16380/) and to have [decrypted LEE 16383](https://www.reddit.com/r/UnfavorableSemicircle/comments/4bu2na/i_decrypted_lee_16383_and_this_is_the_code/). Both are considered trolling. A third thread called the decoding [likely a hoax](https://www.reddit.com/r/UnfavorableSemicircle/comments/4bx1z7/the_successful_decoding_was_probably_a_hoax/), and a moderator there says the posts were removed. Neither clip is held. The [generator](#the-letters) gives one character for each, B and 0.

## Links

- Some of the clips are [archived here](https://mega.nz/#!5mxEmYjC!0WxgvJI89QMw9CZl8vnPVh42CwNpIDr2J_We4gS9RG8).
- Reddit at the time: [tweet sources, which show the posting was automated](https://www.reddit.com/r/UnfavorableSemicircle/comments/4ql0qk/tweet_sources_proves_automation_used/).
