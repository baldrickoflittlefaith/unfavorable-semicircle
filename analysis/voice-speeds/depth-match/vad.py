"""Share of 0.63 s pieces with speech. PYTHON -B vad.py > vad.txt"""
import glob, subprocess, numpy as np, torch, os
import nemo.collections.asr as na
R = ""; m = na.models.EncDecClassificationModel.restore_from(glob.glob(os.path.expanduser("~/.cache/torch/NeMo/*/vad_multilingual_marblenet/*/*.nemo"))[0], map_location="cuda").eval()
for f in sorted(glob.glob(R + "sources/discord-mnat/0[1-5]*.mp4")) + [R + "sources/web-finds/youtube-feb2016-coverage/3TwWqsNZkqc.mkv"]:
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32); n = 10080; p = []
    for i in range(0, len(x) // n, 64):
        y = torch.tensor(x[: len(x) // n * n].reshape(-1, n)[i:i + 64].copy(), device="cuda")
        with torch.no_grad(): p += torch.softmax(m(input_signal=y, input_signal_length=torch.full((len(y),), n, device="cuda")), -1)[:, 1].tolist()
    print(f"{np.mean(np.array(p) > .5):.2f}", round(len(x) / 16000), os.path.basename(f), flush=True)
