from line import *
VAR = dict(B1="nodes 0.0125 apart", B2="nodes 0.006", B3="nodes 0.004, as before", B4="nodes 0.0025", B5="smooth edge, centre and width", B6="no uneven part", B7="volume 0.5% lower", B8="volume 0.5% higher", B9="square term of the level", B10="own level for each record", B11="0.5 value beside cut-offs left out", B12="1.0 value beside cut-offs left out", B13="cubic interpolation", B14="runs, quarter 1 left out", B15="runs, quarter 2 left out", B16="runs, quarter 3 left out", B17="runs, quarter 4 left out", B18="half with the smaller misfit", B19="copies not merged")
def nodes(d): return np.r_[0, .3, .6, .8, .88, np.arange(.92, .9841, d), 1., 1.01]
_c = {}
def make(v, OUT):
    k = dict(cubic=v == "B13", gap={"B11": .5, "B12": 1.}.get(v, 0.))
    if v in ("B14", "B15", "B16", "B17"): q = int(v[1:])-14; k["sel"] = lambda D: np.searchsorted(np.unique(D.R), D.R) % 4 != q
    if v == "B18":
        D = load(OUT); m = SPEC(nodes(.004)); K, S = m.fit(D, [np.ones(len(X), bool)]*2, D.w); r = resid(K, S, D, np.ones(len(X), bool)); k["sel"] = lambda D: r <= np.median(r)
    D = load(OUT, **k)
    if v == "B19": D.w = np.ones(len(D.Z)); D.g = np.arange(len(D.Z)); D.n = len(D.Z)
    if v == "B5": return D, EDGE()
    return D, SPEC(nodes({"B1": .0125, "B2": .006, "B4": .0025}.get(v, .004)), odd=v != "B6", vol={"B7": .995, "B8": 1.005}.get(v), sq=v == "B9")
