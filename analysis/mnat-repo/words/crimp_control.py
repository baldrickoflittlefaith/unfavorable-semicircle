"""Control for crimp_base.py: the word LIST with known bytes between the pulses, made at 10,000 a second, laid beside CRIMP's
own left channel, stored as AAC, and measured by crimp_base.py. Use: python3 crimp_control.py CRIMP_rar.mp4 OUTDIR"""
import subprocess,sys,os,numpy as np
p,o=sys.argv[1:]; raw=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",p,"-ar","44100","-f","f32le","-"],stdout=subprocess.PIPE).stdout,"<f4").reshape(-1,2)
here=os.path.dirname(os.path.abspath(__file__))
for nm,rest in (("rest11",[11]),("rest12",[12]),("rest13-10",[13,10]),("rest11-12",[11,12])):
    b=np.array([v for c in "LISTLISTLISTLISTL" for _ in range(50) for v in [ord(c)]*200+(rest*400)[:400]],"u1"); b=b[:823*600]
    d=subprocess.run(["ffmpeg","-nostdin","-v","error","-f","u8","-ar","10000","-ac","1","-i","-","-ar","44100","-f","f32le","-"],input=b.tobytes(),stdout=subprocess.PIPE).stdout; r=np.frombuffer(d,"<f4")
    n=min(len(r),len(raw)); st=np.c_[raw[:n,0],r[:n]].astype("<f4"); f="%s/%s.m4a"%(o,nm)
    subprocess.run(["ffmpeg","-y","-nostdin","-v","error"][:2]+["-v","error","-f","f32le","-ar","44100","-ac","2","-i","-","-c:a","aac","-b:a","96k",f],input=st.tobytes()); print(nm,flush=True); subprocess.run([sys.executable,here+"/crimp_base.py",f])
