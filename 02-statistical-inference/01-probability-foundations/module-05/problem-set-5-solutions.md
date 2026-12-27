# Problem Set 5: Worked Solutions

## Problem 1

**Given:** $E(X) = 3$, $sd(X) = 4$, $E(Y) = 1$, $sd(Y) = 2$, $corr(X, Y) = 0.5$.

**First get the variances and the covariance.**

$$V(X) = 4^2 = 16 \qquad V(Y) = 2^2 = 4$$

$$Cov(X, Y) = \rho\,\sigma_X \sigma_Y = (0.5)(4)(2) = 4$$

**Rules used** (added constants shift the mean, but do not change the variance):

$$E(aX + bY + c) = aE(X) + bE(Y) + c$$

$$V(aX + bY + c) = a^2 V(X) + b^2 V(Y) + 2ab\,Cov(X, Y)$$

### a) $E(X + 3Y + 1)$

$$= 3 + 3(1) + 1 = \mathbf{7}$$

### b) $sd(4X + 2Y + 2)$

$$V = 4^2(16) + 2^2(4) + 2(4)(2)(4) = 256 + 16 + 64 = 336$$

$$sd = \sqrt{336} \approx \mathbf{18.33}$$

### c) $E(3X - 2Y - 10)$

$$= 3(3) - 2(1) - 10 = \mathbf{-3}$$

### d) $sd(3X - 3Y - 5)$

Here $b = -3$, so the covariance term is negative.

$$V = 3^2(16) + (-3)^2(4) + 2(3)(-3)(4) = 144 + 36 - 72 = 108$$

$$sd = \sqrt{108} \approx \mathbf{10.39}$$

## Problem 2

**Start with the marginals** (row and column totals).

|            | $y = 7$ | $y = 9$ | $y = 10$ | $P(X = x)$ |
| ---------- | ------- | ------- | -------- | ---------- |
| $x = 7$    | 0.05    | 0.05    | 0.10     | **0.20**   |
| $x = 9$    | 0.05    | 0.10    | 0.35     | **0.50**   |
| $x = 10$   | 0       | 0.20    | 0.10     | **0.30**   |
| $P(Y = y)$ | **0.10** | **0.35** | **0.55** | 1         |

### a) $Cov(X, Y)$

$$E(X) = 7(.20) + 9(.50) + 10(.30) = 8.9$$

$$E(Y) = 7(.10) + 9(.35) + 10(.55) = 9.35$$

$E(XY)$ adds $x \cdot y \cdot p(x, y)$ over all nine cells:

| $x$ \ $y$ | 7                 | 9                 | 10                |
| --------- | ----------------- | ----------------- | ----------------- |
| 7         | 49(.05) = 2.45    | 63(.05) = 3.15    | 70(.10) = 7.0     |
| 9         | 63(.05) = 3.15    | 81(.10) = 8.1     | 90(.35) = 31.5    |
| 10        | 70(0) = 0         | 90(.20) = 18.0    | 100(.10) = 10.0   |

$$E(XY) = 83.35$$

$$Cov(X, Y) = 83.35 - (8.9)(9.35) = \mathbf{0.135}$$

### b) $Cov(U, V)$ with $U = 100X$, $V = 100Y$

$$Cov(aX, bY) = ab\,Cov(X, Y)$$

$$Cov(U, V) = (100)(100)(0.135) = \mathbf{1350}$$

### c) Correlations

$$E(X^2) = 49(.20) + 81(.50) + 100(.30) = 80.3 \qquad V(X) = 80.3 - 8.9^2 = 1.09$$

$$E(Y^2) = 49(.10) + 81(.35) + 100(.55) = 88.25 \qquad V(Y) = 88.25 - 9.35^2 = 0.8275$$

$$\rho_{X,Y} = \frac{0.135}{\sqrt{(1.09)(0.8275)}} \approx \mathbf{0.142}$$

Changing units multiplies the covariance and $\sigma_U \sigma_V$ by the same 10000, so they cancel:

$$\rho_{U,V} = \rho_{X,Y} \approx \mathbf{0.142}$$

Covariance depends on the units; correlation does not.
