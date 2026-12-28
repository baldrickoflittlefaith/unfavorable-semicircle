---
title: All project files
tags: [tables and lists, interactive]
order: 8
summary: Every script, table, transcript and picture this project keeps, searchable by name.
---
Each page also lists its own files, in the "Where this comes from" pane at the bottom. The [[test-log]] says how to run each test again, and [[tools]] describes the viewers and the programs for research. [[repeat]] has the programs that run without this project's folder, and says [[downloading#local-paths|which public files stand for the paths]] in the others.

Three tables that many tests use:

::data transcripts/retranscribed.csv | What the voice says in every first-channel video
::data analysis/videos.csv | Every first-channel video, with its time, title and color <span id="fold-every-first-channel-video-with-its-time-title-and-colour"></span>
::data sources/web-finds/INDEX.tsv | Everything saved from the web, with its address

The videos themselves are not in this list, because of their size. [The player](/viewer) shows them, and [[downloading|Downloading the videos]] lists the public copy of each, with its checksum:

::data analysis/repeat/files.tsv | Every long video at the Internet Archive
::data analysis/repeat/clips.tsv | Every short clip at the Internet Archive (11 MB)

[[archives]] describes the collections.

## Programs for the site

These programs make this website and its viewers, and serve only a reader who wishes to change it.

::evidence wiki/build.py | in the folder `wiki`: builds these pages
::evidence viewer/build.py | in the folder `viewer`: prepares the videos
::evidence viewer/composites.py | reduces each video to one color per frame
::evidence viewer/clouds.py | prepares the 3D views
::evidence viewer/timeline.py | collects every upload and its time for the timeline viewer, and the clips for the wall
::evidence analysis/compared-page/make.py | collects the table of all series; `table.py` beside it turns the table into a page
::evidence viewer/sounds.py | locates every soundtrack for the sound viewer, and draws the long ones in advance
::evidence tools/links.py | checks every outside link, and finds or requests a saved copy of it
::evidence tools/counts.sh | makes every counted table of the wiki again and lists what changed
::evidence tools/clip_thumbs.py | makes the small pictures in the playlists of short clips
::evidence tools/clipped.py | lists passages in clipped style, such as fragments and runs of very short sentences, page by page
::evidence tools/build.sh | builds this wiki and prints what is wrong with it; a second call waits for the first
::evidence tools/preview.py | draws single pages without building the whole wiki, and saves pictures of them
::evidence tools/look.mjs | opens pages of this site in a browser, reports errors and saves pictures of them
::evidence tools/pageload.mjs | measures how fast pages load: bytes, requests, first and largest paint, and movement of the layout, at two widths, on a fast and a slow link, with an empty and a full cache

## By folder

::files
