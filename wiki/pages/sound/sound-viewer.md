---
title: Sound viewer
finds: [spectrogram, spectrograms]
tags: [interactive]
order: 2
wide: true
summary: "The soundtracks held by this project, drawn as a spectrogram, as a wave, or as rows of pixels, and playable from any point. Two can be compared side by side."
sources: [Handshake, audio_composites]
evidence:
  - viewer/sounds.py | locates every piece of every soundtrack, and draws the long ones in advance
  - analysis/sound-viewer/check.py | measures the notable places
  - analysis/sound-viewer/check.txt | the results
---

::sounds

Much of what is known about these videos was found in their sound: [[audio-composites|pictures]], [[text-in-sound|text]], [[season-15-files|computer files]], a [[unknown-voice|recurring voice]] and a repeated signal called the [[handshake|handshake]]. The viewer holds the soundtrack of nearly every saved video, from clips of a few seconds to videos of more than nine hours.

A press on the picture plays from that point, and a drag across it selects a stretch. **Some of the soundtracks are loud and harsh.** The volume begins low, and a limiter holds down the loudest passages.


## Reading the picture

A **[spectrogram](https://en.wikipedia.org/wiki/Spectrogram)** is a picture of sound. Time runs from left to right, and pitch from low at the bottom to high at the top. Bright colors are loud and black is silent. A steady tone is a horizontal line, a click is a vertical line, and hiss is an even haze. Pitch is measured in hertz (Hz), the number of vibrations a second; a man's speaking voice lies mostly between 100 and 4,000 Hz. Loudness is measured in decibels (dB) below the loudest tone that a file can hold, so −20 dB is louder than −60 dB.

Below the spectrogram is the **wave** itself, and below that a strip with the whole soundtrack, on which a yellow frame marks the part on show. The slider under it shows the playing position. Blue marks a selection. Short blue lines at the top of the spectrogram are the notable places listed beside the picture.

## Example views

- [LOCK, the left channel as rows of 256 pixels](/wiki/sound-viewer#one-offs/lock&t=0.001333&s=180.2&ch=l&view=rows&px=128&w=256&slide=55&mirror=1&dark=1). The icon of the game Hearthstone appears.
- [The handshake in ZUFCHO beside the handshake in RUN](/wiki/sound-viewer#one-offs/zufcho&t=2.7&s=1.1&ch=r&f=0-4000|one-offs/run&t=0.11&s=1.1&ch=r&f=0-4000|together). The two are the same recording.
- [BRINE 0, both channels beside the left minus the right](/wiki/sound-viewer#brine/0&t=128&s=14&f=0-2000&detail=4&contrast=36|brine/0&t=128&s=14&ch=d&f=0-2000&detail=4&contrast=36|together). The subtraction cancels most of the hiss, so that a second recording at 2:15 stands 6 dB above it instead of 3.
- [A computer file played as sound](/wiki/sound-viewer#clip/original-series/917263&t=0&s=1&f=0-8000). ♐917263 is [[season-15-files|a file of the Unreal game engine]]. Almost nothing lies above 2,500 Hz, the limit of a sound made of 5,000 values a second.
- [A telephone format repeating its last block](/wiki/sound-viewer#clip/original-series/621998&t=2&s=0.1&f=0-24000&detail=0.25). In ♐621998 the wave repeats every 160 samples until the next [[season-15-files#played-as-phone-sound|valid block]].
- [Six sounds of LIMIT and their return](/wiki/sound-viewer#one-offs/limit&t=770&s=500&f=0-8000|one-offs/limit&t=3088&s=500&f=0-8000|together). The notes and the gaps are the same, 38 minutes and 37 seconds later; [[limit|the wave is not]].
- [HARVEST as rows of 220.5 pixels](/wiki/sound-viewer#one-offs/harvest&t=12600&s=60&view=rows&px=70.56&w=220.5). The rows show four-pointed shapes, interrupted by other sounds.

[[soundtracks|The soundtracks]] describes each kind of sound in the videos, with the measurement that identifies it.

## Controls

| Control | Effect |
| --- | --- |
| The field at the top | Opens the list of sounds. Typing shortens it by title, video, notable place or the number of a clip: "handshake" lists every noted place of that signal, and "CAB 267" opens that clip |
| Previous, Next | The neighboring video, or the neighboring clip in a series of clips. The keys P and N do the same |
| Press | Plays from that point. A press outside the selection also clears it |
| Drag sideways | Selects a stretch. Its ends can be dragged, or typed under the picture as minutes and seconds. With a selection, only that stretch is played |
| Mouse wheel, + and −, two fingers | Zoom in time, from the whole soundtrack to two thousandths of a second. With Alt held, the wheel zooms in pitch |
| Shift and drag, Shift and wheel, the strip | Move the view through the soundtrack |
| Slider, time | Move the playing position. A time can be typed, such as 1:20:05 |
| Spectrogram, Rows | The two ways of drawing the sound; see [Rows](#rows) |
| Volume | From −40 to +40 dB; the high values are for passages that are almost silent |
| *Under "More":* Compare with a second sound | Shows two sounds side by side. "Play both" starts them at the same moment |
| Channel | Both, the left, the right, or the left minus the right. The last leaves only what differs between the two |
| Speed | From a sixteenth of the speed to 32 times. As on a tape, slower is also lower: half the speed is one octave down |
| Keep the pitch | Appears at any speed but 1. The sound is cut into slices of a fiftieth of a second, which are repeated or left out, so that its pitch stays. Short clicks may be doubled or lost |
| Backward | Plays toward the start |
| Repeat | Plays the selection over and over, or the part on show if nothing is selected |
| Pitch up to | The top of the scale, from 500 Hz to 24 kHz (1 kHz is 1,000 Hz) |
| Brightness | How loud a sound must be to appear bright. "Auto" adjusts it to the part on show |
| Contrast | The range of loudness that the colors cover: 96, 72 or 36 dB |
| Sharper in | A short measurement places a sound exactly in time but blurs its pitch, and a long one the reverse |
| Limit loud sounds | Holds everything above about −24 dB down to that level, whatever the volume. Without it, only the last 3 dB are held |
| Save WAV | The selection, or the part on show, as a WAV file of 16 bits, at the usual speed and volume, in the chosen channel. At most 20 minutes |
| Save PNG | The spectrogram and the wave, or the rows with one pixel to each value |

With the picture selected, the space bar plays and stops, the arrow keys move, + and − zoom in time, [ and ] zoom in pitch, and 0 shows the whole soundtrack. I and O set the start and the end of a selection at the playing position, and Escape clears it. The address of the page records the view, the selection and the way of playing, but not the volume. The back button returns to the sound shown before.

## Rows

"Rows" lays the sound out as a picture, in the way that a [[composites|composite]] is made from the colors of a video. The sound is a list of numbers called samples, 44,100 or 48,000 for each second. The viewer takes a fixed number of samples for each pixel, uses the highest of them or their average as a shade of gray, and starts a new row after a fixed number of pixels. A picture stored in the sound appears only when both numbers are right.

For LOCK the numbers are 128 samples to a pixel and 256 pixels to a row. "Calculate the row length" compares each row with the next at every length from 8 to 600 pixels, and chooses the one at which they are most alike. For LOCK from 0:35 to 1:35 it finds 256, with a [[words#term-match-correlation-or-likeness|likeness]] of about 0.8; the usual likeness for other lengths is near 0. A steady or repeating sound also produces a regular pattern, so a pattern alone does not show that a picture was stored.

## Limits

- Up to 200 seconds, the picture is drawn from the sound itself. Longer stretches use pictures made in advance, with one column for each tenth of a second or more, so short sounds may not show until the view is closer. Rows cover at most 300 seconds.
- The sound is the compressed copy that YouTube or Twitter supplied. Fine detail that the compression removed cannot be recovered.
- The short sounds that articles play are listed as "sounds from the articles", at the end of the list. Some of them were made quieter, cleaned or slowed by this project, as their titles say.
- The videos of [[depth|DEPTH]] are not included, because they are not among the clips that the player holds.
- The notable places are those that other articles describe and that a measurement confirmed. Places without a clear measurement are left out.
