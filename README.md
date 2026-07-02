# Finance Risk Toolkit

A Python toolkit for **quantitative portfolio management and risk analysis** — built for learning, research, and CV showcase.

Covers return metrics, risk measures, distribution analysis, portfolio optimization, and CPPI (Constant Proportion Portfolio Insurance) strategy simulation.

> **Note:** This is an educational toolkit with demo notebooks. Sample datasets are not included — see [`data/README.md`](data/README.md) for setup.

---

## Features

| Module | Capabilities |
|--------|-------------|
| **Return metrics** | Period returns, annualized return, annualized volatility |
| **Risk-adjusted performance** | Sharpe ratio |
| **Distribution analysis** | Skewness, kurtosis, Jarque-Bera normality test |
| **Downside risk** | Semi-deviation, drawdown analysis |
| **Value at Risk** | Historical, Gaussian, and Cornish-Fisher VaR / CVaR |
| **Portfolio optimization** | Efficient frontier, minimum-volatility weights, max Sharpe ratio (MSR) |
| **Dynamic strategies** | CPPI with static or drawdown-adjusted floors |

---

## Project Structure

```
finance-risk-toolkit/
├── risk_kit.py              # Core library
├── requirements.txt
├── notebooks/
│   ├── 00_risk_kit_overview.ipynb
│   ├── 01_annual_rate_of_return.ipynb
│   ├── 02_monthly_returns.ipynb
│   ├── 03_sharpe_ratio.ipynb
│   ├── 04_distribution_analysis.ipynb
│   ├── 05_portfolio_optimization.ipynb
│   └── 06_cppi_strategy.ipynb
└── data/
    ├── README.md            # Dataset setup instructions
    └── stocks/              # Place equity CSVs here
```

---

## Quick Start

```bash
# Clone and install dependencies
pip install -r requirements.txt

# Add datasets (see data/README.md), then open a notebook
jupyter notebook notebooks/
```

```python
import risk_kit as rk
import pandas as pd

returns = pd.Series([0.01, -0.02, 0.015, 0.005, -0.01])
print(rk.ann_vol(returns))
print(rk.Sharpe_Ratio(returns))
```

---

## Notebooks

| # | Notebook | Description |
|---|----------|-------------|
| 00 | Risk Toolkit Overview | Walkthrough of all library functions |
| 01 | Annual Rate of Return | Holding-period return from prices |
| 02 | Monthly Returns | Price series → period returns |
| 03 | Sharpe Ratio | Risk-adjusted performance comparison |
| 04 | Distribution Analysis | Moments & normality on hedge fund indices |
| 05 | Portfolio Optimization | Efficient frontier + max Sharpe on Indian equities |
| 06 | CPPI Strategy | Portfolio insurance with floor protection |

---

## Tech Stack

- **Python 3**
- **NumPy / Pandas** — data handling
- **SciPy** — constrained optimization (SLSQP)
- **Matplotlib** — visualization
- **Jupyter** — interactive analysis

---

## Example Use Case

Given 10 Indian stocks, the portfolio optimization notebook:

1. Loads historical closing prices
2. Computes monthly returns and covariance matrix
3. Finds the **maximum Sharpe ratio** weight allocation
4. Plots the **efficient frontier**
5. Reports portfolio return, volatility, and Sharpe ratio

---

## License

MIT — free to use, modify, and showcase in portfolios.
