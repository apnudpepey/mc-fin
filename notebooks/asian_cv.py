import numpy as np

from mc.analytic import geometric_asian_call
from mc.estimators import mc_estimate
from mc.paths import gbm_paths
from mc.payoffs import asian_call_payoff, geometric_asian_call_payoff
from mc.variance_reduction import control_variate

S0, K, r, sigma, T, m = 100, 100, 0.05, 0.2, 1, 12
rng = np.random.default_rng(0)

paths = gbm_paths(S0, r, sigma, T, m, 100_000, rng)
disc = np.exp(-r * T)

Y = disc * asian_call_payoff(paths, K)              # what we want: arithmetic Asian
X = disc * geometric_asian_call_payoff(paths, K)    # the control: geometric Asian, SAME paths
x_true = geometric_asian_call(S0, K, r, sigma, T, m)

plain = mc_estimate(Y)
cv, b = control_variate(Y, X, x_true)

print("geometric exact:", x_true, " geometric simulated:", X.mean())
print("plain:", plain["mean"], "SE", plain["se"])
print("CV:   ", cv["mean"], "SE", cv["se"], " b", b)
print("variance ratio:", (plain["se"] / cv["se"]) ** 2)