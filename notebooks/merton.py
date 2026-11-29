import numpy as np

from mc.analytic import bs_call
from mc.estimators import mc_estimate
from mc.paths import merton_terminal
from mc.payoffs import call_payoff

S0, K, r, sigma, T = 100, 100, 0.05, 0.2, 1
lam, mu_J, sigma_J = 0.5, -0.1, 0.15          # jumps: every 2 years on average, about -10% each
MERTON_EXACT = 11.66                           # from Merton's formula (answer key)

rng = np.random.default_rng(0)
S_T = merton_terminal(S0, r, sigma, T, lam, mu_J, sigma_J, 1_000_000, rng)
result = mc_estimate(np.exp(-r * T) * call_payoff(S_T, K))

print("Plain Black-Scholes (no jumps):", bs_call(S0, K, r, sigma, T))
print("Merton MC price:", result["mean"], "SE:", result["se"])
print("Merton exact:   ", MERTON_EXACT)
print("Within 3 SE?", abs(result["mean"] - MERTON_EXACT) < 3 * result["se"])