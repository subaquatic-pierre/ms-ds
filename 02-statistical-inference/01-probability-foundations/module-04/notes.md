# Module 4 Notes: Continuous Random Variables

## 0. Key terms

| Term            | Meaning                                                                             |
| --------------- | ----------------------------------------------------------------------------------- |
| Continuous rv   | An rv whose possible values form an interval, or a union of disjoint intervals.     |
| pdf $f(x)$      | Probability density function. Probability is the **area** under it, not its height. |
| cdf $F(x)$      | $P(X \le x)$, the area under the pdf to the left of $x$.                            |
| Standard normal | The normal distribution with $\mu = 0$ and $\sigma^2 = 1$, written $Z$.             |
| $\Phi(z)$       | The cdf of $Z$, $P(Z \le z)$.                                                       |
| Standardising   | Turning a normal $X$ into $Z$ with $Z = (X - \mu)/\sigma$.                          |
| Poisson rv      | Discrete: the number of events in a time period.                                    |
| Exponential rv  | Continuous: the waiting time until an event.                                        |
| Critical value  | The $z$ that leaves a chosen area under the standard normal curve.                  |

## 1. Continuous random variables

**What it is.** A random variable is continuous if its possible values make up an interval on the number line, or a union of disjoint intervals.

Examples:

- Depth of a lake at a random location, $X \in [0, \text{max depth}]$.
- Concentration of a chemical in a solution.
- Time a customer waits for service.

**Key fact:** $P(X = x) = 0$ for every single value $x$. There are uncountably many values, so no one of them can carry a lump of probability. We only ask about intervals.

## 2. Probability density function (pdf)

**Motivating idea.** A train is due at 1 pm and arrives $X$ minutes late, $X \in \{0, \dots, 5\}$:

| $x$    | 0   | 1   | 2   | 3   | 4   | 5   |
| ------ | --- | --- | --- | --- | --- | --- |
| $p(x)$ | .10 | .15 | .30 | .25 | .15 | .05 |

Draw it as a histogram with bars of width 1, so each bar's **area** is its probability. In reality arrival time can be any value in $[0, 5]$. Replacing the bars with a smooth curve $y = f(x)$ gives the density, and sums of bar areas become integrals.

$$P(a \le X \le b) = \int_a^b f(x)\,dx$$

**Properties:**

- $f(x) \ge 0$ for all $x$.
- $\int_{-\infty}^{\infty} f(x)\,dx = 1 = P(S)$.
- $P(X = a) = \int_a^a f(x)\,dx = 0$.

So $<$ and $\le$ give the same answer for continuous rvs.

$f(x)$ is not a probability and can be larger than 1. Only areas are probabilities.

## 3. Cumulative distribution function (cdf)

$$F(x) = P(X \le x) = \int_{-\infty}^{x} f(t)\,dt$$

| Property                                                        | Why                             |
| --------------------------------------------------------------- | ------------------------------- |
| $0 \le F(x) \le 1$                                              | it is a probability             |
| $F(x) \to 0$ as $x \to -\infty$, $F(x) \to 1$ as $x \to \infty$ | nothing, then everything        |
| $F'(x) = f(x)$                                                  | Fundamental Theorem of Calculus |
| $F$ never decreases                                             | $f \ge 0$, so area only adds up |

The slide says $F$ is "always increasing". Strictly it is non-decreasing: it stays flat wherever $f = 0$.

Interval probabilities: $P(a \le X \le b) = F(b) - F(a)$.

## 4. Expected value

**What it is.** The long-run average of $X$, the balance point of the density.

**Without integrating** (use these first):

| Situation                  | $E(X)$                 |
| -------------------------- | ---------------------- |
| Uniform $U[a, b]$          | $\dfrac{a+b}{2}$       |
| Normal $N(\mu, \sigma^2)$  | $\mu$                  |
| Density symmetric about $c$ (mean exists) | $c$     |
| Scale and shift            | $E(aX + b) = aE(X) + b$ |
| Sum                        | $E(X + Y) = E(X) + E(Y)$ |

**Where these come from (the definition).** Needed only for a density with no ready-made formula:

$$E(X) = \int_{-\infty}^{\infty} x f(x)\,dx$$

## 5. Variance

**What it is.** The average squared distance of $X$ from its mean. It measures spread. The standard deviation is $\sigma_X = \sqrt{V(X)}$.

**Without integrating** (use these first):

| Situation                 | $V(X)$                  |
| ------------------------- | ----------------------- |
| Uniform $U[a, b]$         | $\dfrac{(b-a)^2}{12}$   |
| Normal $N(\mu, \sigma^2)$ | $\sigma^2$              |
| Scale and shift           | $V(aX + b) = a^2 V(X)$  |

**Where these come from (the definition).** Needed only for a density with no ready-made formula:

$$V(X) = \int_{-\infty}^{\infty} (x-\mu_X)^2 f(x)\,dx = E(X^2) - (E(X))^2, \qquad E(X^2) = \int_{-\infty}^{\infty} x^2 f(x)\,dx$$

