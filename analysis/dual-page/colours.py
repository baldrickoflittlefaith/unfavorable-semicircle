"""Frame colours of DUAL 0 to 8 in the MP4 files of the archive of 2023, for joins.py and loose.py.
nice PYTHON -B analysis/dual-page/colours.py FOLDER_WITH_MP4 OUT mean|median     FOLDER holds "♐DUAL 0.mp4" to "♐DUAL 8.mp4", unpacked from the archive (it has no DUAL 9). About 50 seconds a video.
30 frames a second; a frame that the file leaves out is filled by the one before (DUAL 0 has 119,484 of 120,000). mean: the mean of all 2,500 pixels, exact conversion. median: the middle value of every seventh pixel, ffmpeg's usual conversion; stray dots do not count."""
import sys, subprocess, numpy as np
D, O, how = sys.argv[1:4]
for i in range(9):
    flags = ["-sws_flags", "accurate_rnd+full_chroma_int+full_chroma_inp", "-vf", "scale=in_color_matrix=bt601"] if how == "mean" else []
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", f"{D}/♐DUAL {i}.mp4", "-map", "0:v:0", "-fps_mode", "cfr", "-r", "30", *flags, "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE); out = []
    while b := p.stdout.read(7500 * 1024):
        a = np.frombuffer(b, np.uint8).reshape(-1, 2500, 3); out.append(((a.sum(1, dtype=np.uint32) * 2 + 2500) // 5000 if how == "mean" else np.median(a[:, ::7], axis=1)).astype(np.uint8))
    a = np.concatenate(out); a.tofile(f"{O}/rar-{i}.rgb"); print(i, len(a), flush=True)
