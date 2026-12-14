"""Independent small-instance audit of the split and endpoint rotation counts.

Usage: python workflow/check_splay.py [--table counts.txt]
Only the rows n=2 through 12 are checked. No external packages are needed.
"""

import argparse
from math import comb
from pathlib import Path


def insert_maximum(tree):
    """Insert the largest key at each possible position on the right spine.

    Deleting that key and promoting its left child recovers the unique parent
    shape. Keys are implicit from inorder, so only child pairs are stored.
    """
    yield (tree, None)
    if tree is not None:
        left, right = tree
        for child in insert_maximum(right):
            yield (left, child)


def split(node, path):
    """Splay bottom-up with a stack of (side, sibling), then remove the root."""
    left, right = node
    stack = list(path)
    while len(stack) >= 2:
        side, sibling = stack.pop()
        above, uncle = stack.pop()
        if (above, side) == (0, 0):
            right = (right, (sibling, uncle))
        elif (above, side) == (1, 1):
            left = ((uncle, sibling), left)
        elif above == 0:
            left, right = (sibling, left), (right, uncle)
        else:
            left, right = (uncle, left), (right, sibling)
    if stack:
        side, sibling = stack.pop()
        if side == 0:
            right = (right, sibling)
        else:
            left = (sibling, left)
    return left, right


def costs(tree, previous):
    """Use smaller shapes' optima for both subtrees after each possible split."""
    pending = [(tree, (), True, True)]
    any_key = endpoint = 0
    while pending:
        node, path, is_left, is_right = pending.pop()
        if node is None:
            continue
        left, right = node
        pending.append((left, path + ((0, right),), is_left, False))
        pending.append((right, path + ((1, left),), False, is_right))
        a, b = split(node, path)
        any_key = max(any_key, len(path) + previous[a][0] + previous[b][0])
        if (is_left and left is None) or (is_right and right is None):
            endpoint = max(endpoint, len(path) + previous[a][1] + previous[b][1])
    return any_key, endpoint


def audit(table):
    observed = {}
    for line in table.read_text(encoding="utf-8-sig").splitlines():
        if not line.strip():
            continue
        fields = line.split()
        n = int(fields[0])
        if 2 <= n <= 12:
            if n in observed or len(fields) < 5:
                raise ValueError(f"duplicate or incomplete row for n={n}")
            observed[n] = tuple(map(int, fields[1:5]))

    previous = {None: (0, 0)}
    shapes = [None]
    for n in range(1, 13):
        shapes = [new for old in shapes for new in insert_maximum(old)]
        if len(set(shapes)) != len(shapes) or len(shapes) != comb(2*n, n)//(n+1):
            raise ValueError(f"shape enumeration failed for n={n}")
        results = {tree: costs(tree, previous) for tree in shapes}
        previous.update(results)
        if n < 2:
            continue
        values = results.values()
        computed = (len(shapes), max(x for x, y in values),
                    max(y for x, y in values), sum(x != y for x, y in values))
        if observed.get(n) != computed:
            raise ValueError(f"n={n}: table={observed.get(n)}, computed={computed}")
        print(f"n={n} shapes={computed[0]} split={computed[1]} "
              f"endpoint={computed[2]} differing={computed[3]}")
    print("PASS independent splay audit n=2..12")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--table", type=Path, default=(
        Path(__file__).with_name("counts.txt")))
    args = parser.parse_args()
    try:
        audit(args.table)
    except (OSError, ValueError) as error:
        parser.exit(1, f"FAIL {error}\n")

