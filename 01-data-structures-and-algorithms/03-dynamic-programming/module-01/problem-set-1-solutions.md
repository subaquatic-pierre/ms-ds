# Problem Set 1: worked solutions

Divide and conquer, FFT. The code blocks run in order inside `problem-set-1.ipynb` (same folder).

## Problem 1: Max subarray in Θ(n)

**Question.** Find the largest `a[j] - a[i]` with `i <= j`, in one pass.

**Idea.** If you sell at position `j`, the best buy is the smallest value seen up to `j`. Keep that minimum and the best difference so far.

```python
def maxSubArray(a):
    min_so_far = float("inf")
    best = 0  # i == j is allowed, so the answer is never below 0
    for x in a:
        min_so_far = min(min_so_far, x)
        best = max(best, x - min_so_far)
    return best
```

**Complexity.** Θ(n) time, Θ(1) space.

**Watch for.** The notebook text takes the minimum over `0..i-1` (strictly before). That version gives a negative answer on a strictly decreasing array; this one gives 0. The tests do not tell them apart.

## Problem 2: Polynomial multiplication with FFT

**Question.** Multiply two coefficient lists using `fft` and `ifft`.

**Idea.** Multiplying coefficients directly is slow. Instead evaluate both polynomials at the roots of unity (FFT), multiply the values point by point, then convert back (inverse FFT).

The product has `len(a) + len(b) - 1` coefficients, so pad to that length **before** the FFT.

```python
from numpy import real
from numpy.fft import fft, ifft


def polynomial_multiply(a_coeff_list, b_coeff_list):
    size = len(a_coeff_list) + len(b_coeff_list) - 1
    A = fft(a_coeff_list, size)  # the second argument zero-pads
    B = fft(b_coeff_list, size)
    return list(real(ifft(A * B)))  # imaginary parts are rounding noise
```

**Complexity.** Θ(N log N), where N = m + n − 1.

## Problem 3: Is some n1 + n2 = n3, with n1 ∈ A, n2 ∈ B, n3 ∈ C?

**Question.** A, B, C are subsets of {0, …, n}. Decide in Θ(n log n).

**Idea.** Use each number as an exponent: `p_A(x) = Σ x^a`. Since `x^a · x^b = x^(a+b)`, the coefficient of `x^k` in `p_A · p_B` counts the pairs that sum to `k`. Then check whether any `k` in C has a non-zero count.

```python
def check_sum_exists(a, b, c, n):
    a_coeffs = [0] * (n + 1)  # n + 1 slots: n itself may be in a set
    b_coeffs = [0] * (n + 1)
    for x in a:
        a_coeffs[x] = 1
    for x in b:
        b_coeffs[x] = 1
    counts = polynomial_multiply(a_coeffs, b_coeffs)
    return any(counts[k] > 0.5 for k in c)  # 0.5 absorbs rounding error
```

**Complexity.** Θ(n log n). Trying all pairs would be Θ(n²).

## Problem 4: Split a price series by frequency

**Question.** Split the weekly natural gas prices into three bands: below 1/52 cycles per week, 1/52 to 1/13, and 1/13 and above.

**Idea.** The FFT writes the series as a sum of waves. To isolate a band, set every other coefficient to zero and apply the inverse FFT.

- Coefficient `i` has frequency `i/N` for the first half and `(i − N)/N` for the second (`fftfreq` does this).
- Filter on `|f|`, so each wave is kept together with its negative-frequency mirror. That keeps the result real.
- Use half-open bands `[lo, hi)` so every coefficient lands in exactly one band. The three parts then add back to the original.

```python
import numpy as np

fft_data = np.fft.fft(weekly_prices)
fft_frequencies = np.fft.fftfreq(len(weekly_prices))  # cycles per week


def band(lo, hi):
    f = np.abs(fft_frequencies)
    keep = (f >= lo) & (f < hi)
    return list(np.fft.ifft(np.where(keep, fft_data, 0)).real)


upto_1_year = band(0, 1 / 52)  # trend, including the mean
one_year_to_1_quarter = band(1 / 52, 1 / 13)  # seasonal
less_than_1_quarter = band(1 / 13, np.inf)  # short-term noise
```

**Complexity.** Θ(N log N).
