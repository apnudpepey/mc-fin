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