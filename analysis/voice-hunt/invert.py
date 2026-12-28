"""invert.py CODEDIR ITEMS.tsv OUT.tsv [maxseconds]: voice-scrambler check. Speed 1, spectrum turned upside down below 2.8, 3.0, 3.3, 3.5 and 4.0 kHz (f -> carrier - f), forwards, mix channel, raw and noise-reduced; same VAD and tagger. Also the uninverted window for comparison."""
import sys,subprocess; sys.path.insert(0,sys.argv[1]); from vlib import *
ast=AST(); vad=VAD(); mx=float(sys.argv[4]) if len(sys.argv)>4 else 3700; ix=[ast.lab.index(c) for c in("Speech","Male speech, man speaking","Female speech, woman speaking","Narration, monologue","Conversation","Speech synthesizer")]; f=torch.fft.rfftfreq(NP,1/SR).to(D); n=0
o=open(sys.argv[3],"w"); o.write("id\tname\tcarrier\tden\tstart\tscore\tspeech\tvad_share\n")
for l in open(sys.argv[2]):
    id_,sr,ch,dur,_,nm,p=l.rstrip("\n").split("\t"); sr,ch=int(sr),int(ch)
    if float(dur)>mx or float(dur)<6 or p.endswith(".s16"): continue
    q=subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-i",p,"-map","0:a:0","-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout; x=np.frombuffer(q,np.int16)[:,None]; S=np.arange(0,max(len(x)/SR-1.5,.1),10)
    for i in range(0,len(S),32):
        y=resample(grab(x,SR,S[i:i+32],1.)[...,0]); F=torch.fft.rfft(y)
        for c in (0,2800,3000,3300,3500,4000):
            if c: k=int(round(c*NP/SR)); G=torch.zeros_like(F); G[:,:k+1]=F[:,:k+1].flip(1).conj(); z=torch.fft.irfft(G,NP)
            else: z=y
            for d in (0,1):
                w,r=norm(denoise(z) if d else z); w=core(w); v=(vad(w)>.5).float().mean(1); a=ast(w)[:,ix].max(1).values.sigmoid(); s=a*(.25+.75*(v/.3).clamp(max=1)); n+=len(s)
                for j in torch.nonzero((s>.05)&(r>2e-5))[:,0].tolist(): o.write(f"{id_}\t{nm}\t{c}\t{d}\t{S[i+j]:g}\t{s[j]:.3f}\t{a[j]:.3f}\t{v[j]:.2f}\n")
print("windows",n)
