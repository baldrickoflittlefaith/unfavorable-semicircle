"""speed7.py WORKDIR STAGE : at which speed is a speech program surest of a known text? WORKDIR/audio = the recordings of analysis/crem-control/recordings.tsv, WORKDIR/verse = Gutenberg 19221 and 1322. Run from the project folder.
Stages: readings, crem, poem. Whisper large-v3-turbo on the graphics card (under 3.2 GB of it); the program stops itself over 2.9 GB of memory."""
import sys, os, re, json, time, threading, numpy as np, torch
H = os.path.dirname(os.path.abspath(__file__)); W, ST = sys.argv[1], sys.argv[2]; sys.path[:0] = [H + "/../poem/crem", H + "/../crem-control"]
def watch():
    while True:
        k = int(next(l for l in open("/proc/self/status") if l.startswith("RssAnon")).split()[1]) / 1048576
        if k > 2.9: print("stopped by itself: %.1f GB" % k, flush=True); os._exit(3)
        time.sleep(.2)
threading.Thread(target=watch, daemon=True).start()
from emit import sound, treat
import distort as DI
from transformers import WhisperForConditionalGeneration, WhisperProcessor
torch.set_num_threads(1); torch.set_grad_enabled(False); D = "cuda"; torch.cuda.set_per_process_memory_fraction(.2); N = "openai/whisper-large-v3-turbo"
pr = WhisperProcessor.from_pretrained(N, local_files_only=True); m = WhisperForConditionalGeneration.from_pretrained(N, dtype=torch.float16, local_files_only=True, device_map=D).eval(); tk = pr.tokenizer
pre = tk.convert_tokens_to_ids(["<|startoftranscript|>", "<|en|>", "<|transcribe|>", "<|notimestamps|>"]); norm = lambda s: re.sub(r" +", " ", re.sub(r"[^A-Z ]", " ", s.upper().replace("'", "").replace("\u2019", ""))).strip()
src = open(H + "/../poem/crem/score.py").read(); g = {}; exec(src[src.index("POEM"):src.index("L=[norm")], g); L = [norm(x) for x in g["POEM"]]
SPEEDS = [.8, .9, 1., 1.1, 1.2, 1.3, 1.4, 1.5, 1.6]; TR = ("flat", "lowcut")
def verse():
    o = []
    for f in ("19221.txt", "1322.txt"): t = open(W + "/verse/" + f, errors="ignore").read(); t = t[t.index("*** START"):t.index("*** END")].split("\n")[60:]; o.append([norm(x) for x in t if len(norm(x)) > 12])
    return o
V = verse()
def stretches(n, k, rng, tol=2):
    R = []
    for B in V:
        got = set()
        while len(got) < k // 2:
            i = rng.integers(len(B) - 60); s = " ".join(B[i:i+60]); c = [q for q in range(n - tol, n + tol + 1) if s[q] == " " and s[q-1] != " "]
            if c: got.add(s[:c[rng.integers(len(c))]])
        R += sorted(got)
    return R
def enc(x, sp):
    """x: samples x 2 at 44100 a second; played sp times faster, as a tape"""
    Z = [np.pad(treat(x, "mix", sp, e, 0).numpy(), 4800) for e in TR]; assert max(map(len, Z)) <= 480000; return m.model.encoder(pr(Z, sampling_rate=16000, return_tensors="pt").input_features.to(D).half()).last_hidden_state
def logp(h, texts, B=20, cum=False):
    q = [pre + tk(" " + t.lower(), add_special_tokens=False).input_ids + [tk.eos_token_id] for t in texts]; o = sorted(range(len(q)), key=lambda i: len(q[i])); R = [None] * len(q)
    for i in range(0, len(o), B):
        j = o[i:i+B]; w = max(len(q[a]) for a in j); I = torch.tensor([q[a] + [tk.eos_token_id] * (w - len(q[a])) for a in j], device=D); s = 0
        for k in range(len(h)):
            z = m.proj_out(m.model.decoder(input_ids=I[:, :-1], encoder_hidden_states=h[k:k+1].expand(len(j), -1, -1), use_cache=False).last_hidden_state[:, 3:]).float(); s = s + (z.gather(2, I[:, 4:, None])[..., 0] - z.logsumexp(-1)) / len(h); del z
        s = s.cpu().numpy()
        for a, r in zip(j, s): r = r[:len(q[a]) - 5]; R[a] = r.cumsum() if cum else float(r.sum())
    return R if cum else np.array(R)
