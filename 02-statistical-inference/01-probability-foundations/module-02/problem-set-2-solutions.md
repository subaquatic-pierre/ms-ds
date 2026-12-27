# Problem Set 2: Worked Solutions

## Problem 1: race squad (12 women, 9 men, pick 5)

Exactly 3 women means 3 women **and** 2 men:

$$\frac{\binom{12}{3}\binom{9}{2}}{\binom{21}{5}} \approx \mathbf{.389}$$

## Problem 2: fingerprints

$G$ = guilty, $F$ = prints found. $P(G) = .5$, $P(F \mid G) = .85$, $P(F \mid G^c) = .30$.

### a) Prints found (law of total probability)

$$P(F) = (.85)(.5) + (.30)(.5) = \mathbf{.575}$$

### b) Guilty given prints (Bayes)

$$P(G \mid F) = \frac{(.85)(.5)}{.575} \approx \mathbf{.739}$$

### c) Guilty given no prints

$$P(G \mid F^c) = \frac{(.15)(.5)}{1 - .575} \approx \mathbf{.176}$$

## Problem 3: Yahtzee

### a) All five dice the same

6 such rolls out of $6^5$: $6 / 6^5 \approx \mathbf{.0008}$.

### b) Hold 2, 3, 4 and re-roll two dice

A straight needs at least one 1 or one 5. Use the complement: both dice avoid 1 and 5.

$$1 - (4/6)^2 \approx \mathbf{.556}$$

### c) Small straight (exactly four in a row) on the first roll

960 of the $6^5 = 7776$ rolls have four in a row but not five: $960 / 7776 \approx \mathbf{.123}$.

```r
rolls <- expand.grid(rep(list(1:6), 5))
has_run <- function(d, n) any(sapply(1:(7 - n), function(s) all(s:(s + n - 1) %in% d)))
sum(apply(rolls, 1, function(d) has_run(d, 4) && !has_run(d, 5)))   # 960
```

## Problem 4: Boulder adults

$A$ = PhD (.03), $B$ = bachelor's or more (.45), $C$ = employed full-time (.75).

### a) Can $P(A \cap B) = .03$?

**TRUE.** Every PhD holder has a bachelor's degree, so $A \cap B = A$.

### b) $P(B \cap C)$, given $P(B \cup C) = .75$

$$P(B \cap C) = .45 + .75 - .75 = \mathbf{.45}$$

### c) $P(B \mid C)$

$$\frac{P(B \cap C)}{P(C)} = \frac{.45}{.75} = \mathbf{.60}$$
