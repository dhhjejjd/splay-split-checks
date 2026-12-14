# Reusing the far guard in the distance recursion

In the full bottom-up split model of [Lucas's problem](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf)
(Pettie, p. 2), the following argument proposes the rotation bound

    O(n (1+alpha(n)) 2^alpha(n)).

This makes the exponential dependence in [recursive bands](bands.md)
explicit. It uses that note's inverse convention and elementary
guard estimate. It does not prove a linear bound. No external peer
review, machine formalization or priority claim is implied.

## Setup

Label keys 0 through n-1. Splay each requested key to its component
root, remove it, and never join the outputs. A row gives the starting
keys of the edges of the initial straight run. Pair strict ancestors
from the bottom of the full search. Count the upper ancestor of each
pair wholly in the row as an upper occurrence. Let T and E be the
total row length and upper count. For rotations C we use
[T <= 2E+2n and C <= 5n+4E](bands.md).

Split each row by the nearer end of its output, assigning ties to
the left. Reflect the right side by z -> n-1-z. In either orientation
write [L,R] for the output, so d(g)=g-L <= R-g for the entries on
that side. Grid cells in this note start at multiples of their width
in the oriented coordinates. Separate groups by orientation.

Recall the [two-guard rule](scales.md). If a later output contains
both earlier row guards, entries strictly between them in the new
row can only be old lower partners. Thus a fixed interval between
the guards with m row entries has at most ceil(m/2) entries at the
next occurrence. A singleton upper ends the group. For p groups of
such intervals, each occurrence certified by an upper in its interval,
the total number of occurrences is at most 3 sqrt(p M) if the sum of
first row counts is at most M. This follows by summing
1+ceil(log2 m) <= 3 sqrt(m) as in [bands](bands.md). Guards can vary.

## A bound with two coefficients

For dyadic B define f(B)=2^floor((log2 B)/16) and

    H_0(B) = 4 B 2^floor((log2 B)/8),
    H_{a+1}(B) = H_a iterated 8 f(B) times at B.

Take r disjoint row fragments (disjoint within each row), each
consecutive on one nearer side. Use one common integer cap U with

    B <= d(g) < U <= 2 H_a(B).

Let M count all fragment entries, including lower partners. Count
aligned B-cells containing a fragment upper key, separately per
fragment. We call a family slack if every participating output has

    R-L >= 2U-B/2.

An ordinary family has no extra condition. For an absolute K the
count is at most

    c_a r + K^(a+1) sqrt(n M / sqrt(B)),                       (1)

where c_a is s_a for slack families and o_a for ordinary ones, with

    s_0 = o_0 = 2,
    s_{a+1} = 2(s_a+1),
    o_{a+1} = 2 o_a + 2(s_a+1).

In particular s_a=4*2^a-2 and o_a <= (2+4a)2^a. Separating
the two terms of (1) will allow a large starting width to absorb
the cost of first visits without multiplying the coefficient on r.

At rank zero, leave the first and last hit cells of each fragment
unpaid and use the triple of predecessor, middle and successor
hit cells for every other cell. The output contains all three cells
because each hit has margin at least B to both ends. For each triple
the middle cell is protected by keys from the outer two. The middle
cells in one row have disjoint spans within the fragments. There are
O((n/B)(H_0(B)/B)^2) = O(n/B^(3/4)) triples. The guard bound proves
(1). As usual we may assume a nonempty family, so n >= B.

## Rounded anchors

At rank a+1 start W_0=B, W_{i+1}=H_a(W_i). Make thresholds
2W_1,2W_2,... strictly below U, then use U as the final cap.
The resulting bands have indices i starting at zero, with at most
J=8 f(B) bands. Write U_i for the cap of band i.

Put t=max(1,B/8), s=t floor(L/t). Assign an entry by comparing
g-s with the internal thresholds, using the higher band on equality.
The final band has no upper test in rounded coordinates. For the
true distance each resulting subfragment satisfies

    W_i <= d(g) < U_i <= 2 H_a(W_i).

For i>0 the lower bound follows from d(g) >= 2W_i-(t-1).
Keep only bands with an upper occurrence. A slack parent gives
only slack children since W_i >= B and U_i <= U. In an ordinary
parent label the last occupied band ordinary and all preceding
occupied bands slack. Indeed a later occupied band supplies a
near-side entry of distance at least U_i-(t-1), whence

    R-L >= 2U_i-2(t-1) >= 2U_i-W_i/2.

This rounding avoids splitting occupied indices by parity.

In an ordinary parent take consecutive disjoint fours of occupied
bands i<j<k<l. In a slack parent use triples i<j<k. Group by side,
s and tuple. The fixed interval [s+2W_j,s+2W_k-1] contains the
selected upper from j. Use guards from i and k. The first is at
least s+B, above the next L. For fours the next entry in l is
above the earlier third guard. For triples every next output
reaches at least s+2U-B/2, beyond the earlier third guard which
is at most s+t-1+U-1. This works even for the final rounded band.

These intervals lie inside the fragments and are disjoint per row.
There are O((n/B) J^4) groups. With
Z=sqrt(n M / sqrt(B)), the number of complete tuples is O(Z).
Consequently slack parents produce at most 2r+O(Z) children.
Ordinary parents produce at most r ordinary and 2r+O(Z) slack
children. Here and below a child means one retained subfragment.

## Refinement with a shared right guard

Apply rank a at width W_i to the children, separately by band
and label. Consider the W_i-cells hit in one child. In an ordinary
child set aside the first and last hit B-cell per hit W_i-cell.
Use these two extreme hits as guards for every internal hit.
Any next output hitting this coarse cell in the same band contains
the entire coarse cell by the W_i margin.

In a slack child set aside just the first hit B-cell of each
coarse cell and the last hit B-cell of the **whole child**.
For any other hit take a left guard from the first hit of its
coarse cell and a right guard v from the final hit of the child.
The latter may lie in a different coarse cell.

Group by side, band, label, B-cell and the aligned t-cell of a
certifying upper g there. The next output contains the left
guard as before. For the right one, let g' certify the next hit.
We have

    v-g <= U_i-W_i-1,        |g-g'| <= t-1,
    R'-g' >= U_i-W_i/2+1.

The last bound uses the next child's slack and d(g') < U_i.
Thus R' >= v. This is where a common cap for the child family
matters. The interval protected is the whole B-cell, strictly
between the two guards. Every such cell lies inside the child
span, so first counts sum to at most M. There are O(J n/B)
groups since B/t <= 8. Their total cost is O(Z).

