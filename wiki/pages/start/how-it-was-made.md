---
title: How the videos were made
names: [how was it made, how were they made]
tags: [LOCK picture, one pixel per frame, computer file as sound, game file, method, start here]
order: 4
summary: "A picture, a 3D model, a text or a computer file was read as a plain list of numbers, and the list was sent as the colors or the sound of a video. One video, LOCK, is followed from its picture to the upload and back."
sources: [ANSWERS, Video_Composites, 3D_Composite, List_of_Ideas]
evidence:
  - analysis/how-made-page/v2/draw.py | draws the pixels and frames of LOCK
  - analysis/how-made-page/v2/draw.txt | the numbers in that drawing
  - analysis/family-pages/lock_steps.txt | the colors and places of LOCK's frames 25000 to 25007
  - analysis/audit/lock_width.txt | how alike LOCK's frames are at each distance
  - analysis/how-made-page/shape.py | draws one face of CULLET from six frames
  - analysis/how-made-page/file_to_sound.py | draws the way from a file to a slowed sound, with LOCK
  - analysis/how-made-page/file_to_sound.txt | the numbers in that drawing
---
[[what-is-this|Unfavorable Semicircle]] is a group of accounts that posted about 182,000 abstract videos, most of them a few seconds long, from 2015 to 2017.

<span id="the-common-principle"></span>In the videos that have been decoded, data of one kind was used as another. A computer stores everything as numbers from 0 to 255, called **bytes**, and their meaning depends on the program that reads them. Three numbers can be a color, that is the amounts of red, green and blue, or a place in space. One number can be a character of a text (109 is m) or the height of a sound wave at one moment. A list made for one of these uses can be read as another. The videos were made in three steps: a source was chosen, it was read as a list of numbers, and the list was sent as frames, the still images of which a video consists, or as sound. The list can be recovered from the video, and with it the source.

## A worked example: LOCK <span id="from-a-picture-to-frames-lock"></span> <span id="pictures"></span> <span id="from-picture-or-model-to-frames"></span><span id="pictures-recordings-and-posting"></span><span id="picture-videos"></span><span id="1-start-with-a-picture"></span><span id="1-the-picture"></span><span id="2-conversion-to-one-pixel-per-frame"></span><span id="2-take-it-apart-one-pixel-per-frame"></span><span id="one-video-from-source-to-upload"></span><span id="worked-example"></span>

[[lock|LOCK]] is a video of 27 minutes 24 seconds, posted on July 18, 2015. It shows one plain color after another, each with a small dark dot.

::image analysis/how-made-page/frames.png | The way from a picture to frames, with LOCK as the example. The upper part shows the picture recovered from the video, and the lower part ten of its pixels and the eight frames that show them. These pixels begin with number 23,619, in the 95th row, and are not the one followed in the text below. The frames are the video's own

These three steps, and the change of speed that followed them, are given here for one pixel. Rows, columns, pixels and frames are counted from 0.

