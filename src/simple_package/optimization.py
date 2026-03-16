import cvxpy as cp
import numpy as np
from .constraints import power_limits, ramping_limits


class BoilerOptimizer:
    def __init__(self, boiler, market, heat_demand=None, tes=None):
        self.boiler = boiler
        self.market = market
        self.heat_demand = heat_demand if heat_demand is not None else np.zeros(market.hours)
        self.tes = tes
        self.hours = market.hours
        
        self.power = None
        self.storage = None
        self.charge = None
        self.discharge = None
        self.objective_value = None
    
    def build_model(self):
        self.power = cp.Variable(self.hours)
        constraints = power_limits(self.power, self.boiler.p_min, self.boiler.p_max)
        
        if self.boiler.ramp_max is not None:
            constraints.extend(ramping_limits(self.power, self.boiler.ramp_max, self.hours))
        
        # Q4 TES INTEGRATION - SOLUTION:
        # if self.tes is not None:
        #     from .constraints import storage_limits, storage_dynamics, energy_balance
        #     self.storage = cp.Variable(self.hours)
        #     self.charge = cp.Variable(self.hours)
        #     self.discharge = cp.Variable(self.hours)
        #     constraints.extend(storage_limits(self.storage, self.charge, self.discharge, 
        #                                      self.tes.s_min, self.tes.s_max))
        #     constraints.extend(storage_dynamics(self.storage, self.charge, self.discharge,
        #                                        self.tes.s_initial, self.hours))
        #     constraints.extend(energy_balance(self.power, self.discharge, self.charge,
        #                                      self.heat_demand, self.boiler.efficiency, self.hours))
        
        objective = self.set_objective()
        
        return cp.Problem(cp.Maximize(objective), constraints)
    
    def solve(self):
        problem = self.build_model()
        problem.solve()
        
        if problem.status not in ["optimal", "optimal_inaccurate"]:
            raise ValueError(f"Optimization failed with status: {problem.status}")
        
        self.objective_value = problem.value
        
        return {
            'power': self.power.value,
            'profit': self.objective_value,
            'storage': self.storage.value if self.storage is not None else None,
            'charge': self.charge.value if self.charge is not None else None,
            'discharge': self.discharge.value if self.discharge is not None else None,
        }
    
    def set_objective(self):
        # SOLUTION:
        # revenue_coefficients = self.market.steam_price * self.boiler.efficiency - self.market.electricity_prices
        # return cp.sum(cp.multiply(revenue_coefficients, self.power))
        pass
