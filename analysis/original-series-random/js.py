# reference generators and planted title series (k draws per video, title at draw 0, share lost)
import sys,random
def mwc(s0,s1,var):
    while True:
        s0=(18030*(s0&0xFFFF)+(s0>>16))&0xFFFFFFFF; s1=(36969*(s1&0xFFFF)+(s1>>16))&0xFFFFFFFF
        x=((s0<<16)+(s1&0xFFFF))&0xFFFFFFFF if var=='A' else ((s0<<14)+(s1&0x3FFFF))&0xFFFFFFFF
        yield x/2**32
def minstd(s,a):
    while True:
        s=s*a%2147483647; yield s/2147483647
if __name__=="__main__":
    kind,k,loss=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); random.seed(4)
    g={'A':lambda:mwc(123456789,362436069,'A'),'B':lambda:mwc(987654321,521288629,'B'),'m1':lambda:minstd(48271,16807),'m2':lambda:minstd(9999,48271)}[kind]()
    R=[l.split() for l in open('real.txt')]
    for r in R:
        if r[0]=='5':
            while True:
                d=[next(g) for _ in range(k)]
                if random.random()>=loss:break
            r[2]=str(int(d[0]*1000000))
    sys.stdout.writelines(' '.join(r)+'\n' for r in R)
