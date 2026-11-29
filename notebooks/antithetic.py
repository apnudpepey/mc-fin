import numpy as np

from mc.analytic import bs_call
from mc.estimators import mc_estimate
from mc.payoffs import call_payoff
from mc.variance_reduction import antithetic

S0, K, r, sigma, T = 100, 100, 0.05, 0.2, 1
rng = np.random.default_rng(0)

def call_from_Z(Z):
    """Discounted European call payoff for an array of normals Z."""
    S_T = S0 * np.exp((r - 0.5 * sigma**2) * T + sigma * np.sqrt(T) * Z)
    return np.exp(-r * T) * call_payoff(S_T, K)

n_pairs = 50_000
anti = antithetic(call_from_Z, n_pairs, rng)
plain = mc_estimate(call_from_Z(rng.standard_normal(2 * n_pairs)))   # same work: 100,000 payoffs

print("BS:", bs_call(S0, K, r, sigma, T))
print("plain (100,000 paths):", plain["mean"], "SE", plain["se"])
print("antithetic (50,000 pairs):", anti["mean"], "SE", anti["se"])
print("variance ratio (same work):", (plain["se"] / anti["se"]) ** 2)

for n_strata, n_batches in [(10, 10_000), (100, 1_000), (1_000, 100)]:   # always 100,000 payoffs
    strat = stratified(call_from_Z, n_strata, n_batches, rng)
    print(f"K={n_strata:>5}: price={strat['mean']:.4f}  SE={strat['se']:.5f}  "
          f"ratio vs plain={(plain['se'] / strat['se']) ** 2:.0f}")