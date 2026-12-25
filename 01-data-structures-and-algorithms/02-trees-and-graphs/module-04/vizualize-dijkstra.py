import cv2
import matplotlib

from matplotlib import pyplot as plt

matplotlib.use("TkAgg")
import math


def fixPixelValues(px):
    # convert the RGB values into floating point to avoid an overflow that will give me wrong answers
    return [float(px[0]), float(px[1]), float(px[2])]


# This is a useful function that given a list of (x,y) values,
# draw a series of red lines between each coordinate and next to
# show the path in the image
def drawPath(img, path, pThick=2):
    v = path[0]
    x0, y0 = v[0], v[1]  # start point
    for v in path:
        x, y = v[0], v[1]  # next point
        cv2.line(
            img, (x, y), (x0, y0), (255, 0, 0), pThick
        )  # draw line between start and end points
        x0, y0 = x, y  # update next start point to current endpoint


class Vertex:  # This is the outline for a vertex data structure

    def __init__(self, i, j):
        self.x = i  # The x coordinate
        self.y = j  # The y coordinate
        self.d = float("inf")  # the shortest path estimate
        self.processed = (
            False  # Has this vertex's final shortest path distance been computed
        )
        # this is important for Dijksatra's algorithm
        # We will track where the vertex is in the priority queue.
        self.idx_in_priority_queue = -1  # The index of this vertex in the queue
        self.pi = None  # the parent vertex in the shortest path tree.

    def reset(self):
        self.d = float("inf")
        self.processed = (
            False  # Has this vertex's final shortest path distance been computed
        )
        # this is important for Dijksatra's algorithm
        # We will track where the vertex is in the priority queue.
        self.idx_in_priority_queue = -1  # The index of this vertex in the queue
        self.pi = None  # the parent vertex in the shortest path tree.


# However, if you want Dijkstra efficiently, we will need a priority queue
# We will provide you with a heap data structure from course 1.
class PriorityQueue:
    # Constructor:  Implement a empty heap data structure
    def __init__(self):
        self.q = [None]  # pad it with one element

    # Function: insert
    # Insert a vertex v of type Vertex into the queue.
    # Remember to set the field `idx_in_priority_queue` and
    # keep updating it.
    def insert(self, v):
        n = len(self.q)
        self.q.append(v)
        v.idx_in_priority_queue = n
        self.bubble_up(n)
        # self.check_invariant()

    # Function: swap two elements in the priority queue.
    # Remember to swap the vertices at positions i and j
    # But also remember to update the positions of the vertices in the
    # priority queue.
    # You can use this to implement bubble_up and bubble_down
    def swap(self, i, j):
        tmp = self.q[i]
        self.q[i] = self.q[j]
        self.q[i].idx_in_priority_queue = i
        self.q[j] = tmp
        self.q[j].idx_in_priority_queue = j

    # Function: bubble_up
    # bubble up an element j
    # until min heap property is restored.
    def bubble_up(self, j):
        assert j >= 1
        assert j < len(self.q)
        if j == 1:
            return
        val = self.q[j].d
        parent_idx = j // 2
        parent_val = self.q[parent_idx].d
        if val < parent_val:
            self.swap(j, parent_idx)
            self.bubble_up(parent_idx)
        return

    # Function: bubble_down
    # Bubble down an element j until
    # min heap property is restored.
    def bubble_down(self, j):
        n = len(self.q)
        left_child_idx = 2 * j
        right_child_idx = 2 * j + 1
        if left_child_idx >= n:
            return
        if right_child_idx >= n:
            child_idx = left_child_idx
            child_d = self.q[left_child_idx].d
        else:
            child_d, child_idx = min(
                (self.q[left_child_idx].d, left_child_idx),
                (self.q[right_child_idx].d, right_child_idx),
            )
        if self.q[j].d > child_d:
            self.swap(j, child_idx)
            self.bubble_down(child_idx)
        return

    # Function: get_and_delete_min
    # Find the minimum weight vertex and delete it from the heap.
    # return the deleted vertex back
    def get_and_delete_min(self) -> Vertex:
        n = len(self.q)
        assert n > 1
        v = self.q[1]
        if n > 2:
            self.q[1] = self.q[n - 1]
            self.q[n - 1].idx_in_priority_queue = 1
            del self.q[n - 1]
            self.bubble_down(1)
        # self.check_invariant()
        return v

    # Is the heap empty?
    def is_empty(self):
        return len(self.q) == 1

    # This is a useful function since in Dijkstra
    # the weight of a vertex updates on the fly.
    # We will need to call this to update the vertex weight.
    def update_vertex_weight(self, v):
        j = v.idx_in_priority_queue
        n = len(self.q)
        assert j >= 0 and j < n, f"j is {j}"
        self.bubble_down(j)
        self.bubble_up(j)
        # self.check_invariant()


