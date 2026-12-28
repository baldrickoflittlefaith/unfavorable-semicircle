# The check programs

Each folder belongs to one page of the wiki. Its `checks.tsv` lists the programs of that page, what each shows, its files, command, expected result, control, time and memory. The wiki draws the box "Check this page" from this table.

## Running a program

Put the program, the files it names and, if it is listed, `video_steps.py` into an empty folder, and give the command there. The ZIP file on each page holds the programs and the shared file together. With `-h`, a program prints its explanation. Without arguments, some begin at once and download their video.

## Shared steps

`shared/video_steps.py` holds the steps that several programs need. It uses Python 3, numpy and ffmpeg.

| Function | Result |
| --- | --- |
| `check_files(names, help_text, least)` | Ends the program with a clear message if a file or ffmpeg is missing |
| `decode(video, *options, start)` | Everything ffmpeg gives for these options, as bytes |
| `colours(video, count)` | One color for each frame: the mean of all its points |
| `stored_colours(video, count, side)` | The same as the three stored numbers Y, U and V, each the middle value of the frame |
| `as_stored(picture)`, `as_seen(stored)` | From red, green and blue to the stored numbers, and back |
| `pictures(video, width, height, first, count, filters, grey)` | The frames one by one, so that a long video does not fill the memory |
| `sound(video, rate, side, start, seconds)` | The wave of one or both channels, or a piece of it |
| `likeness(one, other)` | The correlation of two rows of numbers |
| `beneath(bright, distance)` | The likeness of each pixel with the one so many pixels later, for finding the length of a row |
| `laid_out(pixels, columns)` | A row of pixels as a picture |

`unknown-voice/one_recording.py` can be imported in the same way. It finds single spoken letters and digits in the known recording of the voice; `unknown-voice/voice_in_video.py` is an example.

## Using them in a new program

1. Import by name, `from video_steps import colours, likeness`, because all files lie in one folder when the program runs.
2. The builder reads the imports and puts the files imported into the box and the ZIP file. Other files that the program reads are named in the column `other_inputs`, in the forms listed in `wiki/STYLE.md`.
3. A program that serves several pages lies in one folder. The tables of the other pages name it as `../PAGE/program.py`.
4. A row needs its own words in the column `shows` if a program has several results, because `analysis/proof-chains/make.py` finds rows by these words.
