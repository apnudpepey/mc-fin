import numpy as np

from mc.analytic import bs_call
from mc.estimators import mc_estimate
from mc.paths import gbm_paths
from mc.payoffs import down_and_out_call_payoff

S0, K, B, r, sigma, T = 100, 100, 90, 0.05, 0.2, 1
n = 200_000
TRUE_CONTINUOUS = 8.665     # exact price if checked every instant (closed-form barrier formula)

print("Plain European (no barrier):", bs_call(S0, K, r, sigma, T))
for m in [4, 12, 52, 252]:
    rng = np.random.default_rng(3)
    paths = gbm_paths(S0, r, sigma, T, m, n, rng)
    result = mc_estimate(np.exp(-r * T) * down_and_out_call_payoff(paths, K, B))
    bias = result["mean"] - TRUE_CONTINUOUS
    print(f"m={m:>3}: price={result['mean']:.3f}  SE={result['se']:.3f}  bias={bias:+.3f}")