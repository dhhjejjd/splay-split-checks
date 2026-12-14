"""Test the lifetime lemma on all adjacencies, including incomparable ones."""
from check_links import marks
from check_gap import chain, shapes
from random import Random

def audit(t,order):
    rows,_=marks(t,order)
    time={x:i for i,x in enumerate(order)}
    first={}
    active=set()
    forks=0
    for i,row in enumerate(rows):
        active={e for e in active if order[i] not in e}
        for (a,l,p),(b,q,r) in zip(row,row[1:]):
            assert p+1==q
            e=a,b
            if e in first:continue
            for x,y in active:
                if x==a:assert b>y
                if y==b:assert a<x
            first[e]=i
            active.add(e)
        left=set()
        right=set()
        for a,b in sorted(active,key=first.get,reverse=True):
            assert a not in left or b not in right
            left.add(a)
            right.add(b)
    for (a,b),s in first.items():
        A=[(i,c) for (x,c),i in first.items() if x==a and i>s]
        B=[(i,d) for (d,y),i in first.items() if y==b and i>s]
        if not A or not B:continue
        i,c=min(A)
        j,d=min(B)
        assert i!=j
        if i<j:
            assert c>b and i<min(time[a],time[c])<=j
        else:
            assert d<a and j<min(time[d],time[b])<=i
        forks+=1
    return len(first),forks

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    o=[30,29,28,27,26,24,35,34,22,25,17,4,10,3,16,21,8,19,
       23,12,18,32,15,1,9,20,11,7,6,5,13,33,31,2,14,0]
    data,_=marks(chain(36),o)
    pairs=[]
    for row in data:
        r=[x for x,l,h in row]
        pairs.append(set(zip(r,r[1:])))
    assert (22,24) in pairs[0] and (22,26) in pairs[1]
    assert (17,24) in pairs[4] and o[4]==26
    assert audit(chain(36),o)[1]>0
    rng=Random(137)
    count=edges=forks=0
    for n in range(1,11):
        for t in shapes(n):
            e,f=audit(t,rng.sample(range(n),n))
            count+=1
            edges+=e
            forks+=f
    for n in range(10,131):
        for _ in range(20):
            e,f=audit(chain(n),rng.sample(range(n),n))
            count+=1
            edges+=e
            forks+=f
    print(count,edges,forks)
