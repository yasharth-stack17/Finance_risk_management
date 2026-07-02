# Data Files

This toolkit expects CSV datasets in this folder. They are not bundled with the repo because of size and licensing.

## Required files

| File | Used in | Source |
|------|---------|--------|
| `sample_prices.csv` | Notebooks 01–03 | Any two-column price series (e.g. BLUE, ORANGE) |
| `edhec-hedgefundindices.csv` | Notebook 04 | [EDHEC Risk Institute](https://risk.edhec.edu/) hedge fund index data |
| `ind30_m_vw_rets.csv` | Notebook 06 | Kenneth French 30 industry portfolios (monthly returns) |
| `stocks/*.csv` | Notebook 05 | NSE/BSE historical OHLCV for Indian equities |

## Stock CSVs (notebook 05)

Place these under `data/stocks/`:

- `ACC_NS.csv`, `ASIANPAINT_NS.csv`, `ASHOKLEY_NS.csv`, `ATUL_NS.csv`
- `AUROPHARMA_NS.csv`, `BANKBARODA_NS.csv`, `BRITANNIA_NS.csv`, `DRREDDY_NS.csv`
- `ITC_NS.csv`, `TCS_NS.csv`

Each file should include at least `Date` and `Close` columns.
