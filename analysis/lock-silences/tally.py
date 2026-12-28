"""Counts the controls printed by zero.py.   python3 -I -B tally.py zero.txt"""
import sys,re,collections
A=collections.Counter()
for l in open(sys.argv[1]):
    m=re.match(r"control .*left over ([\d.]+) scale",l)
    if not m: continue
    for k,z in re.findall(r"(zero|bottom|top) (-?[\d.]+)",l.split("|")[1]):
        ok=abs(float(z)-{"zero":0,"bottom":-1,"top":1}[k])<=.25
        for g in ("all",)+(("falling edges explained (left over under .01)",) if float(m[1])<.01 else ()): A[g,k,ok]+=1
for g in ("all","falling edges explained (left over under .01)"): print(g+":",", ".join(f"{k} {A[g,k,True]} of {A[g,k,True]+A[g,k,False]}" for k in ("zero","bottom","top")))