two = lambda y: torch.from_numpy(np.stack([y, y], 1).astype("f4")) / 2
def top(c, s=SPEEDS):
    """top of a parabola through the best speed and its neighbours"""
    c = np.asarray(c); i = int(np.clip(c.argmax(), 1, len(c) - 2)); a, b, d = c[i-1:i+2]; q = a - 2 * b + d; return float(np.clip(s[i] + (0 if q >= 0 else .5 * (a - d) / q) * (s[1] - s[0]), s[0], s[-1]))
HA = 16930; CR = "one-offs/second-channel/CREM-XCDr5WjuMbw.webm"; cs = lambda a, n: sound(CR, a, n); HV = "one-offs/second-channel/♐HARVEST-Zi0Xvn2AeFc.webm"
def curve(x, text, rng, speeds=SPEEDS, k=40): T = [text] + stretches(len(text), k, rng); out = []; [out.append(logp(enc(x, s), T)) for s in speeds if len(x) / 44100 / s < 29.4]; return [float(r[0] - np.median(r[1:])) for r in out]
if __name__ == "__main__" and ST == "readings":
    C = json.load(open(H + "/../crem-control/cases.json")); SG = json.load(open(H + "/../crem-control/r/strength.json")); y = DI.load(CR, 1.2, 40.7); hi, lo = DI.loudquiet(y); crem = (hi, lo, DI.crest(y)); res = json.load(open(W + "/readings.json")) if os.path.exists(W + "/readings.json") else []; done = {r["id"] for r in res}
    for n, c in enumerate(C):
        if c["id"] in done: continue
        x = DI.load(W + "/audio/" + c["file"], max(0, c["a"] - .2), c["b"] + .3); text = " ".join(c["pieces"]); r = dict(id=c["id"], rate=c["words"] / (c["b"] - c["a"]))
        for kind in "AB":
            st = max(0, SG[c["id"]][kind]["step"][0] - 2)                     # two steps milder than CREM's equal, so that a top can be seen at all
            for sl in (1., 1.25):
                z = DI.speed(x, 1 / sl) if sl != 1 else x
                if len(z) / 44100 > 29.0: z = z[:29 * 44100]
                d = two(DI.distort(z, kind, st, crem, n)); sp = [s for s in SPEEDS if len(z) / 44100 / s < 29.4]; cv = curve(d, text, np.random.default_rng(n), sp); r[kind + str(sl)] = (top(cv, sp), [round(v, 1) for v in cv])
        res.append(r); print("%-34s %.2f words/s | " % (c["id"][:34], r["rate"]) + " | ".join("%s f* %.2f lead %5.1f" % (k, r[k][0], max(r[k][1])) for k in ("A1.0", "A1.25", "B1.0", "B1.25")), "| RSS %.1f GB" % (int(next(l for l in open("/proc/self/status") if l.startswith("RssAnon")).split()[1]) / 1048576), flush=True); json.dump(res, open(W + "/readings.json", "w"))
if __name__ == "__main__" and ST == "crem":
    for nm, ls, a, n in (("lines 7 to 12", L[5:11] if len(L) == 18 else L[6:12], 19.5, 21.2), ("lines 1 to 6", L[:5] if len(L) == 18 else L[:6], 0., 19.5)):
        t = " ".join(ls); cv = curve(cs(a, n), t, np.random.default_rng(1), k=100); print(nm, len(t.split()), "words:", t[:50], "... | lead over the middle of 100 verses at speeds", dict(zip(SPEEDS, np.round(cv, 1).tolist())), "| f* %.2f" % top(cv), flush=True)
def perms(ls, rng, k): 
    import itertools
    al = [p for p in itertools.permutations(range(len(ls))) if p != tuple(range(len(ls)))]; return [" ".join(ls[i] for i in p) for p in (al if len(al) <= k else [al[i] for i in rng.permutation(len(al))[:k]])]
