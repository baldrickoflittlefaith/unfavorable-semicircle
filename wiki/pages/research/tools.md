---
title: Tools
names: ["python script#scripts", "python scripts#scripts", "scripts#scripts"]
tags: [interactive]
order: 7
summary: "Every viewer on this site with its address, the program that reads the poem, the transcripts, and the scripts used more than once."
sources: [Tools, Files]
evidence:
  - transcripts/retranscribed.csv | the first channel
  - transcripts/brill-second-channel.csv | BRILL 50000 to 50099
  - transcripts/nil.txt | NIL
  - transcripts/point.txt | POINT
  - transcripts/twitter/el.csv | EL
  - transcripts/twitter/ria.csv | RIA
  - transcripts/twitter/lee.csv | LEE
  - transcripts/twitter/april-10.csv | April 10
---
The viewers run in the browser and need nothing else. The player, the composite maker, the 3D viewer and the sound viewer are linked at the top of every page, and when one of them shows a video, the links open the same video in the others. The other viewers stand in the menu, most of them under All videos and downloads. Most of the programs run on a computer from the project folder, of which [[downloading#complete-copy|a copy can be downloaded]]; those under [Programs that need no project files](#programs-that-need-no-project-files) run without it. Scripts that belong to one test are in the [[test-log]], and every file is in [[files|All project files]].

## Viewers in the browser <span id="in-the-browser"></span>

| Viewer | Address | What it does |
| --- | --- | --- |
| [Player](/viewer) | `/viewer` | Holds the longer videos and the numbered series, with sharp pixels and fast seeking. A button under the picture of a video opens the composite maker. The links beside it lead to the page on this wiki, the 3D view and the sound, and download the file |
| [Composite maker](/viewer#composites) | `/viewer#composites` | Turns a video into a picture, one pixel per frame. Dragging the edge changes the width, and "Calculate row length" [[making-composites#calculated-width|finds it from the colors]]. Decimal widths are accepted, and the result can be saved. One list holds all pictures and is shortened by typing part of a name or a number. The videos of a series are joined, and two numbers choose the first and the last video drawn. For the bar charts of [[stabilitory-newing|Stabilitory Newing]] each frame gives either its average color or [the height of one bar](/viewer#composites/belt@365,bar3). It also shows [spoken characters as colors](/viewer#composites/spoken/unnamed) |
| [[composite-gallery|Gallery of composites]] | `/wiki/composite-gallery` | Shows every known composite, flat, three-dimensional or made from sound. Two can be placed side by side or one over the other |
| [3D viewer](/3d) | `/3d` | Plots the colors of any video, composite or picture file as [[3d-composites|positions in space]]. It can play the points in the order sent, cut slices, average copies and show two shapes [[3d-composites#see-them-for-yourself|side by side]]. It also shows drawings made by this project, such as the parts of [STEM](/3d#models/stem-parts) and the filled faces of [CULLET](/3d#models/cullet-surface-smooth@-0.62,0.42,1.8) |
| [[sound-viewer|Sound viewer]] | `/wiki/sound-viewer` | Draws and plays the soundtrack of nearly every saved video, as a spectrogram, as a wave or as rows of pixels. Two can be compared. The address records the view, so a page can link to one moment of a sound, for example [the icon in LOCK's left channel](/wiki/sound-viewer#one-offs/lock&t=0.001333&s=180.2&ch=l&view=rows&px=128&w=256&slide=55&mirror=1&dark=1) |
| [[clip-wall|Wall of clips]] | `/wiki/clip-wall` | Shows every short clip held here as one square, in rows of any width. Pressing a square plays the clip |
| [[timeline-viewer|Timeline viewer]] | `/wiki/timeline-viewer` | Shows every known upload at its time, from years down to seconds, with the source of each time |
| [[compared|All series compared]] | `/wiki/compared` | One table of 107 series and long videos, with what has been measured of each. It can be sorted and filtered, and the address records the filters |
| [[decoding|Decoding, step by step]] | `/wiki/decoding` | Five worked examples, from the saved data, with a control for each step |

The search box at the top of each wiki page also opens one clip by its number: BRILL 1200, or 565612 for a clip of the [[original-series|original series]]. The same is possible in an address, as in [`/wiki/brill?video=1200`](/wiki/brill?video=1200).

Composites, 3D shapes and videos also appear inside the wiki pages. A composite there has a slider for the width. A 3D shape can be turned by dragging, and some have buttons that show or hide a part. A video from a series has its playlist beside it. Each has a link that opens it in the full tool, and the links under a video lead to its composite, its 3D view, its sound and the player.

## Programs that need no project files

These download public videos, check them, and repeat a main result. [[repeat|Repeating the work]] gives their results, times and assumptions.

::evidence analysis/repeat-page/get_files.py | downloads any video, series or season from the Internet Archive and checks it
::evidence analysis/repeat-page/composite.py | turns a video into its picture, and finds the row length and the repeated frames
::evidence analysis/repeat-page/shape.py | turns a video into a 3D model, and tests how its faces are joined and whether it is sent again
::evidence analysis/repeat-page/stem_discs.py | finds the discs in STEM by Blender's order of faces
::evidence analysis/repeat-page/lock_icon.py | draws the icon in LOCK's sound, in color
::evidence analysis/repeat-page/voice.py | names the character spoken in each clip
::evidence analysis/repeat-page/fire.py | compares a noise of season 15 with Unreal's fire effect
::evidence analysis/repeat-page/letters.py | compares the spoken letters with random picks and with English
::evidence analysis/disputed-pages/read_text.py | reads the words in the colors of PORT, RUN, NODE, NEO, AZO and DIFF from a video file

## Reading the poem

The program `read_poem.py` reads [[poem|the poem]] from the public copies of three videos, without being given any of its words. It needs Python 3 with numpy, ffmpeg, and 2 GB of free memory. Run in an empty folder, it downloads FEND 12, FOND 0 and MAX TEND from the Internet Archive (53 MB), checks each file against the published SHA-1, and prints the text:

```
python3 -m venv env
env/bin/python -m pip install numpy
env/bin/python read_poem.py
```

The expected output has 565 of the 570 letters and punctuation marks as in the corrected text. [[poem-extraction#checking-the-result|The page on the poem's extraction]] explains each step and the differences.

::evidence analysis/poem-page/read_poem.py | the program, with a comment on each step
::evidence analysis/poem-page/read_poem.txt | what it prints

## Transcripts

- [Original series and BRILL, corrected](/wiki/code/transcripts/retranscribed.csv): 77,423 rows, with the old label, the new label, and whether it was confirmed, corrected or filled in
- [BRILL 50000 to 50099](/wiki/code/transcripts/brill-second-channel.csv)
- [EL](/wiki/code/transcripts/twitter/el.csv), [RIA](/wiki/code/transcripts/twitter/ria.csv), [LEE](/wiki/code/transcripts/twitter/lee.csv) and [April 10](/wiki/code/transcripts/twitter/april-10.csv)
- [NIL](/wiki/code/transcripts/nil.txt) and [POINT](/wiki/code/transcripts/point.txt), as transcribed by the community
- [Complete characters of NIL, POINT, LEE, EL and RIA](/wiki/file/transcripts/generated/README.txt), calculated with the generator that selected them, lost clips included

## Scripts

Programs used more than once are in `tools/`, the video player is in `viewer/`, and the scripts of single tests are in `analysis/`. The top of each script says how to run it. Most need the project folder; [[downloading#local-paths|Downloading the videos]] names the public files that stand for its videos.

### Programs for a copy of the project <span id="programs-for-the-site"></span>

[[downloading#complete-copy|A complete copy of the project]] describes their use. The programs that make this website are listed under [[files#programs-for-the-site|All project files]].

::evidence setup.sh | prepares a new copy of the project on Linux, macOS and the Windows Subsystem for Linux: lists the programs that are missing, installs the Python packages, and on request builds this website without the videos
::evidence tools/get_videos.py | downloads the videos into a copy of the project, checks each file, and makes the data for the player, the viewers and this website
::evidence tools/get_threads.py | fetches the Reddit threads that this project read from the Wayback Machine, and compares each with the SHA-256 of the saved text. The threads themselves are not published
::evidence tools/get_fonts.py | downloads the 20 free font files that some tests read, in the versions used, and compares each with its SHA-256. The repository does not hold them

### Drawings in three dimensions

The program `tools/model.py` saves points, lines and filled faces as named parts, in a file ending in `.model.json`. After `viewer/clouds.py` and `wiki/build.py` have been run, the drawing can be turned on a page and in the 3D viewer, with one button for each part. The text at the top of the script gives an example.

::evidence tools/model.py | saves the drawing
::evidence analysis/stem-size/models.py | an example: the parts of STEM

### Programs for research

::evidence tools/inputs.py | records exactly which files a test used, and checks later whether they are unchanged
::evidence tools/copies.py | lists every copy held of a video and where each comes from, so that a file made here is not counted as a second copy
::evidence tools/log_entry.py | adds an entry to the test log, to the list of all tests and to the table of checked entries, at the same place in each
::evidence tools/transcribe.py | says which of the 36 characters is spoken in each clip in a folder; right on all 99 BRILL test clips
::evidence analysis/work-folder.sh | makes a folder in which the older test scripts can be run

## Other useful software

[Audacity](https://www.audacityteam.org/) for sound, [ffmpeg](https://ffmpeg.org/) for pulling frames and audio out of videos, and [yt-dlp](https://github.com/yt-dlp/yt-dlp) for saving them.
