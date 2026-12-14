# One potential for a changing family of key cuts

Use full bottom-up splay splits as in [Pettie, p. 2](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf).
The [single-cut estimate](cut.md) pays separately for each gap.
Here all selected gaps share a potential. In particular the number
of gaps can grow with n.

Select any subset of the n+1 external gaps, routed to the outputs
as in the single-cut argument. Mark each node on at least one
selected gap path. Count a marked node once if exterior (on an
all-left or all-right path from its component root), twice otherwise.
Write Phi for this sum over the forest.

For a split at x write K for the number of marked nodes visited,
including x if marked. The gaps divide the keys into contiguous
regions. Let d count the distinct regions met by the initial
straight run, including its starting and ending nodes. A root
access has d = 1. Neither the number of regions visited after
the first turn nor the total number of selected gaps enters the
following bound.

**Union lemma.** During one split with selection held fixed, at
most one unmarked node becomes marked, and

    K + 2 change(Phi) <= 4d + 8.                            (1)

Every visited key in a different region from x is marked. Indeed
its pre-split subtree contains x and hence a separating gap.

## Proof

Marks on a search form a prefix. Unvisited subtrees retain their
gap slots. By the [entry argument](cut.md) any new node on a
particular gap path must be the lower partner of the last common
node of that gap search and the split search. If newly marked,
this partner immediately follows the marked prefix. This gives
one possible entry across the entire union.

Pair strict ancestors from the bottom. Let P count pairs (g,p)
with both nodes marked, g above p. Then K <= 2P+2, allowing one
unpaired root and either the target or a partially marked pair.
For a fully marked pair charge one plus its own change in Phi.
Use the [exterior facts](rim.md). The lower partner ends exterior,
both end exterior for a zig-zag, and an unvisited exterior node
stays exterior.

* If g starts interior both weights start at two and end with sum
  at most three. The charge is nonpositive.
* If the pair straddles the first turn, the charge is at most one.
  Indeed either p starts interior or the pair is a zig-zag. There
  is at most one such pair.
* Otherwise with g initially exterior both edges follow the initial
  run. For a rightward run the double rotation hangs g to the left
  of p, with the two old left side subtrees as its children.
  If neither side slot contains a selected gap then g loses its
  mark and the charge is nonpositive. In the remaining case the
  charge is at most two. Reflect for a leftward run.

There are at most d pairs in this last case with a selected side
gap. Along the increasing run the left side slots of successive
nodes cover the intervals between consecutive run keys, except
for the first slot extending below the root. At most d-1 such
internal intervals contain selected gaps. Even an empty child slot
counts if its external gap is selected. The decreasing case is
symmetric.

The partially marked pair, if present, adds at most two to Phi.
Its upper node can gain at most one and the lower node ends
exterior. No other unmarked node can enter. The deleted target
and an unpaired root cannot increase the potential. Therefore
P + change(Phi) <= 2d + 1 + 2, proving (1).

## Reusing the union across operations

Allow the selected set to change before each split, starting empty.
Let A be the total weight of nodes newly covered by these selection
changes only. Removing gaps is free. Adding a gap whose entire
route is already covered is also free. For a fixed selection A
is at most 2n. Write R = sum(d-1). Telescoping gives

    sum K <= 12n + 4R + 2A.                                (2)

Thus all cross-region visits together have this bound. Even with
many regions it suffices for these visits that R and A be linear.

For a reduction of the full problem let U count unmarked strict
ancestors on initial straight runs only, counting the starting
node of each run edge. If L is total initial-run length then
L <= sum K + U. By [exterior accounting](rim.md), individual
rotations satisfy

    C <= 5n + 2L <= 29n + 8R + 4A + 2U.

For example with a fixed partition into regions of size at most b,
U <= (b-1)n since an unmarked visited node shares x's region.
This localizes the unresolved cost to transitions on initial runs
in that case. A schedule keeping all three quantities A,R,U linear
for arbitrary histories would suffice. No such construction is
proved here. Selecting every gap permits R = L, and selecting none
gives U = L.

Run `python check_union.py` alongside the previous checkers.
The program tests every subset of gaps, shape and split key through
seven keys (885,652 cases), checking the entry claim and (1).
These finite tests are not a formal proof. No priority claim is made.
