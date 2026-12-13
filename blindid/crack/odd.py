import numpy as np, sys, itertools
from gen import load
def sim(x,n,R,nb_wrap,extra,keysrc):
    M=(1<<n)-1; P=n//2; even=sum(1<<(2*i) for i in range(P)); pm=sum(3<<(2*i) for i in range(P))
    key=x&even; s=x&M; res=[]
    for r in range(R):
        ring=s|((s&3)<<n)
        m=s^((ring>>1)&(ring>>2)&M)
        a=m&even; b=(m>>1)&even
        if nb_wrap=='bitn-1':   # neighbor of last pair = m[n-1]
            na=(a>>2)|(((m>>(n-1))&1)<<(2*(P-1)))
        else:                   # wrap to pair 0
            na=(a>>2)|((a&1)<<(2*(P-1)))
        k = key if keysrc=='x' else (s&even)
        flip=(a^b)&(a^k^na)
        new=m^(flip*3)
        if extra=='zero': new&=pm
        elif extra=='orig': new=(new&pm)|(x&(1<<(n-1)))
        s=new
        res.append(s)
    return res
for name in sys.argv[1:]:
    n,y=load(name); x=np.arange(1<<n,dtype=np.int64); best=[]
    for nb,ex,ks in itertools.product(['bitn-1','wrap0'],['keep','zero','orig'],['x','s']):
        for R,s in enumerate(sim(x,n,40,nb,ex,ks),1):
            for om in ('mask','raw'):
                c=s&((1<<(n-1))-1) if om=='mask' else s
                mm=int(np.unpackbits((c^y).view(np.uint8)).sum()); best.append((mm,R,nb,ex,ks,om))
    best.sort(); print(name,best[:5])
