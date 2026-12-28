---
title: Decoding, step by step
tags: [one pixel per frame, 3D shape, text in the sound, computer file as sound, game file, the poem, method, interactive]
order: 6
summary: "Five of this project's main decodings, carried out on the page with the real data: a picture made from frames, a solid object made from colors, a color picture made from sound, and a poem made from sound in two ways."
evidence:
  - analysis/decoding-view/make_data.py | makes the two sound files that this page reads, from the saved videos
  - analysis/decoding-view/make_data.txt | its results, with the test of the character scale
  - analysis/decoding-view/make_holdout.py | makes the sound and the list of noises for HOLDOUT
  - analysis/decoding-view/make_holdout.txt | its results
  - analysis/holdout-page/read_holdout.py | the reading of HOLDOUT
  - analysis/decoding-view/test.mjs | moves every control in a browser and checks the results
  - wiki/assets/decoding.js | the calculations carried out on this page
  - analysis/true-sizes-page/check.py | the measurements of PORT
  - analysis/cullet-blender/triangles.py | the six places of CULLET's frames
  - analysis/lock-page/sound_picture.py | the picture in LOCK's sound
  - analysis/family-pages/read_lock_icon.py | the icon in LOCK's sound in color
  - analysis/poem-page/read_one.py | the reading of the poem from one video
---
The videos of Unfavorable Semicircle look like flashes of plain color and sound like noise. Several of them hold a picture, a solid object or a text, which appears when the colors or the sound are put in the right order. This page repeats five of these decodings, and requires no computer program and no earlier knowledge.

Each example is divided into steps, and each step has one control. The numbers come from the saved videos and are calculated again at every change. Many controls begin at a wrong value, and the correct one is marked. The wrong values show how a wrong assumption is recognized. The address of the page records the step and the value of its control. Every step begins with the correct result of the steps before it, whatever was chosen there.

::decoding

## Frames to a picture: PORT

[[port|PORT]] is a video of 73 minutes from the disputed [[third-channel|third channel]]. Each of its 132,269 frames, or still images, is one plain color.

<section class="dc" markdown="1">
<div class="dc-step" id="frames-1" markdown="1">
### 1. One color for each frame <span id="1-one-colour-for-each-frame"></span>

<p class="dc-io"><b>Before:</b> 132,269 frames. <b>After:</b> a list of 132,269 colors.</p>

Each frame is reduced to a single color, because nothing else is in it. A color is stored as three numbers from 0 to 255, the strengths of its red, green and blue light. The control moves through the video. Step 3 returns to the frames shown at first.

<div class="dc-stage" markdown="1">
</div>

<div class="dc-if" markdown="1">
**If the assumption were wrong.** If a frame held a scene with details, one color could not stand for it, and the list of colors would lose most of the video.
</div>
</div>
<div class="dc-step" id="frames-2" markdown="1">
### 2. The colors in rows <span id="2-the-colours-in-rows"></span>

<p class="dc-io"><b>Before:</b> the list of colors. <b>After:</b> a picture that leans.</p>

The colors are treated as pixels, the small squares of which a picture consists. They are laid out from left to right, and a new row begins after a fixed number. That number is unknown and has to be found by trial.

<div class="dc-stage" markdown="1">
::image analysis/true-sizes-page/port-widths.png | PORT laid out in four ways. This step gives the two pictures at the top, and steps 3 and 4 the two at the bottom
</div>

<div class="dc-if" markdown="1">
**How a wrong length is recognized.** In a picture a pixel usually resembles the one above it. With a wrong row length unrelated pixels stand above each other, and the likeness falls to about 0. A list of random colors would give about 0 at every length. Here one length, 398, stands out, but the picture leans at it. A row of 398 is therefore nearly right, and something is still missing.
</div>
</div>
<div class="dc-step" id="frames-3" markdown="1">
### 3. Repeated frames

<p class="dc-io"><b>Before:</b> 132,269 colors. <b>After:</b> 110,224 colors, without the repeats.</p>

A picture that leans at every whole row length suggests rows that are not a whole number of frames long. This happens when a picture made at one speed is saved at a higher one, here 30 frames a second, and some frames are shown twice to fill the gap. The control sets the assumed first speed, counted in pixels a second, since one frame shows one pixel. The speed decides which frames should be repeats.

