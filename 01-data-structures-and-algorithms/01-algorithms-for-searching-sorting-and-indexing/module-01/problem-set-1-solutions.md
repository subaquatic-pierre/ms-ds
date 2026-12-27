# Problem Set 1: Worked Solutions

Topics: binary search, invariants, running time, merging.

*Checked: the code passes the notebook's visible tests. Written answers and complexities are reasoned, not machine-checked.*

## Problem 1: Crossover index

### (A) Find `i` with `x[i] >= y[i]` and `x[i+1] < y[i+1]`

**Given:** two increasing lists, `x` starts above `y` and ends below it. Use recursion.

**Idea:** binary search. Keep `x` on top at `left` and underneath at `right`. A crossover must sit between them. Halve until they are neighbours.

**Invariant:** `x[left] >= y[left]` and `x[right] < y[right]`.

```python
def findCrossoverIndexHelper(x, y, left, right):
    assert x[left] >= y[left] and x[right] < y[right]
    if right == left + 1:
        return left
    mid = (left + right) // 2
    if x[mid] >= y[mid]:
        return findCrossoverIndexHelper(x, y, mid, right)
    return findCrossoverIndexHelper(x, y, left, mid)


def findCrossoverIndex(x, y):
    assert len(x) == len(y)
    assert x[0] > y[0] and x[-1] < y[-1]  # so n >= 2
    return findCrossoverIndexHelper(x, y, 0, len(x) - 1)
```

**Watch out:** ties (`x[mid] == y[mid]`) must go to the `left` side. So the `left` invariant is `>=`, not `>`.

### (B) Running time

**Θ(log n).** Each call halves the search region.

## Problem 2: Integer cube root

### Code: find the largest `i` with `i³ <= n`

**Idea:** binary search on the answer. Keep one number that is not too big (`left`) and one that is too big (`right`).

**Invariant:** `left³ <= n < right³`.

```python
def integerCubeRootHelper(n, left, right):
    assert left**3 <= n < right**3
    if right == left + 1:
        return left
    mid = (left + right) // 2
    if mid**3 <= n:
        return integerCubeRootHelper(n, mid, right)
    return integerCubeRootHelper(n, left, mid)


def integerCubeRoot(n):
    assert n > 0
    return integerCubeRootHelper(n, 0, n + 1)
```

**Complexity:** Θ(log n).

**Note:** the notebook states the precondition as `left³ < n`. Using `<=` lets `mid` become `left` when `n` is a perfect cube. Starting with `right = n + 1` means `n = 1` needs no special case.

### (B) Show `left <= j < right`, where `j` is the cube root

By definition `j³ <= n < (j+1)³`.

- `left³ <= n < (j+1)³`, so `left < j+1`, so `left <= j`.
- `j³ <= n < right³`, so `j < right`.

### (C) The recursion keeps the invariant

- **Start:** `0³ <= n < (n+1)³`.
- **`mid³ <= n`:** new `left = mid` satisfies the left half. `right` is unchanged.
- **`mid³ > n`:** new `right = mid` satisfies the right half. `left` is unchanged.
- **Stop:** `right = left + 1`, so `left³ <= n < (left+1)³`. `left` is the answer.
- **Terminates:** when `right - left >= 2`, `mid` is strictly between them, so the range shrinks.

## Problem 3: k-way merge

`k` sorted lists, each of size `n`.

### (A) Merge one list at a time. Running time?

**Θ(n·k²).**

The merged list grows: merge `i` costs about `(i+1)·n`. Summing over `i = 1 … k-1` gives `n·(2 + 3 + … + k) = Θ(n·k²)`.

### (B) Merge in pairs

**Idea:** a tournament. Merge neighbours, which halves the number of lists, then repeat.

```python
def twoWayMerge(lst1, lst2):
    out, i, j = [], 0, 0
    while i < len(lst1) and j < len(lst2):
        if lst1[i] <= lst2[j]:
            out.append(lst1[i])
            i += 1
        else:
            out.append(lst2[j])
            j += 1
    return out + lst1[i:] + lst2[j:]


def oneStepKWayMerge(list_of_lists):
    out = [
        twoWayMerge(list_of_lists[i], list_of_lists[i + 1])
        for i in range(0, len(list_of_lists) - 1, 2)
    ]
    if len(list_of_lists) % 2 == 1:
        out.append(list_of_lists[-1])  # odd one out carries over
    return out


def kWayMerge(list_of_lists):
    if len(list_of_lists) == 0:
        return []
    while len(list_of_lists) > 1:
        list_of_lists = oneStepKWayMerge(list_of_lists)
    return list_of_lists[0]
```

### (C) Running time of (B)

**Θ(n·k·log k).**

Each round touches all `n·k` elements once. There are `log₂ k` rounds.

## Remember

- Binary search works on any "true … true, false … false" boundary. State the invariant first, and the code follows.
- Merge balanced sizes: `k log k` beats `k²`.
