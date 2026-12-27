# Problem Set 3: worked solutions

Greedy algorithms: makespan scheduling. The code blocks run in order inside `problem-set-3.ipynb` (same folder).

## Question 1: Expression for M_j

**Question.** Total time on processor `j`.

**Answer.** $M_j = \sum_{i \,:\, A_i = j} T_i$, the sum of the times of the jobs assigned to `j`.

## Question 2: The example assignment

**Question.** Times `[2,2,2,2,2,2,3]`, m = 3, assignment `[1,1,2,2,3,3,2]`. Find the loads and makespan. Can we do better?

**Answer.** Loads are 4, 7, 4, so the makespan is **7**. Better: `[1,1,1,2,2,2,3]` gives loads 6, 6, 3, so the makespan is **6**.

6 is optimal: the total is 15, so some processor gets at least 5. The loads are sums of 2s plus at most one 3, and three loads of at most 5 (4, 4, 5) total only 13.

## Problem A: Makespan of an assignment

**Question.** Compute the makespan. Processors are numbered `0..m-1`.

**Idea.** Add each job to its processor's total, then take the maximum.

```python
def compute_makespan(times, m, assign):
    load = [0] * m
    for t, p in zip(times, assign):
        load[p] += t
    return max(load)
```

**Complexity.** Θ(n + m).

## Question 3: Number of assignments, n = 1000, m = 10

**Answer.** Each job has `m` independent choices: $m^n = 10^{1000}$.

## Question 4: Running time of greedy, and which data structure

**Answer.**
- Scanning for the least-loaded processor each time: Θ(nm).
- With a **min-heap** keyed on load: each job is one pop and one push, O(log m), so **Θ(n log m)** in total.

Reading the minimum is Θ(1), but *removing* it is Θ(log m). (The notebook's Answer 4 says extract-min is Θ(1).)

## Problem B: Greedy makespan

**Question.** Give each job, in order, to the least-loaded processor. Return the assignment and makespan.

```python
from heapq import heappop, heappush


def greedy_makespan_min(times, m):
    heap = [(0, p) for p in range(m)]  # (load, processor); already a valid heap
    assign = []
    for t in times:
        load, p = heappop(heap)
        assign.append(p)
        heappush(heap, (load + t, p))
    return assign, max(load for load, _ in heap)
```

**Complexity.** Θ(m + n log m).

## Question 5: A case where greedy is not optimal

**Question.** Give times where greedy is strictly worse than the best.

**Answer.** m = 2, times `[1, 1, 2]`.
- Greedy: the two 1s go to different processors, then the 2 makes one load **3**.
- Optimal: `{1,1}` and `{2}`, makespan **2**.

**Idea.** A long job arriving last ruins the balance. In general: many unit jobs followed by one big one.

## Question 6: The least-loaded processor is at or below average

**Question.** Prove that when greedy picks processor `j`, $M_j \le \frac1m(T_1+\dots+T_n)$.

**Proof.** `M_j` is the minimum, so `M_j ≤ M_k` for all `k`. Summing over the `m` processors:

$$m M_j \le \sum_k M_k = T_1+\dots+T_{i-1} \le \sum_{t=1}^n T_t.$$

Divide by `m`.

### The bound this gives (worth remembering)

Let job `i` be the last one placed on the busiest processor, and T\* the optimal makespan.

$$T_g \le \tfrac1m\sum_{t\ne i} T_t + T_i = \tfrac1m\sum_t T_t + \left(1-\tfrac1m\right)T_i \le \left(2-\tfrac1m\right)T^*$$

since both the average and the longest job are at most T\*.

## Question 7: Does sorting the jobs help?

**Question.** Should jobs be sorted first, and in which order?

**Answer.** Yes, **descending** (longest first). The small jobs come last and even out the loads. Ascending is the bad order: the biggest job lands on already balanced processors.

**Why.** If the busiest processor has at least two jobs, its last job `i` was placed after `m` others that are at least as long, so two of the first `m+1` jobs share a processor in any schedule and `T_i ≤ T*/2`. Then `T_g ≤ T* + T*/2 = 1.5 T*`. (With one job, greedy is already optimal.) The tight bound is 4/3 − 1/(3m).

**Note.** Sorting needs all jobs up front (offline) and adds Θ(n log n).