<div class="dc-stage" markdown="1">
::image analysis/true-sizes-page/repeats.png | Twelve frames of PORT (top) and the ten pixels that they give (bottom). The two outlined frames repeat the one before
</div>

<div class="dc-if" markdown="1">
**How a wrong speed is recognized.** Thousands of the frames that should be repeats then change color. At 25 pixels a second none of 22,045 does [@true-sizes-1].
</div>
</div>
<div class="dc-step" id="frames-4" markdown="1">
### 4. The row length without repeats

<p class="dc-io"><b>Before:</b> 110,224 colors. <b>After:</b> an upright picture, 332 × 332 pixels.</p>

The repeats are taken out, and the row length is searched for again among the 110,224 pixels that are left.

<div class="dc-stage" markdown="1">
</div>

<div class="dc-if" markdown="1">
**How the result is checked.** The likeness has its peak at 332, and 332 rows of 332 make exactly 110,224, so the last row is full[@true-sizes-2]. The two results are independent, because the comparison of rows does not depend on where the picture ends. The earlier best length, 398, now gives a scrambled picture.
</div>
</div>
</section>

The full account, with the sizes of all other pictures, is on the page [[true-sizes|The pictures' true sizes]].

- **Program:** [`check.py`](/wiki/code/analysis/true-sizes-page/check.py) makes the same measurements.
- **Video:** [PORT in the player](/viewer#one-offs/port), and [as a picture in the composite maker](/viewer#composites/one-offs/port@398), where the row length can be changed.

## Colors to a 3D object: CULLET <span id="colours-to-a-3d-object-cullet"></span>

[[cullet|CULLET]] is a video of nearly five hours from the [[ot-channel|OT channel]]. Its 521,284 frames are also plain colors, but they do not make a flat picture. In a digital 3D model a surface is built from small flat **faces**, each given by the positions of its corners. Here each color is the position of one corner.

<section class="dc" markdown="1">
<div class="dc-step" id="faces-1" markdown="1">
### 1. A color as a place <span id="1-a-colour-as-a-place"></span>

<p class="dc-io"><b>Before:</b> six colors. <b>After:</b> six points in space.</p>

The three numbers of a color are read as a position in space: red is the distance across, green the height and blue the depth. The control adds six neighboring frames one after another.

<div class="dc-stage" markdown="1">
::image analysis/how-made-page/shape.png | Another face of CULLET, drawn from six frames, and the whole object
</div>

<div class="dc-if" markdown="1">
**If the assumption were wrong.** Six unrelated colors would give six separate points. Here frame 4 repeats the point of frame 3 exactly, and frame 6 returns to the point of frame 1.
</div>
</div>
<div class="dc-step" id="faces-2" markdown="1">
### 2. Six frames for one face

<p class="dc-io"><b>Before:</b> six points. <b>After:</b> one face with four corners.</p>

The six points are joined in their order. The first three make a triangle and the last three a second one. Together they are one face with four corners, of which two were sent twice. Sixteen neighboring faces are shown. The control changes how many frames are taken as one face.

<div class="dc-stage" markdown="1">
</div>

<div class="dc-if" markdown="1">
**How a wrong number is recognized.** The outline of a face must return to its starting point. With six frames every group counted does so in the whole video. With 4, 5, 7 or 8 frames only 12 to 52% of the groups do, and these by accident, because neighboring faces share corners and lie only a few levels apart.
</div>
</div>
<div class="dc-step" id="faces-3" markdown="1">
### 3. More faces

<p class="dc-io"><b>Before:</b> one face. <b>After:</b> a surface that grows with the video.</p>

The same rule is applied to the rest of the video, from its first frame. Each group of six frames adds one face, and nothing else is added or moved.

<div class="dc-stage" markdown="1">
</div>

<div class="dc-if" markdown="1">
**If the rule were wrong.** The faces would lie loose or cross each other. Instead they share edges with their neighbors and form closed surfaces, although each face was drawn without regard to the others[@cullet-3].
</div>
</div>
<div class="dc-step" id="faces-4" markdown="1">
### 4. The whole object

<p class="dc-io"><b>Before:</b> 521,284 colors. <b>After:</b> one object of 86,880 faces.</p>

All 86,880 faces together form one object made of several simple shapes with a rough surface[@cullet-5]. What it represents is unknown. The control compares this reading with two others.

<div class="dc-stage" markdown="1">
::image analysis/cullet-shape/faces.png | The whole object of CULLET from the front and from two sides, with shading added
</div>

<div class="dc-if" markdown="1">
**The alternative explanation.** The number of frames is exactly 722 × 722, which suggested a square picture. That reading gives smeared blocks, and does not explain why, in every group of six, the last color is the same as the first [@cullet-1].
</div>
</div>
</section>

The full account, with the parts of the object and the program that likely made it, is on the page [[cullet|CULLET]].

- **Program:** [`triangles.py`](/wiki/code/analysis/cullet-blender/triangles.py) measures the six places of a group.
- **Video:** [CULLET in the player](/viewer#one-offs/cullet), and [the finished object in the 3D viewer](/3d#models/cullet-surface-smooth@-0.62,0.42,1.1).

## Sound to a picture: LOCK

[[lock|LOCK]] is a video of 27 minutes from the first channel. A recording is a list of numbers, the heights of the sound wave at equal short intervals. Each height is one **sample**. Silence is 0, and 1 is normally the greatest height. LOCK has a left and a right channel of sound with 48,000 samples a second in each, and the left one begins with a buzz.

<section class="dc" markdown="1">
<div class="dc-step" id="sound-1" markdown="1">
### 1. The wave

<p class="dc-io"><b>Before:</b> a buzz. <b>After:</b> a wave with a row of spikes.</p>

The heights of the left channel are drawn in order of time, starting about one minute into the video. A steady row of spikes appears, one every 128 samples, which is 375 a second. This is the buzz.

<div class="dc-stage" markdown="1">
</div>

<div class="dc-if" markdown="1">
**What an ordinary sound would show.** The spikes of a plain buzz would all have nearly the same height, whereas these have very different heights, which suggests that the heights carry data.
</div>
</div>
<div class="dc-step" id="sound-2" markdown="1">
### 2. One value for each spike

<p class="dc-io"><b>Before:</b> 128 samples. <b>After:</b> one height.</p>

The samples are divided into groups of equal length, and only the highest sample of each group is kept. Below the wave the values are shown as grays, which step 3 explains. The group must be exactly as long as the distance between two spikes.

<div class="dc-stage" markdown="1">
</div>

<div class="dc-if" markdown="1">
**How a wrong group length is recognized.** The groups drift away from the spikes. Some groups then contain two, and others only the side of one, so the row of grays gets false light and dark stripes.
</div>
</div>
<div class="dc-step" id="sound-3" markdown="1">
### 3. A gray for each value <span id="3-a-grey-for-each-value"></span>

<p class="dc-io"><b>Before:</b> a height. <b>After:</b> a gray from 0 to 255.</p>

Each height becomes the brightness of one pixel. A height of 0 or less is black, and the chosen height is white. A higher spike is assumed to be lighter, which step 6 will test.

<div class="dc-stage" markdown="1">
</div>

<div class="dc-if" markdown="1">
**If the scale is wrong.** The picture becomes too light or too dark, but nothing moves. This choice therefore cannot create a shape, and only decides how well one can be seen.
</div>
</div>
<div class="dc-step" id="sound-4" markdown="1">
### 4. Rows of pixels

<p class="dc-io"><b>Before:</b> 67,584 grays in one line. <b>After:</b> a picture 256 pixels wide.</p>

The grays of the first three minutes are laid out in rows, as in the first example. The row length is again found by trial.

<div class="dc-stage" markdown="1">
</div>

<div class="dc-if" markdown="1">
**How a wrong length is recognized.** The picture leans or disappears, and the likeness between neighboring rows falls. The correct length, 256, is also a common width of computer icons.
</div>
</div>
<div class="dc-step" id="sound-5" markdown="1">
### 5. The start of the row

<p class="dc-io"><b>Before:</b> a picture cut by the edge. <b>After:</b> a whole picture.</p>

The first pixel is not the start of a row of the icon, so the edge cuts through the picture. All rows are moved sideways by the same amount until the picture is whole.

<div class="dc-stage" markdown="1">
</div>

<div class="dc-if" markdown="1">
**If the amount is wrong.** The picture stays cut in two. Two faults remain at every setting: a speaking voice in the same channel covers a narrow stripe near the top, and the part above it needs another amount. After about 1:36 a second program, that of the game Doom 3, grows louder in the sound, so the spikes alone no longer give a clear picture there.
</div>
</div>
<div class="dc-step" id="sound-6" markdown="1">
### 6. The mirror, and light and dark

<p class="dc-io"><b>Before:</b> a mirrored picture. <b>After:</b> a picture the right way around.</p>

The picture is mirrored, because the file was played backward. Light and dark also seem to be exchanged. The control undoes one, the other or both.

<div class="dc-stage" markdown="1">
::image analysis/lock-page/sound-picture.png | The steps so far in one drawing, with the spikes (left), the picture (middle), and the real icon of the card game Hearthstone in gray (right)
</div>

<div class="dc-if" markdown="1">
**The icon is not stored as a negative.** Each spike is only the first of four numbers that belong to a pixel, and it holds no color. It stands highest where the colors after it are dark, so the spikes alone look like a negative. Exchanging light and dark therefore gives only an approximation. It is enough to recognize the icon: the clearest part, from 0:35 to 1:36, scores 0.61 against it, at most 0.22 in any wrong position, and at most 0.20 against 121 other pictures from the community's wiki[@2]. On this scale 1 is identical and 0 unrelated.
</div>
</div>
<div class="dc-step" id="sound-7" markdown="1">
### 7. The color <span id="7-the-colour"></span>

<p class="dc-io"><b>Before:</b> one gray for each pixel. <b>After:</b> red, green and blue for each pixel.</p>

In a Windows icon a pixel has four numbers: blue, green, red and one for how solid it is, which is 255 where nothing shows through. Backward, that number comes first, then red, green and blue. The 128 samples of a pixel are therefore divided into four parts of 32, and each part gives one average. The sound has lost its fixed level, so the first average serves as the reference: it is subtracted from the other three. The reading starts at 1.218 seconds.

<div class="dc-stage" markdown="1">
::image analysis/family-pages/lock-icon-colour.png | The icon as read from the sound (left), and the real icon (right)
</div>

<div class="dc-if" markdown="1">
**How a wrong reading is recognized.** If the reading starts 32, 64 or 96 samples late, the numbers are taken for the wrong colors, and the likeness of every color to the real icon falls to 0.26 or less. Without the subtraction it falls to between 0.40 and 0.79. Only the starting place is taken from the real icon, as the place where the two fit best [@lock-sound-1].
</div>
</div>
</section>

The full account is given under [[lock#the-icon-in-colour|LOCK, the icon in color]], and the other pictures in the same sound are described in [[audio-composites|Pictures in sound]]. The [sound viewer](/wiki/sound-viewer#one-offs/lock&t=0.001333&s=180.2&ch=l&view=rows&px=128&w=256&slide=55&mirror=1&dark=1) draws the same picture and plays its sound.

- **Programs:** [`sound_picture.py`](/wiki/code/analysis/lock-page/sound_picture.py) makes the gray picture, and [`read_lock_icon.py`](/wiki/code/analysis/family-pages/read_lock_icon.py) the one in color.
- **Video:** [LOCK in the player](/viewer#one-offs/lock@60), from the place where step 1 begins.

## Sound to text: the poem

[[fend|FEND]] is a series of videos on the second channel. The sound of FEND 12 seems empty, because its changes are too slow to hear. It is a text that was opened as if it were a recording. In a text file every character is stored as a number, and in a recording every number is a height of the wave, so each character became one height.

<section class="dc" markdown="1">
<div class="dc-step" id="text-1" markdown="1">
### 1. The wave

<p class="dc-io"><b>Before:</b> a sound that seems empty. <b>After:</b> a wave on a scale from 0 to 255.</p>

The heights are drawn on the scale from 0 to 255 that the simplest kind of sound file uses, in which silence is 128. In the simplest table of characters a space is number 32, so a blank page would rest near 32, far below silence.

<div class="dc-stage" markdown="1">
</div>

<div class="dc-if" markdown="1">
**What an ordinary sound would show.** It would swing about 128, equally far up and down, whereas this wave rests near 34 and has separate peaks above that level. The level is higher than 32 because [[poem-extraction#three-places|every character of this page is stored three places higher]] than is meant, a blank as 35. The small remaining difference comes from the volume of the copy.
</div>
</div>
<div class="dc-step" id="text-2" markdown="1">
### 2. One level for each character

<p class="dc-io"><b>Before:</b> 441 samples. <b>After:</b> one level.</p>

The text was slowed to 100 characters a second, and the video's sound has 44,100 samples a second. One level is therefore taken every 441 samples. The speed is an assumption, which the control tests. The drawing shows the word "square", 47 seconds into the sound.

<div class="dc-stage" markdown="1">
::image analysis/poem-page/wave.png | The word "square" in FEND 12, with the instants at which a level is taken
</div>

<div class="dc-if" markdown="1">
**How a wrong speed is recognized.** After 47 seconds an error of one sample for each character has added up to more than ten characters. The instants no longer meet the peaks, and the number of levels that are not blank more than doubles.
</div>
</div>
<div class="dc-step" id="text-3" markdown="1">
### 3. Removal of the ripples

<p class="dc-io"><b>Before:</b> levels disturbed by their neighbors. <b>After:</b> one separate level for each character.</p>

Slowing a sound joins its heights with a smooth curve, and each character leaves small ripples on its neighbors. Their shape is known from theory, so they can be calculated for each character and subtracted. The drawing shows a symbol with blanks on both sides.

<div class="dc-stage" markdown="1">
</div>

<div class="dc-if" markdown="1">
**How a wrong amount is recognized.** The blanks do not become flat, and if too much is taken away, the ripples return upside down.
</div>
</div>
<div class="dc-step" id="text-4" markdown="1">
### 4. The character table

<p class="dc-io"><b>Before:</b> a level. <b>After:</b> a character.</p>

The levels are counted from that of a blank, which is taken as 32. Each is then rounded to a whole number and looked up in the character table. The heights came through the video slightly changed, so they are multiplied by a scale. The scale is found on another page: FEND 2 holds 35 characters at equal distances, whose levels rise in even steps. They are assumed to be b to z and the ten digits; the a is cut off at the start of the sound.

<div class="dc-stage" markdown="1">
</div>

<div class="dc-if" markdown="1">
**How a wrong scale is recognized.** Letters turn into their neighbors in the alphabet, and the alphabet page is no longer in order. At the best setting 32 of its 35 characters are right[@1]. One scale could not bring so many into order if the assumption were wrong. The same setting then gives words on the poem's page, although it was not chosen for them. Single letters remain one step off, because the video's sound was compressed[@poem-11].
</div>
</div>
<div class="dc-step" id="text-5" markdown="1">
### 5. Rows of characters

<p class="dc-io"><b>Before:</b> one long line of characters. <b>After:</b> a page 236 characters wide.</p>

The characters, most of which are blanks, are written out in rows. The first 99 of 513 rows are shown. Symbols outside the simple table are stored as two or three high numbers, and each takes one place.

<div class="dc-stage" markdown="1">
::image analysis/poem-page/steps.png | The sound cut into rows, of which five are drawn (top), and the whole page of 513 rows (bottom)
</div>

<div class="dc-if" markdown="1">
**How a wrong length is recognized.** At 236 characters to a row many letters stand directly below one another. At 235 or 237 the line of letters slants, and at most other lengths no letters line up. The alphabet page gives the same length independently: its characters are exactly 236 places apart[@1].
</div>
</div>
<div class="dc-step" id="text-6" markdown="1">
### 6. The drifting column

<p class="dc-io"><b>Before:</b> scattered characters. <b>After:</b> one chain of letters.</p>

The text does not run along the rows. Each letter stands one place below the last or one place to its right, and an empty place on the way is a space. The other characters are scattered at random and are passed over. The longest chain that keeps to this rule is marked.

<div class="dc-stage" markdown="1">
::image analysis/diagrams-words/poem-turn.png | A later part of the page, with the words "A synchronized system is well". The gray characters are scattered ones
</div>

<div class="dc-if" markdown="1">
**If the rule were wrong.** The chain would be short and would not join into sentences. Ordinary reading along the rows finds only the word "generation", and reading straight down stops at the first turn.
</div>
</div>
<div class="dc-step" id="text-7" markdown="1">
### 7. The text

<p class="dc-io"><b>Before:</b> 513 rows. <b>After:</b> a poem of 19 lines.</p>

The same steps applied to all 513 rows give a poem of 19 lines. It is also in the sound of FOND 0 and MAX TEND, two other videos, which were compressed separately. Their errors differ, so the average of the three is more exact than any one of them.

<div class="dc-stage" markdown="1">
</div>

<div class="dc-if" markdown="1">
**If the reading were an accident.** The three copies would not give the same words. Even in the average, four letters are not those that the words require. All three copies have the same other character in each of these places, so the fault is in the original. This project corrected them from the context [@poem-8].
</div>
</div>
</section>

The full text, with every doubtful letter, is on the page [[poem|The poem]]. The program that repeats the reading, with each step and its checks, is on the page [[poem-extraction|Extracting the poem]].

- **Program:** [`read_one.py`](/wiki/code/analysis/poem-page/read_one.py) carries out steps 2 to 6 for one video, but takes the scale of step 4 from the first line of the poem.
- **Video:** [FEND 12 in the player](/viewer#series/fend-12), and [its sound in the sound viewer](/wiki/sound-viewer#series/fend-12).

## Noises to text: HOLDOUT

[[holdout|HOLDOUT]] is a black video of an hour and a half on the second channel. Its sound is a harsh noise. The community's wiki noted that the noise seems to change only on whole seconds, and ZUSCO_ [compared it to a pager](https://www.reddit.com/r/UnfavorableSemicircle/comments/6jbk9k/) on June 25, 2017. Each second stands for one character of the poem in the example above, but nothing in the noise resembles a number of the character table. A character therefore has to be found for each noise.

Steps 1 to 3 use the sound alone. The known poem enters in step 4, and orange marks every character that it supplies.

<section class="dc" markdown="1">
<div class="dc-step" id="noise-1" markdown="1">
### 1. Pieces of one second

<p class="dc-io"><b>Before:</b> one long noise. <b>After:</b> pieces of equal length.</p>

The sound changes about once a second. The control sets the exact length of a **piece**, from one change to the next. Two stretches are shown, because a small error in the length becomes visible only after many pieces.

<div class="dc-stage" markdown="1">
::image analysis/holdout-page/first-30-seconds.png | The first 30 seconds, ten to a row, with the characters that the following steps find
</div>

<div class="dc-if" markdown="1">
**How a wrong length is recognized.** The cuts fall inside the noises instead of between them, and the sound changes little at a cut. The exact length, 1.000139 seconds, was measured beforehand over the whole sound.
</div>
</div>
<div class="dc-step" id="noise-2" markdown="1">
### 2. One piece compared with the others

<p class="dc-io"><b>Before:</b> separate pieces. <b>After:</b> pairs of equal pieces.</p>

The waves of two pieces are laid over each other. Their **likeness** is 1 when they are identical and about 0 when they are unrelated. The control chooses a piece, which is compared with 110 others: pieces 1 to 100, and 734 to 744 from a later part. One wave may be moved by up to 20 samples, or 1.8 thousandths of a second, and the best likeness counts.

<div class="dc-stage" markdown="1">
::image analysis/holdout-page/v3/one-letter.png | Eight thousandths of a second of two equal pieces (top), and the likeness of piece 734 to each noise (bottom)
</div>

<div class="dc-if" markdown="1">
**If the noises were random.** No two pieces would be alike. Here every likeness is either above 0.9 or about 0.2 and less, so that no pair is doubtful.
</div>
</div>
<div class="dc-step" id="noise-3" markdown="1">
### 3. A number for each noise

<p class="dc-io"><b>Before:</b> pieces of sound. <b>After:</b> a list of numbers.</p>

Each piece is compared with the noises met so far. If no likeness reaches 0.8, it is a new noise and receives the next number. No text is used so far. The control shows what happens without the small movement, and with a piece length of exactly one second.

<div class="dc-stage" markdown="1">
</div>

<div class="dc-if" markdown="1">
**How a wrong setting is recognized.** Copies of one noise are counted as new noises. With a length of one second this happens from about the 14th piece on. Without the movement it is rarer near the start, but in the whole sound the key of step 4 then reads only 2,900 pieces instead of 5,174, as [[holdout#example|counted beforehand]]. The whole sound has 34 noises, about as many as a text in small letters with a few capitals needs.
</div>
</div>
<div class="dc-step" id="noise-4" markdown="1">
### 4. The key

<p class="dc-io"><b>Before:</b> a list of numbers. <b>After:</b> characters.</p>

The poem was already known from FEND, FOND and MAX TEND. Its first characters are written under the first pieces, one under each. The first time that a noise occurs, it takes the character below it. This list of noises and characters is the **key**. The control sets how much of the poem is used.

<div class="dc-stage" markdown="1">
</div>

<div class="dc-if" markdown="1">
**Where the text comes from.** The poem supplies one character for each noise. Every later occurrence is read from the sound. The last pieces shown hold "bureaucracy be·ated" and other words that the earlier videos lack, so the expectation of the poem cannot have produced them.
</div>
</div>
<div class="dc-step" id="noise-5" markdown="1">
### 5. A test of the key

<p class="dc-io"><b>Before:</b> a key. <b>After:</b> a key without contradictions.</p>

Of the first 100 pieces, 24 have a noise for the first time and set the key. The other 76 can contradict it. The control writes a wrong text under the same pieces.

<div class="dc-stage" markdown="1">
</div>

<div class="dc-if" markdown="1">
**What the test shows.** A wrong text needs several characters for one noise at once. In the rest of the known poem, the places with these 24 noises were counted beforehand: [all 533](/wiki/code/analysis/holdout-page/example.txt) have the character that the key gives [@holdout-2].
</div>
</div>
<div class="dc-step" id="noise-6" markdown="1">
### 6. An unknown word

<p class="dc-io"><b>Before:</b> eleven pieces. <b>After:</b> a word.</p>

Pieces 734 to 744 belong to a word that the earlier videos lack. Each is compared with one example of each of the 34 noises, and receives the character of the best one from the key.

<div class="dc-stage" markdown="1">
::image analysis/holdout-page/bureaucracy.png | The eleven pieces, each laid on the noise of its letter. The last drawing, for comparison, lays the noise of b on that of u
</div>

<div class="dc-if" markdown="1">
**If the key were wrong.** The eleven pieces would give no word. The word cannot have been supplied by the earlier videos, which have no words at this place [@holdout-14].
</div>
</div>
<div class="dc-step" id="noise-7" markdown="1">
### 7. The whole text and its two sources

<p class="dc-io"><b>Before:</b> 5,495 pieces. <b>After:</b> the poem, almost eight times over.</p>

The first 100 characters leave ten noises without a character: l, v, z and seven capitals. Each of the ten is named from one phrase of the known poem. In "a generation wi?? soon", for example, the noise is l.

<div class="dc-stage" markdown="1">
</div>

<div class="dc-if" markdown="1">
**What rests on the poem.** Of the 5,495 characters, 34 are supplied by the poem, one for each noise, and 5,461 follow from the sound with that key. The commas, periods and line ends of the earlier videos give no noise. The capitals B, S, H and F are less certain than the rest, because each occurs only once in the poem.
</div>
</div>
</section>

The full account, with the order of the parts, the source of the noises and a reading without the poem, is on the page [[holdout|HOLDOUT]].

- **Program:** [`read_holdout.py`](/wiki/code/analysis/holdout-page/read_holdout.py) carries out all steps for the whole sound.
- **Video:** [HOLDOUT in the player](/viewer#one-offs/holdout), and [its sound in the sound viewer](/wiki/sound-viewer#one-offs/holdout&t=733&s=11&f=0-5500), at the word of step 6. The sound is loud.

## Differences from the full methods

The steps are the same as in the scripts named below, with seven simplifications:

- **LOCK's groups** begin at a point chosen in advance, 64 samples after the start, so that each holds one whole spike.
- **LOCK's colors** are kept as whole steps of 1/150 of the wave's height.
- **The poem's wave** is kept with 200 samples a second and without anything above 50 Hz, which such a text cannot contain. The first instant was found beforehand by trial.
- **The ripples** are removed with their shape from theory. The scripts then measure the shape from the sound and repeat the removal, which reads a few more letters correctly.
- **The last step** of the poem shows stored results of the full method for all three copies. The first six use only FEND 12, and FEND 2 for the scale.
- **HOLDOUT's sound** is kept for 123 of its 5,495 seconds, as 8-bit numbers at 11,025 samples a second. These are pieces 1 to 100, pieces 734 to 744 with their surroundings, and one example of each of the ten other noises. The numbers of the noises in all other pieces are stored results of the full method.
- **HOLDOUT's likeness** is calculated over 0.9 seconds, as in the script, but the best movement is found with a shorter stretch of 2,000 samples. Because of the 8-bit numbers it can be lower than in the script by a few thousandths.
