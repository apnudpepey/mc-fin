import numpy as np

from mc.analytic import bs_call
from mc.estimators import mc_estimate
from mc.payoffs import call_payoff
from mc.variance_reduction import importance_sampling

S0, K, r, sigma, T = 100, 150, 0.05, 0.2, 1
rng = np.random.default_rng(0)

def call_from_Z(Z):
    S_T = S0 * np.exp((r - 0.5 * sigma**2) * T + sigma * np.sqrt(T) * Z)
    return np.exp(-r * T) * call_payoff(S_T, K)

mu = (np.log(K / S0) - (r - 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
plain = mc_estimate(call_from_Z(rng.standard_normal(100_000)))
imp = importance_sampling(call_from_Z, mu, 100_000, rng)

print("BS:", bs_call(S0, K, r, sigma, T))
print("plain:", plain["mean"], "SE", plain["se"])
print("IS:   ", imp["mean"], "SE", imp["se"], " mu", mu)
print("variance ratio:", (plain["se"] / imp["se"]) ** 2)