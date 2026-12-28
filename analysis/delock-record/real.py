"""The one run on a video. python real.py SOUNDS VIDEO KIND(D|R) >> real-KIND.tsv ; pieces of h1 go to pieces-KIND.tsv. Marks: CHECKS.txt part 2"""
import sys, lib
SND, V, K = sys.argv[1:4]; x = lib.load(V); print("record\tlength\tpitch\tstart\tcoarse\tpieces\thits\tscatter\tlike\tmargin\tonset\tonset_displaced", flush=True)
for r in ["h1", "h2", "h3", "h4", "h1-"] + [f"r{i}" for i in range(1, 17)]:
    y = lib.load(f"{SND}/{r.rstrip('-')}.wav"); R = lib.Record(y[::-1].copy() if r.endswith("-") else y); F = lib.fit(x, R, K); J = lib.judge(x, R, F, detail=True)
    print("\t".join([r] + [f"{F[k]:.5f}" for k in ("s", "p", "c", "coarse")] + [str(J["n"])] + [f"{J[k]:.3f}" for k in ("hits", "scatter", "like", "margin", "onset", "onset0")]), flush=True)
    if r == "h1":
        with open(__file__.replace("real.py", f"pieces-{K}.tsv"), "w") as f:
            f.write("part\tvideo_second\trecord_second\toff_the_line\tlikeness\tbest_anywhere\tits_distance\n")
            for part, st in (("judged", lib.TRAIN), ("whole length, for description only", 0.)):
                for t, d, u, m, w in (J if st else lib.judge(x, R, F, start=0., detail=True))["pieces"]: f.write(f"{part}\t{t:.2f}\t{t / F['s'] + F['c'] + d:.2f}\t{d:+.3f}\t{u:.3f}\t{m:.3f}\t{w:+.2f}\n")
