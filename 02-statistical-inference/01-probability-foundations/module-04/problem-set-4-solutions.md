# Problem Set 4: Worked Solutions

## Problem 1: car accidents, Poisson with $\lambda = 5$ per week

The waiting time $T$ (in weeks) to the next accident is exponential with $\lambda = 5$, and $P(T \ge t) = e^{-5t}$.

### a) More than 6 accidents in a week

```r
round(1 - ppois(6, 5), 4)   # 0.2378
```

### b) At least one week until an accident

$$P(T \ge 1) = e^{-5} \approx \mathbf{.0067}$$

### c) No accidents for another two weeks, after two quiet weeks

The exponential is memoryless, so the first two weeks do not matter:

$$P(T \ge 2) = e^{-10} \approx \mathbf{.000045}$$

## Problem 2: \$1/4 for sure, or $1/X$ for a die roll $X$

$$E\left(\frac1X\right) = \frac16\left(1 + \tfrac12 + \tfrac13 + \tfrac14 + \tfrac15 + \tfrac16\right) \approx .408$$

That beats .25, so choose **option 2**. Note that $E(1/X)$ is not $1/E(X)$.

## Problem 3: time to failure, $f(x) = ce^{-x/50}$ for $x > 0$

This is exponential with $\lambda = 1/50$.

| Part | Working                                       | Answer     |
| ---- | --------------------------------------------- | ---------- |
| a    | The density must integrate to 1, so $c = \lambda$ | **1/50**   |
| b    | $P(X \ge 100) = e^{-100/50} = e^{-2}$         | **.135**   |
| c    | $E(X) = 1/\lambda$                            | **50 hours** |
