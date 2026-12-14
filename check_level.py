"""Check the per-block clocks, charges and cross-level spacing."""
from check_multi import history,shapes
from check_gap import chain
from random import Random

def audit(t,o,partition):
    n=len(o)
    rows=history(t,o)
    bounds={}
    gone={-1,n}
    for x in o:
        left=max(y for y in gone if y<x)+1
        right=min(y for y in gone if y>x)-1
        row=rows[x][0]
        bounds[x]=(left,x-1) if row and row[0]<x else (x+1,right)
        gone.add(x)
    sparse={(x,d):[] for x in o for d in (0,1)}
    stats=[0]*5
    def visit(lo,hi):
        N=hi-lo
        if N<=1:return 0
        cuts=partition(lo,hi)
        cells=list(zip(cuts,cuts[1:]))
        block={v:j for j,(a,b) in enumerate(cells) for v in range(a,b)}
        previous={}
        charges=[0]*len(cells)
        cross=hits=0
        for x in o:
            if x not in block:continue
            left,right=bounds[x]
            row,c=rows[x]
            groups={}
            for i,v in enumerate(row):
                if v in block and block[v]!=block[x]:
                    groups.setdefault(block[v],[]).append((i,v))
                    cross+=1
            ids=sorted(groups)
            hits+=len(ids)
            unpaid=0
            for pos,j in enumerate(ids):
                a,b=cells[j]
                g=groups[j]
                if pos==0 or pos==len(ids)-1:
                    stats[0]+=1
                    continue
                assert left<=a<b<=right+1
                u=max(y for _,y in groups[ids[pos-1]])
                v=min(y for _,y in groups[ids[pos+1]])
                l=min(2*N,a-left)
                r=min(2*N,right+1-b)
                if 2*(a-u)>l:
                    sparse[x,0].append(min(y for _,y in g)-left+1)
                    stats[1]+=1
                    continue
                if 2*(v-b+1)>r:
                    sparse[x,1].append(right-max(y for _,y in g)+1)
                    stats[2]+=1
                    continue
                clock=l.bit_length(),r.bit_length()
                if j in previous:
                    old,cap,p,q=previous[j]
                    assert all(i<=k for i,k in zip(clock,old))
                    if old==clock:
                        assert left<=p<q<=right
                        assert {y for _,y in g}<=cap
                cap={y for i,y in g if (c-i)%2}
                previous[j]=clock,cap,u,v
                if len(g)==1 and cap:
                    unpaid+=1
                    stats[3]+=1
                else:
                    charges[j]+=1
                    stats[4]+=1
            assert 2*unpaid<=len(ids)+1
        for j,(a,b) in enumerate(cells):
            assert charges[j]<=(1+2*(2*N).bit_length())*(1+(b-a-1).bit_length())
        assert cross<=6*N+3*hits
        return cross+sum(visit(a,b) for a,b in cells)
    assert visit(0,n)==sum(len(row) for row,c in rows.values())
    for ds in sparse.values():
        ds.sort()
        assert all(2*a<=b for a,b in zip(ds,ds[1:]))
    return stats

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    rng=Random(719)
    def random_parts(a,b):
        return [a]+sorted(rng.sample(range(a+1,b),rng.randrange(1,b-a)))+[b]
    total=[0]*5
    count=0
    for n in range(2,10):
        for t in shapes(n):
            s=audit(t,rng.sample(range(n),n),random_parts)
            total=[a+b for a,b in zip(total,s)]
            count+=1
    for n in range(10,131):
        for o in [list(reversed(range(n))),rng.sample(range(n),n)]:
            for parts in [random_parts,lambda a,b:list(range(a,b+1))]:
                s=audit(chain(n),o,parts)
                total=[a+b for a,b in zip(total,s)]
                count+=1
    print(count,total)
