# Module 3 Notes: Discrete Random Variables

## 0. Key terms

| Term                        | Meaning                                                                                                                         |
| --------------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| Sample space $S$            | The set of all possible outcomes of an experiment (for two coin flips: HH, HT, TH, TT).                                         |
| Event                       | Any subset of $S$, for example "at least one head".                                                                             |
| Trial                       | One run of a simple experiment, such as one coin flip or one donor test.                                                        |
| Bernoulli trial             | A trial with exactly two outcomes, success or failure. "Success" only means "the outcome we are counting", not that it is good. |
| Independent                 | Knowing the result of one trial tells you nothing about any other trial.                                                        |
| Support                     | The set of values an rv can actually take. Outside the support the probability is 0.                                            |
| Parameter                   | A number that fixes which member of a distribution family you have, such as $p$, $n$ or $r$.                                    |
| Distribution                | The full description of how probability is spread over the values of an rv (its pmf or cdf).                                    |
| $X \sim \text{Name}(\dots)$ | Read "$X$ has the distribution of". It states the family and its parameters in one line.                                        |
| Moment                      | An average of a power of $X$. The first moment is $E(X)$, the second moment is $E(X^2)$.                                        |

## 1. Random variables

**What it is.** The outcomes of an experiment are often not numbers (heads, a matched donor, a defective board). A random variable turns each outcome into a number, so we can use arithmetic, averages and formulas on the results. The word "random" refers to the outcome. The variable itself is just a rule.

**What it is for.** It lets us ask numeric questions such as "how many heads?" or "how many tests until a match?" and give each possible answer a probability.

- A **random variable (rv)** is a function that maps outcomes in the sample space $S$ to the real numbers: $X : S \to \mathbb{R}$.
- **Discrete** rv: the set of possible values is discrete (countable). Example: $Y$ = number of heads in 100 flips, with values $0, 1, \dots, 100$.
- **Continuous** rv: the set of possible values is a whole interval. Examples: $T$ = time between two customers entering a store, $U$ = a random number from $[-5, 5]$.
- An rv can also be a mix of the two.
- Discrete rvs fall into named families. Each family models many real situations.

## 2. Probability mass function (pmf)

**What it is.** The pmf is a list (or formula) that gives the probability of each exact value the rv can take. "Mass" is the picture: each value carries a lump of probability, and the lumps add up to 1.

**What it is for.** It is the complete description of a discrete rv. Once you have the pmf you can compute any probability, the mean and the variance. A pmf only works for discrete rvs, because for continuous rvs the probability of any single exact value is 0.

The pmf of a discrete rv $X$:

$$p_X(x) = P(X = x) = P(\{s \in S : X(s) = x\})$$

Properties, which come straight from the probability axioms:

| Property                                                  | Axiom   |
| --------------------------------------------------------- | ------- |
| $0 \le P(X = x) \le 1$                                    | Axiom 1 |
| $\sum_x P(X = x) = P(S) = 1$                              | Axiom 2 |
| $P(X = a \cup X = b) = P(X = a) + P(X = b)$ for $a \ne b$ | Axiom 3 |

Worked idea: two dice, $X$ = sum, values $2, \dots, 12$.

- $P(X=2) = P(X=12) = 1/36$, rising by $1/36$ each step to $P(X=7) = 6/36$, then symmetric back down.
- The pmf sums to 1.

Using the pmf: to get the probability of an event, add the pmf values of the outcomes in it.

- Lab with 6 computers, $X$ = number in use, pmf $.05, .10, .15, .25, .20, .15, .10$ for $x = 0..6$.
- At most 2 in use: $P(X \le 2) = .05 + .10 + .15 = .30$.
- At least 3 in use: $P(X \ge 3) = 1 - P(X \le 2) = .70$. The **complement** shortcut is often easier.
- 3 or 4 free means $X = 3$ or $X = 2$: $.25 + .15 = .40$. Translate the wording into values of $X$ first.

## 3. Cumulative distribution function (cdf)

