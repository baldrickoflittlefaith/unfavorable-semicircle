"T13. Run from the project folder."
import numpy as np,subprocess,glob
def snd(f,ss=0):return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(ss),"-i",f,"-map","0:a:0","-af","pan=mono|c0=c0","-ar","44100","-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32)
for n,f,ss in(("DIAGONAL","one-offs/second-channel/*DIAGONAL*",0),("LOYAL","one-offs/ot-channel/LOYAL.webm",0),("LONE","one-offs/second-channel/LONE*",0)):
    x=snd(glob.glob(f)[0],ss);i=np.flatnonzero(abs(x)>.02);print(n,"length %.3f s; last value over 0.02 at %.3f s"%(len(x)/44100,ss+i[-1]/44100))
a=np.fromfile("viewer/composites/one-offs/redloc.rgb",np.uint8).reshape(-1,3);print("REDLOC pixels in the composite",len(a))
f=glob.glob("one-offs/second-channel/REDLOC*")[0];p=subprocess.Popen(["ffmpeg","-nostdin","-v","error","-i",f,"-map","0:v:0","-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-"],stdout=subprocess.PIPE);w,h=map(int,subprocess.run(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=width,height","-of","csv=p=0",f],stdout=subprocess.PIPE).stdout.decode().strip().split(",")[:2]);m=[]
while len(b:=p.stdout.read(w*h))==w*h:m.append(max(b))
m=np.array(m);print("REDLOC %dx%d, %d frames, with a pixel of 64 or more %.2f%%"%(w,h,len(m),100*(m>=64).mean()))
import csv,datetime as D
S={}
for r in csv.DictReader(open("analysis/videos.csv")):
    if r["season"]:S.setdefault((r["series"],r["season"]),[]).append(int(r["time_utc_epoch"]))
    if "DELOCK" in r["title"]:print("DELOCK",D.datetime.fromtimestamp(int(r["time_utc_epoch"]),D.UTC))
for k,v in S.items():
    if k[1] in("15","20","21"):print("season",k,len(v),D.datetime.fromtimestamp(min(v),D.UTC),"to",D.datetime.fromtimestamp(max(v),D.UTC))
