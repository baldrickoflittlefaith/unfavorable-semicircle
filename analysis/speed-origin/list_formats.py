"""list_formats.py: rates of the copies that YouTube offers. Keeps format number, size, rate, codec, length and day of upload; nothing else is written (yt-dlp's raw answer holds addresses and stays in memory).
Run from the project folder: python3 -I analysis/speed-origin/list_formats.py OUT.tsv ID=STATED_RATE ...   20 seconds between videos; stops at a refusal."""
import json, subprocess, sys, time, os
out = sys.argv[1]; have = {l.split("\t")[0] for l in open(out)} if os.path.exists(out) else set()
with open(out, "a") as f:
    if not have: f.write("video\tstated\tday\tseconds\tformat\tsize\trate\tcodec\n")
    for a in sys.argv[2:]:
        v, _, s = a.rpartition("=")
        if v in have: continue
        r = subprocess.run(["yt-dlp", "--ignore-config", "--no-cache-dir", "-J", "--no-playlist", "--", v], capture_output=True, text=True)
        if r.returncode:
            e = r.stderr.lower(); stop = any(w in e for w in ("bot", "429", "403", "sign in", "too many")); why = "refused" if stop else "private or removed" if any(w in e for w in ("private", "unavailable", "removed", "terminated")) else "other error"
            f.write(f"{v}\t{s}\t{why}\n"); print(v, s, why, flush=True)
            if stop: sys.exit("stopped at a refusal")
        else:
            d = json.loads(r.stdout); q = []
            for x in d["formats"]:
                if x.get("vcodec") in (None, "none") or not x.get("width") or x["format_id"].startswith("sb"): continue
                f.write("\t".join(map(str, (v, s, d.get("upload_date"), d.get("duration"), x["format_id"], f"{x['width']}x{x['height']}", x.get("fps"), x["vcodec"].split(".")[0]))) + "\n"); q.append(f"{x['format_id']}:{x['height']}p{x.get('fps')}")
            print(v, s, d.get("upload_date"), " ".join(q), flush=True)
        f.flush(); time.sleep(20)
