# python3 -I known_summary.py > known.txt : pass marks, shortest lengths and treble limits, from the comparison sounds alone
import os,collections
H=os.path.dirname(os.path.abspath(__file__))+'/'; rd=lambda f:[l.rstrip('\n').split('\t') for l in open(H+f)]
fam=lambda a:'vorbis' if a.startswith('vorbis') and '+' not in a else 'opus' if a=='opus' else 'none' if a=='none' else 'aac'
A=[]                                                 # (codec, kbit, length, lowpass, treble, z, place)
for r in rd('codecs.tsv'): A.append((r[3],int(r[2]),30.,0,None,float(r[4]),int(r[5])))
for f in('lengths.tsv','lengths2.tsv'):
    for r in rd(f): A.append((r[3],int(r[2]),float(r[4]),0,None,float(r[6]),int(r[7])))
for f in('treble.tsv','treble2.tsv'):
    for r in rd(f): A.append((r[3],int(r[2]),30.,int(r[4]),float(r[5]),float(r[6]),int(r[7])))
mark={}
for q in('vorbis','aac','opus','none'):
    v=[a for a in A if fam(a[0])==q and a[1]==0]; b=max(v,key=lambda a:a[5]); mark[q]=round(b[5]+1,1) if b[5]>=6 else 6.
    print(f'{q}: {len(v)} sounds never MP3, highest z {b[5]} ({b[0]}, {b[2]} s, low-pass {b[3]}), {sum(a[5]>=6 for a in v)} reach 6 -> mark {mark[q]}')
print('\nShare that pass the mark, by length (no low-pass). MP3s at 128 | 192')
for c in dict.fromkeys(a[0] for a in A if a[2]!=30.):
    o=[]
    for L in(1,1.5,2,3,4,5,8,12,20,29,30):
        s=[[a[5]>=mark[fam(c)] for a in A if a[0]==c and a[1]==k and a[2]==L and not a[3]] for k in(128,192)]
        if s[0]: o.append('%gs %d/%d|%d/%d'%(L,sum(s[0]),len(s[0]),sum(s[1]),len(s[1])))
    print(c,'  '.join(o))
print('\nTreble: 128 kbit/s MP3s, 30 s, low-passed; z by level of 3.7-18.4 kHz, dB')
for c in('vorbis','vorbisq4','aac128','aac72','opus'): print(c,' '.join('%.0f:%.0f'%(t,z) for t,z in sorted((a[4],a[5]) for a in A if a[0]==c and a[1]==128 and a[3])))
