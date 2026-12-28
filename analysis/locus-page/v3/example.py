"""The main finding on LOCUS's sound, repeated in one step: 29 characters of libcef.dll stand in LOCUS 9 at 2:03:26.
   python3 example.py "LOCUS 9.webm"        needs Python 3 with numpy, and ffmpeg. Under a minute.
The text is "d:\\cef-20160616\\chromium\\src\\", the folder in which the file was built. It is in the public libcef.dll.
Each byte b of the text gives two heights in the sound. The first belongs to the noise added on saving and is not used. The second is A-law's height of the byte (b + 128) mod 256.
Ten seconds of the sound, from 2:03:21.5, are read at 360 heights a second. The 29 heights are compared with the sound at every place. The slowing took away the pitches between 171 and 180 Hz, the highest that 360 heights a second can hold. At every second height this loss looks like a slow drift. A smooth curve (a polynomial of degree 3) is therefore taken out of both before the correlation, at every place and in every control alike.
Controls: the same letters in 1,000 random orders, and the sound backwards. The place of the text was known from analysis/locus-page/v2/word.py; here it only chooses the ten seconds."""
import subprocess, sys, numpy as np
START, SECONDS, RATE, FINE = 7401.5, 10, 360, 24            # 24 moments are tried within each height
def alaw(b):                                                 # the table of A-law (ITU-T G.711), in units of 1/128 of full height
    b ^= 0x55; e = b >> 4 & 7; m = (b & 15) << 4; v = m + 8 if e == 0 else (m + 264) << (e - 1); return (v if b & 128 else -v) / 256
TABLE = np.array([alaw(b) for b in range(256)])
heights = lambda text: TABLE[(np.frombuffer(text, "u1").astype(int) + 128) % 256]
curve = lambda n: np.linalg.qr(np.vander(np.linspace(-1, 1, n), 4))[0]      # all smooth curves of degree 3
def places(sound, h):                                        # likeness of h with every second height, from every place
    w = np.lib.stride_tricks.sliding_window_view(sound, 2 * len(h) - 1)[:, ::2]; Q = curve(len(h)); w = w - w @ Q @ Q.T; z = h - Q @ (Q.T @ h)
    return w @ z / np.sqrt((w ** 2).sum(1) * (z @ z) + 1e-12)
if __name__ == "__main__":
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(START), "-t", str(SECONDS), "-i", sys.argv[1], "-map", "0:a:0", "-af", f"pan=mono|c0=c0,aresample={RATE * FINE}:filter_size=128:cutoff=0.99", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, "<f4").astype(float) * 128; moment = max(range(FINE), key=lambda p: ((x[p::FINE] - x[p::FINE].mean()) ** 4).mean() / x[p::FINE].var() ** 2); sound = x[moment::FINE]
    text = rb"d:\cef-20160616\chromium\src" + b"\\"; h = heights(text); s = places(sound, h); i = int(s.argmax()); rest = s.copy(); rest[max(0, i - 3):i + 4] = -1
    rng = np.random.default_rng(1); mixed = [places(sound, heights(bytes(rng.permutation(list(text)).tolist()))).max() for _ in range(1000)]
    print(f"{len(sound)} heights read. Best place of the text: {START + (moment + i * FINE) / (RATE * FINE):.2f} s, likeness {s[i]:.3f}. Best other place {rest.max():.3f}")
    print(f"1,000 random orders of the letters, best place of each: highest {max(mixed):.3f}, middle {np.median(mixed):.3f}. Sound backwards: {places(sound[::-1], h).max():.3f}")
    got = sound[i:i + 2 * len(h) - 1:2]; Q = curve(len(h)); z = h - Q @ (Q.T @ h); g0 = got - Q @ (Q.T @ got); k = (g0 @ z) / (g0 @ g0); fit = k * g0 + Q @ (Q.T @ h); print("character | byte | height calculated | height heard, loudness and drift fitted")
    for ch, e, g in zip(text, h, fit): print(f"{chr(ch)} | {ch} | {e:.1f} | {g:.1f}")
    print(f"typical miss {np.sqrt(np.mean((fit - h) ** 2)):.1f} of 128 units")
