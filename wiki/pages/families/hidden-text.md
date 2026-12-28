---
title: Hidden text in colors
order: 4
was: [hidden-books]
shows: Words written in colors, as whole books or as short messages in the corner of a picture
summary: "Ten videos on the third channel spell out words in their colors. NEO and the five AZO videos are a whole book each, and DIFF is the Gettysburg Address. PORT says \"help me\", RUN \"Did you hear my song\" and NODE \"help song\"."
also: {disputed: "Third channel: text in colors"}
tags: [text in colors, found by the community, found by this project, first published by mnat, disputed author, method]
evidence:
  - analysis/widths-and-delock/text.py | turns the colors into text
  - analysis/widths-and-delock/check/corner_words.py | reads the words in PORT and RUN
  - analysis/widths-and-delock/check/node_song.py | reads the words in NODE
  - analysis/colour-text/scan.txt | the same test on every other video
  - analysis/diagrams-words/neo_letters.py | draws the letters of NEO
  - analysis/diagrams-words/port_letter.py | draws the letter from PORT
---
[[neo|NEO]], [[azo|AZO]] and [[diff|DIFF]] look like static at any row width, because their colors are text, one character in each frame. The black and white marks in the corners of [[port|PORT]], [[run|RUN]] and [[node|NODE]] spell short messages, with eight frames to a letter.

