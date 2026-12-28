import csv,numpy as np,collections
H='WORK_FOLDER/hunt/'
P='PROJECT_FOLDER/transcripts/'
AL='ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
R=list(csv.DictReader(open(H+'videos.csv',encoding='utf-8')))
U=[r for r in R if r['series']=='unnamed']; B=[r for r in R if r['series']=='brill']
def code(c): return AL.index(c) if len(c)==1 else (36 if c in('ABC',AL) else -1)
uc=np.array([code(r['char']) for r in U]);un=np.array([int(r['number']) for r in U]);ut=np.array([int(r['time_utc_epoch']) for r in U]);us=np.array([int(r['season']) for r in U]);rgb=np.array([[int(r[k] or -1) for k in 'rgb'] for r in U])
bn=np.array([int(r['number']) for r in B]);bc=np.full(bn.max()+1,-1);bc[bn]=[code(r['char']) for r in B]
# first 270 of season 7 are 0/1 only: treated as no-letter in dictionary runs
