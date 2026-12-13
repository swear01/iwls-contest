import csv,glob,sys
sys.path.insert(0,'scripts')
from frozen_score import frozen_fronts
from collections import defaultdict
F=frozen_fronts('data/official/virtual_best_solver.tar.gz')
def load(paths):
    p=defaultdict(list)
    for f in paths:
        for r in csv.DictReader(open(f),delimiter='\t'): p[r['bench']].append((int(r['depth']),int(r['ands'])))
    return p
g=lambda a:glob.glob(f'run/gpu-*/{a}/points.tsv')
abc=load(['run/abc/points.tsv']+g('abc'))
sem=load(['seeds/points.tsv']+g('sem')+g('semabc'))
CATS=[("bf16",200,219),("fp16",220,239),("E4M3",240,244),("E5M2",245,249),("dotFMA",250,254),("umul",255,259),("smul",260,264),("udiv",265,269),("square",270,274),("isqrt",275,279),("prefix",280,284),("bfly",285,289),("rotchi",290,294),("CA",295,299)]
def best(p,L):
    v=[a for d,a in p if d<=L]; return min(v) if v else None
print("cat  | sem: miss% area-mean-ratio(VBS/sem, capped1) | abc: miss% ratio | sem<abc at same L (both exist) / total both")
for c,lo,hi in CATS:
    st={'s':[0,[]],'a':[0,[]]}; win=both=0; n=0
    for i in range(lo,hi+1):
        b=f"ex{i}"
        for L,V,*_ in F[b]:
            n+=1
            for k,p in (('s',sem[b]),('a',abc[b])):
                x=best(p,L)
                if x is None: st[k][0]+=1
                else: st[k][1].append(min(1,V/x))
            s,a=best(sem[b],L),best(abc[b],L)
            if s and a:
                both+=1; win+= s<a
    f=lambda k:f"{100*st[k][0]/n:5.1f}% {sum(st[k][1])/max(1,len(st[k][1])):.2f}"
    print(f"{c:7s}| {f('s')} | {f('a')} | {win}/{both}  (pairs {n})")
