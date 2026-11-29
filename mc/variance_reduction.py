import numpy as np

from mc.estimators import mc_estimate

def control_variate(Y, X, x_true_mean):
    """Control variate estimator 

    Args:
        Y: samples of what you want to estimate (e.g. discounted payoffs).
        X: samples of the control, from the SAME paths (e.g. S_T).
        x_true_mean: the exact known mean of X (e.g. S0 * exp(r T)).

    Returns:
        (result, b): mc_estimate of the adjusted samples, and the coefficient used.
    """
    b = np.cov(Y, X)[0, 1] / np.var(X, ddof=1)     
    adjusted = Y - b * (X - x_true_mean)     
    return mc_estimate(adjusted), b

def antithetic(payoff_from_Z, n_pairs, rng):
    """Antithetic variates

    Args:
        payoff_from_Z: a function that takes an array of normals Z and returns discounted payoffs.
        n_pairs: number of (Z, -Z) pairs.
        rng: a numpy Generator.

    Returns:
        mc_estimate of the n_pairs pair averages.
    """
    Z = rng.standard_normal(n_pairs)
    pay_plus = payoff_from_Z(Z)                   
    pay_minus = payoff_from_Z(-Z)                        
    pairs = (pay_plus + pay_minus) / 2                            
    return mc_estimate(pairs)

from scipy.stats import norm


def stratified(payoff_from_Z, n_strata, n_batches, rng):
    """Stratified sampling of one standard normal 

    Each batch uses one draw per stratum of [0, 1); batches are independent.

    Returns:
        mc_estimate of the n_batches batch averages.
    """
    i = np.arange(n_strata)                          # 0, 1, ..., K-1
    V = rng.random((n_batches, n_strata))            # random position inside each stratum
    U = (i + V) / n_strata                           # (i + V) / n_strata, one row per batch
    Z = norm.ppf(U)                                  # turn uniforms into normals: norm.ppf
    batch_means = payoff_from_Z(Z).mean(axis=1)      # average within each batch (each row)
    return mc_estimate(batch_means)

def importance_sampling(payoff_from_Z, mu, n, rng):
    """Importance sampling by shifting the mean of Z

    Draw Z from N(mu, 1) instead of N(0, 1), and reweight each payoff by exp(-mu Z + mu^2 / 2).
    """
    Z = rng.standard_normal(n) + mu                    
    weights = np.exp(-mu * Z + 0.5 * mu**2)            
    return mc_estimate(payoff_from_Z(Z) * weights)