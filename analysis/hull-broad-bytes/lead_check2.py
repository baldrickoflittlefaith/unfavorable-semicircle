"""lead_check2.py HULL.webm BROAD.webm : second part of the lead's check, written after lead_check.py showed that single short names are too weak for it.
The two long passages of HULL that the agent named, with rates and orders; other long help texts of the engine as rivals; the join of manifest and filler in BROAD."""
import sys; import lead_check as L; from lead_check import *
G=1.; old=L.wave
def wave(s): return np.clip(old(s) if G==1 else (old(s)-128)*G+128,0,255)
L.wave=wave
x=snd(sys.argv[1])
def H(a,b,R=1829.725): return [lay(x[int(a*48000):int(b*48000)],R,p/2) for p in (0,1)]
def test(name,s,a,b,g,k=300):
    global G; G=g; X=H(a,b); w=s.split(b" ") if b"\0" not in s else None
    o=[best(X,b" ".join(w[i] for i in rng.permutation(len(w))) if w else rng.permutation(np.frombuffer(s,"u1")).tobytes()) for _ in range(k)]
    print("%-34s %.3f | rates "%(name,best(X,s))+"  ".join("x%.3f %.3f"%(f,best(H(a,b,1829.725*f),s)) for f in (.98,.99,.995,1.005,1.01,1.02))+" | %d other orders: best %.3f"%(k,max(o)),flush=True)
pin=b"\7\0\0\0K2Node\0\7\0\0\0Target\0\7\0\0\0Target\0"
test("pin record, 0.8 to 12.1 s",pin,.8,12.1,1.)
test("pin record, 15.9 s to the end",pin,15.9,len(x)/48000,2.85)
D=b"This node is disabled and will not be called. Drag off pins to build functionality."
test("'This node is disabled', loud part",D,15.9,len(x)/48000,2.85); test("the same, first part (not named there)",D,.8,12.1,1.)
for t in (b"Event called every frame, if ticking is enabled, and the seconds since last frame.",b"Event when play begins for this actor, and after all components were initialized ok.",b"Print a string to the log, and optionally, to the screen, if set to print to it now.",b"The quick installation of this program is now complete. Press any key to go on here."):
    test("rival: "+t[:26].decode(),t,15.9,len(x)/48000,2.85,60)
G=1.; x=snd(sys.argv[2],3196,4); Y=lambda f=1:[lay(x,4419.19*f,p/2) for p in (0,1)]
for j in (b"",b"\r\n"):
    for p in (b"",b"PA",b"PAD",b"P",b"PADDING",b"PADDINGXX"):
        s=b'    </security>\r\n  </trustInfo>\r\n</assembly>'+j+p+b'PADDINGXXPADDINGPADDINGXXPADDING'; print("filler %-14r %.3f | rates 0.5%% off %.3f %.3f"%(j+p,best(Y(),s),best(Y(.995),s),best(Y(1.005),s)),flush=True)
