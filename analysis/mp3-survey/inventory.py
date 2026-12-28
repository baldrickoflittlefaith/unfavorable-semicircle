# List the different soundtracks: every video file we hold with sound, except the first channel's thousands of short clips and
# BRILL clips, for which one file is taken per audio fingerprint in analysis/videos.csv.   python3 -I inventory.py > inventory.tsv
import os,csv,subprocess,collections,json
from concurrent.futures import ThreadPoolExecutor
P=os.path.realpath(os.path.dirname(os.path.abspath(__file__))+'/../..')+'/'
A=P+'archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/'
def files(d): return sorted(os.path.join(r,f) for r,_,fs in os.walk(d) for f in fs if f.endswith(('.mp4','.webm','.mkv')))
todo=[]
for g,d in [('first',P+'one-offs/first-channel'),('first',A+'First Youtube'),('second',P+'one-offs/second-channel'),('second',P+'archive-org/unfavorablesemicircle_201912/youtube2'),('second',P+'brine'),
  ('sn',P+'one-offs/stabilitory-newing'),('sn',P+'stabilitory-newing-BELT'),('sn',P+'stabilitory-newing-BROTHER'),('third',A+'Third YouTube'),('ot',P+'one-offs/ot-channel'),('twitter',A+'Twitter'),('twitter',P+'one-offs/twitter')]:
    for f in files(d): todo.append((g,f,'' ,''))
C=P+'archive-org/first-channel-clips/'
seen={}
for x in csv.DictReader(open(P+'analysis/videos.csv')):
    k=x['audio_md5']; s='brill' if x['series']=='brill' else 'original'; seen.setdefault(k,[]).append((s,x['season'],x['time_utc_epoch'],os.path.basename(x['path'])))
for k,v in seen.items():
    f=next((C+s+'/'+n for s,_,_,n in v if os.path.exists(C+s+'/'+n)),None)
    if f is None: print('#missing',k,len(v),v[0]); continue
    seas=collections.Counter(a[1] or 'BRILL' for a in v); todo.append(('first-clips',f,len(v),' '.join('%s:%d'%i for i in seas.items())+' from %s'%min(a[2] for a in v)))
for f in files(C+'brill')+files(C+'original'):
    if not f.endswith('.mp4'): todo.append(('first-other',f,'',''))
def probe(t):
    g,f,n,s=t
    j=json.loads(subprocess.run(['ffprobe','-v','error','-select_streams','a:0','-show_entries','stream=codec_name,sample_rate,channels,duration,bit_rate:format=duration','-of','json',f],capture_output=True).stdout or b'{}')
    st=(j.get('streams') or [{}])[0]
    if not st: return (g,f,n,s,'none','','','','','')
    m=subprocess.run(['ffmpeg','-v','error','-i',f,'-map','0:a:0','-c','copy','-f','md5','-'],capture_output=True,text=True).stdout.strip()[4:]
    return (g,f,n,s,st.get('codec_name'),st.get('sample_rate'),st.get('channels'),j['format'].get('duration'),st.get('bit_rate',''),m)
print('group\tfile\tvideos_sharing\tseasons\tcodec\trate\tchannels\tseconds\tbitrate\taudio_md5')
with ThreadPoolExecutor(3) as ex:
    for r in ex.map(probe,todo): print(*[str(x).replace(P,'') for x in r],sep='\t',flush=True)
