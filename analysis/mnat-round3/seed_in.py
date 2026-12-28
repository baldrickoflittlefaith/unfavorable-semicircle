import sys; sys.path.insert(0,"analysis/mnat-round3"); from net import *
A,B,_=coefs(400); al={"0":"0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ","A":"ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"}[sys.argv[1]]; N=sys.argv[2] if len(sys.argv)>2 else "".join(open("transcripts/nil.txt",encoding="utf-8").read().split())[:40]
print(len(al),len(N)); print(*[al.find(c) for c in N]); [print(a,b) for a,b in zip(A,B)]
