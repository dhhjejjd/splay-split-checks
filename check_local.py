"""Check padded splits with explicit labeled rotations, no external packages."""
from collections import deque
from math import comb

def pad(lo, hi):
    if lo==hi:
        return None
    mid=(lo+hi)//2
    return mid,pad(lo,mid),pad(mid+1,hi)

def trees(s,r):
    stride=2**r
    keys=[i*stride-1 for i in range(1,s+1)]
    gaps=[pad(i*stride,(i+1)*stride-1) for i in range(s+1)]
    return keys,gaps

def chain(keys,gaps,right):
    v=gaps[len(keys) if right else 0]
    for i in (reversed(range(len(keys))) if right else range(len(keys))):
        v=(keys[i],gaps[i],v) if right else (keys[i],v,gaps[i+1])
    return v

def shape(t,r):
    if t is None:return None
    if not r:return 1
    return (shape(t[1],r-1),shape(t[2],r-1))

def record(forest,r):
    def items(t):
        if t:
            yield from items(t[1])
            yield (t[0],shape(t,r))
            yield from items(t[2])
    return tuple(tuple(items(t)) for t in forest if t)

def rotate(t):
    k,l,(j,m,h)=t
    return j,(k,l,m),h

def split(t,x):
    path=deque()
    while t[0]!=x:
        assert t[0]<x
        path.append(t[:2])
        t=t[2]
    count=0
    while len(path)>=2:
        p=(*path.pop(),t)
        g=(*path.pop(),p)
        t=rotate(rotate(g))
        count+=2
    if path:
        t=rotate((*path.pop(),t))
        count+=1
    assert t[0]==x
    return t[1:],count

def potential(view):
    return sum(comb(len(component),2) for component in view)

def check(s,r):
    keys,gaps=trees(s,r)
    total=0
    last=None
    for t in range(s,0,-1):
        cheap=chain(keys[:t],gaps,False)
        dear=chain(keys[:t],gaps,True)
        rest=gaps[t+1:]
        before=record([cheap]+rest,r)
        assert before==record([dear]+rest,r)
        assert last is None or last==before
        assert cheap[0]==keys[t-1]
        children,cost=split(dear,cheap[0])
        after=record(list(children)+rest,r)
        assert after==record(list(cheap[1:])+rest,r)
        assert potential(before)-potential(after)>=cost==t-1
        total+=cost
        last=after
    assert total==comb(s,2) and last==record(gaps,r)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    for r in range(7):
        for s in (1,2,3,4,7,12,25,50):
            check(s,r)
    print('PASS: 48 families, 728 split comparisons')
