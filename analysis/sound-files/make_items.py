"""make_items.py TMP (work/sound-files): one row per distinct soundtrack. Starts from analysis/voice-hunt/inputs/items.tsv (every distinct sound but the letter
clips), puts the noise clips in TMP/noise, adds one file of each short Twitter series and 40 letter clips as voice controls."""
import sys, pickle, csv, subprocess, json, pathlib, hashlib, collections, random, numpy as np
P = pathlib.Path(__file__).resolve().parents[2]; T = pathlib.Path(sys.argv[1]); (T/"noise").mkdir(exist_ok=True, parents=True)
out = []; d = pickle.load(open(P/"analysis/season15/inputs/noise.pkl", "rb"))
for k, v in d.items(): np.clip(np.round(v["a"]*32768), -32768, 32767).astype("<i2").tofile(T/"noise"/(k[:8]+".s16"))
for l in open(P/"analysis/voice-hunt/inputs/items.tsv"):
    c = l.rstrip("\n").split("\t")
    c[6] = str((T/"noise"/(c[0]+".s16")).resolve()).replace(str(P)+"/", "") if c[5].startswith("CLIP") else c[6].replace(str(P)+"/", "")
    out.append(c)
have = {c[0] for c in out}
def probe(f):
    s = json.loads(subprocess.run(["ffprobe","-v","error","-select_streams","a:0","-show_entries","stream=sample_rate,channels:format=duration","-of","json",str(f)],capture_output=True,text=True).stdout)
    m = subprocess.run(["ffmpeg","-nostdin","-v","error","-i",str(f),"-map","0:a:0","-c","copy","-f","md5","-"],capture_output=True,text=True).stdout.strip()[4:12]
    return m, s["streams"][0]["sample_rate"], str(s["streams"][0]["channels"]), "%.1f"%float(s["format"]["duration"])
tw = next(P.glob("archive-org/unfavorable-semicircle-archive/extracted/*/Twitter"))
for s in sorted(tw.iterdir()):
    if not s.is_dir() or s.name.startswith(("CAB",)): continue
    g = collections.OrderedDict()
    for f in sorted(s.iterdir()):
        if f.suffix != ".mp4": continue
        h = f.stat().st_size if len(list(s.iterdir())) > 400 else 0
        r = subprocess.run(["ffmpeg","-nostdin","-v","error","-i",str(f),"-map","0:a:0","-c","copy","-f","md5","-"],capture_output=True,text=True).stdout.strip()[4:12]
        g.setdefault(r, [0, f]); g[r][0] += 1
    print(s.name, "distinct sounds", len(g), flush=True)
    for r, (n, f) in g.items():
        if r and r not in have: have.add(r); m, sr, ch, du = probe(f); out.append([m, sr, ch, du, str(n), "TW "+s.name.replace(" series","")+" "+f.stem[:20], str(f.relative_to(P))])
open(P/"analysis/sound-files/items.tsv", "w").write("".join("\t".join(c)+"\n" for c in out)); print(len(out))