1. **Source.** A picture of 250 rows and 250 columns, which has not been found. What it shows is [[lock#what-does-it-show|unknown]]. The pixel in row 126 and column 168 is a dull red: red 122, green 59, blue 80.
2. **List.** The pixels were read like a page, from left to right and from top to bottom. This one is number 126 × 250 + 168 = 31,668 of 62,500.
3. **Frames.** Each pixel became one frame of its color, and a dot was added.
4. **Speed.** The frames ran at 38 a second, but the video has 30 a second. Eight in every 38 were therefore left out, 13,158 in all, and 49,342 remain[@making-details-1]. Pixel 31,668 is shown by frame 25,001, at 13 minutes 53 seconds. The next frames show pixels 31,669, 31,670 and 31,672, and pixel 31,671 is lost.

The way from the video back to the picture has four steps:

1. **Colors.** Each of the 49,342 frames is reduced to its main color, and the dot is ignored.
2. **Row length.** It is [[composites#finding-the-width|measured from the colors]]. The brightness of every frame is compared with that of the frame a fixed distance earlier, which gives [[words#term-match-correlation-or-likeness|their likeness]]. Of all distances from 60 to 399 frames, 197 scores highest, at 0.73, and the median of all is 0.06 [@1].
3. **Rows.** A finer measurement gives 197.4 frames to a row[@true-sizes-3], and 49,342 ÷ 197.4 is 250 rows. In rows of 197, frame 25,001 is place 179 of row 126, because 126 × 197 + 179 = 25,001. It is thus in the row from which it came.
4. **Result.** In these rows the frames give the picture above, a [[composites|composite]]. With another length it falls apart into slanting lines.

That the frames are a picture of 249.7 to 250.0 rows is proven. That it had exactly 250 rows and 250 columns is very likely. The lost pixels cannot be counted, but a square picture requires 38 frames a second, a whole number, [[lock#lock-size|the losses in the video itself]] follow this speed, and [[lock#lock-size|another video of known width]] requires the same speed. The numbers of the pixels above rest on this size.

The command `python3 composite.py LOCK` draws the picture from the public file of 43 MB ([[repeat#lock|program, preparation and expected output]]). The [composite maker](/viewer#composites/one-offs/lock@197.4) shows the same picture in the browser, where the row length can be changed.

<span id="short-clips"></span>Series of short clips were made in the same way, with one clip of a few seconds in place of one frame. In [[brill|BRILL]], a series of short clips, the title gives the place of the pixel.

## Other sources <span id="the-principle"></span> <span id="the-kinds-of-source"></span>

The same three steps were applied to other kinds of source. The words "proven", "very likely" and "likely" have [[how-this-project-works#degrees-of-certainty|fixed meanings]] on this site.

| Source | Sent as | Example | Knowledge of the source |
| --- | --- | --- | --- |
| Picture | Frames, one pixel each | LOCK, above | The size in many cases. No original has been found |
| 3D model | Frames, one corner each | [CULLET](#3d-shapes) | The shape, and [[programs|often the program]] |
| Text | Sound, one character to a height | [The poem](#text) | Mostly read |
| Computer file | Sound, one byte to a height | [LOCK's left channel](#computer-files) | [[making-details#computer-files|Thirteen files are known by name]]; two of them are versions of one file |
| Recording | Sound, cut, slowed or repeated | [The voice](#recordings) | [[delock#the-music-is-homesick|A dance record of 1922]] is identified (proven). The voice is not |

### A 3D model: CULLET <span id="from-a-3d-model-to-frames-cullet"></span> <span id="3d-shapes"></span> <span id="3-or-start-with-a-shape"></span><span id="3-shapes-in-place-of-pictures"></span><span id="three-dimensional-shapes"></span>

A 3D model is a list of flat faces, and each face is a list of corners. A corner is a place in space, given by three numbers, and can therefore be shown as a color, in which red is the distance across, green the height and blue the depth. In [[cullet|CULLET]] each face was cut into two triangles and sent as six frames.

::image analysis/how-made-page/shape.png | One face of CULLET, drawn from six frames at 2:27:00, and the whole object. The faces were shaded by this project | 3D: models/cullet-surface@-0.62,0.42,1.7

Read as places, the 521,284 frames form one 3D object of 86,880 joined faces[@cullet-5], and CULLET's own sound holds [[cullet|the same list written out as text]][@cullet-4]. The model was very likely [[programs#blender|made in the 3D program Blender]] [@cullet-7]. [[3d-composites|Thirteen videos and series hold a shape in space]], eleven of them a 3D model and two a flat sheet.

### A text: the poem <span id="from-text-to-sound-the-poem"></span> <span id="text"></span> <span id="text-and-the-poem"></span>

Five of the 20 videos of [[fend|FEND]] hold [[poem|a poem of 19 lines]] in their sound, which is heard only as faint throbs and clicks. Computers store each character as a number, 109 for the letter m. [[poem-extraction#three-places|Here three was added]], so that m becomes 112. Each number became one height of the wave, 100 of them a second.

::image analysis/diagrams-words/text-wave.png | The word "moon" in the sound of FEND 12, at 4:43. The dots are ten characters, between which the wave is a smooth curve

A program that is given no word of the poem [[poem-extraction#extraction-procedure|reads 565 of its 570 letters and punctuation marks]] [@poem-3], and three separately stored copies agree, so the reading is proven. In [[holdout|HOLDOUT]] and [[reset-strange-yd|RESET STRANGE YD]] a different noise, one second long, stands for each character of the same poem[@poem-4].

### A computer file: LOCK's left channel <span id="from-a-file-to-sound-locks-left-channel"></span> <span id="computer-files"></span> <span id="from-file-or-recording-to-sound"></span><span id="files-played-as-sound"></span>

Any file is a list of bytes and can therefore be opened as if it were a sound recording, with a buzz or a hiss as the result. The left side of LOCK's sound is very likely `Hearthstone.exe`, the program of a card game, read from its last byte toward the first, at 1,500 bytes a second. The program of a second game, Doom 3, was very likely laid over it[@lock-sound-4].

::image analysis/how-made-page/file-to-sound.png | The way from a file to a slowed sound, with LOCK as the example. The bytes are those of the genuine file. The wave is the video's, scaled to fit, at a clear place chosen for the drawing, where only high bytes form peaks

The speed fixes which byte should be heard at any moment. Forty pieces of the sound, spread over the whole video, were each compared with the whole file, and 38 [[lock#the-program-of-hearthstone|fit best within one byte of the calculated place]] [@lock-sound-4]. A later test [[lock-sound#random-passages|missed the criteria set beforehand]], so the program is graded very likely and not proven. The game's icon, which is stored inside the program, can also be [[making-details#a-check-on-this-site|seen in the sound]].

## Additions and changes <span id="what-was-added-or-changed"></span>

- **A voice.** <span id="recordings"></span>In most series of clips a voice says one letter or digit. It is [[unknown-voice#why-we-say-it-is-one-recording|one recording cut into 36 pieces]], A to Z and 0 to 9[@unknown-voice-1]. In eight series on Twitter, five of them with this voice and three with other sounds, [[posting-machine#random-numbers|a random number generator]] is proven to have selected the sound of each clip [@programs-5]. For YouTube the selection is not known.
- **Music and other recordings**<span id="slowed-repeated-and-mixed-sounds"></span><span id="4-add-sound"></span><span id="4-sound"></span> were slowed, repeated or mixed. One recording, a dance record of 1922, is in [[delock|DELOCK]], again in [[redloc|REDLOC]] and [[harvest|HARVEST]], slower each time[@redloc-3, harvest-sound-3].
- **Dots.** Most frames of one color carry small stray dots, which are not part of the picture. Their purpose is unknown.
- **Speed.** Many videos were made at one speed and saved at another, as LOCK was. As a result, frames were left out or shown twice.
- **Compression.** YouTube compresses every upload, which changes the numbers slightly. The source is therefore recovered approximately and not exactly.

<span id="5-name-it-and-post-it"></span><span id="5-naming-and-posting"></span><span id="a-check-on-this-site"></span><span id="development-of-the-methods"></span><span id="differences-between-years-and-channels"></span><span id="naming-and-posting"></span><span id="processing-by-youtube"></span><span id="statements-of-the-2022-account"></span><span id="what-the-2022-account-says"></span><span id="what-this-says-about-how-they-worked"></span><span id="working-habits-shown-by-the-videos"></span><span id="details"></span><span id="fold-a-check-on-this-site-the-icon-of-hearthstone-in-lock-s-sound"></span><span id="fold-corrections-to-this-page"></span><span id="fold-differences-between-years-and-channels"></span><span id="fold-frames-woven-pictures-lists-of-a-model-dots-and-changes-of-s"></span><span id="fold-lock-as-a-whole-from-its-sources-to-the-upload"></span><span id="fold-posting-changes-made-by-youtube-and-the-statements-of-2022"></span><span id="fold-sound-files-number-formats-speeds-loops-and-the-pages-of-the"></span>[[making-details|Methods in detail]] gives the exceptions, the figures of single videos and the differences between years and channels.

## The programs <span id="programs-and-methods-shown"></span><span id="programs-shown-by-the-evidence"></span><span id="techniques-and-programs"></span><span id="programs-and-formats"></span><span id="how-sure-are-we"></span><span id="certainty-of-each-part"></span><span id="evidence-in-detail"></span><span id="rival-explanations"></span><span id="dates-of-the-files-and-programs"></span><span id="settings-and-by-products"></span><span id="by-products-and-choices"></span>

Three programs are proven: [Blender](https://www.blender.org/), a free 3D program, for the model of [[breadth|BREADTH]] [@breadth-2]; [Audacity](https://www.audacityteam.org/), a free sound editor, for the sound of [[locus|LOCUS]] [@locus-15]; and Microsoft's platform .NET, [[posting-machine#random-numbers|whose random number generator]] selected the sounds of the eight series on Twitter named above[@posting-machine-6]. A script very likely posted the short clips. The program that made the frames is unknown, and no script by the creator has been found. [[programs|Programs that made the videos]] gives the evidence, the alternative programs and the versions.

## Open questions <span id="what-is-unknown"></span>

- **The program that made the frames, the dots and the change of speed.** It may have been a script, or [[programs#programs-not-shown|a program such as Max]].
- **The pictures and models used.** No original has been found.
- **The file in LOCK's right channel.** It is very likely [[lock#the-right-channel|an uncompressed file]], [[lock-sound#silent-stretches|likely of about 213,000 to 220,000 bytes]].
- **The reason for the choice of files.** They may have been picked for a reason, or simply have been at hand.
- **The working time.**<span id="time-needed"></span><span id="time-and-tools"></span> A script by this project builds the model of BREADTH again [[breadth#repeating-the-result|in a few seconds]]. The creator's time is not known.

[[decoding|Decoding, step by step]] carries out five examples from video to source.
