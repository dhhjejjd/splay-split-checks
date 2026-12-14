# An inverse-Ackermann bound for full bottom-up splits

For any initial binary search tree on n keys and any permutation,
splay each requested key to the root of its current component by
bottom-up double steps and a possible final single step. Remove
the root and leave the two outputs separate. The proposed bound
on the total number C of individual rotations is

    C <= n 2^O(alpha(n)).

This improves the [iterated-logarithm argument](level.md) in these
notes. It still leaves an unbounded factor in Lucas's split problem.
For background see [Pettie, p. 2](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf)
and [Chmel et al., Appendix D](https://arxiv.org/abs/2607.18498).
No competitive-ratio theorem is used. This is a proof proposal
without external peer review, machine formalization or a priority claim.

## Rows and protection

Label keys by ranks 0 through n-1. For each search take as its row
the starting nodes of the edges in the initial straight run, excluding
the endpoint. Pair strict ancestors from the bottom of the full search.
An upper key is the higher ancestor of a pair wholly in the row.
Let E count these pairs and T count all row entries. We use

    T <= 2E+2n,      2E <= C <= 5n+4E.

The first inequality drops at most one ancestor at either end.
For the last see [exterior accounting](rim.md). A double step
starting at an interior ancestor removes at least one interior
node, while an initial-run pair can add at most one. There is
at most one pair straddling the first turn per search.

Write [L,R] for the output containing a nonempty row, after the
split. For row key g put d(g) = min(g-L,R-g) and assign it to
a nearer end, breaking ties to the left. Use that row's output
throughout. In a row each side is contiguous and d is monotone
on it.

Here is the counting rule from [two guards](scales.md). Suppose
a fixed integer interval lies strictly between two row keys.
If a later output contains both old guards, no intervening
deletion through that later search has hit the closed interval
between them. The later row inside the fixed interval can use
only earlier lower partners. Indeed the gaps between consecutive
run keys were off-path subtrees. Each interior upper partner is
hung with its two adjacent off-path subtrees under its lower
partner. These subtrees stay unchanged until a deletion in them.

In a chronological group of occurrences let the fixed interval
contain at least one upper key per occurrence. Require the two
guards at each occurrence to survive into the next output.
The guards can change. If there are h full row entries in the
interval, the next count is at most ceil(h/2) by alternation.
A singleton is upper and ends the group. Thus a group starting
at h lasts at most 1+ceil(log2 h) <= 3 sqrt(h). For p groups with
sum of first counts at most M this gives at most 3 sqrt(p M)
occurrences by Cauchy-Schwarz. All counts here include lower
partners even though only upper keys certify occurrences.

## Reach and the inductive statement

For dyadic B >= 1 define f(B) = 2^floor((log2 B)/16) and

    G_0(B) = 8 B 2^floor((log2 B)/8),
    G_{a+1}(B) = G_a iterated 8 f(B) times starting at B.

All widths are dyadic. The functions are increasing and at least
double their input. The proof also allows any dyadic base reach
between 2B and G_0(B) and any iteration count from 1 to 8 f(B),
for the contact bound (1). The inversion below uses the displayed
full reaches.

At rank a take r fragments, each a consecutive part of a row
on a single nearer side. Within a row the fragments are disjoint.
Suppose all fragment entries satisfy

    B <= d(g) < G_a(B).

Let M be their total number of entries. Count, separately for
each fragment, the aligned cells of B consecutive ranks containing
an upper key of that fragment. Alignment always uses the original
rank zero. For an absolute K we claim the count is at most

    K^(a+1) (r + sqrt(n M / sqrt(B))).                     (1)

Empty families need no estimate. Otherwise n >= B. There is no
assumption on the number of sources outside the fragments.
The only property of distance needed for retaining a cell is that
an output with a key of margin at least B contains its entire B-cell.

## Base case

In each fragment order the hit cells and set aside the first
and last. For each other cell group by the triple consisting
of its predecessor, itself and its successor in this list.
The two outside cells supply guards. They are contained in every
participating output. The fixed interval is the middle cell.
A triple occurs at most once per row because the fragment spans
are disjoint and each such span contains the whole middle cell.

There are O((n/B)(G_0(B)/B)^2) = O(n/B^(3/4)) possible triples,
since a fragment on one side has span at most the base reach.
The first counts sum to at most M, since the middle cells are
disjoint in a fragment and inside its span. The counting rule
and at most 2r set-aside hits give (1).

## Subdivision by distance

At rank a+1 put J = 8 f(B), W_0 = B and W_{i+1} = G_a(W_i)
for 0 <= i < J. Split each fragment by the distance bands
[W_i,W_{i+1}). Keep only bands containing an upper key of that fragment.
These bands give r' nonempty subfragments.
We first show

    r' <= 6r + O(sqrt(n M / sqrt(B))).                      (2)

Use coordinates increasing away from the nearer end, reflecting
ranks by z -> n-1-z on the right. In these coordinates the end
is the left endpoint A of the output. Group anchors A into bins
[s,s+B) with s a multiple of B. Separately by parity of the band
index, sort the occupied indices of each fragment and take disjoint
consecutive fours, leaving at most three per parity.

Fix side, bin and a four i < j < k < l. Use the fixed interval

    [s+W_j, s+W_k-1].

An entry of band i is strictly below this interval, every entry
of band j is in it, and band k is strictly above it. Indeed
successive selected indices differ by at least two and
W_{h+2} >= W_{h+1}+B. The first and third bands supply guards.
The earlier first guard is at least s+B, above every next anchor
in the bin. The next fourth band reaches at least s+W_l,
beyond every old third guard. Thus both guards survive.

The second band supplies an upper key by the retention rule.
Discarded bands contribute no cell to (1), but their row entries
are still included in the first counts when inside a fixed interval.

The number of groups is O((n/B) J^4) = O(n/B^(3/4)). Each
occurrence has the fixed interval within its fragment span.
For one parity the intervals of successive fours are disjoint
in each fragment. Across both parities the sum of first counts
is at most **2M**. The counting rule proves (2), including the
four subfragments per complete tuple.

## Coarse cells and refinement

Let M_i and r_i be the mass and count of retained subfragments
in band i. Apply (1) at rank a with width W_i. The total number
Q of coarse hits, summed over these subfragments, satisfies

    Q <= K^(a+1) (r' + sum_i sqrt(n M_i / sqrt(W_i)))
      <= K^(a+1) (r' + O(sqrt(n M / sqrt(B)))).

Indeed sum M_i <= M and sum 1/sqrt(W_i) = O(1/sqrt(B)) by
doubling. This step does not multiply the mass term by J.

Within each coarse hit order the fine B-cells hit by upper keys
of that subfragment. Set aside the first and last. For an internal
fine cell take guards from the two extremes. Group by band i and
fine cell alone. Its W_i-cell is determined by alignment, and
every participating output contains this whole coarse cell
because the nearer distance is at least W_i. Thus old guards
survive. The full internal fine cell lies inside its subfragment,
so each group occurs at most once per row. The sum of first
counts is at most M. There are O(J n/B) = O(n/B^(15/16))
groups. The fine count is at most

    2Q + O(sqrt(n M / sqrt(B))).

This also bounds the original fragment count of hit cells,
since dividing a fragment may count a cell more than once.
Combining with (2) proves (1) after choosing a fixed sufficiently
large K. All constants in the step are independent of a.

## Inverting the hierarchy

Define A_0(x)=2x and A_{a+1}(x) by iterating A_a exactly x times
at x. Use alpha(n) = min{a >= 0 : A_a(2) >= n}. For B >= 2^128,
f(G_0(B)) >= 2 f(B), so by monotonicity and induction

    f(G_a(B)) >= A_a(f(B)).

Each step has at least f(B) iterations. Also G_2(1) >= 2^128:
G_1 multiplies by at least 8^8, and G_2 applies it eight times.
Since G_{a+1}(1) >= G_a(G_a(1)) and G_a(1) is nondecreasing
in a, induction gives G_{a+2}(1) >= G_a(2^128). Thus rank
a = alpha(n)+2 has G_a(1) >= n. With the diagonal convention
min{j >= 1 : A_j(j) >= n}, one extra rank suffices because
A_{j+1}(2) = A_j(A_j(2)) >= A_j(j).

Use B=1, one fragment per nonempty nearer side after discarding
distance zero. There are at most 2n fragments and at most 2n
discarded entries. Each counted cell now represents exactly one
upper occurrence. From (1),

    E <= 2n + K^(a+1) (2n + sqrt(n T)),    T <= 2E+2n.

The quadratic inequality gives E = O(n K^(2a+2)), and hence
C <= n 2^O(alpha(n)). The recursive coefficient on the fragment
count still grows with rank. A uniform linear bound is open here.

## Checks

Run python check_bands.py with assertions enabled. The tests use
smaller permitted base reaches and iteration counts. They check
both sides, retained guards, fixed-interval contraction, first
counts separately by parity, band subdivision and refinement.
A 559-key chain exercises repeated four-band groups. The script
also tests the separate observation that an upper key with both
neighbors in its B-cell cannot recur at nearer distance >= B,
by [freezing](returns.md). This observation is not needed for
(1). Finite tests do not certify the asymptotic conclusion.
