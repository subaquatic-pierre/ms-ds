# Module 6 Notes: The Central Limit Theorem

## 0. Key terms

| Term                  | Meaning                                                    |
| --------------------- | ---------------------------------------------------------- |
| Random sample (iid)   | Independent rvs that all have the same distribution.       |
| Estimator             | A summary of the sample used to estimate an unknown value. |
| Sample mean $\bar X$  | The sum of the sample values divided by $n$.               |
| Sampling distribution | The distribution of an estimator such as $\bar X$.         |
| Central Limit Theorem | For large $n$, $\bar X$ is approximately normal.           |

## 1. Random samples and the sample mean

**Why.** Often we do not know a population's distribution, mean or variance, so we estimate them from a sample.

$X_1, \dots, X_n$ are a **random sample** if they are independent and identically distributed (iid).

$$\bar X = \frac{1}{n} \sum_{k=1}^{n} X_k$$

$\bar X$ estimates $\mu$. It is itself a random variable, because a different sample gives a different value.

## 2. Mean and variance of the sample mean

If $E(X_k) = \mu$ and $V(X_k) = \sigma^2$:

$$E(\bar X) = \mu \qquad V(\bar X) = \frac{\sigma^2}{n} \qquad \sigma_{\bar X} = \frac{\sigma}{\sqrt n}$$

A bigger sample gives a narrower distribution around $\mu$.

**Law of Large Numbers.** Under most conditions, $\bar X$ converges to $\mu$ as $n \to \infty$.

## 3. Sampling distribution

The distribution of $\bar X$ depends on the sample size, the population distribution and the sampling method. In general we do not know its shape, except in the cases below.

## 4. Normal populations

These are exact for **any** $n$:

| If                                                        | Then                                                                          |
| --------------------------------------------------------- | ----------------------------------------------------------------------------- |
| $X_i$ iid $N(\mu, \sigma^2)$                              | $\bar X \sim N(\mu, \sigma^2/n)$                                              |
| $X_i$ independent $N(\mu_i, \sigma_i^2)$                  | $\sum X_i \sim N\left(\sum \mu_i, \sum \sigma_i^2\right)$                     |
| $X_i$ independent $N(\mu_i, \sigma_i^2)$, constants $c_i$ | $\sum c_i X_i \sim N\left(\sum c_i \mu_i, \sum c_i^2 \sigma_i^2\right)$       |

Add the **variances**, not the standard deviations.

**Example: errands.** Three shopping times and the walking time are independent: $N(15, 16)$, $N(5, 1)$, $N(8, 4)$ and $N(12, 9)$. You leave at 10:00. By what time are you back with probability .99?

$$T_0 \sim N(15 + 5 + 8 + 12,\; 16 + 1 + 4 + 9) = N(40, 30)$$

$$P(T_0 \le t) = .99 \;\Rightarrow\; \frac{t - 40}{\sqrt{30}} = 2.33 \;\Rightarrow\; t = 52.76 \text{ minutes}$$

So back by about **10:53**. (R gives 52.74, because 2.33 is a rounded table value.)

## 5. Central Limit Theorem

Take a random sample with $E(X_i) = \mu$ and $V(X_i) = \sigma^2$, from **any** such distribution. If $n$ is large enough:

$$\bar X \approx N\left(\mu, \frac{\sigma^2}{n}\right)$$

- The larger $n$ is, the better the approximation.
- Rule of thumb: $n \ge 30$. How large it needs to be depends on the shape of the population.
- It helps explain why many things look normal. A measurement error, for instance, is the sum of many small errors.

**Recipe:** find $\mu$ and $\sigma^2/n$, standardise with $Z = (\bar X - \mu) / (\sigma/\sqrt n)$, then use $\Phi$.

## 6. Using the CLT

**Example: fertiliser bags.** 50 bags are weighed, with $E(X_i) = 25$ kg and $V(X_i) = .5$. Then $\bar X \approx N(25, .01)$.

$$P(24.75 \le \bar X \le 25.25) = P(-2.5 \le Z \le 2.5) \approx .9876$$

**If the bags are underfilled**, with $E(X_i) = 24.5$, the same range gives

$$P(2.5 \le Z \le 7.5) = \Phi(7.5) - \Phi(2.5) \approx .0062$$

So a sample mean in that range would be very unlikely.

**Example: exam scores.** In a class of 36, each student scores at least 80% with probability .53. Find $P(X \ge 20)$, where $X$ counts those students.

$X$ is binomial, a sum of 36 zero-or-one variables, so it is approximately $N(np, np(1-p)) = N(19.08, 8.97)$. With the continuity correction:

$$P(X \ge 20) = 1 - P(X \le 19.5) = 1 - \Phi(.14) \approx .4443$$

(The exact binomial sum is .4457.)

## 7. Cheat sheet

| Quantity                   | Formula                                    |
| -------------------------- | ------------------------------------------ |
| Sample mean                | $\bar X = \frac{1}{n}\sum X_k$             |
| Mean of $\bar X$           | $\mu$                                      |
| Variance of $\bar X$       | $\sigma^2 / n$                             |
| CLT                        | $\bar X \approx N(\mu, \sigma^2/n)$        |
| Sum of $n$ iid rvs (CLT)   | $\approx N(n\mu, n\sigma^2)$               |

| Task                  | R                               |
| --------------------- | ------------------------------- |
| $P(\bar X \le x)$     | `pnorm(x, mu, sigma / sqrt(n))` |
| Value with area $p$   | `qnorm(p, mean, sd)`            |
