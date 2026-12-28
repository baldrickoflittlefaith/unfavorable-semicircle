"""right_rar.py : right7.py of round 7, unchanged, on the MP4 files of the 2023 archive (folder in CLEAN_RAR; ROUND7_TMP as in round 7)"""
import os, sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, "..", "mnat-round7"), os.path.join(H, "..", "clean-left")]
import right7
right7.video = lambda n, kind: os.environ["CLEAN_RAR"] + "/\u2650CLEAN %d.mp4" % n
for n in (0, 1): print("CLEAN %d, archive MP4" % n); right7.main(n, "rar")