If a child has Q coarse hits, the set-aside count is at most
2Q for ordinary children and Q+1 for slack children. This proves
the stated recurrences on the r coefficients. For completeness,
the mass terms of the recursive calls sum to at most

    2 K^(a+1) sum_{i,label} sqrt(n M_{i,label}/sqrt(W_i))
      <= O(K^(a+1) Z),

by Cauchy-Schwarz, disjointness and geometric growth of W_i.
The extra O(Z) children cost O((s_a+1) Z), also absorbed by
K^(a+2) Z with K sufficiently large. This closes (1).

## Starting above unit width

Use A_0(x)=2x and A_{a+1}(x) equal to x iterations of A_a at x.
Set a=alpha(n)=min{j:A_j(2)>=n}. For B>=2^128 we have
f(H_0(B))>=2 f(B), so f(H_a(B))>=A_a(f(B)) by induction.
Choose B the least power of two at least max(2^128,K^(4a+4)).
Then H_a(B)>=n. If B<n apply (1) with U=n to the two nearer
sides per row restricted to d>=B. The hit count is at most

    2n o_a + sqrt(n T).

Within a hit cell set aside the first and last upper. Each other
upper g has both immediate row neighbors in the cell. Its hanging
subtree after the split lies between these neighbors. By
[freezing](returns.md), the next search visiting g must delete
a key y in that cell. At any subsequent upper occurrence, including
that search when g survives, the nearer output distance is less
than B since y is gone and |g-y|<B. Hence these internal uppers
cost at most n over all high fragments together.

For distances below B take the bands [D,2D) for powers of two D<B.
Each nearer side in such a band meets at most two D-cells.
Pay the two extreme uppers per cell and apply the same freezing
argument to internal uppers, at most once per key at each D.
Distance zero costs at most two per row. Thus the low cost is
O(n(1+log B)) = O(n(a+1)), also when B>=n.

Finally E <= O(n(a+1)2^a) + 2 sqrt(n T) and T<=2E+2n.
Absorbing the square root and using C<=5n+4E gives the claim.
The loss still includes two slack children per slack parent and
two extreme fine hits for the ordinary child. The linear conjecture
remains open here.

## Checks

Run python check_fringe.py with assertions enabled. It exercises
rounded bins, both orientations, triple and four groups, shared
guards and distance drops. The finite tests use smaller base
multipliers between 2 and H_0(B)/B and smaller positive iteration
counts up to 8 f(B). These preserve the contact induction but are
not used for the inversion. A 513-key chain tests repeated fine
cells. Finite checks are not a proof of the asymptotic bound.

