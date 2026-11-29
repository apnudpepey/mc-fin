import numpy as np

from mc.analytic import bs_call
from mc.estimators import mc_estimate
from mc.paths import gbm_terminal, gbm_paths
from mc.payoffs import call_payoff, asian_call_payoff

def test_mc_call_matches_black_scholes():
    S0, K, r, sigma, T = 100, 100, 0.05, 0.2, 1
    rng = np.random.default_rng(0)
    S_T = gbm_terminal(S0, r, sigma, T, 200_000, rng)
    result = mc_estimate(np.exp(-r * T) * call_payoff(S_T, K))
    exact = bs_call(S0, K, r, sigma, T)
    assert abs(result["mean"] - exact) < 3 * result["se"]

def test_asian_with_one_date_matches_black_scholes():
    # With m = 1 the average is just S(T), so the Asian call is a European call
    S0, K, r, sigma, T = 100, 100, 0.05, 0.2, 1
    rng = np.random.default_rng(0)

    paths = gbm_paths(S0, r, sigma, T, 1, 200_000, rng)          # m = 1
    payoffs = np.exp(-r * T) * asian_call_payoff(paths, K)            # discounted Asian payoffs
    result = mc_estimate(payoffs)
    exact = bs_call(S0, K, r, sigma, T)
    assert abs(result["mean"] - exact) < 3 * result["se"]

from mc.paths import correlated_gbm_terminal
from mc.payoffs import basket_call_payoff

def test_basket_with_rho_one_matches_black_scholes():
    # rho = 1: both stocks identical, so the basket is one stock -> European call
    S0, K, r, sigma, T = 100, 100, 0.05, 0.2, 1
    rng = np.random.default_rng(0)

    S1, S2 = correlated_gbm_terminal(S0, r, sigma, T, 1.0, 200_000, rng)
    payoffs = np.exp(-r * T) * basket_call_payoff(S1, S2, K)
    result = mc_estimate(payoffs)
    exact = bs_call(S0, K, r, sigma, T)

    assert abs(result["mean"] - exact) < 3 * result["se"]

from mc.analytic import geometric_asian_call
from mc.payoffs import geometric_asian_call_payoff

def test_geometric_asian_formula_matches_simulation():
    S0, K, r, sigma, T, m = 100, 100, 0.05, 0.2, 1, 12
    rng = np.random.default_rng(1)
    paths = gbm_paths(S0, r, sigma, T, m, 200_000, rng)
    result = mc_estimate(np.exp(-r * T) * geometric_asian_call_payoff(paths, K))
    exact = geometric_asian_call(S0, K, r, sigma, T, m)
    assert abs(result["mean"] - exact) < 3 * result["se"]