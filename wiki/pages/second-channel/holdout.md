---
title: HOLDOUT
family: The end
tags: [still picture, text in the sound, computer file as sound, game file, the poem, sound used again, found by this project]
summary: "A black video of an hour and a half. Each second of its noise stands for one character, and together they spell the poem of FEND, FOND and MAX TEND, with two passages that those lack. The noises were very likely cut from an Unreal Engine file opened as sound. The last video of the channel has the same recording."
date: 2017-06-24
group: second
state: solved
shows: "Black. The noise spells a poem"
channel: "[[second-channel|Second channel]]"
length: "1:35:05"
sources: [HOLDOUT, RESET_STRANGE_YD]
evidence:
  - analysis/holdout-page/v3/claims.tsv | each statement of this page and how it was checked, December 25, 2026
  - analysis/fresh-reader/holdout3_by_hand.py | the whole text and the order of the blocks, read by a program written from an earlier version of this page alone
  - analysis/fresh-reader/holdout3_by_hand.txt | its results, with other settings and for RESET STRANGE YD
  - analysis/holdout-page/v3/draw.py | draws the single character and the two copies
  - analysis/holdout-page/v3/draw.txt | the figures behind both drawings
  - analysis/holdout-page/v2/two_copies.py | compares the sound with that of RESET STRANGE YD at seven places
  - analysis/holdout-page/v2/two_copies.txt | its results
  - analysis/holdout-page/v2/dither_drawing.py | draws the noise in the silent channel beside that of Audacity
  - analysis/holdout-source/dither.txt | the same noise compared with seven other kinds
  - analysis/holdout-source/CHECKS.txt | how the file behind the noises was found, with every mark and failure
  - analysis/holdout-source/match_candidate.py | tests whether any given file is that file
  - analysis/holdout-source/coordinator_check.txt | a second check, on Blueprints and on other files
  - analysis/holdout-page/read_holdout.py | the program described on this page
  - analysis/holdout-page/holdout.txt | what it prints for HOLDOUT
  - analysis/holdout-page/reset-strange-yd.txt | what it prints for RESET STRANGE YD
  - analysis/holdout-page/example.py | the worked example, and the count of what tests the reading
  - analysis/holdout-page/example.txt | its results
  - analysis/fresh-reader/holdout_by_hand.py | three words read a second time from the steps on this page
  - analysis/fresh-reader/holdout_by_hand.txt | its results
  - analysis/fresh-reader/holdout_by_hand_blocks.py | the whole text, the 23 blocks, their order and the rule of 250, repeated by separate code from the words of this page
  - analysis/fresh-reader/holdout_by_hand_blocks.txt | its results
  - analysis/holdout-page/marked.txt | the text as read, with the missing characters and the jumps marked
  - analysis/holdout-page/join_order.txt | the order of the 23 blocks
  - analysis/holdout-page/CHECKS-blocks.txt | the rule of 250 stored characters: plan, marks and results
  - analysis/holdout-page/blocks_rule.py | tries 2,400 settings of the rule
  - analysis/holdout-page/blocks_rule.txt | its results
  - analysis/holdout-page/blocks_rule2.txt | the rule with its setting fixed, against 100,000 random texts
  - analysis/holdout-page/blocks_rule3.txt | how far the borders fix the places of the commas and periods
  - analysis/holdout-page/rebuild_holdout.py | writes the text of HOLDOUT from the poem and the rule
  - analysis/holdout-page/rebuild_holdout.txt | what it prints, compared with the reading of the sound
  - analysis/holdout-page/make_blocks.py | makes the two drawings of the blocks
  - analysis/holdout-page/lead_check.txt | a second program on the order of the blocks
  - analysis/holdout-page/CHECKS-source.txt | the tests of where the noises come from, with their marks and failures
  - analysis/holdout-page/one_cut.txt | the start of all 34 noises on one unbroken cut
  - analysis/holdout-page/edge_check.txt | the start of each noise, measured from the sound
  - analysis/holdout-page/sorts.txt | the kinds of noise in the order of the cut
  - analysis/holdout-page/join_group.txt | whether the wave runs on from one noise to the next
  - analysis/holdout-page/coordinator_check.txt | a second program on the join of the waves
  - analysis/holdout-page/four_capitals.txt | the capitals B, S, H and F by their place in the cut
  - analysis/holdout-page/reading.txt | the comparison with the reading of the alphabet
  - analysis/holdout-page/overlap.txt | the search for shared stretches
  - analysis/holdout-page/make.py | makes the pictures and short sounds
  - analysis/holdout-page/make_run.py | makes the two pictures and the sound of the last part on the noises
  - analysis/holdout-file/lead_check.txt | an earlier, separate program, with the test against shuffled poems
  - analysis/holdout-file/CHECKS.txt | the first study, step by step, with its failed tests
  - analysis/holdout-file/letters.txt | how alike the copies of each noise are
  - analysis/second-pages/measure.txt | the file, its colors and its sound, measured
  - analysis/second-pages/sounds2.txt | the comparison with RESET STRANGE YD
---
HOLDOUT is a black video of 1 hour, 35 minutes and 5 seconds, posted on June 24, 2017. Its sound is a harsh noise that changes once a second. Each second stands for one character, and together they spell [[poem|a poem]] of 19 lines, almost eight times over.

