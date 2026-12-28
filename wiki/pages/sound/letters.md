---
title: The spoken letters and the search for a message
names: [spoken letters, spoken digits, letters and digits, hidden message in the letters]
order: 4
tags: [speech, voice says letters or numbers, chosen at random, short clips, found by the community, found by this project]
was: [random-letters, no-message]
summary: "In most of the short videos of Unfavorable Semicircle a voice says one letter or digit. No message has been found in these characters. In five series on Twitter a random number generator selected them, and how those on YouTube were selected is unknown."
sources: [Original_unnamed_series, "https://www.reddit.com/r/UnfavorableSemicircle/comments/475dyj/ | McSweepyPants on randomly selected sounds, February 23, 2016", "https://www.reddit.com/r/UnfavorableSemicircle/comments/47apxi/ | Reddit thread with the suggestion that the videos are randomly generated, February 24, 2016", "https://www.reddit.com/r/UnfavorableSemicircle/comments/48slsm/ | tomasfra's transcript and counts, March 2016", "https://www.reddit.com/r/UnfavorableSemicircle/comments/4k6bvd/ | Reddit thread on a Caesar cipher in N* BRILL, May 20, 2016"]
evidence:
  - analysis/original-series/letters.txt | the characters of every season, in the order of the file times
  - analysis/original-series/counts.csv | how often each sound occurs in each season
  - analysis/letters-page/draw.py | the counts and the pictures of this page
  - analysis/letters-page/numbers.txt | the counts, the repetitions, and the comparison of BRILL with NIL
  - analysis/letters-page/power.txt | how often a hidden English passage was found
  - analysis/video-order/neighbors.txt | the neighboring sounds in three orders
  - analysis/video-order/CHECKS.txt | the criteria for the tests in the combined order, written first, and the results
  - analysis/original-series-random/reuse_best.txt | sequences of characters that occur twice
  - analysis/hunt/creator/sweep.py | the main part of the cipher search
---

In most of the short videos of Unfavorable Semicircle [[unknown-voice|a voice]] says a single letter or digit. No message has been found in these characters. This applies to the [[original-series|original series]] of about 48,000 numbered videos, posted on YouTube from April 2015 to February 2016, and to [[brill|BRILL]], the long series that followed in February 2016, which has been searched much less.

For five later series on [[twitter|Twitter]] the question is settled. A random number generator selected their characters, so that the order of these holds no message. How the characters on YouTube were selected is unknown. They are used about equally often, as random selection would make them, but a text in a strong cipher, one that leaves no pattern in the characters, would look the same.

::video original-series@240261@alone | A video of the original series, posted on August 11, 2015, with a blue picture and the voice saying "E"

