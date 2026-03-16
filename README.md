# Mathematical Optimization Package

A Python package for optimizing industrial boiler systems with thermal energy storage using convex optimization (CVXPY).

## Overview

This package solves profit maximization problems for industrial boiler systems that generate steam by consuming electricity. 
The optimizer determines the optimal power schedule and storage operation to maximize profit based on time-varying electricity prices while respecting physical and operational constraints.

## Mathematical Formulation

### Decision Variables

- $P_t$ : Power consumption at hour $t$ (MW)

### Objective Function

Maximize total profit over 24 hours:

$$
\max \sum_{t=0}^{23} \Big(\pi^{\text{steam}}\cdot \eta - \pi^{\text{elec}}_t\Big)\, P_t
$$

Where:
- $\pi^{\text{steam}}$ = steam price (€/MWh)
- $\pi^{\text{elec}}_t$ = electricity price at hour $t$ (€/MWh)
- $\eta$ = boiler efficiency (dimensionless)

### Constraints

**Power limits:**
$$
P_{\min} \le P_t \le P_{\max}, \quad \forall t
$$

**Ramping constraints:**
$$
|P_t - P_{t-1}| \le R_{\max}, \quad \forall t = 1,...,23
$$

**Storage capacity limits:**
$$
S_{\min} \le S_t \le S_{\max}, \quad \forall t
$$

**Non-negativity of charge/discharge:**
$$
c_t \ge 0, \quad d_t \ge 0, \quad \forall t
$$

**Storage dynamics:**
$$
S_0 = S_{\text{initial}} + c_0 - d_0
$$
$$
S_t = S_{t-1} + c_t - d_t, \quad \forall t = 1,...,23
$$

**Energy balance (heat supply ≥ heat demand):**
$$
\eta P_t + d_t \ge D_t + c_t, \quad \forall t
$$

Where $D_t$ is the heat demand at hour $t$ (MW).

## Installation

### Install uv

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Install dependencies

```bash
uv sync
```
