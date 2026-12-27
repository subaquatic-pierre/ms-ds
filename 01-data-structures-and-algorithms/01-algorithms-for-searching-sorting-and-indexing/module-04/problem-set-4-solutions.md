# Problem Set 4: Worked Solutions

Topics: count-min sketch and Bloom filter, on *The Great Gatsby* and *War and Peace*.

*Checked: the code passes the notebook's visible tests. Written answers and complexities are reasoned, not machine-checked.*

## Setup (given in the notebook)

A random prime `p` (Miller-Rabin), random `a`, `b`, and `h(n) = (a·n + b) mod p`. Strings go through Python's `hash` first. Always take the result `% m`.

Python's `hash` of a string changes between runs, so exact counts from a sketch or filter differ each time.

## Problem 1: Count-min sketch

### (A) Code: `increment` and `approximateCount`

**Idea:** count words in a small array of counters. Collisions only **add**, so each bank overestimates. Take the minimum over several independent banks.

```python
class CountMinSketch:
    def __init__(self, num_counters):
        self.m = num_counters
        self.hash_fun_rep = get_random_hash_function()
        self.counters = [0] * self.m

    def increment(self, word):
        self.counters[hash_string(self.hash_fun_rep, word) % self.m] += 1

    def approximateCount(self, word):
        return self.counters[hash_string(self.hash_fun_rep, word) % self.m]
```

Given in the notebook, the query over `k` banks:

```text
approximate_count(word) = min over banks of bank.approximateCount(word)
```

**Complexity:** Θ(k) per update or query (hashing the word aside), Θ(k·m) space.

**Guarantee:** estimate `>=` true count, always.

### (B) `k = 5` banks, `m = 5000`, `N = 2.5×10⁵` words. P(error `>= 80`)?

**At most about 0.095**, for a given word.

1. One bank: each other word lands in your counter with probability `1/m`, so expected error `<= N/m = 50`.
2. Markov: `P(error >= 80) <= 50/80 = 5/8`.
3. The minimum is wrong by 80 only if **all 5** banks are: `(5/8)⁵ ≈ 0.095`.

This is an upper bound, and a loose one. Real error rates are usually far lower.

## Problem 2: Bloom filter

### Code: `insert` and `member`

**Idea:** a bit array and `k` hash functions. Insert sets `k` bits. A word is "present" only if all its `k` bits are set.

```python
class BloomFilter:
    def __init__(self, nbits, nhash):
        self.bits = [False] * nbits
        self.m = nbits
        self.k = nhash
        self.hash_fun_reps = [get_random_hash_function() for _ in range(nhash)]

    def insert(self, word):
        for f in self.hash_fun_reps:
            self.bits[hash_string(f, word) % self.m] = True

    def member(self, word):
        return all(self.bits[hash_string(f, word) % self.m] for f in self.hash_fun_reps)
```

**Complexity:** Θ(k) per operation, `m` bits of space.

**Guarantee:** no false negatives. False positives are possible, so the common-word count is `>=` the exact one (115,671).

### (B) `m = 100000`, `k = 5`, `n = 10000`. P(all `k` bits set)?

**About 0.0094 (≈ 1% false positives).**

1. A given bit stays 0 with probability `(1 - 1/m)^(kn) ≈ e^(-kn/m) = e^(-0.5) ≈ 0.607`.
2. So it is set with probability `≈ 0.393`.
3. All 5 set: `0.393⁵ ≈ 0.0094`.

*Great Gatsby* has about 8,500 distinct words of length 5 or more. Repeats set no new bits, so the real rate here is a bit lower (about 0.0049).

## Remember

| | Count-min sketch | Bloom filter |
|---|---|---|
| Answers | how many? | seen before? |
| Error | overcounts only | false positives only |
| Combine hashes with | minimum | AND |