These are the first 100 sounds of season 2, the earliest videos with the voice, in groups of ten. The exact order of the videos is uncertain, and [[words#term-combined-order|the best available one]] is used here. An asterisk stands for a reading of the whole alphabet and the digits[@28]:

    5G3O7VTK6P OB*HK4NTSB X8B6Z1ARQS U8SKRFU3ZQ 5T0LSV0WC0
    5MZY5G0Y1Y X76CLT2QAA HO3MSVUQY2 85JV7X0DSX *FKZ6CZ9UW

| Statement | Certainty |
| --- | --- |
| A random number generator selected the characters of NIL, POINT, LEE, EL and RIA on Twitter | **Proven** |
| The characters of the original series and of BRILL are not, as a whole, English text, nor English text with each letter replaced by another | **Proven** |
| The original series contains no uninterrupted English passage of 40 or more letters under the simple ciphers tried, in the order searched | **Very likely** |
| The characters on YouTube are a text in a strong cipher | **Possible** |
| How the characters on YouTube were selected | **Unknown** |

The words of certainty are [[words#term-proven-very-likely-likely-possible-unknown|defined in the glossary]].

## Characters in the videos <span id="which-videos"></span>

The original series was posted in 26 separate runs, called seasons. They are numbered only to 25, because [[season-7|season 7]] has two parts, 7a and 7b. The voice is heard in 19 of the 26, and not all of these use the same sounds[@2, 3]:

| Series | Sounds used | Videos with the voice |
| --- | --- | --- |
| Seasons 3, 4, 5, 7b, 8, 11, 13, 14 and 16 | A to Z, 0 to 9 and the whole reading | 28,695 |
| Season 2 | The same without E | 150 |
| Seasons 6, 7a, 9 and 10 | 0 and 1 | 11,696 |
| [[season-17|Season 17]] | 0 to 9 | 5,367 |
| Seasons 18, 19, 24 and 25 | 3 to 9 different characters each | 23 |
| BRILL, videos held | A to Z, 0 to 9 and "A, B, C" | 29,257 |

The seasons of the first two lines are called the ten full seasons below. The seven seasons that the table does not list are silent or have other sounds. The characters were not identified by ear, but by [[unknown-voice|comparing each sound with the full recording]] from which all were cut.

The last hundred videos of BRILL were posted on [[second-channel|a second channel]]. The counts of BRILL below cover only the 29,158 videos held from the first[@3].

### The 37th sound <span id="the-37th-sound"></span>

Besides the 36 characters there is one more sound, written `*` in the transcripts of this wiki. In the ten full seasons it is the whole reading from A to 9, which lasts 67 seconds. In BRILL it is only the beginning, "A, B, C".

This sound is used about as often as any single character. The whole reading occurs 749 times, where an equal use of 37 sounds would give 780[@1]. "A, B, C" occurs 786 times on the first channel, where 788 are expected[@1, 3].

It has been taken for a sign that separates words, but it is too rare for this. On average 37.5 characters stand between two whole readings[@30].

## Frequency of the sounds <span id="every-sound-is-used-equally"></span>

In an ordinary text some letters are far more common than others, whereas the voice uses all of them about equally:

::image analysis/letters-page/counts.png | How often the voice says each letter in the ten full seasons (blue), and how often each occurs in the same number of letters from the novel *Pride and Prejudice* (orange). The blue bars are nearly level, whereas the orange ones range from almost nothing for Z to more than 2,500 for E

Random selection does not give exactly equal counts either. The last column therefore states how many of 100 random series are at least as uneven, measured by their [[words#term-chi-square|chi-square]]. A small number, such as 1, would speak against random selection[@1]:

| Series | <!--table-->Sounds | Expected of each | Rarest | Commonest | Random series as uneven |
| --- | --- | --- | --- | --- | --- |
| Ten full seasons | 37 | 780 | 724 | 854 | 12 of 100 |
| Season 17 | 10 | 537 | 493 | 582 | 36 of 100 |
| BRILL, first channel | 37 | 788 | 735 | 856 | 19 of 100 |
| NIL, on Twitter | 36 | 834 | 771 | 892 | 18 of 100 |

None of these counts is unusual for random selection. For an English text as long as the ten seasons, none of 5,000 random series was as uneven[@4].

This excludes ordinary English text. It also excludes every cipher that replaces each letter by a fixed other one, such as a [[words#term-caesar-shift|Caesar shift]], because the common letters would then be common under other names. A short text among many random characters would not be noticed. If 1,000 of the 28,845 characters were English, the count would show it in 97% of trials, but with 500 in only 19%[@16].

## Neighboring characters <span id="one-letter-says-nothing-about-the-next"></span>

In a language each letter also affects the next. In *Pride and Prejudice* H often follows T, and only U follows Q. In the videos every letter follows every other[@8]:

<div class="tiles big drawn" markdown="1">

::image analysis/video-order/pairs-clips.png | The voice: how often each letter (row) is followed by each other letter (column) in the ten full seasons. The squares range only from dark to medium blue, because every pair occurs, 8 to 36 times

::image analysis/video-order/pairs-english.png | *Pride and Prejudice*, with the same number of pairs and the same scale. White squares stand beside black ones: the commonest pair, TH, occurs 397 times, and 231 of the 676 pairs never occur

</div>

Longer sequences do not return either, as the words and phrases of a text would. In the ten full seasons, eight pairs of places have the same five sounds in a row, where chance gives six. No sequence of six or more occurs twice[@29].

Such tests depend on the order of the videos, which is not known exactly. They use the [[words#term-combined-order|combined order]], made from two records of the upload times, which is the best available.

One result is unusual. The pairs of neighboring sounds in the original series are slightly more uneven than expected, to a degree that only about 2 of 1,000 random orders reach[@8]. The criterion set beforehand for unrelated neighbors was more than 10 of 1,000, and was not met[@17]. The excess is about one pair in 170, and [[test-log-original#why-are-the-pairs-of-neighboring-sounds-uneven|its cause is unknown]]. Reading errors, repeated videos and unequal use of the sounds were excluded[@7]. BRILL does not show it, and it is one result among more than 20 tests. An accident is therefore the most likely explanation, although an error in the order of the videos remains possible.

## Characters and pictures <span id="no-link-to-the-colour-the-dot-or-the-title"></span>

The color of a video does not determine its character. BRILL and [[nil|NIL]] show nearly the same sequence of colors, with a correlation of 0.998 over the first 6,322 clips of NIL, where 1 is identical. Their characters are unrelated. At the same number they agree in 163 of 6,159 cases, where chance gives 171[@5].

::image analysis/letters-page/brill-nil.png | The videos numbered 1000 to 1009 of BRILL (above) and NIL (below), with the characters spoken in them. Both rows pass from nearly black to a middle gray at the same places, but at no number is the character the same

Within the original series, season 7 is a similar case. Its two parts begin with largely the same colors, but the voice says only 0 and 1 in the first and all characters in the second.

In the whole original series, [[test-log-letters#letters-against-color-dot-and-title|26,990 tests]] compared the characters with the color, the number in the title and the dot, a single dark pixel whose place differs from video to video. They found one relation: videos of season 9 with the same dot tend to have different characters[@9]. This is explained by [[missing-repeats|the absence of exact copies]], and not by a message.

The absence of a link does not show that the characters are random, because an ordinary message would have no link to the pictures either.

## Searches for a message <span id="the-search-for-a-message"></span>

A search with millions of attempts always finds something that looks like a word. Each result therefore has to be compared with what chance gives in as many attempts. No result in this table is clearly beyond chance:

| Search | Extent | Result | Expected by chance |
| --- | --- | --- | --- |
| [[test-log-letters#ciphers-and-reading-orders-in-the-original-letters|Simple ciphers]][@6] | 2,269,558 combinations of cipher and reading order | The best has no readable text | 0.94 results with as high a score |
| [[test-log-letters#dictionary-words-in-the-original-letters|English words]][@10] | 25,004 readings | 105 words of seven letters, none longer | 90 words |
| [[test-log-letters#anagrams-and-special-subsets|Anagrams]][@11] | Every group of 7 to 12 neighboring letters | 10 of seven letters, none longer | 10.6 of seven letters |
| [[test-log-letters#repeating-keys-and-links-between-nearby-letters|Repeating keys, and links between characters up to 3,000 places apart]][@12] | 100,044 tests | The strongest sign is weak | 0.35 signs as strong |
| [[test-log-letters#the-01-seasons-as-bits|Seasons 6, 9 and 10 read as computer data]][@13] | 23,781 tests and a count of words | 91 words of five letters | 99.5 words |
| [[test-log-letters#letters-in-the-straightened-layouts|Reading along, down and across the pictures]][@14] | 224 tests | 9 results that chance gives in under 5% of cases | 11 such results |
| [[test-log-letters#one-series-as-the-key-to-another|One series as the key to another]][@15] | 1,819,956 alignments | Best score 4.6, where more than 5.6 is required | No score above 5.6 |

A figure below 1 in the last column means that chance alone would not always give such a result. At 0.35 it does so in about one of three searches.

The 105 words, among them FERROUS and RAINBOW, include the same word found again in related reading orders. Their number can therefore differ from 90 more easily than that of independent finds. Read straight on, forward and backward, in the combined order, the ten full seasons contain seven words of five or more letters, where 5.5 are expected. The longest are RELAX, FRIZZ and LOGOFF[@26].

One further count is clearly above its expected value. Readings of every nth character gave 16 words of seven letters, where 6.3 are expected[@25]. Seven of the words were counted twice, however, and the probability of such an excess was not calculated.

The cipher search read the characters by upload, title, color and dot, forward and backward. It then shifted or multiplied them, subtracted each from its neighbor, or combined them with 44 keywords, such as LOCK and SAGITTARIUS, and their reversed forms[@27]. Each result was scored by its likeness to English.

The search for one series as a key also included BRILL, NIL and POINT. Its score states how far the combined characters depart from an even use, in [[words#term-standard-deviation|standard deviations]]. As a [[words#term-control|control]], a message of 1,470 letters was hidden in BRILL with NIL as its key. It scored 7.7 and would have been found, whereas a much shorter one could have been missed[@15].

### Length of a detectable message

To test the cipher search itself, passages of the novel were hidden among random characters. A passage of 40 letters was nearly always found, and one of 10 never[@16]:

| Length of the passage | <!--table-->Found in a season of 411 | Found in a season of 7,500 |
| --- | --- | --- |
| 20 letters | 54% | 39% |
| 30 letters | 91% | 85% |
| 40 letters | 98% | 98% |

These figures hold only for a cipher that was tried, in the correct order and without missing characters.

### Limits

- **Order.** The searches for ciphers, for dictionary words and for one series as a key used the times of the saved files alone. In seasons 3 to 14 the combined order gives 41 to 57% of the videos another successor[@20]. Only the words read straight on were counted again in it.
- **Missing videos.** Videos are [[original-series#missing-videos|missing from the series]] at unknown places, which would interrupt a text and damage data.
- **BRILL.** The searches for ciphers, words, anagrams and repeating keys did not include it.
- **Short texts and strong ciphers.** Single words cannot be told from chance, and a strong cipher cannot be recognized.

## Random selection or a cipher <span id="why-random-picks-and-not-a-good-cipher"></span>

The tests described so far cannot distinguish random selection from a strong cipher, because both give characters without a pattern. NIL shows how little such tests reveal. Every one of its characters is fixed by a calculation, and [[test-log-letters#do-nils-letters-hold-a-text-in-a-fixed-public-form|all tests of their order]] nevertheless passed them as random[@22].

### Twitter

The question was settled for NIL, POINT, LEE, EL and RIA when the generator was found. It is [[test-log-letters#did-a-random-number-generator-pick-the-characters-of-nil-point-lee-el-and-ria|`Random`, part of Microsoft's .NET]]. Started once for each series, it gives 45,073 of the 45,074 characters compared, in their order[@18]. The exception is the first video of RIA, number 0, in which the voice says "Q". EL and RIA were drawn from 37 files instead of 36, and the generator selects the additional file there.

One saved clip of NIL differs as well. NIL 1 says "F", whereas the transcript of 2016, which was used for the comparison, has "5", as the generator does[@32]. The [[april-10|April 10 series]], also on Twitter, has the same characters as the beginning of NIL.

A single starting number determines all the characters of a series, which leaves no room for a message. [[posting-machine#random-numbers|The article on the posting script]] explains the calculation and gives the figures for each series.

### YouTube

One observation favors random selection for the original series and BRILL. The 37th sound is used about as often as each character, as it would be if a script selected from a folder of 37 sound files. An encrypted text has no evident reason to include the whole alphabet, or "A, B, C", as often as a letter. EL and RIA were in fact drawn from 37 files. The additional one is likely the whole reading, although no saved clip plays it[@18].

No generator has been identified, however. For the original series, [[test-log-letters#did-a-common-generator-from-any-seed-pick-the-letters-or-titles-of-the-original-series|all 2,147,483,648 starting numbers]] of the .NET generator were tried, and seven simpler generators. The longest agreement was 15 videos, no more than chance gives in so many attempts, where 25 were required[@19]. The search covers only certain ways of using a generator, and does not exclude one. For BRILL [[test-log-letters#did-one-running-generator-pick-brills-letters-or-the-original-series|only simple forms were tested]], without success, which says little about that series[@24].

A generator that reproduces the characters would settle the question, as it did on Twitter. So would a key that turns them into a readable text.

## Earlier work

Members of the community began to write down the characters in February 2016. On February 22 yohan12 [reported having begun a transcript of the spoken zeros and ones](https://www.reddit.com/r/UnfavorableSemicircle/comments/46zwat/), and the same thread names bruccoli as working on another. On February 25 BarnardsLoop [noticed the "A, B, C" in BRILL](https://www.reddit.com/r/UnfavorableSemicircle/comments/47hyk8/). In the same thread ForgedArtificer remarked that these letters begin the alphabet, and TheAmazombie proposed that they separate words.

The idea of random selection is slightly older. On February 20 State_ [called the videos "most likely randomly generated"](https://www.reddit.com/r/UnfavorableSemicircle/comments/46jqn3/), without mentioning the characters. McSweepyPants [wrote on February 23](https://www.reddit.com/r/UnfavorableSemicircle/comments/475dyj/) that every video has "a randomly selected audio snippet" from the recording of the alphabet. The next day br0ken1128 [suggested that the videos are "randomly generated"](https://www.reddit.com/r/UnfavorableSemicircle/comments/47apxi/) from sets of sounds, colors and other parts. On February 26, as [[posting-machine|the article on the posting script]] reports, Fiddlerblue [suggested for BRILL](https://www.reddit.com/r/UnfavorableSemicircle/comments/47rsc9/) a program that would "apply audio file at random from folder X".

On March 3 tomasfra [published a transcript made with the help of a computer](https://www.reddit.com/r/UnfavorableSemicircle/comments/48slsm/). PM_YOUR_TAHM_R34 proposed there to count the characters as a test of randomness, and tomasfra published counts on March 6. The next day they noted that 0 and 1 are especially common only outside BRILL. Ganglebot took the silent videos and the "A, B, C" for punctuation, and wrote in the same thread on April 28 that the attempts at decoding had been unsuccessful.

In May the Caesar shift was tried. Ufsc_is_creepy [applied it to NIL](https://www.reddit.com/r/UnfavorableSemicircle/comments/4jnn98/) on May 16. On May 20 hrnnnn asked about it for [[n-brill|N* BRILL]], a video that replays the start of BRILL. tomasfra [answered that the characters are too evenly distributed for it](https://www.reddit.com/r/UnfavorableSemicircle/comments/4k6bvd/), the argument used above.

Members of the community also counted the different sounds. In a thread of May 2, 2016, tomasfra [wrote that BRILL has 37](https://www.reddit.com/r/UnfavorableSemicircle/comments/4herux/), of which the additional one says "ABC". For the original series, Dom [reported on May 16, 2021](https://discord.com/channels/193619269794267137/266676732122103831/843305480180990032), that equal characters are identical "down to the bits", and counted 26 letters, ten digits, the whole reading and silence. On January 22, 2022, crackedMagnet [stated that seasons 1 to 8 use only 37 sound files](https://discord.com/channels/193619269794267137/193619269794267137/934300548646182922), which [[original-series#spoken-characters|holds with two exceptions]] from season 2 on. Season 1 is silent.

On December 25, 2026, this project identified the generator behind the five Twitter series. [mnat](https://github.com/MaheshNat/unfavorable-semicircle), a member of the community, had found before that a generator started from the clock made the titles of the April 10 series[@18]. This project made the searches described here in the same month.

<details class="data" markdown="1"><summary>Counts of the seasons with two characters, of POINT and of the novel</summary>

The columns are those of the table above[@1]. Where only two sounds are used, small differences between them are usual.

| Series | <!--table-->Sounds | Expected of each | Rarest | Commonest | Random series as uneven |
| --- | --- | --- | --- | --- | --- |
| Season 6 | 2 | 2,051 | 2,039 | 2,063 | 72 of 100 |
| Season 9 | 2 | 712 | 692 | 732 | 30 of 100 |
| Season 10 | 2 | 2,950 | 2,930 | 2,970 | 61 of 100 |
| POINT | 36 | 161 | 134 | 190 | 45 of 100 |

Season 7a has 270 videos with 0 or 1 and was not tested separately. In 20,174 letters of *Pride and Prejudice*, E occurs 2,547 times and Z 26 times.

</details>

<details class="data" markdown="1"><summary>The characters of the four shortest seasons</summary>

They are given in the combined order. The order of the file times differs in seasons 24 (C0J4TA) and 25 (8JSHM9L76)[@21]. The strings are too short for any of the tests.

| Season | Characters |
| --- | --- |
| 18 | KAI |
| 19 | SS4A8 |
| 24 | CJ04TA |
| 25 | 8JSH9ML76 |

</details>

<details class="data" markdown="1"><summary>Neighboring sounds in three orders of the videos, and in other series</summary>

The table covers 28,834 pairs of the 37 sounds in the ten full seasons. The random orders are 10,000 copies in which the sounds were shuffled within each season[@8].

| Order | <!--table-->Chi-square | Expected | Random orders as uneven |
| --- | --- | --- | --- |
| Combined | 1,451 | 1,296 | 2 of 1,000 |
| File times | 1,342 | 1,297 | 183 of 1,000 |
| Listed times | 1,298 | 1,297 | 486 of 1,000 |

- **Same sound twice.** In the combined order a sound follows itself 786 times, where 779 are expected. The whole reading follows itself 32 times instead of 19, which 5 of 1,000 random orders reach.
- **Distance.** The pairs of the 36 characters were also counted at distances of 1 to 200 places. Direct neighbors have the second most uneven pairs, and those 69 places apart the most uneven.
- **Seasons.** Seven seasons were also tested alone (3, 4, 5, 7b, 13, 14 and 16), and at least 71 of 1,000 random orders are as uneven as each of them. For season 16, whose order is the surest, 136 of 1,000 are. Without season 16, none of 2,000 random orders is as uneven as the other nine together, which fits an error in their order without proving one.
- **BRILL.** Its chi-square is 1,258, where 1,294 is expected, and its pattern is unrelated to that of the original series, with a correlation of 0.014[@7]. A shared pattern would have been found in 96% of artificial series.
- **Repetitions in other series.** A sound follows itself 758 times in BRILL (785 expected), 794 in NIL (820) and 157 in POINT (161)[@1].
- **Longer sequences.** As a control, half of season 16 was replaced by the characters of season 4 with 30% of them removed. The test then found 749 pairs of equal sequences of six, where chance gives 0.1[@29]. A list of characters used again in another season would therefore have been noticed. BRILL was not included.

</details>

<details class="data" markdown="1"><summary>Results of the searches that depend on the order of the videos</summary>

Five searches were repeated in the combined order[@17]. For the repeating keys, the anagrams and the seasons of 0 and 1, the table in the text gives the result in this order.

| Search | <!--table-->Order of the file times | Combined order |
| --- | --- | --- |
| Repeating keys: strongest result expected by chance | 1.6 times | 0.35 times |
| Links with color, dot and title: strongest of the first 3,975 tests expected by chance | 2 times | 0.8 times |
| Anagrams of seven letters | 9 (10.7 expected) | 10 (10.6 expected) |
| Anagrams of eight letters | 1 (1.9 expected) | 0 (1.9 expected) |
| Words of five or more letters, read straight on, forward and backward[@26] | 5 (5.1 expected) | 7 (5.5 expected) |
| Seasons 6, 9 and 10, words of five letters | 77 | 91 (99.5 expected) |

- **Dictionary words.** Besides the 25,004 readings of the table, 6,092 readings of every nth character, 21,816 with keywords and 732 in blocks were searched, together 53,644. No word of eight or more letters was found in any of them[@10].
- **Blocks.** The 732 readings in blocks gave 1,613 words of five letters, where 1,499 are expected, and four of seven letters, where 2.2 are expected. All four are the word RURALLY at the same place, because related readings repeat the same words[@33].
- **Every nth character.** The 16 words of seven letters are nine different ones, among them THROATS, JUMPING and EDIFICE, each from another reading. Seven of them were counted once in a single season and once more in all seasons together[@25].
- **Special selections.** About 25 selections of videos, such as those with black pictures, prime titles or a long pause before them, spell nothing[@11].
- **Pictures from characters.** If the characters are read as brightness, with the digits before the letters, characters at a fixed distance might resemble one another, as in the rows of a picture. Season 7 met the criterion for this, with a likeness 9.8 standard deviations above chance, where 4.5 were required. This came from its first 270 videos, which have only 0 and 1. Without them the score is 0.8[@15].
- **Two versions of 0 and 1.** In seasons 9 and 10 each of these sounds exists in two slightly different files. The version is unrelated to the character and changes in long runs, which [[test-log-letters#two-versions-of-the-0-and-1-sounds|fits a change in YouTube's processing]][@23].

</details>

<details class="data" markdown="1"><summary>Characters left out of the search for a random number generator</summary>

- **Seasons with only 0 and 1.** Their characters, in 11,696 videos, were not searched[@19].
- **Season 17.** Its digits were compared with the .NET generator, but not with the seven simpler ones[@31].
- **BRILL.** All starting numbers of the .NET generator were tried with 37 files, but mostly with the first held video as the beginning. The longest agreement was 10 videos, where 20 were required[@24].

</details>
