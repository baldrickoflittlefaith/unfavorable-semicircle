import subprocess, sys, numpy as np

# 1. The first 180 seconds of the left channel, 48,000 heights a second
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-t", "180", "-map", "0:a:0",
    "-af", "pan=mono|c0=c0", "-ar", "48000", "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout
sound = np.frombuffer(raw, "<f4").astype(float)

# 2. The row length, from the sound alone: the highest of every 128 heights, 0:35 to 1:35
peaks = sound[35 * 48000:95 * 48000].reshape(-1, 128).max(1)
like = {n: np.corrcoef(peaks[n:], peaks[:-n])[0, 1] for n in range(60, 400)}
best = max(like, key=like.get)
print("row length", best, "likeness", round(like[best], 2))
print("best more than ten away", round(max(v for n, v in like.items() if abs(n - best) > 10), 2))

# 3. The average of every 32 heights is one byte. Four bytes are a pixel, 256 pixels a row
b = sound[58480:58480 + 256 * 256 * 4 * 32].reshape(256, 256, 4, 32).mean(3)

# 4. Red, green and blue, each less the see-through byte of its pixel; then left and right exchanged
colour = (b[..., 1:] - b[..., :1])[:, ::-1]

# 5. One scale from black to white for the whole picture, leaving out the 4% at each end
low, high = np.percentile(colour, (4, 96))
picture = (np.clip((colour - low) / (high - low), 0, 1) * 255).astype(np.uint8)
open("icon.ppm", "wb").write(b"P6 256 256 255\n" + picture.tobytes())
print("icon.ppm written; heard from 1.22 to", round((58480 + 65536 * 128) / 48000, 2), "s")
