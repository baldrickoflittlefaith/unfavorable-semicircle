"""The lead's check that GOLDEN's sound is a Windows event log. It uses only public words that the agent's programs never contained: words that every event log stores in its record templates. Prints scores and places only, never decoded text, because an event log can hold the name of a computer or a user.
Written before running. If the file is an event log: the template words stand somewhere at a misfit far under the best of 300 shuffled orders of their own letters (the zero between letters stays, so the reading's liking for zeros helps both alike). If it is another kind of text: words of equal length from other formats, public too, should do as well; they should not.
Also: GUIDs, 16 bytes with no zeros between, as the log stores them for each source; as known to me, not looked up: AppReadiness f0be35f8-237b-4814-86b5-ade51192e503. 2,000 shuffled orders.
The first run printed no misfits, because some values are missing (nan); places holding one are now left out. The counts were right.
python3 -B lead_check.py FOLDER (the folder of final.py)"""
import glob, sys, uuid, numpy as np
V = [np.load(f)["v"].astype("f8").ravel() for f in sorted(glob.glob(sys.argv[1] + "/f_*.npz"))]; print(len(V), "runs,", sum(map(len, V)), "values"); g = np.random.default_rng(1)
def best(pats):   # least rms misfit of each pattern over every place of every run
    pats = np.asarray(pats, "f8"); L = pats.shape[1]; out = np.full(len(pats), 1e9); n = np.zeros(len(pats), int)
    for v in V:
        if len(v) < L + 1: continue
        W = np.lib.stride_tricks.sliding_window_view(v, L)
        for a in range(0, len(W), 100000): w = W[a:a + 100000]; d = np.sqrt(np.maximum((w ** 2).sum(1)[None] - 2 * pats @ w.T + (pats ** 2).sum(1)[:, None], 0) / L); d = np.where(np.isnan(d), 1e9, d); out = np.minimum(out, d.min(1)); n += (d < 4).sum(1)
    return out, n
wide = lambda s: np.array([b for c in s for b in (ord(c), 0)][:-1])
def test(kind, s, N=300):
    p = wide(s); L = [list(s)]
    for _ in range(N): q = list(s); g.shuffle(q); L.append(q)
    m, n = best([wide("".join(q)) for q in L]); print(f"{kind:9} {s[:52]:53} misfit {m[0]:6.2f} | shuffled: best {m[1:].min():6.2f} middle {np.median(m[1:]):6.2f} | places under 4: {n[0]}", flush=True)
for s in ("http://schemas.microsoft.com/win/2004/08/events/event", "Microsoft-Windows-AppReadiness/Admin", "Microsoft-Windows-AppReadiness/Operational", "Microsoft-Windows-SettingSync/Debug", "Microsoft-Windows-SettingSync/Operational", "EventRecordID", "TimeCreated", "SystemTime", "Correlation", "Qualifiers", "ProcessID", "Execution", "EventData"): test("event log", s)
for s in ("http://www.w3.org/1999/02/22-rdf-syntax-ns-description", "Software-Microsoft-Windows-CurrentVer", "requestedExecution", "InternalName_", "FileDescript", "OriginalFile", "LegalCopyri", "Translation"): test("other", s)
u = np.frombuffer(uuid.UUID("f0be35f8-237b-4814-86b5-ade51192e503").bytes_le, np.uint8).astype(float); m, n = best([u] + [g.permutation(u) for _ in range(2000)]); print(f"GUID of AppReadiness: misfit {m[0]:.2f} | shuffled: best {m[1:].min():.2f} middle {np.median(m[1:]):.2f} | places under 8: see count under 4: {n[0]}")
