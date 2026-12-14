"""Compressed ranks, actual guard intervals and first-cell accounting."""
from bisect import bisect_left,bisect_right
from collections import Counter
from random import Random
from check_jumps import choose,example,mirror,chain,history

def packets(A,B,F):
    start=0
    while start+8<len(A):
        i=start
        G=[A[i]]
        for _ in range(8):
            i=bisect_left(A,A[i]+B,i+1)
            if i==len(A):return
            G.append(A[i])
        if G[-1]-G[0]<=F:
            yield G
            start=i+1
        else:start+=1

def widths(m):
    for k in range(m.bit_length()):
        B=1<<k
        H=k+7+1+(B-1)//(k+1)**2
        yield k,B,1<<H

def audit(paths,o,parts,ambient=()):
    keys=sorted(set(ambient)|{y for line in parts.values() for f in line for y in f})
    rank={y:i for i,y in enumerate(keys)}
    marks=set()
    omitted=set()
    jobs={x:[] for x in o}
    S=Counter()
    for x,line in parts.items():
        v,c=paths[x]
        U=set(v[c%2:len(v)-1:2])
        last=-1
        for f in line:
            if not f:continue
            assert last<f[0] and f==sorted(set(f)) and set(f)<=U
            last=f[-1]
            omitted.update((x,y) for y in U-set(f) if f[0]<y<f[-1])
            A=[rank[y] for y in f]
            for k,B,F in widths(len(keys)):
                for G in packets(A,B,F):
                    marks.add((x,keys[G[-1]]))
                    jobs[x].append((k,B,F,G))
    S.update(marks=len(marks),skips=len(omitted))
    gone={-1,len(o)}
    seen={}
    charged=set()
    for x in o:
        l=max(i for i in gone if i<x)+1
        r=min(i for i in gone if i>x)-1
        gone.add(x)
        v,c=paths[x]
        if not v:continue
        if v[0]<x:r=x-1
        else:l=x+1
        L=bisect_left(keys,l)
        R=bisect_right(keys,r)-1
        U=set(v[c%2:len(v)-1:2])
        P=set(v[1-c%2::2])
        for k,B,F,G in jobs[x]:
            i,j,t,mode=choose(G,L,R)
            u,g,w=G[i],G[j],G[t]
            D=1<<(min(g-u,w-g).bit_length()-1)
            a=g//D*D
            b=a+D-1
            assert L<=u<a<=g<=b<w<=R
            M=[]
            for side,m,d in [('left',a-L,a-u),('right',R-b,w-b)]:
                if side==mode:
                    assert d<2*D and m-d>=B
                    M.append(min(m,2*D)//B)
                else:
                    assert d<=F and 3*d<=2*m
                    M.append((min(m,2*F)**2).bit_length()-1)
            V={z for z in v if keys[a]<=z<=keys[b]}
            assert keys[g] in U&V and len(V)<=2*len(U&V)+1
            tag=k,D,a,mode
            S[mode]+=1
            q=1
            initial=len(V)
            if tag in seen:
                old,y,z,cap,p,h=seen[tag]
                assert all(i<=j for i,j in zip(M,old))
                if M==old:
                    assert l<=y and z<=r and V<=cap
                    q=p+1
                    initial=h
                    S['repeat']+=1
            if q==1:
                run=[]
                for z in sorted(U&V):
                    if (x,z) in marks|omitted:
                        assert (k,x,z) not in charged
                        charged.add((k,x,z))
                        S['charged']+=1
                        run=[]
                    else:
                        run.append(rank[z])
                        assert not list(packets(run,B,F))
            assert q<=1+(initial-1).bit_length()
            seen[tag]=M,keys[u],keys[w],P&V,q,initial
    return S

def parts(paths,o,mode):
    out={}
    for x in o:
        v,c=paths[x]
        U=sorted(v[c%2:len(v)-1:2])
        if mode==0:out[x]=[U]
        if mode==1:out[x]=[U[1:24],U[25:]]
        if mode==2:out[x]=[U[::2] if x==o[0] else U]
    return out

if __name__=='__main__':
    S=Counter()
    rng=Random(104)
    for n in range(44,150):
        t=chain(n)
        o=list(reversed(range(n))) if n%3 else rng.sample(range(n),n)
        if n%2:t,o=mirror(t),[n-1-x for x in o]
        p=history(t,o)
        for j in range(3):S.update(audit(p,o,parts(p,o,j)))
    t,o=example()
    for v,h in [(t,o),(mirror(t),o[::-1])]:
        p=history(v,h)
        S.update(audit(p,h,parts(p,h,0),h))
    print(S)
    assert all(S[i] for i in ("left","right","both","repeat","charged"))