## 6. Uniform: $X \sim U[a, b]$

**What it models.** A value equally likely to fall anywhere in $[a, b]$: a random number generator (usually on $[0,1]$), or the angle of a dart from the x-axis. (The slide calls the dart example "radial distance".)

$$f(x) = \begin{cases} \dfrac{1}{b-a} & a \le x \le b \\ 0 & \text{else} \end{cases} \qquad F(x) = \begin{cases} 0 & x < a \\ \dfrac{x-a}{b-a} & a \le x \le b \\ 1 & x > b \end{cases}$$

The pdf is a flat rectangle. The cdf is a straight ramp from 0 to 1.

**Mean and variance:**

![Uniform mean and variance](images/uniform-mean-variance.png)

**Example.** Aerosol particle diameter is uniform between 2 and 6 nm, so $f = \frac14$ on $[2, 6]$.

$$P(X > 3) = \int_3^6 \tfrac14\,dx = \tfrac34$$

## 7. Normal (Gaussian): $X \sim N(\mu, \sigma^2)$

**What it models.** Probably the most important distribution in probability and statistics. Heights, weights, some test scores and measurement errors are close to a bell curve.

**History.** First used by de Moivre (1733). Gauss used it so much in astronomy that it was named after him. Karl Pearson popularised the name "normal curve", and noted its drawback: it suggests other distributions are abnormal.

$$f(x) = \frac{1}{\sqrt{2\pi}\,\sigma} e^{-(x-\mu)^2 / 2\sigma^2}, \quad -\infty < x < \infty$$

**Properties:**

- Symmetric about $x = \mu$.
- $f(x) > 0$ everywhere and integrates to 1.
- $E(X) = \mu$ (location).
- $V(X) = \sigma^2$ (spread). $\sigma$ is the standard deviation.
- Inflection points at $\mu - \sigma$ and $\mu + \sigma$.
- Small $\sigma$: tall, narrow peak. Large $\sigma$: low and spread out.

