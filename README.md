# A finite separation for bottom-up splay splits

**Status.** The [upstream Lean results and their consequences](density.md) give linear total rotations and hence a linear bound for the interval deletion number H. Earlier estimates below are historical. The finite separation remains valid.

Consider the split operation discussed in the [literature on splaying](https://arxiv.org/abs/1511.03148).
Splay a selected key to the root, delete it, and keep the two resulting
trees separate. Count individual rotations. Use bottom-up double steps
while a grandparent exists, then a single step if needed.

Let F(n) maximize the cost of deleting all keys over all initial binary
search trees on n ordered keys and all split orders. Let E(n) impose
the additional restriction that the selected key must be an endpoint
of its current tree.

**Finite claim.** The first strict gap occurs at n=9, where F=21 and
E=20. Another occurs at n=12, where F=32 and E=31. This rules out
using exact equality of the two maxima as a general reduction.
It does not decide whether either function is linear, or address
deque operations with insertions. No priority claim is made.

A witness for 21 has preorder 0 1 2 3 4 5 7 6 8 on keys 0 through 8.
Split in order 8 7 6 1 0 2 3 5 4. The rotation counts are
7 3 3 4 0 1 2 1 0.

## Reproducible finite proof

For either rule, assign zero to the empty tree. For every eligible
node v take its depth plus the sum of the two values for its children
after splaying. Maximize these alternatives. This recurrence is exact
by induction on size. The first access pays one rotation per level,
and the two remaining trees can be optimized independently because
operations in one leave the other unchanged.

Enumerate all shapes by inserting the maximum at each position on
the right spine, moving the old subtree to its left. Removing the
maximum and promoting its left subtree uniquely recovers the parent
and insertion position. The checker verifies distinctness and the
Catalan count, then evaluates the recurrence in increasing size.
The table was produced separately by recursive root enumeration and
explicit rotations. Columns give size, number of shapes, F, E and the
number of shapes on which the two per-tree optima differ.

Run `python -I check.py` in this directory using Python 3.10 or later.
The computation checks all rows from 2 to 12. The empty tree and
singleton cost zero. This is exhaustive computation, without proof
assistant formalization.

## Limits of local potentials

[Descendant shapes and split potentials](local.md) gives a quadratic range obstruction for every fixed observation depth, even for nonlinear functions of all recorded shapes.

## Subtree sizes

[Sharp potential range for size information](sizes.md) proves an order N log N bound for unordered shape potentials and additive ordered child-size potentials.

## Direction changes across splits

[Charging turns](turns.md) bounds total rotations in terms of double steps with specified large side subtrees at any fixed size threshold.

## Initial straight runs

[Exterior accounting](rim.md) bounds all split rotations by twice the total initial straight-run length plus linear overhead, and filters the residual pairs by side size.

## Repeated exits

[Repeated exits and delayed visits](returns.md) gives the exact single-key maximum and a linear budget for short delays measured in the split recursion tree.

## Common next visits

[Two-target contraction](gap.md) bounds repeated co-occurrences with interior targets and gives a logarithmic example.

## Global counting across rows

[Repeated neighbors and absorbed separators](links.md) bounds total row length using distinct adjacent pairs or two downward paths in the deletion tree.

## Adjacency graph

[Incomparable targets](graph.md) gives two forests and three noncrossing layers, leaving a restricted comparable-edge count.

## Edge lifetimes

[A forest at every cut](live.md) proves a temporal exclusion for changes of both neighbors and isolates the remaining count across cuts.

## Simultaneous expiry

[Disjoint deletion paths](expiry.md) bounds the second moment of expiry counts and gives an unbounded single-deletion example.

## Shared weights

[An exact obstruction](weights.md) computes the optimal cost of covering expiry paths with several independent weight systems on a family of endpoint histories.

## Key cuts

[The gap path lemma](cut.md) bounds visits across a fixed cut and sums the resulting inequalities over all gaps.

## Changing key cuts

[The union potential](union.md) pays once for shared gap paths and bounds visits across regions by initial-run transitions and newly covered nodes.

## Optimal cut schedules

[Changing versus fixed cuts](policy.md) gives exact offline algorithms and a family separating the two minimum scores.

## Interval certificates

[Deletion and packing](dual.md) gives an integer dual for fixed cuts and constructs unbounded minimal conflicts.

## Chronological matching

[Matching and local visits](witness.md) bounds the interval deletion number via earlier splits and identifies a limitation of per-interval counting.

## Occupied distance scales

[Two guards and repeated scales](scales.md) bounds the number of source-scale pairs and excludes the full powers-of-two matching pattern.

## Total rotation bound

[Counting all initial-run visits by first deletions of blocks](multi.md) gives a proposed O(n log log n) bound for arbitrary full split histories.

## Across partition levels

[An iterated-logarithm bound](level.md) proposes O(n (1 + log* n)) total rotations using distances from output component boundaries.

## First visits across widths

[A shared linear budget](sharing.md) isolates two remaining counts and gives a family with unbounded sparse exceptions in one row.

## Single-trigger extremizers

[One-sided multiplicity](trigger.md) gives a sharp bound for asymmetric records with one trigger, including fixed raised thresholds.

## Common asymmetric targets

[Complete bipartite patterns](biclique.md) gives matching bounds on the number of keys needed for r sources to share t asymmetric targets.

## Changing witnesses

[A linear bound with mixed guards](overlap.md) sums over all widths and restricts the remaining asymmetric records.

## Nine upper keys

[Linear cuts and sparse pieces](jumps.md) bounds disjoint nine-key patterns across all scales without assuming boundary margins.

## Local rank compression

[Packing in fragment ranks](dynamics.md) extends the stronger cutoff to arbitrary subsequences and gives a bound in terms of distinct keys and omissions.

## Long visits

[Full-path distance bounds](extraction.md) give linear cost beyond every fixed positive power of the number of keys.

## Recursive distance bands

[An inverse-Ackermann bound](bands.md) proposes n times 2^O(alpha(n)) total rotations for all full bottom-up split histories.

## Shared far guards

[Reusing the far guard](fringe.md) proposes O(n (1+alpha(n)) 2^alpha(n)) rotations by separating the two boundary recurrences.

## Inherited external guards

[External guards](boundary.md) remove the extra inverse-Ackermann factor in the proposed bound, giving O(n 2^alpha(n)) rotations.

## Branching in ordinary refinements

[Branching order](branching.md) gives a binomial bound for selected row entries and a sharp single-row construction.