**What it is.** The cdf gives the probability that $X$ is **at most** a value $y$: a running total of the pmf from the smallest value up to $y$.

**What it is for.** It answers "less than or equal" questions directly, for example $P(X \le 2)$. Interval probabilities follow from it: $P(a < X \le b) = F(b) - F(a)$. Unlike the pmf, the cdf is defined for every rv, discrete or continuous, so it is the common language across both.

$$F(y) = P(X \le y) = \sum_{x \le y} P(X = x)$$

- For a discrete rv the cdf is a **step function**. It jumps at each possible value and is flat in between.
- It is 0 below the smallest value and 1 from the largest value on.
- Lab example: $F(y) = 0$ for $y<0$; $.05$ on $[0,1)$; $.15$ on $[1,2)$; $.30$ on $[2,3)$; $.55$ on $[3,4)$; $.75$ on $[4,5)$; $.90$ on $[5,6)$; $1$ for $y \ge 6$.
- Intervals are closed on the left: at a jump the cdf takes the **higher** value, because of the "$\le$".

## 4. Expected value

**What it is.** The expected value (also called the mean, written $\mu_X$) is the long-run average of $X$ if the experiment were repeated many times. It is the "centre of mass" of the pmf: the balance point if each value were a weight.

**What it is for.** It summarises the whole distribution with one number for location: what to expect on average. It does not have to be a value $X$ can actually take (the average of a fair die is 3.5).

Idea: a weighted average, where each value is weighted by the fraction of the population with that value. Exam scores $70, 80, 80, 90, 90$ give $\frac15(70) + \frac25(80) + \frac25(90) = 82$.

$$E(X) = \sum_k k \, P(X = k)$$

Properties:

| Rule                             | Why                                                     |
| -------------------------------- | ------------------------------------------------------- |
| $E(c) = c$ for a constant $c$    | $P(X = c) = 1$                                          |
| $E(aX + b) = aE(X) + b$          | split $\sum (ak + b)P(X=k)$; the $b$ term sums $P$ to 1 |
| $E(h(X)) = \sum_k h(k) P(X = k)$ | transform the value $k$, keep its probability           |

The last rule is what makes $E(X^2)$ computable straight from the pmf.

## 5. Variance and standard deviation

**What it is.** The variance is the average squared distance of $X$ from its mean. Two rvs can have the same mean but very different spread, and the mean alone cannot tell them apart.

**What it is for.** It measures spread, or how unpredictable $X$ is. Small variance means values cluster near the mean. Large variance means they scatter widely. Distances are squared so that values below and above the mean do not cancel out. The cost is that the units are squared too, which is why we also use the standard deviation (its square root) to get back to the original units.

Variance measures how far we expect $X$ to be from its mean $\mu_X = E(X)$:

$$\sigma_X^2 = V(X) = E\big[(X - E(X))^2\big] = \sum_k (k - \mu_X)^2 P(X = k)$$

**Computational formula** (derived by expanding the square and using the properties above):

$$V(X) = E(X^2) - (E(X))^2$$

- $E(X^2)$ is the **second moment**: $\sum_k k^2 P(X=k)$.
- Standard deviation: $\sigma_X = \sqrt{\sigma_X^2} \ge 0$. It is in the same units as $X$.

## 6. Discrete uniform

**What it models.** A choice among a fixed set of values where every value has exactly the same probability: a fair die, a random draw from numbered tickets, a random digit. With $m$ possible values, each has probability $\frac1m$.

All possible values are equally likely.

- Example: draw one of 10 papers labelled $0, \dots, 9$, with $U$ the number drawn.
- pmf: $P(U = k) = \frac1{10}$ for $k = 0, \dots, 9$.
- $E(U) = 4.5$ and $E(U^2) = 28.5$, so $V(U) = 28.5 - 4.5^2 = 8.25$.

## 7. Bernoulli: $X \sim \text{Bern}(p)$

**What it models.** One yes/no event: a coin flip, a patient who responds or not, a part that is defective or not. The parameter $p$ is the probability of success. It is the basic building block: binomial, geometric and negative binomial are all built from repeated Bernoulli trials.

