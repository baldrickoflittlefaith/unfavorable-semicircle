DID ANY UFSC MATERIAL COME FROM UNREAL ENGINE 4'S FREE CONTENT?  (23 December 2026)
Needs numpy, scipy, opencv-python-headless, pillow, trimesh (a throwaway uv environment, PY below). Nothing downloaded is run: files are only read as data, with python -I.
T = the folder of project listings (one owner_repo.txt per project, made by the season 15 work), U = empty download folder, W = empty work folder.

1  python3 -I trees.py T U/sizes 45                 file sizes of 45 of 191 public projects (GitHub allows 60 listings an hour without a login) -> listing-files.tsv
2  python3 -I sizes.py U/sizes size-hits-files.tsv  sizes against the season 15 clips -> results/sizes.txt
3  python3 -I lists.py T U/lists                    picks what to fetch
4  python3 -I get.py LIST DIR LOG MAXFILE MAXTOTAL  fetches it. Limits used (MB): starter-mesh 40/400, starter-tex 20/900, jpg 10/200, other-mesh 15/600, models 25/250, other-tex 6/600,
                                                    famous 25/400 then 12/400 without CGAL's, famous-arc 110/300 -> downloads-files.tsv, famous-files.tsv (address, bytes, sha256; or why it was skipped)
5  PY -I models.py W/all.pkl results/models-read.tsv U/starter-mesh U/other-mesh U/models U/famous-arc U/famous
6  PY -I clouds.py W                                DUAL, one LOCUS piece, whole LOCUS as point clouds
7  PY -I shape.py W W/shape-scores.tsv W/all.pkl 2  -> results/shape-scores.tsv, shape.txt      PY -I shape.py W control results/shape-controls.txt W/all.pkl
8  PY -I textures.py W/tex.pkl results/jpegs-found.tsv U/starter-tex U/other-tex U/jpg
9  PY -I dcbits.py W/tex.pkl results/dcbits.tsv     -> results/dcbits.txt
10 PY -I gsm_exact.py results/gsm.txt U/starter-mesh U/other-mesh U/models U/jpg U/starter-tex U/other-tex U/famous-arc

The *-files.tsv lists hold GitHub account names: keep them out of git. Addresses follow each project's newest version; the hashes tell whether a file has changed.
BROTHER was not compared with any texture here: the work was stopped to put effort elsewhere.
11 PY -I overlay.py W W/all.pkl results/best-fits.png   the best fits lined up: target, model, target, model
Result of step 7: 1,958 models, no match. The best scores (0.073 to 0.099) are bushes, trees and a city, and lined up they are plainly different shapes.
12 PY -I dcview.py W/tex.pkl results/dcbits.tsv results/jpeg-best.png
