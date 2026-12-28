---
title: The poem
names: [the poem]
order: 8
section: sound
also: {creator: }
tags: [text in the sound, the poem, found by this project, first published by mnat, in the 2022 answers]
summary: "A poem of 19 lines, stored as text in the sound of FEND, FOND and MAX TEND, and spelled out by noises in HOLDOUT and RESET STRANGE YD. It is very likely the \"meaningless poem\" that an account, likely the creator's, said in 2022 had not been found."
sources: [June_2022_twitter_posts, ANSWERS, FEND, FOND, "https://www.reddit.com/r/UnfavorableSemicircle/comments/1w7wcvw/has_anyone_tried_applying_modern_ai_to_the/ | Reddit: the 2026 claim to be close to it"]
evidence:
  - analysis/poem-page/uncorrected.txt | the uncorrected text, from the average and from each copy alone
  - analysis/poem-page/characters.tsv | every character of the poem, with its place and its value in each copy
  - analysis/poem-page/holdout_letters.txt | every letter of the poem looked up in HOLDOUT
  - analysis/poem-page/facts.txt | the figures on this page about letters, words and the errors of each copy
  - analysis/poem-page/sound_checks.txt | times and identical copies
  - analysis/poem-scatter/lead_check.txt | the spaces compared with HOLDOUT's
  - analysis/poem/read_poem.py | the first reading, of December 23, 2026
  - analysis/poem/letters.tsv | every character as the first reading had it
  - analysis/poem-style/known_texts.txt | the search for the poem's phrases in 43 books
  - sources/web-finds/twitter-wayback/20220602033233_unfavorablesem_status_1532203425806565379.html | the tweet that first mentions it
