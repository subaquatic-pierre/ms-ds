# Problem Set 3: Worked Solutions

## Problem 1: number of forms, $P(Y = y) = ky$, $y = 1, \dots, 5$

| Part | Working                                                     | Answer     |
| ---- | ----------------------------------------------------------- | ---------- |
| a    | Probabilities sum to 1: $k(1+2+3+4+5) = 15k = 1$            | **1/15**   |
| b    | $P(Y \le 3) = (1+2+3)/15$                                   | **6/15**   |
| c    | $P(2 \le Y \le 4) = (2+3+4)/15$                             | **9/15**   |
| d    | $y^2/50$ sums to $55/50 = 1.1$, not 1                       | **FALSE**  |

## Problem 2: chess, first to 9 wins

### a) Possible values of $X$

At least 9 games. At most 17, since after 16 games it can be 8 all. So **9 to 17**.

### b) Which distribution

**5, negative binomial** (store it as the number `5`, not the text `"5"`). The match ends at game $x$ when either player gets their 9th win.

$$P(X = x) = \binom{x-1}{8}\left[p^9 (1-p)^{x-9} + (1-p)^9 p^{x-9}\right]$$

### c) $P(X = 12)$ with $p = .5$

$$2\binom{11}{8}(.5)^{12} \approx \mathbf{.0806}$$

## Problem 3: leading digit, $f(x) = \log_{10}\frac{x+1}{x}$

```r
x <- 1:9
round(sum(x * log10((x + 1) / x)), 2)   # 3.44
```

## Problem 4: unfair coin, $p = .6$

Both count **failures before a success**, with mean $r(1-p)/p$.

### a) Flips before the first head ($r = 1$)

$$0.4 / 0.6 \approx \mathbf{0.67}$$

### b) Tails before the third head ($r = 3$)

$$3(0.4)/0.6 = \mathbf{2}$$
