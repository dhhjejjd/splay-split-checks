"""Check rounded bands and reuse of far guards on actual split histories."""
from bisect import bisect_right
from collections import Counter,defaultdict
from random import Random
from check_bands import chain,history,mirror

def audit(rows,o,B,rank,step,fan):
    n=len(o)
    bounds={}
    stats=Counter()
    gone={-1,n}
    families=defaultdict(list)
    def reach(b,d):
        if not d:return step*b
        for _ in range(fan):
            b=reach(b,d-1)
            if b>=n:break
        return b
    U=min(n,2*reach(B,rank))
    low=set()
    dense=set()
    for x in o:
        v,c=rows[x]
        L=max(i for i in gone if i<x)+1
        R=min(i for i in gone if i>x)-1
        gone.add(x)
        if not v:continue
        if v[0]<x:R=x-1
        else:L=x+1
        P=set(v[1-c%2::2])
        H=set(v[c%2:len(v)-1:2])
        for side in (0,1):
            f=lambda z:n-1-z if side else z
            l,r=(f(R),f(L)) if side else (L,R)
            V=set(map(f,v))
            G=set(map(f,H))
            bounds[x,side]=l,r,V,set(map(f,P)),G
            A=sorted(f(z) for z in H if int(z-L>R-z)==side)
            for i,g in enumerate(A):
                d=g-l
                if d==0:continue
                w=B if d>=B else 1<<(d.bit_length()-1)
                if 0<i<len(A)-1 and A[i-1]//w==g//w==A[i+1]//w:
                    tag=(w,f(g))
                    assert tag not in dense
                    dense.add(tag)
                if d<B:low.add((x,side,w,g//w))
            A=[g for g in A if B<=g-l<U]
            if A:
                cap=U if x%5 else A[-1]-l+1
                families[cap,2*(r-l)>=4*cap-B].append((x,side,A))
    assert len(low)<=4*n*B.bit_length()
    def contract(groups,kind):
        seen=set()
        for line in groups.values():
            old=None
            for x,s,a,b,u,v in line:
                L,R,V,P,H=bounds[x,s]
                assert L<=u<a<=b<v<=R and {u,v}<=H
                Q={z for z in V if a<=z<=b}
                assert Q&H
                if old:
                    y,w,cap,m=old
                    assert L<=y and w<=R and Q<=cap and 2*len(Q)<=m+1
                    stats[kind+' repeat']+=1
                else:
                    for z in Q:
                        key=(x,n-1-z if s else z)
                        assert key not in seen
                        seen.add(key)
                    assert len(line)<=1+(len(Q)-1).bit_length()
                old=u,v,Q&P,len(Q)
                stats[kind]+=1
        return sum(map(len,groups.values()))
    def rec(F,b,d,U,slack):
        assert b<U<=2*reach(b,d)
        G=defaultdict(list)
        count=0
        for x,s,A in F:
            L,R,*_=bounds[x,s]
            assert b<=A[0]-L<=A[-1]-L<U
            assert not slack or 2*(R-L)>=4*U-b
            count+=len({z//b for z in A})
            if d==0:
                hits={z//b:z for z in A}
                ids=list(hits)
                for i,j,k in zip(ids,ids[1:],ids[2:]):
                    G[s,i,j,k].append((x,s,j*b,(j+1)*b-1,hits[i],hits[k]))
        if d==0:
            assert count<=2*len(F)+contract(G,'base')
            return count
        W=[b]
        while 2*W[-1]<U:
            h=reach(W[-1],d-1)
            if 2*h>=U:break
            W.append(h)
        assert len(W)<=fan
        ends=[2*h for h in W[1:]]+[U]
        t=max(1,b//8)
        D=defaultdict(list)
        length=3 if slack else 4
        for x,s,A in F:
            L,R,*_=bounds[x,s]
            anchor=L//t*t
            if L!=anchor:stats['shift']+=1
            Z=defaultdict(list)
            for z in A:Z[bisect_right(ends[:-1],z-anchor)].append(z)
            ids=list(Z)
            for i,C in Z.items():
                D[i,slack or i!=ids[-1]].append((x,s,C))
            for j in range(0,len(ids)-length+1,length):
                group=tuple(ids[j:j+length])
                i,h,k=group[:3]
                G[s,anchor,group].append((x,s,anchor+2*W[h],anchor+2*W[k]-1,Z[i][0],Z[k][0]))
        packets=contract(G,'triple' if slack else 'four')
        assert sum(map(len,D.values()))<=(length-1)*len(F)+length*packets
        G=defaultdict(list)
        allowed=0
        for (i,strong),C in D.items():
            w=W[i]
            big=rec(C,w,d-1,ends[i],strong)
            allowed+=big+len(C) if strong else 2*big
            for x,s,A in C:
                cells=defaultdict(dict)
                for z in A:cells[z//w][z//b]=z
                for hits in cells.values():
                    ids=list(hits)
                    for j in ids[1:]:
                        if not strong and j==ids[-1]:continue
                        if strong and j==A[-1]//b:continue
                        v=A[-1] if strong else hits[ids[-1]]
                        if v//w!=hits[j]//w:stats['remote']+=1
                        G[s,i,j,hits[j]//t,strong].append((x,s,j*b,(j+1)*b-1,hits[ids[0]],v))
        assert count<=allowed+contract(G,'fine')
        return count
    for (cap,slack),F in families.items():rec(F,B,rank,cap,slack)
    return stats

if __name__=='__main__':
    rng=Random(71)
    S=Counter()
    for n in range(65,244):
        t=chain(n)
        o=list(reversed(range(n))) if n%3 else rng.sample(range(n),n)
        if n%2:t,o=mirror(t),[n-1-x for x in o]
        rows=history(t,o)
        for param in [(1,1,2,8),(4,2,2,3),(4,1,4,4),(16,1,2,5)]:
            S.update(audit(rows,o,*param))
    import sys
    sys.setrecursionlimit(5000)
    o=list(reversed(range(513)))
    S.update(audit(history(chain(513),o),o,16,1,4,4))
    print(S)
    assert all(S[tag] for tag in ("fine repeat","base repeat","four repeat","triple repeat","remote","shift"))
