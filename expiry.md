# Packing the edges that expire at one deletion

Use a full history of n bottom-up splay splits, deleting each splayed
root without joining its outputs ([Lucas's problem, Pettie p. 2](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf)).
Use the [full rows](links.md) and [edge lifetimes](live.md).
Let D be the sum of depths in the deletion tree, with root depth zero.
Write t(v) for the deletion time of key v.

Take any subset H of distinct comparable adjacencies. First restrict
to one direction, say edges (a,b) with a < b and a a strict ancestor
of b in the deletion tree. Each expires at t(a). Put m(a) equal to
the number expiring there in this direction. Then

    sum_a binom(m(a),2) <= D.                               (1)

The reflected direction has its own budget D. We prove a local version
by packing disjoint time intervals for each b, then give examples
where no constant bound on m(a) is possible.

## Disjoint intervals for a fixed descendant

For each a list its neighbors b_1,...,b_m by increasing first row
time s_1,...,s_m. All neighbors survive a. They increase in key order
by the [change lemma](live.md). Give b_i for i < m the interval

    [s_(i+1), t(a)).

For fixed b these intervals from different a are disjoint. To see
this, consider (a,b) before (d,b) in first row order. Let j be the
first row of (d,b) and i the first row of the next edge at a.
Both intervals under consideration exist. By the two-later-edges
lemma, i and j differ. If i < j then t(a) <= j because the next
edge at a expires at t(a). If j < i then t(d) <= i because (d,b)
expires at t(d). In either case one interval ends before or at the
start of the other. This argument works even if other components
are processed between the rows.

## Packing paths

For the interval assigned to b_i let x be the split key at s_(i+1).
It is a strict ancestor of a since a is a target at that split.
Take the path from x inclusive down to a exclusive. Its nodes all
lie in the assigned time interval and are strict ancestors of b_i.
The path includes all m-i source keys at s_(i+1),...,s_m, since
they are ancestors of a ordered by deletion time.

Thus for each b the paths assigned to it are vertex-disjoint.
For any nonnegative node weights w, their total weight over all b
is at most

    sum_x w(x) * |{b appearing as a descendant endpoint in H
                      and strictly below x}|.

Here H is restricted to the chosen direction. Taking unit weights
gives (1) by summing m-i. In particular, one can restrict the
budget to just the ancestors of the descendant endpoints used.

## Consequences and limits

Let Q count all distinct comparable adjacencies in both directions.
The 2n counts m sum to Q and their squares sum to at most Q+4D.
By Cauchy-Schwarz,

    Q <= n + sqrt(n^2 + 8nD).

Adding at most 2n incomparable edges and applying the
[rotation bound](graph.md) gives

    C <= 37n + 8 sqrt(n^2 + 8nD).

This depth-dependent estimate can be weak on tall trees. It does
not settle the linear bound. An alternative consequence is that
edges in direction groups of size at least h > 1 total at most
4D/(h-1), by (1).

For unbounded simultaneous expiry take the increasing right chain
on n >= 6 times 2^r - 3 keys and repeatedly delete maxima. By the
[surviving spine segment](gap.md), at least three targets occur
in all first r rows. Choose the middle of three such targets as a.
It has a left neighbor in every one of those rows. Each block ends
at its target since its maximum is deleted first. Thus the block
for a can grow only to the left and its left separator strictly
decreases. A repeated adjacency would require the same separator
by the [consecutive block lemma](links.md). The r left neighbors
are therefore distinct. They all survive a, and all r edges expire
at its deletion. This example rules out a constant per-deletion
bound even on endpoint histories.

Run `python check_expiry.py` beside the previous checkers. It tests
26,139 histories, including one order per shape through size 10,
seeded chain orders and six decreasing orders. The sum of the
binomial counts was 12,390 against 104,622 occupied path positions,
with maximum group size eight. The checker tests individual path
positions for collisions. These are finite checks without proof
assistant formalization. No priority claim is made.
