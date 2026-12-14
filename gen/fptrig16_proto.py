#!/usr/bin/env python3
"""Fixed-point model of the ex226 datapath: fp16 sine in radians, binary32 intermediate.

Same algorithm as gen/fptrig_proto.py (per-exponent 2/pi constant, one big multiply, a folded
squarer, four-term Horner chains written in the *fraction of a quadrant*), but binary16 in/out and
with the reference's double rounding reproduced: `ref/ex226.py` is `float16(float32(sin(x)))`, so
the value is rounded to 24 significant bits and then to 11.

    python3 gen/fptrig16_proto.py           # exhaustive check against ref/ex226.py
    python3 gen/fptrig16_proto.py --sweep   # width sensitivity scan

Measured widths (0/65536): gc=37..39 ROM fractional bits, K=27..29 kept y bits, Q=27..28 poly
scale, T=23 for t = |f|**2/2**(2K-T), 5 series terms, identity for p <= -6.  That is ~6 bits more
than the bf16 datapath on every field (11-bit output + the fp32 hop).
"""

import math, sys
sys.path.insert(0,'/home/swear01/iwls-contest/gen'); sys.path.insert(0,'/home/swear01/iwls-contest/ref')
from fptrig_proto import _PI, PREC, TWO_OVER_PI
from ex226 import f as ref  # noqa: E402

def cval16(p, gc, sign_bytes=False):
    """C_p = (2**(p-10) * 2/pi) mod 4 with gc fractional bits."""
    shift = p - 10 - PREC + gc
    y = TWO_OVER_PI << shift if shift >= 0 else TWO_OVER_PI >> (-shift)
    return y % (4 << gc)

def rne(v, bits):
    """round positive int v to `bits` significant bits, ties to even -> (n, shift)"""
    k = v.bit_length()
    sh = k - bits
    if sh <= 0: return v << (-sh), sh
    n = v >> sh; rest = v - (n << sh); half = 1 << (sh - 1)
    if rest > half or (rest == half and (n & 1)): n += 1
    if n == (1 << bits): n >>= 1; sh += 1
    return n, sh

def coef(v,q): return int(round(v*(1<<q)))
def sfx(q):
    h=math.pi/2
    return [coef(v,q) for v in (h,-h**3/6,h**5/120,-h**7/5040,h**9/362880)]
def cfx(q):
    h=math.pi/2
    return [coef(v,q) for v in (1.0,-h*h/2,h**4/24,-h**6/720,h**8/40320)]

def model(x, P):
    gc,K,Q,T,nterm,tiny = P["gc"],P["K"],P["Q"],P["T"],P["nterm"],P["tiny"]
    sign=x&0x8000; e=(x>>10)&0x1f; frac=x&0x3ff
    if e==0x1f: return 0x7e00
    if e==0: return sign
    p=e-15
    if p<tiny: return x
    A=sfx(Q)[:nterm]; B=cfx(Q)[:nterm]
    u=1024+frac
    Y=(u*cval16(p,gc))>>(gc-K)
    r=(Y>>(K-1))&1
    q0=((Y>>K)&1)^r
    q1=((Y>>(K+1))&1)^(((Y>>K)&1)&r)
    f=abs(Y-(((((Y>>(K-1))+1)>>1))<<K))
    def mul(a,b,sh): return (a*b+(1<<(sh-1)))>>sh
    t=mul(f,f,2*K-T)
    h=A[-1]
    for i in range(len(A)-2,-1,-1): h=A[i]+ (t*h+(1<<(T-1))>>1 if False else mul(t,h,T))
    s=mul(f,h,K)
    hh=B[-1]
    for i in range(len(B)-2,-1,-1): hh=B[i]+mul(t,hh,T)
    v = hh if q0 else s
    flip = (sign ^ (q1<<15) ^ ((r<<15) if not q0 else 0))
    if v<=0: return flip
    # fp32 then fp16 double rounding
    n24,sh24 = rne(v,24)
    n11,sh11 = rne(n24,11)
    exp = sh11+sh24-Q+25
    if exp<=0: return flip
    word = flip | ((exp<<10) + (n11-1024))
    return word

BASE=dict(gc=39,K=27,Q=27,T=23,nterm=5,tiny=-6)
def run(P):
    return [x for x in range(1<<16) if model(x,P)!=ref(x)]

if __name__=="__main__":
    if "--sweep" not in sys.argv:
        bad = run(BASE)
        print(f"ex226 fixed point: {len(bad)} mismatches out of 65536  {BASE}")
        for x in bad[:8]:
            print(f"  x=0x{x:04x} ref=0x{ref(x):04x} model=0x{model(x,BASE):04x}")
        sys.exit(1 if bad else 0)
    print("base", len(run(BASE)), BASE)
    for k in ("gc","K","Q","T","nterm","tiny"):
        vals={"gc":[32,34,36,37,38,40,42],"K":[26,27,28,29,30,31,32],
              "Q":[23,24,25,26,27,28,29],"T":[20,21,22,23,24,25,26],
              "nterm":[3,4,5],"tiny":[-4,-5,-6,-7,-8]}[k]
        out=[]
        for v in vals:
            P=dict(BASE); P[k]=v
            if P["gc"]-P["K"]<4: out.append(f"{v}:n/a"); continue
            bad=run(P)
            out.append(f"{v}:{len(bad)}")
        print(k, " ".join(out), flush=True)
