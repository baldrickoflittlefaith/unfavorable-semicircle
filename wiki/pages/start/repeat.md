---
title: Repeating the work
also: {findings: }
tags: [method]
order: 2
section: research
summary: "How an outsider can check the main results on an ordinary computer, from the public videos: the preparation, a first check with the video LOCK, 25 further checks with their commands and decisive figures, and five that need a file or a program from elsewhere."
evidence:
  - analysis/repeat-page/v3/runs | what each command printed when the page was followed literally
  - analysis/repeat-page/v3/runs/times.txt | the time and memory of each
  - analysis/repeat-page/lock_shuffled.txt | LOCK with its frames in random order
  - analysis/repeat-page/lock_shuffled.py | the script for it
  - analysis/repeat-page/make_letters.py | makes the list of letters
  - analysis/repeat/compare_season8.txt | the characters of season 8 against the two transcripts
  - analysis/repeat/draw.py | draws the pictures from what the programs wrote
---
The videos of Unfavorable Semicircle hold pictures, texts, 3D models and computer files. Most of the videos are kept in two public collections of the Internet Archive, so the main results of this wiki can be checked without the help of this project and without any knowledge of programming. The [preparation](#preparation) ends with a first check, in which one short command turns the video [[lock|LOCK]] into a picture. The other checks follow in [a table](#the-checks). Four of the methods can also be followed in the browser, without any installation, in [[decoding|Decoding, step by step]]. For a single finding, [[proofs|Proofs of the findings]] names its programs in their order.

The programs were written by this project after the results were known, so a repetition shows that a result follows from the public files, and is not an independent discovery. Nobody outside the project is known to have run them. [[proofs#tests-of-the-commands|The commands were tested]] on December 25, 2026.

## Preparation <span id="first-program"></span><span id="requirements"></span>

### Step 1: a terminal

Commands are typed or pasted into a terminal, a window that accepts typed commands, and followed by Enter. On Windows it is called PowerShell, and `py` is typed in place of `python3`. On macOS it is called Terminal, and on Ubuntu it opens with Ctrl + Alt + T.

### Step 2: free programs

[Python 3](https://www.python.org) runs the programs, [numpy](https://numpy.org) adds arithmetic on long lists, and [ffmpeg](https://ffmpeg.org) turns a video into plain numbers. The check on the pictures of 2022 also needs Pillow, which opens picture files; the boxes "Check this page" name it, and any other addition, wherever a program needs it. ffmpeg must be version 5.1 or newer. The figures here were obtained with Python 3.14.10, numpy 2.5.5, Pillow 13.0.0 and ffmpeg 9.1, and another version may change a last digit.

<details class="data" markdown="1"><summary>Installation commands for Windows, macOS, Ubuntu, Debian, Fedora and Arch Linux</summary>

| System | Commands |
| --- | --- |
| Windows | `winget install Python.Python.3.13`<br>`winget install Gyan.FFmpeg`<br>Close the window, open a new one, then:<br>`py -m pip install numpy pillow` |
| macOS | Install Homebrew with the command shown at [brew.sh](https://brew.sh), follow the instructions it prints at the end, then:<br>`brew install python numpy pillow ffmpeg` |
| Ubuntu 24.04, Debian 12, or newer | `sudo apt update`<br>`sudo apt install python3-numpy python3-pil ffmpeg` |
| Fedora | `sudo dnf install python3-numpy python3-pillow ffmpeg-free` |
| Arch Linux | `sudo pacman -S python-numpy python-pillow ffmpeg` |

The installers may ask for consent, which is given with `y` and Enter. `sudo` asks for the password of the computer and shows nothing while it is typed. The commands follow the instructions of the makers; this project ran its programs on Arch Linux only.

</details>

Two commands check the installation. Each should print a version and no error:

```
python3 -c "import numpy; print(numpy.__version__)"
ffmpeg -version
```

### Step 3: a folder with the programs

A folder named `semicircle` is made in any place. The programs wanted are saved into it from the block below, under their own names, with the button "Download" in each box. The first check needs only `composite.py`. [[downloading|Downloading]] says where the whole project can be had.

<details class="data" markdown="1"><summary>The programs and their two small files, to be saved</summary>

::data analysis/repeat-page/composite.py | `composite.py`: a picture from the frames of a video ([whole file](/wiki/file/analysis/repeat-page/composite.py))
::data analysis/repeat-page/lock_icon.py | `lock_icon.py`: the icon in LOCK's sound ([whole file](/wiki/file/analysis/repeat-page/lock_icon.py))
::data analysis/originals-page/fresh.py | `fresh.py`: the two tests on the pictures of 2022 ([whole file](/wiki/file/analysis/originals-page/fresh.py))
::data analysis/repeat-page/read_text.py | `read_text.py`: text in colors ([whole file](/wiki/file/analysis/repeat-page/read_text.py)) <span id="fold-read-text-py-text-in-colours-whole-file"></span>
::data analysis/repeat-page/fire.py | `fire.py`: the fire effect ([whole file](/wiki/file/analysis/repeat-page/fire.py))
::data analysis/season-15-page/jpeg_labels.py | `jpeg_labels.py`: the JPEG picture ([whole file](/wiki/file/analysis/season-15-page/jpeg_labels.py))
::data analysis/repeat-page/voice.py | `voice.py`: the spoken letters ([whole file](/wiki/file/analysis/repeat-page/voice.py))
::data analysis/poem-page/read_poem.py | `read_poem.py`: the poem ([whole file](/wiki/file/analysis/poem-page/read_poem.py))
::data analysis/holdout-page/read_holdout.py | `read_holdout.py`: the longer poem ([whole file](/wiki/file/analysis/holdout-page/read_holdout.py))
::data analysis/repeat-page/letters.py | `letters.py`: the count of the letters ([whole file](/wiki/file/analysis/repeat-page/letters.py))
::data analysis/repeat-page/letters.txt | `letters.txt`: the letters of ten seasons, needed by `letters.py` ([whole file](/wiki/file/analysis/repeat-page/letters.txt))
::data analysis/repeat-page/shape.py | `shape.py`: STEM and CULLET ([whole file](/wiki/file/analysis/repeat-page/shape.py))
::data analysis/repeat-page/stem_discs.py | `stem_discs.py`: the discs in STEM ([whole file](/wiki/file/analysis/repeat-page/stem_discs.py))
::data analysis/repeat-page/breadth_check.py | `breadth_check.py`: the steps of BREADTH ([whole file](/wiki/file/analysis/repeat-page/breadth_check.py))
::data checks/breadth/breadth_cube.txt | `breadth_cube.txt`: a cube, needed by `breadth_check.py` ([whole file](/wiki/file/checks/breadth/breadth_cube.txt))
::data checks/clean/clean_words.py | `clean_words.py`: the words in the sound of CLEAN ([whole file](/wiki/file/checks/clean/clean_words.py))
::data checks/dual/dual_sentence.py | `dual_sentence.py`: the sentence in the sound of DUAL ([whole file](/wiki/file/checks/dual/dual_sentence.py))
::data checks/posting-machine/random_letters.py | `random_letters.py`: the random numbers behind the letters ([whole file](/wiki/file/checks/posting-machine/random_letters.py))
::data checks/posting-machine/nil.txt | `nil.txt`: the characters of NIL, needed by `random_letters.py` ([whole file](/wiki/file/checks/posting-machine/nil.txt))
::data checks/fend/fend_shape.py | `fend_shape.py`: the shape of FEND and the order of its squares ([whole file](/wiki/file/checks/fend/fend_shape.py))
::data checks/harvest/harvest_reservoir.py | `harvest_reservoir.py`: the reservoir in HARVEST ([whole file](/wiki/file/checks/harvest/harvest_reservoir.py))
::data checks/broad/broad_icons.py | `broad_icons.py`: the icons in the sound of BROAD ([whole file](/wiki/file/checks/broad/broad_icons.py))
::data checks/locus/locus_library.py | `locus_library.py`: the file in the sound of LOCUS ([whole file](/wiki/file/checks/locus/locus_library.py))
::data checks/brine/brine_libraries.py | `brine_libraries.py`: the files in the sound of BRINE ([whole file](/wiki/file/checks/brine/brine_libraries.py))
::data checks/lock-sound/lock_doom3.py | `lock_doom3.py`: Doom 3 in the sound of LOCK ([whole file](/wiki/file/checks/lock-sound/lock_doom3.py))
::data checks/broad/broad_files.py | `broad_files.py`: the files in the sound of BROAD ([whole file](/wiki/file/checks/broad/broad_files.py))
::data checks/crem/crem_order.py | `crem_order.py`: the order of the lines in CREM ([whole file](/wiki/file/checks/crem/crem_order.py))

`random_letters.py` also reads [`point.txt`](/wiki/file/checks/posting-machine/point.txt), [`lee.csv`](/wiki/file/checks/posting-machine/lee.csv), [`el.csv`](/wiki/file/checks/posting-machine/el.csv) and [`ria.csv`](/wiki/file/checks/posting-machine/ria.csv). `harvest_reservoir.py` needs the picture [`satellite-cut.png`](/wiki/file/checks/harvest/satellite-cut.png).

</details>

<details class="data" markdown="1"><summary>Commands that copy all files from the repository, for Linux and macOS</summary>

They are given in the main folder of the repository:

```
mkdir semicircle
cd analysis/repeat-page
cp composite.py lock_icon.py read_text.py fire.py voice.py ../../semicircle
cp letters.py letters.txt shape.py stem_discs.py ../../semicircle
cp breadth_check.py breadth_cube.txt get_files.py ../../semicircle
cd ../..
cp analysis/repeat/files.tsv analysis/repeat/clips.tsv semicircle
cp analysis/poem-page/read_poem.py analysis/holdout-page/read_holdout.py semicircle
cp analysis/season-15-page/jpeg_labels.py analysis/originals-page/fresh.py semicircle
cp analysis/forgery-test/OUR-FAKE-lock-better-not-original.png semicircle
cp analysis/forgery-test/OUR-RECONSTRUCTION-brill-not-original.png semicircle
cp checks/clean/*.py checks/dual/*.py checks/fend/*.py checks/broad/*.py semicircle
cp checks/brine/*.py checks/lock-sound/*.py checks/locus/*.py checks/crem/*.py semicircle
cp checks/posting-machine/random_letters.py checks/posting-machine/*.txt semicircle
cp checks/posting-machine/*.csv checks/harvest/harvest_reservoir.py semicircle
cp checks/harvest/satellite-cut.png semicircle
cd semicircle
```

</details>

### Step 4: a first run, with LOCK

`cd` followed by the path of the folder leads the terminal into `semicircle`. The first command is given there:

```
python3 composite.py LOCK
```

The program downloads the video, 43 MB, which can take many minutes without a sign of progress. It then compares the checksum, a short number calculated from the whole file, with that of the public file, and stops if they differ. The calculation itself takes about 2 seconds.

### Step 5: the comparison

The program writes the picture `LOCK.png`, which should look like [the one shown below](#lock). It also prints several figures, of which the row length decides: 197, at a likeness of 0.72. For every other check, the figures printed are compared with the last column of [the table](#the-checks). The sections after it hold the full outputs and what each program assumes. With `-h` after its name, a program prints its purpose and needs and downloads nothing.

<details class="data" markdown="1"><summary>If an error message appears, or nothing can be installed</summary>

- `No module named 'numpy'`: numpy is missing, or belongs to another copy of Python. Step 2 is repeated. The same holds for `'PIL'`, which is Pillow.
- `This program needs ffmpeg`: ffmpeg is missing, or the terminal was open while it was installed. A new terminal is opened.
- `Unrecognized option 'fps_mode'`: ffmpeg is older than 5.1, as on Ubuntu 22.04.
- `can't open file ... composite.py`: the terminal is in another folder.
- `There is no file ... in this folder`: the name after the command is wrong. Capital letters count, and names with a space need quotation marks.
- `is not the file expected`: the download was incomplete. The video is deleted and the program started again.
- `The download ... failed`: the archive did not answer, or there is no connection. The program is started again later, or the file is saved by hand from the address printed, under the name printed.
- `CERTIFICATE_VERIFY_FAILED`: on macOS, Python from python.org was used. `Install Certificates.command` in its folder under Applications has to be run once.
- `externally-managed-environment`, or no right to install programs on Linux or macOS: numpy can be kept inside the folder. After the two commands below, `env/bin/python` is typed in place of `python3`. On Ubuntu and Debian the first command needs the package `python3-venv`. ffmpeg must still be present.

```
python3 -m venv env
env/bin/python -m pip install numpy pillow
```

A program can be stopped with Ctrl + C and started again. Complete files are not downloaded twice.

</details>

### The project's folder <span id="project-folder"></span>

The programs on this page and in the boxes "Check this page" need no copy of the project. The commands in the notes under "Sources and programs" name most files by their path in the project's folder, and are given in that folder. {repository} The folder holds no videos. In it, `python3 tools/get_videos.py` shows [[downloading#complete-copy|what can be downloaded]], and with `--series locus`, for example, saves one series where the programs expect it. Words in capitals in a command, such as `WORK` or `PYTHON`, stand for a folder or a program that the reader supplies.

## The checks <span id="overview-of-the-programs"></span><span id="choosing-a-check"></span><span id="checks-with-small-downloads"></span><span id="checks-with-downloads-of-43-to-236-mb"></span>

The easiest and most convincing checks come first, and the first three share one download of 43 MB. All commands are given in the folder that the [preparation](#requirements) sets up, and a program downloads its own videos, except where a note says otherwise. The last column also gives the value for a wrong place, a wrong order or an imitation. The **likeness** of two lists of numbers is their correlation, which is 1 when they are identical and about 0 when they are unrelated.

| Result | Videos | Time | Command | Expected output |
| --- | --- | --- | --- | --- |
| [Picture in LOCK](#lock) | LOCK, 43 MB | 2 s | `python3 composite.py LOCK` | A picture. Row length 197 at 0.72; middle of all lengths 0.03 |
| [Icon in LOCK's sound](#an-icon-from-sound) | The same file | 1 s | `python3 lock_icon.py` | The same emblem in nine sizes. Row length 256 at 0.90; elsewhere 0.20 |
| [LOCK's copy of 2022](#pictures-of-2022) | The same file, and [four pictures](#pictures-of-2022) | 2 s | `python3 fresh.py` | Quarter turn in unseen pixels 0.102 and 0.106; imitation −0.017 and 0.012 |
| [BRILL's copy of 2022](#pictures-of-2022) | The same pictures | | The same command | Rhythm 2 degrees out of place; imitation 44 |
| [Text in DIFF](#hidden-text) | DIFF, 1 MB | 1 s | `python3 read_text.py DIFF` | The Gettysburg Address |
| [Text in PORT](#hidden-text) | PORT, 64 MB | 1 s | `python3 read_text.py PORT` | "help me" |
| [Fire effect](#a-computer-file-from-noise) | ♐917263, 0.1 MB, and an Unreal file | 1 s | `python3 fire.py` | Likeness 0.990; the file backward 0.226 |
| [JPEG picture](#jpeg) | ♐970558, 0.1 MB | 1 s | `python3 jpeg_labels.py` | Labels at 0.85; in shuffled order 0.42 |
| [One voice recording](#letters-from-the-voice) | Ten clips, 2 MB | 1 s | `python3 voice.py` | L97S86MJH, each at 0.984 or more; wrong places at most 0.877 |
| [The poem](#poem) | FEND 12, FOND 0, MAX_TEND, 53 MB | 25 s | `python3 read_poem.py` | A poem of 19 lines. Of its 570 letters and punctuation marks, five are wrong ([how they are counted](#poem)) |
| [The longer poem](#holdout) | HOLDOUT, 62 MB | 17 s | `python3 read_holdout.py` | 34 noises; own kind 0.925 or more, others 0.202 or less |
| [Pictures in PORT and BRILL 49999](#pictures-from-colours) | Both, 86 MB | 7 s | `python3 composite.py PORT "BRILL 49999"` | 332 × 332 pixels; 50.00 rows |
| [Picture in HARVEST](#harvest) | HARVEST, 389 MB, [fetched first](#harvest) | 37 s | `python3 composite.py ♐HARVEST-Zi0Xvn2AeFc.webm` | 700 × 700 pixels |
| [Letters as random picks](#letters-as-random-picks) | None | 1 s | `python3 letters.py` | Unevenness 1,342; random picks 1,296, English 71,719 |
| [Shape in STEM](#a-shape-from-colours) | STEM, 73 MB | 55 s | `python3 shape.py` | Three rounds, 0.974 and 0.976; elsewhere 0.683 |
| [Blender's order in STEM](#the-order-of-blender) | The output of `shape.py` | 1 s | `python3 stem_discs.py` | Seven discs, 90.5% to 99.4%; elsewhere 36.7% |
| [Faces of CULLET](#cullet) | CULLET, 236 MB | 29 s | `python3 shape.py CULLET` | Faces join in fours: 100.0, 99.9, 100.0, 0.1% |
| [Steps of BREADTH](#breadth) | BREADTH 1, 62 MB | 3 min | `python3 breadth_check.py` | 96.2% in order, 4.2% surplus; wrong seeds 9.0% to 28.8% in order |
| [Season 8 of the letters](#season-8) | 261 clips, 37 MB, [fetched first](#season-8) | 11 s | `python3 voice.py season8` | 261 clips, 0 not decided; lowest 0.974, wrong places 0.881 |
| [Words in CLEAN's sound](#clean) | CLEAN 0, 8 MB | 10 s | `python3 clean_words.py download` | "stabilitory", "hold", "testing", "no_results". 0.153 from whole numbers; the control 0.180 |
| [Sentence in DUAL's sound](#dual) | DUAL 5, 60 MB | 7 s | `python3 dual_sentence.py download` | THEREISALWAYSMORE, 22 times. The heights miss by 0.050; random heights by 0.111 |
| [Random numbers behind the letters](#random-numbers) | None | 1 s | `python3 random_letters.py nil.txt` | All 30,009 characters of the transcript of 2016; moved by one place 814 |
| [Shape in FEND](#fend) | FEND 1, 4 MB | 8 s | `python3 fend_shape.py download` | Rows of 99 squares, 0.9983; rows of 98 and 100, 0.940 |
| [Blender's order in FEND](#fend) | FEND 1 to 19, 91 MB | 46 s | `python3 fend_shape.py download all` | Likeness 0.87, shuffled 0.00. The same order of boxes is best at six halvings |
| [Reservoir in HARVEST](#harvest-reservoir) | HARVEST, 389 MB, [fetched first](#harvest) | 36 s | `python3 harvest_reservoir.py ♐HARVEST-Zi0Xvn2AeFc.webm satellite-cut.png` | Likeness 0.611; at 846 other places at most 0.142 |
| [Icons in BROAD's sound](#broad-icons) | BROAD 0, 41 MB | 10 s | `python3 broad_icons.py download` | Rows of 48 pixels, which none of 300 other places has |

### Checks that need a further file or program

The first four of these checks compare a sound with a program file, which this project may not share. The reader supplies a copy. The check verifies that it is the right one, never runs it and prints nothing from it. Without the file it says where it is found, and stops.

| Result | Videos | Also needed | Time | Command | Expected output |
| --- | --- | --- | --- | --- | --- |
| [LOCUS plays a browser engine](#files-as-sound) | LOCUS 3, 133 MB | `libcef.dll` | 32 s | `python3 locus_library.py libcef.dll` | Found at 8 of 8 moments; backward at none |
| [BRINE plays two](#files-as-sound) | BRINE 4 and 6, 2 MB | `Qt5WebKit.dll`, `libcef.dll` | 13 s, 22 s | `python3 brine_libraries.py Qt5WebKit.dll` | Found at 8 of 8 moments; backward at none |
| [LOCK plays Doom 3 backward](#files-as-sound) | LOCK, 43 MB | `DOOM3.exe` | 9 s | `python3 lock_doom3.py DOOM3.exe` | Found at 14 of 20 moments; forward at none |
| [BROAD plays Silverlight](#files-as-sound) | BROAD 0, 41 MB | Four files | 2 to 16 s | `python3 broad_files.py agcore.dll` | Found at 19 of 40 moments; backward at none |
| [CREM reads the poem in order](#crem) | CREM, 1 MB, [fetched first](#crem) | A speech program, 3 GB | 17 s with a graphics card | `python3 crem_order.py CREM-XCDr5WjuMbw.webm` | 0 of 100 wrong orders fit as well; on other speech 25 |

### Time, memory and disputed videos

The times were measured on December 25, 2026, on a computer with 12 processor threads, without the downloads. With about twice as much other work as that computer could do at once, the same commands took up to 13 times as long. The poem needs 2 GB of free memory, HOLDOUT 0.8 GB, CLEAN 0.5 GB and the icons of BROAD 0.4 GB, whereas the others stay below 0.3 GB. The checks of the second table take up to 1.3 GB, and CREM 8 GB. All downloads of the first table together are about 1.3 GB.

DIFF and PORT come from the [[third-channel|third channel]], which has no established connection with the creator, and CULLET is [[cullet#the-channel|likely the creator's]]. The checks show what the videos hold, and do not concern who made them.

## Pictures

### LOCK <span id="lock"></span><span id="lock-a-picture-from-the-frames"></span>

[[lock|LOCK]] shows one flat color after another for 27 minutes. The program joins the frames, the single images of the video, into one picture, a [[composites|composite]] with one pixel for each frame. The length of a row is the distance at which the colors resemble each other most[@1]. The picture is written as `LOCK.png`:

::image analysis/repeat-page/lock-output.png | `LOCK.png` as the program writes it, 197 × 250 pixels, each drawn as 3 × 3. It is narrower than [[lock#lock-size|the original of 250 × 250]], because pixels are missing in every row

<details class="data" markdown="1"><summary>The full output for LOCK, and the test with the frames in random order</summary>

```
LOCK.mkv
   49342 frames, 30 a second
   no repeated frames
   row length 197: likeness 0.72
      ten frames shorter or longer: 0.50 and 0.52
      middle of all lengths from 30 to 12335: 0.03
   49342 pixels / 197.40 = 249.96 rows
   a row is not a whole number of frames: pixels were skipped when the video was saved
   IF the picture is square it is 250 x 250, and was played at 37.99 pixels a second
   IF it was played at 38 pixels a second, a row has 250.0 pixels
   wrote LOCK.png
```

The length is measured and not chosen, since every length from 30 to 12,335 is tried. The page [[lock|LOCK]] gives 0.73 and a middle value of 0.06, because its program tries only the distances from 60 to 399 and scales each comparison by itself. With LOCK's frames in random order, the highest likeness at any length was 0.02 in each of [three orders](/wiki/file/analysis/repeat-page/lock_shuffled.txt), so a picture does not appear by chance.

It is assumed that one frame is one pixel, in reading order. The two lines that begin with IF calculate the width in both directions from the speed of 38 pixels a second, so they do not prove it. The number of rows does not depend on them.

</details>

### PORT, BRILL 49999 and HARVEST <span id="pictures-from-colours"></span><span id="pictures-from-colours-port-and-brill-49999"></span><span id="harvest"></span>

The same program draws other videos of this kind[@2]. In [[port|PORT]] and [[harvest|HARVEST]] it finds and removes the repeated frames without being told of them, because the picture [[true-sizes|leans]] if they are left in. HARVEST is fetched first, with the [[downloading#lists-and-download-program|download program]] and its list:

```
python3 get_files.py files.tsv HARVEST --archive 2019
```

::image analysis/repeat/composites.png | The pictures of LOCK, PORT and BRILL 49999 side by side, not to scale. The file of BRILL 49999 is much wider, 2,370 × 150

The program prints the row length with the highest peak, which is not always the true one. For [[golden|GOLDEN]] it gives 1,540, about two rows of the true 769, and for [[rapid#from-the-video-to-the-drawing|RAPID]] 499 in place of 500. In both cases the frames happen to fill the wrong size almost exactly.

<details class="data" markdown="1"><summary>The full output for PORT, BRILL 49999 and HARVEST</summary>

Some programs print British spelling, such as "colour" and "metres", because a changed program would no longer agree with the checksum under which its result is cited.

```
PORT.mp4
   132269 frames, 30 a second
   one frame in 6 repeats the frame before it (number 4 of every 6, from 0)
   there the colour changes 0.000 times as much as elsewhere
   row length 332: likeness 0.65
      ten frames shorter or longer: 0.24 and 0.21
      middle of all lengths from 30 to 27556: -0.01
   110224 pixels / 332.00 = 332.00 rows
   the picture is 332 x 332
   wrote PORT.png
BRILL 49999.mp4
   39474 frames, 30 a second
   no repeated frames
   row length 790: likeness 0.86
      ten frames shorter or longer: 0.57 and 0.55
      middle of all lengths from 30 to 9868: 0.00
   39474 pixels / 789.50 = 50.00 rows
   a row is not a whole number of frames: pixels were skipped when the video was saved
   it is not square: 50 x 50 has fewer pixels than the video has frames
   IF it was played at 38 pixels a second, a row has 1000.0 pixels
   wrote BRILL 49999.png
```

```
♐HARVEST-Zi0Xvn2AeFc.webm
   525000 frames, 15 a second
   one frame in 15 repeats the frame before it (number 8 of every 15, from 0)
   there the colour changes 0.001 times as much as elsewhere
   row length 700: likeness 0.65
      ten frames shorter or longer: 0.49 and 0.48
      middle of all lengths from 30 to 122500: -0.00
   490000 pixels / 700.00 = 700.00 rows
   the picture is 700 x 700
   wrote ♐HARVEST-Zi0Xvn2AeFc.png
```

For PORT, "0.000 times as much" means that every sixth frame is an exact copy. Width and height are both measured, because no pixels are missing.

In BRILL 49999 pixels are missing, so only the number of rows is measured. At 38 pixels a second a row has 1,000, which is also the width of the picture formed by [[brill|the other videos of BRILL]], found without this video.

</details>

### The reservoir at the bottom of HARVEST <span id="harvest-reservoir"></span>

`harvest_reservoir.py` lays a satellite picture of [[harvest#the-reservoir|the reservoir La Grande 4]] over the bottom part of the picture. It compares the black areas of HARVEST with the brightness of the ground, and then moves the ground to 846 other places[@3]. The file `satellite-cut.png` was cut out by this project from a public map, Sentinel-2 cloudless 2020 by EOX IT Services GmbH. With the word `map` in its place the program calculates the address of the same rectangle from the coordinates, prints it and fetches the picture from the makers' server. The likeness is then 0.605, and at the 846 other places at most 0.151. The file name in the command is that of the video received.

::image analysis/readable-checks/harvest.png | `harvest_reservoir.png` as the program writes it. Above: rows 327 to 627 of HARVEST. Below: the ground, brightened. Satellite picture: [Sentinel-2 cloudless](https://s2maps.eu) 2020 by EOX IT Services GmbH, contains modified Copernicus Sentinel data, CC BY-NC-SA 4.0

<details class="data" markdown="1"><summary>The full output for the reservoir, and what is assumed</summary>

```
reading the video
   from frame to frame the colour changes by 36.3 levels; at the repeats by 0.06
   104,891 of 210,700 pixels are compared; 77% of them are black
likeness at the place itself: 0.611
CONTROL, the ground moved to 846 other places: at most 0.142
CONTROL, the ground mirrored, moved to 441 places: at most 0.107
CONTROL, the ground upside down, moved to 441 places: at most 0.096
CONTROL, the ground turned by half, moved to 441 places: at most 0.126
wrote harvest_reservoir.png
```

The program is given the rules for "black", for the specks and for the averages, and the place and the scale. The last two were found by [[test-log-pictures#does-harvests-bottom-panel-show-the-la-grande-4-reservoir|a search]] that this program does not repeat. It shows that the picture fits this place better than places up to 5 km away, whereas the statement that no other region of the Earth fits as well rests on the search. That the ground is La Grande 4 is read from a map, at 54.134° N, 73.120° W.

</details>

### The icon in LOCK's sound <span id="an-icon-from-sound"></span>

The left channel of LOCK's sound very likely plays [[lock#the-program-of-hearthstone|the program of the game Hearthstone]] backward, and [[lock-sound#the-hearthstone-icon|an icon]] is part of it. `lock_icon.py` turns the height of the sound into the four numbers of each pixel[@4] and writes `lock-icon-256.png` to `lock-icon-16.png`:

::image analysis/repeat/icons.png | The nine sizes, as written by the program. The bands across the larger ones come from other sounds and from changes in the level of the soundtrack

The places of the eight smaller pictures are calculated from the layout of an icon file. They would not show the same emblem if the first picture resembled an icon by chance.

<details class="data" markdown="1"><summary>The full output for the icon, and what is assumed</summary>

```
256 pixels:    1.22 to  175.98 s   each pixel resembles the one above it at 0.76
192 pixels:  179.08 to  277.38 s   each pixel resembles the one above it at 0.60
128 pixels:  278.78 to  322.47 s   each pixel resembles the one above it at 0.26
 96 pixels:  323.26 to  347.84 s   each pixel resembles the one above it at 0.50
 64 pixels:  348.20 to  359.13 s   each pixel resembles the one above it at 0.29
 48 pixels:  359.41 to  365.55 s   each pixel resembles the one above it at 0.33
 32 pixels:  365.67 to  368.40 s   each pixel resembles the one above it at 0.32
 24 pixels:  368.49 to  370.02 s   each pixel resembles the one above it at 0.43
 16 pixels:  370.09 to  370.78 s   each pixel resembles the one above it at 0.27

share of the pixels in which each of the four bytes is the highest
   (the see-through one is 255, so it should win): 65% 19% 0% 16%
row length from 60 to 399 at which the pixels most resemble those one row on:
   256, at 0.90; best more than ten away 0.20
```

It is assumed that one number of the file lasts 32 samples of the sound, which has 48,000 a second. The start at 1.218 seconds was found with the help of the real icon, so this is not an independent search. The row length of 256 is measured from the sound alone.

</details>

## The pictures of LOCK and BRILL posted in 2022 <span id="pictures-of-2022"></span>

In June 2022 the account @unfavorablesem [[june-2022|posted copies]] of LOCK and BRILL that hold more than any known video. [[had-the-originals|Two tests]] examine whether the additional parts are genuine or invented[@5]. Each looks for a pattern of the public part that an invented addition would be expected to lack.

- **LOCK.** The video lacks 13,158 of the 62,500 pixels. The public pixels slightly resemble those of the same picture [[had-the-originals#quarter-turn|turned by 90 degrees]], at 0.08 and 0.09. The unseen pixels do so too, at 0.102 and 0.106 for two pairs of colors. The highest value at 440 displaced positions is 0.024.
- **BRILL.** The videos show the top 160 of 1,000 rows. The places where the brightness changes crowd together [[had-the-originals#brill-rhythm|in a regular rhythm]] of 4.411 columns. It continues in the 840 unseen rows with a strength of 11.2, where a random order gives about 1. Its place there differs by 2 degrees from that in the public rows, where 360 degrees are one full period.

::image analysis/originals-page/turn-map.png | Likeness of LOCK's colors with their own quarter turn. A genuine picture has one bright square in the middle, and the imitation has none. The figures are from the stored test, which removes the surroundings with other weights than `fresh.py`

This project's own imitations fail both tests. The result is "very likely" and not "proven", because a forger who knew of both patterns could have built them in. The tests do not show [[had-the-originals#why-it-matters|who posted the pictures]].

The program `fresh.py` downloads nothing. It needs `LOCK.mkv`, which the first check leaves in the folder, and four pictures beside it. If one is missing, the program names it and where it is found.

| File | Source |
| --- | --- |
| `june_22_LOCK_version.png` | [The community's wiki](https://raw.githubusercontent.com/ufscwiki/Unfavorable-Semicircle-Wiki/11faeac78f2c42f5e60aa6acdebf613c1cdb5f5e/docs/june_22_LOCK_version.png), 0.1 MB |
| `june_22_brill_composite.jpg` | [The community's wiki](https://raw.githubusercontent.com/ufscwiki/Unfavorable-Semicircle-Wiki/11faeac78f2c42f5e60aa6acdebf613c1cdb5f5e/docs/june_22_brill_composite.jpg), 0.4 MB |
| `OUR-FAKE-lock-better-not-original.png` | [This project's imitation of LOCK](/wiki/file/analysis/forgery-test/OUR-FAKE-lock-better-not-original.png), 0.2 MB |
| `OUR-RECONSTRUCTION-brill-not-original.png` | [This project's imitation of BRILL](/wiki/file/analysis/forgery-test/OUR-RECONSTRUCTION-brill-not-original.png), 1.2 MB |

<details class="data" markdown="1"><summary>The lines of the output that decide, how to read them, and the weaker test of BRILL's rows</summary>

For LOCK these are the four lines "less its surroundings", at the words "at least one lost":

| Picture and colors | At least one pixel unseen | Highest of 440 other moves |
| --- | --- | --- |
| Copy of 2022, red minus green | 0.102 | 0.024 |
| Copy of 2022, green minus blue | 0.106 | 0.024 |
| Imitation, red minus green | −0.017 | 0.019 |
| Imitation, green minus blue | 0.012 | 0.021 |

For BRILL they are the lines with "apart":

| Picture and direction | Strength, public rows | Strength, unseen rows | Distance of the two places |
| --- | --- | --- | --- |
| Copy of 2022, columns | 8.1 | 11.2 | 2 degrees |
| Imitation, columns | 6.8 | 7.4 | 44 degrees |
| Copy of 2022, rows | 4.7 | 7.2 | 3 degrees |
| Imitation, rows | 3.4 | 6.2 | 71 degrees |

The rows are weaker evidence than the columns. Among all other periods from 3 to 8 the best reaches 6.3, close to the 7.2 of the rhythm, whereas for the columns it is 4.1 against 11.2. The first form of the row test also failed, as [[had-the-originals#brill-test|the page on the two pictures]] reports.

With numpy 2.4.6 the distances are 2, 45, 2 and 70 degrees. Some changes of brightness lie exactly on the threshold of 12 levels, and versions of numpy round them differently.

The public rows are taken here from the top 160 rows of the copy itself. The page on the two pictures also compares with the videos.

The two periods, 4.411 and 4.419, are given to the program. It also tries all periods from 3 to 8 in the unseen rows alone, and finds 4.410 and 4.419 as the strongest.

The [whole output](/wiki/file/analysis/repeat-page/v3/runs-changed/fresh-py.txt) has the other lines.

</details>

## Texts <span id="hidden-text"></span><span id="text-in-the-colours-diff-and-port"></span>

### DIFF and PORT

`read_text.py` turns the colors of [[diff|DIFF]] and the black and white frames of [[port|PORT]] into characters by [ASCII](https://en.wikipedia.org/wiki/ASCII), the usual numbering, in which 65 is A[@6]. It is given no word.

<details class="data" markdown="1"><summary>The output for DIFF, of which only the start is shown, and for PORT</summary>

```
every sixth frame repeats, place 5; 1025 frames left
1019 of 1025 characters are ordinary ones

FFotr score and teven yeaas `go, our fathurs broght forth
upon this continent a new nation:  conceived in liberty, and
dedicated to the proposition that all mem are crebted equal.

Now we are engaged in a great civil war. . .tetting whether
that oation, or any nation to!conceived and0so dedhcated- . .
...
```

```
every sixth frame repeats, place 4; 2500 frames left
frame 18 = row 1, place 18: help me
```

The errors are in the video, [[diff|47 of 1,024 characters]], most of them in the first line. If the colors held no text, only about 4 in 10 would be ordinary characters. In PORT every one of the first 2,500 frames is tried as a start, and only one gives a word.

</details>

<span id="two-further-programs"></span>The same program reads [[neo|NEO]] and [[azo|AZO]] with `python3 read_text.py letters FILE`, and [[run|RUN]] and [[node|NODE]] with `python3 read_text.py marks FILE`. These videos are [[downloading#lists-and-download-program|downloaded separately]].

### The poem <span id="poem"></span>

`read_poem.py` reads [[poem|a poem of 19 lines]] from the sound of three videos and is given no word of it[@poem-1]. The last 19 lines printed are the poem, which begins "By the swing of the square man". It assumes rows of 236 characters, and that the first 25 marks in FOND are the letters b to z. [[poem-extraction#checking-the-result|Of 570 letters and punctuation marks]], five are wrong. The [full output](/wiki/file/analysis/poem-page/read_poem.txt) can be compared.

::evidence analysis/text-pages/score.py | counts the characters that differ in the saved output. It is run in the project's folder: `python3 -B analysis/text-pages/score.py FILE`

### The longer poem in HOLDOUT <span id="holdout"></span>

Each second of noise in [[holdout|HOLDOUT]] stands for one character. `read_holdout.py` sorts 5,495 pieces of noise by likeness, and is given the first 100 characters of the known poem and ten of its phrases. The words "bureaucracy" and "at a cost and", which the three earlier videos lack, should appear in the [output](/wiki/file/analysis/holdout-page/holdout.txt).

### The words in CLEAN <span id="clean"></span>

The right side of the sound of [[clean|CLEAN]] is a text file played as sound, in which each height of the wave is the number of a character. `clean_words.py` tries 5,000 readings and keeps the one whose heights lie nearest to whole numbers. It is given no word.

<details class="data" markdown="1"><summary>The full output for CLEAN, and what is assumed</summary>

```
1. the right side of the sound: 317141 heights, 300 a second
2. the sound repeats itself
   after 21 characters, at a likeness of 0.9797
   after 14213 characters, at a likeness of 0.9995: this is one whole round
3. in one round the loop of 21 is interrupted 7 times (the longest one is read below), by a passage of 22 24 24 23 23 22 32 characters
4. the reading in which the numbers are most nearly whole
   best: 0.153 from a whole number on average; characters moved by -0.112
         the loop          tabilitory...hold...s
         the interruption  .hold..-...testing...no_resultss
   next: 0.178 from a whole number on average; characters moved by +0.360
         the loop          fadljlwh?T&.BydtD-(L?
         the interruption  CxfrH'2)4#Qud{ljqL'.D?[oikvqmwow
   the numbers of the best reading:
      t=115.8 a=97.0 b=97.9 i=105.1 l=107.9 i=105.0 t=116.0 o=110.9 r=114.0 y=120.7 .=45.7 .=45.9 .=45.8 h=104.1 o=110.8 l=108.0 d=99.6 .=45.6 .=45.7 .=46.0 s=115.1
      .=46.1 h=104.0 o=111.0 l=107.8 d=99.6 .=45.5 .=45.7 -=45.4 .=45.7 .=45.5 .=45.8 t=116.0 e=100.8 s=115.0 t=116.0 i=104.9 n=109.8 g=102.7 .=45.7 .=45.8 .=46.0 n=110.0 o=110.8 _=95.1 r=114.2 e=101.0 s=115.1 u=117.0 l=108.1 t=116.0 s=115.0 s=114.9
5. CONTROL: the same search in the same sound with its pitches displaced at random
   best: 0.180 from a whole number on average; characters moved by +0.084
         the loop          yyIEFdO#8EsQ\?5Rb???n
         the interruption  \N9bc????zrG:GYO?5/i@fND`l????u|
   next: 0.184 from a whole number on average; characters moved by -0.356
         the loop          m?\CETe,/;cfOX)NP???z
         the interruption  Ci-^U????zw`3IFi?(*VTNf;Yb????w?
6. the whole text of the wiki's page (given, not read), laid over the whole sound
   298470 characters from 0.68 s on: likeness 0.9998
   CONTROLS, the same text with
      "testing" left out: 0.4607
      "gold" for "hold": 0.9997
      "stabilitory" backwards: 0.9683

The search is right if the best reading gives words and lies clearly nearer to whole numbers
than the next one and the control. Those two show how near a search comes by chance alone.
Part 6 shows that one text fits the whole sound. It cannot tell words apart that differ in
one letter, as "gold" shows. Part 4 can.
```

Capital letters, digits and signs in the other readings have no meaning; `?` is a number without a character. The mark printed as `-` in the best reading is a period whose height, 45.4, falls just below the limit. The program assumes 300 characters a second, and silence at the number 128. In step 6 the text is taken from [[clean#the-text-in-the-right-channel|the page on CLEAN]], so that step is a comparison and not a reading. It separates "hold" from "gold" only slightly, 0.9998 against 0.9997. The reading in step 4 gives the h directly: 104.1 and 104.0, where g would be 103.

</details>

### The sentence in DUAL <span id="dual"></span>

In the quiet parts of the sound of [[dual#the-sentence-in-the-sound|DUAL]] the wave rests at one height for about two seconds and then moves to the next. `dual_sentence.py` seeks the step of which all heights are whole multiples, and writes the multiples as letters.

<details class="data" markdown="1"><summary>The full output for DUAL, and what is assumed</summary>

```
1. the wave rests 425 times. The first 17 heights, where full height is 1:
   -0.1167 -0.1481 -0.1567 -0.1218 -0.1567 -0.1456 -0.1193 -0.1671 -0.1380 -0.1088 -0.1671 -0.1035 -0.1195 -0.1353 -0.1302 -0.1218 -0.1566
2. the heights are whole multiples of 0.002652
   they miss by 0.050 of a step on average; the best unrelated step misses by 0.134, and chance gives 0.25
   CONTROL, random heights in place of the 12 different ones, 200 times:
      the best step misses by 0.111 (middle) and 0.064 (lowest)
3. counted from silence at 128, the first 17 are
   84.0 72.1 68.9 82.1 68.9 73.1 83.0 65.0 76.0 87.0 65.0 89.0 82.9 77.0 78.9 82.1 69.0
   and as letters, a line for each quiet part:
    2:12.7  THEREISALWAYSMORE
    4:58.2  THEREISALWAYSMORE
    7:43.7  THEREISALWAYSMORE
   10:29.2  THEREISALWAYSMORE
   13:14.7  THEREISALWAYSMORE
   16:00.2  THEREISALWAYSMORE
   18:45.7  THEREISALWAYSMORE
   21:31.1  THEREISALWAYSMORE
   24:16.6  THEREISALWAYSMORE
   27:02.1  THEREISALWAYSMORE
   29:47.6  THEREISALWAYSMORE
   32:33.1  THEREISALWAYSMORE
   35:18.5  THEREISALWAYSMORE
   38:04.1  THEREISALWAYSMORE
   40:49.5  THEREISALWAYSMORE
   43:35.0  THEREISA
   44:11.9  LWAYSMORE
   46:41.6  THEREISALWAYSMORE
   49:27.1  THEREISALWAYSMORE
   52:12.6  THEREISALWAYSMORE
   54:58.1  THEREISA
   55:34.4  LWAYSMORE
   58:04.6  THEREISALWAYSMORE
   58:53.8  HEREISALWAYSMO
   60:22.1  HEREISALWAYSMO
   61:45.7  TRE
   62:27.4  REIS
   63:16.4  REIS
   64:18.1  THEREISALWAYSMOREISRE
   65:20.6  REIS
   65:42.9  REIS
   THEREISALWAYSMORE occurs 22 times. Where a line ends
   inside it, a burst of noise interrupts it
4. the one thing that is given. With silence at another number, the first 17 would be
   126: RFCPCGQ?JU?WQKMPC
   127: SGDQDHR@KV@XRLNQD
   128: THEREISALWAYSMORE
   129: UIFSFJTBMXBZTNPSF
   130: VJGTGKUCNYC[UOQTG

The reading is right if one step fits far better than all others and better than every
control, and if the letters then form words, of which the program knows nothing.
```

The pieces after 58:04 come from the end of the sound, where the recording was cut up. A set of random heights can by chance come near whole multiples, 0.064 in the best of 200 trials, but not as near as DUAL, 0.050. That the numbers form words is a second, separate sign. Silence is assumed to be the number 128. The loud noise between the quiet parts is not examined.

</details>

## Computer files played as sound <span id="a-computer-file-from-noise"></span>

### The fire effect in ♐917263

`fire.py` compares a short noise with `Blueprint_Effect_Fire.uasset`, a file of 8,332 bytes from the game engine [Unreal Engine](https://en.wikipedia.org/wiki/Unreal_Engine)[@7]. It fetches the file by its checksum from [Software Heritage](https://archive.softwareheritage.org), a public archive of source code, and never runs it.

::image analysis/repeat/fire.png | The 16 bytes of the file's serial number, which are random, and the same 16 read from the noise. They are 13 apart on average; two unrelated random numbers from 0 to 255 are 85 apart on average

<details class="data" markdown="1"><summary>The full output for the fire effect, and what is assumed</summary>

```
share of the energy above 2500 Hz: 0.10%
the file has 8332 bytes. Best likeness 0.990,
   with its first 48 bytes left out, 0.036 s into the sound
with the volume set, a number read from the noise is 6.4 off on average, of 255
bytes 81 to 96 of the file, its serial number, random when it was saved:
  file   161   71  194   28    6  138   12   67  189   13  188  229   87  245  101   20
  noise  144   62  224   35   -6  136   41   72  177   10  213  237   71  233  113   30
the same search with other contents:
   the file backwards 0.226
   its blocks of 64 bytes shuffled, best of 5, 0.088
```

The first 48 bytes are missing from the noise and are left out. The volume is unknown, so one volume is fitted to the whole noise. Some numbers read therefore fall below 0. The best of [[season-15-files#could-it-be-another-file|9,325 other Unreal files]] reaches 0.44.

It is assumed that the numbers of the file are heard on the left and right side in turn, 5,000 a second on each. The first line of the output supports this, because 5,000 numbers a second cannot make a pitch above 2,500 hertz.

</details>

### The JPEG picture in ♐970558 <span id="jpeg"></span>

`jpeg_labels.py` calculates how the fixed labels of a [JPEG](https://en.wikipedia.org/wiki/JPEG) file would sound, seeks them in the noise, and draws the layer of the picture that follows. [[season-15-files#from-sound-to-picture-970558|The page on season 15]] carries out the same steps by hand.

<details class="data" markdown="1"><summary>The first part of the output for the JPEG picture</summary>

```
the noise lasts 0.28 s, 12510 heights
the labels, 184 bytes, at 12314 places: best likeness 0.85 at 5978; 34 bytes before and after 0.75 and 0.74
   more than 200 bytes away: at most 0.30; half of all places are between -0.03 and 0.03
   the same bytes in shuffled order, best of 20 orders, each at all places: 0.42
after the labels 6335 heights remain. One bit for each of 128 x 128 blocks in three colours takes 6144 bytes
likeness of a bit with the one N bytes later: 45: 95% 47: 77% 48: 98% 49: 78% 51: 95%
the brightness of every eighth block, every fourth row (# is 1):
   . ####. . . . . . . . . . . . . 
   . ######. . . . . . ######. . . 
   . ########################. . . 
   . ############################. 
   . ##############################
   . ##############################
   ##################. . . ##. ####
...
```

A bit equals the one 48 bytes later in 98% of the cases, so a row has 48 bytes. The rest of the output is the layer, drawn with # and points.

</details>

### The icons in BROAD <span id="broad-icons"></span>

One of the files played in [[broad#silverlight|BROAD]] holds the emblem of Microsoft Silverlight as two uncompressed pictures. `broad_icons.py` finds the length of their rows from the sound alone and draws them.

::image analysis/readable-checks/broad-icons.png | `broad_icons.png` as the program writes it, enlarged. Each icon is drawn from its colors alone and then on gray where it is not solid. Left 48 × 48 pixels, right 16 × 16

<details class="data" markdown="1"><summary>The full output for the icons of BROAD, and what is assumed</summary>

```
The icon of 48 x 48, at 29:29.1
   the heights resemble themselves most after 192, with 0.54: 48 pixels of 4 heights
   CONTROL, 300 other places of the sound: 0 give a row of 192
   likeness to the genuine icon 0.696
   CONTROL, the genuine icon upside down 0.431, mirrored 0.451
   CONTROL, 1,000 other places of the sound: at most 0.252
The icon of 16 x 16, at 29:31.3
   the heights resemble themselves most after 64, with 0.68: 16 pixels of 4 heights
   CONTROL, 300 other places of the sound: 8 give a row of 64
   likeness to the genuine icon 0.710
   CONTROL, the genuine icon upside down 0.449, mirrored 0.505
   CONTROL, 1,000 other places of the sound: at most 0.270
wrote broad_icons.png

A row of the right length shows that a picture 48 or 16 pixels wide is there. That it
is the emblem of Silverlight is seen in the drawing, or measured with the library.
```

This is the output with a genuine copy of `Silverlight.ConfigurationUI.dll` as a second file. Without it the lines on the likeness to the genuine icon are left out. The small icon is weaker evidence, since 8 of 300 other places also give rows of 64 heights. The program is given 4,419.1909 bytes a second ([[broad#the-rate|measured in the sound]]), and the two moments, which were calculated from the genuine file, heard before and after the icons. The icons themselves were not used for this.

</details>

### Program files in LOCUS, BRINE, LOCK and BROAD <span id="files-as-sound"></span>

Four programs compare a sound with a file that the reader supplies. Two pieces of the sound, 6,000 bytes apart, are each laid on every place of the file. If the file is played there, the two best places also lie 6,000 bytes apart. By chance this happens about once in 87,000 to 15 million times, depending on the length of the file. As a control the pieces are read in the wrong direction.

All files were given out free of charge by their makers or publishers. The addresses are those found by this project, and whether they still work was not tested for this page.

| File | Version | Published in | SHA-256 begins |
| --- | --- | --- | --- |
| `libcef.dll`, for LOCUS | 3.2623.1395 | The server of the game Unreal Tournament, by Epic Games, a ZIP file of 1.4 GB | 78ce7104 |
| `Qt5WebKit.dll`, for BRINE 4 | 5.5.0 | [Shotcut 16.05](https://github.com/mltframework/shotcut/releases/download/v16.05/shotcut-win64-160501.exe), a free video editor. 7-Zip opens the installer | 2b1e9a06 |
| `libcef.dll`, for BRINE 6 | 3.2272.2029 | [BLUI 2.0](https://github.com/AaronShea/BLUI/releases/download/2.0/BLUI.2.0.Release.zip), a free add-on for the Unreal Engine | 100148a5 |
| `DOOM3.exe` | 1.3.1 | The [official patch 1.3.1](https://archive.org/details/Doom_3_1.3.1) of Doom 3. 7-Zip opens the installer | 0582aa56 |
| Four files of Silverlight, for BROAD | 5.1.20513.0 | Silverlight of July 2013; also on Microsoft's disc of Visual Studio 2013 | f4eff71d, 4cf65e14, d962eca1, fbeba8ed |

The full addresses, and the place of each file in its package, stand at the head of each program. The two files named `libcef.dll` are different versions.

<details class="data" markdown="1"><summary>The full outputs for LOCUS, BRINE, LOCK and BROAD, and how to read them</summary>

LOCUS 3:

```
libcef.dll is libcef.dll 3.2623.1395 as shipped by Epic Games, 73,048,064 bytes

LOCUS 3, 180 bytes a second
     time      best place of piece 1        and of piece 2, further by   backwards
    16:40   byte   1,990,541 at 0.95           +6,000 at 0.94   yes      0.10 and 0.11
    73:20   byte   2,602,541 at 0.95           +6,000 at 0.96   yes      0.10 and 0.10
   130:00   byte   3,214,541 at 0.96           +6,000 at 0.96   yes      0.10 and 0.10
   186:40   byte   3,826,541 at 0.97           +6,000 at 0.94   yes      0.10 and 0.10
   243:20   byte   4,438,541 at 0.95           +6,000 at 0.96   yes      0.11 and 0.10
   300:00   byte   5,050,541 at 0.95           +6,000 at 0.97   yes      0.10 and 0.14
   356:40   byte   5,662,541 at 0.94           +6,000 at 0.97   yes      0.11 and 0.11
   413:20   byte   6,274,541 at 0.95           +6,000 at 0.95   yes      0.10 and 0.10
   the two pieces lie 6,000 bytes apart, as they must, at 8 of 8 times
   CONTROL, the pieces read backwards: at 0 of 8 times

By chance two places would lie 6,000 bytes apart about once in 14,609,612 times,
so every "yes" shows that this file is played there.
```

BRINE 4:

```
Qt5WebKit.dll is Qt5WebKit.dll 5.5.0 as shipped with Shotcut, 30,462,464 bytes

BRINE 4, 5000 bytes a second
     time      best place of piece 1        and of piece 2, further by   backwards
     0:05   byte   5,532,267 at 0.88           +6,001 at 0.87   yes      0.13 and 0.10
     0:25   byte   5,632,268 at 0.84           +6,000 at 0.85   yes      0.10 and 0.12
     0:45   byte   5,732,268 at 0.88           +5,999 at 0.88   yes      0.11 and 0.20
     1:05   byte  27,440,352 at 0.90           +6,000 at 0.95   yes      0.70 and 0.66
     1:35   byte  27,590,352 at 0.96           +6,000 at 0.96   yes      0.68 and 0.68
     1:55   byte  27,690,353 at 0.95           +6,000 at 0.94   yes      0.69 and 0.69
     2:20   byte  27,815,353 at 0.94           +6,000 at 0.95   yes      0.67 and 0.71
     2:45   byte  27,940,352 at 0.89           +6,001 at 0.94   yes      0.66 and 0.71
   the two pieces lie 6,000 bytes apart, as they must, at 8 of 8 times
   CONTROL, the pieces read backwards: at 0 of 8 times

By chance two places would lie 6,000 bytes apart about once in 6,092,492 times,
so every "yes" shows that this file is played there.
```

BRINE 6:

```
libcef.dll is libcef.dll 3.2272.2029, 54,794,752 bytes

BRINE 6, 5000 bytes a second
     time      best place of piece 1        and of piece 2, further by   backwards
     0:05   byte  40,059,200 at 0.74           +5,999 at 0.82   yes      0.13 and 0.10
     0:25   byte  40,159,199 at 0.89           +6,001 at 0.85   yes      0.14 and 0.11
     0:45   byte  40,259,199 at 0.90           +6,001 at 0.67   yes      0.10 and 0.11
     1:05   byte  40,359,199 at 0.84           +6,000 at 0.89   yes      0.10 and 0.10
     1:35   byte  40,509,199 at 0.87           +6,001 at 0.86   yes      0.12 and 0.11
     1:55   byte  40,609,199 at 0.89           +6,000 at 0.86   yes      0.10 and 0.10
     2:20   byte  40,734,199 at 0.76           +6,000 at 0.80   yes      0.11 and 0.10
     2:45   byte  40,859,200 at 0.78           +5,999 at 0.86   yes      0.11 and 0.10
   the two pieces lie 6,000 bytes apart, as they must, at 8 of 8 times
   CONTROL, the pieces read backwards: at 0 of 8 times

By chance two places would lie 6,000 bytes apart about once in 10,958,950 times,
so every "yes" shows that this file is played there.
```

LOCK:

```
DOOM3.exe is DOOM3.exe 1.3.1, 5,836,800 bytes

LOCK, 1468 bytes a second
     time      best place of piece 1        and of piece 2, back by      not reversed
     5:00   byte   5,396,184 at 0.68           +6,000 at 0.58   yes      0.19 and 0.14
     6:06   byte   5,299,297 at 0.47           +6,000 at 0.28   yes      0.13 and 0.12
     7:12   byte   5,202,410 at 0.90           +6,000 at 0.73   yes      0.80 and 0.67
     8:18   byte   5,105,522 at 0.77           +5,999 at 0.87   yes      0.56 and 0.72
     9:24   byte   5,008,635 at 0.45           +6,000 at 0.46   yes      0.25 and 0.25
    10:30   byte   4,911,748 at 0.62           +5,999 at 0.62   yes      0.18 and 0.27
    11:36   byte   4,814,861 at 0.39           +6,000 at 0.55   yes      0.12 and 0.16
    12:42   byte   4,717,974 at 0.35           +6,000 at 0.36   yes      0.12 and 0.13
    13:48   byte   4,621,086 at 0.26       +1,875,518 at 0.10   no       0.10 and 0.10
    14:54   byte   4,524,200 at 0.25           +6,001 at 0.46   yes      0.11 and 0.13
    16:00   byte   4,862,965 at 0.13         +656,627 at 0.18   no       0.15 and 0.18
    17:06   byte   4,285,648 at 0.20          -38,778 at 0.10   no       0.15 and 0.10
    18:12   byte   4,233,538 at 0.37         +566,556 at 0.10   no       0.11 and 0.10
    19:18   byte   4,152,788 at 0.11         -171,614 at 0.11   no       0.14 and 0.15
    20:24   byte   4,039,763 at 0.77         +442,391 at 0.11   no       0.22 and 0.11
    21:30   byte   3,942,876 at 0.83           +5,999 at 0.81   yes      0.17 and 0.16
    22:36   byte   3,845,989 at 0.79           +6,000 at 0.85   yes      0.44 and 0.36
    23:42   byte   3,749,102 at 0.63           +6,000 at 0.72   yes      0.23 and 0.12
    24:48   byte   3,652,215 at 0.84           +6,000 at 0.74   yes      0.27 and 0.17
    25:54   byte   3,555,328 at 0.60           +6,000 at 0.58   yes      0.21 and 0.10
   the two pieces lie 6,000 bytes apart, as they must, at 14 of 20 times
   CONTROL, the pieces not reversed: at 0 of 20 times

By chance two places would lie 6,000 bytes apart about once in 1,167,360 times,
so every "yes" shows that this file is played there.
```

BROAD with `agcore.dll`:

```
agcore.dll is agcore.dll of Silverlight 5.1.20513.0, 7,174,288 bytes

BROAD 0, 4419 bytes a second
     time      best place of piece 1        and of piece 2, further by   backwards
     0:30   byte     130,553 at 0.29           +6,002 at 0.34   yes      0.18 and 0.19
     1:48   byte     311,096 at 0.94           +6,001 at 0.92   yes      0.09 and 0.11
     3:06   byte     655,792 at 0.50           +6,002 at 0.41   yes      0.13 and 0.14
     4:24   byte   1,164,644 at 0.48           +6,002 at 0.57   yes      0.22 and 0.25
     5:42   byte   6,735,826 at 0.23       -5,220,484 at 0.22   no       0.23 and 0.22
     7:00   byte   1,854,038 at 0.52           +6,002 at 0.53   yes      0.10 and 0.10
     8:18   byte   3,397,780 at 0.57           +6,001 at 0.53   yes      0.10 and 0.10
     9:36   byte   5,291,244 at 0.39           +6,001 at 0.43   yes      0.12 and 0.13
    10:54   byte   5,635,940 at 0.66           +6,001 at 0.72   yes      0.09 and 0.09
    12:12   byte   4,810,141 at 0.72       +1,927,402 at 0.31   no       0.09 and 0.32
    13:30   byte   6,154,042 at 0.63           +6,001 at 0.65   yes      0.21 and 0.09
    14:48   byte   6,498,738 at 0.50           +6,001 at 0.57   yes      0.10 and 0.11
    16:06   byte   6,735,858 at 0.26             -166 at 0.49   no       0.26 and 0.50
    17:24   byte   6,153,703 at 0.14          +38,778 at 0.12   no       0.14 and 0.11
    18:42   byte     153,326 at 0.15       +1,818,725 at 0.13   no       0.16 and 0.13
    20:00   byte   1,971,770 at 0.21       +4,684,845 at 0.12   no       0.22 and 0.12
    21:18   byte     152,034 at 0.11         +991,149 at 0.10   no       0.12 and 0.09
    22:36   byte   6,755,366 at 0.13             +205 at 0.15   no       0.12 and 0.17
    23:54   byte   1,422,084 at 0.48              +33 at 0.50   no       0.47 and 0.51
    25:12   byte   1,093,981 at 0.09       +5,808,402 at 0.09   no       0.09 and 0.09
    26:30   byte   1,972,646 at 0.24       +2,339,282 at 0.28   no       0.25 and 0.28
    27:48   byte   3,052,408 at 0.09       -1,818,719 at 0.11   no       0.09 and 0.10
    29:06   byte   5,241,055 at 0.09          +11,874 at 0.09   no       0.09 and 0.10
    30:24   byte   6,900,742 at 0.15         -163,717 at 0.13   no       0.17 and 0.15
    31:42   byte   3,985,371 at 0.90           +6,001 at 0.88   yes      0.09 and 0.10
    33:00   byte   4,330,068 at 0.82           +6,001 at 0.93   yes      0.14 and 0.10
    34:18   byte   4,674,765 at 0.69           +6,001 at 0.70   yes      0.10 and 0.09
    35:36   byte     153,363 at 0.11             +297 at 0.11   no       0.10 and 0.10
    36:54   byte     669,467 at 0.09       +3,086,298 at 0.09   no       0.09 and 0.09
    38:12   byte   6,575,432 at 0.10         -383,435 at 0.09   no       0.10 and 0.09
    39:30   byte   1,992,503 at 0.64           +6,001 at 0.88   yes      0.30 and 0.09
    40:48   byte   3,022,368 at 0.64           +6,001 at 0.60   yes      0.09 and 0.09
    42:06   byte   3,823,843 at 0.93           +6,001 at 0.93   yes      0.11 and 0.10
    43:24   byte   2,291,465 at 0.55           +6,002 at 0.50   yes      0.10 and 0.12
    44:42   byte   2,636,162 at 0.54           +6,001 at 0.47   yes      0.11 and 0.11
    46:00   byte   4,943,580 at 0.66           +6,002 at 0.42   yes      0.10 and 0.10
    47:18   byte   6,736,575 at 0.08         +164,636 at 0.09   no       0.08 and 0.09
    48:36   byte   6,902,480 at 0.16             +855 at 0.12   no       0.14 and 0.10
    49:54   byte   1,163,616 at 0.13       +5,406,182 at 0.11   no       0.13 and 0.10
    51:12   byte   1,973,363 at 0.11       -1,821,099 at 0.11   no       0.11 and 0.10
   the two pieces lie 6,000 bytes apart, as they must, at 19 of 40 times
   CONTROL, the pieces read backwards: at 0 of 40 times

By chance two places would lie 6,000 bytes apart about once in 1,434,857 times,
so every "yes" shows that this file is played there.
```

A "no" is not evidence against the file. BROAD changes from file to file, so at half of the moments another one is played. In LOCK some stretches of the file are empty or hold equal rows, and Hearthstone's program lies over it. `System.Windows.dll` is found at 11 of 14 moments, `Silverlight.ConfigurationUI.dll` at 9 of 9 and `System.Runtime.Serialization.dll` at 4 of 4. For these three the moments are taken from the map on [[broad#silverlight|the page on BROAD]]; for the other files they are evenly spaced.

The programs are given the number of bytes a second, and for LOCUS the assumption that the heights follow [A-law](https://en.wikipedia.org/wiki/A-law_algorithm), a telephone format. They do not show from which package the maker took a file. Hearthstone's program, also heard in LOCK, is not covered.

</details>

## The voice and its letters

### One recording of the voice <span id="letters-from-the-voice"></span>

In ♐100453 [[unknown-voice|a man]] reads 36 characters in 67 seconds. `voice.py` slides the sound of nine other clips along this reading[@8]. Each fits one place almost exactly, so the clips were cut from one recording and not spoken anew.

::image analysis/repeat/voice.png | Above: one clip of season 25 against every place in the reading. Below: 40 milliseconds of the two waves at the best place

<details class="data" markdown="1"><summary>The full output for the nine clips, and what is assumed</summary>

```
the reading: 66.8 seconds, 37 separate sounds, the last from 63.9 to 64.1 s
♐144804-svlAqjiUzrc.mp4   L  at 20.87 s, likeness 0.984, next best place 0.641
♐179311-UDHBtftiuEA.mp4   9  at 61.65 s, likeness 0.995, next best place 0.795
♐263552-uFH-sf2gRF4.mp4   7  at 58.74 s, likeness 0.987, next best place 0.573
♐545936-UiCdTZYaoTo.mp4   S  at 33.62 s, likeness 0.999, next best place 0.794
♐565612-GDfuArnoDqg.mp4   8  at 60.19 s, likeness 1.000, next best place 0.697
♐570992-ySoCtBw0WEI.mp4   6  at 56.98 s, likeness 1.000, next best place 0.491
♐581423-umLDW77h3i4.mp4   M  at 22.75 s, likeness 0.998, next best place 0.877
♐747731-P-qkAf383ts.mp4   J  at 17.18 s, likeness 0.991, next best place 0.617
♐844722-Ia1f-iTSaEo.mp4   H  at 13.77 s, likeness 0.992, next best place 0.634
in the order of the file names: L97S86MJH
9 clips with sound, 0 not decided
lowest likeness 0.984, middle 0.995; highest at any other place 0.877
```

A best likeness below 0.85 is printed as `?`. It is assumed that the man reads A to Z and then 0 to 9, and no other label is used. The [[original-series#seasons|table of seasons]] gives the same nine letters in the order of posting.

</details>

### Season 8 of the letters <span id="season-8"></span>

The same program names the 261 clips of [[original-series#seasons|season 8]]. They arrive one by one, which took 16 minutes on December 23, 2026. `get_files.py` and its list `clips.tsv` (11 MB) are on [[downloading#lists-and-download-program|the page on downloads]].

```
mkdir season8
cd season8
python3 ../get_files.py ../clips.tsv original-series --season 8
cd ..
python3 voice.py season8
```

<details class="data" markdown="1"><summary>The output for season 8, and a comparison with two transcripts</summary>

```
the reading: 66.8 seconds, 37 separate sounds, the last from 63.9 to 64.1 s
261 clips with sound, 0 not decided
lowest likeness 0.974, middle 0.997; highest at any other place 0.881
```

A further line, left out here, holds the 261 characters; it stands in the [whole output](/wiki/file/analysis/repeat-page/v3/runs/voice-py-season8.txt). The seven clips printed as `*` play the whole reading. All 261 agree with this project's [transcript](/wiki/code/transcripts/retranscribed.csv), which was made by the same method with other code. The community's labels of 2016, made by ear from a muffled voice, agree for 206.

</details>

### Letters as random picks <span id="the-spoken-letters-as-random-picks"></span>

`letters.py` counts how evenly the 28,845 sounds of ten seasons, and the pairs of neighbors, are used[@9]. They look like random picks and not like English. A message is not excluded by this, because a good cipher would look the same, as [[letters|The spoken letters]] discusses.

<details class="data" markdown="1"><summary>The full output for the letters, and what is assumed</summary>

```
the clips: 28845 characters of 37 kinds
   rarest 1, 724 times; random picks seldom under 693
   commonest 7, 854 times; random picks seldom over 869
   unevenness of the pairs 1342. Random picks: about 1296, give or take 51
   commonest pair ('**', 40); 0 of 1369 pairs never occur
English: 28846 characters of 36 kinds
   rarest 6, 4 times; random picks seldom under 713
   commonest E, 3831 times; random picks seldom over 891
   unevenness of the pairs 71719. Random picks: about 1225, give or take 49
   commonest pair ('TH', 752); 745 of 1296 pairs never occur
```

"Seldom" means one random series in 40. The unevenness is the squared difference between the count of each pair and the count expected, divided by the expected count, and added up over all pairs. `*` is a clip that plays the whole reading; that it often follows itself [depends largely on the order](/wiki/letters#one-letter-says-nothing-about-the-next) assumed for clips posted within seconds of each other. The lines under "English" use the manual of Python and change with its version.

The program takes the videos in the order of the file times. In [[original-series#order|the combined order]] the pairs are slightly more uneven, which chance gives in about 2 of 1,000 cases.

The list `letters.txt` is this project's transcript and not a public source. `voice.py` can check any part of it.

</details>

### One number behind 30,009 letters <span id="random-numbers"></span>

The 2016 series on Twitter were [[posting-machine#random-numbers|chosen by a random number generator]], a calculation that always gives the same results from the same starting number. `random_letters.py` tests NIL in two ways. The first needs no starting number: each letter must follow from the letters 34 and 55 places before it. The second calculates the whole series.

<details class="data" markdown="1"><summary>The full output for NIL, the other four series, and what is assumed</summary>

```
NIL: 30,009 entries with a known character, numbers 0 to 30662

1. THE RULE. Is each letter the one 55 places back minus the one 34 places back?
   as posted: yes at 28,744 of 28,744 places (100.0%)
   CONTROL, the same letters shuffled: yes at 1,604 of 28,744 places (5.6%)
   CONTROL, 54 and 34 places back: yes at 1,532 of 28,748 places (5.3%)
   CONTROL, 56 and 34 places back: yes at 1,536 of 28,735 places (5.3%)
   CONTROL, 55 and 33 places back: yes at 1,561 of 28,744 places (5.4%)
   CONTROL, 55 and 35 places back: yes at 1,573 of 28,748 places (5.5%)
   luck alone gives 2 in 36, or 5.6%

2. THE SERIES, calculated from the starting number 205360484
   60 characters from number 0 on. - is a number without an entry
      calculated: 35S38367G53SSD4KYVBDUSPWGU063FWXODSTGH9ZGH28GC87K8D4FQPAFWMD
      listed    : 35S38367G53SSD4KYVBDUSPWGU063FWXODSTGH9ZGH28GC87K8D4FQPAFWMD
   entry by entry: 30,009 of 30,009 agree (100.0%)
   CONTROL, moved by one place: 814 of 30,009 agree (2.7%)
   CONTROL, the starting number one higher: 883 of 30,009 agree (2.9%)
   luck alone gives 1 in 36, or 2.8%

   As milliseconds, 205360484 is 57.0 hours. Step 13,143,071 of the clock is at
   205360484.375 ms, which without its fraction is 205360484.
   If the two are equal, the clock can have given the starting number. By chance
   1 number in 16 would do.

Letters written by a person, or chosen by another method, would agree no more often than the
controls do. One number therefore fixes the series, except for
entries listed as differing, and its order holds no message.
```

| Series | The rule | The series | Moved by one place |
| --- | --- | --- | --- |
| NIL | 28,744 of 28,744 | 30,009 of 30,009 | 814 |
| POINT | 5,719 of 5,719 | 5,804 of 5,804 | 157 |
| LEE | 6,982 of 6,982 | 7,653 of 7,653 | 220 |
| EL | 634 of 634 | 1,394 of 1,394 | 35 |
| RIA | 79 of 80 | 213 of 214; RIA 0 differs | 10 |

With `search` after the file name, the program tries every time at which a computer can have been running, up to 24.8 days in steps of 1/64 second. Of 137 million such times one fits the first 14 characters of NIL: 205360484. This took 5.6 minutes on a busy computer.

The program is given the lists of characters. Those of NIL and POINT are transcripts by tomasfra, saved in 2016 and 2017, those of LEE, EL and RIA were made by this project from saved clips. The saved clip of NIL 1 says F, where its entry and the calculation have 5; the program does not see this, because it reads the transcript. It assumes the generator of [.NET](https://en.wikipedia.org/wiki/.NET_Framework), and that the sound files stand in the order 0 to 9, A to Z. The starting numbers in the second test were found by this project.

</details>

### The order of the lines in CREM <span id="crem"></span>

The voice in [[crem|CREM]] is too distorted to be written down, but it can be calculated how well a given text fits the sound. `crem_order.py` uses the speech program [Whisper](https://github.com/openai/whisper) large-v3 to compare lines 7 to 12 of the poem with 100 wrong orders of the same lines. It needs the packages `torch` and `transformers` besides numpy, downloads 3 GB at the first run, and needs 8 GB of memory without a graphics card. The video is fetched first:

```
python3 get_files.py files.tsv CREM --archive 2019
```

<details class="data" markdown="1"><summary>The full output for CREM, and what can only be heard</summary>

```
The voice from 19.5 to 40.7 s
   the right order scores -231.3; wrong orders at best -239.7, on average -260.7
   wrong orders that fit as well as the right one: 0 of 100
CONTROL, the voice from 0 to 19.5 s
   the right order scores -266.7; wrong orders at best -261.0, on average -268.8
   wrong orders that fit as well as the right one: 25 of 100

Only the first of the two counts should be 0 or nearly 0. If both were, the
program would prefer the right order whatever is said, and the test would be void.
`torch_dtype` is deprecated! Use `dtype` instead!
```

An [[crem#a-short-test-that-can-be-repeated|earlier program]] gave 0 and 23 of 100. The difference comes from the choice of the wrong orders and from the end mark of the text, which is not counted here.

The program does not show that the words are those of the poem, only that this order of the lines fits best. That other verse fits worse was shown by [[crem#test-of-the-whole-text|longer tests]] with a comparison sound. Lines 1 to 6, the start of line 13, and single words such as "such as" rest on weaker figures or on listening. The [[crem|sound itself]] stands on the page of CREM.

</details>

## Shapes in space <span id="the-other-programs"></span>

### STEM <span id="a-shape-from-colours"></span><span id="a-shape-from-colours-stem"></span>

`shape.py` takes the red, green and blue of each frame of [[stem|STEM]] as a position in space, and every six frames as one four-cornered face[@10]. The same shape is sent about 3.4 times, turned each time, and the program compares the three complete rounds. Most 3D programs open the files `STEM.obj` and `STEM-one-round.obj` that it writes.

::image analysis/repeat-page/stem-output.png | `STEM-one-round.png` as the program writes it: one round of STEM from two sides, from violet (first in the list) to yellow (last). The colors were added by the program | 3D: models/stem-order@0,0,2.2

<details class="data" markdown="1"><summary>The full output for STEM, and how to read its four tests</summary>

```
STEM: 1000000 frames, 166666.67 groups of six
1. typical distance from each frame of six to the next: 0.19 0.19 0.13 0.18 0.18 0.23
   from frame 6 back to frame 1: 0.27
2. frame 3 to 4 plus frame 6 to 1, with the groups begun at frame 0 to 5:
   0.83 2.06 2.02 2.59 2.12 2.15
   wrote STEM.obj: 166666 faces, 333332 triangles
3. only 374 pairs of faces are large enough: not tested
4. the distances first agree 49032 faces later, at 0.974 
   and again 98064 later, at 0.976
   more than 1,000 faces from there 0.683 at best, 0.206 in the middle
   round 2 is turned by 92 degrees, scale 0.974, explains 93.8% of positions
   round 3 is turned by 50 degrees, scale 0.994, explains 94.2% of positions
   wrote STEM-one-round.obj: 49025 faces, 98050 triangles
   wrote STEM-one-round.png
```

1. **The corners that repeat.** A distance is counted in levels, the steps of a color from 0 to 255.
2. **The beginning of a group.** The sum is lowest, 0.83, when the groups begin at the first frame, and 2.02 to 2.59 otherwise. If the frames did not come in sixes, no beginning would stand out in this way.
3. **Neighbors in the list.** Too few faces of STEM are large enough for this test.
4. **The rounds.** The distances between the points return after 49,032 and 98,064 faces. The rounds are then turned back and averaged. A flat picture that repeats would not be turned, here by 92 and 50 degrees.

Colors are assumed to be positions. That the first seven faces, large squares, are not part of the repeated shape is taken from [[stem|the page on STEM]].

</details>

### Blender's order in STEM <span id="the-order-of-blender"></span>

The 3D program [Blender](https://www.blender.org) makes a flat disc by cutting a square into 1,024 faces, and lists them in an order of its own. `stem_discs.py` calculates this order and compares it with every 1,024 successive faces of STEM. `shape.py` must have been run before it.

<details class="data" markdown="1"><summary>The full output for the discs, a drawing, and what is assumed</summary>

```
49025 faces. The rounded square in Blender 2.78's order fits at
(add 7 for the numbers on the wiki, which count the seven large squares):
   face  23544   explains 99.4% of the positions
   face  17016   explains 99.2% of the positions
   face  13394   explains 99.2% of the positions
   face  19192   explains 99.1% of the positions
   face  11218   explains 97.6% of the positions
   face      0   explains 95.0% of the positions
   face  21368   explains 90.5% of the positions
   anywhere else, at best    36.7%
rivals: the same places in another order, best start of each:
   as 32 plain rows of 32               32.9%
   each quarter in columns for rows     58.6%
   quarters in another order            41.4%
   shuffled                             1.1%
```

::image analysis/repeat/stem.png | Left: one round of STEM, from purple (first) to yellow (last). Middle: the calculated square in Blender's order. Right: 1,024 faces of STEM in the order sent. The colors show the order and were added. The 3D viewer shows [the calculated square and the largest disc](/3d#models/stem-disc-order@0,0,1.8) side by side

The percentage is 100 for a perfect fit, and 0 for a model that puts every face at the middle of the disc.

The order was read from the source code of Blender 2.78. [[stem#the-version|The code that sets it]] is the same in 2.79b, which [[test-log-colours#are-stems-discs-subdivided-squares-from-blender|was run and compared]]. Another program with the same order would give the same result.

</details>

### CULLET

The program for STEM also tests [[cullet|CULLET]]. Its faces join in rows of four, as those of a subdivided surface do. Which program made the shape is [[cullet#the-program-blender|a separate question]].

<details class="data" markdown="1"><summary>The full output for CULLET</summary>

```
CULLET: 521284 frames, 86880.67 groups of six
1. typical distance from each frame of six to the next: 1.99 2.00 0.27 1.97 1.96 2.27
   from frame 6 back to frame 1: 0.33
2. frame 3 to 4 plus frame 6 to 1, with the groups begun at frame 0 to 5:
   0.70 6.16 4.42 6.81 6.31 6.42
   wrote CULLET.obj: 86880 faces, 173760 triangles
3. share of faces that join the next one, by place in a row of four:
   100.0% 99.9% 100.0% 0.1%
   the same in a row of five: 77% 77% 77% 77% 77%
4. the distances first agree 41355 faces later, at 0.584
   more than 1,000 faces from there 0.536 at best, 0.118 in the middle
```

The decisive test is the third, in which rows of four show the pattern, whereas in rows of five the share is 77% at every place. Test 4 finds no turned copy.

</details>

### FEND

In [[fend|FEND]] three frames are three corners of a small square. `fend_shape.py` joins the 9,801 squares of FEND 1 to a surface and writes it as `FEND.obj` and `FEND.png`. With all 19 videos it also tests the second list, of 303,930 squares: whether it draws the same surface, and whether it goes through space box by box, as Blender's tool Remesh does.

::image analysis/readable-checks/fend.png | `FEND.png` as the program writes it. Left the net of FEND 1, right the second list. Bright is a high blue | 3D: models/fend-complete@-0.2,0.12,1.35

<details class="data" markdown="1"><summary>The full output for the 19 videos of FEND, and what is assumed</summary>

```
   read FEND 1-1drsLS0XB4w.webm
   read FEND 2-YUMaPwNLWSg.webm
   read FEND 3-pPRSdrhNbRI.webm
   read FEND 4-zOXMjE13Z38.webm
   read FEND 5-mfa-x2C30gs.webm
   read FEND 6-8IahITGSttI.webm
   read FEND 7-FqjbzilcUO4.webm
   read FEND 8-XSQBajs5baE.webm
   read FEND 9-r04A9JXA4KI.webm
   read FEND 10-hHguVHMWpGo.webm
   read FEND 11-jgA1WMpmmhU.webm
   read FEND 12-aHdHjDQxbOo.webm
   read FEND 13-IhGh5GhOJZo.webm
   read FEND 14-LbnaqQKbGjs.webm
   read FEND 15-XANIel4GIRg.webm
   read FEND 16-eEJ_inyGGCc.webm
   read FEND 17-uhPGRCkaTxA.webm
   read FEND 18-NuLWNHDYMRQ.webm
   read FEND 19-V7K7xk4iTV4.webm

PART 1. The net
   rows of 99 squares fit best: a square and the one below have the same red at 0.9983
   CONTROL, rows of 98 and 100: 0.9397 and 0.9399; middle of all widths from 20 to 150: -0.22
   likeness of red with the place across 0.9998, of green with the place down 0.9999
   blue goes from 14 to 184: this is the height of the surface

PART 2. The second list, 303,930 squares
   as sent: likeness 0.87, usual difference 7.2 of 255
   CONTROL, heights shuffled: likeness 0.00, usual difference 40.1 of 255
   wrote FEND.obj and FEND.png

PART 3. The order of the second list
   the middle of the cube is at red 127.5, green 127.5, blue 98.7; it is 283 wide
   halving  pairs    best order of the eight boxes            in this order  next best
      1   572,468    red rising, green rising, blue rising       0.994        0.859
      2   139,719    red rising, green rising, blue rising       0.952        0.950
      3   115,233    red rising, green rising, blue rising       0.816        0.720
      4   227,640    red rising, green rising, blue rising       0.807        0.691
      5   335,974    red rising, green rising, blue rising       0.821        0.751
      6    88,609    red rising, green rising, blue rising       0.689        0.664
      7    15,437    blue rising, red rising, green rising       0.571        0.570
   CONTROL, the same squares in random order
   halving  pairs    best order of the eight boxes            in this order  next best
      1  1,133,128    blue falling, red falling, green falling    0.502        0.501
      2   248,639    red falling, green falling, blue rising     0.502        0.502
      3    94,818    red rising, blue falling, green rising      0.502        0.502
      4    18,783    red rising, green rising, blue rising       0.505        0.505
      5     too few squares in different boxes
      6     too few squares in different boxes
      7     too few squares in different boxes

"In this order" is the share of pairs of squares that were sent in the order named; luck
gives 0.50. If one order wins at halving after halving, the list was made box by box. The
boxes shrink by half each time. The last ones are as small as the errors of the video.
```

At each halving a box has eight smaller boxes, which can be counted in 48 orders. The same order, that of Remesh, is best at the first six halvings. At the second another is as good, 0.952 and 0.950. At the seventh the boxes are as small as the errors of the video. The likeness of 0.87 is that of all squares with the nearest point of the net; [[fend#the-shape|the page on FEND]] gives 0.966 for a comparison of averages. The program is given the place where the net begins, two surplus frames at the start of each video, and the assumption that the object fills 0.9 of the cube, which is Blender's standard value. It does not run Blender, and does not test the choice of corners, [[fend#the-lid|the lid]] or the number of squares. These are parts of [[fend#how-the-two-were-compared|the comparison with Blender itself]].

</details>

### BREADTH

Blender produced [[breadth|BREADTH]] in [[breadth#how-it-was-made|nine known steps]] (proven, except for one corner and the exact sides of the deleted regions), three of which select corners at random, from a starting number called the seed. `breadth_check.py` calculates the steps without Blender and compares the edges with the video.

<details class="data" markdown="1"><summary>What the figure for BREADTH means, and what is assumed</summary>

96.2% of the edges in the video lie where a calculated edge lies and follow the order of the calculated list. With one of the three seeds replaced by each of the seven others from 1 to 8, the share is 9.0% to 11.1%, 11.4% to 12.1% and 26.2% to 28.8%, and with the list shuffled 7.3%. Of the calculated edges, 4.2% are missing in the video, and 76.2% if the deleted regions of step 8 are left out. [[breadth#repeating-the-result|The page on BREADTH]] has the full output.

Colors are assumed to be positions. The scale, one scaling, the limit of the second layer and four regions deleted by hand were fitted to the videos, and one corner, number 113, is left out for an unknown reason. The starting model, a cube divided three times, was written in Blender 2.79b, which is later than the video and [[breadth#version-evidence|can stand for 2.77a]].

</details>

## Further results <span id="not-repeatable"></span><span id="results-that-need-more"></span>

Twenty-one further programs stand on the pages of their subjects, with the steps and the expected output. Their videos are fetched with `get_files.py`, which keeps the names of the archive. Most of these begin with ♐, so the name in a command must be that of the file received.

<details class="data whole" markdown="1"><summary>21 results with a program on another page: videos, time and program</summary>

| Result | Videos | Time | Program | Page with the steps |
| --- | --- | --- | --- | --- |
| The shape of all FEND charts | FEND, all, 95 MB, 2019 | 2 min | `fend_read.py` | [[fend#repeating-the-result|FEND]] |
| The picture and letters of FOND | FOND, all, 322 MB, 2019 | 49 s | `fond_read.py` | [[fond#repeating-the-result|FOND]] |
| The shape and second picture of BREADTH | BREADTH 0 and 1, 125 MB, 2019 | 95 s | `breadth_shape.py` | [[breadth#procedure|BREADTH]] |
| The solid in DUAL | DUAL, all, 370 MB, 2019 | 53 s | `dual_shape.py` | [[dual#one-closed-solid|DUAL]] |
| The shape of CULLET | CULLET, 236 MB, 2019 | 83 s | `cullet_shape.py` | [[cullet#procedure|CULLET]] |
| Blender's order in CULLET | The same file | 43 to 59 s | `cullet_order.py` | [[programs#repeating-one-result|Programs that made the videos]] |
| The picture in NODE | NODE, 91 MB, 2023 | 4 s | `node_read.py` | [[node#from-video-to-picture|NODE]] |
| The message in RUN | RUN, 117 MB, 2023 | 14 to 52 s | `run_read.py` | [[run|RUN]] |
| The same message, read as marks | RUN, 117 MB, 2023 | 1 s | `read_text.py` `marks` | [[hidden-text|Hidden text]] |
| The words in NODE | NODE, 91 MB, 2023 | 1 s | `read_text.py` `marks` | [[hidden-text|Hidden text]] |
| The text in NEO | NEO, 382 MB, 2023 | 32 s to 2 min | `read_text.py` `letters` | [[neo|NEO]] |
| The text in AZO | AZO 0, 90 MB, 2023 | 11 to 28 s | `read_text.py` `letters` | [[azo|AZO]] |
| The dots of the third channel | ♐574016 and COEF, 3 MB, 2023 | 1 s | `dots_short.py` | [[third-channel#the-dots-side-by-side|The third channel]] |
| The picture in ⊕RATE | RATE, 11 MB, 2019 | 1 s | `bar3.py` | [[stabilitory-newing#procedure|Stabilitory newing]] |
| The word in CRIMP | CRIMP, 1 MB, 2019 | 1 s | `read_crimp.py` | [[crimp#all-823-pulses|CRIMP]] |
| The color chart of MOTH | MOTH 0 and 55, 178 MB, 2019 | 64 s | `chart.py` | [[moth#worked-example-from-a-frame-to-a-square|MOTH]] |
| The icon in LOCK's sound, in a shorter program | LOCK, 43 MB, 2023 | 1 s | `lock_icon_short.py` | [[lock-sound#the-hearthstone-icon|LOCK's sound]] |
| The slowest layer of HARVEST's sound | HARVEST, 389 MB, 2019 | 61 s | `harvest_slow_short.py` | [[harvest-sound#the-slowest-layer|HARVEST's sound]] |
| The other layers of HARVEST's sound | HARVEST and REDLOC, 392 MB, 2019 | 3 min | `harvest_layers.py` | [[harvest-sound#repeating-the-measurements|HARVEST's sound]] |
| The number format of HARVEST's sound | HARVEST, 389 MB, 2019 | 70 s | `harvest_vox.py` | [[harvest-sound#repeating-the-measurements|HARVEST's sound]] |
| The missing tweets | Two saved pages and two lists | 1 s | `count_tweets.py` | [[twitter#missing-numbers|Twitter]] |

Most times are from a run on an overloaded computer and are therefore upper values.

`point_shape.py`, for [[point#from-colours-to-faces|the shape in POINT]], was not run for this page, because it needs a download of about four hours.

</details>

## Proofs of the findings, and tests of this page <span id="chains"></span><span id="from-each-claim-to-its-proof"></span><span id="tests-of-this-page"></span><span id="how-the-programs-were-tested"></span><span id="fold-what-a-repetition-needs-for-locus-locks-first-program-cullet"></span><span id="fold-what-a-repetition-needs-for-locus-brine-lock-s-two-programs"></span><span id="fold-what-a-repetition-needs-for-locus-lock-s-first-program-culle"></span>

::chains moved

<span id="fold-which-downloads-were-tried-and-the-earlier-runs"></span>[[proofs#tests-of-the-commands|The same page]] reports how the commands given here were tested, and which downloads were tried.

## The files <span id="lists-and-download-program"></span>

[[downloading|Downloading the videos]] describes the two public archives and the size of every series. <span id="files-in-neither-archive"></span><span id="or-110001"></span>It names [[downloading#files-in-neither-archive|the files in neither list]], among them [[downloading#or-110001|OR_110001]]. <span id="local-paths"></span>Many commands in the [[test-log]] name files in this project's own folder; the same page says [[downloading#local-paths|which public file stands for which path]].
