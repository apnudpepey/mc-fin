import numpy as np

from mc.analytic import bs_call
from mc.estimators import mc_estimate
from mc.paths import correlated_gbm_terminal
from mc.payoffs import basket_call_payoff

S0, K, r, sigma, T = 100, 100, 0.05, 0.2, 1
n = 400_000

print("Single stock (BS):", bs_call(S0, K, r, sigma, T))
for rho in [-0.5, 0, 0.5, 0.9, 1.0]:
    rng = np.random.default_rng(5)
    S1, S2 = correlated_gbm_terminal(S0, r, sigma, T, rho, n, rng)
    result = mc_estimate(np.exp(-r * T) * basket_call_payoff(S1, S2, K))
    print(f"rho={rho:+.1f}: basket price={result['mean']:.3f}  SE={result['se']:.3f}")