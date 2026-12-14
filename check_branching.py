"""Branching-order checks and realizations on true first searches."""
from math import comb
from itertools import combinations
from random import Random
from check_biclique import fill
from check_multi import history
from check_links import chain

def leaves(a,h):
    return sum(comb(a,j) for j in range(min(a,h)+1))

def merge(v):
    if len(v)==1:return v[0]
    assert len(v)==2
    return max(v)+int(v[0]==v[1])

def order(keys):
    m={z:0 for z in keys}
    if not m:return -1
    while len(m)>1:
        nxt={}
        for z,h in m.items():nxt.setdefault(z//2,[]).append(h)
        m={z:merge(hs) for z,hs in nxt.items()}
    return next(iter(m.values()))

def forest(A,widths):
    # Same ordinary band at each step. Interior cells become extra roots.
    h=order(z//widths[0] for z in A)
    now={z//widths[0]:(0,1) for z in A}
    roots=[]
    for j,(b,w) in enumerate(zip(widths,widths[1:])):
        groups={}
        for z in sorted(now):groups.setdefault(z*b//w,[]).append(now[z])
        now={}
        for z,C in groups.items():
            for v,size in C[1:-1]:roots.append((j,v,size))
            keep=C if len(C)<3 else [C[0],C[-1]]
            now[z]=merge([v for v,size in keep]),sum(size for v,size in keep)
    roots.extend((len(widths)-1,v,size) for v,size in now.values())
    assert sum(size for j,v,size in roots)==len({z//widths[0] for z in A})
    assert all(v<=h and size<=leaves(j,v) for j,v,size in roots)
    return roots

def extremal(widths,h):
    W=widths[-1]
    A=[3*W+sum(C) for k in range(h+1) for C in combinations(widths[:-1],k)]
    return sorted(A)

def realize(A,W):
    spine=[k for g in A for k in (g,g+1)]+[8*W+1]
    t=None
    for a,b in reversed(list(zip([-1]+spine,spine))):
        t=fill(b-a-1),t
    x=spine[-1]
    return t,[x]+list(range(x))

def check_row(rows,o,A):
    v,c=rows[o[0]]
    assert c==len(v)==2*len(A) and v[::2]==A
    assert all(2*z<o[0]-1 for z in A)

if __name__=='__main__':
    rng=Random(247)
    for j in range(2000):
        a=rng.randrange(1,11)
        widths=[1<<k for k in sorted(rng.sample(range(17),a+1))]
        A=sorted(rng.sample(range(1<<16),rng.randrange(1,90)))
        forest(A,widths)
    for a in range(1,12):
        widths=[4**j*4 for j in range(a+1)]
        for h in range(a+1):
            A=extremal(widths,h)
            assert forest(A,widths)==[(a,h,leaves(a,h))]
    for a in range(1,6):
        widths=[2<<i for i in range(a+1)]
        for h in range(a+1):
            A=extremal(widths,h)
            assert forest(A,widths)==[(a,h,leaves(a,h))]
            t,o=realize(A,widths[-1])
            check_row(history(t,o),o,A)
    # Reduced reaches H_0(b)=2b and two iterations at every higher rank.
    for a in (1,2,3):
        widths=[2]
        for j in reversed(range(a)):widths.append(widths[-1]<<(1<<j))
        W=widths[-1]
        for j in range(a):
            assert 2*widths[j+1]<=3*W<4*W<=2*(widths[j+1]<<(1<<(a-j-1)))
        for h in range(a+1):
            A=extremal(widths,h)
            assert forest(A,widths)==[(a,h,leaves(a,h))]
    print("2000 forests, 77 sparse models, 20 realized trees and 9 band models passed")
