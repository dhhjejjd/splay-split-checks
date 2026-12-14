# Nine upper keys and a linear number of cuts

For [Lucas's split problem](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf)
(Pettie, p. 2), use a full bottom-up splay deletion history without
joins, on n consecutive keys starting at zero. In each initial straight
search run list its edge starting keys. Pair strict ancestors from
the bottom of the full search. Keep the upper key of each pair wholly
in the list and sort these upper keys in increasing key order. Call
this the upper list. Its total length E satisfies
2E <= C <= 5n+4E for individual rotations C by [exterior accounting](rim.md).

## Two packing bounds

Let B = 2^k for integer k >= 0. A packet consists of nine upper keys
in one list, with consecutive selected gaps at least B and total span
at most F = 2^H. In a given list at a given k, select any packets with
pairwise disjoint closed spans. Choices at different k are independent.

The total number of selected packets over **all lists and k** is O(n)
in either regime below.

* Arbitrary subsequences, H = k+7+ceil(sqrt(B)/(k+1)).
* Nine consecutive upper keys, H = k+7+ceil(B/(k+1)^2).

The constant 7 simply keeps the cutoffs useful on small examples.
No target identity or margin hypothesis occurs in either statement.
This extends the [two-sided counting method](overlap.md) to packets
where every internal candidate might fail a boundary test.

## Finding a center

Write the nine keys as g1 < ... < g9 and [L,R] for the output containing
the initial run immediately after the source split. We seek u < g < v
from the packet. A guard u is good if 3(g-u) <= 2(g-L), and v is good
if 3(v-g) <= 2(R-g). We can arrange either two good guards, or one good
guard with the other a nearest of the two to g and at distance at least
B from its corresponding output boundary.

Test the two adjacent selected guards at each center 3 through 7.
If none succeeds on both sides, assign one failing side per center.
At least three fail on the same side. Reflect if necessary and let
i < j < l be three left failures. Put d_h = g_h-L. At each failure
d_h > 3 d_(h-1). Choose

    u = g_(i-1),      g = g_i,      v = g_j.

Then u-L >= B because i >= 3. Also v-g > 2d_i > g-u and
R-L >= d_l > 3d_j, so the right guard is good. This proves the claim.

## One additive clock

Take D = 2^q the largest power of two at most min(g-u,v-g).
Here k <= q <= H. Let [a,b] be the aligned cell of D keys containing
g. Both guards lie strictly outside it. Fix k, q, the cell and the
choice of mode (both good, additive left, additive right). At most
one packet in this class occurs per list since its span contains
the cell. The successive outputs containing that cell are nested.

For either margin m = a-L or R-b use the following integer clocks.

* On a good side use floor(log2(min(m,2F)^2)).
* On the other side use floor(min(m,2D)/B).

Both coordinates decrease weakly. There are O(H+1+D/B) successive
groups with constant clock pair, counting changes additively.

In such a group each next output contains both preceding guards.
For a good left guard, a-u <= min(F,2(a-L)/3). The new capped
margin exceeds 1/sqrt(2) times the old one. For an additive left
guard, a-u < 2D and (a-L)-(a-u) >= B. If capped at 2D the next
margin is still at least 2D, as 2D is divisible by B. Otherwise
the loss is less than B. Right guards follow by reflection.

Thus no intervening deletion, including the next source, hits the
closed guard interval. By the [two-guard lemma](scales.md), the
next initial-run keys inside the cell can only be old lower partners.
Among m run keys there are at most ceil(m/2) such partners. Each
participating cell contains an upper key, so a singleton ends the
group. Starting from at most D keys this allows q+1 rows. In the
consecutive regime the cell is inside the packet span, so at most
nine upper keys and at most 19 run keys occur there by alternation.
This allows at most six rows.

## Summing

There are at most n/D full cells. At one k the arbitrary count is

    O(n sum_{q=k}^H (q+1) ((H+1)/2^q + 1/B))
      = O(n (H+1)^2 / B).

For consecutive packets remove q+1 in the sum to get O(n (H+1)/B).
The respective choices of H make both series summable over k,
using sum (k+1)^2/2^k and sum 1/(k+1)^2. The same proofs allow
any H >= k for which the corresponding series converges.

## What is left

In each upper list and at each k, greedily choose a packet of least
right endpoint in the arbitrary regime and mark that endpoint.
Discard every candidate span containing the mark and repeat.
Remaining candidates at each step are strictly to the right, so the
selected spans are disjoint. Union the marks over k. Only O(n)
upper entries are marked in total. Cutting the original lists at
these entries gives O(n) contiguous pieces, simultaneously for all k.

In every piece, within **any** interval of span at most 2^H in the
arbitrary regime, all upper keys can be covered by at most eight
intervals of B consecutive ranks. Indeed start at the smallest
uncovered key and cover B ranks to its right including itself.
A ninth start would form an unhit packet. This property is inherited
by any subset of the piece, including the combined exceptional
records A0 and S from [changing witnesses](overlap.md).

One can also hit the consecutive packets using their larger cutoff
and add their marks at linear cost. Consecutivity here refers to
the original upper list. Within each remaining piece every nine
consecutive entries, with minimum gap m, have span strictly greater
than 2^H for k = floor(log2 m) in the consecutive regime.

The number of pieces alone does not bound their total length.
For example a single list can have arbitrarily many keys with
successive gaps increasing so fast that each new gap exceeds
every arbitrary and consecutive cutoff for B at most the previous
gap. Such lists occur as upper keys on a right spine with one
lower partner immediately after each upper key and a final maximum
access, filling omitted ranks in left subtrees. This says nothing
about superlinear aggregate cost. The unresolved task is to bound
the total remaining exceptional entries across histories of n keys
by O(n) uniformly. No improvement of the unconditional
[iterated-logarithm bound](level.md) is claimed here.

## Checks

Run python check_jumps.py with assertions enabled. It tests 120
chain histories with several selection strides, two reflected
boundary examples and a changing-stride repeat case. It checks
both clock types and lower-partner survival on actual histories.
These finite checks supplement the proof. There is no machine
formalization or priority claim.
