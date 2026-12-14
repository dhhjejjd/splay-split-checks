# Incomparable targets in the split problem

Consider a full history of n bottom-up splay splits, each deleting
the splayed root and leaving the two outputs separate
([Lucas's problem as stated by Pettie, p. 2](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf)).
Use the [full rows and block lemma](links.md). Each row lists, in
key order, the first deletions in the hanging blocks made by
double rotations in the initial straight run. Form a simple graph
on the keys by joining consecutive targets in each row. Write M
for its edge count and C for the total rotation count. The preceding
accounting gives

    2M <= C <= 13n + 8M.

The deletion tree recursively roots each interval at its earliest
deletion. The earliest deletion on [y,z] is the lowest common
ancestor of y and z, since it is the first split separating them
or deleting one of them.

## Theorem

Edges whose endpoints are incomparable in the deletion tree can be
partitioned into two forests. They also admit a partition into three
noncrossing layers in the original key order. These partitions may
differ. Crossing means strict interleaving of the endpoints.

For such an edge y < z, let p be the unique key separating the two
consecutive blocks. The earliest deletion on [y,z] must be y, p or z
by the target definition. Incomparability forces p. In particular p
is independent of the occurrence. It is the nearest key right of y
deleted before y, and the nearest key left of z deleted before z.

Group these edges by p. Within a group the left endpoints never
increase and the right endpoints never decrease in source time.
Indeed all sources precede deletion of p, which precedes both old
targets. Thus both old blocks are still intact at the next source.
The old and new left blocks both contain the predecessor of p.
They are nested subtrees in the new output. The new block root
was on the search path outside the untouched old block, so the
new block contains the old one. Its target can only stay put or
move left. The right side follows by reflection.

Assign the first edge to its left endpoint. For each distinct new
edge assign it to a side that just moved outward. Each assigned
endpoint is fresh on that side within the group. The nearest-key
property makes it fresh on that side globally. Edges assigned left
form a forest because the least vertex of any cycle would have two
edges assigned to it. Use the greatest vertex for edges assigned right.

For the second partition, edges of one group are nested. Consider
crossing edges a < c < b < d with groups p for (a,b) and q for
(c,d). By reflecting if necessary suppose p is deleted before q.
Then p < c since q is earliest on [c,d]. Hence b is earliest on
[c,b], a subset of (p,b]. If q < b this contradicts q being earliest
on [c,d]. If q > b then c is earliest on [c,b] by the left block
of (c,d), also impossible. Thus q = b.

Color groups in deletion order of their separators. At q avoid
the colors of earlier groups with q as an endpoint. There are at
most two by the nearest-key property. Three colors suffice, and
the crossing argument proves the claim. For example, start with
the right chain 0 through 9 and delete in order 9,8,2,7,4,0,5,1,3,6.
The first two rows are (1,3,5,7) and (0,4). Edges (0,4) and (3,5)
cross with separators 2 and 4. We do not claim three is optimal.

## What remains

For each comparable edge let v be the ancestor and u the descendant.
Let r count strict ancestors of u strictly between v and u in key
order, and s(u) count the vertices in the deletion subtree of u.
For integer k >= 1 let F_k count distinct comparable edges satisfying
both r >= k and s(u) > k. Then

    M <= (4+4k)n + F_k,
    2F_k <= C <= (45+32k)n + 8F_k.

Indeed each u has at most k ancestors of rank r < k on each side.
For s(u) <= k there are at most k internal row occurrences of u.
By the [absorbed separator argument](links.md), each internal
occurrence except possibly the last occurrence of u uses a distinct
strict descendant. Each internal occurrence contributes at most two
incident edges. Row ends contribute at most two incidences per row
over all vertices. Adding the two forests gives the stated bounds.
For any fixed k the linear split bound is therefore equivalent to
F_k = O(n). The latter remains unproved.

Run `python check_graph.py` with the preceding checkers. It checks
the crossing example and 7,827 seeded histories, one order per
shape through size 9 and ten per right chain of sizes 10 through 100.
The latter sample of 7,827 histories totals 7,073 incomparable and
17,223 comparable edges counted separately per history. The residual
inequality for M is tested at k = 1, 2, 4. These are finite checks.
There is no machine-checked proof or priority claim here.
