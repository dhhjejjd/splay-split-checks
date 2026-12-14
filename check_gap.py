"""Direct next-visit lists for the two-target contraction."""
from check_sizes import shapes, size, split
from check_returns import events
from random import Random
from itertools import combinations

def history(tree,order):
    live=[(0,tree)]
    rows=[]
    pending={}
    for x in order:
        base,t=next((a,v) for a,v in live if a<=x<a+size(v))
        live.remove((base,t))
        a=base
        v=t
        while True:
            key=a+size(v[0])
            if key in pending:
                rows[pending.pop(key)].append(x)
            if key==x:break
            if key<x:a=key+1
            v=v[key<x]
        E,_,l,r=events(t,x-base,0)
        for g in E:
            assert base+g not in pending
            pending[base+g]=len(rows)
        rows.append([])
        if l:live.append((base,l))
        if r:live.append((x+1,r))
    assert not pending
    return [sorted(row) for row in rows]

def check(rows):
    prev={}
    repeated=positive=0
    for row in rows:
        assert len(set(row))==len(row)
        for i,j in combinations(range(len(row)),2):
            y,z=row[i],row[j]
            middle=j-i-1
            assert 2*middle+2<=z-y
            if (y,z) in prev:
                repeated+=1
                positive+=int(middle>0)
                assert 2*middle<=prev[y,z],(y,z,middle,prev[y,z],rows)
            prev[y,z]=middle
    return repeated,positive

def chain(n):
    v=None
    for _ in range(n):v=(None,v)
    return v

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    rng=Random(619)
    a=b=count=0
    for n in range(1,10):
        for t in shapes(n):
            for order in [list(range(n)),list(reversed(range(n))),rng.sample(range(n),n)]:
                u,v=check(history(t,order))
                a+=u
                b+=v
                count+=1
    for n in range(10,101):
        for order in [list(reversed(range(n)))]+[rng.sample(range(n),n) for _ in range(10)]:
            u,v=check(history(chain(n),order))
            a+=u
            b+=v
            count+=1
    print(count,'histories,',a,'repeat pairs,',b,'with interior target')
    for k in range(3,9):
        n=2**(k+1)+1
        rows=history(chain(n),list(reversed(range(n))))
        assert len(set.intersection(*(set(r) for r in rows[:k-2])))>=3
        check(rows)
    print('common targets through 513 keys passed')
