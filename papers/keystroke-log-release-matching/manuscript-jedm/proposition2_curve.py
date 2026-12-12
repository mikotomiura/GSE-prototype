"""The example curve of Proposition 2 (Section 7.1): the accuracy of the Bayes-optimal attacker, as a multiple of
chance, when one released value and a quantity that the attacker computes from each candidate text are bivariate
normal with correlation rho. Synthetic only; it reads no data.

    python3 -I proposition2_curve.py

The true candidate's quantity g0 and the released value v = rho g0 + sqrt(1 - rho^2) e are standard normal; the N - 1
other candidates' quantities are independent standard normal. The likelihood of candidate j is maximal for the g_j
closest to c = v / rho, so the attacker chooses that candidate, and it is right when none of the N - 1 others lies
closer to c than g0. Given (g0, e), that has probability (1 - p)^(N - 1), with p = Phi(c + d) - Phi(c - d) and
d = |g0 - c|. The accuracy is the mean of this probability over simulated (g0, e), with a fixed seed; the standard
error comes from 20 batches.
"""
import numpy as np
from scipy.stats import norm

SEED = 20261212
BATCHES = 20
BATCH = 1_000_000


def multiple_of_chance(rho, n, rng):
    s = np.sqrt(1.0 - rho * rho)
    means = []
    for _ in range(BATCHES):
        g0 = rng.standard_normal(BATCH)
        c = (rho * g0 + s * rng.standard_normal(BATCH)) / rho
        d = np.abs(g0 - c)
        p = np.minimum(norm.cdf(c + d) - norm.cdf(c - d), 1.0 - 1e-16)
        means.append(np.mean(np.exp((n - 1) * np.log1p(-p))))
    m = np.array(means) * n
    return m.mean(), m.std(ddof=1) / np.sqrt(BATCHES)


def main():
    rng = np.random.default_rng(SEED)
    for n in (10, 100, 1000):
        for rho in (0.1, 0.2, 0.3, 0.35, 0.4, 0.5, 0.7):
            m, se = multiple_of_chance(rho, n, rng)
            print(f"N = {n:5d}  rho = {rho:.2f}  multiple of chance {m:.3f} (standard error {se:.3f})")


if __name__ == "__main__":
    main()
