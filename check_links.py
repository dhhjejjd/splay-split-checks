"""Read hanging intervals directly from the output spines."""
from check_gap import history, chain, shapes, size, split
from random import Random
from itertools import combinations

def marks(t,order):
    when={x:i for i,x in enumerate(order)}
    rows=[[] for _ in order]
    parent={}
    def visit(v,a,up):
        if not v:return
        x=min(range(a,a+size(v)),key=when.get)
        parent[x]=up
        depth=run=0
        u=v
        base=a
        while True:
            z=base+size(u[0])
            if z==x:break
            d=int(x>z)
            if depth==0:first=d
            if d==first and run==depth:run+=1
            if d:base=z+1
            depth+=1
            u=u[d]
        _,l,r=split(v,x-a)
        pairs=(run-depth%2)//2
        if pairs:
            base,u=(a,l) if first else (x+1,r)
            for j in range(pairs+depth%2):
                z=base+size(u[0])
                if j>=depth%2:
                    lo,hi=(base,z) if first else (z+1,base+size(u))
                    y=min(range(lo,hi),key=when.get)
                    rows[when[x]].append((y,lo,hi))
                if first:base=z+1
                u=u[first]
            rows[when[x]].sort()
        visit(l,a,x)
        visit(r,x+1,x)
    visit(t,0,None)
    return rows,parent

def check(t,order):
    data,parent=marks(t,order)
    rows=[[y for y,a,b in row] for row in data]
    assert rows==history(t,order)
    later=set()
    future={}
    charged=set()
    total=repeat=0
    n=len(order)
    for i in reversed(range(n)):
        row=data[i]
        total+=len(row)
        adjacent=list(zip(rows[i],rows[i][1:]))
        repeated=[pair in later for pair in adjacent]
        assert not any(a and b for a,b in zip(repeated,repeated[1:]))
        repeat+=sum(repeated)
        later.update(combinations(rows[i],2))
        for j,(y,a,b) in enumerate(row):
            if j:assert row[j-1][2]+1==a
            if y in future:
                left,right=future[y]
                assert left<=a and b<=right and (left<a or right>b)
                if 0<j<len(row)-1:
                    p=a-1 if left<a else b
                    assert (y,p) not in charged
                    v=p
                    while v!=y:
                        v=parent[v]
                        assert v is not None
                    charged.add((y,p))
            future[y]=(a,b)
    distinct=len({edge for row in rows for edge in zip(row,row[1:])})
    assert total<=2*distinct+2*n and total<=3*n+len(charged)
    return repeat,len(charged)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    rng=Random(235)
    num=repeats=charges=0
    for n in range(1,10):
        for t in shapes(n):
            for o in (list(range(n)),list(reversed(range(n))),rng.sample(range(n),n)):
                r,c=check(t,o)
                num+=1
                repeats+=r
                charges+=c
    for n in range(10,101):
        for j in range(10):
            r,c=check(chain(n),rng.sample(range(n),n))
            num+=1
            repeats+=r
            charges+=c
    print(num,repeats,charges)
