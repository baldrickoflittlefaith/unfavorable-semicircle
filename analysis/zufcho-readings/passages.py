"""The two undamaged human passages: what the letter program reads, word by word with times.   python -B passages.py FOLDER"""
from common import *; import scipy.signal as ss
W = Path(sys.argv[1]); m = load(LET); inv = {v: k for k, v in VOC[LET].items()}
for tag, f in (("speech", "rapid-voice/known-speech-1-damaged-2-undone-3-original.mp3"), ("reading", "rapid-words/known-reading-1-under-strokes-2-strokes-off-3-original.mp3")):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(P / "analysis" / f), "-ar", str(SR), "-f", "f32le", "-"], stdin=subprocess.DEVNULL, capture_output=True).stdout, "<f4")
    x = x[-16 * SR:]; np.save(W / f"human-{tag}.npy", x); e = emit(m, ss.resample_poly(x, 160, 441)); g = e.argmax(1); w = []; cur = ""; last = 0; t0 = 0
    for t, c in enumerate(g):
        s = inv[c]
        if c != last and s not in ("<pad>", "<s>", "</s>", "<unk>"):
            if s == "|": w.append((t0, t, cur)); cur = ""
            else: t0 = t if not cur else t0; cur += s
        last = c
    print(tag, len(x) / SR, " ".join(f"{a * .02:.2f}-{b * .02:.2f} {q}" for a, b, q in w + [(t0, len(g), cur)]))
