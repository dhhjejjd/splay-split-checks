"""Check separator spacing and actual all-A rectangles."""
from itertools import combinations
from random import Random
from check_sharing import exponent
from check_links import marks, chain
from check_multi import history

def audit(t,o):
    blocks,_=marks(t,o)
    paths=history(t,o)
    seen={}
    gone={-1,len(o)}
    result=[]
    for x,bs in zip(o,blocks):
        v,c=paths[x]
        L=max(i for i in gone if i<x)+1
        R=min(i for i in gone if i>x)-1
        gone.add(x)
        A={}
        for i in range(c%2,len(v)-1,2):
            if i==0:continue
            u,g,p=v[i-1:i+2]
            l,h=sorted((u,p))
            y,= [y for y,a,b in bs if (a,b)==(l+1,h)]
            k=min(g-l,h-g).bit_length()-1
            s=1<<k
            a=g//s*s
            b=a+s-1
            d,m=(a-y,a-(L if g<x else x+1)) if y<a else (y-b,(x-1 if g<x else R)-b)
            if 1<<exponent(k)<d and 2*d<=m:A[y]=(k,g,h,l)
        result.append(A)
        for y,z in combinations(sorted(y for y,a,b in bs),2):
            j,cap=seen.get((y,z),(0,None))
            w=sorted(a for a in v if y<a<z)
            assert cap is None or set(w)<=cap
            assert all(b-a>=1<<j for a,b in zip(w,w[1:]))
            seen[y,z]=j+1,{a for i,a in enumerate(v) if (c-i)%2 and y<a<z}
            for target in (y,z):
                if target not in A:continue
                k,g,h,l=A[target]
                if y<g<z:
                    e=h if target==y else l
                    assert g in w and e in w and 1<<j<=abs(e-g)<2<<k
                    assert k>=j
    return result

def plan(r,t):
    M=1<<r
    W=1+max(1<<exponent(i) for i in range(r))
    N=(t+3)*M
    def key(h):return W+M+1+h+W*min(t,h//M)
    Y=[key(j*M-1)+1 for j in range(1,t+1)]
    X=[]
    m=N
    for i in range(r):
        depth=(m-1)//2*2
        X.append(key(((depth+1)<<i)-1))
        m=depth//2
        assert m>=t+1
        for y in Y:
            g=y+W+(1<<i)-1
            a=g>>i<<i
            assert g+(1<<i)<X[-1] and 1<<exponent(i)<a-y and 2*(a-y)<=a
    return [key(h) for h in range(N)],X,Y

def fill(n):
    if not n:return None
    return fill(n//2),fill(n-1-n//2)

def example(r,t):
    keys,X,Y=plan(r,t)
    tree=None
    for a,b in reversed(list(zip([-1]+keys,keys))):
        tree=fill(b-a-1),tree
    order=X+Y+sorted(set(range(keys[-1]+1))-set(X+Y))
    return tree,order,X,Y

def mirror(t):
    return (mirror(t[1]),mirror(t[0])) if t else None

if __name__=='__main__':
    rng=Random(125)
    def tree(n):
        if not n:return None
        a=rng.randrange(n)
        return tree(a),tree(n-a-1)
    for i in range(500):
        n=rng.randrange(6,70)
        audit(tree(n) if i%2 else chain(n),
              rng.sample(range(n),n) if i%3 else list(reversed(range(n))))
    for r in range(1,13):plan(r,r)
    for r in range(1,6):
        t,o,X,Y=example(r,r)
        for v,p,ys in [(t,o,Y),(mirror(t),[len(o)-1-x for x in o],[len(o)-1-y for y in Y])]:
            rows=audit(v,p)
            for i in range(r):
                assert all(rows[i][y][0]==i for y in ys)
        print(r,len(o),'both orientations OK')
