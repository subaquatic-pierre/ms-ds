# Problem Set 2: worked solutions

Dynamic programming. The code blocks run in order inside `problem-set-2.ipynb` (same folder).

**The DP routine:** define the subproblem → write "skip or take" → add base cases → fill the table so dependencies come first → walk the table to recover the choices.

## Problem 1: Longest stable subsequence

Find the longest subsequence in which neighbouring picks differ by at most 1.

### A. Recurrence

**Question.** Complete `LSSLength(i, aj)`: the best length using `a[i:]` when the last pick was `aj`.

$$
\text{LSS}(i, a_j)=\begin{cases}
0 & i=n\\
\text{LSS}(i+1, a_j) & a_j\ne\text{None and } |a_i-a_j|>1\\
\max\big(\text{LSS}(i+1, a_i)+1,\ \text{LSS}(i+1, a_j)\big) & \text{otherwise}
\end{cases}
$$

**Idea.** At each element you either take it (it becomes the last pick) or skip it (the last pick is unchanged).

```python
def lssLength(a, i, j):  # j == -1 means nothing picked yet
    if i == len(a):
        return 0
    skip = lssLength(a, i + 1, j)
    if j == -1 or abs(a[i] - a[j]) <= 1:
        return max(skip, 1 + lssLength(a, i + 1, i))
    return skip
```

**Complexity.** Exponential (up to 2ⁿ) without memoization.

### Part 2. Memoize

**Question.** Build `T[(i, j)]` for `0 <= i <= n`, `-1 <= j < i`, in Θ(n²).

**Idea.** Row `i` only reads row `i+1`, so fill `i` from `n` down to 0.

```python
def memoizeLSS(a):
    n = len(a)
    T = {(n, j): 0 for j in range(-1, n)}
    for i in range(n - 1, -1, -1):
        for j in range(-1, i):
            T[(i, j)] = T[(i + 1, j)]  # skip
            if j == -1 or abs(a[i] - a[j]) <= 1:
                T[(i, j)] = max(T[(i, j)], 1 + T[(i + 1, i)])  # take
    return T
```

**Complexity.** Θ(n²) time and space.

### Part 3. Recover the subsequence

**Question.** Return the subsequence itself.

**Idea.** Start at `(0, -1)`. At each `i`, if taking `a[i]` is allowed and explains the value in the cell, take it.

```python
def computeLSS(a):
    T = memoizeLSS(a)
    j, seq = -1, []
    for i in range(len(a)):
        allowed = j == -1 or abs(a[i] - a[j]) <= 1
        if allowed and T[(i, j)] == 1 + T[(i + 1, i)]:
            seq.append(a[i])
            j = i
    return seq
```

**Complexity.** Θ(n²) to fill, Θ(n) to walk.

## Problem 2: Closest subset sum without exceeding N

Choose a subset of S (each element at most once) whose sum is as close to N as possible without going over.

### A. Recurrence

**Question.** Complete `targetSum(S[i..k], T̂)`: the smallest gap still reachable.

$$
\text{ts}(i, \hat T)=\begin{cases}
\infty & \hat T<0\\
\hat T & i>k \text{ and } \hat T\ge 0\\
\min\big(\text{ts}(i+1,\hat T),\ \text{ts}(i+1,\hat T-S_i)\big) & \text{otherwise}
\end{cases}
$$

**Idea.** Skip `S[i]`, or take it and reduce the remaining target. Overshooting costs ∞, so it never wins.

```python
def targetSum(S, i, tgt):
    if tgt < 0:
        return float("inf")
    if i == len(S):
        return tgt
    return min(targetSum(S, i + 1, tgt), targetSum(S, i + 1, tgt - S[i]))
```

**Complexity.** O(2ᵏ).

### B. Memoize

**Question.** Fill `T[(i, j)]` for `0 <= i <= len(S)`, `0 <= j <= tgt`.

**Idea.** Base row `i = len(S)`: the gap is `j`. Fill upwards. Only look up "take" when `S[i] <= j`.

```python
def memoTargetSum(S, tgt):
    k = len(S)
    T = {(k, j): j for j in range(tgt + 1)}
    for i in range(k - 1, -1, -1):
        for j in range(tgt + 1):
            T[(i, j)] = T[(i + 1, j)]  # skip
            if S[i] <= j:
                T[(i, j)] = min(T[(i, j)], T[(i + 1, j - S[i])])  # take
    return T
```

**Complexity.** Θ(k·N) time and space. This is *pseudo-polynomial*: it grows with the value of N, not with the number of bits needed to write N.

### C. Recover the subset

**Question.** Return the chosen elements.

**Idea.** Walk from `(0, tgt)`. If taking `S[i]` gives the same gap as the current cell, take it.

```python
def getBestTargetSum(S, tgt):
    T = memoTargetSum(S, tgt)
    j, res = tgt, []
    for i in range(len(S)):
        if S[i] <= j and T[(i, j)] == T[(i + 1, j - S[i])]:
            res.append(S[i])
            j -= S[i]
    return res
```

**Complexity.** Θ(k·N) to fill, Θ(k) to walk.
