# Problem Set 1: Binary Search Trees (worked solutions)

## Part 1: Implement a BST

**Task:** write `search`, `insert`, `height` and `delete` on `Node`.

**Idea:** smaller keys go left, larger keys go right, so every operation walks one root-to-leaf path.

| Method | How | Time (h = height) |
| --- | --- | --- |
| `search` | Compare and step left or right. Return `(True, node)`, or `(False, would-be parent)` | O(h) |
| `insert` | Search. If missing, hang a new node under the returned parent | O(h) |
| `height` | 1 + the taller child (a leaf is 1) | O(n) |
| `delete` | See the three cases below | O(h) |

**Delete cases**

1. Leaf: unlink it from its parent.
2. One child: the child takes its place.
3. Two children: copy in the successor's key (go right once, then all the way left), then delete the successor. It has no left child, so it is case 1 or 2.

These are methods to add to the provided `Node` class (keep its `__init__` and `get_leftmost_descendant`).

```python
def search(self, key):
    if key == self.key:
        return (True, self)
    child = self.left if key < self.key else self.right
    if child is None:
        return (False, self)
    return child.search(key)

def insert(self, key):
    found, parent = self.search(key)
    return None if found else Node(key, parent)

def height(self):
    left = self.left.height() if self.left else 0
    right = self.right.height() if self.right else 0
    return 1 + max(left, right)

def delete(self, key):
    found, node = self.search(key)
    assert found, f"{key} is not in the tree"
    if node.left and node.right:                 # case 3
        succ = node.right.get_leftmost_descendant()
        node.key = succ.key
        node = succ                              # now remove the successor
    child = node.left or node.right              # None for a leaf
    parent = node.parent
    assert parent is not None, "cannot remove a root with fewer than 2 children"
    if parent.left is node:
        parent.left = child
    else:
        parent.right = child
    if child:
        child.parent = parent
```

A root with fewer than two children cannot be removed, because the caller holds a reference to that node. A wrapper `Tree` class would fix this.

## Part 2: Height of random BSTs

### 2(A) Insertion orders that give height n

**Answer:** ascending `0, 1, ..., n-1` or descending `n-1, ..., 0`. The tree becomes a chain.

These are not the only ones. Any order where each key is the smallest or largest of those still left also works, e.g. `0, 4, 1, 3, 2`. There are 2^(n-1) such orders.

### 2(B) Height j from j keys means s1 is the min or max

**Idea:** a root with two subtrees wastes a level.

**Proof by contradiction:**

1. `s1` is the root, since it is inserted first.
2. Suppose it is neither min nor max. Then the left subtree has `a ≥ 1` keys and the right has `b ≥ 1`, with `a + b = j - 1`.
3. A root-to-leaf path enters only one subtree, so height ≤ `1 + max(a, b)`.
4. Since `a, b ≥ 1`, `max(a, b) ≤ j - 2`, so height ≤ `j - 1`.
5. This contradicts height `j`. So `s1` is the min or max. ∎

### 2(C) Average depth of a random BST

**Idea:** shuffle `0..n-1`, insert in that order, measure the height, then average over many trials.

```python
import random

def run_single_experiment(n):
    keys = list(range(n))
    random.shuffle(keys)
    root = Node(keys[0])
    for key in keys[1:]:
        root.insert(key)
    return root.height()

def run_multiple_trials(n, numTrials):
    depths = [run_single_experiment(n) for _ in range(numTrials)]
    return (sum(depths) / numTrials, depths)
```

**Complexity:** expected O(n log n) per trial for building, plus O(n) for the height.

**Takeaway:** the worst case is n, but a random order gives height O(log n) with high probability (roughly 2·log2 n at these sizes). This is the same recursion depth argument as randomised quicksort: the first key acts as the pivot.
