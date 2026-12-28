# The MP3 grid test on LOVE in thirds, and on the first 12 minutes at most of every single video of the second channel.
# usage: python3 -I others.py > others.tsv
import os,sys,glob,subprocess; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,measure as m
P=os.path.dirname(os.path.abspath(__file__))+'/../../one-offs/second-channel/'
print('sound\tseconds\tflat_share\tjump_spread\tmp3_z\tmp3_place\tfall_Hz')
for f in sorted(glob.glob(P+'*.webm')):
    b=subprocess.run(['ffmpeg','-v','error','-t','720','-i',f,'-map','0:a:0','-ac','1','-ar','44100','-f','f32le','-'],capture_output=True).stdout
    x=np.frombuffer(b,'f4'); n=os.path.basename(f)
    if len(x)<60000: continue
    try: z,k,_=m.grid(x)
    except Exception as e: print(n,'failed',e); continue
    o=m.flat(x[:120*44100]) or dict(A=0,B=9); print(n,'%.0f\t%.2f\t%.2f\t%.1f\t%d\t%.0f'%(len(x)/44100,o['A'],o['B'],z,k,m.band(x[:120*44100])[1][1]),sep='\t',flush=True)
    if n.startswith('LOVE'):
        for i in range(3): z,k,_=m.grid(x,1000,i*1600*1000+4000); print('  LOVE part %d'%(i+1),'23','','','%.1f'%z,k,'',sep='\t',flush=True)
