---
title: Sound waves off the middle line
names: [off-centre sound, off-center sound]
tags: [text in the sound]
order: 11
summary: "The sound wave in 15 videos and series lies above or below the middle line instead of on it. This is called DC offset. In ten of them a file is played as sound: a text in six, and another computer file in four. The cause is likely known in three more and open in two."
sources: [DC_offset]
evidence:
  - analysis/text-pages/levels.py | measures where each wave lies
  - analysis/text-pages/levels.txt | its results, for every figure in the tables
  - analysis/dual-page/offset.txt | DUAL's offset, calculated from its sentence and measured
  - analysis/text-pages/figures.py | draws the levels
  - analysis/dc-offset-page/draw.py | draws the two waves, and works out the level of each character
  - analysis/dc-offset-page/waves.txt | its results
  - analysis/sound-files/golden/lv.txt | the levels in GOLDEN
---
A recorded sound is a wave that swings about equally far above and below a middle line. If the whole wave lies to one side, it has a **[DC offset](https://en.wikipedia.org/wiki/DC_bias)**. The offset itself cannot be heard, but it shows in any sound editor. Several of these videos have a large one.

::image analysis/text-pages/waves-dark.png | Waves of two sounds. The upper one is the [[unknown-voice|usual voice]], a normal sound. The lower one is eight seconds of [[fend|FEND]] 10, which rests far below the middle, and in which each spike is one letter of text

The scale runs from −1 to 1, the limits of a sound file, and the middle is 0.

## Measurement

Each soundtrack was decoded, and each channel measured by itself over the tenths of a second that hold sound (highest value above 0.001). Two figures are given. The **average** is the usual measure of an offset. The **resting level** is the height, within 0.01, at which the wave is found most often. The two differ when a wave has a flat line and tall spikes, and the resting level says more about the cause. The figures in the three tables come from one program[@1].

::image analysis/text-pages/levels.png | Frequency of each height of the wave in several sounds. The taller the shape, the more often the wave is at that height, with small amounts enlarged. Green is a normal sound, orange the texts of the first table, and blue the other sounds

The orange shapes stand within the range of blanks, letters and digits. Most of the blue ones pile up at −1.

## Text played as sound

For six videos and series (FEND, FOND, MAX TEND, CLEAN, CULLET and DUAL) the offset is explained. When a text file is opened as if it were sound, each character's number becomes the height of the wave, with 128 in the middle. Letters, digits and spaces all have numbers below 128, so the wave lies below the line. [[text-in-sound#how-it-works|A table on the page about such sounds]] gives the height of each character.

| Sound | Average | Resting level | Explanation |
| --- | --- | --- | --- |
| [[fend|FEND]] 2 and five more | −0.751 | −0.754 | A blank page. A space lies at −0.75 |
| FEND 12 and four more | −0.715 | −0.733 | The same, with the poem's page. Its blanks are [[poem-extraction#three-places|stored as 35, not 32]], which lies at −0.727; the rest is the volume, 1.007 of full |
| [[fond|FOND]], right channel | −0.684 | −0.696 | The same page. A blank stored as 35, at 0.956 of full volume, rests at −0.695 |
| [[max-tend|MAX TEND]] | −0.326 | −0.334 | The same page as FOND at 0.476 of the volume: 0.476 × −0.696 = −0.331 |
| [[clean|CLEAN]], right channel | −0.293 | −0.648 | Words and periods. A period lies at −0.64, letters between −0.24 and −0.05 |
| [[cullet|CULLET]] | −0.663 | −0.650 | Digits and commas, −0.66 to −0.55, with line ends at −0.9 |

The proof that these sounds are texts is the [[text-in-sound#tests-of-a-reading|reading of the characters]], and not the offset.

## Rest at the lowest value

Seven sounds rest at −1, or close to it. Four of them are files, and three are likely sounds made much too loud. The certainty of each cause is that of its own page.

| Sound | Average | Resting level | Time there | Cause |
| --- | --- | --- | --- | --- |
| [[diagonal|DIAGONAL]] | −0.740 | −1.005 | 72% | [[diagonal#the-sound|Likely]] a computer file played slowly and made much too loud |
| [[loyal|LOYAL]] | −0.635 | −1.005 | 54% | A [[loyal#the-song|theme song]] slowed down (proven for a sixth of it), likely made much too loud |
| [[crimp|CRIMP]], left | −0.640 | −1.006 | 51% | Likely a sound made much too loud; source unknown |
| [[hull|HULL]] | −0.822 | −1.002 | 27% | Proven: a file of the [[hull#the-file|Unreal Engine 4]] |
| [[clean#the-left-channel|CLEAN]] 0, left channel | −0.618 | −1.004 | 20% | Proven: a list of characters, whose line ends, 13 and 10, lie at −0.90 and −0.92 |
| [[broad|BROAD]] 0 | −0.604 | −1.005 | 19% | Proven for 64.8% of the sound: files of [[broad#silverlight|Microsoft Silverlight]] |
| [[golden|GOLDEN]] | −0.658 | −1.003 | 11% | Proven: a [[golden#the-sound|Windows event log]] |

Values slightly beyond −1 come from the compression of the sound. LOYAL, CRIMP and DIAGONAL have a second, smaller pile at +1.

The levels alone do not decide between two causes, which are therefore established by other means:

- Data may have been opened as sound. Byte 0 lies at (0 − 128) ÷ 128 = −1, and many computer files contain long runs of zeros.
- The sound may have been overloaded. A wave amplified far beyond its limits is cut off flat at −1 and +1. These sounds rest mainly at the lower limit, so they would also have to be shifted.

## Other cases

| Sound | Average | Resting level | What is known |
| --- | --- | --- | --- |
| [[fold|FOLD]] | −0.620 | −0.956 | Below the middle 91% of the time. It rests just above the lowest value, in 42% of the track |
| CRIMP, right | −0.729 | −0.915 | [[crimp#the-word-list|The word LIST]] (proven), very likely from a text file. The resting level lies between the two bytes of a line end, 13 and 10 |
| [[dual|DUAL]] 0 | −0.155 | −0.129 | [[dual#the-machine-noise|One sentence of text]], played fast. Its 21 characters average 68.2, or 59.8 under the middle, which at DUAL's volume should give −0.159; −0.158 was measured in DUAL 5. The [[handshake|handshake]] before it is centered |
| [[recover|RECOVER]], right | +0.278 | +0.002 | Two tones. Only the second is off-center, by 0.63 |
| [[brill-49999|BRILL 49999]], the long video | −0.100 left, −0.166 right | Changes | The average of 10 seconds moves between −0.31 and +0.05 |

The cause is unknown in FOLD and RECOVER. BRILL 49999 plays [[brill-49999#the-files|computer files]] (proven), and [[test-log-soundtracks#are-the-shifts-of-the-offset-in-brill-49999-joins-and-is-the-voice-copied-with-its-background|20 of the 40 largest jumps]] of its offset on the right side are joins of blocks. In DUAL the text and the handshake were likely joined after the text had become sound, because the handshake has no offset. Risto noticed the difference.

The offset was first noted by unfavorablist, who wrote of "a huge DC offset" in a [[fend|FEND]] video [on May 27, 2016](https://www.reddit.com/r/UnfavorableSemicircle/comments/4lb0yt/), and gave [two levels, about −0.749 and −0.7275](https://www.reddit.com/r/UnfavorableSemicircle/comments/4m85ct/), on June 2. This project measures −0.751 and −0.715 as the averages of the same two groups.

::image Dual_no_dc_offset_in_handshake.png | The wave of DUAL, by Risto, with the centered handshake on the left and the off-center sound on the right
::image DC_offset_in_FOLD.png | The wave of FOLD, by Risto, which rests below the middle line, so that only its spikes rise above it

An offset is easily made by accident, by opening another kind of file as sound or by mixing tracks. It is therefore not evidence of a hidden message.

<details class="data" markdown="1"><summary>Corrections to this page</summary>

- **FOLD.** The average was given as −0.44. It is −0.620.
- **GOLDEN.** The average was given as −0.69 on the left. GOLDEN has one channel, and its average is −0.658.
- **CLEAN.** Only the right channel was said to be off-center. The left one is as well.

</details>
