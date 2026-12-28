---
title: What is this?
names: ["which videos should i watch first#five-videos", "videos to watch first#five-videos", "what to watch first#five-videos", "where to begin#five-videos", "who made these videos#state-of-knowledge", "who made it#state-of-knowledge", "who made them#state-of-knowledge", "who is behind it#state-of-knowledge", "who is behind unfavorable semicircle#state-of-knowledge", unfavorable semicircle, unfavourable semicircle, ufsc, what is unfavorable semicircle, introduction, about, getting started, faq, mystery, explanation, unfavorablesemicircle.com, "solved#state-of-knowledge", "is it solved#state-of-knowledge", "what does it mean#state-of-knowledge", "meaning#state-of-knowledge"]
tags: [interactive, start here]
order: 1
finds: [who made it, who made the videos, who made them, who is the creator, who is behind it, is it solved, was it solved, why was it made, who made this, creepy youtube channel, creepy youtube channel semicircle, weird youtube channel, weird videos, where do i start, start here, where to start]
summary: "About 182,000 videos, most of them a few seconds long, were posted on YouTube and Twitter between 2015 and 2017 without explanation. This page shows what they contain and states what is known and what is not."
sources: [README, UnfavorableSemicircle.com]
evidence:
  - analysis/one-story/totals.txt | how many videos were posted, are held and are lost, and how many clips have the voice
  - analysis/one-story/known.txt | how many of the 107 series and videos have a known source, sound and size
  - analysis/history-pages/claims.txt | the pace of the uploads
  - analysis/what-is-this-page/walk/frames_to_picture.py | draws the figure of LOCK from the video
  - analysis/what-is-this-page/walk/frames_to_picture.txt | its numbers
  - analysis/audit/lock_width.txt | how alike LOCK's frames are, so many frames apart
  - analysis/what-is-this-page/walk/sound_to_text.py | draws the figure of the word "moon" from the sound of FEND 12
  - analysis/what-is-this-page/walk/sound_to_text.txt | its numbers
  - analysis/what-is-this-page/walk/claims.tsv | the statements of this page, each with its support
---
Some of the videos flash: their whole picture changes color up to 30 times a second, which can harm people with photosensitive epilepsy. Some sounds are loud and harsh.

::video original-series@565612 | A short clip of February 2016 with one flat color, one black dot, and a male voice that says "8"

Unfavorable Semicircle is the name of [[first-channel|a YouTube channel]] that began to post very short videos in April 2015, without explanation, on average about four a minute during a run of uploads. The clip above is one of them. The name also stands for everything that the channel's unknown creator posted, under further accounts, until September 2017.

According to [[answers|the answers of 2022]], which are likely the creator's, the name was "designed to be weird/mysterious like Webdriver Torso", a test channel of YouTube. It "implies ½ of the picture is only ever seen"[@answers-5].

