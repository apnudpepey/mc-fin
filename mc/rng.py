import numpy as np

def lcg(seed, a, m, n):
    """Linear congruential generator

    Args:
        seed: starting integer x_0 (between 1 and m-1).
        a: multiplier.
        m: modulus.
        n: how many uniforms to generate.

    Returns:
        Array of n uniforms u_1, ..., u_n in [0, 1).
    """
    x = seed
    out = np.empty(n)              # empty array of length n, to fill in
    for i in range(n):
        x = (a*x) % m              # next x
        out[i] = x / m             # turn x into a uniform
    return out