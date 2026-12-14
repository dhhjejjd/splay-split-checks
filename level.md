# An iterated-logarithm bound for full splay splits

**Claim.** Starting with any binary search tree on n keys, choose
any permutation. At each request splay the key to its component
root by standard bottom-up splaying, delete it, and leave the two
outputs separate. The total number C of individual rotations is

    O(n (1 + log* n)),

where log* counts binary logarithms down to at most one.

This is a proposed proof, without external peer review or machine
formalization. For Lucas's question see [Pettie, p. 2](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf).
For another approach see [Chmel et al., Theorem 41](https://arxiv.org/pdf/2607.18498#page=68).
We refine the [first-deletion argument](multi.md) using distances
to the two ends of an output component. No priority claim is made.

## Setup

Number keys consecutively from zero. The row of x lists the
starting keys of the edges of its initial straight search run.
It excludes the endpoint of the run. All entries are strictly
on one side of x, monotone in path order. For a nonempty row let
[L,R] be the key interval of the output containing its entries,
**after deleting x**. Components always consist of consecutive
original keys. The row itself is measured before splaying.

We use three facts with proofs in the linked notes.

1. For T total entries, [exterior accounting](rim.md) gives
   C <= 5n + 2T.
2. For a consecutive key block B let m_x(B) count entries in B.
   By the [outside-search estimate](multi.md),
   sum over x outside B of max(0,m_x(B)-3) is at most 6|B|.
3. Take two row keys u < v as [guards](scales.md). Until a
   deletion in [u,v], visits strictly between them by later
   outside searches can only be to lower partners from the old
   row. Indeed all intervening side subtrees and the subtrees
   hung at upper partners remain untouched. In any consecutive
   segment of m entries strictly inside the guards at most
   ceil(m/2) are lower partners. Partners refer to pairing strict
   search ancestors from the bottom of the full search.

## Distances from moving ends

For each nonempty row count the different exponents
floor(log2(v-L+1)) attained by its entries v. Their sum of
counts over all rows is O(n (1+log* n)). The same holds from R.
This extends the [scale argument](scales.md) to repeated anchors.

Within a row sort the exponents separately by residue modulo
three and group consecutive sixes within each list. At most
15 exponents remain. Fix a tuple k=e1 < e2 < ... < e6=j.
Batch rows by L in [s,s+2^k), with s a multiple of 2^k.
Choose one representative v_i per exponent in each such row.
Writing t_i=s+2^e_i-1, we have

    v_1 < t_2 <= v_2 < t_3 <= v_3 < v_4 < t_5 <= v_5 < t_6 <= v_6.

Indeed t_i <= v_i < s+2^k+2^(e_i+1)-1 and successive exponents
differ by at least three. The fixed interval [t_2,t_6) is intact
through the last participating deletion because its output contains
that interval. The guards v_2,v_5 strictly surround [t_3,t_5),
where every participating row has at least two visits. Starting
with at most 2^j keys, the count halves with upward rounding at
each subsequent occurrence. Thus at most j rows in a batch have
this tuple, regardless of how many rows use the same L.

If j <= 2^(k/10), there are at most (2^(k/10))^5 such tuples
starting at k. There are at most 2n/2^k batches since 2^k <= n.
Summing occurrences costs O(n sum_{k>=0} 2^(-2k/5)) = O(n).
For the other tuples at one row in one residue class, successive
starts satisfy k_next > 2^(k/10). From k >= 100 this exceeds
or equals 10k, so two steps increase k to more than 2^k.
All starts are at most log2 n. This proves the assertion.

## Partition and charges

Recursively divide a parent interval P of N keys into consecutive
children of length ceil(log2 N)^4, with a possibly shorter last
child. Stop at a sufficiently large fixed threshold so the child
length is smaller than N and the number q of children is
O(N/(log N)^4). The depth is O(1+log* n), since applying this
size rule twice gives at most log2 N for sufficiently large N.

For x in P list in increasing key order the children hit by the
row, excluding the child containing x. Denote the list length by
h. We count these incidences over the whole hierarchy. The row
keys used in one such list form a consecutive segment of the
search since the excluded child is at an extreme of the row
within P. Across the chain of parents containing a fixed x,
all the listed blocks are pairwise disjoint.

Set aside the first and last listed blocks, at most two per
row per level. Each other listed block B=[a,b] (inclusive) has a
row key on either side, so B is contained in [L,R]. Let u be
the greatest listed row key below a and v the least above b.
These are also the nearest row keys on those sides in the full
row, by consecutiveness. Set

    l = min(a-L,2N),       r = min(R-b,2N).

Both numbers are positive. Call the incidence close if

    2(a-u) <= l    and    2(v-b) <= r.

### Failed tests across all levels

For a failed left test, l cannot be capped at 2N since a and u
are in P. Thus u-L < (a-L)/2. For any row key w in B,

    w-L+1 >= 2(u-L+1)

by integrality. Choose one such w per left failure. In order of
increasing block position each new distance at least doubles,
since earlier chosen keys are at most u by disjointness and the
nearest-key property. Hence left failures across **all levels**
for this row use distinct left-end exponents. Assign any remaining
failures to the right and reflect. The moving-end estimate pays
O(n (1+log* n)) for all failures combined.

### Close incidences

For a fixed child B of P, read only close incidences in time order.
The two capped margins l,r never increase since the outputs
containing the whole of B are nested. Partition this list by
the pair (floor(log2 l),floor(log2 r)). There are O(log N)
successive groups, since each change drops at least one coordinate.

For two successive close incidences in one group the new l is
strictly greater than half the old l, and similarly for r. The
new output therefore still contains the old guards u,v and all
keys between them. This is why margins use the output. Even the
new split key cannot be in that protected interval. Thus the
next incidence uses only old lower partners in B.

Charge a close incidence if it contains at least two visits or
its sole visit is an upper partner. Each group contributes at most
ceil(log2 |B|)+1 charges by repeated halving and the disappearance
of a singleton upper partner. There is no unpaired root inside
the two guards. The charges within P total

    O(q (1+log N)^2) = O(N).

The only uncharged incidences left are singleton lower partners.
Two cannot be consecutive in the list, since that would give
adjacent lower partners in the search. Thus h is at most twice
the count of set-aside, failed and charged incidences plus one.
Summing over all rows and parents gives O(n (1+log* n)) incidences.

## From incidences to rotations

For each child B the entries in B from sources in P outside B
cost at most three per incidence plus 6|B| by fact 2. The additive
terms sum to at most 6n per level. Each pair of a source and a
row entry separates at exactly one partition, unless both remain
in one terminal interval. The latter contribute O(n) in total.
This bounds T, and fact 1 proves the claim.

The argument still pays for boundary incidences and the outside
estimate at every level, and the moving-end estimate allows sparse
sequences of very widely spaced exponents. It does not prove the
linear split conjecture.

## Finite checks

Run `python check_level.py` with the earlier checkers. The tests
use finer partitions than the asymptotic construction so that
small instances exercise several levels. They check 7,400 histories
and partition choices, including post-split margins, survival of
guards, lower-partner containment, spacing and exact accounting
of the row entries. The tests do not establish the asymptotic claim.
