---
title: The two coded tweets of 2017
names: ["nye tweet#31-december-solved", november 25th tweet]
family: Second account (disputed)
also: {disputed: The second Twitter account}
tags: [found by the community, disputed author, accounts]
summary: "Two lines of code from the second Twitter account. One is the address of a hidden YouTube channel, and the other has not been read."
date: 2017-11-25
channel: "[[twitter|Twitter]], second account"
sources: [November_25th_tweet, NYE_tweet]
evidence:
  - analysis/twitter-pages/measure.txt | times from the tweet numbers
---
The [[twitter|second Twitter account]] posted two texts without a video, one as its first tweet and one as its last.

## November 25: not read <span id="25-november-never-solved"></span><span id="25-november-not-read"></span>

> `AnXbE+>6N"DfSH(1&`

The [first tweet](https://twitter.com/unfavorablesemi/status/934524815863701504) was posted on November 25, 2017, at 20:50:53 UTC, 2 minutes 16 seconds after the account was made [@twitter-5].

::image Screencap_of_first_tweet.png | The first tweet, as saved by the community

The text might be [base85](https://en.wikipedia.org/wiki/Ascii85), a way of writing data as text, or a Caesar shift, which moves every letter by the same number of places and had been used on the Google+ page and the first Twitter account. Neither has given a readable answer. The text is only 17 characters long, so many readings are possible and none could be proved.

Nobody noticed the tweet until December 6, when SkinEffect [posted it on Reddit](https://www.reddit.com/r/UnfavorableSemicircle/comments/7hx5x7/a_new_tweet_from_ufsc_this_was_posted_a_few_days/). tukkek shared that thread on Discord at 18:59 UTC, and four hours later, at 22:58, the account began posting [[fmi]]. The account may have been waiting to be found, or this may be chance; one instance cannot decide.

A [[copycats|copycat YouTube channel]] later used the first part of this text as a video title. The tweet is on the list of [[words-found#clues-not-yet-read|clues not yet read]].

## December 31: read <span id="31-december-solved"></span><span id="31-december-read"></span>

> `⌅?ROT=&VUNzZ1JUUkpOeTA1TXVCN2cyWDV1ZXFn`

The [last tweet](https://twitter.com/unfavorablesemi/status/947613244260343808) was posted on December 31, 2017, at 23:39:37 UTC, four days after [[revi]].

::image NYE_text_tweet.png | The last tweet, as saved by the community

Peter solved it on January 1, 2018. The long part, `VUNzZ1JUUkpOeTA1TXVCN2cyWDV1ZXFn`, is [base64](https://en.wikipedia.org/wiki/Base64), another way of writing data as text. It decodes to `UCsgRTRJNy05MuB7g2X5ueqg`, which can be repeated on any computer:

```
echo VUNzZ1JUUkpOeTA1TXVCN2cyWDV1ZXFn | base64 -d
```

That is the address of a YouTube channel, the [[third-channel|third channel]], where [[port]] was posted eleven minutes after the tweet [@third-channel-1]. The channel had been made three weeks earlier. The tweet and the first video were therefore planned together, and whoever ran this account also knew of the channel before it had any video.

The symbol ⌅ can stand for [projective space](https://en.wikipedia.org/wiki/Projective_space) in mathematics. Its purpose here, and that of `?ROT=&`, is unknown.
