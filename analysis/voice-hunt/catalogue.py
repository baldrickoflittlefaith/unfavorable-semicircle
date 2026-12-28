"""catalogue.py OUT.tsv PATH...: every media file below PATH: md5 of the undecoded audio stream, codec, rate, channels, duration, path."""
import subprocess,sys,json,os
from concurrent.futures import ThreadPoolExecutor
fs=[]
for r in sys.argv[2:]:
    if os.path.isfile(r): fs.append(r)
    for d,_,n in os.walk(r): fs+=[os.path.join(d,x) for x in n if x.rsplit(".",1)[-1] in("webm","mp4","mkv","m4a","wav","flac","opus","ogg","mp3")]
def one(f):
    p=json.loads(subprocess.run(["ffprobe","-v","error","-select_streams","a:0","-show_entries","stream=codec_name,sample_rate,channels:format=duration","-of","json",f],capture_output=True,text=True).stdout or "{}")
    s=(p.get("streams") or [None])[0]
    if not s: return f"none\t-\t0\t0\t{p.get('format',{}).get('duration',0)}\t{f}\n"
    m=subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f,"-map","0:a:0","-c","copy","-f","md5","-"],capture_output=True,text=True).stdout.strip()[4:]
    return f"{m}\t{s['codec_name']}\t{s['sample_rate']}\t{s['channels']}\t{p['format'].get('duration',0)}\t{f}\n"
with ThreadPoolExecutor(2) as ex, open(sys.argv[1],"w") as o:
    for r in ex.map(one,sorted(fs)): o.write(r); o.flush()
