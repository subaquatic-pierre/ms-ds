# Problem Set 1: Worked Solutions

## Problem 1: shopping

$P(A) = .30$ (apples), $P(B) = .45$ (milk), $P(C) = .40$ (bread), $P(A \cap B) = .20$, $P(B \cap C) = .25$, $P(A \cap C) = .12$, $P(A \cap B \cap C) = .07$.

### a) Sample space and events

Each digit says whether apples, milk, bread were bought. An event contains every outcome with a 1 in its place.

```r
S <- c(000, 100, 010, 001, 110, 101, 011, 111)
A <- c(100, 101, 110, 111)
B <- c(010, 110, 011, 111)
C <- c(001, 101, 011, 111)
```

### b) At least one item

Add the singles, subtract the pairs, add back the triple:

$$.30 + .45 + .40 - .20 - .25 - .12 + .07 = \mathbf{.65}$$

### c) None

$$1 - .65 = \mathbf{.35}$$

### d) Milk and bread, but not apples

$$P(B \cap C) - P(A \cap B \cap C) = .25 - .07 = \mathbf{.18}$$

## Problem 2: multiple choice test, 20 questions, 5 options

### a) Ways to complete it

5 choices, 20 times over: $\mathbf{5^{20}}$.

### b) At least 14 right by guessing

Binomial with $n = 20$, $p = .2$:

```r
round(sum(dbinom(14:20, 20, 0.2)), 7)   # 1.8e-06
```

### c) At least 14 right when each is known with probability .9

```r
round(sum(dbinom(14:20, 20, 0.9)), 4)   # 0.9976
```

**Thought question.** A student who knows 90% of the material almost always scores at least 14, while a guesser almost never does. So 20 questions separates these two well. It is less able to separate students whose knowledge is close together.

## Problem 3: interview 6 of 45 (20 day, 15 swing, 10 night)

### a) Size of the sample space

Order does not matter: $\binom{45}{6} = \mathbf{8145060}$.

### b) All 6 from day shift

$$\binom{20}{6} \Big/ \binom{45}{6} \approx \mathbf{.00476}$$

Choosing one at a time without replacement gives the same value. If it happened, you would suspect the choice was not random.

### c) All 6 from the same shift

The three cases cannot overlap, so add them:

$$\frac{\binom{20}{6} + \binom{15}{6} + \binom{10}{6}}{\binom{45}{6}} \approx \mathbf{.0054}$$

### d) At least one shift unrepresented

$B_1, B_2, B_3$: no one from day, swing, night.

| Event                | Choose from                 | Count          |
| -------------------- | --------------------------- | -------------- |
| $B_1$                | swing + night (25)          | $\binom{25}{6}$ |
| $B_2$                | day + night (30)            | $\binom{30}{6}$ |
| $B_3$                | day + swing (35)            | $\binom{35}{6}$ |
| $B_1 \cap B_2$       | night only (10)             | $\binom{10}{6}$ |
| $B_1 \cap B_3$       | swing only (15)             | $\binom{15}{6}$ |
| $B_2 \cap B_3$       | day only (20)               | $\binom{20}{6}$ |

All three at once is impossible. Add the singles and subtract the pairs, then divide by $\binom{45}{6}$: **.2885**.

**Note:** $A_1^c$ means "not all 6 are from day". $B_1$ means "none are from day". They are different events.
