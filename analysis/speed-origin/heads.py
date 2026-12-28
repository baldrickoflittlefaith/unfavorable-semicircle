"""heads.py: when was YouTube's copy made, and at what exact rate? Fetches the first 10 kB of format 18 (or the one named) and reads date, clock and frame steps from it. No address is written.
Run from the project folder: python3 -I analysis/speed-origin/heads.py WORK OUT.tsv ID=RATE ...   20 seconds between videos; stops at a refusal."""
import glob, os, struct, subprocess, sys, time, datetime
W, out = sys.argv[1:3]; os.makedirs(W, exist_ok=True)
for a in sys.argv[3:]:
    v, _, s = a.rpartition("="); v, _, fmt = v.partition(":"); fmt = fmt or "18"; p = f"{W}/{v}.{fmt}"
    r = subprocess.run(["yt-dlp", "--ignore-config", "--no-cache-dir", "-q", "--no-warnings", "--test", "--no-part", "-f", fmt, "-o", p, "--", v], capture_output=True, text=True)
    if r.returncode or not os.path.exists(p):
        e = r.stderr.lower(); stop = any(w in e for w in ("bot", "429", "403", "sign in")); line = f"{v}\t{s}\t{fmt}\t{'refused' if stop else 'format not offered or video gone'}"
    else:
        stop = False; b = open(p, "rb").read(); i = b.find(b"mvhd"); day = datetime.datetime.fromtimestamp(struct.unpack(">I", b[i + 8:i + 12])[0] - 2082844800, datetime.timezone.utc).strftime("%Y-%m-%d") if i > 0 else "?"
        h = b.find(b"hdlr"); vid = -1; q = 0
        while (q := b.find(b"mdhd", q + 1)) > 0:
            if b[b.find(b"hdlr", q) + 12:][:4] == b"vide": vid = q; break
        clock = struct.unpack(">I", b[vid + 16:vid + 20])[0] if vid > 0 else 0; t = b.find(b"stts", vid); n = struct.unpack(">I", b[t + 8:t + 12])[0]
        steps = [struct.unpack(">II", b[t + 12 + 8 * j:t + 20 + 8 * j]) for j in range(min(n, 4)) if len(b) >= t + 20 + 8 * j]
        rate = f"{clock / steps[0][1]:.4f}" if steps and steps[0][1] else "?"; z = b.find(b"avc1", vid + 1); z = b.find(b"stsd", vid); w, hh = struct.unpack(">HH", b[z + 12 + 4 + 28:z + 12 + 4 + 32])
        line = f"{v}\t{s}\t{fmt}\t{day}\t{w}x{hh}\t{rate}\t{n} kind(s) of step, first {steps[:3]}"
    open(out, "a").write(line + "\n"); print(line, flush=True)
    if stop: sys.exit("stopped at a refusal")
    time.sleep(20)
