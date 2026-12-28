---
title: LOVE
tags: [moving picture, sound not explained, first published by mnat]
family: Pulses, lines and noise
summary: A damaged video whose picture stops after 22 seconds while the sound runs on to 1:50. The sound is two sounds added together, both very likely made far too loud, and one of them is likely music.
date: 2016-06-11
group: second
state: open
shows: "Pulsing white pixels, likely music"
channel: "[[second-channel|Second channel]]"
length: "1:50"
sources: [LOVE]
evidence:
  - analysis/love-sound/CHECKS.txt | the marks, written first, and what failed
  - analysis/love-sound/gain.txt | LOVE beside music made 10 to 1,000 times louder
  - analysis/love-sound/broken.txt | the silences and bursts, beside MP3s damaged on purpose
  - analysis/love-sound/lead_check.txt | the returns of the opening passage, found with a separate program
  - analysis/love-sound/TUNE-CHECKS.txt | the marks for the tune and the chords
  - analysis/mnat-repo/pictures/levels.txt | the heights at which the wave rests, for LOVE and five other videos
  - analysis/mnat-repo/pictures/love.txt | the sound taken apart into two
  - analysis/sound-pages/facts.txt | the picture and sound measured again from the saved file
  - analysis/sound-pages/facts.py | the script for that
  - analysis/sound-pages/draw.py | the drawings on this page
---
LOVE is a video of 1 minute 50 seconds, posted on June 11, 2016. White shapes on black change for 22 seconds, and then the picture ends while the sound goes on. The sound has one channel and is very loud and distorted.

