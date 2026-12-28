import subprocess, sys, wave, numpy as np
RATE = 2205                                 # heights a second that are kept

def read(speed, *cut):                      # the sound of the video, played `speed` times as fast
    raw = subprocess.run(["ffmpeg", "-v", "error", *cut, "-i", sys.argv[1], "-vn", "-ac", "1", "-af",
        f"asetrate={round(44100 * speed)},aresample={RATE}", "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(raw, "<f4").astype(float)

def even(x):                                # gives every pitch from 40 to 950 Hz the same strength
    n = 2 ** 21; X = np.fft.rfft(x, n); f = np.arange(len(X)) * RATE / n; w = 9500      # 9,500 steps are 10 Hz
    power = np.cumsum(np.pad(abs(X) ** 2, w // 2))
    X /= np.sqrt((power[w:] - power[:-w]) / w) + 1e-9
    X[(f < 40) | (f > 950)] = 0
    return np.fft.irfft(X, n)[:len(x)]

def best(whole, piece):                     # the second at which the piece fits best, and the likeness there
    n = 2 ** 21; m = len(piece); power = np.cumsum(whole ** 2)
    size = np.sqrt(power[m:] - power[:-m] + power[-1] / len(whole)) * np.linalg.norm(piece)
    c = np.fft.irfft(np.fft.rfft(whole, n) * np.fft.rfft(piece, n).conj(), n)[:len(size)] / size
    k = abs(c).argmax(); return k / RATE, c[k]

# 1. The whole video 70.56 times as fast, also saved as a sound to listen to
fast = read(70.56); fast = fast[:480 * RATE]
loud = fast - np.convolve(fast, np.ones(55) / 55, "same"); loud /= 5 * np.std(loud)
with wave.open("harvest-fast.wav", "wb") as f:
    f.setnchannels(1); f.setsampwidth(2); f.setframerate(RATE); f.writeframes((loud.clip(-1, 1) * 20000).astype("<i2").tobytes())

# 2. One play of the first tone recording, at the video's own speed, cut into 17 pieces of 10 seconds
play = read(1, "-ss", "2:52:48.906", "-t", "170"); pieces = [play[a * RATE:(a + 10) * RATE] for a in range(0, 170, 10)]

# 3. Where does each piece fit best? If the play is in the slow layer, all of them lead to one starting place
for speed in (70.56, 70.2, 72):
    whole = even(np.interp(np.arange(0, len(fast), speed / 70.56), np.arange(len(fast)), fast))
    found = [best(whole, even(p)) for p in pieces]; back = max(abs(best(whole, even(p[::-1]))[1]) for p in pieces)
    start = np.array([at - 10 * i for i, (at, _) in enumerate(found)]); on = max((abs(start - s) < .01 for s in start), key=sum)
    print(f"{speed} times as fast: {on.sum()} of 17 in line, likeness {np.median([l for _, l in found]):.2f}; backwards at most {back:.2f}")