The poem was already known from three videos of 2016, [[fend|FEND]], [[fond|FOND]] and [[max-tend|MAX TEND]], called the earlier videos here. They store it in another way, as heights of a wave. HOLDOUT adds two passages that they lack. [[reset-strange-yd|RESET STRANGE YD]], the last video of the channel, has [the same recording](#the-same-sound-twice).

::video one-offs/holdout

::sound analysis/holdout-page/first-30-seconds.mp3 | The first 30 seconds, made quieter. They spell "By the swing of the square man"

## Summary of results <span id="certainty"></span>

| Statement | Main evidence | Certainty |
| --- | --- | --- |
| Each second stands for one character, and the text [is the poem](#the-poem-in-the-noise) | [533 of 533 test places](#what-comes-from-the-known-poem) have the right character[@2] | Proven, except four capitals. A program [without the poem](#blind-solver) reads 97.5% of the characters in the same way[@41] |
| The sound consists of [23 blocks](#missing-characters), played out of order | One order joins all 22 borders[@3] | Proven |
| The blocks were numbered files, joined in the order of their names | The order is that of the numbers sorted as text | Very likely[@3] |
| Each file held [250 characters](#files-of-250-characters) of the text, line ends and punctuation included | The rule gives all 23 borders[@4] | Very likely. A control with random texts did not meet [its criterion](#files-of-250-characters) |
| The noises were [cut one after another from one long sound](#what-the-noises-are), in the order a to z, then A to Z | The wave runs on from each noise to the next[@5] | Proven. The [[test-log-files#in-what-order-were-holdouts-noises-cut-and-from-what|first test of the wave]] did not meet its criterion (5 of 10 pairs, 7 required). A second one, by another method and with a criterion set beforehand, did |
| The long sound is a computer file, [the search index of an Unreal Engine Blueprint](#the-file-behind-the-noises) | Two noises match a public file[@8] | Very likely. [A second check](#second-check) of the kind of file narrowly missed its criterion, and no later test has replaced it |
| It was [saved with the sound editor Audacity](#saved-with-audacity) | The faint noise that Audacity adds to silent stretches of a sound when it saves it[@9] | Very likely |
| HOLDOUT and RESET STRANGE YD have [one recording](#the-same-sound-twice) | [[words#term-match-correlation-or-likeness|Likeness]] of 0.989 or more at seven places[@10] | Proven |
| Which Blueprint it was, and why the last noise of each file is missing | | Unknown |

The words of certainty are [[how-this-project-works#degrees-of-certainty|defined on a page of their own]].

## Description of the video and its sound <span id="the-sound"></span><span id="description-of-the-sound"></span>

All 142,625 frames, at 25 a second, have the same color (0, 0, 0)[@11], so the picture holds nothing.

The sound has one channel. It lasts 1:31:35, and three and a half minutes of silence follow. The community's wiki noted that it seems to change only on whole seconds. A **piece**, from one change to the next, in fact lasts 1.000139 seconds[@1]. There are 5,495 pieces, and they are copies of only 34 different noises[@1].

::image analysis/holdout-page/first-30-seconds.png | The first 30 seconds, ten to a row, with the character of each. Height is pitch and brightness is loudness. Every space has the same pattern, and so has every t. The letters h and e look alike here, but their waves differ

The level lines near 1,250 and 2,500 Hz follow from the [5,000 values a second](#what-the-noises-are) of which the noises were made. The sound was once [[soundtracks#which-were-once-mp3s|stored as an MP3]]. ZUSCO_ [compared it to a pager](https://www.reddit.com/r/UnfavorableSemicircle/comments/6jbk9k/) on June 25, 2017[@12], and the community's wiki compares that of RESET STRANGE YD to a dial-up modem. ArchmageNydia noticed three "modes" in the latter. A [[test-log-sound#standard-signals-with-detectors-tried-on-real-recordings|search for modem, fax and similar signals]] found none[@13].

## The text <span id="the-poem-in-the-noise"></span>

> By the swing of the square man<br>
> the tide of the seawater<br>
> seeps beneath the hidden rock<br>
> In the murkiness a generation will soon arrive<br>
> Violet orange often<br>
> gives rise to the the blue moon of yesteryear<br>
> A day in a drop is an ocean in a monsoon<br>
> To generate clouds a storm becomes frightened<br>
> A synchronized system is well distilled<br>
> While truth is carefully allocated<br>
> Such is a message of a simple thing<br>
> A source of lost ancient wishes<br>
> The time of tommorow is the bed of tracks<br>
> Hidden best of all is the distortion in flesh<br>
> The aggregate is abrasive the **bureaucracy belated**<br>
> A time for new ages comes **at a cost and** wind of silence<br>
> For the lost past is a answer to hope<br>
> The future has penmanship<br>
> Ink of its work has already been split

One complete pass is called a **turn** here. It has 708 characters, spaces included[@4]. The spellings "tommorow", "the the" and "is a answer" are those of the sound. One line runs into the next without a space ("manthe tide"), except that a space stands between "penmanship" and "Ink". The line breaks above are those of the earlier videos.

<span id="differences-from-fend-fond-and-max-tend"></span>The two passages in bold are the only difference in wording from the earlier videos; [[poem#the-longer-version-in-holdout|the poem's page]] compares the versions. The earlier videos also have [[poem#doubtful-characters|another character at eight places]], four letters and four spaces, where this project had supplied the text from grammar. HOLDOUT has the supplied character at all eight.

No turn is heard whole, because one character is missing at 18 places, and at 4 others [the text jumps](#missing-characters). The text above is assembled from all turns. Each of its 708 places is heard 7 or 8 times, always with the same noise[@32]. From 8:11 to 47:31 the sound therefore repeats every 705.098 seconds, which is one turn less three missing characters. The next block has every character as it is heard.

<details class="data" markdown="1"><summary>The text as read, uncorrected, with the 18 missing characters and the 4 jumps marked</summary>

[x] marks a missing character x, and >> a jump to another place in the text. At 0:51:33, for example, "swin >> d" goes from "swing" in line 1 to the last letter of "belated" in line 15. Marks, line breaks and times are added by this project and are left out when pieces are counted: the o of the first "orange" is piece 137.

```
0:00  By the swing of the square man
the tide of the seawater
seeps beneath the hidden rock
In the murkiness a generation will soon arrive
Violet orange often
gives rise to the the blue moon of yesteryear
A day in a drop is an ocean in a monsoon
To gener[a]te clouds a storm becomes frightened
A synchronized system is well distilled
While truth is carefully allocated
Such is a message of a simple thing
A source of lost ancient wishes
The time of tommorow is the bed of tracks
Hidden best of all is  >> A synchronized system is well distilled
While truth is carefully allocated
Such is a message of a simple thing
A source of lost ancient wishes
The time of tommorow is the bed of tracks
Hidden best of all is the distortion in flesh
The aggregat[e] is abrasive the bureaucracy belated
A time for new ages comes at a cost and wind of silence
For the lost past is a answer to hope
The future has penmanship 
Ink of its work has already been split

0:15:08  By the swing of the square man
the tide of the [s]eawater
seeps beneath the hidden rock
In the murkiness a generation will soon arrive
Violet orange often
gives rise to the the blue moon of yesteryear
A day in a drop is an ocean in a monsoon
To generate clouds a storm becomes frightened
A synchro[n]ized system is well distilled
While truth is carefully allocated
Such is a message of a simple thing
A source of lost ancient wishes
The time of tommorow is the bed of tracks
Hidden best of all is the distortion in flesh
The aggregate is abrasiv[e] the bureaucracy belated
A time for new ages comes at a cost and wind of silence
For the lost past is a answer to hope
The future has penmanship 
Ink of its work has already been split

0:26:53  By the swing of the square man
the tide of the seawater
see[p]s beneath the hidden rock
In the murkiness a generation will soon arrive
Violet orange often
gives rise to the the blue moon of yesteryear
A day in a drop is an ocean in a monsoon
To generate clouds a storm becomes frightened
A synchronized system[ ]is well distilled
While truth is carefully allocated
Such is a message of a simple thing
A source of lost ancient wishes
The time of tommorow is the bed of tracks
Hidden best of all is the distortion in flesh
The aggregate is abrasive the burea[u]cracy belated
A time for new ages comes at a cost and wind of silence
For the lost past is a answer to hope
The future has penmanship 
Ink of its work has already been split

0:38:38  By the swing of the square man
the tide of the seawater
seeps beneath t[h]e hidden rock
In the murkiness a generation will soon arrive
Violet orange often
gives rise to the the blue moon of yesteryear
A day in a drop is an ocean in a monsoon
To generate clouds a storm becomes frightened
A synchronized system is well dis[t]illed
While truth is carefully allocated
Such is a message of a simple thing
A source of lost ancient wishes
The time of tommorow is the bed of tracks
Hidden best of all is the distortion in flesh
The aggregate is abrasive the bureaucracy belat >> he distortion in flesh
The aggregate is abrasive the bureaucracy belated
A time for new ages comes at a cost and wind of silence
For the lost past is a answer to hope
The future has penmanship 
Ink of its work has already been split

0:51:33  By the swin >> d
A time for new ages comes at a cost and wind of silence
For the lost past is a answer to hope
The future has penmanship 
Ink of its work has already been split

0:54:21  By the swing of the square man
the tide of the seawater
seeps beneath the hidden ro[c]k
In the murkiness a generation will soon arrive
Violet orange often
gives rise to the the blue moon of yesteryear
A day in a drop is an ocean in a monsoon
To generate clouds a storm becomes frightened
A synchronized system is well distilled
Whil[e] truth is carefully allocated
Such is a message of a simple thing
A source of lost ancient wishes
The time of tommorow is the bed of tracks
Hidden best of all is the distortion in flesh
The aggregate is abrasive the bureaucracy belated
A time fo >>  of the square man
the tide of the seawater
seeps beneath the hidden rock
In the murkiness a generation will soon arrive
Violet orange often
gives rise to the the blue moon of yesteryear
A day in a drop is an ocean in a monsoon
To generate clouds a[ ]storm becomes frightened
A synchronized system is well distilled
While truth is carefully allocated
Such is a message of a simple thing
A source of lost ancient wishes
The time of tommorow is the bed of tracks
Hidden best of all is the distorti[o]n in flesh
The aggregate is abrasive the bureaucracy belated
A time for new ages comes at a cost and wind of silence
For the lost past is a answer to hope
The future has penmanship 
Ink of its work has already been split

1:15:14  By the swing of the squ[a]re man
the tide of the seawater
seeps beneath the hidden rock
In the murkiness a generation will soon arrive
Violet orange often
gives rise to the the blue moon of yesteryear
A day in a drop is an ocean in a monsoon
To generate clouds a storm becom[e]s frightened
A synchronized system is well distilled
While truth is carefully allocated
Such is a message of a simple thing
A source of lost ancient wishes
The time of tommorow is the bed of tracks
Hidden best of all is the distortion in flesh
[T]he aggregate is abrasive the bureaucracy belated
A time for new ages comes at a cost and wind of silence
For the lost past is a answer to hope
The future has penmanship 
Ink of its work has already been split

1:26:59  By the swing of the square man
the [t]ide of the seawater
seeps beneath the hidden rock
In the murkiness a generation will soon arrive
Violet orange often
gives rise to the the blue moon of yesteryear
A day in a drop is an ocean in a monsoon
To generate clouds a storm becomes frightene
```
</details>

## From noise to letter <span id="example"></span><span id="from-noise-to-letter-an-example"></span>

Equal noises are first recognized by comparing their waves, without any text. The opening of the known poem then tells which character each noise stands for. With this **key** the rest of the sound is read. [[decoding#noise-1|Decoding, step by step]] carries this out on the real sound, with a control for each setting.

**The example is piece 734,** which belongs to a word that the earlier videos lack.

1. **Cut out the piece.** Piece *n* begins (*n* − 1) × 1.000139 seconds after the start of the sound, so piece 734 begins at 733.1 seconds, or 12:13.1. Use only its middle 0.9 seconds.
2. **Compare the piece with an example of each noise.** Move one wave a little to and fro along the other, and take the highest value. The best result is 0.974, with piece 61. Of the other 33 noises none exceeds 0.139[@14].
3. **Give the matching noise its character from the poem.** Write the first 100 characters, from "By the swing" to "In the murkiness ", under the first 100 pieces. Piece 61 thereby falls on the b of "beneath". Piece 734 is therefore a b.

::image analysis/holdout-page/v3/one-letter.png | Above: eight thousandths of a second of each piece. The same peaks return, with small damage by compression. Below: only the noise for b resembles piece 734

Pieces 735 to 744 are read in the same way as u, r, e, a, u, c, r, a, c and y. Each has a likeness of 0.927 to 0.988 to its own noise[@14]. The word is "bureaucracy".

::sound analysis/holdout-page/bureaucracy.mp3 | Pieces 734 to 744, made quieter: b, u, r, e, a, u, c, r, a, c, y

**The small movement in step 2 is necessary,** because the copies of a noise do not begin at exactly the calculated cut. Without it, the opening alone reads 2,900 pieces[@16] instead of 5,174[@15]. A movement of 0.27 thousandths of a second either way is enough for the full text[@17].

### The program <span id="reading-procedure"></span>

One program carries out these steps for the whole sound. It is given the first 100 characters of the poem and [ten phrases](#fold-every-setting-needed-to-repeat-the-reading-the-ten-phrases-a) of it, so that only the rest of its output is evidence. [Another program](#blind-solver) is given no word of the poem. It needs Python 3 with numpy, and [ffmpeg](https://ffmpeg.org) ([[repeat|how to run such a program]]). `python3 read_holdout.py` downloads the video from the Internet Archive (62 MB) and prints the text within about a minute.

::evidence analysis/holdout-page/read_holdout.py | the program, with a comment on each step
::evidence analysis/holdout-page/holdout.txt | what it prints

The key from the first 100 characters names 24 of the 34 noises and reads 5,174 of the 5,495 pieces[@15]. The other ten noises, for l, v, z and the capitals A, F, H, S, T, V and W, each take their character from one phrase of the known poem. In "a generation wi?? soon", for example, the noise is l.

<details class="data" markdown="1"><summary>How the reading can be repeated <span id="fold-every-setting-needed-to-repeat-the-reading-the-ten-phrases-a"></span></summary>

1. The sound is decoded from the beginning of the file at 11,025 samples (heights of the wave) a second. When ffmpeg jumps to a time in this file, which is in the format WebM, it can land 20 thousandths of a second beside it.
2. The start is the first sample above 0.2 of full height. In HOLDOUT it is the first sample of the file.
3. A piece has 44,106.129 samples at 44,100 a second, or 11,026.532 at 11,025. Piece *n* begins (*n* − 1) times this number after the start, rounded to a whole sample. The comparison begins 0.05 seconds later and lasts 0.9 seconds.
4. Each piece is compared with the first example of every noise met so far, moved by up to 20 samples either way. If no likeness reaches 0.8, the piece is a new noise. Otherwise it belongs to the best one.
5. The 100 characters of the key, without line ends and in two rows of 50, are:

```
By the swing of the square manthe tide of the seaw
aterseeps beneath the hidden rockIn the murkiness 
```

The noise that first occurs in the piece given here has the character named: 116 l (will), 128 v (arrive), 130 V (Violet), 194 A (A day in), 234 T (To generate), 289 z (synchronized), 317 W (While), 351 S (Such is), 458 H (Hidden best), 808 F (For the lost).

The expected result is 34 noises, a likeness of 0.925 or more to a piece's own noise and of 0.202 or less to any other[@1]. The most frequent character is the space, with 937 pieces, and the rarest is F, with 7[@33]. [The output](/wiki/file/analysis/holdout-page/holdout.txt) lists all 34 counts[@1]. The letters j and x and the other 17 capitals do not occur.

Read in parts of 240 pieces, the sound needs 0.3 GB of memory. At 44,100 samples a second equal noises fit [more closely](/wiki/file/analysis/fresh-reader/holdout_by_hand.txt), at 0.979 to 0.990.

::image analysis/holdout-page/bureaucracy.png | The whole word. White: 4.5 thousandths of a second of each piece. Orange: the noise with this letter in the first 100 pieces. Last panel, for comparison: the b laid on the noise for u

</details>

## Shares of the sound and of the earlier videos <span id="what-comes-from-the-known-poem"></span><span id="evidence-for-the-reading"></span><span id="certainty-of-the-characters"></span>

Of the 5,495 characters, 34 are assumed from the earlier videos, namely the first occurrence of each noise. The other 5,461 are read from the sound with the key so obtained[@1]. "Bureaucracy belated" and "at a cost and" come from the sound alone, except that the noise for the l in "belated" was named from "will soon". Line breaks, commas and periods come from the earlier videos alone, since they give no noise here.

<span id="evidence-that-does-not-use-the-poem"></span>**The noises are certain.** Every piece has a likeness of 0.925 or more to its own noise and of 0.202 or less to any other[@1], so that none is doubtful. That the row repeats one sequence of 708 shows, without use of the poem, a text or a similar code.

<span id="evidence-that-uses-the-poem"></span>**The characters are tested at the places that did not set the key.** The turns are copies of one text, so each of the 708 places is counted once[@2]:

| Places in one turn | Number | Role |
| --- | --- | --- |
| Opening, a noise for the first time | 24 | Assumed. They set the key[@32] |
| Opening, a noise that has occurred before | 76 | Test: none contradicts the key |
| Rest of the known poem, one of these 24 noises | 533 | Test: all have the poem's character, at eight places the one supplied from grammar |
| Rest of the known poem, first use of the other ten noises | 10 | Assumed, each from one phrase |
| Rest of the known poem, later uses of those ten | 30 | Test: all are right[@32] |
| Spaces after "the" in line 15 and after "penmanship" | 2 | Test: the earlier videos store a space there too |
| The two passages that the earlier videos lack | 33 | New |

Chance is excluded: when the words of the poem after "murkiness" are put into random order, at most 11.3% of the 533 characters agree in 200 trials[@2]. The expectation of a known poem cannot explain the new words, which the key from the opening alone prints as "bureaucracy be?ated" and "at a cost and".

**Four capitals are less certain.** B, S, H and F occur once in a turn, and "Bidden best" or "Nor the lost" would fit as well. Their places in the [long sound](#what-the-noises-are) support them independently: S and F [[test-log-files#in-what-order-were-holdouts-noises-cut-and-from-what|fit no other letter]] without a noise of its own, B only B or Y, and H only H or K[@18]. The other noises that occur once (q, V, z and W) are fixed by spelling.

<details class="data" markdown="1"><summary>First recognition of the text, and the reading without the poem <span id="fold-first-recognition-of-the-text-and-a-failed-test-without-the"></span></summary>

- The poem was not expected. The 34 noises had been listed without a text. One of them makes up 17.1% of the pieces, never stands beside itself[@35], and divides the rest into groups of 4.86 on average. With this noise as the space and a frequent group of three as "the", the groups gave words of the poem.
- <span id="blind-solver"></span>A program that is given three books, but no word of the poem, searches for the most English-like key. On 1,560 pieces that it had not been tried on, 97.5% of the characters agree with the reading above[@41], where 95% was required. "bureaucracy belated" and "at a cost and" are among them. The capitals B, I, V, A, T, W, S and H and the letters q and z come out wrong, 39 places in all. With the pieces in random order 2.1% agree[@41]. Of ten passages from other books, disguised in the same way, nine are solved and one is not.
- This was the third attempt. The first program put 53% of the letters into dictionary words, where 80% was required[@19], so that test was not passed. Its criterion could not be met: the published reading itself reaches 56.6%, because words run together at the line ends. The second, cruder program agreed at 73.4%. [[test-log-files#can-holdout-be-read-without-the-poem|The test log]] has all three.
- [[test-log-files#what-are-holdouts-one-second-pieces-and-do-they-hold-anything|The test log]] has the whole record, with a second program and a key learned from half of a turn.

</details>

## Missing characters and jumps <span id="missing-characters"></span><span id="breaks-in-the-text"></span>

The 18 missing characters and the 4 jumps make 22 breaks. A break is a missing character if the turn goes on after one more place, and a jump if it goes on elsewhere. The breaks stand 237 to 241 pieces apart, so that the sound consists of 23 **blocks** of about four minutes[@34].

**The blocks are out of order.** Each block except one has exactly one possible successor, which begins one character after its end[@34]. Put in this order and numbered from 0 to 22, the blocks have no jump, and exactly one character is missing at every one of the 22 joins[@3]. The remaining block is the last.

::image analysis/holdout-page/blocks.png | The 23 blocks. Above, as played; below, in the order of the text. Block 2 is played between 19 and 20. The four jumps are heard after blocks 1, 19, 2 and 22

**The order is that of names sorted as text.** The video plays the blocks in the order 0, 1, 10 to 19, 2, 20, 21, 22, 3 to 9. A computer that sorts names as text puts "10" before "2" in the same way. The sound was therefore very likely made as 23 numbered files, joined in the order of their names. This order fits all 22 joins. As played, 18 fit, and with files numbered from 1, 16 would; the best of 100,000 random orders has 7[@3]. mnat, [[investigation#mnat|a member of the community who works independently of this project]], [published the same order](https://github.com/MaheshNat/unfavorable-semicircle/blob/main/findings/findings.jsonl) on December 25, 2026 (entry `holdout_files_joined_in_alphabetical_order`), with the counts 22, 18 and 16[@21].

### Files of 250 characters

The length of the blocks follows from a rule. The text was stored with a line end after each of its 19 lines and with the 11 commas and periods of [[poem|the earlier videos]]. Commas stand after "drop", "While", "abrasive", "ages", "past" and "penmanship" (before its space), and periods after "frightened", "distilled", "thing", "wishes" and "split". The text was cut into files of 250 characters, these silent ones included, and the last noise of each file was lost.

File 0, for example, runs from "By the swing" to "To genera". Of its 250 stored characters seven are line ends, one is the comma after "drop", and the last, an a, is lost. This leaves 241, and the sound has 241 pieces before the first missing character, the a of "generate".

**A second program reverses the reading.** It takes the poem and this rule, and no sound, and [writes the text that should be heard](/wiki/file/analysis/holdout-page/rebuild_holdout.py), with its missing letters and jumps. All 5,495 characters agree with those read from the sound[@22].

Of 2,400 settings of the rule, only this one gives all 23 borders; the next best gives 13[@4]. The rule is not graded proven, because a control with random texts reached 18 borders where 15 were allowed[@31].

<details class="data" markdown="1"><summary>How the order of the blocks was tested, and what it leaves open <span id="fold-the-missing-characters-the-controls-what-the-borders-do-not"></span></summary>

::image analysis/holdout-page/blocks-rule.png | Where each file begins in the text, counted in heard characters, less 240 for each file before it. The rings are measured in the sound. The line is calculated from files of 250 stored characters

- The missing characters are, in the order played, a, e, s, n, e, p, a space, u, h, t, c, e, a space, o, a, e, T and t. They form no words.
- With the setting fixed, 100,000 texts with 30 silent characters at random places give 19 borders at most[@23]. When only the 11 marks are moved to random places, none of 100,000 gives all 23[@24], so the marks were very likely in the stored text. With all settings open, the best of 1,000 random texts reached 18 borders, where the criterion had been 15 at most[@31].
- The borders fix that a turn has 738 stored characters, 30 of them silent: without any one of the 30, at most 2 borders remain. They do not fix the place of a single mark, which could mostly stand tens of characters away.
- The 23 files hold 5,750 stored characters[@37], that is 7 turns and 584 more. They stop inside line 16 at "A time for", at the end of file 22, which is played up to 1:03:40. The video itself ends with file 9.
- The order was seen while the breaks were being listed and had not been predicted. A second program then used a rule fixed beforehand: block *k* begins at character 240 × *k*, give or take three. All 23 blocks fit, against 2 in the order as played and 8 in the best of 100,000 random orders[@20].
- The test log has [[test-log-files#why-do-holdouts-23-blocks-differ-in-length|the 2,400 settings and the controls]], and the folder of this page the [plan with its results](/wiki/file/analysis/holdout-page/CHECKS-blocks.txt).

</details>

## Origin of the noises <span id="what-the-noises-are"></span>

The noises are slices of one long sound: first that for a, then that for b, and so on to z, then A to Z, then very likely the space. HOLDOUT uses 34 of these 53 characters. A noise therefore depends only on the place of its letter in this list.

::sound analysis/holdout-page/run-a-to-i.mp3 | The noises for a to i in this order: nine seconds of the long sound, assembled by this project and made quieter. The video does not have them in this order

Two measurements show it:

1. **The wave runs on.** For 26 pairs of neighbors in the list both noises are heard. Of 400 other starting points inside the other noises, only 12% on average continue the wave as well as the true neighbor, where chance gives 50% and the criterion set beforehand was 33% at most[@5].
2. **The clock runs on.** Every noise was made from exactly 5,000 values a second. In all 34 noises the first value falls where an unbroken cut requires, to within 0.26 of a sample, where the values are 8.8 samples apart. In 10,000 random orders at most 8 noises agree[@6].

::image analysis/holdout-page/join.png | The last three thousandths of a second of the noise for o (white), followed by the first three of another noise (orange). Above, p continues the wave. Below, e does not: the wave jumps at the blue line

<details class="data" markdown="1"><summary>How the noises were assigned to the characters <span id="fold-the-three-kinds-of-noise-the-order-of-the-list-and-the-lengt"></span></summary>

- <span id="kinds-of-noise"></span>The values go in groups of four, that is two pairs, and either pair can be quiet, with values close to zero. A quiet pair belongs to [a silent channel](#saved-with-audacity); why a channel is silent is unknown. The picture below shows for each character whether no pair, one pair or both are quiet. In the order of the list these three kinds form five unbroken stretches; none of 100,000 random orders has fewer than nine[@25]. The order was already known when this was counted.

::image analysis/holdout-page/one-run.png | The list, row by row, colored by the kind of noise. Gray characters are not heard, so the change after F lies at G or H

- The order is not that of the computer code ASCII, in which the space and the capitals come first. Commas, periods and line ends were very likely not in the list, which would explain why they give no noise.
- The place of the space fits the number 52, directly after Z, where a is 0. It would also fit −11, 12, 55, 95, 115 and 118 of the numbers from −20 to 120[@36]. Z is not heard, so that the wave cannot be tested there.
- A slice is 44,106 samples long, or 44,107 for f, m, s and y, as an even length of 44,106.16 gives when it is cut at whole samples. The slices were joined at 44,100 samples a second or a multiple of it.
- The test log has [[test-log-files#in-what-order-were-holdouts-noises-cut-and-from-what|the second program, the planted case, the failed tests and the search for shared stretches]], and the folder of this page [every limit in the order in which it was set](/wiki/file/analysis/holdout-page/CHECKS-source.txt).

</details>

### The file behind the noises

The long sound is a computer file [[audio-composites#how-a-file-becomes-sound|opened as sound]]: each **byte** of the file, a number from 0 to 255, became one height of the wave. The file very likely holds the search index of a **[Blueprint](https://dev.epicgames.com/documentation/en-us/unreal-engine/blueprints-visual-scripting-in-unreal-engine)**. In the game engine [Unreal Engine 4](https://en.wikipedia.org/wiki/Unreal_Engine) this is a program drawn as boxes and lines, and the index is a list of its texts.

::image analysis/holdout-source/points-and-package.png | Above: the two channels of the long sound as read back by this project. Gray: characters that HOLDOUT does not use. Below: 270 bytes read from HOLDOUT (dots) on those of a public Blueprint (line)

**Two noises fit a public Blueprint at the distance that the alphabet requires.** The noises for l and n each match it at a likeness of 0.971[@8]; read backward, the best is 0.76. A steady tone in the noises [marks the speed](/wiki/file/analysis/holdout-source/CHECKS.txt) at which the Blueprint was played, 338.5 bytes to a slice. The letter n comes two slices after l, so the two places should lie 677 bytes apart, and they do. Because a Blueprint repeats many of its parts, both noises fit at this distance (0.95 or more) in 40 places, and at any other distance up to 3,000 bytes in 2 at most[@7].

<span id="second-check"></span>Other parts of the noises were compared with files of the same kind. [[test-log-files#which-file-was-holdout-cut-from|A second check]] searched for 46 other stretches of them in six Blueprints. In each Blueprint 26 to 33% were found, against 2% at most read backward and none in five files of other kinds[@28]. The criterion, a third in every Blueprint, was narrowly missed. The kind of file is therefore graded very likely, and not proven.

**Three names can be read.** Single letters cannot, because each byte is wrong by about 10 units. Of whole known names, three fit clearly better than any other: `EdGraphSchema_K2` and `Kismet.AllClasses.FunctionIcon`, which stand in many Blueprints, and `AddMovementInput`, a function that moves a figure in a game[@26]. The Blueprint therefore likely controls such a figure.

**Which Blueprint it is has not been found.** The best of 16 public ones with `AddMovementInput` agrees in 23% of its length, where 60% was required[@27]. Whether it is the one whose index is played in [[belt|⊕BELT]] and [[rate|⊕RATE]] [[test-log-files#is-the-blueprint-in-holdout-the-one-whose-index-is-played-in-belt-and-rate|could not be decided]].

### The program that saved the sound <span id="saved-with-audacity"></span>

Before it was cut, the sound was saved as an ordinary sound file with two channels, of which one or both are silent in most noises. A silent channel should contain only zeros. When Audacity saves a file with 16-bit numbers, it adds a faint random noise, called **[dither](https://en.wikipedia.org/wiki/Dither)**, so that the heights lie just above or just below zero. The test counts how often two heights, 2 to 10 places apart, are on different sides of zero:

::image analysis/holdout-page/v2/dither.png | Rings: measured in the silent channels of HOLDOUT. Orange: calculated from the published rule of Audacity. Gray: the nearest of seven other kinds of noise

All nine shares agree with Audacity's to within 0.010[@9]. Each of the seven other kinds misses at least one by 0.093 or more[@9]. Audacity is not graded proven here, as it is for [[locus#saved-with-audacity|LOCUS]], because the programs SoX and FFmpeg offer the same noise, though not by default.

The steps to the video were very likely these:

1. The Blueprint was opened as sound and saved as a sound file with two channels and 16-bit numbers.
2. That sound file was itself opened as if each byte were one height, at 5,000 bytes a second. A sound of about 1.5 seconds, if it had 44,100 heights a second, thereby came to fill 53.
3. An equalizer strengthened some pitches and weakened others, and the peaks were cut off.
4. The result was cut into slices of one second, one for each character of the list.

::sound analysis/holdout-source/reconstruction-four-times-slower.wav | Reconstruction by this project: the numbers behind the noises played as an ordinary sound, four times slower. It is a computer file, not a recording

<details class="data" markdown="1"><summary>How the file behind the noises was tested further <span id="fold-further-tests-of-the-file-and-of-the-dither-and-how-16-bit-n"></span></summary>

- Whether the Blueprint descends from the First Person template of the engine, as [[test-log-files#from-which-blueprint-does-the-index-in-belt-descend|that of ⊕BELT does]], is [[test-log-files#does-holdouts-blueprint-descend-from-the-first-person-template|undecided]]. One of its boxes fits best, but by too small a margin, and its place in the list [[test-log-files#does-the-order-of-the-template-explain-the-list-in-holdout|agrees with no public file]].
- The share of changed sides for neighboring heights, 80%, was known before the test of the dither and is not counted[@40]. Audacity's noise gives 78% for a sound saved once and 82% for one saved twice, so that the number of times is open. The [seven other kinds](/wiki/file/analysis/holdout-source/dither.txt) are five offered by SoX and two simple ones.
- Files of 24 and 32 bits, imitated by this project, were refused[@38], and [earlier](/wiki/file/analysis/holdout-file/CHECKS.txt) also VOX, IMA, A-law, mu-law and signed 8-bit values. The features for the earlier test were chosen after they had been seen in HOLDOUT.
- The likeness of 0.971 for l and n is that of numbers read back from the sound, after the change of the pitches by an equalizer had been measured and removed. The [short program](#check-this-page) leaves this out. It lays the wave of l, m and n directly on the file and finds the same place at a likeness of 0.67.
- The rate of 44,100 heights a second is an assumption; 48,000 is not excluded.
- The unbroken sound lasted at least 49 seconds, up to W, and very likely 53, up to the space. From a to F the bytes of the file follow one steady clock across all cuts; after F only the clock of the 5,000 values shows that the sound goes on.

A 16-bit number is stored as a low byte, which counts from 0 to 255, and a high byte, which counts how often the low one has passed 255. The noise for s shows both:

::image analysis/holdout-page/s-values.png | The noise for s, one dot for each group of four. Above, a low byte: from 0.26 to 0.31 seconds it climbs almost to the top, drops to 0 and climbs again. Below, its high byte, which avoids the middle, as that of small numbers does

</details>

## The copy in RESET STRANGE YD <span id="the-same-sound-twice"></span>

RESET STRANGE YD was posted on September 15, 2017, 83 days after HOLDOUT, and is equally black. The community's wiki noted that the two sounds are nearly the same, HOLDOUT being louder and one of them delayed by about 2,600 samples. Heraclitus Akimbo laid the two over each other on September 16, 2017, a day after the upload: "[It is surely the same audio, just processed differently](https://discord.com/channels/193619269794267137/193619269794267137/358643378595823616)."

Read by itself, RESET STRANGE YD gives the same 5,495 characters with the same breaks[@29]. The waves were compared at seven places from 0:00:10 to 1:30:50, for 20 seconds each, and have a likeness of 0.989 to 0.990[@10]. At all seven RESET STRANGE YD runs 72.6 milliseconds later, and HOLDOUT is 1.19 times as loud[@10]. The two are therefore one recording.

::image analysis/holdout-page/v3/two-copies.png | Eight thousandths of a second near 0:10. With the delay removed, the peaks coincide

After level and delay are corrected, a difference of about 2% of the power remains, or 14 to 15% of the height[@10]. Lossy compression, cut-off peaks or a second saving could cause it; a deliberate change cannot be excluded. [Ten seconds of both](/wiki/sound-viewer#one-offs/holdout&t=1000&s=10&f=0-8000|one-offs/reset-strange-yd&t=1000.07&s=10&f=0-8000|together) can be compared in the sound viewer.

The [short program below](#check-this-page) gives a likeness of 0.964 or more, because it moves the sounds only in steps of a quarter of a millisecond, and the true delay lies between two steps.

## Rival explanations

| Explanation | What it predicts | Result |
| --- | --- | --- |
| A chance pattern in noise | No exact repeats, and no agreement with a known text | [Excluded](#what-comes-from-the-known-poem) |
| A separate sound for each character | Neither wave nor clock runs on from one noise to the next | [Excluded](#what-the-noises-are) |
| One long noise made by a program, or [[unknown-voice|the reading of the alphabet]] in the channel's short videos | Wave and clock run on | Very likely excluded, because two noises match a [public file](#the-file-behind-the-noises) |
| Another file with the same index, such as the engine's own store of all Blueprints | The same bytes | Not excluded |
| Blocks placed out of order on purpose | Any order, this one included | Not excluded, but only the sorting of names predicts this order |

At normal speed the noises occur in no other of 581 soundtracks. [[test-log-soundtracks#do-other-soundtracks-spell-a-text-as-holdout-does|A second search]] found none that spells a text in this way[@30].

## What remains open

- The file from which the noises were cut, very likely a Blueprint.
- The reason why the earlier videos lack the two passages.
- The cause of the loss of the last noise in each of the 23 files.
- Whether the stored text went on after its 5,750th character, where file 22 ends.
- The reasons for using noise as an alphabet and for posting the sound twice.

## Discovery, date and name <span id="date-and-name"></span>

This project read the noise on December 24, 2026, one day after it had found the poem in the three earlier videos. The community's wiki, on a page without a date, had suspected "something else among the noise." mnat published the same reading in [an open repository](https://github.com/MaheshNat/unfavorable-semicircle) on December 25: 5,495 pieces, 34 noises and the same two added passages. jeevesthefourth posted a program that reads HOLDOUT on the community's Discord on December 25. mnat's list marks it as inherited from an earlier reading and proved again.

HOLDOUT was posted 22 days after [[bring|BRING]]. ShadowMorphyn, of the community, noted that a [holdout group](https://www.analytics-toolkit.com/glossary/holdout-group/) is a set of users kept out of an experiment. The [[answers|answers of 2022]], likely from the creator, do not mention the video.

<details class="data" markdown="1"><summary>Repetition of the reading from the words of this page</summary>

[A program](/wiki/file/analysis/fresh-reader/holdout3_by_hand.py) was written from an earlier version of this page alone ([output](/wiki/file/analysis/fresh-reader/holdout3_by_hand.txt)). With all settings it reads 5,495 of 5,495 characters as printed here, in HOLDOUT and in RESET STRANGE YD, and finds the same 22 breaks and the same order of the blocks[@39]. The movement of the wave then stood only in a folded block.

Without any movement and without the ten phrases it finds 98 noises instead of 34 and reads 2,900 characters[@39]. With the phrases, a movement of 1 sample of 11,025 a second gives 57 noises and 4,044 characters, one of 2 samples 36 and 5,466, and one of 3 samples 34 and all 5,495[@39].

[Another program](/wiki/file/analysis/fresh-reader/holdout_by_hand_blocks.txt), also written from the page, repeated the rule of 250 characters. The origin of the noises has not been repeated in this way.

</details>

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **The kind of file, December 26, 2026.** That the long sound is the search index of a Blueprint was graded proven, although the second check had missed its criterion. It is graded very likely until a further test, with a criterion set beforehand, has been passed.
- The spaces after "the" in line 15 and after "penmanship" were counted among the characters that the known poem lacks. The earlier videos store both, so that 33 characters are new and not 35.
- The delay of RESET STRANGE YD was given as 73 milliseconds. It is 72.6 when both files are decoded from their first sample.
- Until December 25, 2026, the page called the varying length of the blocks unexplained. Files of 250 stored characters explain it.
- Until December 24, 2026, it called the long sound unknown, and said that nine small letters lie 2 to 8 samples off one unbroken cut and that the capitals follow no such order. All 34 noises lie on the cut. The earlier programs had a wrong sign.

</details>
