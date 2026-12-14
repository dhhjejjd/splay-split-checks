"""Mixed row/target guards. Test all eligible widths, without choosing one."""
from collections import Counter
from random import Random
from check_links import marks,chain
from check_multi import history

def audit(paths,targets,o,wide=False):
    n=len(o)
    seen={}
    gone={-1,n}
    stats=Counter()
    for x,T in zip(o,targets):
        v,c=paths[x]
        L=max(i for i in gone if i<x)+1
        R=min(i for i in gone if i>x)-1
        gone.add(x)
        if not v:continue
        if v[0]<x:R=x-1
        else:L=x+1
        U=set(v[c%2:len(v)-1:2])
        P={z for i,z in enumerate(v) if (c-i)%2}
        W=set(T)|set(v)
        for k in range(n.bit_length()):
            B=1<<k
            h=k+1+1+(B-1)//(k+1)**3
            F=n if wide else 1<<h
            cells={}
            for g in U:
                if any(0<g-z<B for z in v) and any(0<z-g<B for z in v):continue
                l=[z for z in W if B<=g-z<=F and 3*(g-z)<=2*(g-L)]
                r=[z for z in W if B<=z-g<=F and 3*(z-g)<=2*(R-g)]
                if not l or not r:continue
                if not set(l).intersection(v) or not set(r).intersection(v):stats['needs target']+=1
                cells.setdefault(g//B*B,[]).append((min(l),max(r)))
            for a,pairs in cells.items():
                b=a+B-1
                assert len(pairs)<=2
                stats['hits']+=len(pairs)
                M=tuple((min(z,2*F)**2).bit_length()-1 for z in (a-L,R-b))
                V={z for z in v if a<=z<=b}
                count=1
                if (k,a) in seen:
                    old,lo,hi,cap,j=seen[k,a]
                    assert all(i<=u for i,u in zip(M,old))
                    if M==old:
                        assert L<=lo and hi<=R and V<=cap
                        count=j+1
                        stats['repeat']+=1
                assert count<=k+1 and 2*len(P&V)<=len(V)+1
                seen[k,a]=M,min(l for l,r in pairs),max(r for l,r in pairs),P&V,count
    return stats

def run(t,o):
    return audit(history(t,o),[[y for y,a,b in row] for row in marks(t,o)[0]],o)

if __name__=='__main__':
    rng=Random(772)
    def tree(n):
        if not n:return None
        a=rng.randrange(n)
        return tree(a),tree(n-1-a)
    S=Counter()
    for j in range(600):
        n=rng.randrange(8,81)
        t=tree(n) if j%2 else chain(n)
        o=rng.sample(range(n),n) if j%3 else list(reversed(range(n)))
        S.update(run(t,o))
    print(S)
def repeat_case(B):
    # One gap just before 4B. The two accesses have even depth.
    t=None
    n=10*B+1
    for z in reversed(range(n)):
        if 3*B<=z<4*B:continue
        t=(chain(B) if z==4*B else None,t)
    return t,[n-1,n-4]+sorted(set(range(n))-{n-1,n-4})

if __name__=='__main__':
    for B in [4,8,16,32]:
        S=run(*repeat_case(B))
        print(B,S)
        assert S['repeat']
