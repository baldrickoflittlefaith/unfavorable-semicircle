"""The gate: known cases against their decoys.   python -B score.py FOLDER > gate.txt      also writes gate.tsv; with "read" as second word the scores are taken from gate.tsv"""
from common import *; import torch; torch.set_num_threads(1)
W = Path(sys.argv[1]); C = json.load(open(W / "cases.json")); BK = [c["id"] for c in C if c["kind"] == "back"]; K = [c for c in C if c["kind"] != "back"]
E = {n: np.load(W / (t + ".npz")) for n, t in ((LET, "letters"), (PHO, "phonemes"))}
def ll(name, e, seqs):  # log probability of each phrase, all alignments
    n = max(map(len, seqs)); y = torch.zeros(len(seqs), n, dtype=torch.long)
    for i, s in enumerate(seqs): y[i, :len(s)] = torch.tensor(s)
    lp = torch.tensor(e)[:, None].expand(-1, len(seqs), -1); return -torch.nn.functional.ctc_loss(lp, y, torch.full((len(seqs),), len(e)), torch.tensor([len(s) for s in seqs]), blank=0 if name == LET else VOC[name]["<pad>"], reduction="none").numpy()
assert VOC[LET]["<pad>"] == 0
def S(name, ver, target, seqs): return ll(name, E[name][f"{target}.{ver}"], seqs) - np.mean([ll(name, E[name][f"{b}.{ver}"], seqs) for b in BK], 0)
def run(ver, name, target, seqs):  # first phrase against the others: rank, height in spreads
    s = S(name, ver, target, seqs); assert np.isfinite(s).all(); return int((s[1:] >= s[0]).sum()), float((s[0] - s[1:].mean()) / s[1:].std())
if __name__ == "__main__":
    if sys.argv[2:] == ["read"]:
        rows = [(r[0], r[1], r[2], r[3], int(r[4]), float(r[5]), int(r[6]), float(r[7]), r[8]) for r in (l.split("\t") for l in (D / "gate.tsv").read_text().split("\n")[1:] if l)]; T = {(r[0], r[2], r[3]): r for r in rows}
    else:
        seq = {}
        for c in K: L = [c["text"]] + c["decoys"]; p = ipa(L); seq[c["id"]] = {n: [ids(n, a, b) for a, b in zip(L, p)] for n in (LET, PHO)}
        rows = []; T = {}
        for ver in ("CLEAN", "ORIG", "REST"):
            for tag, name in (("letters", LET), ("phonemes", PHO)):
                for i, c in enumerate(K):
                    r, z = run(ver, name, c["id"], seq[c["id"]][name]); o = K[(i + 7) % len(K)]; fr, fz = run(ver, name, c["id"], seq[o["id"]][name]); rows.append((c["id"], c["kind"], ver, tag, r, round(z, 2), fr, round(fz, 2), c["text"])); T[c["id"], ver, tag] = rows[-1]
                print(ver, tag, "done", file=sys.stderr, flush=True)
        open(D / "gate.tsv", "w").write("case\tkind\tversion\tprogram\tdecoys_as_high\tspreads\twrong_phrase_decoys_as_high\twrong_phrase_spreads\ttext\n" + "\n".join("\t".join(map(str, r)) for r in rows) + "\n")
    N = {k: sum(c["kind"] == k for c in K) for k in ("made", "human")}; need = {"made": 24, "human": -(-N["human"] // 2)}; ok = True
    print("known cases with the true phrase in the top 1%% of 1,000 decoys (in brackets: top 0.1%%), and wrong phrases there\nversion\tprogram\tmade, of %d\thuman, of %d\twrong phrases in the top 1%%, of %d\tmiddle rank, made\tmiddle rank, human" % (N["made"], N["human"], len(K)))
    for ver in ("CLEAN", "ORIG", "REST"):
        for tag in ("letters", "phonemes"):
            q = [T[c["id"], ver, tag] for c in K]; n = {k: sum(r[4] <= 10 for r in q if r[1] == k) for k in N}; t = {k: sum(r[4] <= 1 for r in q if r[1] == k) for k in N}; w = sum(r[6] <= 10 for r in q)
            print(ver, tag, f"{n['made']} ({t['made']})", f"{n['human']} ({t['human']})", w, *[int(np.median([r[4] for r in q if r[1] == k])) for k in N], sep="\t")
            if ver != "CLEAN": g = n["made"] >= need["made"] and n["human"] >= need["human"] and w <= .05 * len(K); ok &= g; print("   cell", "PASSED" if g else "FAILED")
            else: print("   scorer check (36 of 40):", "met" if n["made"] >= 36 else "MISSED")
    print("GATE", "PASSED" if ok else "FAILED", "| marks:", need)
    four = [all(T[c["id"], v, t][4] <= 1 for v in ("ORIG", "REST") for t in ("letters", "phonemes")) for c in K]; print("known cases with at most 1 decoy as high in all four cells: made %d of %d, human %d of %d" % (sum(f for f, c in zip(four, K) if c["kind"] == "made"), N["made"], sum(f for f, c in zip(four, K) if c["kind"] == "human"), N["human"]))
