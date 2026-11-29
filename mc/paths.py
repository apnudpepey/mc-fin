import numpy as np

def gbm_terminal(S0, r, sigma, T, n, rng):
    """Simulaten n terminal stock prices using Geometric Brownian Motion
    
    Args:
        S0: initial stock price
        r: risk-free interest rate
        sigma: volatility of the stock
        T: time to maturity in years
        n_paths: number of simulated paths
        rng: optional random number generator 
    
    Returns:
        array of simulated terminal stock prices
    """
    Z = rng.standard_normal(n)
    drift = (r - 0.5 * sigma**2)*T
    ST = S0 * np.exp(drift + sigma * np.sqrt(T) * Z)
    return ST

def gbm_paths(S0, r, sigma, T, m, n, rng):
    """Simulate n GBM paths at m equally spaced dates up to T 

    New args:
        m: number of dates (e.g. 12 for monthly).
        n: number of paths.

    Returns:
        Array of shape (n, m): row i is path i, column j is the price at date j+1.
    """
    dt = T / m                               # length of each step
    Z = rng.standard_normal((n, m))          # n x m grid of independent normals
    steps = (r - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * Z
    log_paths = np.cumsum(steps, axis=1)     # running total across each row
    return S0 * np.exp(log_paths)            # S0 * exp(...)

def brownian_bridge(T, m, n, rng):
    """Brownian motion at m equally spaced dates, built by the Brownian bridge 

    m must be a power of 2. Returns an array of shape (n, m): W(t_1), ..., W(t_m).
    """
    dt = T / m
    Z = rng.standard_normal((n, m))       # m normals per path
    W = np.zeros((n, m + 1))              # column 0 is W(0) = 0, column m is W(T)

    W[:, m] = np.sqrt(T) * Z[:, 0]        # step 1: the end point, from the FIRST normal
    k = 1                                 # which normal to use next

    h = m                                 # current gap, in number of steps
    while h > 1:
        half = h // 2
        for left in range(0, m, h):       # every pair of known points, gap h apart
            right = left + h
            mid = left + half
            gap = h * dt                  # time between the two known points
            mean = (W[:, left] + W[:, right]) / 2  # average of W at left and right
            wiggle = np.sqrt(gap / 4)      # sqrt(gap / 4)
            W[:, mid] = mean + wiggle * Z[:, k]
            k += 1
        h = half                          # next round: gaps are half as big

    return W[:, 1:]                       # drop the W(0) = 0 column

from mc.rng import correlated_normals

def correlated_gbm_terminal(S0, r, sigma, T, rho, n, rng):
    """Two stocks at time T under GBM, with correlated luck 

    Returns:
        S1, S2: arrays of n terminal prices each.
    """
    X1, X2 = correlated_normals(rho, n, rng)         # correlated normals with correlation rho
    drift = (r - 0.5 * sigma**2) * T
    S1 = S0 * np.exp(drift + sigma * np.sqrt(T) * X1)  # S0 * exp(drift + sigma * sqrt(T) * X1)
    S2 = S0 * np.exp(drift + sigma * np.sqrt(T) * X2)  # S0 * exp(drift + sigma * sqrt(T) * X2)
    return S1, S2

def merton_terminal(S0, r, sigma, T, lam, mu_J, sigma_J, n, rng):
    """Stock price at T under Merton's jump-diffusion

    Jumps arrive at rate lam per year; each multiplies the price by exp(J), J ~ N(mu_J, sigma_J^2).

    Returns:
        Array of n terminal prices.
    """
    kappa = np.exp(mu_J + 0.5 * sigma_J**2) - 1       # average % change from one jump
    Z = rng.standard_normal(n)                         # the usual GBM luck
    N = rng.poisson(lam * T, n)                        # number of jumps on each path
    Z_jump = rng.standard_normal(n)                    # luck for the jump sizes
    log_jumps = N * mu_J + np.sqrt(N) * sigma_J * Z_jump
    drift = (r - 0.5 * sigma**2 - lam * kappa) * T
    return S0 * np.exp(drift + sigma * np.sqrt(T) * Z + log_jumps)