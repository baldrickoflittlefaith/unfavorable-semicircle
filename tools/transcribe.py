#!/usr/bin/env python3
"""Say which of the 36 known characters is spoken in each short video, by matching the sound itself.

    python3 -I tools/transcribe.py FOLDER OUT.csv [--name REGEX] [--workers 6]

Every spoken character in these videos is a copy of one of 36 clips cut from a single recording
(see the wiki page "One recording, 36 characters"), so a true match scores near 1 and nothing else comes close.
Columns: file, number (from the name), transcript, score, runner_up, seconds, all_heard.
`transcript` is blank unless one character clearly wins. More than one confident hit is written in the order heard.
Uses the recording viewer/review/source/, and its cut points in viewer/review/segments.json.
"""
import argparse, collections, csv, json, re, subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
RATE, SURE = 4000, .85   # 4 kHz is plenty: see BAND
BAND = (90, 1700)       # the voice has almost nothing above this
MEDIA = {".mp4", ".webm", ".mkv", ".m4a", ".wav", ".mov", ".flv"}


def sound(path, seconds=15):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-t", str(seconds), "-i", str(path), "-map", "0:a:0", "-ac", "1",
                          "-ar", str(RATE), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(raw[:len(raw) // 4 * 4], np.float32).astype(float)


SIZE = 1 << 16   # 16 seconds, longer than any clip


def band(a, size=SIZE):
    f = np.fft.rfftfreq(size, 1 / RATE)
    return np.fft.irfft(np.fft.rfft(a, size) * ((f > BAND[0]) & (f < BAND[1])), size)[:len(a)]


def templates():
    source = next((ROOT / "viewer/review/source").glob("♐100453-*"))   # the full reading, A to Z then 0 to 9
    x, out = sound(source, 120), {}
    for s in json.loads((ROOT / "viewer/review/segments.json").read_text()):
        a = int((s["start"] - .03) * RATE)
        b = band(x[a:a + int((max(s["length"], .3) + .08) * RATE)])
        out[s["letter"]] = np.conj(np.fft.rfft(b, SIZE)), np.linalg.norm(b), len(b)
    return out


def hear(path, known):
    a = sound(path)
    if len(a) < RATE // 2 or a.std() < 1e-5:
        return [], len(a) / RATE
    a = band(a)
    spectrum, power, found = np.fft.rfft(a, SIZE), np.concatenate([[0], np.cumsum(a * a)]), []
    for c, (t, norm, n) in known.items():
        if n >= len(a):
            continue
        r = np.fft.irfft(spectrum * t, SIZE)[:len(a) - n]
        r = np.abs(r) / np.maximum(1e-9, np.sqrt(np.maximum(power[n:n + len(r)] - power[:len(r)], power[-1] * 1e-3)) * norm)
        i = int(r.argmax())
        found.append((float(r[i]), c, i / RATE))
    return sorted(found, reverse=True), len(a) / RATE


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("folder", type=Path); p.add_argument("out", type=Path)
    p.add_argument("--name", default="."); p.add_argument("--workers", type=int, default=6)
    o = p.parse_args()
    files = [f for f in o.folder.rglob("*") if f.suffix.lower() in MEDIA and f.stat().st_size and re.search(o.name, f.name)]
    number = lambda f: int(m[1]) if (m := re.search(r"(\d+)(?=\D*$)", re.sub(r"-[\w-]{11}$", "", f.stem))) else -1
    files.sort(key=lambda f: (re.sub(r"\d+", "", f.name[:8]), number(f), f.name))
    known, count, scores = templates(), collections.Counter(), []
    with ThreadPoolExecutor(o.workers) as pool, open(o.out, "w", newline="", encoding="utf-8") as out:
        w = csv.writer(out)
        w.writerow("file number transcript score runner_up seconds all_heard".split())
        for f, (hits, seconds) in zip(files, pool.map(lambda f: hear(f, known), files)):
            sure = []
            for r, c, t in hits:   # best first; M and N, say, can both match one sound, so keep only the better
                if r >= SURE and all(abs(t - u) > .35 for u, _ in sure):
                    sure.append((t, c))
            sure.sort()
            text = "".join(c for _, c in sure)
            if text == "AB":
                text = "ABC"   # the known "A, B, C" clip; its C is cut short
            best, second = (hits + [(0, "", 0)] * 2)[:2]
            w.writerow([str(f.relative_to(o.folder)), number(f), text, round(best[0], 3), f"{second[1]} {second[0]:.2f}", round(seconds, 2),
                        " ".join(f"{c}@{t:.2f}" for t, c in sure)])
            count[text or "(none)"] += 1
            scores.append(best[0])
    print(len(files), "files;", len(count) - ("(none)" in count), "different results;", count["(none)"], "without a clear character")
    if scores:
        print("best-match score, lowest 1%, 5%, middle:", np.percentile(scores, [1, 5, 50]).round(3))
    print(count.most_common(45))


if __name__ == "__main__":
    main()
