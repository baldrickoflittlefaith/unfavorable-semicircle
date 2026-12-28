import sys
I={l.split("\t")[0]:float(l.split("\t")[3]) for l in open("items.tsv")}
R=[l.rstrip("\n").split("\t") for l in open(sys.argv[1]).readlines()[1:]]; n=0
R=[r for r in R if not(r[1]==r[3] and abs(float(r[8])*float(r[6])-float(r[2]))<.6) and float(r[8])*float(r[6])<I[r[3]]-1.3 and float(r[8])>.05]
for lab in dict.fromkeys(r[0] for r in R):
    print("==",lab); 
    for r in sorted([r for r in R if r[0]==lab],key=lambda r:-float(r[9]))[:int(sys.argv[2])]: print("  ",r[2],"->",r[4][:22],r[5],"x"+r[6],r[7],r[8],r[9],r[10])
