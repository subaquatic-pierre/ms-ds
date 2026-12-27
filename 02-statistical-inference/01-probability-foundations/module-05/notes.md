# Module 5 Notes: Joint Distributions and Covariance

## 0. Key terms

| Term                  | Meaning                                                          |
| --------------------- | ---------------------------------------------------------------- |
| Joint distribution    | The probabilities for two or more rvs taken together.            |
| Marginal distribution | The distribution of one rv on its own, taken from the joint one. |
| Independent rvs       | The joint pmf or pdf is the product of the marginals.            |
| Covariance            | How two rvs vary together.                                       |
| Correlation           | Covariance rescaled to lie between -1 and 1.                     |

## 1. Expected value of a function

| $X$        | $E(g(X))$                              |
| ---------- | -------------------------------------- |
| Discrete   | $\sum_k g(k)\,P(X = k)$                |
| Continuous | $\int_{-\infty}^{\infty} g(x) f(x)\,dx$ |

For a straight-line function you only need $E(X)$ and $V(X)$:

$$E(aX + b) = aE(X) + b \qquad V(aX + b) = a^2 V(X)$$

Adding $b$ shifts the values but does not change the spread, so it drops out of the variance.

**Example: tuition.** $X$ = number of courses a student takes.

| $x$    | 1   | 2   | 3   | 4   | 5   | 6   | 7   |
| ------ | --- | --- | --- | --- | --- | --- | --- |
| $p(x)$ | .01 | .03 | .13 | .25 | .39 | .17 | .02 |

A student pays \$500 per course plus a \$100 fee. $E(X) = 4.57$, so

$$E(500X + 100) = 500(4.57) + 100 = \$2385$$

## 2. Joint pmf (discrete)

$$p(x, y) = P(X = x, Y = y)$$

**Example: insurance.** $x$ is the auto deductible and $y$ the home deductible.

|                 | $y = 0$ | $y = 100$ | $y = 200$ | $P(X = x)$ |
| --------------- | ------- | --------- | --------- | ---------- |
| $x = 100$       | .20     | .10       | .20       | **.50**    |
| $x = 250$       | .05     | .15       | .30       | **.50**    |
| $P(Y = y)$      | **.25** | **.25**   | **.50**   | 1          |

**Marginal pmfs** are the totals in the margins: add across a row for $X$, down a column for $Y$.

## 3. Joint pdf (continuous)

$f(x, y)$ gives probabilities as a volume over a region:

$$P(a \le X \le b,\; c \le Y \le d) = \int_a^b \int_c^d f(x, y)\,dy\,dx$$

## 4. Independence

$X$ and $Y$ are independent if this holds for **all** $x$ and $y$:

| Discrete                             | Continuous            |
| ------------------------------------ | --------------------- |
| $P(X = x, Y = y) = P(X = x)\,P(Y = y)$ | $f(x, y) = f(x)\,f(y)$ |

**Insurance:** $P(X = 100, Y = 100) = .10$, but $P(X = 100)\,P(Y = 100) = (.5)(.25) = .125$. One failing pair is enough: **not independent**.

**Example: two light bulbs.** $X_1 \sim \text{Exp}(1/2000)$ and $X_2 \sim \text{Exp}(1/3000)$ are independent. The room is dark after 4000 hours if both have failed:

$$P(X_1 \le 4000)\,P(X_2 \le 4000) = (1 - e^{-2})(1 - e^{-4/3}) \approx .6367$$

(The slide shows .6368.)

## 5. Covariance

Measures how two rvs that are not independent move together.

$$Cov(X, Y) = E[(X - \mu_X)(Y - \mu_Y)]$$

**Use this to calculate it:**

$$Cov(X, Y) = E(XY) - E(X)\,E(Y)$$

| Covariance | Meaning                                                     |
| ---------- | ----------------------------------------------------------- |
| Positive   | $X$ and $Y$ tend to be above (or below) their means together. |
| Negative   | When one is above its mean, the other tends to be below.    |
| Near 0     | No strong **linear** relationship.                          |

- Independent $\Rightarrow Cov(X, Y) = 0$.
- The reverse does not hold: $X$ and $Y$ can be strongly related, but not in a straight line, and still have covariance near 0.

**Insurance:** $E(X) = 175$, $E(Y) = 125$. Add $x \cdot y \cdot p(x, y)$ over the table (the $y = 0$ column adds nothing):

$$E(XY) = 100(100)(.10) + 100(200)(.20) + 250(100)(.15) + 250(200)(.30) = 23750$$

$$Cov(X, Y) = 23750 - (175)(125) = 1875$$

## 6. Correlation

A scaled covariance, always between $-1$ and $1$:

$$\rho_{X,Y} = \frac{Cov(X, Y)}{\sigma_X\,\sigma_Y}$$

| Case                 | $\rho$ |
| -------------------- | ------ |
| Independent          | 0      |
| $Y = aX + b$, $a > 0$ | 1      |
| $Y = aX + b$, $a < 0$ | -1     |

**Insurance:** $V(X) = 75^2$ and $V(Y) = 6875$, so

$$\rho = \frac{1875}{75\sqrt{6875}} \approx .30$$

## 7. Combining two rvs

$$E(aX + bY) = aE(X) + bE(Y)$$

$$V(aX + bY) = a^2 V(X) + b^2 V(Y) + 2ab\,Cov(X, Y)$$

The first always holds. In the second, the $Cov$ term drops out if $X$ and $Y$ are independent.

## 8. Cheat sheet

| Quantity            | Formula                                     |
| ------------------- | ------------------------------------------- |
| Linear, mean        | $E(aX + b) = aE(X) + b$                     |
| Linear, variance    | $V(aX + b) = a^2 V(X)$                      |
| Sum, mean           | $E(aX + bY) = aE(X) + bE(Y)$                |
| Sum, variance       | $a^2 V(X) + b^2 V(Y) + 2ab\,Cov(X, Y)$      |
| Covariance          | $E(XY) - E(X)E(Y)$                          |
| Correlation         | $Cov(X, Y) / (\sigma_X \sigma_Y)$           |
| Independence        | joint = product of the marginals            |
