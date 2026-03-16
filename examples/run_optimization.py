import numpy as np
from simple_package import optimize_boiler, calculate_profit


def main():
    p_min = 10
    p_max = 100
    efficiency = 0.9
    steam_price = 50
    ramp_max = 30
    
    electricity_prices = [
        40, 38, 36, 35, 34, 36, 42, 50,
        55, 52, 48, 45, 43, 42, 44, 48,
        52, 58, 60, 55, 50, 45, 42, 40
    ]
    
    print("=" * 60)
    print("Basic Boiler Optimization")
    print("=" * 60)
    
    result = optimize_boiler(
        p_min=p_min,
        p_max=p_max,
        efficiency=efficiency,
        steam_price=steam_price,
        electricity_prices=electricity_prices
    )
    
    print(f"Optimal Profit: €{result['profit']:.2f}")
    print(f"Power Schedule: {np.round(result['power'], 2)}")
    print()


if __name__ == "__main__":
    main()
