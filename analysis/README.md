Scripts and outputs behind the results in the wiki. Each study has its own folder. Large working files are not in the repository; the programs keep them in `work/` in the project folder.
`hunt/` is the first big search (pictures, letters, speech, audio, creator); `transcription/` made transcripts/retranscribed.csv.
Paths inside older scripts point at a temporary folder and may need changing to run again.

## Order of the videos in videos.csv

The column `order` follows only the time stored with each file (`time_utc_epoch`), which is late for some videos. In the original series it is therefore not a reliable order of posting: with the public list of upload times taken into account, the next video is another one in about half the cases in seasons 4, 5, 6 and 10, and in 13% in seasons 16 and 17.

A test that depends on which video follows which should use `season()` in `straighten/st.py`. It takes the earlier of the file's time and the listed time less 6 seconds (less 4 in seasons 15 to 17). `straighten/order.txt` compares the orders for each season tested; this one fits the colors best. The [page on missing videos](../wiki/pages/pictures/missing-videos.md) describes the method.

## Wrong dates in videos.csv

Three season 10 rows (♐925040, ♐638378, ♐248752) hold the time their files were rewritten, on 10 June. They went up on 29 May 2015, at 08:47:22, 08:46:59 and 08:46:54 UTC. The file is left as it is, because other scripts rely on its order. `analysis/original-series/parts/breaks.txt` has the correction.
