Season 15 clips: which files they are and how they were played. All input is ../inputs/noise.pkl (one decoded soundtrack per distinct clip).
Everything:  sh run.sh TMP HEADS      (TMP = empty folder; HEADS = genuine Unreal files, remade by fetch.sh from genuine-files.tsv)
Inputs with size and hash: analysis/inputs/season-15-files.tsv.   Clip positions below count from sample 1600, one file byte per sample.

formats.py    spectrum, length, repeats                                       -> formats.txt
hdr.py        finds the JPEG header block in the three picture clips          -> hdr.txt
jdc.py/jdec.c reads their two brightness scans bit by bit; jview.py, sheet.py -> jdc.txt, jpeg/, pictures_jpeg.png
planes.py     48-byte rows inside the long dense clips                        -> planes.txt
same_file.py  58d1586a and 425f50ca are one file in two formats               -> same_file.txt
gsm.py        the three 160-sample clips as GSM 6.10                          -> gsm.txt, gsm_frames.json (frame numbers that begin with half-byte D: a fingerprint)
imps.py       import tables of genuine Blueprints                             -> imports_stats.pkl
names_end.py  ../ue4/names.py, but the name table must end where the import table starts -> names_fa8ce465.txt (replaces the older, shorter list)
imports.py    import tables of the Blueprint clips                            -> imports_<clip>.txt, imports_controls.txt (records shuffled)
exports.py    68-byte export table; positions only, index numbers too blurred (not in run.sh)
direct.py     Blueprint clips against genuine files, byte for byte            -> direct.txt

Missing start: mono clips begin 448 samples into the file. Seen three ways: 58d1586a (2 samples a byte) starts 224 bytes before 425f50ca (1 sample a byte);
the GSM frame grid starts at sample 1152 = 1600-448; the JPEG scans lack the rows that 448 bytes minus a normal header would hold.

Limits: in jdc.txt the refinement scan is reliable. The first (coarse) scan misses some codes, so the brightness of whole rows drifts; do not use it as a picture.
"cut off" and "?" in imports_*.txt are unread. /Game/ paths there are only the best fit from other people's projects, not readings.
Not in the folder: the genuine files (646 MB). Addresses follow each project's newest version, so some may have changed; hashes tell.