---
The poem is an English text of 19 lines, stored as computer text in the sound of YouTube videos of about 28 minutes each: five of the 20 named [[fend|FEND]], the eight named [[fond|FOND]], and [[max-tend|MAX TEND]][@1]. They were posted in 2016 on the [[second-channel|second channel]] of Unfavorable Semicircle. This project read the poem on December 23, 2026[@13]. The first known publication, on December 24, is [that of mnat](#publication-by-mnat), a member of the community who works independently of this project[@26].

> <span id="text-of-the-poem"></span>By the swing of the square man<br>
> the tide of the seawater<br>
> seeps beneath the hidden rock<br>
> In the murkiness a generation will soon arrive<br>
> Violet orange often<br>
> gives rise to the the blue moon of yesteryear<br>
> A day in a drop, is an ocean in a monsoon<br>
> To generate clouds a storm becomes frightened.<br>
> A synchronized system is well distilled.<br>
> While, truth is carefully allocated<br>
> Such is a message of a simple thing.<br>
> A source of lost ancient wishes.<br>
> The time of tommorow is the bed of tracks<br>
> Hidden best of all is the distortion in flesh<br>
> The aggregate is abrasive, the<br>
> A time for new ages, comes wind of silence<br>
> For the lost past, is a answer to hope<br>
> The future has penmanship,<br>
> Ink of its work has already been split.

It has 133 words and 570 letters and punctuation marks[@2]. The lines are broken where the stored text has line ends. The wording "tommorow", "the the" and "is a answer" is that of the original. Four letters are supplied by this project, because [other characters stand in their places](#doubtful-characters).

[[poem-extraction|Extracting the poem]] describes how the text is recovered from the videos, with the program and its checks. The words of certainty are [[how-this-project-works#degrees-of-certainty|defined here]].

|Result|Certainty|
|---|---|
|The sound holds a text, and the poem is in it|Proven. [[poem-extraction#checking-the-result|A program that is given no word of it]] prints 565 of the 570 letters and punctuation marks as above[@3]|
|The 559 letters, the four supplied ones included|Proven. [[holdout|HOLDOUT]], a later video that stores text in another way, [has the same letters](#the-longer-version-in-holdout)[@4]. For four capitals, B, S, H and F, it is [[holdout#what-comes-from-the-known-poem|only a partial confirmation]], but these are read in all three copies here|
|The 11 commas and periods|Very likely. They are [read from three copies](#punctuation), and the lengths of HOLDOUT's files show that they very likely stood in its text as well[@holdout-4]|
|Line 15, which stops after "the"|Proven to stop there. HOLDOUT continues it|
|It is [the "meaningless poem"](#identity-with-the-poem-the-creator-mentioned) that an account, likely the creator's, mentioned in 2022|Very likely|
|[[crem|CREM]] is a [reading of lines 1 to 12](#reading-in-crem)|Very likely for lines 7 to 12, likely for lines 1 to 6|
|Its source and its meaning|Unknown|

## The whole page <span id="whole-page"></span>

The poem is a small part of the text in the sound. Written out in rows of 236 characters, the text fills a page of 513 rows, nearly all of it blank. The poem runs down this page as a winding column of single letters and short pieces of words, and 1,171 other characters, 24 of them faint, are scattered around it. The order in which the poem is read is the order in which its characters come in the sound.

::image analysis/poem-scatter/page.png | The whole page, readable when enlarged. The orange line is the poem, gray characters are scattered ones, and small squares are signs of two or three bytes

::evidence analysis/poem-scatter/page-text.txt | the same page as a text file. It keeps its shape in a typeface with letters of equal width and without line wrapping. A square stands for a sign of two or three bytes

[[poem-extraction#step-5|Laying out the page]] explains the width of the rows, and [[poem-extraction#symbols-of-more-than-one-byte|Scattered marks]] what the other characters are.

## The longer version in HOLDOUT <span id="the-longer-version-in-holdout"></span>

HOLDOUT, of June 2017, and [[reset-strange-yd|RESET STRANGE YD]], the last video of the channel, spell the same poem, with one second of noise for each character. [[holdout#the-poem-in-the-noise|HOLDOUT's page]] gives their text, the method of reading and its certainty. Two lines are longer there:

|Line|FEND, FOND, MAX TEND|HOLDOUT|
|---|---|---|
|15|The aggregate is abrasive, the|The aggregate is abrasive the **bureaucracy belated**|
|16|A time for new ages, comes wind of silence|A time for new ages comes **at a cost and** wind of silence|

All other letters are the same, the unusual spellings included.

**Line 15** ends in the earlier videos with "the" and a stored space[@5]. The two words were therefore either removed or not yet written when these videos were made. Of the other lines only 18 ends in a space, and HOLDOUT has one there too. **Line 16** is possible in both forms, and has no spare space where HOLDOUT says "at a cost and".

## Kind of text

[[test-log-sound#what-kind-of-text-is-the-poem|A test]] compared the poem with verse by known writers and with text made by simple programs. It did not decide whether a person or a program composed the poem, because at 133 words the two groups overlap. The test showed the following:

- None of the poem's 129 runs of five words occurs in the 43 books searched, which hold 1.97 million words[@16]. The same is true of human verse of this length. Assembly from these books is therefore very unlikely; assembly from other texts is not excluded.
- "tommorow", "the the" and "is a answer" are errors expected of a person typing. A copyist could have made them as well.
- No rhyme, syllable scheme or acrostic was found in 19 forms tested[@17].
- The poem shares 22 of its 62 word stems with the [[answers|statement of 2022]] that is likely the creator's[@18]. This does not reach the threshold set beforehand and is no evidence of a common author.

On December 23, 2026, web searches for its lines, and a search of the community's Discord for its unusual words, found no source.

## Discovery and publication <span id="discovery"></span>

<span id="earlier-findings-by-the-community"></span>**Before the text was read,** the community had noticed the sounds that hold it, and later recognized what kind of sound they are:

- **unfavorablist** sorted FEND's soundtracks into three groups of identical sound. In June 2016 they [recognized one of them in FOND](https://www.reddit.com/r/UnfavorableSemicircle/comments/4nq2l4/)[@23], and in July [two of them in MAX TEND](https://www.reddit.com/r/UnfavorableSemicircle/comments/4t2lhf/)[@24].
- **A user whose account has since been deleted** [heard "a very faint bumping"](https://www.reddit.com/r/UnfavorableSemicircle/comments/4sw0rn/) in the quiet part of MAX TEND in July 2016, and suggested Morse[@25]. **TheAmazingDoctorLOL** noticed the faint noise again in November 2026.
- **Heraclitus Akimbo** heard on the day of its upload, July 14, 2016, that sound [goes on through the whole of MAX TEND](https://discord.com/channels/193619269794267137/193619269794267137/203277634858123265), and wrote hours later that it is "[the same heavily-offset sounds that were in FEND](https://discord.com/channels/193619269794267137/193619269794267137/203325236672856075)."
- **Dom** showed on June 7, 2021, that a peak one value long, compressed and slowed, [resembles the waves of MAX TEND](https://discord.com/channels/193619269794267137/201593678899314688/851514304480935976), and concluded that "[the underlying data in MAX_TEND is one-sample spikes](https://discord.com/channels/193619269794267137/201593678899314688/851514433754497045)."
- **tukkek** [suggested](https://discord.com/channels/193619269794267137/201593678899314688/1256263586498740244) on June 28, 2024, turning the peaks into characters, and in November 2024 counted FEND's peaks as letters and judged them ["not random"](https://discord.com/channels/193619269794267137/201593678899314688/1305886094209847338). N25_CT13 tried them as ones and zeros on the same day in June, [without result](https://discord.com/channels/193619269794267137/201593678899314688/1256334377533702255).
- **N25_CT13** wrote on June 28, 2024, that MAX TEND's sound ["looks almost identical to fend (and fond)"](https://discord.com/channels/193619269794267137/201593678899314688/1256258358835548210). On November 8, 2024, they stated the principle by which the poem was later read: the sound "is probably [encoded text using spike heights as an alphabet](https://discord.com/channels/193619269794267137/201593678899314688/1304443554411577364)."
- **ben's fractals** found in February 2026 that FEND's sound had been stretched from a recording with very few values a second, and that FOND's joins two of FEND's.
- **N25_CT13** suggested in February 2026 that one of FEND's sounds was an alphabet, A to Z and 0 to 9, intended as a key.

**The reading.** This project read the poem on December 23, 2026, at about 12:58 UTC[@13]. The reading rests on three observations: the wave rests near the height that a space would have, its peaks stand at multiples of one hundredth of a second, and one of the sounds has 35 peaks at equal distances, of which the first 25 rise in even steps like an alphabet. HOLDOUT was read on December 24.

<span id="publication-by-mnat"></span><span id="publication-by-mnat-december-2026"></span>**The first publication.** [[investigation#mnat|mnat]] published the poem on the community's Discord on December 24, 2026, at 23:23 UTC[@26]. This is the first publication of the text that is known. This project's reading had not been published by then, and mnat wrote of having worked on the videos for "the last couple weeks." Which reading was made first is therefore not known. On December 25 jeevesthefourth answered mnat on the Discord and posted a program that reads the poem. Both used AI programs.

mnat's text has the same 19 lines and the same words. It differs in five places where single characters are misread or added, all of them [damaged in the sound](#doubtful-characters), and in a missing comma in line 18. The method, which the post describes briefly, rests on [[test-log-sound#does-mnats-recipe-read-the-poem-as-well-as-this-projects-program|the same speed and layout]] as this project's program.

### Claim of September 2026

In September 2026 the Reddit user jodsthemermaid [wrote](https://www.reddit.com/r/UnfavorableSemicircle/comments/1w7wcvw/has_anyone_tried_applying_modern_ai_to_the/) that they had nearly worked out the poem with AI. No text was published, so the claim can be neither confirmed nor ruled out.

<details class="data" markdown="1"><summary>The course of the claim, from September to November 2026</summary>

On September 10, 2026, jodsthemermaid [wrote on Reddit](https://www.reddit.com/r/UnfavorableSemicircle/comments/1w7wcvw/has_anyone_tried_applying_modern_ai_to_the/) that they were using AI "to figure out the meaningless poem," were "almost there," and would post as soon as it was complete. On November 9 Sufficient_Air_7373 asked for an update. The thread was fetched again on December 23, from a mirror that shows comments up to at least November 10, and had no answer. The subreddit's search shows no announcement of a find.

Also on September 10, a newcomer wrote in the community's Discord that AI had found "at least most of it," and asked whether a PDF could be uploaded. tukkek answered that files could be sent there and that AI programs can invent results. No file, line or method was found in the messages of that week, and a search for "poem" shows nothing later from the newcomer.

</details>

## Identity with the poem the creator mentioned <span id="statements-by-the-creator"></span>

The Twitter account @unfavorablesem is likely the creator's; [[answers#can-we-believe-it|this has not been proved]]. It mentioned a poem twice in June 2022, without a title and without naming a video:

- On June 2, in [a tweet](https://twitter.com/unfavorablesem/status/1532203425806565379) that [[june-2022#the-tweets|describes the whole project]]: "meaningless poem unfound. not sure can be."[@19]
- On June 9, in the picture [[answers|ANSWERS]], among the things that could still be found: "how to find the poem. How to get the poem is even a bit fuzzy to me at this point, hence the 'not sure can be' in the explainer post."[@29]

It is very likely the same poem. The text is a poem, it has no evident meaning, it was hidden, and it is on the second channel, [[second-channel|which is shown to be genuine]]. A second hidden poem would fit these points equally well, and the creator never quoted a line.

## Reading in CREM

[[crem|CREM]], posted two days before the first FEND, contains 41 seconds of distorted speech. It is very likely a reading of lines 7 to 12 of the poem, in their order, and likely of lines 1 to 6 before them[@20]. A program for recognizing speech found that lines 7 to 12 fit the sound better than their 719 other orders and 1,000 other pieces of verse. [[crem#how-we-know|CREM's page]] has the tests and [[crem#line-13|the question whether line 13 is begun]]. In 2016 the community member 23Daves had already said that it sounded "like someone reading a poem"[@21]. No other video is known to contain the text as speech. [[test-log-sound#do-other-videos-read-the-poem|Four others were tested]] without a result[@22], which is weak evidence, because the test often misses a text that is read.

::sound analysis/poem/crem/CREM-whole-cleaned.mp3 | The speech in CREM, with the noise reduced by this project. Lines 7 to 12, from "A day in a drop" to "A source of lost ancient wishes", are at about 0:19 to 0:38

## Location of the text <span id="storage-and-reading"></span><span id="from-character-to-level"></span><span id="shape-of-the-wave"></span><span id="encoding"></span><span id="extraction-procedure"></span>

The poem was stored by playing the [[how-it-was-made#the-common-principle|numbers by which a computer keeps text]], [[poem-extraction#three-places|each raised by three]], as the heights of a sound wave, [[poem-extraction#encoding|100 characters a second]][@6]. The sound is heard as faint clicks:

::sound analysis/soundtracks-page/text.mp3 | FEND 12 from 4:40 to 4:50, which holds the word "moon". Small loudspeakers reproduce only faint clicks

Two different **pages** of characters were stored in this way. <span id="page-geometry"></span><span id="blocks-of-235"></span><span id="layout-of-the-column"></span><span id="symbols-of-more-than-one-byte"></span>The poem page is mostly blank, and [[poem-extraction#page-geometry|the poem winds down it in a column]] among scattered characters. <span id="the-alphabet-page"></span>The **alphabet page** holds the letters and digits, and no part of the poem. It serves as [[poem-extraction#the-alphabet-page|the key to the speed and the scale]].

The signs scattered around the poem are in the same cipher, a move by three places, as [[google-plus#1-the-way-back-14-march-2016|the Google+ post]] of March 14, 2016, and [[twitter#odd-tweets|a tweet]] of March 19, 2016. The page and the post were therefore [[poem-extraction#symbols-of-more-than-one-byte|very likely made with the same tool]]. The signs form no words and [[test-log-sound#what-are-the-characters-scattered-around-the-poem|behave like random filling]].

::image analysis/text-pages/plan.png | The soundtracks. Orange is the page with the poem, green the alphabet page. Nine FEND videos, marked sound A, hold no text, and are drawn as silent because their faint noise of two seconds would not be visible

Every copy of the poem page holds the whole poem; no part is confined to one video. The five FEND soundtracks are identical bit for bit once decoded, and so are the eight of FOND[@1]. FEND, FOND and MAX TEND were saved separately, at different volumes. Three copies can therefore be compared: FEND 12, the right channel of FOND 0, and MAX TEND. They come from one text, so their agreement confirms the measurement, not the spelling.

FOND's left channel carries a different, louder sound. In MAX TEND [[unknown-voice|the man's voice]] of the short videos, called [[words#term-the-voice|the usual voice]] on this wiki, spells FREEBIRD3 over the first alphabet page, before the poem. The rest of each channel with text is silent. The remaining nine FEND soundtracks are nearly silent. [[fend#sound-a|What they hold]] is unexplained.

<details class="data" markdown="1"><summary>The exact times of both pages in each video</summary>

The times were measured from the decoded sound[@7].

| Videos | Channel of sound | Poem page | Alphabet page |
| --- | --- | --- | --- |
| FEND 5, 7, 9, 12, 14 | The only one | 0:00.0 to 20:17.9 | None |
| FEND 2, 4, 10, 11, 16, 17 | The only one | None | 0:00.0 to 1:27.3 |
| FOND 0 to 7 | Right | 1:27.3 to 21:45.2 | 0:00.0 to 1:27.3, 21:52.5 to 23:19.8, 24:31.3 to 25:58.6 |
| MAX TEND | The only one | 1:27.3 to 21:45.2 | The same three times as FOND |

</details>

## Certainty of single characters <span id="reliability"></span><span id="checking-the-result"></span><span id="checking-the-result-independently"></span><span id="presence-of-the-poem"></span>

In the average of the three copies, 566 of the 570 letters and punctuation marks are measured as in the text above[@8]. The other four, and four spaces, have another character in their place. HOLDOUT, read a day later, has the letters and spaces of the text above at all eight places[@4]. The 11 commas and periods are read from the three copies alone.

<details class="data" markdown="1"><summary>The eight doubtful characters, and letters that a single copy shows wrongly<span id="doubtful-characters"></span></summary>

Four letters have another character in their place, and four other characters lie on spaces. All eight are the same in every copy, so no better measurement can remove them[@8]:

| Line <!--table--> | Stored | Poem |
| --- | --- | --- |
| 4 | generation�will | generation will |
| 6 | ri�e | rise |
| 6 | thefblue | the blue |
| 7 | in�a | in a |
| 10 | Whil� | While |
| 11 | messaue | message |
| 18 | future�has | future has |
| 19 | aas | has |

Here � marks a character that is stored as two or three numbers and is not a letter. The four letters were first supplied from grammar, and the four spaces because two words need one between them. HOLDOUT has the same letters and spaces at all eight places.

How the wrong characters came there is open. One of the 1,147 [[poem-extraction#symbols-of-more-than-one-byte|scattered characters]][@10] of the page may lie over each, or the original text may have a mistake. Eight characters of the poem are covered, where chance alone would give about seven[@9]. The symbols in "ri�e" and "Whil�" are of the scattered kind, which a mistake in typing would not produce. In "messaue" and "aas" ordinary letters stand, and both explanations fit.

<span id="effect-of-youtubes-compression"></span>**Letters near a border.** YouTube's compression makes [[poem-extraction#effect-of-youtubes-compression|4 to 6% of the letters in a single copy]] read as a neighbor in the alphabet, such as "droq" for "drop"[@11]. The average removes these errors. The least certain letter is the first a of "already": it measures 97.45, where a is 97 and b is 98[@12]. HOLDOUT has an a there.

</details>

<details class="data" markdown="1"><summary>The 18 places that an earlier reading had different, with their measured values</summary>

A first reading, made earlier on December 23, differed from the text above in 18 places, and the letters were chosen from grammar. The measurement used on this page takes its values at more exact instants. It gives the chosen character in 14 places; the other four are the replaced letters. Both readings use the same recordings[@12, 13]. HOLDOUT, a separate source, has the chosen letter in all 16 places that are letters. For the H of "Hidden" this is no independent confirmation, because the meaning of that noise [[holdout#what-comes-from-the-known-poem|was taken from the known poem]]. The other two places are commas.

Values are bytes, the numbers that stand for the characters. Rows and places are counted from 1 on the page as this project displays it, [[poem-extraction#padding|with one blank added at the start]]. The values are measured[@12]. "Between" gives the two nearest characters. "Basis" is the reason for the adopted letter: it is the nearest byte, or another character stands there and the letter was taken from the context.

| Line, word | Row, place | FEND 12 | FOND | MAX TEND | Average | Between | First reading | Basis |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | 
| 3, **r**ock | 72, 14 | 113.66 | 113.58 | 113.75 | **113.65** | q 113, r 114 | q | Nearest byte |
| 4, soo**n** | 91, 39 | 110.08 | 110.54 | 110.51 | **110.38** | n 110, o 111 | o | Nearest byte |
| 5, **o**range | 100, 47 | 110.51 | 110.62 | 110.51 | **110.55** | n 110, o 111 | n | Nearest byte |
| 6, ri**s**e | 112, 57 | 222.90 | 223.36 | 222.89 | **223.07** | Symbol | symbol | Context |
| 6, ris**e** | 112, 58 | 101.02 | 101.30 | 100.91 | **101.10** | e 101, f 102 | f | Nearest byte |
| 7, dro**p**, | 142, 80 | 112.14 | 112.33 | 111.99 | **112.17** | p 112, q 113 | q | Nearest byte |
| 10, Whil**e**, | 237, 108 | 191.34 | 191.50 | 191.32 | **191.39** | Symbol | symbol | Context |
| 10, a**l**located | 248, 120 | 107.84 | 106.95 | 107.93 | **107.52** | k 107, l 108 | k | Nearest byte |
| 10, all**o**cated | 250, 120 | 111.42 | 111.43 | 110.46 | **111.16** | o 111, p 112 | p | Nearest byte |
| 11, messa**g**e | 272, 121 | 116.70 | 116.91 | 116.94 | **116.85** | t 116, u 117 | u | Context |
| 13, tra**c**ks | 336, 152 | 98.87 | 98.69 | 98.83 | **98.79** | b 98, c 99 | b | Nearest byte |
| 14, **H**idden | 340, 153 | 72.16 | 72.09 | 72.10 | **72.12** | H 72, I 73 | I | Nearest byte |
| 14, **o**f | 352, 153 | 110.43 | 110.67 | 111.01 | **110.68** | n 110, o 111 | n | Nearest byte |
| 15, i**s** | 384, 171 | 114.93 | 114.94 | 115.04 | **114.97** | r 114, s 115 | r | Nearest byte |
| 17, past**,** | 428, 206 | 43.94 | 44.26 | 44.55 | **44.23** | , 44, - 45 | - | Nearest byte |
| 18, penmanship**,** | 470, 212 | 44.22 | 44.14 | 44.00 | **44.13** | , 44, - 45 | - | Nearest byte |
| 19, **h**as | 492, 210 | 96.40 | 96.97 | 97.01 | **96.79** | ` 96, a 97 | a | Context |
| 19, **a**lready | 495, 211 | 97.04 | 98.16 | 96.96 | **97.45** | a 97, b 98 | b | Nearest byte |

In line 19 three characters stand between two spaces, "aas". The word "as", with two letters, therefore does not fit, and "has" does.

</details>

<details class="data" markdown="1"><summary>The commas, the periods and the spaces<span id="punctuation"></span><span id="punctuation-and-spaces"></span> <span id="fold-the-commas-the-full-stops-and-the-spaces"></span></summary>

**The commas and periods** are read from the three copies alone, because HOLDOUT has no noise for them. A second reason for them comes from HOLDOUT's files. They [[holdout#files-of-250-characters|very likely held 250 characters each]], line ends, commas and periods included. HOLDOUT's text therefore very likely had the same punctuation, although the lengths do not fix the place of a single mark.

**The spaces** are part of the stored text. They follow from [[poem-extraction#blocks-of-235|the distances between the letters]][@14]. HOLDOUT, which has a noise for the space, [[test-log-sound#what-are-the-characters-scattered-around-the-poem|has the same spaces]], except where the wording of lines 15 and 16 differs and at the four that carry another character here.

</details>

<details class="data" markdown="1"><summary>The 19 lines as measured, and the errors of each copy alone<span id="the-text-without-corrections"></span></summary>

The block contains the lines before any correction. [The list of doubtful characters](#doubtful-characters) gives every difference.

```
By the swing of the square man
the tide of the seawater
seeps beneath the hidden rock
In the murkiness a generation�will soon arrive
Violet orange often
gives ri�e to the thefblue moon of yesteryear
A day in a drop, is an ocean in�a monsoon
To generate clouds a storm becomes frightened.
A synchronized system is well distilled.
Whil�, truth is carefully allocated
Such is a messaue of a simple thing.
A source of lost ancient wishes.
The time of tommorow is the bed of tracks
Hidden best of all is the distortion in flesh
The aggregate is abrasive, the
A time for new ages, comes wind of silence
For the lost past, is a answer to hope
The future�has penmanship,
Ink of its work aas already been split.
```

The text is the average of the three copies, in which the more exact copies count for more, rounded to whole numbers. Its scale, the line that turns heights into numbers, was fitted on 194 letters of recognized words[@28]. The [[poem-extraction#checking-the-result|extraction program]] uses no known word and differs from it in one letter. It also prints [[poem-extraction#blocks-of-235|longer gaps]] in "storm becomes", "future has" and "been", which are closed here.

FEND 12 alone gives 541 of the 570 as in the corrected text, FOND 542 and MAX TEND 532[@15]. Apart from the four replaced letters, every error is a neighboring character, such as z for y.

::evidence analysis/poem-page/uncorrected.txt | the uncorrected text from the average, and from each of the three copies

</details>

## What is unknown

- The source and the author of the text, and whether it has a meaning.
- Why the earlier videos lack "bureaucracy belated" and "at a cost and".
- Whether lines 14 to 19 were ever read aloud, and whether CREM begins line 13.
- Why the page is laid out as it is. The [[poem-extraction#what-is-unknown|page on the extraction]] describes this question.

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- Line 15 was said to have lost words in the earlier videos. They may also have been written later.
- HOLDOUT was said to confirm the chosen letter in all 16 doubtful places that are letters. For the H of "Hidden" it is no independent confirmation. A [[test-log-files#in-what-order-were-holdouts-noises-cut-and-from-what|later test]] of the order of the noises allows only H or K there.
- mnat's published text was said to differ in six places besides a missing comma. It differs in six places in all: five wrong or added characters and the comma.
- The spaces were said to be the same in HOLDOUT without exception. The exceptions are those named above: lines 15 and 16, and four spaces that carry another character.

</details>
