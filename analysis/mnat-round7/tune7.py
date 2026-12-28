"""tune7.py : floor level on made texts"""
import plant7 as Q, lib7, short7, numpy as np
for nm, pat, nr in (("CLEAN 2's shape", Q.PAT2, 26), ("CLEAN 0's shape", Q.PAT0, 6)):
    for fl in (1.2, 2.5, 4., 7.):
        lib7.FLOOR = fl; D = Q.bed(pat, nr, 12, np.random.default_rng(78), Q.TMP); d = D[:, 2] - D[:, 1]; w = D[:, 0] == 1
        print("%s floor %.1f: letters right %.3f mean %+.2f RMS %.2f | digits right %.3f mean %+.2f RMS %.2f | misfit %.2f" % (nm, fl, (abs(d[w]) < .5).mean(), d[w].mean(), np.sqrt((d[w]**2).mean()), (abs(d[~w]) < .5).mean(), d[~w].mean(), np.sqrt((d[~w]**2).mean()), D[:, 3].mean()), flush=True)
