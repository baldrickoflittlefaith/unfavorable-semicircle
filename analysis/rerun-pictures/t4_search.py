"""Test 4: analysis/woven-sources/search.py unchanged, with FMI, REVI, STRAND and BRING among the sources and GOLDEN's bottom right left out.
PY -B analysis/rerun-pictures/t4_search.py PICS.npz OUTDIR SCALE SOURCES [PART]   PICS.npz: speckle/build.py's file with the four added (t4_inputs)"""
import sys, runpy; sys.path.insert(0, "analysis/woven-sources"); import common
old = common.parts; common.parts = lambda Z, closed=False: {k: v for k, v in old(Z, closed).items() if "bottom right" not in k}
a = sys.argv; sys.argv = ["search.py", a[1], a[2], a[3], "0", "1", a[4]] + a[5:]; runpy.run_path("analysis/woven-sources/search.py")
