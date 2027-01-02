# Probability distributions: quick reference

One place for the distributions used across the statistics courses (DTSA 5001, 5002, 5003 and the modelling courses).

## Contents

| Section | Links |
|---|---|
| [General facts (true for every distribution)](#general-facts-true-for-every-distribution) |  |
| [How to read each chart](#how-to-read-each-chart) |  |
| [Which distribution?](#which-distribution) |  |
| [Summary: discrete](#summary-discrete) |  |
| [Summary: continuous](#summary-continuous) |  |
| [Discrete distributions](#discrete-distributions) | [Discrete uniform](#discrete-uniform) · [Bernoulli](#bernoulli) · [Binomial](#binomial) · [Hypergeometric](#hypergeometric) · [Poisson](#poisson) · [Geometric (number of trials)](#geometric-number-of-trials) · [Geometric (number of failures)](#geometric-number-of-failures) · [Negative binomial (number of failures)](#negative-binomial-number-of-failures) · [Negative binomial (number of trials)](#negative-binomial-number-of-trials) · [Beta-binomial](#beta-binomial) · [Logarithmic](#logarithmic) · [Zeta (discrete Pareto)](#zeta-discrete-pareto) |
| [Continuous distributions](#continuous-distributions) | [Uniform](#uniform) · [Normal](#normal) · [Exponential](#exponential) · [Gamma](#gamma) · [Chi-square](#chi-square) · [Student's t](#students-t) · [F](#f) · [Beta](#beta) · [Log-normal](#log-normal) · [Weibull](#weibull) · [Laplace (bilateral exponential)](#laplace-bilateral-exponential) · [Logistic](#logistic) · [Gumbel (extreme value)](#gumbel-extreme-value) · [Pareto](#pareto) · [Cauchy](#cauchy) |
| [Joint distributions](#joint-distributions) | [Multinomial](#multinomial) · [Bivariate normal](#bivariate-normal) |
| [Sampling distributions and inference](#sampling-distributions-and-inference) | [Central limit theorem](#central-limit-theorem) · [Critical values](#critical-values) |
| [How the families connect](#how-the-families-connect) |  |
| [R code for distributions base R does not ship](#r-code-for-distributions-base-r-does-not-ship) |  |

**Conventions** (they follow the DTSA 5002 handouts):

- $\exp(\lambda)$ and $\Gamma(\alpha,\beta)$ use a **rate** ($\lambda$, $\beta$), not a scale.
- $N(\mu,\sigma^2)$ takes the **variance**. R's `dnorm` takes the **sd**.
- $\text{geom}(p)$ counts **trials** (starts at 1). R's `dgeom` counts **failures** (starts at 0).

## General facts (true for every distribution)

| | Discrete | Continuous |
|---|---|---|
| pmf / pdf | $f(x)=P(X=x)$ | $P(a\le X\le b)=\int_a^bf(x)\,dx$, and $P(X=x)=0$ |
| cdf | $F(x)=\sum_{k\le x}f(k)$ (step function) | $F(x)=\int_{-\infty}^xf(u)\,du$, and $F'=f$ |
| Mean $E[X]$ | $\sum x\,f(x)$ | $\int x\,f(x)\,dx$ |
| $E[g(X)]$ | $\sum g(x)f(x)$ | $\int g(x)f(x)\,dx$ |

- $\text{Var}(X)=E[X^2]-(E[X])^2$, and $\text{sd}=\sqrt{\text{Var}}$.
- $E[aX+b]=aE[X]+b$ and $\text{Var}(aX+b)=a^2\text{Var}(X)$.
- $\text{Var}(X+Y)=\text{Var}(X)+\text{Var}(Y)+2\,\text{Cov}(X,Y)$.
- mgf $M(t)=E[e^{tX}]$: $E[X^k]=M^{(k)}(0)$. For independent $X,Y$: $M_{X+Y}=M_XM_Y$.
- Quantile function $F^{-1}(u)$: the smallest $x$ with $F(x)\ge u$. The median is $F^{-1}(0.5)$.
- Survival $P(X>x)=1-F(x)$. Hazard $h(x)=f(x)/(1-F(x))$.

**R naming:** `d` = pmf/pdf, `p` = cdf, `q` = quantile, `r` = random draws. Example: `dnorm`, `pnorm`, `qnorm`, `rnorm`.

## How to read each chart

1. **pdf / pmf**: where the probability sits, and what each parameter does (move, stretch, reshape).
2. **cdf**: read $P(X\le x)$ off the height. Steep means lots of probability there.
3. **Anatomy** of the first (blue) setting: middle 95% shaded, median (dashed), mean (red), mean $\pm$ sd (red dotted). Mean right of median means right skew.
4. **Simulation**: 5000 random draws against the theory, which shows what data from it looks like.

## Which distribution?

| The question is about | Use |
|---|---|
| one yes/no trial | Bernoulli |
| successes in $n$ independent trials | binomial |
| successes when drawing without replacement | hypergeometric |
| trials or failures until the 1st success | geometric |
| trials or failures until the $r$-th success | negative binomial |
| number of events in a window | Poisson |
| waiting time to the next event | exponential |
| waiting time to the $\alpha$-th event | gamma |
| a random proportion | beta |
| "all values equally likely" | uniform |
| sums and averages | normal |
| products of positive effects | log-normal |
| lifetimes with ageing | Weibull |
| largest of many values | Gumbel |
| very heavy tails | Pareto, zeta, Cauchy |
| mean with unknown $\sigma$ | t |
| variance, goodness of fit | chi-square |
| ratio of variances, ANOVA | F |

## Summary: discrete

| Distribution | Support | pmf / pdf | Mean | Variance | mgf $E[e^{tX}]$ |
|---|---|---|---|---|---|
| Discrete uniform | $\{0,1,\dots,n\}$ | $\displaystyle \frac{1}{n+1}$ | $\displaystyle \frac{n}{2}$ | $\displaystyle \frac{n(n+2)}{12}$ | $\displaystyle \frac{1-e^{(n+1)t}}{(n+1)(1-e^t)},\ t\ne0$ |
| Bernoulli | $\{0,1\}$ | $\displaystyle p^x(1-p)^{1-x}$ | $\displaystyle p$ | $\displaystyle p(1-p)$ | $\displaystyle 1-p+pe^t$ |
| Binomial | $\{0,1,\dots,n\}$ | $\displaystyle \binom{n}{x}p^x(1-p)^{n-x}$ | $\displaystyle np$ | $\displaystyle np(1-p)$ | $\displaystyle (1-p+pe^t)^n$ |
| Hypergeometric | $\max(0,n-M+K)\le x\le\min(n,K)$ | $\displaystyle \frac{\binom{K}{x}\binom{M-K}{n-x}}{\binom{M}{n}}$ | $\displaystyle n\frac{K}{M}$ | $\displaystyle n\frac{K}{M}\left(1-\frac{K}{M}\right)\frac{M-n}{M-1}$ | $\displaystyle \text{not useful}$ |
| Poisson | $\{0,1,2,\dots\}$ | $\displaystyle \frac{e^{-\lambda}\lambda^x}{x!}$ | $\displaystyle \lambda$ | $\displaystyle \lambda$ | $\displaystyle \exp[\lambda(e^t-1)]$ |
| Geometric (number of trials) | $\{1,2,3,\dots\}$ | $\displaystyle p(1-p)^{x-1}$ | $\displaystyle \frac1p$ | $\displaystyle \frac{1-p}{p^2}$ | $\displaystyle \frac{pe^t}{1-(1-p)e^t},\ t<-\ln(1-p)$ |
| Geometric (number of failures) | $\{0,1,2,\dots\}$ | $\displaystyle p(1-p)^{y}$ | $\displaystyle \frac{1-p}{p}$ | $\displaystyle \frac{1-p}{p^2}$ | $\displaystyle \frac{p}{1-(1-p)e^t},\ t<-\ln(1-p)$ |
| Negative binomial (number of failures) | $\{0,1,2,\dots\}$ | $\displaystyle \binom{r+y-1}{y}p^r(1-p)^y$ | $\displaystyle \frac{r(1-p)}{p}$ | $\displaystyle \frac{r(1-p)}{p^2}$ | $\displaystyle \left(\frac{p}{1-(1-p)e^t}\right)^r,\ t<-\ln(1-p)$ |
| Negative binomial (number of trials) | $\{r,r+1,\dots\}$ | $\displaystyle \binom{x-1}{r-1}p^r(1-p)^{x-r}$ | $\displaystyle \frac{r}{p}$ | $\displaystyle \frac{r(1-p)}{p^2}$ | $\displaystyle \left(\frac{pe^t}{1-(1-p)e^t}\right)^r,\ t<-\ln(1-p)$ |
| Beta-binomial | $\{0,1,\dots,n\}$ | $\displaystyle \binom{n}{x}\frac{B(x+a,\,n-x+b)}{B(a,b)}$ | $\displaystyle \frac{na}{a+b}$ | $\displaystyle \frac{nab(n+a+b)}{(a+b)^2(a+b+1)}$ | $\displaystyle \text{not useful}$ |
| Logarithmic | $\{1,2,\dots\}$ | $\displaystyle \frac{(1-p)^x}{-x\ln p}$ | $\displaystyle \frac{1-p}{-p\ln p}$ | $\displaystyle -\frac{(1-p)(1-p+\ln p)}{(p\ln p)^2}$ | $\displaystyle \frac{\ln[1-(1-p)e^t]}{\ln p},\ t<-\ln(1-p)$ |
| Zeta (discrete Pareto) | $\{1,2,\dots\}$ | $\displaystyle \frac{x^{-(\gamma+1)}}{\zeta(\gamma+1)}$ | $\displaystyle \frac{\zeta(\gamma)}{\zeta(\gamma+1)}\ \ (\gamma>1)$ | $\displaystyle \frac{\zeta(\gamma-1)}{\zeta(\gamma+1)}-\left(\frac{\zeta(\gamma)}{\zeta(\gamma+1)}\right)^2\ \ (\gamma>2)$ | $\displaystyle \text{does not exist}$ |

## Summary: continuous

| Distribution | Support | pmf / pdf | Mean | Variance | mgf $E[e^{tX}]$ |
|---|---|---|---|---|---|
| Uniform | $(a,b)$ | $\displaystyle \frac{1}{b-a}$ | $\displaystyle \frac{a+b}{2}$ | $\displaystyle \frac{(b-a)^2}{12}$ | $\displaystyle \frac{e^{bt}-e^{at}}{(b-a)t},\ t\ne0$ |
| Normal | $(-\infty,\infty)$ | $\displaystyle \frac{1}{\sqrt{2\pi\sigma^2}}e^{-(x-\mu)^2/(2\sigma^2)}$ | $\displaystyle \mu$ | $\displaystyle \sigma^2$ | $\displaystyle \exp\!\left(\mu t+\tfrac12\sigma^2t^2\right)$ |
| Exponential | $(0,\infty)$ | $\displaystyle \lambda e^{-\lambda x}$ | $\displaystyle \frac1\lambda$ | $\displaystyle \frac{1}{\lambda^2}$ | $\displaystyle \frac{\lambda}{\lambda-t},\ t<\lambda$ |
| Gamma | $(0,\infty)$ | $\displaystyle \frac{\beta^\alpha}{\Gamma(\alpha)}x^{\alpha-1}e^{-\beta x}$ | $\displaystyle \frac\alpha\beta$ | $\displaystyle \frac{\alpha}{\beta^2}$ | $\displaystyle \left(\frac{\beta}{\beta-t}\right)^\alpha,\ t<\beta$ |
| Chi-square | $(0,\infty)$ | $\displaystyle \frac{(1/2)^{n/2}}{\Gamma(n/2)}x^{n/2-1}e^{-x/2}$ | $\displaystyle n$ | $\displaystyle 2n$ | $\displaystyle (1-2t)^{-n/2},\ t<\tfrac12$ |
| Student's t | $(-\infty,\infty)$ | $\displaystyle \frac{\Gamma(\frac{\nu+1}{2})}{\sqrt{\nu\pi}\,\Gamma(\frac\nu2)}\left(1+\frac{x^2}{\nu}\right)^{-(\nu+1)/2}$ | $\displaystyle 0\ \ (\nu>1)$ | $\displaystyle \frac{\nu}{\nu-2}\ \ (\nu>2)$ | $\displaystyle \text{does not exist}$ |
| F | $(0,\infty)$ | $\displaystyle \frac{(d_1/d_2)^{d_1/2}\,x^{d_1/2-1}}{B(d_1/2,\,d_2/2)}\left(1+\frac{d_1}{d_2}x\right)^{-(d_1+d_2)/2}$ | $\displaystyle \frac{d_2}{d_2-2}\ \ (d_2>2)$ | $\displaystyle \frac{2d_2^2(d_1+d_2-2)}{d_1(d_2-2)^2(d_2-4)}\ \ (d_2>4)$ | $\displaystyle \text{does not exist}$ |
| Beta | $(0,1)$ | $\displaystyle \frac{x^{a-1}(1-x)^{b-1}}{B(a,b)}$ | $\displaystyle \frac{a}{a+b}$ | $\displaystyle \frac{ab}{(a+b)^2(a+b+1)}$ | $\displaystyle \text{not useful; }E[X^k]=\frac{B(a+k,b)}{B(a,b)}$ |
| Log-normal | $(0,\infty)$ | $\displaystyle \frac{1}{x\sigma\sqrt{2\pi}}e^{-(\ln x-\mu)^2/(2\sigma^2)}$ | $\displaystyle e^{\mu+\sigma^2/2}$ | $\displaystyle e^{2\mu+2\sigma^2}-e^{2\mu+\sigma^2}$ | $\displaystyle \text{does not exist; }E[X^k]=e^{k\mu+k^2\sigma^2/2}$ |
| Weibull | $(0,\infty)$ | $\displaystyle \frac{\gamma}{\beta}\left(\frac x\beta\right)^{\gamma-1}e^{-(x/\beta)^\gamma}$ | $\displaystyle \beta\,\Gamma\!\left(1+\tfrac1\gamma\right)$ | $\displaystyle \beta^2\left[\Gamma\!\left(1+\tfrac2\gamma\right)-\Gamma^2\!\left(1+\tfrac1\gamma\right)\right]$ | $\displaystyle \text{not useful; }E[X^k]=\beta^k\Gamma\!\left(1+\tfrac k\gamma\right)$ |
| Laplace (bilateral exponential) | $(-\infty,\infty)$ | $\displaystyle \frac\beta2e^{-\beta\lvert x-\alpha\rvert}$ | $\displaystyle \alpha$ | $\displaystyle \frac{2}{\beta^2}$ | $\displaystyle \frac{e^{t\alpha}}{1-t^2/\beta^2},\ \lvert t\rvert<\beta$ |
| Logistic | $(-\infty,\infty)$ | $\displaystyle \frac{e^{-(x-\alpha)/\beta}}{\beta\left(1+e^{-(x-\alpha)/\beta}\right)^2}$ | $\displaystyle \alpha$ | $\displaystyle \frac{\beta^2\pi^2}{3}$ | $\displaystyle e^{\alpha t}\,\beta\pi t\csc(\beta\pi t),\ \lvert t\rvert<1/\beta$ |
| Gumbel (extreme value) | $(-\infty,\infty)$ | $\displaystyle \frac1\beta e^{-z-e^{-z}}$ | $\displaystyle \alpha+\beta\gamma,\ \ \gamma\approx0.577216$ | $\displaystyle \frac{\beta^2\pi^2}{6}$ | $\displaystyle e^{\alpha t}\,\Gamma(1-\beta t),\ t<1/\beta$ |
| Pareto | $(0,\infty)$ | $\displaystyle \frac{\gamma}{(1+x)^{\gamma+1}}$ | $\displaystyle \frac{1}{\gamma-1}\ \ (\gamma>1)$ | $\displaystyle \frac{\gamma}{(\gamma-2)(\gamma-1)^2}\ \ (\gamma>2)$ | $\displaystyle \text{does not exist}$ |
| Cauchy | $(-\infty,\infty)$ | $\displaystyle \frac{1}{\beta\pi\left[1+\left(\frac{x-\alpha}{\beta}\right)^2\right]}$ | $\displaystyle \text{does not exist}$ | $\displaystyle \text{does not exist}$ | $\displaystyle \text{does not exist}$ |

# Discrete distributions

## Discrete uniform

$X\sim\text{unif}\{0,\dots,n\}$

Every integer from 0 to $n$ is equally likely. A fair die is this, shifted to start at 1.

| | |
|---|---|
| Parameters | $n=1,2,\dots$ |
| Support | $\{0,1,\dots,n\}$ |
| pmf $f(x)$ | $\displaystyle \frac{1}{n+1}$ |
| cdf $F(x)$ | $\displaystyle \frac{\lfloor x\rfloor+1}{n+1},\quad 0\le x\le n$ |
| Mean | $\displaystyle \frac{n}{2}$ |
| Variance | $\displaystyle \frac{n(n+2)}{12}$ |
| mgf | $\displaystyle \frac{1-e^{(n+1)t}}{(n+1)(1-e^t)},\ t\ne0$ |
| In R | `sample(0:n, size, replace = TRUE)`; `ddunif`, `pdunif`, `qdunif` are in the code at the end |

- On $\{a,\dots,b\}$: mean $(a+b)/2$, variance $((b-a+1)^2-1)/12$.

![Discrete uniform](images/distributions/discrete-uniform.png)

## Bernoulli

$X\sim\text{Bernoulli}(p)$

One trial with two outcomes: success (1) with probability $p$, failure (0) otherwise.

| | |
|---|---|
| Parameters | $0\le p\le1$ |
| Support | $\{0,1\}$ |
| pmf $f(x)$ | $\displaystyle p^x(1-p)^{1-x}$ |
| cdf $F(x)$ | $\displaystyle 0\ (x<0),\ \ 1-p\ (0\le x<1),\ \ 1\ (x\ge1)$ |
| Mean | $\displaystyle p$ |
| Variance | $\displaystyle p(1-p)$ |
| mgf | $\displaystyle 1-p+pe^t$ |
| In R | `dbinom(x, 1, p)`, `pbinom`, `qbinom`, `rbinom(size, 1, p)` |

- It is $\text{bin}(1,p)$.
- The variance is largest at $p=0.5$.
- The sum of $n$ independent Bernoulli($p$) is $\text{bin}(n,p)$.

![Bernoulli](images/distributions/bernoulli.png)

## Binomial

$X\sim\text{bin}(n,p)$

Number of successes in a fixed number $n$ of independent trials, each with success probability $p$.

| | |
|---|---|
| Parameters | $n=1,2,\dots;\ 0\le p\le1$ |
| Support | $\{0,1,\dots,n\}$ |
| pmf $f(x)$ | $\displaystyle \binom{n}{x}p^x(1-p)^{n-x}$ |
| cdf $F(x)$ | $\displaystyle \sum_{k=0}^{\lfloor x\rfloor}\binom{n}{k}p^k(1-p)^{n-k}$ |
| Mean | $\displaystyle np$ |
| Variance | $\displaystyle np(1-p)$ |
| mgf | $\displaystyle (1-p+pe^t)^n$ |
| In R | `dbinom(x, n, p)`, `pbinom`, `qbinom`, `rbinom` |

- Normal approximation when $np\ge10$ and $n(1-p)\ge10$ (rule of thumb): $N(np,\,np(1-p))$, with a continuity correction $P(X\le k)\approx\Phi\left(\frac{k+0.5-np}{\sqrt{np(1-p)}}\right)$.
- Poisson approximation when $n$ is large and $p$ small: $\lambda=np$.
- $\text{bin}(n_1,p)+\text{bin}(n_2,p)=\text{bin}(n_1+n_2,p)$ if independent.

![Binomial](images/distributions/binomial.png)

## Hypergeometric

$X\sim\text{hypergeom}(M,K,n)$

Draw $n$ items **without replacement** from $M$ items of which $K$ are successes. $X$ counts the successes drawn.

| | |
|---|---|
| Parameters | $M=1,2,\dots;\ K=0..M;\ n=1..M$ |
| Support | $\max(0,n-M+K)\le x\le\min(n,K)$ |
| pmf $f(x)$ | $\displaystyle \frac{\binom{K}{x}\binom{M-K}{n-x}}{\binom{M}{n}}$ |
| cdf $F(x)$ | $\displaystyle \sum_{k\le x}f(k)$ |
| Mean | $\displaystyle n\frac{K}{M}$ |
| Variance | $\displaystyle n\frac{K}{M}\left(1-\frac{K}{M}\right)\frac{M-n}{M-1}$ |
| mgf | $\displaystyle \text{not useful}$ |
| In R | `dhyper(x, K, M - K, n)` (successes, failures, draws) |

- With $p=K/M$ it is a binomial with the variance shrunk by the finite population correction $\frac{M-n}{M-1}$.
- When $M$ is much larger than $n$, it is close to $\text{bin}(n,K/M)$.

![Hypergeometric](images/distributions/hypergeometric.png)

## Poisson

$X\sim\text{Poisson}(\lambda)$

Number of events in a fixed window of time or space, when events occur independently at a constant average rate. Good for rare events in a large population.

| | |
|---|---|
| Parameters | $\lambda>0$ |
| Support | $\{0,1,2,\dots\}$ |
| pmf $f(x)$ | $\displaystyle \frac{e^{-\lambda}\lambda^x}{x!}$ |
| cdf $F(x)$ | $\displaystyle \sum_{k=0}^{\lfloor x\rfloor}\frac{e^{-\lambda}\lambda^k}{k!}$ |
| Mean | $\displaystyle \lambda$ |
| Variance | $\displaystyle \lambda$ |
| mgf | $\displaystyle \exp[\lambda(e^t-1)]$ |
| In R | `dpois(x, lambda)`, `ppois`, `qpois`, `rpois` |

- Mean equals variance, a quick check for count data.
- Limit of $\text{bin}(n,p)$ with $n\to\infty$, $p\to0$, $np=\lambda$.
- Sum of independent Poissons is Poisson with the rates added.
- If counts are Poisson with rate $\lambda$ per unit time, the gaps between events are $\exp(\text{rate}=\lambda)$.

![Poisson](images/distributions/poisson.png)

## Geometric (number of trials)

$X\sim\text{geom}(p)$, $X$ starts at 1

Number of independent trials **until and including** the first success. This is the version DTSA 5002 writes $\text{geom}(p)$ by default.

| | |
|---|---|
| Parameters | $0<p\le1$ |
| Support | $\{1,2,3,\dots\}$ |
| pmf $f(x)$ | $\displaystyle p(1-p)^{x-1}$ |
| cdf $F(x)$ | $\displaystyle 1-(1-p)^{\lfloor x\rfloor},\quad x\ge1$ |
| Mean | $\displaystyle \frac1p$ |
| Variance | $\displaystyle \frac{1-p}{p^2}$ |
| mgf | $\displaystyle \frac{pe^t}{1-(1-p)e^t},\ t<-\ln(1-p)$ |
| In R | **Trap:** R's `dgeom` counts failures. Use `dgeom(x - 1, p)`, `pgeom(x - 1, p)`, `qgeom(u, p) + 1` |

- Memoryless: $P(X>s+t\mid X>s)=P(X>t)$. It is the only discrete distribution on $\{1,2,\dots\}$ with this property.
- Tail: $P(X>k)=(1-p)^k$.

![Geometric (number of trials)](images/distributions/geometric-number-of-trials.png)

## Geometric (number of failures)

$Y=X-1$, $Y$ starts at 0

Number of failures **before** the first success. Same experiment, shifted down by one.

| | |
|---|---|
| Parameters | $0<p\le1$ |
| Support | $\{0,1,2,\dots\}$ |
| pmf $f(x)$ | $\displaystyle p(1-p)^{y}$ |
| cdf $F(x)$ | $\displaystyle 1-(1-p)^{\lfloor y\rfloor+1},\quad y\ge0$ |
| Mean | $\displaystyle \frac{1-p}{p}$ |
| Variance | $\displaystyle \frac{1-p}{p^2}$ |
| mgf | $\displaystyle \frac{p}{1-(1-p)e^t},\ t<-\ln(1-p)$ |
| In R | `dgeom(y, p)`, `pgeom`, `qgeom`, `rgeom` |

- Only the mean and mgf change. A shift does not change the variance.

![Geometric (number of failures)](images/distributions/geometric-number-of-failures.png)

## Negative binomial (number of failures)

$Y\sim\text{NB}(r,p)$

Number of failures before the $r$-th success.

| | |
|---|---|
| Parameters | $r>0;\ 0<p\le1$ |
| Support | $\{0,1,2,\dots\}$ |
| pmf $f(x)$ | $\displaystyle \binom{r+y-1}{y}p^r(1-p)^y$ |
| cdf $F(x)$ | $\displaystyle \sum_{k\le y}f(k)$ |
| Mean | $\displaystyle \frac{r(1-p)}{p}$ |
| Variance | $\displaystyle \frac{r(1-p)}{p^2}$ |
| mgf | $\displaystyle \left(\frac{p}{1-(1-p)e^t}\right)^r,\ t<-\ln(1-p)$ |
| In R | `dnbinom(y, r, p)`, `pnbinom`, `qnbinom`, `rnbinom` |

- $r=1$ gives the geometric (failures).
- Sum of $r$ independent geometrics.
- Variance exceeds the mean, so it models over-dispersed counts.

![Negative binomial (number of failures)](images/distributions/negative-binomial-number-of-failures.png)

## Negative binomial (number of trials)

$X=Y+r$

Number of trials until and including the $r$-th success.

| | |
|---|---|
| Parameters | $r=1,2,\dots;\ 0<p\le1$ |
| Support | $\{r,r+1,\dots\}$ |
| pmf $f(x)$ | $\displaystyle \binom{x-1}{r-1}p^r(1-p)^{x-r}$ |
| cdf $F(x)$ | $\displaystyle \sum_{k\le x}f(k)$ |
| Mean | $\displaystyle \frac{r}{p}$ |
| Variance | $\displaystyle \frac{r(1-p)}{p^2}$ |
| mgf | $\displaystyle \left(\frac{pe^t}{1-(1-p)e^t}\right)^r,\ t<-\ln(1-p)$ |
| In R | `dnbinom(x - r, r, p)`, `pnbinom(x - r, r, p)`, `qnbinom(u, r, p) + r` |

- Sum of $r$ independent $\text{geom}(p)$ (trials).
- Binomial fixes the trials and counts successes. This fixes the successes and counts trials.

![Negative binomial (number of trials)](images/distributions/negative-binomial-number-of-trials.png)

## Beta-binomial

$X\sim\text{BetaBin}(n,a,b)$

A binomial whose success probability is itself random: $p\sim\text{beta}(a,b)$, then $X\mid p\sim\text{bin}(n,p)$.

| | |
|---|---|
| Parameters | $n=1,2,\dots;\ a,b>0$ |
| Support | $\{0,1,\dots,n\}$ |
| pmf $f(x)$ | $\displaystyle \binom{n}{x}\frac{B(x+a,\,n-x+b)}{B(a,b)}$ |
| cdf $F(x)$ | $\displaystyle \sum_{k\le x}f(k)$ |
| Mean | $\displaystyle \frac{na}{a+b}$ |
| Variance | $\displaystyle \frac{nab(n+a+b)}{(a+b)^2(a+b+1)}$ |
| mgf | $\displaystyle \text{not useful}$ |
| In R | `dbbinom`, `pbbinom`, `qbbinom` are in the code at the end |

- More spread than a binomial with the same mean.
- $a=b=1$ gives the discrete uniform on $\{0,\dots,n\}$.

![Beta-binomial](images/distributions/beta-binomial.png)

## Logarithmic

$X\sim\text{Log}(p)$

A heavily right-skewed count starting at 1, used for things like number of species or items per customer. It is in the course distribution table.

| | |
|---|---|
| Parameters | $0<p<1$ |
| Support | $\{1,2,\dots\}$ |
| pmf $f(x)$ | $\displaystyle \frac{(1-p)^x}{-x\ln p}$ |
| cdf $F(x)$ | $\displaystyle \sum_{k\le x}f(k)$ |
| Mean | $\displaystyle \frac{1-p}{-p\ln p}$ |
| Variance | $\displaystyle -\frac{(1-p)(1-p+\ln p)}{(p\ln p)^2}$ |
| mgf | $\displaystyle \frac{\ln[1-(1-p)e^t]}{\ln p},\ t<-\ln(1-p)$ |
| In R | `dlogser`, `plogser`, `qlogser` are in the code at the end |

- The mode is always 1.

![Logarithmic](images/distributions/logarithmic.png)

## Zeta (discrete Pareto)

$X\sim\text{zeta}(\gamma)$

Power-law counts: word frequencies, city ranks. A few values are huge.

| | |
|---|---|
| Parameters | $\gamma>0$ |
| Support | $\{1,2,\dots\}$ |
| pmf $f(x)$ | $\displaystyle \frac{x^{-(\gamma+1)}}{\zeta(\gamma+1)},\quad\zeta(s)=\sum_{j=1}^\infty j^{-s}$ |
| cdf $F(x)$ | $\displaystyle \sum_{k\le x}f(k)$ |
| Mean | $\displaystyle \frac{\zeta(\gamma)}{\zeta(\gamma+1)}\ \ (\gamma>1)$ |
| Variance | $\displaystyle \frac{\zeta(\gamma-1)}{\zeta(\gamma+1)}-\left(\frac{\zeta(\gamma)}{\zeta(\gamma+1)}\right)^2\ \ (\gamma>2)$ |
| mgf | $\displaystyle \text{does not exist}$ |
| In R | `dzeta`, `pzeta`, `qzeta` are in the code at the end |

- Heavy tail: the mean exists only if $\gamma>1$, the variance only if $\gamma>2$.

![Zeta (discrete Pareto)](images/distributions/zeta-discrete-pareto.png)

# Continuous distributions

## Uniform

$X\sim\text{unif}(a,b)$

Every interval of the same length inside $(a,b)$ is equally likely. The continuous version of equally likely outcomes.

| | |
|---|---|
| Parameters | $a<b$ |
| Support | $(a,b)$ |
| pdf $f(x)$ | $\displaystyle \frac{1}{b-a}$ |
| cdf $F(x)$ | $\displaystyle \frac{x-a}{b-a},\quad a<x<b$ |
| Mean | $\displaystyle \frac{a+b}{2}$ |
| Variance | $\displaystyle \frac{(b-a)^2}{12}$ |
| mgf | $\displaystyle \frac{e^{bt}-e^{at}}{(b-a)t},\ t\ne0$ |
| In R | `dunif(x, a, b)`, `punif`, `qunif`, `runif` |

- If $U\sim\text{unif}(0,1)$ then $F^{-1}(U)$ has cdf $F$. That is how the simulation panel works.
- If $X$ has continuous cdf $F$, then $F(X)\sim\text{unif}(0,1)$.

![Uniform](images/distributions/uniform.png)

## Normal

$X\sim N(\mu,\sigma^2)$

The bell curve: sums and averages of many small independent effects.

| | |
|---|---|
| Parameters | $-\infty<\mu<\infty;\ \sigma^2>0$ |
| Support | $(-\infty,\infty)$ |
| pdf $f(x)$ | $\displaystyle \frac{1}{\sqrt{2\pi\sigma^2}}e^{-(x-\mu)^2/(2\sigma^2)}$ |
| cdf $F(x)$ | $\displaystyle \Phi\!\left(\frac{x-\mu}{\sigma}\right)\ \text{(no closed form)}$ |
| Mean | $\displaystyle \mu$ |
| Variance | $\displaystyle \sigma^2$ |
| mgf | $\displaystyle \exp\!\left(\mu t+\tfrac12\sigma^2t^2\right)$ |
| In R | **Trap:** `dnorm(x, mean, sd)` takes the sd $\sigma$, not the variance $\sigma^2$ |

- **68 / 95 / 99.7 rule:** 68.3%, 95.4% and 99.7% of the area lies within 1, 2, 3 sd of the mean.
- Standardise: $Z=(X-\mu)/\sigma\sim N(0,1)$.
- Symmetry: $\Phi(-z)=1-\Phi(z)$.
- $aX+b\sim N(a\mu+b,\,a^2\sigma^2)$. Independent normals add: means add, variances add.
- The pdf changes concavity at $\mu\pm\sigma$.

![Normal](images/distributions/normal.png)

## Exponential

$X\sim\exp(\text{rate}=\lambda)$

Waiting time until the next event when events arrive at a constant rate $\lambda$.

| | |
|---|---|
| Parameters | $\lambda>0$ |
| Support | $(0,\infty)$ |
| pdf $f(x)$ | $\displaystyle \lambda e^{-\lambda x}$ |
| cdf $F(x)$ | $\displaystyle 1-e^{-\lambda x}$ |
| Mean | $\displaystyle \frac1\lambda$ |
| Variance | $\displaystyle \frac{1}{\lambda^2}$ |
| mgf | $\displaystyle \frac{\lambda}{\lambda-t},\ t<\lambda$ |
| In R | `dexp(x, rate)`, `pexp`, `qexp`, `rexp` |

- Memoryless: $P(X>s+t\mid X>s)=P(X>t)$. The only continuous distribution on $(0,\infty)$ with this.
- Tail $P(X>x)=e^{-\lambda x}$. Median $\ln2/\lambda$.
- $\exp(\lambda)=\Gamma(1,\lambda)$.
- Minimum of independent exponentials is exponential with the rates added.
- **Trap:** some books write $\exp(\text{mean}=\theta)$ with $f(x)=\frac1\theta e^{-x/\theta}$.

![Exponential](images/distributions/exponential.png)

## Gamma

$X\sim\Gamma(\alpha,\beta)$, $\beta$ = rate

Waiting time until the $\alpha$-th event at rate $\beta$. More generally, a flexible positive, right-skewed variable.

| | |
|---|---|
| Parameters | $\alpha>0$ (shape); $\beta>0$ (inverse scale) |
| Support | $(0,\infty)$ |
| pdf $f(x)$ | $\displaystyle \frac{\beta^\alpha}{\Gamma(\alpha)}x^{\alpha-1}e^{-\beta x}$ |
| cdf $F(x)$ | $\displaystyle \int_0^x f(u)\,du\ \text{(closed form for integer }\alpha)$ |
| Mean | $\displaystyle \frac\alpha\beta$ |
| Variance | $\displaystyle \frac{\alpha}{\beta^2}$ |
| mgf | $\displaystyle \left(\frac{\beta}{\beta-t}\right)^\alpha,\ t<\beta$ |
| In R | `dgamma(x, shape, rate)`, `pgamma`, `qgamma`, `rgamma`. Name `scale =` if you mean $1/\beta$ |

- Shape: $\alpha<1$ blows up at 0, $\alpha=1$ is exponential, $\alpha>1$ starts at 0 and has a hump at $(\alpha-1)/\beta$.
- Gamma function: $\Gamma(\alpha)=\int_0^\infty x^{\alpha-1}e^{-x}dx$, $\Gamma(\alpha)=(\alpha-1)\Gamma(\alpha-1)$, $\Gamma(n)=(n-1)!$, $\Gamma(1/2)=\sqrt\pi$.
- $cX\sim\Gamma(\alpha,\beta/c)$ for $c>0$.
- Independent with the same rate: $\Gamma(\alpha_1,\beta)+\Gamma(\alpha_2,\beta)=\Gamma(\alpha_1+\alpha_2,\beta)$.
- $2\beta X\sim\chi^2(2\alpha)$.

![Gamma](images/distributions/gamma.png)

## Chi-square

$X\sim\chi^2(n)$

Sum of $n$ squared independent standard normals. Drives inference about variances and goodness-of-fit tests.

| | |
|---|---|
| Parameters | $n=1,2,\dots$ degrees of freedom |
| Support | $(0,\infty)$ |
| pdf $f(x)$ | $\displaystyle \frac{(1/2)^{n/2}}{\Gamma(n/2)}x^{n/2-1}e^{-x/2}$ |
| cdf $F(x)$ | $\displaystyle \text{no simple form}$ |
| Mean | $\displaystyle n$ |
| Variance | $\displaystyle 2n$ |
| mgf | $\displaystyle (1-2t)^{-n/2},\ t<\tfrac12$ |
| In R | `dchisq(x, df)`, `pchisq`, `qchisq`, `rchisq` |

- $\chi^2(n)=\Gamma(n/2,\,1/2)$.
- $\chi^2(2)=\exp(\text{rate}=1/2)$.
- Independent chi-squares add their degrees of freedom.
- $(n-1)S^2/\sigma^2\sim\chi^2(n-1)$ for a normal sample.

![Chi-square](images/distributions/chi-square.png)

## Student's t

$T\sim t(\nu)$

$T=Z/\sqrt{W/\nu}$ with $Z\sim N(0,1)$ and $W\sim\chi^2(\nu)$ independent. Used for means when $\sigma$ is unknown.

| | |
|---|---|
| Parameters | $\nu>0$ degrees of freedom |
| Support | $(-\infty,\infty)$ |
| pdf $f(x)$ | $\displaystyle \frac{\Gamma(\frac{\nu+1}{2})}{\sqrt{\nu\pi}\,\Gamma(\frac\nu2)}\left(1+\frac{x^2}{\nu}\right)^{-(\nu+1)/2}$ |
| cdf $F(x)$ | $\displaystyle \text{no simple form}$ |
| Mean | $\displaystyle 0\ \ (\nu>1)$ |
| Variance | $\displaystyle \frac{\nu}{\nu-2}\ \ (\nu>2)$ |
| mgf | $\displaystyle \text{does not exist}$ |
| In R | `dt(x, df)`, `pt`, `qt`, `rt` |

- Bell shaped with heavier tails than the normal. Approaches $N(0,1)$ as $\nu\to\infty$.
- $t(1)$ is the standard Cauchy.
- $T^2\sim F(1,\nu)$.
- $\frac{\bar X-\mu}{S/\sqrt n}\sim t(n-1)$ for a normal sample.

![Student's t](images/distributions/student-s-t.png)

## F

$X\sim F(d_1,d_2)$

Ratio of two independent chi-squares, each over its degrees of freedom. Used to compare variances, in ANOVA and regression.

| | |
|---|---|
| Parameters | $d_1,d_2>0$ |
| Support | $(0,\infty)$ |
| pdf $f(x)$ | $\displaystyle \frac{(d_1/d_2)^{d_1/2}\,x^{d_1/2-1}}{B(d_1/2,\,d_2/2)}\left(1+\frac{d_1}{d_2}x\right)^{-(d_1+d_2)/2}$ |
| cdf $F(x)$ | $\displaystyle \text{no simple form}$ |
| Mean | $\displaystyle \frac{d_2}{d_2-2}\ \ (d_2>2)$ |
| Variance | $\displaystyle \frac{2d_2^2(d_1+d_2-2)}{d_1(d_2-2)^2(d_2-4)}\ \ (d_2>4)$ |
| mgf | $\displaystyle \text{does not exist}$ |
| In R | `df(x, d1, d2)`, `pf`, `qf`, `rf` |

- $1/X\sim F(d_2,d_1)$.
- $\frac{S_1^2/\sigma_1^2}{S_2^2/\sigma_2^2}\sim F(n_1-1,n_2-1)$ for two independent normal samples.

![F](images/distributions/f.png)

## Beta

$X\sim\text{beta}(a,b)$

A random proportion or probability. The usual prior for a binomial $p$.

| | |
|---|---|
| Parameters | $a>0,\ b>0$ |
| Support | $(0,1)$ |
| pdf $f(x)$ | $\displaystyle \frac{x^{a-1}(1-x)^{b-1}}{B(a,b)},\quad B(a,b)=\frac{\Gamma(a)\Gamma(b)}{\Gamma(a+b)}$ |
| cdf $F(x)$ | $\displaystyle \text{no simple form}$ |
| Mean | $\displaystyle \frac{a}{a+b}$ |
| Variance | $\displaystyle \frac{ab}{(a+b)^2(a+b+1)}$ |
| mgf | $\displaystyle \text{not useful; }E[X^k]=\frac{B(a+k,b)}{B(a,b)}$ |
| In R | `dbeta(x, a, b)`, `pbeta`, `qbeta`, `rbeta` |

- $\text{beta}(1,1)=\text{unif}(0,1)$.
- $a,b<1$ is U shaped. $a=b$ is symmetric.
- $1-X\sim\text{beta}(b,a)$.
- If $X\sim\Gamma(a,\beta)$, $Y\sim\Gamma(b,\beta)$ independent, then $X/(X+Y)\sim\text{beta}(a,b)$.

![Beta](images/distributions/beta.png)

## Log-normal

$X\sim\text{lognormal}(\mu,\sigma^2)$

$X=e^Y$ with $Y\sim N(\mu,\sigma^2)$: products of many positive effects, such as incomes and prices.

| | |
|---|---|
| Parameters | $-\infty<\mu<\infty;\ \sigma>0$ |
| Support | $(0,\infty)$ |
| pdf $f(x)$ | $\displaystyle \frac{1}{x\sigma\sqrt{2\pi}}e^{-(\ln x-\mu)^2/(2\sigma^2)}$ |
| cdf $F(x)$ | $\displaystyle \Phi\!\left(\frac{\ln x-\mu}{\sigma}\right)$ |
| Mean | $\displaystyle e^{\mu+\sigma^2/2}$ |
| Variance | $\displaystyle e^{2\mu+2\sigma^2}-e^{2\mu+\sigma^2}$ |
| mgf | $\displaystyle \text{does not exist; }E[X^k]=e^{k\mu+k^2\sigma^2/2}$ |
| In R | `dlnorm(x, meanlog, sdlog)`, `plnorm`, `qlnorm`, `rlnorm` |

- $\mu$ and $\sigma$ describe $\ln X$, not $X$.
- Median $e^\mu$ < mean: right skew.

![Log-normal](images/distributions/log-normal.png)

## Weibull

$X\sim\text{Weibull}(\gamma,\beta)$

Lifetimes and reliability, where the failure rate changes with age.

| | |
|---|---|
| Parameters | $\gamma>0$ (shape); $\beta>0$ (scale) |
| Support | $(0,\infty)$ |
| pdf $f(x)$ | $\displaystyle \frac{\gamma}{\beta}\left(\frac x\beta\right)^{\gamma-1}e^{-(x/\beta)^\gamma}$ |
| cdf $F(x)$ | $\displaystyle 1-e^{-(x/\beta)^\gamma}$ |
| Mean | $\displaystyle \beta\,\Gamma\!\left(1+\tfrac1\gamma\right)$ |
| Variance | $\displaystyle \beta^2\left[\Gamma\!\left(1+\tfrac2\gamma\right)-\Gamma^2\!\left(1+\tfrac1\gamma\right)\right]$ |
| mgf | $\displaystyle \text{not useful; }E[X^k]=\beta^k\Gamma\!\left(1+\tfrac k\gamma\right)$ |
| In R | `dweibull(x, shape, scale)`, `pweibull`, `qweibull`, `rweibull` |

- Hazard $\frac\gamma\beta(x/\beta)^{\gamma-1}$: falling if $\gamma<1$, constant if $\gamma=1$ (exponential with rate $1/\beta$), rising if $\gamma>1$.
- The course table adds a shift $\alpha$: replace $x$ by $x-\alpha$ and add $\alpha$ to the mean.

![Weibull](images/distributions/weibull.png)

## Laplace (bilateral exponential)

$X\sim\text{Laplace}(\alpha,\beta)$

Two exponentials back to back: sharp peak at $\alpha$, tails heavier than the normal.

| | |
|---|---|
| Parameters | $-\infty<\alpha<\infty;\ \beta>0$ (rate) |
| Support | $(-\infty,\infty)$ |
| pdf $f(x)$ | $\displaystyle \frac\beta2e^{-\beta\lvert x-\alpha\rvert}$ |
| cdf $F(x)$ | $\displaystyle \tfrac12e^{\beta(x-\alpha)}\ (x<\alpha),\ \ 1-\tfrac12e^{-\beta(x-\alpha)}\ (x\ge\alpha)$ |
| Mean | $\displaystyle \alpha$ |
| Variance | $\displaystyle \frac{2}{\beta^2}$ |
| mgf | $\displaystyle \frac{e^{t\alpha}}{1-t^2/\beta^2},\ \lvert t\rvert<\beta$ |
| In R | `dlaplace`, `plaplace`, `qlaplace` are in the code at the end |

- The difference of two independent $\exp(\beta)$ variables is Laplace$(0,\beta)$.

![Laplace (bilateral exponential)](images/distributions/laplace-bilateral-exponential.png)

## Logistic

$X\sim\text{logistic}(\alpha,\beta)$

Looks like a normal with slightly heavier tails. Its cdf is the S curve of logistic regression.

| | |
|---|---|
| Parameters | $-\infty<\alpha<\infty;\ \beta>0$ (scale) |
| Support | $(-\infty,\infty)$ |
| pdf $f(x)$ | $\displaystyle \frac{e^{-(x-\alpha)/\beta}}{\beta\left(1+e^{-(x-\alpha)/\beta}\right)^2}$ |
| cdf $F(x)$ | $\displaystyle \frac{1}{1+e^{-(x-\alpha)/\beta}}$ |
| Mean | $\displaystyle \alpha$ |
| Variance | $\displaystyle \frac{\beta^2\pi^2}{3}$ |
| mgf | $\displaystyle e^{\alpha t}\,\beta\pi t\csc(\beta\pi t),\ \lvert t\rvert<1/\beta$ |
| In R | `dlogis(x, location, scale)`, `plogis`, `qlogis`, `rlogis` |

- Quantile function is the logit: $\alpha+\beta\ln\frac{u}{1-u}$.

![Logistic](images/distributions/logistic.png)

## Gumbel (extreme value)

$X\sim\text{Gumbel}(\alpha,\beta)$

Distribution of the maximum of many observations: annual flood height, worst-case load.

| | |
|---|---|
| Parameters | $-\infty<\alpha<\infty;\ \beta>0$ |
| Support | $(-\infty,\infty)$ |
| pdf $f(x)$ | $\displaystyle \frac1\beta e^{-z-e^{-z}},\quad z=\frac{x-\alpha}{\beta}$ |
| cdf $F(x)$ | $\displaystyle \exp\!\left(-e^{-(x-\alpha)/\beta}\right)$ |
| Mean | $\displaystyle \alpha+\beta\gamma,\ \ \gamma\approx0.577216$ |
| Variance | $\displaystyle \frac{\beta^2\pi^2}{6}$ |
| mgf | $\displaystyle e^{\alpha t}\,\Gamma(1-\beta t),\ t<1/\beta$ |
| In R | `dgumbel`, `pgumbel`, `qgumbel` are in the code at the end |

- Right skewed. Mode at $\alpha$.

![Gumbel (extreme value)](images/distributions/gumbel-extreme-value.png)

## Pareto

$X\sim\text{Pareto}(\gamma)$ (course form, starts at 0)

Power-law tail: wealth, file sizes, insurance losses.

| | |
|---|---|
| Parameters | $\gamma>0$ |
| Support | $(0,\infty)$ |
| pdf $f(x)$ | $\displaystyle \frac{\gamma}{(1+x)^{\gamma+1}}$ |
| cdf $F(x)$ | $\displaystyle 1-(1+x)^{-\gamma}$ |
| Mean | $\displaystyle \frac{1}{\gamma-1}\ \ (\gamma>1)$ |
| Variance | $\displaystyle \frac{\gamma}{(\gamma-2)(\gamma-1)^2}\ \ (\gamma>2)$ |
| mgf | $\displaystyle \text{does not exist}$ |
| In R | `dpareto`, `ppareto`, `qpareto` are in the code at the end |

- This is the Lomax form. The classical Pareto is $1+X$, on $(1,\infty)$, with mean $\gamma/(\gamma-1)$ and the same variance.

![Pareto](images/distributions/pareto.png)

## Cauchy

$X\sim\text{Cauchy}(\alpha,\beta)$

Looks like a bell, but the tails are so heavy that it has no mean. The standard counterexample to the law of large numbers and CLT.

| | |
|---|---|
| Parameters | $-\infty<\alpha<\infty;\ \beta>0$ |
| Support | $(-\infty,\infty)$ |
| pdf $f(x)$ | $\displaystyle \frac{1}{\beta\pi\left[1+\left(\frac{x-\alpha}{\beta}\right)^2\right]}$ |
| cdf $F(x)$ | $\displaystyle \frac12+\frac1\pi\arctan\frac{x-\alpha}{\beta}$ |
| Mean | $\displaystyle \text{does not exist}$ |
| Variance | $\displaystyle \text{does not exist}$ |
| mgf | $\displaystyle \text{does not exist}$ |
| In R | `dcauchy(x, location, scale)`, `pcauchy`, `qcauchy`, `rcauchy` |

- $\alpha$ is the median, $\beta$ is half the interquartile range.
- The average of $n$ iid Cauchys has the same Cauchy distribution: averaging does not help.
- $Z_1/Z_2$ for independent standard normals is standard Cauchy.

![Cauchy](images/distributions/cauchy.png)

# Joint distributions

| Concept | Formula |
|---|---|
| Joint pmf / pdf | $f(x,y)$, sums or integrates to 1 |
| Marginal | $f_X(x)=\sum_yf(x,y)$ or $\int f(x,y)\,dy$ |
| Conditional | $f_{Y\mid X}(y\mid x)=f(x,y)/f_X(x)$ |
| Independence | $f(x,y)=f_X(x)f_Y(y)$ for all $x,y$ |
| Covariance | $\text{Cov}(X,Y)=E[XY]-E[X]E[Y]$ |
| Correlation | $\rho=\text{Cov}(X,Y)/(\sigma_X\sigma_Y)\in[-1,1]$ |

## Multinomial

$n$ independent trials with $k$ possible categories, probabilities $p_1,\dots,p_k$ summing to 1. $X_i$ counts category $i$.

$$f(x_1,\dots,x_k)=\frac{n!}{x_1!\cdots x_k!}p_1^{x_1}\cdots p_k^{x_k},\quad\textstyle\sum x_i=n$$

- $E[X_i]=np_i$, $\text{Var}(X_i)=np_i(1-p_i)$, $\text{Cov}(X_i,X_j)=-np_ip_j$.
- mgf $\left(\sum_ip_ie^{t_i}\right)^n$. Each $X_i\sim\text{bin}(n,p_i)$. In R: `dmultinom`, `rmultinom`.

The chart shows $k=3$. The third count is $n-x_1-x_2$, so the support is a triangle and $X_1,X_2$ are negatively correlated.

![Multinomial](images/distributions/multinomial.png)

## Bivariate normal

$$f(x,y)=\frac{1}{2\pi\sigma_X\sigma_Y\sqrt{1-\rho^2}}\exp\!\left(-\frac{z_x^2-2\rho z_xz_y+z_y^2}{2(1-\rho^2)}\right),\quad z_x=\frac{x-\mu_X}{\sigma_X},\ z_y=\frac{y-\mu_Y}{\sigma_Y}$$

- Marginals: $X\sim N(\mu_X,\sigma_X^2)$, $Y\sim N(\mu_Y,\sigma_Y^2)$.
- Conditional: $Y\mid X=x\sim N\!\left(\mu_Y+\rho\frac{\sigma_Y}{\sigma_X}(x-\mu_X),\ \sigma_Y^2(1-\rho^2)\right)$. The conditional mean is the regression line.
- $aX+bY$ is normal with variance $a^2\sigma_X^2+b^2\sigma_Y^2+2ab\rho\sigma_X\sigma_Y$.
- For jointly normal variables, $\rho=0$ means independent. This is not true in general.

The red line in each chart is $E[Y\mid X=x]$.

![Bivariate normal](images/distributions/bivariate-normal.png)

# Sampling distributions and inference

For an iid sample $X_1,\dots,X_n$ with mean $\mu$ and variance $\sigma^2$: $\bar X=\frac1n\sum X_i$ and $S^2=\frac{1}{n-1}\sum(X_i-\bar X)^2$.

| Statistic | Distribution | Needs |
|---|---|---|
| $\bar X$ | mean $\mu$, variance $\sigma^2/n$ | iid |
| $\dfrac{\bar X-\mu}{\sigma/\sqrt n}$ | $\approx N(0,1)$ for large $n$ (CLT); exact if data normal | finite variance |
| $\dfrac{\bar X-\mu}{S/\sqrt n}$ | $t(n-1)$ | normal data |
| $\dfrac{(n-1)S^2}{\sigma^2}$ | $\chi^2(n-1)$, independent of $\bar X$ | normal data |
| $\dfrac{S_1^2/\sigma_1^2}{S_2^2/\sigma_2^2}$ | $F(n_1-1,n_2-1)$ | two independent normal samples |
| $\dfrac{\hat p-p}{\sqrt{p(1-p)/n}}$ | $\approx N(0,1)$ | $np$ and $n(1-p)$ at least 10 |

## Central limit theorem

Averages become normal even when the data is not. Here the data is $\exp(1)$, very skewed.

![Central limit theorem](images/distributions/central-limit-theorem.png)

## Critical values

$z_\alpha$ is the value with area $\alpha$ to its **right**. The same convention is used for $t_{\alpha,\nu}$ and $\chi^2_{\alpha,\nu}$. R's `q` functions take the area to the **left**, so pass $1-\alpha$.

| Confidence | $\alpha/2$ | $z_{\alpha/2}$ |
|---|---|---|
| 90% | 0.05 | 1.645 |
| 95% | 0.025 | 1.960 |
| 99% | 0.005 | 2.576 |

```text
z critical values (columns are the right-tail area)
  0.1  0.05 0.025  0.01 0.005 
1.282 1.645 1.960 2.326 2.576 

t critical values
     alpha
df      0.1  0.05  0.025   0.01  0.005
  1   3.078 6.314 12.706 31.821 63.657
  2   1.886 2.920  4.303  6.965  9.925
  5   1.476 2.015  2.571  3.365  4.032
  10  1.372 1.812  2.228  2.764  3.169
  20  1.325 1.725  2.086  2.528  2.845
  30  1.310 1.697  2.042  2.457  2.750
  100 1.290 1.660  1.984  2.364  2.626

chi-square critical values
     alpha
df     0.975   0.95    0.05   0.025
  1    0.001  0.004   3.841   5.024
  2    0.051  0.103   5.991   7.378
  5    0.831  1.145  11.070  12.833
  10   3.247  3.940  18.307  20.483
  20   9.591 10.851  31.410  34.170
  30  16.791 18.493  43.773  46.979
  100 74.222 77.929 124.342 129.561
```

# How the families connect

| From | Operation | To |
|---|---|---|
| Bernoulli($p$) | sum $n$ independent | bin($n,p$) |
| bin($n,p$) | $n\to\infty$, $p\to0$, $np=\lambda$ | Poisson($\lambda$) |
| bin($n,p$), Poisson($\lambda$) | large $n$ or $\lambda$ | approximately normal |
| hypergeom($M,K,n$) | $M\to\infty$, $K/M\to p$ | bin($n,p$) |
| geom($p$) | sum $r$ independent | negative binomial($r,p$) |
| bin($n,p$) | $p\sim$ beta($a,b$) | beta-binomial |
| unif(0,1) | $-\ln U/\lambda$ | $\exp(\lambda)$ |
| $\exp(\lambda)$ | sum $n$ independent | $\Gamma(n,\lambda)$ |
| $\exp(\lambda)$ | $X^{1/\gamma}$ | Weibull(shape $\gamma$, scale $\lambda^{-1/\gamma}$) |
| $\exp(\lambda)$ | difference of two | Laplace($0,\lambda$) |
| $\Gamma(\alpha,\beta)$ | $\alpha=n/2$, $\beta=1/2$ | $\chi^2(n)$ |
| two gammas, same rate | $X/(X+Y)$ | beta |
| $N(0,1)$ | sum of $n$ squares | $\chi^2(n)$ |
| $N(0,1)$, $\chi^2(\nu)$ | $Z/\sqrt{W/\nu}$ | $t(\nu)$ |
| two $\chi^2$ | $(U/d_1)/(V/d_2)$ | $F(d_1,d_2)$ |
| $t(\nu)$ | square / $\nu=1$ / $\nu\to\infty$ | $F(1,\nu)$ / Cauchy / $N(0,1)$ |
| $N(\mu,\sigma^2)$ | $e^X$ | log-normal |

# R code for distributions base R does not ship

Paste this into R before using `ddunif`, `dbbinom`, `dlogser`, `dzeta`, `dlaplace`, `dgumbel` or `dpareto` and their `p` and `q` versions.

```r
# Distributions that base R does not ship: pmf/pdf (d), cdf (p), quantile (q)
# Smallest support point whose cdf reaches u
q_lookup <- function(u, support, cdf) {
  support[pmin(findInterval(u, cdf, left.open = TRUE) + 1, length(support))]
}

ddunif <- function(x, n) ifelse(x %in% 0:n, 1 / (n + 1), 0)
pdunif <- function(x, n) pmin(pmax((floor(x) + 1) / (n + 1), 0), 1)
qdunif <- function(u, n) pmax(ceiling(u * (n + 1)) - 1, 0)

dbbinom <- function(x, n, a, b) {
  ifelse(x %in% 0:n, choose(n, x) * beta(x + a, n - x + b) / beta(a, b), 0)
}
pbbinom <- function(x, n, a, b) {
  sapply(x, function(v) if (v < 0) 0 else sum(dbbinom(0:min(floor(v), n), n, a, b)))
}
qbbinom <- function(u, n, a, b) q_lookup(u, 0:n, cumsum(dbbinom(0:n, n, a, b)))

dlogser <- function(x, p) {
  ifelse(x >= 1 & x == floor(x), -(1 - p)^x / (pmax(x, 1) * log(p)), 0)
}
plogser <- function(x, p) {
  sapply(x, function(v) if (v < 1) 0 else sum(dlogser(1:floor(v), p)))
}
qlogser <- function(u, p) q_lookup(u, 1:10000, cumsum(dlogser(1:10000, p)))

# Riemann zeta for s > 1 (sum plus Euler-Maclaurin tail)
zeta <- function(s, m = 1000) {
  sum((1:(m - 1))^-s) + m^(1 - s) / (s - 1) + m^-s / 2 + s * m^(-s - 1) / 12
}
dzeta <- function(x, g) ifelse(x >= 1 & x == floor(x), pmax(x, 1)^-(g + 1) / zeta(g + 1), 0)
pzeta <- function(x, g) {
  sapply(x, function(v) if (v < 1) 0 else sum(dzeta(1:floor(v), g)))
}
qzeta <- function(u, g) q_lookup(u, 1:100000, cumsum(dzeta(1:100000, g)))

dlaplace <- function(x, a, b) b / 2 * exp(-b * abs(x - a))
plaplace <- function(x, a, b) ifelse(x < a, exp(b * (x - a)) / 2, 1 - exp(-b * (x - a)) / 2)
qlaplace <- function(u, a, b) {
  ifelse(u < 0.5, a + log(2 * u) / b, a - log(2 * (1 - u)) / b)
}

dgumbel <- function(x, a, b) exp(-(x - a) / b - exp(-(x - a) / b)) / b
pgumbel <- function(x, a, b) exp(-exp(-(x - a) / b))
qgumbel <- function(u, a, b) a - b * log(-log(u))

dpareto <- function(x, g) ifelse(x > 0, g / (1 + pmax(x, 0))^(g + 1), 0)
ppareto <- function(x, g) ifelse(x > 0, 1 - (1 + pmax(x, 0))^-g, 0)
qpareto <- function(u, g) (1 - u)^(-1 / g) - 1
```
