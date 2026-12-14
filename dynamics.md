# Packing in the ranks of a fragment family

Use the full bottom-up splay split history of [Lucas's problem](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf)
(Pettie, p. 2). Splay each requested key, remove the root and never
join the outputs. The [nine-key bound](jumps.md) used the original
ranks and a smaller cutoff for arbitrary subsequences. Here we obtain
the consecutive cutoff for arbitrary subsequences, with a bound local
to the keys used. A logarithmic penalty permits holes in the fragments.

## Statement

Take the starting keys of the edges in the initial straight run of
each search. Pair strict ancestors from the bottom of the full path.
Sort the upper keys of pairs wholly in the run by key value. In each
such upper list choose any family of subsequences with disjoint closed
spans. Call these fragments. Count as Z the omitted upper occurrences
strictly inside their respective spans. Skips between fragments are free.

Let S be any set containing all chosen keys, m = |S| > 0. Use ranks
0 through m-1 in S. At each integer k >= 0 set

    B = 2^k,    H = k+7+ceil(B/(k+1)^2),    F = 2^H.

A packet consists of any nine entries in a fragment with successive
rank gaps at least B and rank span at most F. Select packets with
disjoint closed spans per row per k. The total over all rows and k is

    O(m (1 + log2(1 + Z/m))).

For contiguous fragments this is O(m), even if the original tree
is much larger or the fragments come from many different searches.
Using all upper lists gives O(n) at the stronger cutoff. In particular
the result does not require the nine entries to be consecutive.

## A finite self-bound

At each width in each fragment choose a packet of least right endpoint,
mark that occurrence and discard every span containing it. Repeat.
Surviving candidates lie strictly to its right. The chosen spans are
disjoint and the marks hit every candidate at this width, so this
packing dominates any other in cardinality. Write P_k for the number
chosen at k, P for their sum, M for the number of distinct marked
occurrences after taking the union across widths. Thus M <= P.
All quantities are finite before applying any estimate.

Cut the fragments at the marks. In any unmarked piece and rank
interval of span at most F, the entries are covered by eight intervals
of B consecutive ranks. Otherwise repeatedly covering from the
smallest uncovered key to B-1 ranks further right supplies a ninth
start and an unhit packet. Apply this twice. At the second application
choose j = ceil(2 log2(k+2)). Then H_j >= k for all sufficiently large
k since 2^j/(j+1)^2 grows at least as fast as a constant times
k^2/log^2 k. Each B-interval can thus be covered on its occupied
ranks by eight intervals of 2^j ranks. With a larger absolute constant
for the finite initial range, a piece has at most

    O((k+2)^2)

entries in any interval of span at most F. This argument has not
yet bounded the number of marks.

## Clocks in S and contraction in the original tree

Use the first and last S ranks in the output containing the run as
L,R. They exist in a participating row. The [center argument](jumps.md)
is purely numerical and applies in these ranks. It gives three packet
keys u < g < v. Each side is good when its guard distance from g
is at most two thirds of the corresponding distance to L or R.
Both sides are good, or one is good and the other is a nearer guard
with at least B ranks of slack to its output boundary.

Let D = 2^q be the largest power of two at most min(g-u,v-g).
For fixed k, q, aligned cell [a,b] of D ranks containing g, and
choice of good or exceptional sides, use the two clocks of the
nine-key proof. For a margin r = a-L or R-b use

    floor(log2(min(r,2F)^2))  on a good side,
    floor(min(r,2D)/B)        on the exceptional side.

The outputs containing this cell are nested. Within a constant
clock group each next output contains both old guards. Indeed on
a good side the needed margin is at most two thirds of the capped
old margin and the retained fraction exceeds 1/sqrt(2). On the
exceptional side the needed margin is less than 2D, with B slack
when uncapped. A capped clock stays capped within its group.
There is at most one occurrence per row in this class. Summing
monotone clock changes bounds the number G_k of nonempty groups by

    O(sum_{q=k}^H (m/2^q)(H+1+2^q/B))
      = O(m(H+1)/B) = O(m/(k+1)^2).

Write s_i for the original key of rank i. Count all initial-run
entries in the original interval [s_a,s_b], including keys outside
S. No deletion can have occurred in the closed original guard interval
through the next participating search, since the output still contains
both guards. The [two-guard lemma](scales.md) therefore allows only
old lower partners in the next cell visit. Alternation gives at most
ceil(h/2) entries after h. A singleton ends the group because g is
upper. Thus a group starting with h entries lasts at most
1+ceil(log2 h) occurrences. No splay process on S is assumed.

## Charging the first visit

For each group i at k, let z_i count marked and omitted upper
occurrences in its first cell visit. The cell is strictly inside
the chosen guards and inside the fragment span. All other upper
entries there come from at most z_i+1 unmarked pieces. By the
two covers there are O((1+z_i)(k+2)^2) upper entries in total.
The full run in this cell has at most twice as many entries plus
one by alternation between the guards. Its logarithm costs

    O(log2(k+2) + log2(1+z_i)).

At fixed k these first cells lie in disjoint chosen packet spans
on each row. Consequently sum_i z_i <= M+Z at that k, even if
the same occurrence pays again at a different k. Concavity gives

    P_k <= O(G_k log2(k+2) + G_k log2(1+(M+Z)/G_k)).

Empty groups contribute zero. The function x log2(1+A/x) increases
for A >= 0. Substitute the upper bound on G_k and use
1+t(k+1)^2 <= (1+t)(k+1)^2 for t >= 0. Summing the convergent
series with terms log2(k+2)/(k+1)^2 yields

    P <= O(m (1 + log2(1+(P+Z)/m))).

For t = P/m and z = Z/m, split the logarithm using
1+t+z <= (1+t)(1+z). The term C log2(1+t) is at most t/2
above an absolute threshold, proving the stated bound in both
ranges.

## Scope and checks

The cuts give simultaneous eight-interval covers in the new ranks.
The number of pieces is at most the input fragment count plus M.
The result bounds packets and cuts, not the sum of piece lengths.
That sum for the full upper lists still needs a linear bound to
settle the split conjecture by [exterior accounting](rim.md).

Run python check_dynamics.py with assertions enabled. It checks
compressed clocks against actual searches, first-cell charges,
guard survival and repeated contraction. The examples include
contiguous sublists, internal omissions and reflected boundary
cases. The calculations are finite checks without proof assistant
formalization or a claim of priority.
