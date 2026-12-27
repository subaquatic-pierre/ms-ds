# Problem Set 3: Union-find and MST (worked solutions)

## Problem 1: Disjoint forest

**Task:** write `find` with path compression and `union` by rank.

**Idea:** each set is a tree, and its root is the representative.
- `find`: walk to the root, then point every node on the path straight at it.
- `union`: find **both roots**, then hang the lower-rank root under the higher. Rank grows only on a tie.

Methods of `DisjointForests`:

```python
def find(self, j):
    assert self.parents[j] is not None, "call make_set first"
    root = j
    while self.parents[root] != root:
        root = self.parents[root]
    while j != root:                      # path compression
        self.parents[j], j = root, self.parents[j]
    return root

def union(self, j1, j2):
    r1, r2 = self.find(j1), self.find(j2)
    if r1 == r2:
        return                            # already one set
    if self.rank[r1] < self.rank[r2]:
        r1, r2 = r2, r1                   # on a tie, j1's root stays on top
    self.parents[r2] = r1                 # link ROOT to root, not j2
    if self.rank[r1] == self.rank[r2]:
        self.rank[r1] += 1
```

**Common mistakes** (the visible tests do not catch them):
- Re-pointing `j1` or `j2` instead of its root. This moves one node out and leaves the rest of its set behind.
- Writing `if ... if ... else` instead of `if ... elif ... else`.
- Not returning early when both are already in the same set.

Quick check: after `union(0,1)`, `union(2,3)`, `union(1,3)`, you need `find(0) == find(2)`.

**Complexity:** `make_set` is O(1). `find` and `union` are amortised O(α(n)), which is effectively constant.

## Problem 2A: Components using only edges with weight ≤ W

**Algorithm**
1. `make_set` every vertex.
2. For each edge with weight ≤ W, `union` its endpoints.
3. Each resulting tree is one component.

**Running time:** O(n) setup + O(E α(n)) unions + O(n α(n)) to collect the sets = **O((n + E) α(n))**. No sorting is needed.

```python
def compute_scc(g, W):
    d = DisjointForests(g.n)
    for v in range(g.n):
        d.make_set(v)
    for i, j, w in g.edges:
        if w <= W:
            d.union(i, j)
    return d.dictionary_of_sets()
```

## Problem 2B: Minimum spanning tree (Kruskal)

**Idea:** take edges from cheapest to dearest, keeping an edge only if it joins two different sets.

```python
def compute_mst(g):
    d = DisjointForests(g.n)
    for v in range(g.n):
        d.make_set(v)
    g.sort_edges()
    mst = []
    for i, j, w in g.edges:
        if d.find(i) != d.find(j):
            d.union(i, j)
            mst.append((i, j, w))
    return (mst, sum(w for _, _, w in mst))
```

**Complexity:** O(E log E), dominated by sorting.

**Sanity check:** a spanning tree of a connected graph has exactly n − 1 edges.

## Problem 2C: The largest MST edge is the disconnect threshold

Let `e = (u, v)` be the largest edge Kruskal picked, with weight W.

**Removing all edges ≥ W disconnects the graph.**
Kruskal processes every edge lighter than W before `e`. It still added `e`, so `u` and `v` were not yet connected. So edges of weight < W do not connect `u` to `v`. ∎

**Keeping all edges ≤ W leaves it connected.**
Every MST edge has weight ≤ W, so the whole MST survives. The MST spans every vertex. ∎

So W is the largest threshold at which removing edges ≥ W disconnects the graph.

## Extra (not assessed): image segmentation

Pixels are vertices and neighbouring pixels are edges, weighted by colour difference. Take W = the largest MST edge, then run `compute_scc` with fractions of W to split the image into regions. A lower threshold gives more, finer regions.
