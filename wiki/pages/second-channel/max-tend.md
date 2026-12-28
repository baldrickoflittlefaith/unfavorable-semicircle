---
title: MAX TEND
names: [maxtend, max tend malform]
family: Voices and songs
families: [text-in-sound]
tags: [still picture, speech, voice says letters or numbers, text in the sound, the poem, sound used again, spoken words]
summary: "A video that shows a still brown frame for 28 minutes. The voice spells FREEBIRD3, and the almost silent sound under and after it is text, including the poem."
date: 2016-07-14
group: second
state: partly solved
picture: "one still color"
shows: "Still brown. The voice spells FREEBIRD3"
channel: "[[second-channel|Second channel]]"
length: "27:45"
sources: [MAX_TEND, Google_Plus]
evidence:
  - analysis/mnat-round17/maxtend.txt | the search for a second voice
  - analysis/poem-page/facts.txt | the text in this copy, letter by letter
  - analysis/poem-page/sound_checks.txt | times, levels and the alphabet's spacing
  - analysis/text-pages/levels.txt | the resting level, measured again
  - analysis/voice-page/words.txt | the voice's characters, with times and scores
  - analysis/mnat-repo/words/voice.py | names the nine spoken characters without being given a text
  - analysis/mnat-repo/words/voice.txt | its output
  - analysis/mnat-repo/words/fond_max_webm.txt | MAX TEND laid over both channels of FOND 0
  - analysis/max-tend-quiet/quiet.txt | every jump in the offset, and the level of each stretch
---
MAX TEND is a single video of the second channel, posted on July 14, 2016. Its picture does not change. In the first 21 seconds [[unknown-voice|the usual voice]] spells FREEBIRD3. A much quieter sound, which runs under the voice and for 25 minutes after it, is a page of text and contains [[poem|the poem]].