The second parameter is the **variance**: in $N(1, 4)$, $\sigma = 2$. (R's `pnorm` takes $\sigma$, not $\sigma^2$.)

## 8. Standard normal: $Z \sim N(0, 1)$

$$f_Z(x) = \frac{1}{\sqrt{2\pi}} e^{-x^2/2} \qquad \Phi(z) = P(Z \le z) = \int_{-\infty}^{z} f_Z(x)\,dx$$

- Symmetric about the y-axis.
- Rarely occurs naturally. It is a **reference distribution** for all other normals.
- $\Phi$ has no closed form. Use a table or R: `pnorm(z)`.
- Sums of standard normals matter a lot later in statistical analysis.

**Calculation patterns:**

![Standard normal calculation patterns](images/normal-patterns.png)

| Question   | Method                     | Example                                                          |
| ---------- | -------------------------- | ---------------------------------------------------------------- |
| Left tail  | $\Phi(z)$                  | $\Phi(0.23) = .5910$                                             |
| Right tail | $1 - \Phi(z)$              | $P(Z \ge 1.25) = .1056$                                          |
| Symmetry   | $P(Z \le -z) = P(Z \ge z)$ | $P(Z \le -1.25) = .1056$                                         |
| Interval   | $\Phi(b) - \Phi(a)$        | $P(-.38 \le Z \le 1.25) = \Phi(1.25) - \Phi(-.38) \approx .5424$ |

**Within $k$ standard deviations of the mean:**

- $P(-1 \le Z \le 1) = .6826$, about 68%.
- $P(-2 \le Z \le 2) = .9544$, about 95%.

(Table rounding. R gives .6827 and .9545.)

**Critical values.** Inference often needs the $z$ with a given area. $z = 1.645$ gives $P(Z \le 1.645) = .95$, so $P(-1.645 \le Z \le 1.645) = .90$. In R: `qnorm(0.95)`.

## 9. Standardising

**Proposition.** If $X \sim N(\mu, \sigma^2)$ then

$$Z = \frac{X - \mu}{\sigma} \sim N(0, 1)$$

That is, shift by $\mu$ and scale by $1/\sigma$.

**Why.**

$$P\left(\frac{X-\mu}{\sigma} \le a\right) = P(X \le a\sigma + \mu) = \int_{-\infty}^{a\sigma+\mu} \frac{1}{\sqrt{2\pi}\,\sigma} e^{-(x-\mu)^2/2\sigma^2} dx$$

Substitute $u = (x-\mu)/\sigma$, $du = dx/\sigma$:

$$= \int_{-\infty}^{a} \frac{1}{\sqrt{2\pi}} e^{-u^2/2} du = \Phi(a)$$

**Recipe:** standardise both ends, then use $\Phi$.

![What Phi is, with shift and scale](images/phi-shift-scale.png)

### Example: find a probability

![Standardising: find a probability](images/standardise-probability.png)

### Example: find a value from a probability

![Standardising: find a value](images/standardise-value.png)

### Example: brake reaction time

![Brake reaction time example](images/brake-example.png)

## 10. Normal approximation to the binomial

For large $n$, $X \sim \text{Bin}(n, p)$ is close to normal with $\mu = np$ and $\sigma^2 = np(1-p)$. Rule of thumb: use it when $np(1-p) \ge 10$.

$$\frac{X - np}{\sqrt{np(1-p)}} \approx N(0, 1)$$

**Continuity correction.** The binomial bar for $k$ covers $[k - 0.5,\ k + 0.5]$. To include whole bars, widen the interval by 0.5 at each end:

$$P(a \le X \le b) \approx \Phi\left(\frac{b + 0.5 - \mu}{\sigma}\right) - \Phi\left(\frac{a - 0.5 - \mu}{\sigma}\right)$$

![Standardising a binomial](images/binomial-standardise.png)

**Example.** 1000 website visitors, each registers with $p = .25$. Probability of 200 to 225 registrations:

- $\mu = 250$, $\sigma^2 = 187.5$.
- $P(199.5 \le X \le 225.5) = P(-3.688 \le Z \le -1.789)$
- $= \Phi(-1.789) - \Phi(-3.688) \approx .0368 - .0001 = .0367$

So about **3.7%**. (The handwritten note on the slide says 3.5%. The normal approximation gives .0367; the exact binomial sum is .0356.)

## 11. Poisson: $X \sim \text{Poisson}(\lambda)$

A **discrete** rv: the number of events in a fixed time period, where $\lambda > 0$ is the average number per period. Examples: customers arriving per hour, cars crossing a bridge per day.

$$P(X = k) = \frac{\lambda^k}{k!} e^{-\lambda}, \quad k = 0, 1, 2, \dots$$

$$E(X) = \lambda \qquad V(X) = \lambda$$

**Example** ($\lambda = 4.5$ mosquitoes in a trap): $P(X = 5) \approx .1708$ and $P(X \le 5) \approx .7029$.

In R: `dpois(5, 4.5)` and `ppois(5, 4.5)`.

A Poisson rv has no upper limit, so it is only a model when the real count is limited (a factory cannot make infinitely many defective parts).

## 12. Exponential: $X \sim \text{Exp}(\lambda)$

A **continuous** rv: the waiting time until an event, where $\lambda > 0$ is the rate. Examples: time until a light bulb fails, waiting time in a queue.

$$f(x) = \lambda e^{-\lambda x}, \quad x \ge 0$$

$$F(x) = 1 - e^{-\lambda x} \qquad P(X > x) = e^{-\lambda x}$$

$$E(X) = \frac{1}{\lambda} \qquad V(X) = \frac{1}{\lambda^2}$$

**Link to Poisson.** If events per unit of time are Poisson($\lambda$), the time between events is Exp($\lambda$). With 5 customers per hour, the expected gap is $1/5$ hour.

**Memoryless.** Time already waited does not matter:

$$P(X > s + t \mid X > s) = P(X > t)$$

## 13. Cheat sheet

![Continuous distributions cheat sheet](images/cheat-sheet.png)

| Distribution | pmf / pdf | cdf | $E$ | $V$ |
| --- | --- | --- | --- | --- |
| $U[a,b]$ | $\frac{1}{b-a}$ on $[a,b]$ | $\frac{x-a}{b-a}$ on $[a,b]$ | $\frac{a+b}{2}$ | $\frac{(b-a)^2}{12}$ |
| $N(\mu,\sigma^2)$ | $\frac{1}{\sqrt{2\pi}\sigma}e^{-(x-\mu)^2/2\sigma^2}$ | $\Phi\left(\frac{x-\mu}{\sigma}\right)$ | $\mu$ | $\sigma^2$ |
| $N(0,1)$ | $\frac{1}{\sqrt{2\pi}}e^{-x^2/2}$ | $\Phi(x)$ | $0$ | $1$ |
| Poisson($\lambda$) | $\frac{\lambda^k}{k!}e^{-\lambda}$, $k = 0, 1, \dots$ | $\sum_{j \le k} P(X=j)$ | $\lambda$ | $\lambda$ |
| Exp($\lambda$) | $\lambda e^{-\lambda x}$, $x \ge 0$ | $1 - e^{-\lambda x}$ | $\frac{1}{\lambda}$ | $\frac{1}{\lambda^2}$ |

**R:**

![R functions](images/r-functions.png)

| Task | Uniform | Normal | Poisson | Exponential |
| --- | --- | --- | --- | --- |
| $P(X \le x)$ | `punif(x, a, b)` | `pnorm(x, mu, sigma)` | `ppois(x, lambda)` | `pexp(x, lambda)` |
| $x$ for a given area | `qunif(q, a, b)` | `qnorm(q, mu, sigma)` | `qpois(q, lambda)` | `qexp(q, lambda)` |
| pmf / density | `dunif(x, a, b)` | `dnorm(x, mu, sigma)` | `dpois(x, lambda)` | `dexp(x, lambda)` |
