"""coding.py : does the stand-in coder behave like the held copy? First byte and size of the Opus packets, held against recoded; and the packet sizes in the break's pauses. Writes the splices for levels.py."""
from common import *; import json, collections as C, sys
def packets(f, T=70):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-read_intervals", f"0%+{T}", "-show_entries", "packet=pts_time,size,data", "-show_data", "-of", "json", f], capture_output=True, text=True).stdout
    p = json.loads(o)["packets"]; return np.array([float(q["pts_time"]) for q in p]), np.array([int(q["size"]) for q in p]), C.Counter(q["data"].split()[1][:2] for q in p)
def enc(a, name, br, aac=False):
    r = a.astype("f4").tobytes(); g = ["-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-"]
    if aac: subprocess.run(["nice", "ffmpeg", "-y", "-v", "error", *g, "-c:a", "aac", "-b:a", "192k", W+name+".m4a"], input=r, check=True); r = None; g = ["-i", W+name+".m4a"]
    subprocess.run(["nice", "ffmpeg", "-y", "-v", "error", *g, "-c:a", "libopus", "-b:a", str(br), W+name+".webm"], input=r, check=True); return W+name+".webm"
if __name__ == "__main__":
    t, s, h = packets(LOCK); own = (t > 1.5) & (t < 25.8) | (t > 34.2); print("held: first bytes", dict(h), "| packets", len(s), "median size of LOCK's own sound", np.median(s[own]), "bytes, range", s[own].min(), s[own].max(), "| rate", round(s[own].mean()*400/1000, 1), "kbit/s")
    L = dec(LOCK, 2, 0, 70); BR = None
    for br in (128000, 160000, 176000, 192000):
        t2, s2, h2 = packets(enc(L, "own", br)); o2 = (t2 > 1.5) & (t2 < 25.8) | (t2 > 34.2); print("  recoded at", br, "first bytes", dict(h2), "median size", np.median(s2[o2]), "likeness of sizes, packet by packet", round(cor(s[:3400]-s[:3400].mean(), s2[:3400]-s2[:3400].mean()), 2))
        if BR is None or abs(np.median(s2[o2])-np.median(s[own])) < BR[1]: BR = (br, abs(np.median(s2[o2])-np.median(s[own])))
    print("rate taken:", BR[0]); P = json.load(open(W+"place.json"))
    for c, p, q in P["pauses"]: m = (t > p/SR) & (t < q/SR-.02); print("  pause after the start of", c, round(p/SR, 2), "to", round(q/SR, 2), "packets, median", np.median(s[m]), "smallest", s[m].min())
    x = dec(READ, 1); g = [np.median([P["letters"][c]["g"][k] for c in "LOCK"]) for k in (0, 1)]; v = np.concatenate([x[int(CUT[c][0]*SR):int(CUT[c][1]*SR)] for c in "LOCK"]); mute = v.copy(); i = 0; PS = []
    for c in "LOCK":
        a, b = int(CUT[c][0]*SR), int(CUT[c][1]*SR)
        for p, q in pauses(x, a, b): PS.append((c, i+p-a, i+q-a)); mute[i+p-a:i+q-a] = 0
        i += b-a
    rng = np.random.default_rng(1); print("gain left, right used in the splices, dB", np.round(db(np.abs(g)), 1)); base = int(26.2*SR)
    for aac in (0, 1):
        for kind in ("mute", "noise", "clip"):
            for k in range(30):
                y = dec(LOCK, 2, 100+40*k, 20); w = mute if kind != "clip" else v; n = np.zeros((len(v), 2))
                if kind == "noise": n = rng.normal(0, 10**(-70/20), n.shape)
                a = 6*SR; y[a:a+len(v)] = np.clip(w[:, None]*np.abs(g)+n, -1, 1); enc(y, f"sp_{kind}_{aac}_{k}", BR[0], bool(aac))
    json.dump(dict(pauses=PS, n=len(v), g=g), open(W+"splice.json", "w"))
    t3, s3, h3 = packets(W+"sp_mute_0_0.webm", 20); print("coded digital silence, packets in the first pause: median", np.median(s3[(t3 > 6+PS[0][1]/SR) & (t3 < 6+PS[0][2]/SR-.02)]), "| own sound around it", np.median(s3[t3 < 5.9]))
    for f in glob.glob(W+"sp_*.m4a"): os.remove(f)
