# A sharp range bound for split potentials based on subtree sizes

Use bottom-up splay followed by removal of the root. The two
resulting trees remain separate. Costs count individual rotations.
See [Pettie, p. 2](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf)
for Lucas's split conjecture. All logarithms are base two.

For forests on at most N keys, suppose every split satisfies

    cost + P(after) <= P(before) + K

with K a fixed nonnegative constant independent of N. Range means
the largest minus the smallest potential over these forests. For
the upper bound we use K=1.

**Result.** The optimal order of the range is Theta(N log N)
for either of the following classes (and for their sums).

1. Arbitrary functions of the forest after forgetting left versus
   right children and node labels. One may retain the ordered list
   of component key sets alongside the unordered rooted shapes.
   This includes nonlinear functions of the joint histogram of
   depths and exact subtree sizes in each component.
2. Sums over nodes of an arbitrary common real function
   f(depth, component size, left subtree size, right subtree size).
   Left and right are distinguished and the weights may be signed.

Functions can depend on N. In particular, neither model with linear
range proves a constant amortized split bound. The first class does
not give the size indexed by each key. Such indexing could recover
the root as the key of greatest subtree size and recursively recover
the whole tree.

## Lower bound

On an interval of s=2^h-1 keys, take a path whose nodes from the
root down are the least remaining key, the greatest remaining key,
then the least, and so on, ending at the median. Split the median.
Every pair of steps from the bottom is a zig-zag. The two remaining
trees are paths on (s-1)/2 keys each. Indeed a zig-zag moves the
accessed node above two ancestors on opposite sides. Each has an
empty off-path subtree and becomes a new top node on its own side,
with the previously built side as its only possible child. This
preserves the two paths starting from empty sides. The cost is s-1.

For class 1, any path on the same interval has the same record.
For class 2, compare a forest F and its global mirror F* obtained
by swapping children everywhere and reversing the key order. The
mirror split has identical cost. Averaging the two inequalities
gives the same inequality for

    U(F) = (P(F)+P(F*))/2.

The additive part now uses the average of f(d,t,l,r) and f(d,t,r,l).
Thus its value on a path is independent of the path directions,
since at depth d the child sizes are 0 and t-1-d in some order.
The class 1 part of U remains insensitive to path directions too.
The range of U is at most that of P.

In the inequalities for U we may therefore substitute alternating
paths for the two output paths, keeping their key sets. Recursively
use the same comparison in every component. At level j there are
2^j splits of cost 2^(h-j)-2 for 0<=j<h. Telescoping down to the
empty forest forces

    range(P) >= h 2^h - 2(2^h-1) - K(2^h-1).

Take h=floor(log(N+1)). This gives Omega(N log N). The calculation
also works with nonnegative potentials bounded by C times the initial
tree size, since only the initial and empty values remain. Replacing
a path by another path is a comparison of U values, not a legal
zero-cost modification of a search tree. The sum of costs here is
not asserted to occur in one real execution.

## A matching upper bound

Write s_v for the size at v, and t for the size of its component.
Use the following potential in both classes.

    P = sum_v log(s_v) + 2 sum_components t log(t).

Use 0 log 0 = 0. The second term can charge 2 log(t) per node.
The range is at most 3N log N. By the unit-weight access lemma
of [Sleator and Tarjan, Lemma 1](https://www.cs.princeton.edu/courses/archive/fall03/cs528/handouts/self%20binary.pdf),
the cost plus change in the first sum through splaying x is at
most 1+3 log(t/s_x), with s_x measured before splaying. Deleting
the root then removes log(t) and leaves the other node sizes
unchanged. If the output sizes are a,b, the component term drops by

    2(t log t - a log a - b log b) >= 2 log t

because a+b=t-1 and each is at most t. The total amortized cost is
at most 1-3 log(s_x) <= 1. This matches the lower bound in order.

## Implications and verification

The [fixed-depth result](local.md) gave a quadratic obstruction for
a different model. Here access to sizes reduces the required range
to order N log N, still too large for the intended linear proof.
One possible way past this example is to detect the order of turns
on the ancestor path. Nonlinear use of ordered child information or
a multi-operation bound may also escape. The split conjecture itself
is not settled. We make no claim of priority.

Run `python -I check_sizes.py` with Python 3.10+. It checks actual
rotations, the path comparison after mirror averaging, and the
upper inequality with integer products instead of floating point
logarithms. These finite checks do not formally verify the proof.
