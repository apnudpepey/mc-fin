import numpy as np

def call_payoff(S_T, K):
    """Calculate the payoffs of a European call option
    
    Args:
        S_T: array of terminal stock prices
        K: strike price
    
    Returns:
        array of call option payoffs
    """
    return np.maximum(S_T - K, 0)

def asian_call_payoff(paths, K):
    """Payoff of an arithmetic-average Asian call

    Args:
        paths: array of shape (n, m), one simulated path per row.
        K: strike price.

    Returns:
        Array of n payoffs, max(average of each row - K, 0).
    """
    S_bar = paths.mean(axis=1)     # average along each row
    return call_payoff(S_bar, K)   # reuse an existing function

def lookback_payoff(paths, S0):
    """Floating-strike lookback: max price over the path (including S0) minus the final price

    Args:
        paths: array (n, m) of simulated prices.
        S0: starting price (counts as a possible maximum).

    Returns:
        Array of n payoffs.
    """
    path_max = np.maximum(paths.max(axis=1), S0)   # highest price on each path, at least S0
    S_T = paths[:, -1]
    return path_max - S_T

def down_and_out_call_payoff(paths, K, B):
    """Down-and-out call: a normal call, but worth 0 if the path ever hits the barrier B.

    Args:
        paths: array (n, m) of simulated prices.
        K: strike.
        B: barrier (below the starting price).

    Returns:
        Array of n payoffs.
    """
    alive = paths.min(axis=1) > B           # True if the path never touched B
    S_T = paths[:, -1]
    return alive * call_payoff(S_T, K)        # dead paths become 0

def basket_call_payoff(S1, S2, K, w1=0.5, w2=0.5):
    basket = w1 * S1 + w2 * S2          # the basket's value (no max here)
    return call_payoff(basket, K)       # max(basket - K, 0), done inside call_payoff

def geometric_asian_call_payoff(paths, K):
    """Call on the geometric average of each path: max((S1*...*Sm)^(1/m) - K, 0)."""
    G = np.exp(np.log(paths).mean(axis=1))    
    return call_payoff(G, K)