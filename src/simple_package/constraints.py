import cvxpy as cp


def power_limits(power, p_min, p_max):
    return [power >= p_min, power <= p_max]


def ramping_limits(power, ramp_max, hours):
    # SOLUTION:
    # constraints = []
    # for t in range(1, hours):
    #     constraints.append(cp.abs(power[t] - power[t-1]) <= ramp_max)
    # return constraints
    pass
