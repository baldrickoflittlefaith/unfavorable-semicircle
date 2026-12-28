"""The end of the sentence in LOCUS 2 from the wave to the characters. Run from the project folder: python -B analysis/audio-lists/wave_to_bytes.py
Wave: read here from the public WebM copy. Dots: the heights in analysis/files-as-sound/locus_steps.txt (two copies averaged, highest pitches restored).
Also prints how far the plain wave lies from the restored heights, and places the sentence again on this one copy, without the log's heights."""
import subprocess, sys, numpy as np
sys.path[:0] = ["analysis/shorter-pages", "analysis/locus-values"]
import kit; from kit import sheet, words, ring, font, INK, DIM, ORANGE, BLUE; from decode import law
F = "archive-org/unfavorablesemicircle_201912/youtube2/♐LOCUS 2-P7AJOCrJJMc.webm"; SR, STEP, N = 44100, 44100/360, 10
x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", F, "-t", "4", "-map", "0:a:0", "-af", "pan=mono|c0=c0", "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout, "<f4").astype(float)*128
L = [l.rstrip("\n").split(" | ") for l in open("analysis/files-as-sound/locus_steps.txt") if l.count(" | ") == 5][1:]
want = np.array([[float(v) for v in l[4].split()] for l in L]).ravel(); read = np.array([[float(v) for v in l[5].split()] for l in L]).ravel(); at = lambda s: np.interp(s, np.arange(len(x)), x)
S = max(range(int(1.2*SR)), key=lambda s: np.corrcoef(at(s+np.arange(78)*STEP), want)[0, 1]); plain = at(S+np.arange(78)*STEP); d = plain-read
print(f"sentence begins at {S/SR:.3f} s; likeness of the plain wave {np.corrcoef(plain, want)[0, 1]:.3f}")
print(f"plain wave minus restored height: first of each pair {d[::2].min():.1f} to {d[::2].max():.1f}, second {d[1::2].min():.1f} to {d[1::2].max():.1f}")
A = law("alaw"); near = [int(np.abs(A-v).argmin()) for v in read[1::2]]; hit = sum(b == int(l[3].split()[1]) for b, l in zip(near, L)); print("nearest A-law byte is the right second byte in", hit, "of 39;", [l[0] for b, l in zip(near, L) if b == int(l[3].split()[1])])
lo = [int(np.abs(A-v).argmin()) for v in read[::2]]; print("first bytes, right or of equal height within 0.3:", sum(abs(A[int(l[3].split()[0])]-v) < 1 for v, l in zip(read[::2], L)), "of 39 miss by under 1")
im, D = sheet(1010); X0, DX = 110, 45.; T = L[-N:]; k0 = 78-2*N; y = lambda v: 420-v*2.75; X = lambda k: X0+(k-k0)*DX
words(D, 20, 48, "The wave in the video, with its values", INK, 38)
for v in (0, 100): D.line([80, y(v), 985, y(v)], fill="#333333", width=2); words(D, 70, y(v), str(v), DIM, 30, "rm")
s = np.arange(S+(k0-.6)*STEP, S+77.6*STEP); q = [(X((a-S)/STEP), y(v)) for a, v in zip(s, at(s))]; D.line(q, fill="#b9b9b6", width=4, joint="curve")
for k in range(k0, 78):
    c = ORANGE if k % 2 else BLUE; D.line([X(k), y(plain[k]), X(k), y(read[k])], fill=c, width=3); D.ellipse([X(k)-9, y(read[k])-9, X(k)+9, y(read[k])+9], fill=c)
words(D, 20, 560, "The bytes that give these heights in A-law", INK, 34)
words(D, 20, 760, "The byte of the program", INK, 34)
words(D, 20, 900, "Its character", INK, 34)
for i, l in enumerate(T):
    a, b = map(int, l[3].split()); m = (X(k0+2*i)+X(k0+2*i+1))/2; words(D, m, 608, str(a), BLUE, 34, "mm"); words(D, m, 662, str(b), ORANGE, 34, "mm")
    n = (b+(a > 127)) % 256 ^ 128; assert n == int(l[1]); words(D, m, 806, str(n), ORANGE, 34, "mm"); words(D, m, 956, "space" if l[0] == "' '" else l[0].strip("'"), INK, 28 if l[0] == "' '" else 50, "mm")
    if i: [D.line([m-DX, a, m-DX, b], fill="#3a3a3a", width=2) for a, b in ((585, 685), (782, 830), (925, 985))]
kit.O = "analysis/audio-lists/"; kit.save(im, "wave-to-bytes.png")
