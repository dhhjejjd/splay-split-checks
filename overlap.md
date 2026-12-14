# A linear bound with changing witnesses on both sides

Consider [Lucas's split problem](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf)
(Pettie, p. 2), with bottom-up splays, root removal and no joins.
Label the n keys consecutively from zero and delete all of them.
We bound a subset of the initial-run pairs across all rows and widths.
The witnesses may change at every occurrence. In particular there is
no requirement of a common set of targets as in [the rectangle bound](biclique.md).

## Statement

Use the [first-visit notation](sharing.md). A row lists the starting
keys of the initial straight run of search edges. Pair strict ancestors
from the bottom of the full search path. Each pair wholly in the row
has an upper key g, a lower partner p and a target, the first deletion
in the subtree left hanging at g. Use the union of row keys and these
targets as witnesses. Let [L,R] be the output containing the row.

At width B = 2^k, k >= 0, put

    H_k = k+1 + ceil(B/(k+1)^3),     F_k = 2^H_k.

Count an upper key g at this width if both tests hold.

1. On at least one side there is no other row key at distance < B.
2. There are witnesses u < g < v with

       B <= g-u <= F_k,       3(g-u) <= 2(g-L),
       B <= v-g <= F_k,       3(v-g) <= 2(R-g).

Count once per qualifying width, regardless of the number of choices.
**The total is O(n)**, even including multiple widths per occurrence.
The same result holds for integer H_k >= k with
sum (k+1)(H_k+1)/2^k finite.

## Mixed witnesses

If no deletion in [u,v] takes place through a later search, the later
row keys in (u,v) can only be earlier lower partners. For two row keys
this is the [two-guard lemma](scales.md). Here are details for targets.

In increasing run direction the paired list reads g1,p1,g2,p2,...
with a possible initial singleton and possible final incomplete pair.
The full hanging intervals end just before their p's and start just
after the previous p, or after the initial singleton for the first
pair if present, or at L for a paired root. Each contains exactly
one row key, its upper partner. Between successive intervals there is
just the separating lower partner. Reflect for decreasing runs.

If a left endpoint is a target, its entire interval stays frozen
through the later search, since its first deletion has not occurred.
Trim it to the separator on its right. If this reaches or passes the
other endpoint, the entire open interval is protected by freezing.
The same reasoning trims a right target on its left. An outer
boundary at which there is no lower partner poses no problem.
Beyond it there is at most a top singleton on that side, with no
further witness, so the singleton cannot be strictly inside (u,v).
For two disjoint target blocks the inward boundaries can coincide.
In all cases the trimmed boundaries strictly inside (u,v) that can
be visited are lower partners. Between distinct remaining row
boundaries apply the two-guard lemma. This proves the inclusion.

## Summation

Fix a width and an aligned cell [a,b] of B keys containing g. Both
witnesses are strictly outside this cell, so the full cell lies in
the output. At most two qualifying g's occur per cell per row.
Only the smallest and largest row keys there can pass test 1.

Read the qualifying rows for this cell chronologically. The outputs
containing it are nested, so both margins a-L and R-b decrease
weakly. For each margin m use the integer clock

    floor(log2(min(m,2F_k)^2)).

The pair of clocks has at most 4(H_k+1)+1 successive groups, by
monotonicity. In one group the next capped margin is greater than
1/sqrt(2) times the old one. In particular the next output still
contains the earlier witnesses, since

    a-u <= min(F_k, 2(a-L)/3),    v-b <= min(F_k, 2(R-b)/3).

These inequalities follow by subtracting the displacement from g
to the cell boundary. No deletion between the two rows, including
the next source itself, could have hit [u,v].

Within a group the next row in the cell therefore uses only earlier
lower partners. With m row keys in the cell, at most ceil(m/2) are
lower partners by alternation. Once there is just one key, it must
be upper to qualify, so the group ends. There are at most k+1 rows
per group. With at most n/B full cells the bound per width is

    2 (n/B) (k+1) (4(H_k+1)+1).

The sum converges after division by n, since the default summand
is O((k+1)^2/2^k + 1/(k+1)^2).

## Consequence for asymmetric records

Take a [class A](sharing.md) record with target y left of the aligned
block starting at a0, of width s. Write d = a0-y and t = g-y.
Here d > 2s and 2d <= a0-L. Hence t < 3d/2 and y-L >= d,
which gives 3t <= 2(g-L). The nearest left row key is below y.
Thus y supplies both the left gap and the left witness for every
width B <= t with F_k >= t.

For each right witness v satisfying 3(v-g) <= 2(R-g) write h = v-g.
If for even one such witness

    max(t,h) <= F_k,    k = floor(log2 min(t,h)),

the record is paid by the linear bound. Reflect for right targets.
Equivalently, for the remaining left-target records every such
right witness must satisfy the strict reverse inequality. This
includes the possibility of no such witness. For large t this
excludes all h in a wide interval, for example

    sqrt(t) <= h <= 2^(t^(1/3)),

since B >= sqrt(t)/2 and B/(1+log2 B)^3 eventually increases
and exceeds t^(1/3) throughout this range.

Let A0 count just A records passing this remaining obstruction.
The [shared budget](sharing.md) for individual rotations C becomes

    2(A0+S) <= C <= O(n) + 4(A0+S).

Bounding A0 and the sparse boundary groups S remains open here.
The argument gives no unconditional improvement over the proposed
[iterated-logarithm bound](level.md).

## Checks

Run python check_overlap.py with assertions enabled. It reads actual
output blocks and tests clocks, retention and contraction at all
eligible widths on 600 seeded histories. Four additional right
spines with a gap and two even-depth accesses exercise repetition
inside a group. These are finite checks without machine formalization
or a priority claim.
