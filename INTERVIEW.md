# Interview Questions

## Setup

Clone this repository and navigate to the project directory.

## Question 1: Install the Package

**Task:** Install the project dependencies and verify the setup works.

---

## Question 2: Implement Objective Function

**Task:** Implement the `set_objective()` method in `BoilerOptimizer` class.

---

## Question 3: Implement Ramping Constraints

**Task:** Implement the `ramping_limits()` function in `src/simple_package/constraints.py`

---

## Question 4: Design Thermal Energy Storage Extension

**Task:** Design and explain how to add Thermal Energy Storage (TES) to the optimization model. The boiler can be coupled with a thermal energy storage (TES) system to provide operational flexibility, allowing the system to store heat when electricity is cheap and release it when electricity is expensive.


**Business Context:**
A TES system can store heat energy, providing flexibility to:
- Charge (store heat) when electricity is cheap
- Discharge (release heat) when electricity is expensive
- Meet heat demand without running the boiler continuously

**Mathematical Description:**

**New Decision Variables:**
- $S_t$ : Heat stored at hour $t$ (MWh)
- $c_t$ : Charging rate (MW)
- $d_t$ : Discharging rate (MW)

**New Constraints:**

Storage capacity limits:
$$
S_{\min} \le S_t \le S_{\max}
$$

Non-negativity:
$$
c_t \ge 0, \quad d_t \ge 0
$$

Storage dynamics:
$$
S_0 = S_{\text{initial}} + c_0 - d_0
$$
$$
S_t = S_{t-1} + c_t - d_t, \quad t = 1,...,23
$$

Energy balance (boiler output + discharge must meet demand + charging):
$$
\eta P_t + d_t \ge D_t + c_t
$$