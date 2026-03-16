import numpy as np
from .asset import Boiler, TES, Market
from .optimization import BoilerOptimizer


def optimize_boiler(
    p_min,
    p_max,
    efficiency,
    steam_price,
    electricity_prices,
    ramp_max=None,
    s_min=None,
    s_max=None,
    s_initial=None,
    heat_demand=None
):
    boiler = Boiler(p_min, p_max, efficiency, ramp_max)
    market = Market(steam_price, electricity_prices)
    
    tes = None
    if s_min is not None and s_max is not None:
        tes = TES(s_min, s_max, s_initial)
    
    if heat_demand is None:
        heat_demand = np.zeros(len(electricity_prices))
    
    optimizer = BoilerOptimizer(boiler, market, heat_demand, tes)
    
    return optimizer.solve()