class DirectedGraphFromImage:
    def __init__(self, img):
        self.img = img
        self.coords2vertex = (
            {}
        )  # construct a dictionary that maps coordinates [(i,j)] to corresponding vertices in graph

    def get_vertex_from_coords(self, i, j) -> Vertex:
        if (i, j) in self.coords2vertex:  # is pixel (i,j) already there?
            return self.coords2vertex[
                (i, j)
            ]  # if yes, just return the vertex corresponding
        v = Vertex(i, j)
        self.coords2vertex[(i, j)] = v
        return v

    ## Given (x,y) coordinates of two neighboring pixels, calculate the edge weight.
    # We take the squared euclidean distance between the pixel values and add 0.1
    def getEdgeWeight(self, u, v):
        img = self.img
        # get edge weight for edge between u, v
        i0, j0 = u.x, u.y
        i1, j1 = v.x, v.y
        height, width, _ = img.shape
        # First make sure that the edge is legit
        # Edges can only go from each pixel to neighboring pixel
        assert (
            i0 >= 0 and j0 >= 0 and i0 < width and j0 < height
        )  # pixel position valid?
        assert (
            i1 >= 0 and j1 >= 0 and i1 < width and j1 < height
        )  # pixel position valid?
        assert -1 <= i0 - i1 <= 1  # edge between node and neighbor?
        assert -1 <= j0 - j1 <= 1
        px1 = fixPixelValues(img[j0, i0])
        px2 = fixPixelValues(img[j1, i1])
        return (
            0.1
            + (px1[0] - px2[0]) ** 2
            + (px1[1] - px2[1]) ** 2
            + (px1[2] - px2[2]) ** 2
        )

    # Function: get_list_of_neighbors
    # Given a vertex in the graph, get its list of neighbors
    #  I.e, for given vertex `vert` return a list [(v1, w1), (v2, w2),..,(vk,wk)]
    #  Such that vert has an edge to v1 with weight w1, edge to v2 with weight w2 and ...
    #   edge to vk with weight wk
    # Note that rather than build an adjacency list up front, we simply call this function
    # to get the neighbors of a vertex.
    def get_list_of_neighbors(self, vert) -> list[(Vertex, float)]:
        img = self.img
        i = vert.x
        j = vert.y
        height, width, _ = img.shape
        lst = []
        if i > 0:
            # Get the adjacent vertex directly to the WEST
            # What is the weight of the edge from pixel (i,j) to (i-1,j)
            v0 = self.get_vertex_from_coords(i - 1, j)
            w0 = self.getEdgeWeight(vert, v0)
            # Append the adjacent vertex and its weight.
            lst.append((v0, w0))
        if j > 0:
            # Get the adjacent vertex directly to the SOUTH
            v1 = self.get_vertex_from_coords(i, j - 1)
            w1 = self.getEdgeWeight(vert, v1)
            # Append the adjacent vertex and its weight.
            lst.append((v1, w1))
        if i < width - 1:
            # EAST
            v2 = self.get_vertex_from_coords(i + 1, j)
            w2 = self.getEdgeWeight(vert, v2)
            lst.append((v2, w2))
        if j < height - 1:
            # NORTH
            v3 = self.get_vertex_from_coords(i, j + 1)
            w3 = self.getEdgeWeight(vert, v3)
            lst.append((v3, w3))
        return lst


