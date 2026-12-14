# Counting all initial-run visits by first deletions of blocks

Consider an arbitrary n-key binary search tree and an arbitrary
permutation of the keys. Splay each requested key to the root of
its current component using standard bottom-up double steps and
a final single step if necessary. Remove the root and keep both
outputs separate. For this model of Lucas's split problem we obtain

    C = O(n log log n)

for the total number C of individual rotations as n grows. The
linear bound remains open here.

For background see [Pettie, p. 2](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf).
[Chmel et al., arXiv:2607.18498, Appendix D, Theorem 41](https://arxiv.org/pdf/2607.18498#page=68)
state an O(n log log n (log log log n)^2) split bound. The argument
below uses only elementary properties of the splits. It does not
use a competitive ratio or the [occupied-scale estimate](scales.md).
This is a proof proposal without external peer review or a priority
claim.

## Rows and the block estimate

For split key x, write down the starting nodes of the edges in the
initial straight run of its search. Stop before the first edge that
changes direction. A root search gives an empty row. An increasing
row consists entirely of keys below x, even if the search later
turns. Reflect for a decreasing row. Let L count all entries. The
[exterior estimate](rim.md) gives C <= 5n + 2L.

Fix any interval P of N original keys. Partition it into q nonempty
consecutive blocks B. For each x in P let h_x count distinct blocks
met by its row, ignoring entries outside P. We will show

    sum_{x in P} h_x <= 5N + 2q sum_B (1 + ceil(log2 |B|)).       (1)

We always use the actual history on all n keys. No projection of
the splay process onto P is assumed.

## The two guards

Recall the [guard observation](scales.md). Suppose a and b are two
row keys with a < b. Until any deletion in [a,b], a later search
outside [a,b] can visit in (a,b) only lower partners of double
steps from this row.

For completeness take an increasing row. Between successive row
keys the intervening keys form the left subtree of the latter key.
Each such subtree stays intact in the split. Each row node strictly
between the guards has a partner, as only the top node can be
unpaired. If it is the upper partner g, the right-right double
step hangs g below the lower partner with the two old left side
subtrees as its children. All keys of this hanging subtree are
strictly between a and b. Subsequent steps reattach it whole.
Searches outside the guards cannot enter a subtree contained
between them. This proves the observation.

## Epochs and singleton blocks

Group the splits in P by the set of blocks in which a deletion
has occurred **up to and including** the split. These sets grow by
inclusion. A first deletion in a previously untouched block starts
a new epoch. There are q epochs.

List the blocks met by one row in path order. Disregard the first
two and last two blocks of this list. Call each remaining block
occurrence internal. When there is an internal occurrence, take
one row key in the second block and one in the penultimate block
as guards. Every block between the guards, including their two
blocks, is untouched through this split. Indeed the first and last
met blocks contain keys still in one component. Any earlier deletion
in a strictly intermediate block would separate those keys.
Also x is strictly to one side of all row keys, so its block
cannot be strictly intermediate. The untouched blocks stay
untouched through every later split in this epoch. Any deletion
there would start a new epoch, including when that deletion is
the later split itself. Splits outside P cannot touch them either.

Within one epoch and one block B, consider just its internal
occurrences. If one visits m keys of B,
the next visits at most ceil(m/2) of them and no other keys of B.
The old keys in B form a consecutive segment of the search, so
at most that many are lower partners. Call an occurrence paid if
it visits at least two keys or visits just one upper partner.
There are at most ceil(log2 |B|) paid occurrences of the first
kind and at most one of the second, since a singleton upper
partner leaves no candidate for a later internal occurrence.

In any row, two consecutive internal blocks cannot both be unpaid.
They would give consecutive singleton lower partners, impossible
in the pairing from the bottom. Thus h_x <= 5 + twice the number
of paid occurrences on that row. Summing proves (1).

## Counting multiplicity

For a block B, the [outside-search bound](witness.md) gives

    sum_{x outside B} max(0, number of row keys in B - 3) <= 6|B|.

Here are the details for starting nodes. Track the union of the
two unsuccessful search paths to the gaps bounding B, counting
only keys in B. Its size starts at most |B| and can increase by
at most two per deletion in B. In fact by the [gap entry lemma](cut.md)
the only possible new node for a gap is the lower partner p in a
same-direction step whose upper partner y is the last common
node of the search and gap paths.

An outside deletion adds nothing to this union. For x to the
right, entry of p in B would require gap < y < p < x. This is
impossible for the right gap. For the left gap the old search to
the right gap already went through p. It followed the common
prefix to y by order, then went right to p. Reflect for x to
the left.

If the row has m positive visits in B and x is to its right,
these keys lie on the old right gap path in increasing order.
Omit the first. At most two of the remaining m-1 keys are not
in complete pairs within that segment. Each complete pair removes
its upper member from the union, since the hanging subtree lies
strictly between the preceding row key and the lower partner,
both in B. Thus the excess over three is at most twice the loss.
Telescoping gives the displayed bound.

Let X(P) count row entries v with x,v in P but in different
blocks. Each nonempty source-block incidence costs at most three
plus the excess in the outside-search bound. Consequently

    X(P) <= 6N + 3 sum_{x in P} h_x
         <= 21N + 6q^2 (1 + ceil(log2 N)).                       (2)

For N >= 8 take q = floor(N^(1/3)) and split P into blocks of
sizes differing by at most one. Then (2) is O(N). Recurse on
the blocks. For sufficiently large N the maximum child size is
at most N^(3/4), so the recursion has O(log log n) levels. The
intervals on a level are disjoint. At sizes below eight count
the remaining pairs directly, at most seven per source. Every
entry is counted once at the first partition separating it from
its source, or in a terminal interval. This proves the bound on
L and hence C. It covers all matching edges since each uses a
distinct starting node occurrence.

## Checks and limits

Run `python check_multi.py` alongside the earlier checkers.
The seeded tests cover 34,509 history/partition cases, including
proper subintervals. The checks are finite and do not formally verify
the proof. The O(N) allowance per interval can still accumulate
over the recursion depth. A linear total is not established.
