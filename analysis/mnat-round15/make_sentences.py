"""Writes sentences.txt and checks that every OLD occurs once on its page.   python3 -B analysis/mnat-round15/make_sentences.py    (from the project folder)"""
M="https://github.com/MaheshNat/unfavorable-semicircle"
R=[("twitter/point.md","The community's page calls the shape somewhat similar to that of the video [[dual|DUAL]]; the likeness was not measured.",
 "The community's page calls the shape somewhat similar to that of the video [[dual|DUAL]]. [[test-log-colours#do-the-3d-models-of-point-and-dual-share-a-part|Measured on 25 December 2026]], the likeness is no greater than that of unrelated shapes: no piece of POINT with a radius of 50 levels returns in DUAL, turned, mirrored, resized or stretched. mnat had [found none]("+M+") for whole copies. Two halves of one object without a common piece would not have been noticed."),
("second-channel/dual.md","| None found by mnat, December 2026. A test of the turn by this project [saw none either]",
 "| None found by mnat, December 2026, nor by this project, which also looked for [[test-log-colours#do-the-3d-models-of-point-and-dual-share-a-part|shared parts]] with POINT. A test of the turn by this project [saw none either]"),
("stabilitory-newing/stabilitory-newing.md","The marks look random, and no link to the third bar was found. Those of ⊕BELT and ⊕RATE were not tested.",
 "The marks look random, and no link to the third bar was found. [[test-log-colours#are-the-marks-under-stabilitory-newings-bars-text|A second test]] found no sign of text either: marks two or more places apart are unrelated, while those of English text would not be. For ⊕BELT and ⊕RATE this is undecided. Their marks are linked with each other, but the compression mixes the bars into them, as mnat [noted]("+M+") (25 December 2026)."),
("stabilitory-newing/rate.md","(published on 25 December 2026 at [mnat]("+M+"), not checked here).",
 "(published on 25 December 2026 at [mnat]("+M+")). [[test-log-colours#are-the-marks-under-stabilitory-newings-bars-text|This project's test]] recognised no letter either: 18 of 37 other pictures fit a letter at least as well. Only a very strong letter would have been noticed."),
("second-channel/fold.md","The test cannot detect a picture whose neighbouring rows are not alike, or one that has lost many frames at uneven intervals.",
 "The test cannot detect a picture whose neighbouring rows are not alike, or one that has lost many frames at uneven intervals.\n\n**Another colour rule does not help.** A video can be turned into colours by an older or a newer rule. mnat [published]("+M+") on 25 December 2026 that FOLD needs the older one and shows no picture by either. [[test-log-colours#do-fold-retio-and-recover-need-another-colour-rule|Both are confirmed]]: the newer rule gives impossible colours in 3.42% of the frames and the older in none, and the best score is 0.09 with each."),
("research/tried.md","It [did not get far](https://www.reddit.com/r/UnfavorableSemicircle/comments/48n3p0/ufsc_attempting_to_run_delock_as_a_piet_code/) | |",
 "It [did not get far](https://www.reddit.com/r/UnfavorableSemicircle/comments/48n3p0/ufsc_attempting_to_run_delock_as_a_piet_code/) | [[test-log-letters#does-a-picture-speak-as-a-piet-program-or-as-bits-of-characters|60 pictures were run]], each in eight ways. None puts out text. mnat had tried LOCK |"),
("research/ledger-pictures.md","or other thickening before Remesh, or a part of DUAL or STEM |",
 "or other thickening before Remesh, or a part of STEM. [[test-log-colours#do-the-3d-models-of-point-and-dual-share-a-part|No part of DUAL was recognised]] |")]
out=["Paths are below wiki/pages. OLD is quoted literally and was found exactly once on its page."]
for p,o,n in R:
    c=open("wiki/pages/"+p).read().count(o); print(c,p); assert c==1,p; out+=["","=== "+p,"OLD: "+o,"NEW: "+n]
open("analysis/mnat-round15/sentences.txt","w").write("\n".join(out)+"\n")
