import cvxpy as cp


def power_limits(power, p_min, p_max):
    return [power >= p_min, power <= p_max]


def ramping_limits(power, ramp_max, hours):
    pass