::video one-offs/max-tend | [Original link](https://youtu.be/rc__oa08k4Q). The voice is at the start

The words of certainty are [[how-this-project-works#degrees-of-certainty|defined on a page of their own]].

| Statement | Certainty |
| --- | --- |
| The voice spells FREEBIRD3 | Proven. Each character fits at 0.98 to 1.00, and the next best at 0.81 at most |
| The quiet sound is a page of text with the poem, the same as in the right channel of [[fond|FOND]] | Proven. The likeness is 0.999, and the text can be read from this video alone |
| What FREEBIRD3 means | Unknown |

The frame is 50 pixels wide and 50 high. It has the scattered dark "fingerprint" pixels found in most videos, here eight, and one more that is outlined in white.

## The spelled word

The voice's characters were found by sliding [[unknown-voice#why-we-say-it-is-one-recording|the full reading of the alphabet]], recorded in other videos, along the sound. A score of 1 is identical, and the last column is the best score of any other character at that place[@1].

| Character | Time | Score | Next best |
| --- | --- | --- | --- |
| F | 1.0 s | 0.99 | 0.65 |
| R | 3.8 s | 0.98 | 0.75 |
| E | 6.4 s | 1.00 | 0.81 |
| E | 8.6 s | 0.99 | 0.81 |
| B | 10.7 s | 0.99 | 0.60 |
| I | 13.0 s | 0.98 | 0.58 |
| R | 15.1 s | 0.99 | 0.74 |
| D | 16.8 s | 0.99 | 0.68 |
| 3 | 19.6 s | 1.00 | 0.75 |

The times are where the matching piece of the reading begins; it includes a short silence before the letter. The sound viewer shows [the spelling](/wiki/sound-viewer#one-offs/max-tend&t=0&s=22&f=0-8000).

A second test uses single letters. For each of the 36 characters, three short clips of the [[first-channel|first channel]] in which only that character is spoken were laid on each of the nine sounds. [The program](/wiki/file/analysis/mnat-repo/words/voice.py) is given no text. All three sets give FREEBIRD3, with scores of 0.99 or 1.00. The best other character reaches 0.55 to 0.76[@2]. [mnat](https://github.com/MaheshNat/unfavorable-semicircle) published the same word on December 24, 2026, found by subtracting the quiet sound first; the community had heard it in July 2016.

The voice forms words in only a few videos, so this one also helped to confirm which sound is which character. [[delock]] spells "(I) am not H" in the same way. The meaning of FREEBIRD3 is unknown. The community's page calls it password-like. Hearthstone, the card game whose program is very likely played backward in [[lock|LOCK]], has [[references#hearthstone|a card called Freebird]].

## Text in the quiet part

After the voice, the sound seems silent. However, the wave rests at −0.33 on a scale from −1 to 1, far below the middle, and small pulses stand out from it. Read as [[text-in-sound|text played as sound]], at 100 characters a second, it holds four pages:

| Time | Page |
| --- | --- |
| 0:00.0 to 1:27.3 | [[fond#the-alphabet-page|Alphabet page]]. The voice speaks over its first 21 seconds |
| 1:27.3 to 21:45.2 | [[poem|The poem]] |
| 21:52.5 to 23:19.8 | Alphabet page |
| 24:31.3 to 25:58.6 | Alphabet page |

The rest is silent. The order and the times are those of the right channel of [[fond|FOND]], posted a month earlier, to within 0.04 seconds. [[test-log-sound#is-there-a-second-voice-in-max-tend|No second voice]] was found under the text; one at a hundredth of its loudness would have been noticed.

::sound analysis/max-tend-quiet/clip-1m00-amplified.mp3 | 1:00 to 1:50, made about 55 times louder. The bump at 27 seconds is where the poem's page begins

[The same sound in the sound viewer](/wiki/sound-viewer#one-offs/max-tend&t=60&s=20&f=0-4000); its volume control goes up to +40 dB.

The sound carries the same text as FOND, at 0.476 of the volume. The resting levels are −0.334 here and −0.696 in FOND, a ratio of 0.48. The pulses are smaller in the same proportion. The wave itself is also the same. Laid over the right channel of FOND 0, the sound has a [[words#term-match-correlation-or-likeness|likeness]] of 0.999 at five places between 1:40 and 20:15, and what remains after subtraction is 3 to 5% of the wave[@3]. With FOND's left channel the likeness is at most 0.05. MAX TEND runs 35 milliseconds apart from FOND throughout. N25_CT13 described the sound on November 9, 2024, as "[multiple audio clips almost identical to fend 2 and 5](https://discord.com/channels/193619269794267137/201593678899314688/1304863545615319112), the only difference being the 'freebird3' overlaid at the start and some lower DC offset." [mnat](https://github.com/MaheshNat/unfavorable-semicircle) published this on December 24, 2026, with details a day later ([findings.jsonl](https://github.com/MaheshNat/unfavorable-semicircle/blob/main/findings/findings.jsonl), entry `malform_fond_fend_three_way_freebird3`). mnat gives the volume as one third; that figure results when the single channel of MAX TEND is turned into two, which lowers it by the factor 0.707.

The text can be read from this video alone. With nothing from FEND or FOND averaged in, 532 of the poem's 570 letters and punctuation marks are as in the corrected text[@4]. Every other one is a neighboring character, except at the four places where [[poem#the-text-without-corrections|another character stands in all copies]]. [[poem-extraction#extraction-procedure|The procedure]] has a page of its own.

The quietness of the sound did not destroy the text. The poem page swings by 0.059 about its average here and by 0.130 in FEND 12. The typical error is 0.18 of a step between neighboring letters, against 0.16 in FEND 12.

### Earlier observations

- In July 2016 a commenter whose account is now deleted heard ["a very faint bumping"](https://www.reddit.com/r/UnfavorableSemicircle/comments/4sw0rn/) and suggested Morse.
- Heraclitus Akimbo heard on the day of its upload, July 14, 2016, that sound [goes on through the whole of MAX TEND](https://discord.com/channels/193619269794267137/193619269794267137/203277634858123265), and wrote hours later that it is "[the same heavily-offset sounds that were in FEND](https://discord.com/channels/193619269794267137/193619269794267137/203325236672856075)."
- Dom showed on June 7, 2021, that a peak one value long, compressed and slowed, [resembles the waves of MAX TEND](https://discord.com/channels/193619269794267137/201593678899314688/851514304480935976), and concluded that "[the underlying data in MAX_TEND is one-sample spikes](https://discord.com/channels/193619269794267137/201593678899314688/851514433754497045)."
- unfavorablist [saw in it](https://www.reddit.com/r/UnfavorableSemicircle/comments/4t2lhf/) "a variation of two of the patterns in the FEND series," which was correct.
- In November 2026 TheAmazingDoctorLOL heard "a Mic Bump" at 1:26, then faint noise and what sounded like footsteps. The bump is the change from the alphabet's page to the poem's at 1:27.3, where the offset moves from −0.341 to −0.329.

## The name <span id="the-name-came-first"></span>

"MAX_TEND" was posted on [[google-plus|Google+]] on March 15, 2016, four months before the video. On September 22 a new post there read "MAX_TENDMALFORM ...". [A post by thisiss](https://www.reddit.com/r/UnfavorableSemicircle/comments/5476vb/) shows that by September 23, the day [[recover|RECOVER]] was posted, the video had been renamed ♐MAX_TEND MALFORM.

The name could refer to [[theories#made-with-max|Max]], a program for making audio and video. No evidence for this was found in the video.
