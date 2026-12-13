import numpy as np, sys
import os
T=os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../data/truth')
def load(name):
    L=open(f'{T}/{name}.truth').read().split(); n=len(L[0]).bit_length()-1
    N=1<<n; y=np.zeros(N,np.int64)
    for j,l in enumerate(L):
        b=np.frombuffer(l.encode(),np.uint8)[::-1]-48
        y|=b.astype(np.int64)<<j
    return n,y
def sim(x,w,R,keymode=0):
    # ring of width w (even), state = low w bits; extra bits (if any) handled outside
    M=(1<<w)-1; even=int('01'*(w//2),2)
    key=x&even; s=x&M; outs=[]
    for r in range(R):
        ring=s|((s&3)<<w)
        m=s^((ring>>1)&(ring>>2)&M)
        a=m&even; b=(m>>1)&even
        na=(a>>2)|((a&1)<<(w-2))
        flip=(a^b)&(a^key^na)
        s=m^(flip*3)
        outs.append(s.copy())
    return outs
for name in sys.argv[1:]:
    n,y=load(name); x=np.arange(1<<n,dtype=np.int64)
    best=[]
    for w in sorted({n - (n%2), n}):
        if w%2: continue
        outs=sim(x,w,64)
        for R,s in enumerate(outs,1):
            full=s|(x&~((1<<w)-1)) if w<n else s
            for lab,cand in (('keep-extra',full),('zero-extra',s)):
                mm=int(np.unpackbits((cand^y).view(np.uint8)).sum())
                best.append((mm,w,R,lab))
    best.sort(); print(name,n,best[:4])