def scored(x, h, texts, s): return logp(enc(x, s), texts) - logp(enc(h[:len(x)], s), texts)
if __name__ == "__main__" and ST == "poem":
    hv = sound(HV, HA, 30); A, B7 = L[:5], L[5:11]; rng = np.random.default_rng(4); xa, xb = cs(0., 19.5), cs(19.5, 21.2); T = [" ".join(B7)] + perms(B7, rng, 100); lead = {}
    for s in SPEEDS: r = scored(xb, hv, T, s); lead[s] = float(r[0] - r[1:].max()); print("lines 7 to 12, speed %.1f: score %.1f, best of 100 wrong orders %.1f" % (s, r[0], r[1:].max()), flush=True)
    S = max(lead, key=lead.get); print("CHOSEN speed", S)
    for s in (1., S):
        T = [" ".join(A)] + perms(A, rng, 200) + stretches(len(" ".join(A)), 1000, np.random.default_rng(6)); r = scored(xa, hv, T, s); o, v = r[1:120], r[120:]; print("lines 1 to 6, speed %.1f: score %.1f | wrong orders best %.1f, as good %d of %d | other verse best %.1f, as good %d of %d" % (s, r[0], o.max(), (o >= r[0]).sum(), len(o), v.max(), (v >= r[0]).sum(), len(v)), flush=True)
        base = " ".join(B7); nb = len(tk(" " + base.lower(), add_special_tokens=False).input_ids); C13 = [L[11]] + [L[i] for i in range(len(L)) if i not in range(5, 12)] + [L[10]] + stretches(len(L[11]), 1000, np.random.default_rng(8)); G = []
        for snd in (xb, hv[:len(xb)]): q = logp(enc(snd, s), [base + " " + t for t in C13], cum=True); G.append([z[nb-1:] - z[nb-1] for z in q])
        gain = np.array([(a - b)[1:].max() for a, b in zip(*G)]); n = len(C13) - 1000; print("line 13 (any cut), speed %.1f: gain %.1f, best cut after %d of its pieces | other lines best %.1f | other verse: middle %.1f best %.1f, as good %d of 1000" % (s, gain[0], 1 + int((G[0][0] - G[1][0])[1:].argmax()), gain[1:n].max(), np.median(gain[n:]), gain[n:].max(), (gain[n:] >= gain[0]).sum()), flush=True)
if __name__ == "__main__" and ST == "control":
    C = json.load(open(H + "/../crem-control/cases.json")); SG = json.load(open(H + "/../crem-control/r/strength.json")); y = DI.load(CR, 1.2, 40.7); hi, lo = DI.loudquiet(y); crem = (hi, lo, DI.crest(y)); hv = sound(HV, HA, 30); tot = {}
    for n, c in enumerate(C):
        x = DI.load(W + "/audio/" + c["file"], max(0, c["a"] - .2), c["b"] + .3); cut = int((c["starts"][3] - max(0, c["a"] - .2)) * 44100); P = c["pieces"]
        for kind in "AB":
            d = two(DI.distort(x, kind, SG[c["id"]][kind]["step"][0], crem, n)); a, b = d[:cut], d[cut:]; rng = np.random.default_rng([9, n]); t1, t2 = " ".join(P[:3]), " ".join(P[3:]); V1 = stretches(len(t1), 40, rng); V2 = stretches(len(t2), 200, rng); ot = " ".join(c["other"][:3]); V3 = stretches(len(ot), 200, rng)
            sc = {s: (lambda r: float(r[0] - r[1:].max()))(scored(a, hv, [t1] + V1, s)) for s in SPEEDS if max(len(a), len(b)) / 44100 / s < 29}; S = max(sc, key=sc.get); w = {}
            for nm, s in (("speed 1", 1.), ("chosen", S)): r = scored(b, hv, [t2] + V2 + [ot] + V3, s); w[nm] = (int((r[1:201] >= r[0]).sum()), int((r[202:] >= r[201]).sum())); [tot.setdefault((kind, nm, z), []).append(w[nm][i]) for i, z in enumerate(("read", "not read"))]
            print("%-32s %s chosen %.1f | verses as good, of 200 (read, not read): speed 1 %s, chosen %s" % (c["id"][:32], kind, S, w["speed 1"], w["chosen"]), flush=True)
    for k, v in tot.items(): print(k, "accepted (at most 2 of 200 as good): %d of %d" % (sum(q <= 2 for q in v), len(v)))
