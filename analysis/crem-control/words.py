"""words.py OUTDIR AUDIO... : word times of Parakeet v2 on clean recordings, on the processor"""
import sys,os,json,subprocess,logging,torch,numpy as np; logging.disable(logging.WARNING); torch.set_num_threads(2)
import soundfile as sf, nemo.collections.asr as A
O=sys.argv[1]; os.makedirs(O,exist_ok=True); m=None
for f in sys.argv[2:]:
    o=f"{O}/{os.path.basename(f)[:-4]}.json"
    if os.path.exists(o): continue
    if m is None: m=A.models.ASRModel.from_pretrained("nvidia/parakeet-tdt-0.6b-v2",map_location="cpu").eval()
    w=o[:-5]+".wav"; subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-i",f,"-ac","1","-ar","16000",w],check=True)
    with torch.inference_mode(): h=m.transcribe([w],batch_size=1,timestamps=True,verbose=False)[0]
    json.dump([(x["word"],round(x["start"],2),round(x["end"],2)) for x in h.timestamp["word"]],open(o,"w")); print(os.path.basename(f),len(h.timestamp["word"]),flush=True)
