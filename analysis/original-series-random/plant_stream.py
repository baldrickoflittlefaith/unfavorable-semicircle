"""Planted series from glibc's rand() without srand (seed 1), written apart from stream_test.c.  Usage: plant_stream.py OFFSET LOSS DRAWS SEASON"""
import sys, random
off,loss,k,season=int(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
r=[1]
for i in range(1,31): r.append(16807*r[-1]%2147483647)
for i in range(31,34): r.append(r[i-31])
def gen():
    while True:
        x=(r[-31]+r[-3])&0xFFFFFFFF; r.append(x); del r[0]; yield x>>1
g=gen()
for _ in range(310+off): next(g)
random.seed(off); R=[l.split() for l in open('real.txt')]
for row in R:
    if row[0]!=season: continue
    while True:
        d=[next(g)%37 for _ in range(k)]
        if random.random()>=loss: break
    row[1]=str(d[0])
sys.stdout.writelines(' '.join(x)+'\n' for x in R)
