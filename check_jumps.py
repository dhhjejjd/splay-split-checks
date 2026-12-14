"""Nine upper keys, hybrid clocks and retained guards."""
from collections import Counter
from math import isqrt
from random import Random
from check_multi import history
from check_links import chain
from check_biclique import fill,mirror

def choose(G,L,R):
    left=[]
    right=[]
    for i in range(2,7):
        g=G[i]
        if 3*(g-G[i-1])>2*(g-L):left.append(i)
        elif 3*(G[i+1]-g)>2*(R-g):right.append(i)
        else:return i-1,i,i+1,'both'
    if len(left)>=3:
        i,j,h=left[:3]
        assert G[h]-L>3*(G[j]-L)
        return i-1,i,j,'left'
    h,j,i=right[-3:]
    assert R-G[h]>3*(R-G[j])
    return j,i,i+1,'right'

def audit(paths,o,skip=1):
    gone={-1,len(o)}
    past={}
    S=Counter()
    for x in o:
        L=max(i for i in gone if i<x)+1
        R=min(i for i in gone if i>x)-1
        gone.add(x)
        v,c=paths[x]
        if not v:continue
        if v[0]<x:R=x-1
        else:L=x+1
        U=sorted(v[c%2:len(v)-1:2])
        P={z for i,z in enumerate(v) if (c-i)%2}
        stride=2 if skip==0 and x==o[0] else max(skip,1)
        for k in range(len(o).bit_length()):
            B=1<<k
            H=k+7+((B-1)//(k+1)**2+1 if skip==1 else isqrt((B-1)//(k+1)**2)+1)
            F=1<<H
            for pos in range(0,len(U)-8*stride,9*stride):
                G=U[pos:pos+9*stride:stride]
                if G[-1]-G[0]>F or min(b-a for a,b in zip(G,G[1:]))<B:continue
                i,j,h,mode=choose(G,L,R)
                u,g,w=G[i],G[j],G[h]
                D=1<<(min(g-u,w-g).bit_length()-1)
                a=g//D*D
                b=a+D-1
                assert u<a<=g<=b<w
                clocks=[]
                for side,m,d in [('left',a-L,a-u),('right',R-b,w-b)]:
                    if side==mode:
                        assert d<2*D and m-d>=B
                        clocks.append(min(m,2*D)//B)
                    else:
                        assert 3*d<=2*m and d<=F
                        clocks.append((min(m,2*F)**2).bit_length()-1)
                key=k,D,a,mode
                S[mode]+=1
                V=set(v).intersection(range(a,b+1))
                assert g in V-P
                if skip==1:assert len(V)<=19
                count=1
                if key in past:
                    old,l,r,cap,q,source=past[key]
                    assert source!=x and all(z<=y for z,y in zip(clocks,old))
                    if clocks==old:
                        assert L<=l and r<=R and V<=cap
                        count=q+1
                        S['repeat']+=1
                assert count<=D.bit_length() and (skip!=1 or count<=6)
                past[key]=clocks,u,w,V&P,count,x
    return S

def example():
    keys=[v+i for v in [0,2,8,26,80,88,110,117,119] for i in (0,1)]+[121]
    t=None
    for a,b in reversed(list(zip([-1]+keys,keys))):
        t=fill(b-a-1),t
    return t,list(reversed(range(122)))

if __name__=='__main__':
    rng=Random(871)
    S=Counter()
    for j in range(120):
        n=rng.randrange(40,161)
        t=chain(n)
        o=list(reversed(range(n))) if j%2 else rng.sample(range(n),n)
        if j%3==0:t,o=mirror(t),[n-1-i for i in o]
        p=history(t,o)
        for skip in (1,2,4):S.update(audit(p,o,skip))
    t,o=example()
    for v,p in [(t,o),(mirror(t),o[::-1])]:
        S.update(audit(history(v,p),p))
    o=list(reversed(range(103)))
    S.update(audit(history(chain(103),o),o,0))
    print(S)
    assert all(S[x] for x in ('left','right','both','repeat'))