A single trial with two outcomes, coded 1 (success) and 0 (failure). It is also called a binary rv.

- pmf: $P(X=1) = p$, $P(X=0) = 1-p$.
- cdf: $0$ for $x<0$; $1-p$ for $0 \le x < 1$; $1$ for $x \ge 1$.
- $E(X) = 0(1-p) + 1(p) = p$.
- $E(X^2) = 1^2 \cdot p = p$, so $V(X) = p - p^2 = p(1-p)$.

## 8. Binomial: $X \sim \text{Bin}(n, p)$

**What it models.** "Out of $n$ attempts, how many succeed?" The number of attempts is decided before you start, and you count the successes afterwards. The parameters are $n$ (attempts) and $p$ (chance of success on each).

$X$ = number of successes in $n$ trials.

**Requirements** (all must hold):

1. $n$ is fixed in advance.
2. Each trial is a Bernoulli trial (success or failure), identical, with the same $p$.
3. Trials are independent.

Typical uses: 5 heads in 12 fair coin tosses, number of defective boards in a sample of 25, number of used-book buyers among 100 purchasers.

**pmf.**

- The sample space is all strings $(x_1, \dots, x_n)$ of 0s and 1s, so $|S| = 2^n$, but the outcomes are **not** equally likely.
- A string with $k$ ones has probability $p^k(1-p)^{n-k}$, and there are $\binom{n}{k}$ such strings:

$$P(X = k) = \binom{n}{k} p^k (1-p)^{n-k}, \quad k = 0, 1, \dots, n$$

- The pmf sums to 1 by the binomial theorem.

**Mean and variance.**

- $E(X) = np$. Quick argument: $X = X_1 + \dots + X_n$ with $X_i$ independent Bern($p$), so $E(X) = \sum E(X_i) = np$.
- $V(X) = np(1-p)$.

## 9. Geometric: $X \sim \text{Geom}(p)$

**What it models.** "How long until the first success?" You keep trying until it happens, and you count how many tries it took. The number of trials is not fixed in advance, so it is random. The only parameter is $p$.

$X$ = number of trials **up to and including the first success**.

**Requirements** (all must hold):

1. Each trial is identical, with a success or failure outcome.
2. $p$ is constant from trial to trial.
3. Trials are independent.
4. Trials repeat until the first success.

- Example: testing donors until one matches (match probability $p$).
- Sample space: $\{1, 01, 001, 0001, \dots\}$, and $X \in \{1, 2, 3, \dots\}$.

**pmf.** $k - 1$ failures, then a success:

$$P(X = k) = (1-p)^{k-1} p, \quad k = 1, 2, 3, \dots$$

**Check that it sums to 1** using the geometric series:

$$\sum_{k=1}^{\infty} a r^{k-1} = \begin{cases} \dfrac{a}{1-r} & |r| < 1 \\ \text{diverges} & |r| \ge 1 \end{cases}$$

With $a = p$ and $r = 1-p$ (so $|r|<1$): $\dfrac{p}{1-(1-p)} = 1$.

**Mean.**

- Differentiate the series with respect to $r$ and reindex ($j = k-1$): $\sum_{j=1}^\infty a\,j\,r^{j-1} = \dfrac{a}{(1-r)^2}$.
- This gives $E(Y) = \sum k\,p(1-p)^{k-1} = \dfrac{p}{p^2} = \dfrac1p$.
- Example: $p = 1/10$ gives $E(Y) = 10$.

**Variance.**

- $E(Y^2) = \dfrac{2-p}{p^2}$.
- $V(Y) = \dfrac{2-p}{p^2} - \dfrac1{p^2} = \dfrac{1-p}{p^2}$.
- Example: $p = 1/10$ gives $V(Y) = 90$ and $\sigma_Y = \sqrt{90} \approx 9.5$.

## 10. Negative binomial: $Y \sim \text{NB}(r, p)$

