"""clips.py SCRATCH : three clips of the corrected layer for a listener, highest peak -14 dB, 96 to 140 s of the video (rich in notes) and the whole. Made by this project; the record is thinned out, not gone."""
import sys, subprocess, numpy as np
R = 44100; c = np.load(sys.argv[1] + "/corrected.npz"); tau = c["tau"]; at = lambda s: int(np.interp(s, np.arange(len(tau)) * .01, tau) * R)
def save(x, n, t):
    x = x.astype(float); q = np.percentile(np.abs(x), 99.5) + 1e-9; x = np.tanh(x / q / 1.5); x *= np.clip(np.minimum(np.arange(len(x)), np.arange(len(x))[::-1]) / (R / 4), 0, 1); x *= 10 ** (-14 / 20) / np.abs(x).max()
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(R), "-ac", "1", "-i", "pipe:0", "-map_metadata", "-1", "-metadata", "title=" + t, "-b:a", "128k", "analysis/retio-fall/" + n], input=x.astype("<f4").tobytes(), check=True)
save(c["R"], "whole-resampled.mp3", "RETIO, falling layer, fall undone by resampling, whole video (this project)")
save(c["R"][at(96):at(160)], "resampled-1m36.mp3", "RETIO, falling layer from 1:36 to 2:40, fall undone by resampling (this project)")
save(c["P"][100 * R:120 * R], "pitch-only-1m40.mp3", "RETIO, falling layer from 1:40 to 2:00, fall undone in pitch alone (this project)")
