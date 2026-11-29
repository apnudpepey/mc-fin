import numpy as np
from scipy.stats import norm

def bs_call(S0, K, r, sigma, T):
    """Black-Scholes formula for a European call option
    
    Args:
        S0: initial stock price
        K: strike price
        r: risk-free interest rate
        sigma: volatility of the underlying stock
        T: time to maturity in years
    
    Returns:
        call option price
    """
    d1 = (np.log(S0/K) + (r + 0.5*sigma**2)*T) / (sigma*np.sqrt(T))
    d2 = d1 - sigma*np.sqrt(T)
    call_price = S0*norm.cdf(d1) - K*np.exp(-r*T)*norm.cdf(d2)
    return call_price

def geometric_asian_call(S0, K, r, sigma, T, m):
    """Exact price of a geometric-average Asian call, m equally spaced dates (lognormal formula).

    The geometric average of GBM prices is lognormal, so the price has a Black-Scholes-style formula.
    """
    mu_G = np.log(S0) + (r - 0.5 * sigma**2) * T * (m + 1) / (2 * m)
    var_G = sigma**2 * T * (m + 1) * (2 * m + 1) / (6 * m**2)
    sig_G = np.sqrt(var_G)

    d1 = (mu_G - np.log(K) + var_G) / sig_G
    d2 = d1 - sig_G
    return np.exp(-r * T) * (np.exp(mu_G + 0.5 * var_G) * norm.cdf(d1) - K * norm.cdf(d2))