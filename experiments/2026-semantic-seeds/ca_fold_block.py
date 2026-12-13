# K-round local block of the ring CA for an interior pair (pair 0), generic position (n large).
import sys
K=int(sys.argv[1])
ncell=4*K+1            # s[0..4K]
xs=[2*i for i in range(2*K-1)] if K>1 else [0]   # x0 bits used
# x0 needed: round r (1-based from the end) pairs 0..(K-r) -> x0[0..2(K-1)] step 2
xs=[2*i for i in range(2*K-1)]
nin=ncell+len(xs)
def step(s,x0,npairs):
    m=[s[j]^(s[j+1]&s[j+2]) for j in range(len(s)-2)]
    t=[]
    for i in range(npairs):
        a,b=m[2*i],m[2*i+1]
        if a==b: t+= [a,b]
        else:
            h=x0[2*i]^m[2*i+2]; t+=[h,h^1]
    return t
lines=[[],[]]
for v in range(1<<nin):
    bits=[(v>>k)&1 for k in range(nin)]
    s=bits[:ncell]; x0=[0]*(4*K+2)
    for k,p in enumerate(xs): x0[p]=bits[ncell+k]
    for r in range(K):
        npairs=1+2*(K-1-r)
        s=step(s,x0,npairs)
    lines[0].append(s[0]); lines[1].append(s[1])
with open(f'blk{K}.truth','w') as f:
    for L in lines: f.write(''.join(str(b) for b in reversed(L))+'\n')
print(K,'inputs',nin)
