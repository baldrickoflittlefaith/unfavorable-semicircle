---
title: The Google+ posts
names: ["google+"]
tags: [found by the community, accounts, creator's words, who made it]
order: 1
date: 2016-03-14
until: 2019-03-28
summary: "Four posts of 2016 and 2019 on the first channel's own Google+ page, three of them in some kind of code. They led to the second channel and the Twitter account, announced the return of September 2016, and listed the creator's accounts. This page gives each post, how it is read, and what it shows about each account."
sources: [Google_Plus, "https://web.archive.org/web/20230606130817/https://www.reddit.com/r/UnfavorableSemicircle/comments/4ae3kh/strange_garbled_text_on_ufsc_g/ | Reddit: the first post as decoded in March 2016, archived copy"]
finds: [google plus, g+, retsplit, staticindef, homesickdelock, list of real accounts]
evidence:
  - analysis/google-plus-page/decode_posts.py | prints each post beside its decoded form
  - analysis/google-plus-page/decode_posts.txt | what it prints
  - analysis/google-plus-page/CHECKS.txt | the rules for the searches, set beforehand
  - analysis/google-plus-page/webcode.txt | the first post compared with saved web pages, and the time in it
  - analysis/google-plus-page/strings.txt | the words, the numbers and the order of the list
  - analysis/google-plus-page/claims.tsv | every statement on this page, with its source and the check
  - analysis/mnat-repo/pictures/garble.txt | the replaced signs of the first post and of the tweet
  - sources/web-finds/youtube-wayback/20160219184452_www.youtube.com_channel_UClZgZSNNQkhncRVj6lmNpWw.html | the first channel's page, saved on February 19, 2016, with the link to the Google+ page
  - sources/web-finds/google-plus-wayback/20160518030105_plus.google.com_100522957117354193465.html | the Google+ page in May 2016, with the second post
  - sources/web-finds/google-plus-wayback/20190311174956_plus.google.com_100522957117354193465_posts_RoHUCtT2gaW.html | the third post, saved on March 11, 2019
  - analysis/tweets/accounts.txt | when the Twitter accounts were made
---
[Google+](https://en.wikipedia.org/wiki/Google%2B) was a social network run by Google, which also owns YouTube. It closed in April 2019. A YouTube channel could have a page there, on which its owner could write. The page of the first Unfavorable Semicircle [[first-channel|channel]] is known to have carried four posts. In June 2022 a Twitter account that is likely the creator's posted [[june-2022|seven tweets]] and [[answers|a page of answers]]. Apart from those, the Google+ posts are almost the only statements made outside the videos, and they are the best evidence for which accounts belong to the creator of the videos.

| Post | Date (UTC) | Content | Known from |
| --- | --- | --- | --- |
| [First](#1-the-way-back-14-march-2016) | March 14, 2016, 01:11:50 | Enciphered code of two web pages | Decoded text and one enciphered line on Reddit |
| [Second](#2-max-tend-15-march-2016) | March 15, 2016, 09:01:26 | A name, MAX_TEND | A saved copy of the page |
| [Third](#3-two-channels-22-september-2016) | September 22, 2016, 21:01:12 | The signs of two channels, each with a date | Saved copies and a screenshot |
| [Fourth](#4-real-28-march-2019) | March 27 or 28, 2019 | A list of accounts headed "♐REAL" | A screenshot, and a copy in the community's chat |

The times of the second and third posts are stored in the saved pages. That of the first was given by a Reddit user.

## Link to the first channel

YouTube's page of the first channel was saved by the Internet Archive on February 19, 2016, six days before YouTube suspended the channel. It links to Google+ account 100522957117354193465, and its code names that account as an author of the channel. The second and third posts were saved under this number, and the fourth contains it. The first is known only from quotations by Reddit users, who found it on the same page.

Whoever wrote the posts could therefore log in to the first channel's own account. The alternative explanation, that somebody took the account over later, is examined under [Conclusions](#conclusions).

In a Reddit thread of February 26, 2016, the day after the suspension, FancySloth [advised distrust of every new channel](https://www.reddit.com/r/UnfavorableSemicircle/comments/47rk9r/): "The only way we will know is if UFSC posts something on his Google+." UFSC stands for Unfavorable Semicircle. The first post appeared 17 days later. Whether the comment prompted it is unknown.

## First post: enciphered page code <span id="1-the-way-back-14-march-2016"></span>

greentomo [noticed "strange garbled text"](https://www.reddit.com/r/UnfavorableSemicircle/comments/4ae3kh/) on the page on March 14, 2016. No screenshot is known. rossreed88 entered pieces of it in a search engine, found that "lwhpsurs" stood for "itemprop", a word from the code of web pages, and posted the decoded text.

The cipher uses the numbered table in which computers keep all signs ([Unicode](https://en.wikipedia.org/wiki/Unicode)), where the letters stand in alphabetical order. Two things were done to the text. First, a few signs, scattered through it, were replaced by unrelated ones; the original signs are lost but can usually be guessed. Then every sign was replaced by the one three places later in the table: h by k, and the period by 1. To read the text, each sign is moved three places back.

::image analysis/google-plus-page/cipher.png | Part of the one line that is known with its enciphered marks, quoted by the Reddit user [piecat](https://www.reddit.com/r/UnfavorableSemicircle/comments/4aexnz/). Because the quotation had the letters already moved back, this project moved them forward again to draw the rows "Posted". The replaced sign is orange

The whole line reads as follows, with a question mark for each replaced sign. It contains the address of the [[second-channel|second YouTube channel]]:

```
<link itemprop="url" hr?f="http://www.y?utube.com/channel/UCLEBJyqL1KKsKKz_aBqfPaQ">
```

The unrelated signs come from one known list, Windows-1252, the character set of Western versions of Windows. mnat, [[investigation#mnat|a member of the community who works independently of this project]], [published this](https://github.com/MaheshNat/unfavorable-semicircle) on December 24, 2026, with details a day later ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl), `gplus_posts_and_tweet_win1252_caesar_provenance`), and this project confirmed it from the saved texts [@1, 6]. The copy on Reddit, in which only the letters had been moved back, still holds 45 different signs that no ordinary keyboard has. Moved three places back, 44 of them are signs of that list. Seven of the 44, such as ℥, which becomes ™, and ₯, which becomes €, lie far apart in the table of all signs, so chance is excluded. The 45th becomes a mark that stands invisibly at the start of some text files. The [[twitter#odd-tweets|tweet of March 19, 2016]], has 15 different signs of this kind. All belong to the same list, and 14 of them also occur in the post. The same program or method was therefore very likely used for both.

The poem is stored with the same cipher. The sound of several videos of the second channel, among them [[fend|FEND]], stores a page of text with [[poem|a poem]] and with unrelated signs scattered around it. mnat further reports that these signs come from the same list. This project [[test-log-sound#are-the-symbols-on-the-poems-page-in-the-cipher-of-the-google-post|confirmed it]] on the page as read from three copies, which is enciphered with the same shift of three and has 82 different signs of the list [@2]. All 15 signs of the tweet are among them, and so are all 43 of the post that can be compared; the 44th becomes an ordinary bracket, }, when moved back. The post on the first channel's account and the poem on the second channel were therefore very likely prepared with the same tool.

The decoded text consists of pieces of two pages, in mixed order:

- the profile of the [[twitter|Twitter account]] @unfavorablesemi, where SuckItWhoville then found more than 7,000 clips;
- the page of [[relock|RELOCK]], the first video of the second channel, with the number of the video in its address, its length of 27 minutes 31 seconds and its 30 views at that time.

The text contains no message of its own. Page code consists of tags, short commands between < and >. Of the 57 tags of 12 signs or more, 46 are found almost sign for sign on saved Twitter profiles or on saved pages of other YouTube videos. Of the other 11, ten name RELOCK, its channel or its category, and one is an empty description. None of the 57 is found on a saved Google+ or Reddit page [@3].

The time at which the page was opened can be read from the post, because YouTube wrote a number of 22 signs into each page it sent out. The one in the post is `etblVoPnOo6B-QWe-J64CA`, and its first six signs contain the time as a count of seconds since the start of 1970, written in the common code [Base64](https://en.wikipedia.org/wiki/Base64). [The program below](#program-that-decodes-the-posts) reads it. The result is March 13, 2016, 21:07:06 UTC, 4 hours 5 minutes before the post [@4]. The same rule was tried on 29 saved YouTube pages, and on 24 it gives the time of saving to within 5 seconds. The reading is very likely right: the time must lie between the posting of RELOCK, on February 26, and the Google+ post, and only one in 2,900 of all possible numbers gives a time in this range. It would be wrong only if one of the six signs had been replaced by another.

The writer thus had RELOCK's page open, and had copied the Twitter page as well, before anybody in the community is known to have found either account. By March 15 the text [was gone](https://www.reddit.com/r/UnfavorableSemicircle/comments/4ajzlq/) from the page. The cipher was used again, in [[twitter#odd-tweets|a tweet of the Twitter account on March 19, 2016]].

## Second post: MAX_TEND <span id="2-max-tend-15-march-2016"></span>

::image analysis/google-plus-page/post-2.png | The second post, drawn by this project from the page code saved on May 18, 2016. "9w" means nine weeks old

The post consists of one name. Four months later, on July 14, 2016, the second channel posted a video called [[max-tend|MAX_TEND]]. The writer of the post therefore knew a title that the second channel would use, or chose it. The meaning of the name is unknown.

The post was removed between September 13, 2016, when the community last saw it, and the 16th.

## Third post: two signs with dates <span id="3-two-channels-22-september-2016"></span>

::image Maxtendmalform_gplus_post.jpg | The third post, in a screenshot from the community's wiki

```
MAX_TENDMALFORM
RETSPLIT&#8853201639#98082016239
```

In web pages, `&#` followed by a number stands for the sign with that number in the computer's table. Tomas F (tomasfra on Reddit) [recognized two such numbers](https://www.reddit.com/r/UnfavorableSemicircle/comments/545zv4/) at the start of the two groups of digits: 8853 is ⊕ and 9808 is ♐. The remaining digits of each group are a date, as ShadowMorphyn noticed in the same thread for the second group.

::image analysis/google-plus-page/numbers.png | The two numbers, cut by this project into sign, year, day and month

- **⊕, September 3, 2016,** is the day on which the channel [[stabilitory-newing|Stabilitory Newing]] posted its first video. All its titles begin with ⊕.
- **♐, September 23, 2016,** is the day on which the second channel, whose titles begin with ♐, posted again after a pause of ten weeks, with [[recover|RECOVER]] and [[brother|BROTHER]].

The year is followed by the day and then the month, and this is the only one of three readings that fits. With the month first, the second number, 239, is no date. Read as days counted from the start of the year, 39 and 239 give February 8 and August 26, on which neither channel began anything.

The post is of September 22, 21:01 UTC, and RECOVER was [first reported](https://www.reddit.com/r/UnfavorableSemicircle/comments/5477pl/) on the 23rd at 21:54. The day of upload in the community's records is also the 23rd. The second date was therefore very likely announced beforehand. The first was past and public. It shows that the writer connected the two channels, but leaves open whether the writer owned both.

At about the time of the post the video MAX_TEND was renamed MAX_TEND MALFORM. RETSPLIT is [unexplained](#unexplained-words).

The sign ⊕ is also used for the planet Earth, for an ancient sun cross and for [XOR](https://en.wikipedia.org/wiki/Exclusive_or), a way of combining two files. The date after it shows that the channel is meant. Piecat tried XOR on the videos named [[fond#xor|FOND]], and it showed only repeated frames.

## Fourth post: the list of accounts <span id="4-real-28-march-2019"></span>

The third post was still there on March 11, 2019, when the page was last saved. On March 27 the page was found empty.

::image analysis/google-plus-page/empty-page.png | Part of the page on March 27, 2019, without posts, in a screenshot from the community's wiki that was cut by this project

Then the last post appeared:

::image GPlusPostFour.png | The fourth post, in a screenshot from the community's wiki. "Öffentlich" is German for "Public"

| Line | Account | Address known from |
| --- | --- | --- |
| `♐REAL` | Heading | – |
| `OR_UClZgZSNNQkhncRVj6lmNpWw` | [[first-channel|First YouTube channel]] | Its page, saved in February 2016 |
| `TW_@unfavorablesemiUNTL91517` | [[twitter|First Twitter account]], "until 9/15/17" | The first post |
| `NE_UCLEBJyqL1KKsKKz_aBqfPaQ` | [[second-channel|Second YouTube channel]] | The first post |
| `ST_UCEUj7apDhQq5hh87U8iP4-w` | [[stabilitory-newing|Stabilitory Newing]], YouTube | A page saved in January 2017 |
| `OT_UCA2j2wFhXsQej79c9V4v_Lg` | [[ot-channel|OT channel]], YouTube | [A comment](https://www.reddit.com/r/UnfavorableSemicircle/comments/47lhj1/) of February 26, 2016 |
| `GO_100522957117354193465` | This Google+ page | The first channel's page |
| `LA_@unfavorablesem` | A new Twitter account | Not known earlier |
| `HOMESICKDELOCK` | A song and a video | See below |
| `STATICINDEF` | [Unexplained](#unexplained-words) | – |

The post does not explain the two letters before each account. "Original", "Twitter", "new", "Stabilitory", "other", "Google" and "latest" or "last" would fit, but these are guesses.

The number 91517 in the Twitter line can be read as a date in only one way, September 15, 2017, in the American order. On that day [[reset-strange-yd|the second channel, Stabilitory Newing and the Twitter account were closed]]. The date matters because another account [[twitter#was-the-second-account-genuine|took the name in November 2017]]. If "UNTL" means "until", the list accepts the first account and not the second.

alexmagnus pasted the whole text into the community's Discord [on March 28, 2019](https://discord.com/channels/193619269794267137/193619269794267137/560924480738951169). The number of that message contains its time, 20:33:37 UTC. The account @unfavorablesem had been made on March 27 at 14:28:19. The post was therefore very likely written within these 30 hours. The account wrote nothing until June 2022, so the list was not invented afterward to support its statements.

HOMESICKDELOCK joins the name of a song to the title of the video in which it is played. This was understood only in June 2020, when the Discord user Freezepond recognized the music in [[delock|DELOCK]] as "Homesick" by Bailey's Lucky Seven.

## Accounts missing from the list

Two accounts that had posted in the creator's style are left out:

| Account | Made | Name |
| --- | --- | --- |
| [[twitter#second-account|Second Twitter account]] | November 25, 2017 | @unfavorablesemi, as the first |
| [[third-channel|Third YouTube channel]] | December 10, 2017 | "unfavorable semicircle", as the first |

Both were made after the closure of September 15, 2017, and took names that the creator had used. They were very likely run together, because the Twitter account [[third-channel#the-tweet|posted the address of the channel]] before its first video. All listed accounts had been opened before that day, except the new @unfavorablesem. The many [[channels#copies-and-mirrors|imitations]] are missing too, as are two Google+ pages without known posts, those of the second channel and of Stabilitory Newing.

Several explanations were compared by what each predicts:

| Explanation | Third channel missing | "Until 9/15/17" | Fit |
| --- | --- | --- | --- |
| Another person made both | Expected | Expected: the name had passed to somebody else | Good |
| The creator made both and left them out on purpose | Expected | Expected | Good, but no reason is known |
| They were forgotten | Possible | Not expected: the date shows care about the name | Poor |
| The list was meant for closed accounts and the new one | Expected: the channel was open | Not explained | Poor: the Google+ page was open too, and is listed |

The list alone cannot separate the first two. The first is the simpler one, since it predicts the omission without any further assumption, and other evidence points the same way. The authorship of both accounts is [[third-channel#authorship|disputed. The evidence suggests that they were not the creator's, but does not settle the question]].

The OT channel is the opposite case. The community had taken it for a copy since the day after the suspension, and the list names it as real.

## Unexplained words

The words RETSPLIT and STATICINDEF were compared with the material held here. A word was to count as explained if it occurs elsewhere as a whole, or if it splits into two parts that are both titles of videos or names of songs in them. The [rules were written down first](/wiki/file/analysis/google-plus-page/CHECKS.txt).

| Word | As a whole, in 1,500 saved files | Two known names |
| --- | --- | --- |
| MAX_TENDMALFORM | The video's title from September 2016 | – |
| HOMESICKDELOCK | Only quotations of the post | HOMESICK, a song, and DELOCK, a video |
| RETSPLIT | Only quotations and discussion of the post | None |
| STATICINDEF | Only quotations of the post | None |

The rule finds the origin of the first two words, although the meaning of MAX_TEND and MALFORM is unknown. It finds none for the other two [@5] ([[test-log-letters#are-the-strings-in-the-google-posts-explained-by-saved-material|test log]]). No letter shift, forward or backward, turns either into English words. Any further attempt would need a guessed key, and none was made.

RETSPLIT divides into "ret" and "split". Yam0048 [proposed "return split"](https://www.reddit.com/r/UnfavorableSemicircle/comments/54827l/) in 2016, since programmers shorten "return" to "ret". STATICINDEF divides into "static" and "indef", perhaps "static, indefinitely." In December 2019 PamkaTheDonut [took this for a pause](https://www.reddit.com/r/UnfavorableSemicircle/comments/e6u74y/) and expected a return on the 29th. Nothing happened on that day. Neither reading has further support.

The order of the list follows no rule that was tried: neither the age of the accounts, nor the order in which the community found them, nor the alphabet. It does agree with the order in which the accounts came to an end, from the suspension of 2016 to the new account, which stayed open. This was noticed only after the other rules had failed. Three of the accounts closed within minutes, and the end of the OT channel is not dated, so it may be chance.

## Conclusions

The second and third posts foretold what the second channel would do. Whoever wrote on the page in 2016 therefore ran the second channel or was in contact with its owner. A stranger who had taken the page over would have had to do so between February 19 and March 14, 2016, and to run the second channel or work with its owner. Evidence against that is a video of the second channel, which [[second-channel#how-we-know-it-is-the-same-project|plays a computer file]] that the first channel had made public only in distorted form. No post is known between September 2016 and March 2019, so a takeover before the fourth post is less well excluded. No sign of one was found.

| Account | What the posts show | [[how-this-project-works#degrees-of-certainty|Certainty]] that it is the creator's |
| --- | --- | --- |
| First YouTube channel | The page belonged to it | The starting point |
| Second YouTube channel | Named in the first post and the list, and its plans were known | Very likely |
| First Twitter account | Named in the first post and the list | [[twitter#authenticity-of-the-first-account|Very likely]] |
| Stabilitory Newing | Its sign and date in the third post, its address in the list | [[stabilitory-newing#how-we-know-it-is-connected|Very likely]] |
| OT channel | Named in the list only | [[ot-channel|Likely]] |
| @unfavorablesem, of [[answers|the 2022 answers]] | Named in the list only, very likely within 30 hours of its creation | [[answers-tested#how-much-does-that-prove|Likely]]. It could have been handed on by 2022 |
| Second Twitter account, third channel | Missing from the list | Disputed, leaning against |

The posts do not show who the creator is, whether one person wrote all four, or why any account was left out. They do not explain the videos.

## Program that decodes the posts

<span id="fold-the-program-decode-posts-py"></span><span id="fold-what-the-program-prints"></span>`decode_posts.py`, in the box [Check this page](#check-this-page), prints each coded post beside its decoded form. It requires only Python 3 and contains the posts itself. For the third post it lists every reading of the digits after the year.

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **First post.** An earlier version stated that it held links to the new accounts. It was copied page code, in which their addresses stand. The decoded text had been saved, which this page did not mention.
- **Third post.** An earlier version gave its text as "MAX_TENDMALFORM RETSPLIT⊕201639♐2016239". The post has two lines and contains the numbers 8853 and 9808, not the signs.
- **Second and third posts.** Their exact times were added from the saved pages.

</details>
