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

def sample_exponential(rate, n, rng):
    """Exponential samples by inverse transform 

    Args:
        rate: lambda, arrivals per year (average wait = 1 / rate).
        n: number of samples.
        rng: a numpy Generator.

    Returns:
        Array of n waiting times.
    """
    U = rng.random(n)             # spin the wheel n times
    return -np.log(1 - U) / rate  # read the labels: -ln(1 - U) / rate

def triangle_accept_reject(n, rng):
    """Sample from the density f(x) = 2x on [0, 1] by acceptance-rejection 

    Throw darts at the box [0, 1] x [0, 2]; keep x if the dart is under the line y = 2x.

    Returns:
        samples: array of n accepted x values.
        throws: total number of darts thrown (to measure the waste).
    """
    samples = []
    throws = 0
    while len(samples) < n:            # keep going until we've kept n values
        x = rng.random()               # where the dart lands left to right, in [0, 1)
        y = 2 * rng.random()           # how high it lands, in [0, 2)   hint: 2 * rng.random()
        throws += 1
        if y < 2 * x:                  # under the line y = 2x?
            samples.append(x)          # keep it
    return np.array(samples), throws

def box_muller(n, rng):
    """Standard normals by the Box-Muller method 

    Uses n/2 pairs of uniforms to make n normals (n should be even).

    Returns:
        Array of n standard normal samples.
    """
    m = n // 2                        # number of pairs 
    U1 = rng.random(m)
    U2 = rng.random(m)
    R = -2 * np.log(U1)               # squared distance: -2 ln(U1)
    V = 2 * np.pi * U2                # angle: 2 pi U2   (hint: np.pi)
    Z1 = np.sqrt(R) * np.cos(V)       # sqrt(R) * cos(V)
    Z2 = np.sqrt(R) * np.sin(V)       # sqrt(R) * sin(V)
    return np.concatenate([Z1, Z2])   # stick the two halves together

def correlated_normals(rho, n, rng):
    """Two standard normals with correlation rho

    Returns:
        X1, X2: arrays of n samples each, with corr(X1, X2) close to rho.
    """
    Z1 = rng.standard_normal(n)
    Z2 = rng.standard_normal(n)
    X1 = Z1
    X2 = rho * Z1 + np.sqrt(1 - rho**2) * Z2
    return X1, X2