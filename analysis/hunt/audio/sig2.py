src=open('sig.py').read().split("if __name__=='__main__'")
exec(src[0]);body=src[1]
def ncc(x,t):  # absolute match: 1 - SSE/var(t), gain and offset fixed by the encoding
    n=len(t);V=((t-t.mean())**2).sum()
    if V<1e-4 or len(x)<n:return None
    N=1<<int(np.ceil(np.log2(len(x)+n)))
    c=np.fft.irfft(np.fft.rfft(x,N)*np.conj(np.fft.rfft(t,N)),N)[:len(x)-n+1]
    c2=np.concatenate([[0],np.cumsum(x.astype('f8')**2)])
    sse=(c2[n:]-c2[:-n])+(t*t).sum()-2*c
    return 1-sse/V
SIG=[s for s in SIG if s[:3] not in(b'\x10\x11\x12',)]
exec("if 1"+body.replace("z=np.arctanh(min(r[i],.9999))*np.sqrt(len(b)-3)","z=r[i]*np.sqrt(len(b))").replace("z=np.arctanh(min(r[i],.9999))*np.sqrt(len(q)-3)","z=r[i]*np.sqrt(len(q))"))
