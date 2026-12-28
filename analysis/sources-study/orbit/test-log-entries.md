## BRILL and the "black sun"

**Question:** is the BRILL picture a camera frame of the sun with a black centre, perhaps from the space station?

- **Date:** 23 December 2026. **Status:** Repeatable. The layout scores of the 1,801 older pictures were run twice and came out identical; the rest ran once.
- **Inputs:** `june_22_brill_composite.jpg`; 3,744 frames from 156 public videos (1,992 candidate, 1,752 unrelated); 380 new stills (180 candidate, 200 unrelated); the 1,801 stills of the first search. Addresses, sizes and hashes in `analysis/sources-study/orbit/lists/`.
- **Method:** two scores, in 8 orientations, positive and negative. *Layout*: disc and dot at the right sizes and places, 14 crop sizes, every position, on all 5,925 images. *Whole picture*: `match.py`, 7 crop sizes and 3 stretches, on 6 frames per video plus the new stills (1,316 images).
- **Run:** `bash analysis/sources-study/orbit/run_all.sh PYTHON WORKFOLDER`. Full steps in `orbit/NOTES.txt`.
- **Result:** no match. Layout: best candidate 0.672, best unrelated 0.734, BRILL itself 0.727. Whole picture: best candidate 1.498, best unrelated 1.358. The best ones were viewed; only the rough layout agrees.
- **Could not see:** videos were scored at 360 lines, 24 moments each. Many stills and some videos are dated after February 2016. The blue bottom edge was not scored. The downloaded files are not kept in the project.
- **Raw results:** `orbit/raw/lm-frames.tsv`, `lm-first-images.tsv`, `match-frames.tsv`; summary in `orbit/summary.txt`

## LOCK and paint-program filters

**Question:** does one ordinary filter turn a Golden Record picture into LOCK?

- **Date:** 23 December 2026. **Status:** Repeatable. Run once.
- **Inputs:** `june_22_LOCK_version.png`; 4 Golden Record pictures; 348 others (40 records, 39 CDs, 90 Jupiter, 89 Saturn, 90 galaxies)
- **Method:** 250 x 250, squeezed or centre square, 59 filters (none, swirl, polar, ripple, sphere), 24 turns, 2 mirrorings, 3 sizes, positive and negative. 33,984 settings per picture, about 12 million in all.
- **Run:** `PYTHON -I analysis/sources-study/orbit/lock_filters.py LOCK.png OUT FOLDERS`
- **Result:** no match. Best Golden Record picture 1.288; 40 of the 348 others did as well or better, up to 1.499.
- **Could not see:** two filters in a row, other filter strengths, other photos of the record.
- **Raw results:** `orbit/raw/lock-golden.tsv`, `lock-discs.tsv`