**What it models.** A generalisation of the geometric: "how many failures pile up before I reach my $r$-th success?" Instead of waiting for one success you wait for a target number of them. The parameters are $r$ (successes wanted) and $p$.

$Y$ = number of **failures** before the $r$-th success.

**Requirements** (all must hold):

1. Independent, identical Bernoulli trials with the same $p$.
2. $r$, the number of successes wanted, is fixed in advance.
3. Trials repeat until $r$ successes have occurred.

Typical uses: tails before the 5th head, boards examined until the 3rd defective, new books sold before the 50th used book.

**pmf.**

- The last trial must be a success. Before it there are $k$ failures and $r-1$ successes in any order: $\binom{k+r-1}{r-1}$ arrangements.

$$P(Y = k) = \binom{k+r-1}{r-1} p^r (1-p)^k, \quad k = 0, 1, 2, \dots$$

- Medical-study example ($r = 5$, $p = .2$): $P(Y=k) = \binom{k+4}{4}(.2)^5(.8)^k$. For "15 people asked before 5 agree", the number 15 is plugged in for $k$. Read $k$ as the number of failures (people who said no).

**Mean and variance:**

$$E(Y) = \frac{r(1-p)}{p}, \qquad V(Y) = \frac{r(1-p)}{p^2}$$

## 11. How the families relate

![How the families relate](images/families.png)

**Binomial vs negative binomial.** Both use independent Bernoulli trials. The difference is what is fixed in advance.

|                   | Fixed in advance        | Random quantity     |
| ----------------- | ----------------------- | ------------------- |
| Binomial          | number of trials $n$    | number of successes |
| Negative binomial | number of successes $r$ | number of failures  |

**Geometric vs negative binomial.**

- Geom($p$) counts trials up to the first success. NB($1, p$) counts the failures before the first success.
- So if $X \sim \text{Geom}(p)$ and $Y \sim \text{NB}(1,p)$, then $Y = X - 1$, and $E(Y) = E(X) - 1 = \frac1p - 1 = \frac{1-p}{p}$. This matches the NB formula with $r = 1$.
- Shifting by a constant leaves the variance unchanged, so both have variance $\frac{1-p}{p^2}$.

**Bernoulli and binomial.** Bin($n, p$) is a sum of $n$ independent Bern($p$) variables.

## 12. Cheat sheet

![Discrete distributions cheat sheet](images/cheat-sheet.png)

| Distribution               | Counts                         | pmf                            | Support       | cdf                          | $E$                | $V$                  |
| -------------------------- | ------------------------------ | ------------------------------ | ------------- | ---------------------------- | ------------------ | -------------------- |
| Bern($p$)                  | one trial, 1 = success         | $p^x(1-p)^{1-x}$               | $0, 1$        | $1-p$ on $[0,1)$, then $1$   | $p$                | $p(1-p)$             |
| Bin($n,p$)                 | successes in $n$ trials        | $\binom nk p^k (1-p)^{n-k}$    | $0..n$        | sum of pmf                   | $np$               | $np(1-p)$            |
| Geom($p$)                  | trials to 1st success          | $(1-p)^{k-1}p$                 | $1, 2, \dots$ | $1-(1-p)^k$                  | $\frac1p$          | $\frac{1-p}{p^2}$    |
| NB($r,p$)                  | failures before $r$-th success | $\binom{k+r-1}{r-1}p^r(1-p)^k$ | $0, 1, \dots$ | sum of pmf                   | $\frac{r(1-p)}{p}$ | $\frac{r(1-p)}{p^2}$ |
| Discrete uniform on $0..9$ | one equally likely value       | $\frac1{10}$                   | $0..9$        | $\frac{k+1}{10}$             | $4.5$              | $8.25$               |

"Sum of pmf" means the cdf is the running sum $\sum_{x \le y} P(X = x)$ with no simple closed form.

**Identifying the distribution:** ask what is fixed and what is being counted.

- Fixed number of trials, count successes: binomial.
- Run until the first success, count trials: geometric.
- Run until $r$ successes, count failures: negative binomial.
