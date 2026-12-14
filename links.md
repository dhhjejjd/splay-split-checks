# Repeated neighbors and absorbed separators

For Lucas's split problem (see [Pettie, p. 2](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf)),
use the full next-visit rows of [Two-target contraction](gap.md).
This note counts across changing target pairs, including those with
zero intervening targets. Assume a full deletion history on n keys
labeled by consecutive integers. Let E be the total row length and
C the total number of individual rotations. By [exterior accounting](rim.md),

    2E <= C <= 5n + 4E.

The deletion tree has the first deleted key at its root, and the
two output histories recursively give its left and right subtrees.
Write d(y) for depth and s(y) for subtree size in this tree.

## Two global bounds

Let M count the distinct unordered pairs of consecutive targets
in rows, disregarding multiplicity. Then

    M <= E <= 2M + 2n,                                      (1)
    E <= 3n + sum_y min(d(y), s(y)-1).                        (2)

There is also an injective accounting by two consecutive downward
paths in the deletion tree. Except for at most 3n entries, each
occurrence has a triple (x,y,p) of strict ancestor, target, strict
descendant, with no repeated (x,y) or (y,p). If R_k counts triples
with both distances greater than k, then

    R_k <= E <= (3+2k)n + R_k.                               (3)

In particular C <= (17+8k)n + 4R_k. No linear bound on R_k or M
is proved here. The sum in (2) can be quadratic on a path.

## Consecutive blocks

At a source split x, take the double rotations whose two edges are
within the initial straight run of the search. For a rightward run
each upper ancestor hangs to the left of its lower partner after the
split. The lower partners are consecutive on the right spine of the
smaller output. For a leftward run reflect the picture. The key sets
of these hanging subtrees are disjoint intervals called blocks.
Each block contributes the first key y deleted in it, its target.
The row lists those keys in increasing order.

Two consecutive blocks are separated by exactly one key p. Indeed
in the rightward picture one is the entire left subtree of p and
the next is the entire left subtree of its right child. No deleted
key lies between them since any earlier deletion there would have
separated the current component. This description requires full rows.

Each block remains an intact subtree until its target is deleted,
by [the first-visit argument](returns.md). At any later occurrence
of y its new block strictly contains its earlier one. Both subtrees
contain y, hence are nested, and the new root was visited at the
later source split while the old block was untouched. This rules
out equality and containment in the other direction.

## Repetition forms a matching within each row

For adjacent targets y,z with separator p, suppose both occur
together again. The new blocks contain their respective old blocks
and are disjoint. They still require a separating key, so p is
the unique separator again and neither can absorb it. No third
target can now intervene. This is also the zero-interior case of
the earlier contraction.

Suppose both edges of three consecutive targets u,y,z recur, even
at different later times. At the first later occurrence of y its
block must strictly grow. It must take at least one of the two
immediately neighboring separators. Since all later blocks for y
contain this enlarged block, at least one proposed recurrence is
impossible. Hence edges occurring again form a matching in that row.

In a row of length l>=1 at most floor(l/2) of its l-1 edges recur.
If f edges have their last occurrence here, l<=2f+2. Summing counts
each distinct edge exactly once among the last occurrences and
proves (1).

## Charging the two paths

Drop the two ends of each row and the final occurrence of each
target, losing at most 3n entries. For a remaining occurrence of y
in the row of x, compare its block with the next block for y.
Choose the left separator if absorbed, otherwise the right one.
At least one is absorbed by strict growth. Denote it by p.

The source x is a strict ancestor of y since y lies in one of its
output components. The enlarged block contains p and y and is
untouched until y is deleted. Consequently p lies in the same
component at that deletion and is a strict descendant of y.
The pair (x,y) cannot repeat since each row has distinct targets.
The pair (y,p) cannot repeat either, since every subsequent block
for y already contains p. Thus at fixed y there are at most d(y)
incoming choices and s(y)-1 outgoing choices. This proves (2).

At most kn triples have first distance at most k, by counting
ancestors of y. At most kn have second distance at most k, by
counting ancestors of p. This proves (3) without summing over
all possible endpoint pairs.

## Checks and limits

Run `python check_links.py` alongside the preceding checkers.
It reads the hanging blocks from output spines, compares their
targets with next visits, tests the matching property and checks
the ancestor charges. The seeded run covers 21661 histories, with
704 edges seen again and 6213 charged entries. These finite checks
are not a formalization. We make no priority claim. The remaining
problem is to bound distinct adjacencies or the triples with two
long paths, even when endpoints change across many rows.
