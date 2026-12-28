"""The MP4, M4A and JPG copies of the second channel's BRILL against the WebM copies: size, frames, colour, header time, sound. python3 -I check_brill2.py FOLDER"""
import sys,os,subprocess as S,json
import numpy as np
D=sys.argv[1]; P=lambda *a:S.run(a,capture_output=True)
def dec(f):
    j=json.loads(P('ffprobe','-v','error','-of','json','-show_streams','-show_format',f).stdout); v=[s for s in j['streams'] if s['codec_type']=='video']
    if not v: return j,None
    w,h=v[0]['width'],v[0]['height']; b=P('ffmpeg','-v','error','-i',f,'-an','-f','rawvideo','-pix_fmt','rgb24','-').stdout
    return j,np.frombuffer(b,np.uint8).reshape(-1,h,w,3)
def snd(f): return np.frombuffer(P('ffmpeg','-v','error','-i',f,'-ac','1','-ar','8000','-f','f32le','-').stdout,'<f4')
print('number','mp4_size','mp4_frames','webm_frames','mp4_colour','webm_colour','largest_difference','mp4_time','m4a_time','m4a_rate','sound_likeness_m4a_webm','jpg_size','jpg_colour',sep='\t')
for n in range(49999,50100):
    f=lambda e:os.path.join(D,f'{n}.{e}')
    if not os.path.exists(f('mp4')): print(n,'absent',sep='\t'); continue
    j,a=dec(f('mp4')); k,b=dec(f('webm')); med=lambda x:np.median(x.reshape(-1,3),0).astype(int)
    T=lambda j:next((s['tags'].get('creation_time','-') for s in [j['format']]+j['streams'] if 'creation_time' in s.get('tags',{})),'-')
    m=['-','-']; c='-'
    if os.path.exists(f('m4a')):
        q,_=dec(f('m4a')); m=[T(q),q['streams'][0]['sample_rate']]; x,y=snd(f('m4a')),snd(f('webm')); L=min(len(x),len(y)); 
        F=np.fft.rfft(x[:L],2*L)*np.conj(np.fft.rfft(y[:L],2*L)); c='%.3f'%(np.fft.irfft(F).max()/np.sqrt((x**2).sum()*(y**2).sum()+1e-12))
    g=['-','-']
    if os.path.exists(f('jpg')): _,z=dec(f('jpg')); g=['%dx%d'%(z.shape[2],z.shape[1]),med(z).tolist()]
    A,B=med(a),med(b); print(n,'%dx%d'%(a.shape[2],a.shape[1]),len(a),len(b),A.tolist(),B.tolist(),abs(A-B).max(),T(j),*m,c,*g,sep='\t',flush=True)
