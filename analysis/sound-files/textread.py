"""Read a soundtrack as one value per imported byte (8-bit unsigned: byte = sample*128+128), at a given rate of bytes a second.
values(path, channel, rate, ph=None) -> (float32 array, phase). The sound is decoded on the fly, cut off above half the byte rate
(FFT, in overlapping blocks) and sampled at (k+ph)/rate. ph, if not given, is the one of 40 that puts the values nearest whole numbers
over the first 200,000 samples that are not silent."""
import subprocess, numpy as np
def pcm(path, block=1 << 22, sr=None, t0=None, dur=None):
    """yield (block, channels) float32 at the file's own rate"""
    j = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=sample_rate,channels", "-of", "csv=p=0", path], capture_output=True, text=True).stdout.strip().split(",")
    ch = int(j[1])
    c = ["ffmpeg", "-nostdin", "-v", "error", "-threads", "1"] + (["-ss", str(t0)] if t0 else []) + ["-i", path] + (["-t", str(dur)] if dur else []) + ["-map", "0:a:0", "-f", "f32le", "-"]
    p = subprocess.Popen(c, stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(block * ch * 4)
        if not b: break
        yield np.frombuffer(b[:len(b) // (4 * ch) * 4 * ch], "<f4").reshape(-1, ch)
    p.stdout.close(); p.wait()
def rate_of(path):
    return int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=sample_rate", "-of", "csv=p=0", path], capture_output=True, text=True).stdout.strip().strip(","))
def lowpassed(path, channel, cut, t0=None, dur=None):
    """yield (first sample number, filtered block); the blocks join without gaps"""
    sr = rate_of(path); B = 1 << 20; E = 1 << 16; hold = np.zeros(E); buf = np.zeros(0); pos = 0
    def filt(seg):
        F = np.fft.rfft(seg); f = np.fft.rfftfreq(len(seg), 1 / sr)
        F *= np.clip((cut * 1.03 - f) / (cut * .03), 0, 1)
        return np.fft.irfft(F, len(seg))
    for a in pcm(path, B, t0=t0, dur=dur):
        buf = np.r_[buf, a[:, channel].astype("f8")]
        while len(buf) >= B + E:
            y = filt(np.r_[hold, buf[:B + E]])[E:E + B]; yield pos, y; hold = buf[B - E:B]; buf = buf[B:]; pos += B
    if len(buf):
        y = filt(np.r_[hold, buf, np.zeros(E)])[E:E + len(buf)]; yield pos, y
def values(path, channel, rate, ph=None, t0=None, dur=None, scale=128., offset=128.):
    sr = rate_of(path); step = sr / rate
    if ph is None:
        got = []; n = 0
        for _, y in lowpassed(path, channel, rate / 2, t0, dur):
            if not got:
                nz = np.nonzero(np.abs(y - np.median(y[:1000])) > 2e-3)[0]
                if not len(nz): continue
                y = y[nz[0]:]
            got.append(y); n += len(y)
            if n >= int(300000 * max(1, step / 8)) or n > 3 << 20: break
        y = np.concatenate(got) if got else np.zeros(1000); best = []
        for q in np.arange(40) / 40:
            t = np.arange(int((len(y) - 1) / step) - 2) * step + q * step
            v = np.interp(t, np.arange(len(y)), y) * scale
            v = v[np.abs(v - np.median(v)) > .5] if np.mean(np.abs(v - np.median(v)) > .5) > .01 else v
            best.append((abs(np.exp(2j * np.pi * v).mean()), q))
        ph = max(best)[1]
    out = []; k = 0; last = np.zeros(0); start = 0
    for pos, y in lowpassed(path, channel, rate / 2, t0, dur):
        y = np.r_[last, y]; start = pos - len(last); end = start + len(y) - 1
        k1 = int(np.floor(end / step - ph))
        if k1 >= k:
            t = (np.arange(k, k1 + 1) + ph) * step
            out.append((np.interp(t - start, np.arange(len(y)), y) * scale + offset).astype("f4")); k = k1 + 1
        last = y[-4:]
    return np.concatenate(out), ph
