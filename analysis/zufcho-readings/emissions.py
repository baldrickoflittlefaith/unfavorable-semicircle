"""Both programs on all versions.   python -B emissions.py FOLDER   writes FOLDER/PROGRAM.npz"""
from common import *
W = Path(sys.argv[1]); fs = sorted(W.glob("*.16k.npy"))
for tag, name in (("letters", LET), ("phonemes", PHO)):
    m = load(name); np.savez(W / (tag + ".npz"), **{f.name[:-8]: emit(m, np.load(f)) for f in fs}); del m; print(tag, len(fs), flush=True)
