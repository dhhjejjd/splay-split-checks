"""Deletion-path packing for the two key directions separately."""
from check_links import marks
from check_gap import chain,shapes
from random import Random

def audit(t,order):
    rows,parent=marks(t,order)
    up={}
    for x in order:
        p=parent[x]
        up[x]=[] if p is None else [p]+up[p]
    lists={}
    for x,row in zip(order,rows):
        for (l,_,_),(r,_,_) in zip(row,row[1:]):
            if l in up[r]:a,b,side=l,r,1
            elif r in up[l]:a,b,side=r,l,-1
            else:continue
            lists.setdefault((a,side),{}).setdefault(b,x)
    used=set()
    triangles=0
    peak=0
    for (a,side),events in lists.items():
        seq=list(events)
        m=len(seq)
        peak=max(peak,m)
        triangles+=m*(m-1)//2
        assert seq==sorted(seq,reverse=side<0)
        for i,b in enumerate(seq[:-1]):
            start=events[seq[i+1]]
            path=up[a][:up[a].index(start)+1]
            assert len(path)>=m-i-1
            for x in path:
                assert x in up[b] and (side,b,x) not in used
                used.add((side,b,x))
    assert triangles<=len(used)<=2*sum(map(len,up.values()))
    return triangles,len(used),peak

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    rng=Random(401)
    count=total=paths=degree=0
    def test(t,o):
        global count,total,paths,degree
        a,b,c=audit(t,o)
        count+=1
        total+=a
        paths+=b
        degree=max(degree,c)
    for n in range(1,11):
        for t in shapes(n):test(t,rng.sample(range(n),n))
    for n in range(10,131):
        for _ in range(20):test(chain(n),rng.sample(range(n),n))
    for k in range(4,10):
        n=2**k-1
        test(chain(n),list(reversed(range(n))))
    print(count,total,paths,degree)
