# Contraction between two next-visit targets

Use bottom-up splay splits and a full deletion history. See
[Pettie, p. 2](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf)
for Lucas's split conjecture. Label the initial keys by consecutive
integers. At each split take all pairs E in the
[initial straight run](rim.md), without a size filter.

For each pair (g,p) mark the subtree hanging at g just after the
split and record the key deleted at the next search visiting g.
This is the first deleted key in the marked subtree, which stays
intact until that search. The marks made at one split are disjoint,
as shown in [Repeated exits](returns.md). Sort these distinct target
keys into a row.

## Contraction

Fix two keys y<z. Read just the rows containing both, in time order.
Write m_i for the number of targets strictly between them in the
i-th such row, starting at i=1. Then

    2m_1+2 <= z-y,                 2m_(i+1) <= m_i.

There are at most floor(log_2(z-y)) rows with a positive interior
count. The sum of all interior counts is at most 2m_1 <= z-y-2
whenever a common row exists. If r rows share t>=3 target keys,
the two extreme shared keys are separated by at least 2^r (t-2)+2
in original rank. Indeed the last selected row has at least t-2
interior targets and each earlier selected row has at least twice
as many as its successor. Use full rows when measuring m_i.

### Separators at one split

By reflection take a rightward initial run. Its paired ancestors
occur in increasing order g_1,p_1,g_2,p_2,..., possibly after a
single top ancestor. After the split the p nodes are consecutive
on the right spine of the smaller-key output, each with its own
g hanging on the left. Thus the target of pair j is smaller than
p_j and larger than p_(j-1) if present. The order of pairs agrees
with the row. If endpoints y,z correspond to pairs a,c, there are
m=c-a-1 interior targets. The following 2m+1 distinct keys lie
strictly between y and z:

    p_a, g_(a+1), p_(a+1), ..., g_(c-1), p_(c-1).

For m=0 this list consists just of p_a. This gives the initial bound.

### What can survive to a later common row?

Freeze the two hanging subtrees containing y and z at this split.
Both stay intact through the next common source split because its
two targets are still future deletions. No intervening split deletes
a key between y and z, since that would separate them permanently.

Among keys strictly between y and z and outside both frozen subtrees,
track those ancestral to y or z. Immediately after this split the
set consists exactly of p_a through p_(c-1), hence has size m+1.
The path between the hanging subtrees follows that spine segment
and p_c is larger than z. Ancestors above p_a are smaller than y
since the subtree at g_a lies to their right.

This set can only shrink. In an intervening search to the right of z,
every visited key strictly between y and z was already ancestral to
z before the search. Indeed after the paths to z and to the searched
key diverge, the rest of the search is above z in key order. The
left case is symmetric. An unvisited node cannot acquire descendants
since off-path subtrees are moved intact. The argument allows changes
of direction and operations in other components.

At the next common source the searched key is again outside [y,z].
All 2m_next+1 intervening keys in its separator list are visited,
and hence outside the frozen subtrees and already in the tracked set.
Thus 2m_next+1 <= m+1, proving the claim.

## Logarithmically many common rows are possible

Start with an increasing right chain on n keys and always split the
maximum. The target for any pair (g,p) is p-1. Indeed g hangs directly
to the left of p and the next deletion in that subtree is its maximum.
The remaining keys still form an initial interval.

Track a contiguous segment of s nodes on the current right spine.
At most the last node is the accessed maximum. Of the remaining
segment at most one node at each end fails to be in a pair wholly
inside the segment. The lower members p of those pairs form a
contiguous segment on the next spine of length at least (s-3)/2.
This follows from the two rotations per pair. Additional nodes can
join the far end from the deleted maximum's left subtree, so we
make no nesting claim about the complete rows.

Starting with the whole chain, after r steps the tracked segment
has length at least (n+3)/2^r - 3. Each surviving key was a lower
member in every one of those r steps. For n>=6 times 2^r - 3
at least three survive, so their predecessors occur in all r rows.
This gives order log n common rows with a positive interior count
for some endpoint pair.

## Verification and limitation

Run `python check_gap.py` beside the previous Python checkers.
The program builds rows by observing actual searches instead of
computing the separator sets. It checks 21752 histories, including
19458 consecutive common-row comparisons, then tests common
intersections on chains up to 513 keys. The argument has no proof
assistant formalization. No historical priority is claimed.

This controls a fixed pair of targets, including arbitrarily delayed
visits. It does not sum costs over changing endpoint pairs. The
contraction imposes no further restriction once the interior count
is zero. A linear bound on the total number of charges remains open.