[[channels#totals|Together the accounts accepted as the creator's]] put about 182,000 videos online. Copies of 107,167 are **held**, which means saved for this wiki. The other 75,000 or so, nearly all of them clips of a few seconds, are lost[@1]. Many of the videos are pictures, sent one pixel at a time. "This project" is [[how-this-project-works|the work on this wiki]], done since December 2026 by its owner with an AI model, which wrote the programs and pages and made the measurements.

## A short clip and a long video

Nearly all of the videos are **short clips**. Most last two to five seconds and show one flat color with one or more tiny dots. In about 144,000 of them, of which 92,166 are held, a male voice says one letter or digit. All those held are cut from [[unknown-voice|one recording]][@unknown-voice-1]. A **series** is a set of videos posted under one title or in one run.

The **long videos** last up to nearly ten hours, and one of [[or|the OR videos]], which shows a still picture without sound, lasts eleven hours. A video consists of still pictures, called **frames**, here usually 30 a second. In most long videos each frame is another flat color with small dots, whose purpose is unknown. The example below is [[lock|LOCK]], of July 2015. Names in capitals are titles, given here without the sign ♐, for Sagittarius, with which most of them begin.

::video one-offs/lock | LOCK, a video of 27 minutes 24 seconds whose color changes 30 times a second

::sound analysis/lock-sound-page/walk/left.mp3 | Ten seconds of the left side of LOCK's sound, a harsh buzz, made quieter by this project. On this side the program files of two games, Hearthstone and Doom 3, are very likely played as if they were recordings. The right side is a low throbbing

## From frames to a picture <span id="pictures-one-pixel-at-a-time"></span>

In April 2016 the Reddit user Tomas F found that LOCK is a picture, sent one pixel in each frame, from left to right and row after row[@lock-3]. Such a picture, put together again, is called a [[composites|composite]]. Each of the 49,342 frames is reduced to its main color, and the dot is ignored[@2].

::image analysis/what-is-this-page/walk/frames-to-picture.png | Reconstruction of the picture in LOCK, drawn by this project. The orange frame marks the place of the six pixels. At the bottom the same pixels are laid out twice, in rows of a wrong length and of the right one, and shown twice as bright. The right length, 197.4, is an average, because some rows have 197 frames and others 198: the picture very likely had 250 pixels to a row, and [[true-sizes|about one in five was left out]] when the video was saved

The video does not state the length of a row, but [[composites#finding-the-width|it can be measured]]. The brightness of each frame was compared with that of the frame 60 later, 61 later, and so on up to 399, on a scale where 1 means identical and 0 unrelated. The score is 0.73 at 197 frames, whereas the median, the middle value of all distances, is 0.06[@lock-1]. Because random colors give no such peak, LOCK is proven to be a picture, a pale, swirling disc. What it represents is unknown.

In [[brill|BRILL]] and other series of short clips, each clip is one pixel.

## From a sound to a text

The sound of five of the 20 videos of [[fend|FEND]], a series of 2016, is a text, which is heard as faint clicks. It is read in three steps:

1. The sound is read as a list of numbers, the heights of its wave, here on a scale from 0 to 255 and with one height in every hundredth of a second.
2. The small changes made to the heights when the video was saved, here of about 1, are corrected by [[poem-extraction#extraction-procedure|a calculation]].
3. The text was stored with every number [[poem-extraction#three-places|three higher than usual]], so 3 is subtracted. Each result is replaced by the character for which it stands in the code by which computers store text, where m is 109, o is 111, n is 110 and a blank is 32.

::image analysis/what-is-this-page/walk/sound-to-text.png | The word "moon" in the sound of FEND 12, at 4:43, with one dot for each character, drawn by this project from the video. The heights are counted from that of a blank, taken as 32

::sound analysis/soundtracks-page/text.mp3 | FEND 12 from 4:40 to 4:50, with the word "moon", of which small loudspeakers reproduce only faint clicks

Each of the five videos holds the same [[poem|poem of 19 lines]], which this project read on December 23, 2026. mnat, a member of the community who works independently of this project, [[poem#publication-by-mnat|published it first]], on December 24. A program that is given none of its words reads 565 of its 570 letters and punctuation marks, from FEND 12 and two later videos[@poem-3]. The text is therefore proven, but its author is unknown.

## The accounts <span id="what-happened"></span>

| Account | Posted | Videos | Held |
| --- | --- | --- | --- |
| [[first-channel|First YouTube channel]] | April 2015 to February 2016 | 88,282 | 77,428[@3] |
| [[second-channel|Second YouTube channel]] | February 2016 to September 2017 | 321 | 320[@3] |
| [[twitter|Twitter account]] | March 2016 to February 2017 | At most 93,389 | 29,335[@3] |
| [[stabilitory-newing|Stabilitory Newing]], on YouTube | September 2016 to June 2017 | 82 | 82 |
| [[ot-channel|OT channel]], on YouTube | February 2016 to 2017 | 2 of its own, in December 2016 and June 2017, and copies of others | 2 |

- YouTube closed the first channel on February 25, 2016, [[history#attention|for breaking its rules]], and the second began within hours.
- On September 15, 2017, the second channel, Stabilitory Newing and the Twitter account [[reset-strange-yd#how-the-accounts-went|were deleted]], very likely by their owner.
- <span id="accepted"></span>The first channel's page at [[google-plus|Google+]], a social network, stayed open after the suspension. In March 2019 a list of real accounts was posted there, by [[channels#why-the-list-is-trusted|somebody who could log in to the first channel's account]][@third-channel-2]. The list names seven accounts: the five above, the page itself, and a Twitter account that was still silent. These seven are called **accepted** on this wiki, and all others **disputed** or copies.
- From November 2017 another Twitter account and a [[third-channel|third YouTube channel]] used the same names. These disputed accounts are neither on the list nor in the table. The evidence suggests that they were not made by the creator, but it does not settle the question. Videos posted after September 15, 2017 are not counted as the creator's on this wiki.

## Other contents

- **Texts.** The poem is also [[holdout#the-poem-in-the-noise|spelled in noises]] in HOLDOUT and RESET STRANGE YD[@poem-4], and very likely [[crem|read aloud]] in CREM[@poem-20]. [[harvest|HARVEST]]'s picture holds a sentence from Wikipedia's article on art[@harvest-5]. [[clean|CLEAN]]'s sound opens with "GREET" and then repeats "stabilitory" and "hold"[@clean-4, clean-9]. On the disputed third YouTube channel, six videos hold [[hidden-text|whole books]], one letter in each frame[@hidden-text-1]. All texts found are listed under [[words-found|every hidden word]].
- **Shapes.** Thirteen videos and series [[3d-composites|hold a shape in space]]: eleven a 3D model, and two flat sheets, MOTH and the dark bands of HARVEST. In eleven of the thirteen the color of a frame is a position: red gives the distance across, green the height and blue the nearness. [[slim#the-surface|SLIM]] and [[fond#in-3d|FOND]] work differently, which is explained on their pages. The frames of a further video, [[hull|HULL]], can be stacked into a solid.
- **Computer files.** In [[audio-composites|{count:files-as-sound|words} videos and series]], FEND and LOCK among them, the sound is a computer file played as if it were a recording[@audio-composites-1]. In FEND it is a text file. The identification as a file is proven for {count:files-proven|words} of the {count:files-as-sound|words} and very likely for the others.
- **Bars.** Stabilitory Newing shows 50 white bars that change height. [[stabilitory-newing#from-one-bar-to-a-picture|The heights of the third bar]], frame after frame, are the brightness of the pixels of a picture.

::cloud all/breadth@turn | The shape held by [[breadth|BREADTH]], a series of two videos, with one point for each frame, placed by its color. It is a dense ball inside two hollow ones. The three flat discs that cross it are not part of the 3D model, but [[breadth#the-mixed-first-part|were added by a change of colors]] in the first part of the video

## Five videos to begin with <span id="five-videos"></span>

- [[original-series|565612]], 4 seconds ([play](/wiki/original-series?video=565612)): one flat color, one black dot, and a male voice that says "8". The "8" is cut from [[unknown-voice|one recording]] of the alphabet and the digits, as in all such clips held (proven).
- [[lock|LOCK]], 27 minutes ([play](/viewer#one-offs/lock)): flat colors that change 30 times a second, over a harsh buzz. Each frame is one pixel of a picture (proven), a swirling disc whose subject is unknown.
- [[delock|DELOCK]], 3 minutes ([play](/viewer#one-offs/delock)): a white grid over a colored picture, with distorted music. The music is a dance record of 1922, and a voice spells "am not H" (both proven), after an "I" that is not proven.
- [[holdout|HOLDOUT]], 1 hour 35 minutes ([play](/viewer#one-offs/holdout)): a black screen and a noise that changes once a second. Each second stands for one character of [[poem|a poem of 19 lines]] (proven).
- [[breadth|BREADTH]], two videos of 7 hours ([play](/viewer#series/breadth-0)): plain colors without sound. Read as positions in space, the colors draw a ball inside two hollow balls (proven).

## State of knowledge <span id="what-is-known-and-what-is-not"></span><span id="solved"></span><span id="what-is-still-unknown"></span><span id="purpose"></span><span id="what-was-it-for"></span>

The counts are of [[compared|107 series and single videos]], disputed ones included. The [[original-series|original series]], the numbered clips of the first channel, is counted by its seasons, the runs in which it was posted. The words of certainty have [[how-this-project-works#degrees-of-certainty|fixed meanings]].

| Subject | Result | Basis |
| --- | --- | --- |
| Contents of the frames | What the frames hold, such as a picture or a 3D model, is proven for 47 of the 107 series and videos, likely for 13, possible for five and unknown for 41. Of one no copy exists[@4] | Most of them are pictures, ten are 3D models (the eleventh, FOND, is counted with the pictures, because it holds both), and three are texts in colors, all on disputed accounts. [[compared#contents-counted|The full count]] is given with the table of all series |
| Subjects of the pictures and shapes | Unknown for nearly all | No source picture or model itself has been found. [[composite-gallery#what-can-be-recognised|A few parts are recognized]], such as the sentence in HARVEST and [[harvest#the-reservoir|a reservoir in Quebec, seen from above]] |
| Sounds | Known in whole or in part for 76, not at all for 20. Ten are silent, and of one no copy exists[@4] | The voice, songs, texts and computer files. [[soundtracks|The list of soundtracks]], divided and judged by stricter rules, has 30 unexplained entries |
| Messages | None was found that explains the videos. That the spoken letters carry none is proven for five series on Twitter and open for YouTube | On Twitter [[posting-machine#random-numbers|a random number generator]] selected the letters. On YouTube they [[letters|behave in the same way]], but a well-encrypted message would too. [[words-found|The texts found]] do not explain the videos |
| Programs used | Mostly unknown. Proven are the 3D program Blender for BREADTH[@breadth-2], the sound editor Audacity for the sound of [[locus|LOCUS]][@locus-15], and Microsoft's .NET [[posting-machine#random-numbers|for the selection of the sounds]] in eight series on Twitter, namely the five with spoken letters (EL, RIA, LEE, NIL and POINT) and CAB, MUL and DEPTH[@posting-machine-6]. Blender is likely or very likely for ten other shapes | [[programs|Traces]] that these programs leave in their files |
| Purpose | Known only from one statement, which names a record number of uploads as the first goal and a mystery as the later one | The 2022 answers, [described below](#stated-purpose), whose author is likely the creator |
| Author | Unknown. This wiki does not investigate it | The 2022 answers say one person |

The Twitter account that was still silent when the list of 2019 named it posted for the first time in June 2022. It [[june-2022|called the videos]] "[outsider art](https://en.wikipedia.org/wiki/Outsider_art), some puzzle some arg" (an [alternate reality game](https://en.wikipedia.org/wiki/Alternate_reality_game))[@5] and [[answers|answered questions]] a week later.

<span id="stated-purpose"></span>According to the answers, the "original main goal was to upload the most number of YouTube videos ever (at least 1 million)". A secondary goal, to see whether people would watch something "truly weird and unknowable," "became the main goal"[@answers-5]. No test can confirm an intention, and the statement depends on whether the account is genuine. It likely belongs to the creator, because the list names it, but it could have been handed to somebody else. [[answers-tested|Thirteen of its statements]] agree with the videos in whole or in part, and for three no support was found. None of the thirteen required inside knowledge, and the list therefore remains the main evidence. It is supported by [[answers-tested#weight-of-the-evidence|five hidden things]], the poem among them, that the account named before anybody is known to have shown them. A stranger could have found all five in the videos, but would have had to keep silent about them. The account also [[had-the-originals|very likely had two pictures]], those of LOCK and BRILL, that were never public in full. That the lower part of BRILL's picture [[brill#the-version-of-2022|existed before 2022]] is only likely.

The method of composites, the main pictures and several sounds were found by the [[credits|community]], which has studied the videos since 2015. This project's own results have not been verified by anybody outside it unless a page says so.

## Further reading <span id="further-reading"></span><span id="read-next"></span>

| Interest | Page |
| --- | --- |
| The texts | [[poem|The poem]], and [[words-found|every hidden word]] |
| Videos and pictures | The [player](/viewer) for long videos, the [[clip-wall|wall of clips]] for short ones, the [[composite-gallery|gallery]] of pictures, and [[series|every series at a glance]] |
| The method, step by step | [[decoding|Five decodings]], then [[how-it-was-made|how the videos were made]] |
| The results | [[findings|The findings]], each with its certainty |
| The course of events | [[history|History]] and the [[timeline]] |
| The purpose | [[theories|Theories]] |
| Checking a result | [[repeat|Programs]] to run, [[downloading|the public files]], and the [[test-log|list of all tests]] |
| Helping | [[ledger#where-a-reader-could-help|What a reader could do]] |
| A term | [[words|Glossary]] |
