"""Step 5.  PY -B analysis/rapid-voice/controls.py WORK controls|harsh|rapid"""
import sys,os,json,subprocess,numpy as np; W,mode=sys.argv[1:3]; sys.argv=[sys.argv[0],W,"lib"]; sys.path.insert(0,"analysis/rapid-voice"); import make as M,features as F
K=json.load(open("analysis/rapid-voice/rule.json")); H=json.load(open(W+"/h.json")); SR=44100; L=48*SR
def score(x): X=F.piece(x,0); s=np.clip((X-np.array(K["m"]))/np.array(K["s"]),-4,4)@np.array(K["w"])+K["b"]; return s,X
def say(n,x): s,X=score(x); print(f"{n}: {s.mean():+.2f} against the limit {K['limit']:+.2f}: {'speech' if s.mean()>K['limit'] else 'refused'}; windows {np.round(s,2).tolist()}",flush=True); return X
def rd(f,a,d): return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(a),"-t",str(d),"-i",f,"-map","0:a:0","-ar","44100","-ac","2","-f","f32le","-"],capture_output=True,stdin=subprocess.DEVNULL).stdout,"<f4").reshape(-1,2).astype(float).mean(1)
if mode=="controls":
    for n,x in (("CREM",rd("one-offs/second-channel/CREM-XCDr5WjuMbw.webm",0,40.7)),("BELT 2",rd("stabilitory-newing-BELT/⊕BELT 2.mp4",322,48))):
        x=np.tile(x,2)[:L]; y,o=M.damage(x,77,H); c,t=M.check(y); say(n+", damaged as RAPID (counts)",y); print("   marks of step 1:",{k:bool(v) for k,v in c.items()},"sound",round(o["g"],2)); say(n+", as in the video",x)
if mode=="harsh":
    T=[l.split("\t") for l in open(W+"/list.tsv")]; T=[r for r in T if r[2]=="held" and r[1] in("reading","list","computer voice")]; hit=[]
    G={l.split("\t")[0]:float(l.split("\t")[4].split()[1]) for l in open("analysis/rapid-voice/make.txt") if "\t" in l}
    for i,r in enumerate(T):
        x=np.load(f"{W}/k/{r[0]}.npy").astype(float); rng=np.random.default_rng(500+i); ru=M.D.rumble(L,rng,M.SH); no=rng.normal(size=L); y,o=M.damage(x,1,H,rounds=1) if False else (None,None)
        c=np.load(f"{W}/d/{r[0]}.npy").astype(float); B=M.D.bands(x); eq=np.interp(np.log(np.maximum(np.fft.rfftfreq(L,1/SR),1)),np.log(M.FC),np.clip(M.D.bands(c)-B-np.mean(M.D.bands(c)-B),-20,20)); z=np.fft.irfft(np.fft.rfft(x)*10**(eq/20)*(np.fft.rfftfreq(L,1/SR)>45),L); z/=z.std(); y=.945*np.clip(M.GAIN*(ru+G[r[0]]/3*z+H*no),-1,1); y=M.D.coder(M.D.mp3(y)); s=score(y)[0].mean(); hit.append(s>K["limit"]); print(r[0],round(s,2),"above" if hit[-1] else "below",sep="\t",flush=True)
    print(f"harsher grade: found {sum(hit)} of {len(hit)} ({np.mean(hit):.2f})")
if mode=="rapid":
    a=np.fromfile(W+"/rapid-webm.f32","<f4").astype(float)[SR:49*SR]; b=np.fromfile(W+"/rapid-mp4.f32","<f4").reshape(-1,2)[:,0].astype(float)[SR:49*SR]*1.424
    X=say("RAPID, WebM (counts)",a); say("RAPID, MP4",b); s=(X.mean(0)-K["m"])/np.array(K["s"]); w=np.array(K["w"])*np.clip(s,-4,4)
    T=[l.split("\t") for l in open(W+"/list.tsv")]; Q=np.load(W+"/"+K["features"]+".npz"); sp=np.array([Q[r[0]].mean(0) for r in T if r[1] in("reading","list","computer voice")]); ot=np.array([Q[r[0]].mean(0) for r in T if r[1] not in("reading","list","computer voice","singing")]); dr=np.array([Q[r[0]].mean(0) for r in T if r[1]=="drums"])
    print("measure\tRAPID\tspeech 10-50-90%\tother 10-50-90%\tdrums, middle\tshare in the score")
    for i in np.argsort(-np.abs(w)): print(F.NAMES[i],f"{X.mean(0)[i]:.2f}",*[" ".join(f"{v:.2f}" for v in np.quantile(q[:,i],(.1,.5,.9))) for q in (sp,ot)],f"{np.median(dr[:,i]):.2f}",f"{w[i]:+.2f}",sep="\t")
