import numpy as np


class Boiler:
    def __init__(self, p_min, p_max, efficiency, ramp_max=None):
        self.p_min = p_min
        self.p_max = p_max
        self.efficiency = efficiency
        self.ramp_max = ramp_max


class Market:
    def __init__(self, steam_price, electricity_prices):
        self.steam_price = steam_price
        self.electricity_prices = np.array(electricity_prices)
        self.hours = len(electricity_prices)
