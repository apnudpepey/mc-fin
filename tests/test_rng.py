import numpy as np

from mc.rng import lcg

def test_lcg_matches_hand_calculation():
    # a=6, m=11, seed 1 -> 6, 3, 7, 9 (worked out by hand)
    u = lcg(1, 6, 11, 4)
    assert np.allclose(u * 11, [6, 3, 7, 9])

def test_minimal_standard_check_value():
    m = 2**31 - 1
    u = lcg(1, 16807, m, 10_000)
    x_last = round(u[-1] * m)          # turn the last uniform back into x
    assert x_last == 1043618065        # the published check value

def test_lcg_outputs_are_in_unit_interval():
    u = lcg(12345, 16807, 2**31 - 1, 1000)
    assert np.all((u >= 0) & (u < 1))