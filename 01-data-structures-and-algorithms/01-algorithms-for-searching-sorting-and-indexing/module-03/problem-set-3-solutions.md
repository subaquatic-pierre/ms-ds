# Problem Set 3: Worked Solutions

Topics: partitioning, sorting bounded values, universal hashing.

*Checked: the code passes the notebook's visible tests. Written answers and complexities are reasoned, not machine-checked.*

## Problem 1: A broken partition

### Check that `a` is partitioned at `k`

**Idea:** everything left of `k` is `<= a[k]`, everything right is `> a[k]`.

```python
def testIfPartitioned(a, k):
    assert 0 <= k < len(a)
    return all(v <= a[k] for v in a[:k]) and all(v > a[k] for v in a[k + 1:])
```

**Complexity:** Θ(n).

### Find three inputs that break `tryPartition`

**Idea:** `i` starts at 0, so the code swaps into `i+1` and never moves `a[0]` out of the way. Make `a[0]` larger than the pivot (the last element).

```python
a1 = [9, 8, 7, 6]              # returns 1, but a[0] = 9 > pivot
a2 = [9, 8, 7, 6, 10, -1, -2]  # returns 1, but a[0] = 9 > pivot
a3 = [0, 2, 0, 4, 0, 7, 0, -1] # returns 1, but a[0] = 0 > pivot
```

A one-element list also works: `swap(a, 1, 0)` is out of bounds.

### Debug: where is the bug?

`i` must start at **-1**, not 0. `i` marks the end of the `<= pivot` region, which is empty at the start.

```python
def fixedPartition(a):
    n = len(a)
    pivot = a[n - 1]
    i = -1
    for j in range(n - 1):
        if a[j] <= pivot:
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i + 1], a[n - 1] = a[n - 1], a[i + 1]
    return i + 1
```

**Invariant:** `a[0..i] <= pivot` and `a[i+1..j-1] > pivot`.

## Problem 2: Sort values in `1 … k`

### (A) Algorithm and running time

**Idea:** partition with pivot 1, then 2, and so on. After pivot `p`, all values `<= p` are at the front in their final places.

```text
for p = 1 to k-1:
    partition a around p
```

`k-1` passes of Θ(n) each: **Θ(n·k)**, in place. Pivot `k` is not needed, since only `k`s remain.

### (B) Code

```python
def swap(a, i, j):
    assert 0 <= i < len(a) and 0 <= j < len(a)
    a[i], a[j] = a[j], a[i]


def simplePartition(a, pivot):
    idx = 0  # a[:idx] holds values <= pivot
    for i in range(len(a)):
        if a[i] <= pivot:
            swap(a, idx, i)
            idx += 1


def boundedSort(a, k):
    for p in range(1, k):
        simplePartition(a, p)
```

Elements already in place at the front are swapped with themselves, so they do not move.

## Problem 3: Universal hash family

`h(x) = Hx`, with `H` a random `m × n` bit matrix. Multiply with AND, add with XOR.

**Key idea:** `Hx` is the XOR of the columns of `H` picked out by the 1-bits of `x`. Also `Hx XOR Hy = H(x XOR y)`.

### (A) `x` and `y` differ only in bit `i`. When is `Hx = Hy`?

**Exactly when column `i` of `H` is all zeros.**

`x XOR y` has a single 1 at position `i`, so `Hx XOR Hy` is column `i`. For a random `H` this has probability `1/2^m`.

### (B) Show `P(collision) <= 1/2^m` for any `x ≠ y`

1. `Hx = Hy` means `H(x XOR y) = 0`.
2. `d = x XOR y` is not zero, so pick a position `i` with `d_i = 1`.
3. So `H d = 0` means: column `i` equals the XOR of the other columns picked by `d`.
4. Fix all other columns. Column `i` is `m` independent fair bits, so it matches that one target with probability `1/2^m`.

So the probability is exactly `1/2^m`. With a table of size `2^m`, that is the universal hashing bound.

### Code: matrix times vector, and a random `H`

```python
from random import randint


def dot_product(lst_a, lst_b):
    return sum(a * b for a, b in zip(lst_a, lst_b)) % 2


def matrix_multiplication(H, lst):
    return [dot_product(row, lst) for row in H]


def return_random_hash_function(m, n):
    return [[randint(0, 1) for _ in range(n)] for _ in range(m)]
```

**Complexity:** Θ(m·n) for both.

## Remember

- Get the initial values of a loop from its invariant: empty region means `i = -1`.
- Universal hashing: the randomness is in the choice of function, not in the keys.
