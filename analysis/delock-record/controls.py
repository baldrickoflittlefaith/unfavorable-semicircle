"""Made examples against records. python controls.py SOUNDS WORK KIND STRENGTH LIST(name:record ...; a record name with - at the end is played backwards) >> controls-KIND.tsv"""
import sys, time, lib
SND, W, K, G = sys.argv[1:5]; X, Rc = {}, {}
for q in sys.argv[5:]:
    n, r = q.split(":"); t = time.time()
    if n not in X: X = {n: lib.load(f"{W}/made/{K}-{G}-{n}." + ("m4a" if K == "D" else "ogg"))}
    if r not in Rc: y = lib.load(f"{SND}/{r.rstrip('-')}.wav"); Rc = {r: lib.Record(y[::-1].copy() if r.endswith("-") else y)}
    F = lib.fit(X[n], Rc[r], K); J = lib.judge(X[n], Rc[r], F)
    print("\t".join([K, G, n, r] + [f"{F[k]:.4f}" for k in ("s", "p", "c", "coarse")] + [str(J["n"])] + [f"{J[k]:.3f}" for k in ("hits", "scatter", "like", "margin", "onset", "onset0")] + [f"{time.time()-t:.0f}s"]), flush=True)
