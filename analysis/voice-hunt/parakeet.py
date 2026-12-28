"""parakeet.py OUT.tsv WAV...: NVIDIA parakeet-tdt-0.6b v3 (25 languages) and v2 (English). Run with an environment that has nemo."""
import sys,os,logging,torch; logging.disable(logging.WARNING)
import nemo.collections.asr as A
F=sys.argv[2:]; R=[]
for n in("v3","v2"):
    m=A.models.ASRModel.from_pretrained(f"nvidia/parakeet-tdt-0.6b-{n}",map_location="cpu").cuda().eval(); R.append([(h.text if hasattr(h,"text") else h) for h in m.transcribe(F,batch_size=8,verbose=False)]); m.cpu(); del m; torch.cuda.empty_cache()
with open(sys.argv[1],"w") as o:
    o.write("file\tparakeet_v3\tparakeet_v2\n"); [o.write(f"{os.path.basename(f)}\t{a}\t{b}\n") for f,a,b in zip(F,*R)]
