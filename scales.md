# Occupied distance scales in actual split histories

Use full bottom-up splay splits ([Lucas's problem, Pettie p. 2](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf))
and any [chronological matching](witness.md). Project its pairs
to arcs x to y on the keys. For each x count the distinct integers

    floor(log2 |x-y|)

over its outgoing arcs. The sum of these counts is O(n log* n)
as n grows, where log* counts repeated binary logarithms down to
at most one. In particular this bounds the number of arcs whose
lengths are powers of two. We also give an explicit forbidden
pattern on 1,032 keys. The proof uses the actual changes of the
tree, beyond ancestry and the interval inequality of the previous
note. It does not bound the number of arcs within one scale.

## Two guards

Take two keys a < b on the initial straight run at x, with x
outside [a,b]. Until a key in [a,b] is deleted, every later
search outside that interval can visit in (a,b) only lower
partners of double steps on the old run.

Indeed reflect to an increasing run. Between consecutive run
nodes from a to b, the intervening keys form the left subtree
of the latter node. Such a subtree remains intact through the
split. Every run node g strictly between the guards is paired,
since only the root can be unpaired. If upper, its lower partner
p is at most b and both search edges point right since x > b.
The new subtree at g consists of g and the two old left side
subtrees at g and p. All its keys are strictly between the guards.
Every such subtree stays untouched by searches outside [a,b],
as in the [first-visit argument](returns.md). This proves the
claim even for later searches that turn.

Let B be a key interval strictly between the guards. If the run
visits m nodes of B, the next eligible search visits at most
ceil(m/2) nodes of B by alternation of the partners. We may
choose different guards for successive applications provided
their closed intervals stay free of deletions up to the next
search. In particular, if B has size b0 and each selected run
visits at least two nodes of B, there are at most ceil(log2 b0)
such runs when these conditions hold between successive runs.

## How matching arcs supply guards

Each outgoing destination y lies at a gap of a distinct run edge.
All destinations are on the same side of x since we omit the
last edge. Between any two ordered destinations, including the
endpoints, there is a run key. Three destinations supply two
distinct such keys. This follows by ordering their disjoint edge
intervals along the run. It holds also under reflection, where
the gap before a destination becomes the gap after it.

For example suppose every x from 1024 through 1031 has all
eight destinations x-2^i for i from 3 through 10. Every such
search starts in a component containing W = [512,1023], since
its farthest destination is below 512. Thus no key of W is
deleted through the last of these searches. In increasing order
of distance, the first two destinations give a guard in W above
B = [896,1007], the next three give two keys in B, and the sixth
and seventh give a guard in W below B. But seven halvings with
rounding up take 112 to one. Eight such sources are impossible,
in any order. This excludes the full powers-of-two example of
the previous note for n >= 1032.

## Counting scale tuples

Work with sources pointing left, and reflect for the other side.
For each source divide its occupied exponents by residue modulo
three. Within each residue sort them and take disjoint consecutive
groups of eight, leaving at most seven unused. Fix an eight-tuple

    k = e1 < e2 < ... < e8 = j

with successive differences at least three. Partition the source
keys into consecutive batches [s,s+2^k) starting at multiples of
2^k. In one batch the tuple occurs at most j times.

To see this choose one destination y_i per exponent at each
participating source. All y_i for i <= 7 lie in the integer range
W = [s-2^(j-1),s), while y_8 lies strictly below W. Indeed

    s-2^(e_i+1) < y_i <= s+2^k-1-2^e_i.

Consequently W is intact through the last participating split.
Use the common half-open interval

    B = [s-2^(e5+1), s-2^(e2+1)).

The spacing of the exponents puts y_1,y_2 above or at the upper
endpoint, y_3,y_4,y_5 inside, and y_6,y_7 strictly below the
lower endpoint. Thus we have two guards and two interior visits
as before. Since |B| <= 2^j the batch bound follows.

Call a tuple short if j <= 2^(k/10). With k fixed there are at
most (2^(k/10))^7 choices of the other exponents. Each occurs
at most 2n j / 2^k times by the batch bound and 2^k <= n.
Summing over k costs at most

    2n sum_{k>=0} 2^(-k/5) = O(n).

For the remaining tuples at a fixed source and residue, successive
starting exponents satisfy k_next > 2^(k/10), even if short tuples
intervene. There are at most 100 starts below 100. For k >= 100,
2^(k/10) >= 10k, so two steps increase k to more than 2^k.
All starts are at most log2 n, giving O(log* n) remaining tuples
per source. Including the unused exponents proves the claim.

## Scope and checks

The estimate leaves both sparse sequences of very widely spaced
scales and multiplicity within scales unresolved. It does not
prove a linear matching bound or Lucas's conjecture.

Run `python check_scales.py` with the preceding checkers.
It compares 260,708 protected guard intervals across 7,081
histories and checks the numerical eight-source exclusion.
These tests are finite. No proof assistant formalization or
priority claim is made.
