"""Classify initial-run pairs by the first deletion of their hanging subtree."""
from collections import Counter
from math import isqrt
from random import Random
from check_links import marks,chain,shapes
from check_multi import history

def exponent(k):
    s=1<<k
    return max(k+1,isqrt(s-1)+1,1+(s-1)//(k+1)**2)

def classify(t,o):
    rows=history(t,o)
    blocks,_=marks(t,o)
    gone={-1,len(o)}
    seen=set()
    last={}
    far={}
    counts=Counter()
    for row_id,x in enumerate(o):
        row,c=rows[x]
        left=max(i for i in gone if i<x)+1
        right=min(i for i in gone if i>x)-1
        gone.add(x)
        if not row:continue
        L,R=(left,x-1) if row[0]<x else (x+1,right)
        ends=[[],[]]
        assert len(blocks[row_id])==max(0,(len(row)-c%2)//2)
        for i in range(c%2,len(row)-1,2):
            if not i:
                counts['root']+=1
                continue
            u,g,p=row[i-1:i+2]
            lo,hi=sorted([u,p])
            y=next(y for y in o if lo<y<hi)
            assert (y,lo+1,hi) in blocks[row_id]
            k=min(g-lo,hi-g).bit_length()-1
            s=1<<k
            a=(g//s)*s
            b=a+s-1
            assert L<=lo<a<=g<=b<hi<=R
            if a<=y<=b:
                tag=(k,a,'center')
                counts['center']+=1
            else:
                side=int(y>b)
                d,margin,gap,prior=(y-b,R-b,R-g+1,R-hi+1) if side else (a-y,a-L,g-L+1,lo-L+1)
                if 2*d>margin:
                    assert gap>=2*prior
                    ends[side].append(gap)
                    continue
                h=exponent(k)
                if d>(1<<h):
                    assert min(g-lo,hi-g)<2*s<=1<<h<abs(y-g)
                    if (g,k,side) in far:assert 2*d<far[g,k,side]
                    far[g,k,side]=d
                    if (g,side) in far:assert 4*abs(y-g)<3*far[g,side]
                    far[g,side]=abs(y-g)
                    counts['asymmetric']+=1
                    continue
                rank=min(margin.bit_length()-1,h+1)
                tag=(k,a,side,rank)
                counts['near']+=1
            assert tag not in seen
            seen.add(tag)
            if (k,a) in last:
                old=last[k,a]
                assert old in gone and not L<=old<=R
            last[k,a]=y
        for ds in ends:
            ds.sort()
            assert all(2*z<=w for z,w in zip(ds,ds[1:]))
            for residue in range(3):
                E=[v.bit_length()-1 for v in ds if (v.bit_length()-1)%3==residue]
                counts['tail']+=len(E)%6
                for i in range(0,len(E)-5,6):
                    counts['long' if E[i+5]**10>1<<E[i] else 'short']+=6
    assert sum(counts.values())==sum(map(len,blocks))
    return counts

def sparse_row(E):
    # Only the right spine is stored. Off-spine intervals are implicit.
    u=0
    for e in E:
        g=1<<e
        p=2*g
        s=1<<(min(g-u,p-g).bit_length()-1)
        a=g//s*s
        y=u+1
        assert u<y<a and 2*(a-y)>a
        assert (g+1).bit_length()-1==e
        u=p
    return [E[i+5]**10>1<<E[i] for i in range(0,len(E),6)]

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    rng=Random(197)
    counts=Counter()
    num=0
    for n in range(1,10):
        for t in shapes(n):
            counts.update(classify(t,rng.sample(range(n),n)))
            num+=1
    for n in range(10,121):
        for o in [list(reversed(range(n)))]+[rng.sample(range(n),n) for _ in range(5)]:
            counts.update(classify(chain(n),o))
            num+=1
    print(num,counts)
    assert sparse_row(list(range(3,39,3)))==[True,True]
    assert sparse_row(list(range(120,138,3)))==[False]
    print('implicit spine examples passed')