::video one-offs/love | LOVE, a video whose picture stops after 22 seconds, in a [mirror](https://www.youtube.com/watch?v=Q20vJdocgwU)

::sound analysis/sound-pages/love.mp3 | The first 15 seconds of LOVE as they are, a fifth as loud, with a harsh sound

It appeared a week after [[fend]] ended, just before [[fond]] began.

## Picture

::image analysis/sound-pages/love.png | Twelve of the 664 frames, enlarged, with their times. The picture is 32 × 32 pixels

The file has 664 frames of 32 × 32 pixels, or 22.1 seconds. Fiddlerblue [reported the stop at 22 seconds](https://www.reddit.com/r/UnfavorableSemicircle/comments/4nmsfg/) in June 2016[@1], compared three of YouTube's formats and made a version with the full sound. piecat noticed there that the picture turns gray. Red, green and blue differ by 2 of 255 at most, so there is no color. At 1.3 seconds five frames are plain gray, and from 14.6 seconds 38 more. After that only parts of the picture return, as happens in a player when picture data is missing or damaged. Whether the damage was deliberate is unknown.

[[limit]] and [[lanyard]] also run out of picture before the sound ends. The community found the shapes of [[hull]] and [[lanyard]] similar; [[lanyard#other-periods|a comparison of the average pictures]] with LANYARD's found no shared shape.

From frame 73 to frame 435, or 2.4 to 14.5 seconds, the frames very likely show [[test-log-pictures#do-loves-pictures-come-from-one-source|one running scene]][@2], which likely begins at frame 43. This range was fixed only after four earlier steps had failed the test. Whether the first picture and the single frame 436 come from the same source is undecided.

## Sound <span id="very-likely-a-very-loud-song-in-a-damaged-mp3"></span>

In December 2026 ben's fractals exported an extremely loud sound as an MP3, and the result resembled these soundtracks. Lukidot suggested that LOVE was made in that way, from loud, broken music. The criteria for each test were written before the comparison sounds were made. The three claims have different [[how-this-project-works#degrees-of-certainty|degrees of certainty]].

| Claim | Measurement | Comparison | Certainty |
| --- | --- | --- | --- |
| It was an MP3 | MP3 stores sound in blocks of 576 samples. The edges of the blocks stand out by 30.3 times the usual variation[@3], at the same place in all three thirds of the file. This is the value for the middle of the file; a survey of all soundtracks used the stretch with the least silence and gives 32.8 | 6 was required. Music saved as MP3 passes in 19 of 20 cases, music never saved as MP3 in none | Proven |
| It was made far too loud | The wave jumps between two flat levels. In the undamaged blocks 1.1% of the samples lie between the levels[@4] | Music made 100 times louder gives 3.3 to 4.2%, and 1,000 times louder 0.8 to 2.5% | Very likely. The criterion as first written was not met |
| It is music | The opening passage returns twice, on a steady beat of about 70 a minute | See below | Likely. The criterion as first written was not met |

### Two sounds in one <span id="two-sounds"></span>

The soundtrack is proven to be the sum of two sounds, each very likely made so loud that it has only two heights. [mnat](https://github.com/MaheshNat/unfavorable-semicircle) published this on December 25, 2026, in [a list of findings](https://github.com/MaheshNat/unfavorable-semicircle/blob/61aed88/findings/findings.jsonl "Entry yt2_love_2bit_audio_split_and_cross_corpus_amplitude_lattice")[@8], and this project confirmed it. Where the wave is level it rests at four heights: −0.59, −0.41, −0.11 and 0.07, on a scale from −1 to 1[@5], whereas a single overloaded sound would have two. The first and third, and the second and fourth, are 0.48 apart, and each pair consists of neighbors 0.18 apart. A louder sound with a step of 0.48 and a quieter one with a step of 0.18 give these heights when they are added.

::image analysis/mnat-repo/pictures/love-layers.png | Separation of the wave into two sounds. The upper chart shows how often the wave rests at each height, where the narrow peak at 0 comes from the silences. The lower one shows three hundredths of a second of LOVE and the two sounds calculated from it by this project

The alternative explanation, that the smaller step is a ringing after each jump of the larger, is excluded, because the quieter sound is up for 21.4% of the time while the louder one is up, and for 21.6% while it is down[@6]. The two shares also change together from one quarter of a second to the next (0.81, where 1 is identical). The program `love_two_sounds.py` counts a height as reached only within narrower limits: 49% of the wave lies at the four heights, and the quieter sound is up for 13.4% and 12.4% of the time. The conclusion is the same.

::sound analysis/mnat-repo/pictures/love-louder-sound.mp3 | The louder sound alone, which is harsh, in the first 25 seconds, separated by this project
::sound analysis/mnat-repo/pictures/love-quieter-sound.mp3 | The quieter sound alone, the same 25 seconds. It consists of low bursts

The louder sound has the tune described [below](#return-of-the-opening-passage). The quieter sound has 89% of its power below 100 Hz. Its bursts repeat best after 0.80 to 0.82 seconds, or 73 to 75 a minute, which agrees with the 72 to 75 a minute that mnat gives. The [[words#term-match-correlation-or-likeness|likeness]] at this distance is only 0.21. Only 57% of the samples rest at one of the four heights. In the others, mostly damaged blocks, the last sure height was kept.

Criteria for the first part were set before the measurement. [[jalvinsach#the-sound|JALVINSACH]] is a sum of two overloaded sounds as well.

Two criteria were not met in their first form. The jumps between the levels were required to be even, with a spread of 0.2 at most. LOVE gives 0.82, and 0.138 when only the 56% of blocks without damage are counted, a correction made after the result was known. The test for a beat required 0.050 and gave 0.030; slow music used as a comparison barely passed it. The repeats were found afterward.

The MP3 is damaged. Eleven silences of about 0.1 to 0.3 seconds in the first 33 seconds all begin and end at nearly the same place in a block of 576 samples. Bursts of false tones fill 33% of the blocks. Changing random bytes in an MP3 gives similar bursts and gaps, though shorter ones. This accounts for the damage without showing whether it was deliberate.

Other soundtracks [[soundtracks#which-were-once-mp3s|carry traces of MP3]] too.

### Return of the opening passage

The first ten seconds were compared with every later moment. The best place is 1:08.3 with a likeness of 0.145, and 0:27.3 has 0.119[@7]. These scores are low because the sound is so distorted, but they stand 3.8 and 3.2 times the usual variation above the rest. Two programs found the same two places.

::image analysis/sound-pages/tune.png | The three appearances of the passage, and their average (bottom). Time runs across and pitch upward, and A3 is 220 Hz. The long line at A3 and the short falls onto it are in all three
::sound analysis/love-sound/love-cleaned.mp3 | LOVE as it is, followed by one passage cleaned by this project and by the average of its three appearances

### The tune <span id="what-can-be-made-out-of-the-tune"></span>

The notes were read separately in each of the three passes, and a note was kept only where at least two agree. All pitches are about a quarter of a semitone sharp of normal tuning.

| Time in the passage | Notes |
| --- | --- |
| 0 to 1 s | A quick rise, about F♯, G♯, A |
| 1 to 13 s | A long **A**. About every four beats a short fall lands on it again: roughly D♯, C♯, C, then A |
| 13 to 27 s | The held note moves up to **C♯**, with G♯ and C around it. This half is less clear |

Two passes agree in 78% of the half beats. When the passes are moved against each other, 47% is typical and 70% the highest. The fall slides between notes, which fits a voice or a bent string without identifying either.

The chords cannot be named. The passes agree more than chance would give, but only because the main note is the same. The other notes of each chord are too weak, so A major, F♯ minor and others fit about equally well. The low hum near F and E stays the same all through, so it is likely noise and not a bass line. The identity of the song is unknown, and so is whether anyone sings.

::sound analysis/love-sound/love-tune-as-tones.mp3 | The notes on which at least two passes agree, played as plain tones by this project. The gaps are where they disagree
::evidence analysis/love-sound/extract.txt | every note, bar by bar

### Slowed playback

Slowed some sixty times, to 1 hour 50, the sound has Morse-like bips throughout, as the community noted. A wave that jumps between two levels gives clicks when slowed so far. A [[test-log-sound#standard-signals-in-the-soundtracks|search for Morse]] in the soundtracks at normal speed found none, and neither did [[test-log-sound#standard-signals-with-detectors-tried-on-real-recordings|a second one]] at speeds from 1/16 to 4.

## MP3 label in a downloaded file <span id="an-mp3-label-inside-the-file"></span>

On September 14, 2017, unstable olding found the text `LAME3.99.5` in a copy of the file, the signature of a [popular MP3 encoder](http://lame.sourceforge.net/). It was suggested that the sound had been an MP3, that YouTube had added the label, or that MP3s were hidden in the file.

The sound was an MP3, as shown above, but this label is not evidence of it, because the copy held lacks the label. The MP3 in the screenshots is stereo and LOVE is mono, so the label likely came from the site used to download it.

::image LOVEtxt1.png | The label `LAME3.99.5` in the downloaded file
::image LOVEtxt2.png | The same label in another screenshot

## Crash in VLC <span id="it-crashes-vlc"></span>

Lukidot [recorded](https://github.com/ufscwiki/Unfavorable-Semicircle-Wiki/blob/master/docs/love.crash.mp4) the video crashing VLC 3.0.21 on Windows 8.1. A user with 3.0.22 on Linux could not reproduce it. The page [[exploits]] discusses such crashes.
