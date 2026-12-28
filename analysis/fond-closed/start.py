"""Runs the published programs fond_place.py and fond_fill.py, unchanged, on another list of 7,600 squares. Run: python3 start.py WORK/NAME"""
import sys, pathlib, runpy, numpy as np
S = pathlib.Path(__file__).resolve().parents[1] / "mnat-repo/solids"; sys.path.insert(0, str(S)); W = sys.argv[1]
import fond_load; c = np.load(W + "/list.npz")["c"]; fond_load.colours = lambda: c.copy()
sys.argv = ["x", W]; runpy.run_path(str(S / "fond_place.py"), run_name="__main__"); runpy.run_path(str(S / "fond_fill.py"), run_name="__main__")
