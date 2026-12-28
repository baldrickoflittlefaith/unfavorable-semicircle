"""asr.py OUT.tsv WAV...: whisper large-v3 (free language + forced English, no history) and an espeak-phoneme wav2vec2, one row per file"""
import sys,torch,numpy as np,soundfile as sf,os,re,json
from transformers import WhisperForConditionalGeneration,WhisperProcessor,Wav2Vec2ForCTC
from huggingface_hub import snapshot_download as sd
torch.cuda.set_per_process_memory_fraction(.55); D="cuda"; pr=WhisperProcessor.from_pretrained("openai/whisper-large-v3"); m=WhisperForConditionalGeneration.from_pretrained("openai/whisper-large-v3",dtype=torch.float16).half().to(D).eval()
pd=sd("facebook/wav2vec2-lv-60-espeak-cv-ft",local_files_only=True,allow_patterns=["*.json"]); vo={v:k for k,v in json.load(open([os.path.join(r,"vocab.json") for r,_,f in os.walk(os.path.dirname(pd)) if "vocab.json" in f][0])).items()}
w=Wav2Vec2ForCTC.from_pretrained("facebook/wav2vec2-lv-60-espeak-cv-ft").half().to(D).eval()
tk=pr.tokenizer; sot=tk.convert_tokens_to_ids("<|startoftranscript|>"); nos=tk.convert_tokens_to_ids("<|nospeech|>"); lang={k:v for k,v in tk.get_vocab().items() if re.fullmatch(r"<\|[a-z]{2,3}\|>",k)}; li=torch.tensor(list(lang.values())); ln=list(lang)
F=sys.argv[2:]; o=open(sys.argv[1],"w"); o.write("file\tp_nospeech\tlang\tp_lang\tauto\tlp_auto\ten\tlp_en\tphones\tphone_conf\n")
for i in range(0,len(F),4):
    A=[sf.read(f,dtype="float32")[0] for f in F[i:i+4]]; f=pr(A,sampling_rate=16000,return_tensors="pt").input_features.to(D).half()
    with torch.inference_mode():
        l=m(input_features=f,decoder_input_ids=torch.full((len(A),1),sot,device=D)).logits[:,0].float(); ns=l.softmax(-1)[:,nos].tolist(); lp=l[:,li].softmax(-1).max(-1)
        R=[]
        for lg in (None,"en"):
            if lg=="en" and all(ln[j]=="<|en|>" for j in lp.indices.tolist()): R.append(R[0]); break
            g=m.generate(f,task="transcribe",language=[ln[j][2:-2] for j in lp.indices.tolist()] if lg is None else lg,return_dict_in_generate=True,output_scores=True,max_new_tokens=70,num_beams=1,do_sample=False)
            seq=g["sequences"] if isinstance(g,dict) else g.sequences; sc=g["scores"] if isinstance(g,dict) else g.scores; n=len(sc); t=seq[:,-n:]; q=torch.stack([s.float().log_softmax(-1).gather(1,t[:,j:j+1])[:,0] for j,s in enumerate(sc)],1); mk=(t!=tk.eos_token_id)|(torch.arange(n,device=D)==0); q=q.masked_fill(~torch.isfinite(q),0)
            R.append((tk.batch_decode(t,skip_special_tokens=True),((q*mk).sum(1)/mk.sum(1)).tolist())); del g,sc,seq,q,t; torch.cuda.empty_cache()
        ph=[]
        for a in A:
            z=torch.tensor((a-a.mean())/(a.std()+1e-6),device=D).half()[None]; e=w(z).logits.float().softmax(-1)[0]; c,k=e.max(-1); u=[(int(k[j]),float(c[j])) for j in range(len(k)) if k[j]>3 and (j==0 or k[j]!=k[j-1])]; ph.append((" ".join(vo[a_] for a_,_ in u),np.mean([b for _,b in u]) if u else 0))
    for j,p in enumerate(F[i:i+4]):
        cl=lambda s:s.strip().replace("\t"," ").replace("\n"," "); o.write(f"{os.path.basename(p)}\t{ns[j]:.2f}\t{ln[lp.indices[j]][2:-2]}\t{lp.values[j]:.2f}\t{cl(R[0][0][j])}\t{R[0][1][j]:.2f}\t{cl(R[1][0][j])}\t{R[1][1][j]:.2f}\t{ph[j][0]}\t{ph[j][1]:.2f}\n")
    o.flush(); torch.cuda.empty_cache()
