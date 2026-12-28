"""Part D of CHECKS.txt: which ways of opening a file as GSM hold the last good block?   python -I -B hold.py PROGRAM > hold.txt
libsndfile only. The program is read as data, never run. The WAV made in memory is our own control."""
import sys, io, struct, numpy as np, soundfile as sf
b = open(sys.argv[1], "rb").read()[2000000:2000000 + 65 * 33 * 200]
def held(d, n=160): q = d[:len(d) // n * n].reshape(-1, n); return float((q[1:] == q[:-1]).all(1).mean()), len(q)
print(sf.__libsndfile_version__)
for ch in (1, 2):
    try: d = sf.read(io.BytesIO(b), format="RAW", subtype="GSM610", samplerate=8000, channels=ch, dtype="int16")[0]; print("raw GSM,", ch, "channel(s): blocks identical to the one before %.3f of %d" % held(d.reshape(-1)))
    except Exception as e: print("raw GSM,", ch, "channel(s): refused:", e)
g = np.frombuffer(b[:len(b) // 33 * 33], "u1")[::33] >> 4 == 13; print("frames that do not start with 1101: %.3f of %d" % (1 - g.mean(), len(g)))
n = len(b) // 65; fmt = struct.pack("<HHIIHHHH", 0x31, 1, 8000, 1625, 65, 0, 2, 320); body = b"WAVE" + b"fmt " + struct.pack("<I", len(fmt)) + fmt + b"fact" + struct.pack("<II", 4, n * 320) + b"data" + struct.pack("<I", n * 65) + b[:n * 65]
d = sf.read(io.BytesIO(b"RIFF" + struct.pack("<I", len(body)) + body), dtype="int16")[0]; print("GSM in WAV (65 bytes, 2 blocks): blocks of 160 identical to the one before %.3f of %d; of 320: %.3f of %d" % (held(d) + held(d, 320)))
