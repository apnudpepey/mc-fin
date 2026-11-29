import numpy as np

from mc.analytic import bs_call
from mc.estimators import mc_estimate
from mc.paths import gbm_terminal
from mc.payoffs import call_payoff
from mc.variance_reduction import control_variate

S0, K, r, sigma, T = 100, 100, 0.05, 0.2, 1
rng = np.random.default_rng(0)

S_T = gbm_terminal(S0, r, sigma, T, 100_000, rng)
Y = np.exp(-r * T) * call_payoff(S_T, K)

plain = mc_estimate(Y)
cv, b = control_variate(Y, S_T, S0 * np.exp(r * T))

print("BS:", bs_call(S0, K, r, sigma, T))
print("plain:", plain["mean"], "SE", plain["se"])
print("CV:   ", cv["mean"], "SE", cv["se"], "b", b)
print("variance ratio:", (plain["se"] / cv["se"]) ** 2)