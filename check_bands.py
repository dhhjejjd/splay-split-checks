"""Finite checks of band subdivision, guard contraction and return distances."""
from collections import Counter,defaultdict
from bisect import bisect_right
from random import Random
from check_jumps import chain,mirror,history
import sys

def check(rows,o,B,depth,step,fan):
    n=len(o)
    S=Counter()
    bounds={}
    gone={-1,n}
    parts=[]
    pending={}
    dense=set()
    for x in o:
        v,c=rows[x]
        L=max(i for i in gone if i<x)+1
        R=min(i for i in gone if i>x)-1
        gone.add(x)
        if not v:continue
        if v[0]<x:R=x-1
        else:L=x+1
        U=sorted(v[c%2:len(v)-1:2])
        bounds[x]=L,R,set(v),set(v[1-c%2::2]),set(U)
        for side in (0,1):
            A=[g for g in U if min(g-L,R-g)>=B and int(g-L>R-g)==side]
            if A:parts.append((x,side,A))
        for i in range(max(c%2,0),len(v)-1,2):
            g=v[i]
            if g in pending:
                assert pending[g] in gone and min(g-L,R-g)<B
                S['returns']+=1
            if i and min(g-L,R-g)>=B and v[i-1]//B==g//B==v[i+1]//B:
                lo,hi=sorted((v[i-1],v[i+1]))
                y=next(z for z in o if lo<z<hi)
                assert g not in dense
                dense.add(g)
                pending[g]=y
    def groups(G,kind):
        seen=set()
        for tag,line in G.items():
            family=tag[2]%2 if kind=="bands" else 0
            old=None
            for x,a,b,u,w in line:
                L,R,V,P,U=bounds[x]
                assert L<=u<a<=b<w<=R and u in V and w in V
                Q={z for z in V if a<=z<=b}
                assert Q&U
                if old:
                    l,r,cap,m,first=old
                    assert L<=l and r<=R and Q<=cap and 2*len(Q)<=m+1
                    S[kind+' repeat']+=1
                else:
                    first=len(Q)
                    assert len(line)<=1+(first-1).bit_length()
                    for z in Q:
                        assert (family,x,z) not in seen
                        seen.add((family,x,z))
                old=u,w,Q&P,len(Q),first
                S[kind]+=1
    def reach(b,d):
        if d==0:return b*step
        for _ in range(fan):
            b=reach(b,d-1)
            if b>n:break
        return b
    def rec(F,b,d):
        if not F:return 0
        G=defaultdict(list)
        count=0
        for x,s,A in F:
            L,R,V,P,U=bounds[x]
            dist=lambda z:R-z if s else z-L
            assert b<=min(map(dist,A)) and max(map(dist,A))<reach(b,d)
            count+=len({z//b for z in A})
        if d==0:
            for x,s,A in F:
                hits={g//b:g for g in A}
                ids=list(hits)
                for i,j,k in zip(ids,ids[1:],ids[2:]):
                    G[i,j,k].append((x,j*b,(j+1)*b-1,hits[i],hits[k]))
            groups(G,'base')
            assert count<=2*len(F)+sum(map(len,G.values()))
            return count
        W=[b]
        for _ in range(fan):
            W.append(reach(W[-1],d-1))
            if W[-1]>n:break
        D=defaultdict(list)
        for x,s,A in F:
            L,R,V,P,U=bounds[x]
            anchor=n-1-R if s else L
            base=anchor//b*b
            Z=defaultdict(list)
            for z in A:Z[bisect_right(W,(n-1-z if s else z)-anchor)-1].append(z)
            for i,C in Z.items():D[i].append((x,s,C))
            for parity in (0,1):
                ids=sorted(i for i in Z if i%2==parity)
                for j in range(0,len(ids)-3,4):
                    i,h,k,l=ids[j:j+4]
                    a=base+W[h]
                    e=base+W[k]-1
                    u,w=Z[i][0],Z[k][0]
                    if s:a,e,u,w=n-1-e,n-1-a,w,u
                    G[s,base,i,h,k,l].append((x,a,e,u,w))
        groups(G,'bands')
        assert sum(map(len,D.values()))<=6*len(F)+4*sum(map(len,G.values()))
        big=0
        G=defaultdict(list)
        for i,C in D.items():
            big+=rec(C,W[i],d-1)
            for x,s,A in C:
                cells=defaultdict(dict)
                for z in A:cells[z//W[i]][z//b]=z
                for hits in cells.values():
                    ids=list(hits)
                    for j in ids[1:-1]:
                        G[i,j].append((x,j*b,(j+1)*b-1,hits[ids[0]],hits[ids[-1]]))
        groups(G,'refine')
        assert count<=2*big+sum(map(len,G.values()))
        return count
    contacts=rec(parts,B,depth)
    assert sum(len(A) for x,s,A in parts)<=2*contacts+len(dense)
    S['dense']+=len(dense)
    return S

if __name__=='__main__':
    S=Counter()
    rng=Random(101)
    for j in range(100):
        n=rng.randrange(42,211)
        t=chain(n)
        o=list(reversed(range(n))) if j%3 else rng.sample(range(n),n)
        if j%2:t,o=mirror(t),[n-1-z for z in o]
        P=history(t,o)
        for params in [(1,1,2,8),(4,1,8,3),(16,2,4,2)]:
            S.update(check(P,o,*params))
    sys.setrecursionlimit(5000)
    n=559
    o=list(reversed(range(n)))
    S.update(check(history(chain(n),o),o,2,1,2,8))
    print(S)
    assert all(S[k] for k in ('base','bands','refine','dense','returns'))