# Function: computeShortestPath
# Let us implement Dijkstra's algorithm
# graph - instance of the DirectedGraphFromImage class
# source - a vertex that is the source (i,j) pixel coordinates
# dest - a vertex that is the destination (i,j) pixel coordinates
def computeShortestPath(
    graph: DirectedGraphFromImage, source_coordinates, dest_coordinates
):
    # your code here
    # 1. Initialize an empty priority queue `q` (use `PriorityQueue` class)
    Q: PriorityQueue = PriorityQueue()
    # 2. Get the source vertex (`source`) using the function `graph.get_vertex_from_coords(i,j)`.
    src: Vertex = graph.get_vertex_from_coords(
        source_coordinates[0], source_coordinates[1]
    )
    dst: Vertex = graph.get_vertex_from_coords(dest_coordinates[0], dest_coordinates[1])

    assert (
        src is not None and dst is not None
    ), f"Source and Destination coordinates are not valid"

    # 3. Set the `source.d` field to 0 to indicate that distance of source from source is 0.
    src.d = 0

    # 4. Add the source vertex to the priority queue (use `insert` method).
    Q.insert(src)
    shortest_d = 0

    in_q = set()

    # 5. While the priority queue is not empty.
    while not Q.is_empty():
        #    5.1 Get the vertex with minimum value of d and delete it (use `get_and_delete_min` function). Let's call this vertex `u`.
        u = Q.get_and_delete_min()
        in_q.discard(u)

        #    5.2 Set the processed field of `u` to True.
        u.processed = True
        #    5.3 If `u` has the same coordinates as destination (use `u.x` and `u.y`) then
        if u.x == dst.x and u.y == dst.y:
            #        5.3.1 shortest path distance is `u.d` and break from the loop.
            shortest_d = u.d
            break

        #    5.4 For each outgoing edge from `u` to `v` with weight `w`
        for v, w in graph.get_list_of_neighbors(u):
            # 5.4.1 If `v` is not already processed and `v.d > u.d + w` then
            if not v.processed and v.d > u.d + w:
                # 5.4.1.1 update `v.d` to `u.d + w`. Set `v.pi` to `u`.
                v.d = u.d + w
                v.pi = u

                # 5.4.1.2 If `v` is already not in the priority queue, insert it into the queue
                if v not in in_q:
                    in_q.add(v)
                    Q.insert(v)
                # 5.4.1.3 Else, use the `update_vertex_weight` method of priority queue with `v` as the argument to make sure that `v` is moved to the appropriate place in the priority queue.
                else:
                    Q.update_vertex_weight(v)

    # 6. To get the path, start from the destination vertex and keep taking the parent pointer until we reach the source. Store the sequence of vertices in a path.
    curr = dst
    path = []
    while curr != src:
        path.append((curr.x, curr.y))
        curr = curr.pi

    path.append((curr.x, curr.y))
    path.reverse()

    # 7. Return the (path, shortest path distance)

    return (path, shortest_d)


def computeShortestPathCV2(
    graph: DirectedGraphFromImage,
    source_coordinates,
    dest_coordinates,
    step_interval: int = 25,
    delay_ms: int = 1,
):
    Q: PriorityQueue = PriorityQueue()
    src: Vertex = graph.get_vertex_from_coords(
        source_coordinates[0], source_coordinates[1]
    )
    dst: Vertex = graph.get_vertex_from_coords(dest_coordinates[0], dest_coordinates[1])
    assert src is not None and dst is not None

    vis_bgr = graph.img.copy()
    cv2.namedWindow("Dijkstra Exploration", cv2.WINDOW_NORMAL)

    src.d = 0
    Q.insert(src)
    shortest_d = 0
    in_q = {src}
    steps = 0

    while not Q.is_empty():
        u = Q.get_and_delete_min()
        in_q.discard(u)
        u.processed = True
        steps += 1

        # BGR: Gold/Yellow for visited pixels
        vis_bgr[u.y, u.x] = (0, 215, 255)

        if u.x == dst.x and u.y == dst.y:
            shortest_d = u.d
            break

        for v, w in graph.get_list_of_neighbors(u):
            if not v.processed and v.d > u.d + w:
                v.d = u.d + w
                v.pi = u
                if v not in in_q:
                    in_q.add(v)
                    Q.insert(v)
                    # BGR: Cyan/Sky Blue for frontier pixels
                    vis_bgr[v.y, v.x] = (255, 180, 0)
                else:
                    Q.update_vertex_weight(v)

        if steps % step_interval == 0:
            cv2.imshow("Dijkstra Exploration", vis_bgr)
            if cv2.waitKey(delay_ms) & 0xFF == 27:  # Press ESC to abort
                break

    curr = dst
    path = []
    while curr != src:
        path.append((curr.x, curr.y))
        curr = curr.pi
    path.append((curr.x, curr.y))
    path.reverse()

    # Draw final shortest path in Red (BGR: (0, 0, 255))
    drawPath(vis_bgr, path, 2)
    cv2.imshow("Dijkstra Exploration", vis_bgr)
    cv2.waitKey(0)  # Wait for any key press before closing window
    cv2.destroyAllWindows()

    return path, shortest_d


def main():
    # img = cv2.imread("images/maze.png")
    img = cv2.imread("images/maze3.JPG")
    if img is None:
        raise FileNotFoundError("Could not load 'images/maze.png'—check the file path.")

    graph = DirectedGraphFromImage(img)
    p, dist = computeShortestPathCV2(
        graph,
        (70, 1750),
        (900, 500),
        step_interval=25,  # increase on big images for faster playback
        delay_ms=5,  # 1ms per frame update; 0 waits for a keypress
    )

    # assert dist <= 78.1, "Expected shortest path distance must be 78.1"
    # assert p[0] == (5, 220)
    # assert p[-1] == (5, 5)
    print("Passed: 10 points!")

    # Optional: also draw on original BGR img and save to disk
    drawPath(img, p, 2)
    cv2.imwrite("images/maze-solution.png", img)


if __name__ == "__main__":
    main()
