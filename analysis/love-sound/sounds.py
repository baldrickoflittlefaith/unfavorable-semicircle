# Make the comparison sounds. A comparison of processes, NOT imitations of a UFSC video.
# usage: python3 -I sounds.py WORK      needs numpy, ffmpeg, lame, fluidsynth
# Free sources: three public-domain tunes arranged here and played by fluidsynth with Gervill's sound bank;
# FFW's cleaned 9 s of the 1922 record "Homesick" (community file); a recorded speech by F. D. Roosevelt.
import sys,os,struct,subprocess,numpy as np
W=sys.argv[1]; os.makedirs(W,exist_ok=True); HERE=os.path.dirname(os.path.abspath(__file__)); P=HERE+'/../..'
SF=os.path.expanduser('~/soundbanks/soundbank-emg.sf2'); FDR=os.path.expanduser('~/speech-samples/fdr.wav')
SR=44100
def run(c,inp=None): return subprocess.run(c,input=inp,capture_output=True,check=True).stdout
def vl(n):
    b=[n&127]; n>>=7
    while n: b.append(n&127|128); n>>=7
    return bytes(b[::-1])
def midi(path,bpm,notes,progs):          # notes: (start beat, length, channel, key, loudness)
    ev=[(0,0,bytes([0xC0|c,p])) for c,p in progs.items()]
    for s,l,c,k,v in notes: ev+=[(int(s*480),2,bytes([0x90|c,k,v])),(int((s+l)*480)-5,1,bytes([0x80|c,k,0]))]
    ev.sort(key=lambda e:e[:2]); t=0; d=b'\0\xff\x51\x03'+struct.pack('>I',int(6e7/bpm))[1:]
    for a,_,b in ev: d+=vl(a-t)+b; t=a
    d+=b'\0\xff\x2f\0'; open(path,'wb').write(b'MThd'+struct.pack('>IHHH',6,0,1,480)+b'MTrk'+struct.pack('>I',len(d))+d)
N=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
def key(s): return 12*(int(s[-1])+1)+N[s[0]]+s.count('#')
def tune(text,ch,vel=100,shift=0):
    t=0; o=[]
    for w in text.split():
        n,l=w.split(':'); l=float(l)
        if n!='-': o.append((t,l,ch,key(n)+shift,vel))
        t+=l
    return o,t
def chords(text,per,ch,style):
    o=[]
    for i,c in enumerate(text.split()):
        r=36+N[c[0]]+(1 if '#' in c else 0); t=[0,3 if c.endswith('m') else 4,7]
        for b in range(per):
            o.append((i*per+b,.9,2,r+(7 if b%2 else 0),100))
            for x in t: o.append((i*per+b+(.5 if style else 0),.45 if style else .95,ch,r+24+x,70))
    return o
def drums(beats): 
    o=[]
    for b in range(int(beats)): o+=[(b,.2,9,36 if b%2==0 else 38,115),(b,.1,9,42,70),(b+.5,.1,9,42,60)]
    return o
saints='-:1 C4:1 E4:1 F4:1 G4:4 -:1 C4:1 E4:1 F4:1 G4:4 -:1 C4:1 E4:1 F4:1 G4:2 E4:2 C4:2 E4:2 D4:4 -:1 E4:1 E4:1 D4:1 C4:3 C4:1 E4:2 G4:2 G4:1 F4:3 -:1 E4:1 F4:1 G4:1 G4:2 E4:2 C4:2 D4:2 C4:4'
joy='E4:1 E4:1 F4:1 G4:1 G4:1 F4:1 E4:1 D4:1 C4:1 C4:1 D4:1 E4:1 E4:1.5 D4:.5 D4:2 E4:1 E4:1 F4:1 G4:1 G4:1 F4:1 E4:1 D4:1 C4:1 C4:1 D4:1 E4:1 D4:1.5 C4:.5 C4:2'
green='A4:1 C5:2 D5:1 E5:1.5 F5:.5 E5:1 D5:2 B4:1 G4:1.5 A4:.5 B4:1 C5:2 A4:1 A4:1.5 G#4:.5 A4:1 B4:2 G#4:1 E4:2 A4:1 C5:2 D5:1 E5:1.5 F5:.5 E5:1 D5:2 B4:1 G4:1.5 A4:.5 B4:1 C5:1.5 B4:.5 A4:1 G#4:1.5 F#4:.5 G#4:1 A4:5'
def make(name,bpm,text,ch,per,progs,dr,style,reps):
    m,L=tune(text,0); L=int(np.ceil(L)); notes=[]
    c=chords(ch,per,1,style)+(drums(L) if dr else [])
    for r in range(reps): notes+=[(s+r*L,)+tuple(x) for s,*x in m+c]
    midi(f'{W}/{name}.mid',bpm,notes,progs)
    run(['fluidsynth','-ni','-q','-g','0.6','-r',str(SR),'-F',f'{W}/{name}.wav',SF,f'{W}/{name}.mid'])
make('saints',168,saints,'C C C C C C C G C C7 F F C G C C'.replace('C7','C'),4,{0:56,1:0,2:33},1,1,3)
make('joy',104,joy,'C G C G C G C G',4,{0:48,1:19,2:43},0,0,3)
make('greensleeves',110,green,'Am C G E Am C E Am'.replace('Am','Am'),6,{0:73,1:24,2:32},0,0,3)
src={'saints':f'{W}/saints.wav','joy':f'{W}/joy.wav','greensleeves':f'{W}/greensleeves.wav','homesick':P+'/sources/community-wiki/docs/REDLOC_homesick.mp4','speech':FDR}
def dec(f,*a): return np.frombuffer(run(['ffmpeg','-v','error',*a,'-i',f,'-vn','-ac','1','-ar',str(SR),'-f','f32le','-']),'f4').copy()
def vorbis(x,out):
    run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libvorbis','-b:a','104k',out],x.astype('f4').tobytes()); return dec(out)
def mp3(x,out,rate):
    i=(np.clip(x,-1,1)*32767).astype('<i2').tobytes()
    run(['lame','--quiet','-r','-s','44.1','-m','m','--bitwidth','16','-b',str(rate),'-',out],i); return dec(out)
for n,f in src.items():
    x=dec(f,*(['-ss','60','-t','45'] if n=='speech' else [])); x=x[:45*SR]; x=x-x.mean(); x*=.9/np.abs(x).max()
    for g in (0,20,40,60,80):
        y=np.clip(x*10**(g/20),-1,1)*.5       # half level, so that nothing later clips again
        y.tofile(f'{W}/{n}_{g}_clip.f32'); vorbis(y,f'{W}/t.ogg').tofile(f'{W}/{n}_{g}_vorbis.f32')
        for r in (128,):
            z=mp3(y,f'{W}/t.mp3',r); z.tofile(f'{W}/{n}_{g}_mp3.f32'); vorbis(z,f'{W}/t.ogg').tofile(f'{W}/{n}_{g}_mp3vorbis.f32')
    print(n,len(x)/SR,'s')
