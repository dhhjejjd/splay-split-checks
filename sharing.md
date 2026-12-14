# A linear budget across widths for first visits

For [Lucas's split problem](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf)
(Pettie, p. 2), consider full bottom-up splay splits, removing the
splayed root without joining the outputs. Use consecutive keys
starting at zero. We give a reduction with a linear additive term.
It leaves two explicit exceptional counts A and S. For individual
rotations C,

    2(A+S) <= C <= O(n) + 4(A+S).

This separates the remaining cases without paying a linear term
at each recursion level. It does not improve the unconditional
[iterated-logarithm estimate](level.md) or establish linearity.

## Records

As in [exterior accounting](rim.md), take the E double steps
whose two edges lie within the initial straight search run.
Then 2E <= C <= 5n+4E. The row consists of starting keys of
run edges. For a step with upper g and lower p, omit it if g
is the root, losing at most n steps. Otherwise let u immediately
precede g along the row. In key order put lo = min(u,p) and
hi = max(u,p).

The subtree hung at g after the split has keys exactly (lo,hi).
Indeed the two old side subtrees between consecutive row keys
become the children of g. Let y be the first key deleted there.
Until the search deleting y, the subtree is [untouched](returns.md).
Write [L,R] for the output interval containing the row **after**
the source split.

Let s = 2^k be the largest power of two at most
min(g-lo,hi-g). Let B = [a,b] be the aligned block of s keys
containing g, with a a multiple of s. Then B lies strictly
between lo and hi. For this width choose the threshold

    h_k = max(k+1, ceil(sqrt(s)), ceil(s/(k+1)^2)),
    D_k = 2^h_k.

More generally the proof works for integer h_k >= k+1 with
sum_k h_k/2^k finite.

## One budget across all widths

If y is in B, charge the block once. No other such record at
this block can occur later. A later source visiting a key of B
must be at or after the deletion of y, and its output cannot
contain all of B. Within one row the hanging subtrees are disjoint.

Otherwise suppose y < a, reflecting when y > b. Set

    d = a-y,      m = a-L.

For the right case use d = y-b and m = R-b. First consider
records with 2d <= m and d <= D_k. Charge the block, side and
integer floor(log2 min(m,2D_k)).

This charge is injective. In a later occurrence with the same
charge, the new capped margin would exceed half the old capped
margin, hence exceed or equal d. Its output would still contain y.
But visiting any key of B already requires the deletion of y
by that split, a contradiction. This argument also allows the
later source to be y itself.

At most n/s full blocks can occur at width s. There are at most
1+2(h_k+2) charges per block including the center case. Thus the
aggregate over **all** widths is at most

    n sum_{k>=0} (2h_k+5)/2^k = O(n).

## A. A first deletion far beyond the short side

Count in A the records with y outside B, 2d <= m and d > D_k.
Their short side is less than 2s while |g-y| exceeds D_k.
For y < a it is the right side that is short.

There is also a restriction across widths. For fixed g and
fixed side of y, successive records in A have distances |g-y|
decreasing by a factor strictly below 3/4. Indeed in the left
case the next output has L' > y by freezing. Its distance d'
satisfies 2d' <= a'-L' < g-y. Since d' > D_{k'} >= 2s',

    g-y' <= d'+s'-1 < 3d'/2 < 3(g-y)/4.

For unchanged width, 2d' < d. These bounds alone still allow
many records at a key.

## S. Widely separated boundary distances

The remaining records have y outside B and 2d > m. For the
left case y-L < (a-L)/2 and lo < y. Consequently

    g-L+1 >= 2(lo-L+1).

The preceding row key in increasing key order is lo. Thus in
increasing order of g these left failures have strictly increasing
exponents floor(log2(g-L+1)). Reflect at R for right failures.

Separately per row and side, sort these exponents by residue
modulo three and within each residue in increasing order. Make
consecutive groups of six. Discard the incomplete tails, at most
30 entries per row. For a group starting at i and ending at j,
count its six records in S only if j > 2^(i/10).

All other complete groups together contribute O(n). Indeed the
[moving-end proof](level.md) applies to any subset of distinct
exponents chosen in each row. For a fixed tuple there are at most
j occurrences per batch of 2^i possible anchors, since the middle
two visits are protected by the second and fifth keys, and the
first and sixth keep that entire interval intact. For j <= 2^(i/10)
there are at most 2^(5i/10) tuples per i and at most 2n/2^i
batches. The resulting geometric series converges.

This exhausts the records and proves the displayed reduction.
It remains to control A and S together by O(n). In particular,
a bounded short side does not alone bound the first deletion
distance in A.

### No constant bound on S in a single row

Choose arbitrarily many increasing exponents, multiples of three
starting at 3 or above, in groups of six. Take the last exponent
of each group sufficiently large to pass the test defining S.
Use a right spine beginning at 0, then g = 2^e and p = 2g for
each successive exponent e, then the final p plus one as maximum.
Fill the missing intervals in the left subtrees of successive
spine nodes. Delete the maximum, then delete minima. The root
is unpaired in the first split. Every indicated pair has y = u+1,
L = 0 and a = g since s divides g. As u <= g/4, we have
2(a-y) > a. All these records enter S in the first row. The
construction uses very many keys and implies no superlinear
lower bound on the total.

## Checks

Run `python check_sharing.py` with the earlier modules. It compares
open intervals against actual output subtrees and tests uniqueness,
spacing and classification on 7,583 histories. In this sample two
records fall in A and no complete six-tuple occurs. Thus the sample
does not test the large-scale tail estimate. Separate implicit
spine examples check interval arithmetic for both kinds of tuple
without allocating the intervening keys. There is no machine
formalization or priority claim.
