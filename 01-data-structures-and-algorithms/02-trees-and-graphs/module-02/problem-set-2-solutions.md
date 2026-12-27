# Problem Set 2: DFS on undirected graphs (worked solutions)

## 1A: Run DFS by hand

Graph edges: `0-1, 0-2, 0-4, 2-3, 2-4, 3-4`. Start at 0 and visit neighbours in ascending order.

**Idea:** go as deep as possible, then backtrack. One clock ticks on every discover and finish. The course code **starts it at 0**.

**(a) Visit order:** 0, 1, 2, 3, 4

**(b) and (c)**

| Node | Discover | Finish | Parent |
| :--: | :------: | :----: | :----: |
| 0 | 0 | 9 | none (root) |
| 1 | 1 | 2 | 0 |
| 2 | 3 | 8 | 0 |
| 3 | 4 | 7 | 2 |
| 4 | 5 | 6 | 3 |

DFS tree:

```
0
├── 1
└── 2
    └── 3
        └── 4
```

**(d) Non-trivial back edges:** (4, 0) and (4, 2). Each points to an ancestor that is discovered but not finished.

## 1B: Write `dfs_visit`

**Idea:** stamp discovery, recurse into new neighbours, stamp finish. A neighbour that is discovered but not finished, and is not the parent, gives a back edge.

Method of `UndirectedGraph`:

```python
def dfs_visit(self, i, dfs_timer, discovery_times, finish_times,
              dfs_tree_parent, dfs_back_edges):
    discovery_times[i] = dfs_timer.get()
    dfs_timer.increment()
    for j in sorted(self.adj_list[i]):
        if discovery_times[j] is None:
            dfs_tree_parent[j] = i
            self.dfs_visit(j, dfs_timer, discovery_times, finish_times,
                           dfs_tree_parent, dfs_back_edges)
        elif finish_times[j] is None and dfs_tree_parent[i] != j:
            dfs_back_edges.append((i, j))
    finish_times[i] = dfs_timer.get()
    dfs_timer.increment()
```

Use `sorted(...)`. The notebook says a set is already in increasing order, but Python does not guarantee that.

**Complexity:** O(V + E), plus the sorting, so O(V + E log V).

## 1C (first): Count connected components

For an undirected graph, "maximal strongly connected components" are just connected components.

**Idea:** each DFS tree is one component, so count the roots (nodes with no parent).

```python
def num_connected_components(g):
    parents = g.dfs_traverse_graph()[0]
    return sum(1 for p in parents if p is None)
```

**Complexity:** same as DFS.

## 1C (second): Nodes that lie on a cycle

**Idea:** in an undirected DFS, every non-tree edge joins a node to one of its ancestors. That edge plus the tree path between them is a cycle. So walk up from the lower node to the ancestor, collecting nodes.

```python
def find_all_nodes_in_cycle(g):
    parents, back_edges, _, _ = g.dfs_traverse_graph()
    on_cycle = set()
    for low, high in back_edges:      # high is an ancestor of low
        node = low
        while node != high:
            on_cycle.add(node)
            node = parents[node]
        on_cycle.add(high)
    return on_cycle
```

Why this is enough: a node on any cycle is also on one of these back-edge cycles.

A single undirected edge is not a cycle, which is why `dfs_traverse_graph` drops edges back to the parent.

**Complexity:** O(V + E) for DFS, plus up to V steps per back edge, so O(V·E) worst case.