<span id="earlier-work"></span>The books, DIFF and the messages in PORT and RUN were first published by [[investigation#mnat|mnat]], on December 24, 2026; this project had read them separately on December 23. NODE's message was first read by NKC1982, in 2018.

No reading of the books before December 2026 is known. In April 2021 twig set out to count the colors in AZO and NEO, "to see if that might correspond with letter frequencies in different languages," and found that both use about the same number of color values. No later work on that idea was found. kingrodian had recorded NEO's exact frame count, which is also its number of characters, and the 16 by 16 grid on which the colors fall.

::family

## The books

| Video | Content | Full text, in bytes |
| --- | --- | --- |
| [[neo|NEO]] | *Pride and Prejudice*, Jane Austen. All 61 chapters | [717,614](/wiki/code/analysis/widths-and-delock/texts/neo.txt) |
| [[azo|AZO 0]] | *The Strange Case of Dr Jekyll and Mr Hyde*, Robert Louis Stevenson | [163,043](/wiki/code/analysis/widths-and-delock/texts/azo-0.txt) |
| [[azo|AZO 1]] | *A Discourse on Method*, René Descartes | [150,513](/wiki/code/analysis/widths-and-delock/texts/azo-1.txt) |
| [[azo|AZO 2]] | *Email 101*, a 1993 guide to email | [149,092](/wiki/code/analysis/widths-and-delock/texts/azo-2.txt) |
| [[azo|AZO 3]] | *Tom Sawyer, Detective*, Mark Twain | [144,788](/wiki/code/analysis/widths-and-delock/texts/azo-3.txt) |
| [[azo|AZO 4]] | *A Child's Garden of Verses*, Robert Louis Stevenson | [73,853](/wiki/code/analysis/widths-and-delock/texts/azo-4.txt) |
| [[diff|DIFF]] | Not a book: the start of the [Gettysburg Address](https://en.wikipedia.org/wiki/Gettysburg_Address), with some letters damaged | [1,024](/wiki/code/analysis/widths-and-delock/texts/diff.txt) |

The six books are [Project Gutenberg](https://en.wikipedia.org/wiki/Project_Gutenberg)'s free editions, with its opening notice and closing license, and each is complete, without unreadable characters. One frame holds one byte. A plain letter is one byte, whereas in AZO 0, 1 and 3 some characters, such as accented letters and curved quotation marks, take two or three.

## The short messages

Three earlier videos are pictures with a few words in the top left corner[@3, 4].

::image analysis/audit/short-messages.png | The three messages, drawn large by this project. Each letter stands under its eight marks, which are white for 1 and black for 0. In NODE "help" is at the start of the first row of the picture. The gray mark that opens "song" is the last pixel of the third row, and its letters follow at the start of the fourth

- [[port|PORT]], December 31, 2017: "help me" ([the corner of the picture](/wiki/file/analysis/widths-and-delock/pictures/port-message.png)).
- [[run|RUN]], January 5, 2018: "Did you hear my song" ([corner](/wiki/file/analysis/run-page/walk/message.png)).
- [[node|NODE]], January 23, 2018: "help song" ([corner](/wiki/file/analysis/widths-and-delock/pictures/node-message.png)).

::evidence analysis/audit/short_messages.py | reads the marks from the three corners and draws them

Which song is meant is unknown. RUN has [[run#chords|24 chords, very likely in one key]], and NODE has a melody.

## Evidence for each member <span id="how-we-know"></span>

All six readings are proven.

- <!--Proven-->[[neo|NEO]] matches Project Gutenberg's file of the book in every character[@1].
- <!--Proven-->[[azo|AZO]] does so in all five books.
- <!--Proven-->[[diff|DIFF]] is read in the same way as AZO. Of its 1,024 characters 977 are right, about 21 in 22[@2], and the speech is recognized without doubt.
- <!--Proven-->[[port|PORT]] has marks that read without an error.
- <!--Proven-->[[run|RUN]] has marks that do so too, by the same method.
- <!--Proven-->[[node|NODE]] has marks that do so as well[@4]. NKC1982's earlier reading assumed one mistake in the marks, which is not necessary.

The two groups use different methods, but both write one letter after another as its number, on the same channel, within five months.

## Method <span id="how-it-works"></span>

[[how-it-was-made#the-common-principle|Computers store each letter as a number]] from 0 to 255. In the books that number is split into two halves, and each half becomes the strength of one color. In NEO the first half is the red and the second is the green:

::image analysis/diagrams-words/neo-letters.png | The first frames of NEO, whose colors spell the beginning of "The Project Gutenberg EBook of Pride and Prejudice"

Compression has shifted the colors a little, so each is rounded to the nearest whole number. AZO and DIFF use blue where NEO uses green. One frame is one letter: NEO has 717,614 frames, and the book 717,614 characters.

AZO needs one more step. It was made at 25 frames a second and saved at 30, so every fifth letter or so is doubled: "The  Projeect Guutenbeerg". With the repeats removed the text is exact.

The method also explains earlier observations. In 3D the colors fall on [[azo#the-picture|a 16 by 16 grid]], because each half has only 16 possible values. NEO has almost no blue and AZO almost no green, because those channels are not used. The same 16 values are the level lines in [[video-scopes#lines-colours-that-are-text|a brightness graph of NEO]] that TaranLMG made in 2021.

The short messages use a simpler form. Each letter is eight black or white frames, its number in ones and zeros, and a gray frame separates it from the next. This is the first letter of "help me":

::image analysis/diagrams-words/port-letter.png | One letter of PORT, read from its 21st frame onward. PORT was also made at 25 frames a second and saved at 30, so every sixth frame is a repeat. The tiny specks are in the video

The steps from the video to the text are:

1. Take the average color of each frame.
2. Leave out the repeated frames, one in six, in AZO, DIFF, PORT, RUN and NODE. NEO has none.
3. In the books, divide red and the second color by 16 and round. The byte is 16 × the first + the second. In the short messages, read a gray frame as the start of a letter, and the next eight as ones (white) and zeros (black).
4. Look up each byte as text in the [UTF-8](https://en.wikipedia.org/wiki/UTF-8) code. The file in NEO uses the older code [Windows-1252](https://en.wikipedia.org/wiki/Windows-1252), which differs in its curly quotation marks.

A correct reading shows in the values before any word is recognized. The colors of NEO and AZO lie close to multiples of 16, where unrelated colors would miss them by 5.66 levels in the middle case.

::evidence analysis/widths-and-delock/text.txt | how far the colors lie from the steps, and how much of each text is words
::evidence analysis/disputed-pages/read_text.py | reads all of them from the video files

## Search for a further message <span id="is-there-a-message"></span>

No further message was found inside the books. Every character was compared with Project Gutenberg's own files, and no word is added, changed or missing[@1]. All six lack the last line break, and three of them lack one header line, "Character set encoding: ASCII", which another of Gutenberg's own downloads also leaves out. Any message in the books would therefore lie in the choice of them.

NEO's copy was last updated on March 10, 2018, seven weeks before the video.

::evidence analysis/widths-and-delock/compare_books.txt | the comparison, book by book

AZO 4 is a book of poems. [[poem|The poem]] of which the creator spoke is another, and very likely the text in FEND's sound.

DIFF holds the first 1,024 characters of the Gettysburg Address, stopping in the middle of a word. The 47 wrong letters look like damage from video compression. The values of its green channel are evenly spread, like random numbers, and no test found a link between them and the words.

No other video was found to be written in this way. The colors of 396 videos, joined series and pictures were read in the same way as the books, with repeated frames removed and woven pictures separated. Only seven give running text, namely NEO, the five AZO videos and DIFF[@5]. Text in another language, in cipher, or shorter than about 400 characters could have been missed. The test log describes [[test-log-colours#are-any-videos-colours-text-at-one-value-for-each-true-pixel|how this was tested]].

Tiny letters drawn in the pictures are a different method, known from [[golden#the-text|GOLDEN]] and [[harvest#the-sentence-about-art|HARVEST]]. [[test-log-pictures#does-any-other-picture-hold-tiny-writing-drawn-like-goldens-and-harvests|A search]] of the other pictures, PORT, RUN and NODE among them, found no further line[@6].

## Authorship <span id="who-made-them"></span>

These videos are from the [[third-channel|third channel]], whose authenticity is disputed. The text does not settle the question. It shows that whoever ran the channel hid readable content in it, by a method not found in the older videos. The accepted channels also hid text, but in [[text-in-sound|the sound]].

[[words-found|Hidden words and texts]] lists the words found on every channel, and the clues not yet read.
