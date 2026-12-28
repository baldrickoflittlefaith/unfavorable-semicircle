"""56 64 38 60 50 joined, the gaps filled from BRINE: depth-elsewhere/join.py with another list.  python -B join5.py CLEANDIR EDGES.npz FOLD.npz OUTDIR"""
import pathlib
s = (pathlib.Path(__file__).parent.parent/"depth-elsewhere/join.py").read_text(); a, b = s.index("J = ["), s.index("up = np.sin"); c = s.index('for nm, a, b in (("BRINE 8"')
exec(s[:a] + 'J = [("56-64-38-60-50", [56, 64, 38, 60, 50], [("BRINE 3", 130.78, 133.94, 1, 131.593), ("BRINE 0", 105.26, 106.74, 2, 103.680), ("BRINE 0", 134.71, 137.23, 3, 133.915)])]\n' + s[b:c])
