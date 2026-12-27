# Problem Set 4: Solving an image maze with Dijkstra (worked solution)

There is one question to implement: `computeShortestPath`. The other cells are provided code that loads images and draws paths.

## The graph

- Each pixel is a vertex with up to 4 neighbours.
- Edge weight = 0.1 + squared colour distance. Staying on one colour is cheap; crossing a black wall is very expensive.
- Neighbours are created only when needed (`get_list_of_neighbors`), so no adjacency list is stored.

## Step 1: `computeShortestPath(graph, source, dest)`

**Idea:** Dijkstra. Repeatedly settle the unsettled vertex with the smallest distance, then relax its neighbours. Weights are non-negative, so a settled distance is final. Stop once the destination is settled.

```python
def computeShortestPath(graph, source_coordinates, dest_coordinates):
    src = graph.get_vertex_from_coords(*source_coordinates)
    dst = graph.get_vertex_from_coords(*dest_coordinates)
    src.d = 0
    q = PriorityQueue()
    q.insert(src)

    while not q.is_empty():
        u = q.get_and_delete_min()
        u.processed = True
        if u is dst:                               # early exit
            break
        for v, w in graph.get_list_of_neighbors(u):
            if not v.processed and u.d + w < v.d:  # relax
                v.d = u.d + w
                v.pi = u
                if v.idx_in_priority_queue == -1:
                    q.insert(v)
                else:
                    q.update_vertex_weight(v)

    if not dst.processed:
        return ([], float("inf"))                  # unreachable

    path, v = [], dst
    while v is not None:                           # follow parents back
        path.append((v.x, v.y))
        v = v.pi
    path.reverse()
    return (path, dst.d)
```

**Complexity:** for N pixels there are at most 4N edges, so time is **O(N log N)** and space is O(N).

## Fix needed in the provided `PriorityQueue`

`get_and_delete_min` does not remove the item when it is the only one left. The visible tests still pass, but if the destination is unreachable the loop never ends. Replace the method with:

```python
def get_and_delete_min(self):
    assert len(self.q) > 1
    v = self.q[1]
    last = self.q.pop()
    if len(self.q) > 1:          # something is left to move to the top
        self.q[1] = last
        last.idx_in_priority_queue = 1
        self.bubble_down(1)
    return v
```

## Things to remember

- Images are indexed `img[y, x]`, but coordinates and OpenCV drawing use `(x, y)`.
- Convert pixel values to `float` before subtracting, or `uint8` arithmetic overflows.
- Vertices are cached inside the graph object. Make a new `DirectedGraphFromImage` (or `reset()` each vertex) for each run.
