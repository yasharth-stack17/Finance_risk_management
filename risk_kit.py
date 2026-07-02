"""
Quantitative finance risk analytics toolkit.

Provides return metrics, risk measures, portfolio optimization,
and CPPI strategy simulation for educational and research use.
"""

import numpy as np
import pandas as pd
from math import sqrt
from scipy.optimize import minimize


def skew(ser):
    mean = np.mean(ser)
    sdev = np.std(ser)
    sumdev = 0
    for i in range(len(ser)):
        diff = ser[i] - mean
        sumdev = sumdev + (diff ** 3)
    num = sumdev / (sdev ** 3)
    return num / (len(ser) - 1)


def kurt(ser):
    mean = np.mean(ser)
    sdev = np.std(ser)
    sumdev = 0
    for i in range(len(ser)):
        diff = ser[i] - mean
        sumdev = sumdev + (diff ** 4)
    num = sumdev / (sdev ** 4)
    return num / (len(ser) - 1)


def ret(ser):
    n = len(ser)
    ret_arr = np.zeros((1, n))
    for i in range(n):
        if i == 0:
            ret_arr[0][0] = 0
        else:
            ret_arr[0][i] = (ser[i] - ser[i - 1]) / ser[i - 1]
    return ret_arr


def ann_ret(ser, N):
    n = len(ser)
    cumulative = 1
    for i in range(n):
        cumulative *= (1 + ser[i])
    return (pow(cumulative, 1 / N) - 1) * 100


def ann_vol(ser):
    return np.std(ser) * sqrt(12)


def Sharpe_Ratio(ser, riskfree_rate=0.03):
    mean = np.mean(ser)
    sd = np.std(ser)
    return ((mean / 100) - riskfree_rate) / (sd * sqrt(12))


def Jarque_bera(ser):
    k = kurt(ser)
    s = skew(ser)
    n = float(len(ser))
    jb_stat = (n / 6) * ((s ** 2) + (1 / 4) * (k - 3.0) ** 2)
    return jb_stat <= 5.99


def drawdown(ini_inv, ser):
    wealth_index = ini_inv * (1 + ser).cumprod()
    prev_peaks = wealth_index.cummax()
    dd = (wealth_index - prev_peaks) / prev_peaks
    wealth_index.plot()
    prev_peaks.plot()
    dd.plot()
    return pd.DataFrame({
        "Wealth": wealth_index,
        "Previous Peaks": prev_peaks,
        "Drawdown": dd,
    })


def semi_dev(ser):
    mean = np.mean(ser)
    total = 0
    for i in range(len(ser)):
        if ser[i] < mean:
            diff = mean - ser[i]
            total += diff ** 2
    return sqrt(total / len(ser))


def hist_var(ser, t_period, alpha):
    ser = np.sort(np.array(ser))
    index = int((t_period * (alpha / 100)) - 1)
    return ser[index]


def hist_cvar(ser, t_period, alpha):
    ser = np.sort(np.array(ser))
    index = int((t_period * (alpha / 100)) - 1)
    return np.mean(ser[:index])


def gauss_var(ser, alpha=5):
    mean = np.mean(ser)
    sdev = np.std(ser)
    z = -1.65
    return -(mean + (z * sdev))


def gauss_cvar(ser, alpha=5):
    ser = np.array(ser)
    var = gauss_var(ser, alpha=alpha)
    tail = ser[ser < var]
    return np.mean(tail) if len(tail) else var


def cf_var(ser, alpha=5):
    s = skew(ser)
    k = kurt(ser)
    z = -1.65
    term1 = (1 / 6) * ((z ** 2) - 1) * s
    term2 = (1 / 24) * ((z ** 3) - (3 * z)) * (k - 3)
    term3 = (1 / 36) * (2 * (z ** 3) - (5 * z)) * (s ** 2)
    mean = np.mean(ser)
    sdev = np.std(ser)
    z_adj = z + term1 + term2 - term3
    return -(mean + z_adj * sdev) / (1 - 0.05)


def portfolio_vol(weights, cov_matrix):
    return np.sqrt(np.dot(weights.T, np.dot(cov_matrix, weights)))


def portfolio_return(weights, er):
    if isinstance(er, pd.DataFrame):
        return np.dot(er, weights)
    return np.dot(weights, er)


def minimize_vol(target_return, er, cov):
    n = er.shape[0]
    init_guess = np.repeat(1 / n, n)
    bounds = ((0.0, 1.0),) * n
    weights_sum_to_1 = {
        "type": "eq",
        "fun": lambda weights: np.sum(weights) - 1,
    }
    return_is_target = {
        "type": "eq",
        "args": (er,),
        "fun": lambda weights, expected_returns: target_return - np.dot(weights, expected_returns),
    }
    result = minimize(
        portfolio_vol,
        init_guess,
        args=(cov,),
        method="SLSQP",
        options={"disp": False},
        constraints=(weights_sum_to_1, return_is_target),
        bounds=bounds,
    )
    return result.x


def optimal_weights(n_points, er, cov):
    target_rs = np.linspace(er.min(), er.max(), n_points)
    return [minimize_vol(target_return, er, cov) for target_return in target_rs]


def plot_ef(n_points, er, cov):
    weights = optimal_weights(n_points, er, cov)
    rets = [np.dot(w, er) for w in weights]
    vols = [portfolio_vol(w, cov) for w in weights]
    ef = pd.DataFrame({"Returns": rets, "Volatility": vols})
    return ef.plot.line(x="Volatility", y="Returns", style=".-")


def msr(riskfree_rate, er, cov):
    n = er.shape[0]
    init_guess = np.repeat(1 / n, n)
    bounds = ((0.0, 1.0),) * n
    weights_sum_to_1 = {
        "type": "eq",
        "fun": lambda weights: np.sum(weights) - 1,
    }

    def neg_sharpe(weights, rf, expected_returns, covariance):
        r = np.dot(weights, expected_returns)
        vol = portfolio_vol(weights, covariance)
        return -(r - rf) / vol

    result = minimize(
        neg_sharpe,
        init_guess,
        args=(riskfree_rate, er, cov),
        method="SLSQP",
        options={"disp": False},
        constraints=(weights_sum_to_1,),
        bounds=bounds,
    )
    return result.x


def cppi(risky_returns, m=3, start_value=1000, floor=0.8, drawdown=None, riskfree_rate=0.0):
    """
    Constant Proportion Portfolio Insurance (CPPI) simulation.

    Parameters
    ----------
    risky_returns : pd.Series or pd.DataFrame
        Period returns for the risky asset(s). DataFrame columns are equal-weighted.
    m : float
        CPPI multiplier.
    start_value : float
        Initial portfolio value.
    floor : float
        Static floor as a fraction of starting value when drawdown is None.
    drawdown : float, optional
        If set, floor is updated as peak wealth * (1 - drawdown).
    riskfree_rate : float
        Per-period return for the safe asset.
    """
    if isinstance(risky_returns, pd.DataFrame):
        risky_r = risky_returns.mean(axis=1)
    else:
        risky_r = risky_returns

    account = start_value
    peak = start_value
    floor_value = start_value * floor
    risky_only = start_value

    records = {
        "Wealth": [],
        "Risky Wealth": [],
        "Floor History": [],
        "Risk Budget": [],
        "Risky Weight": [],
        "Peak Value": [],
    }

    for r_risky in risky_r:
        if drawdown is not None:
            peak = max(peak, account)
            floor_value = peak * (1 - drawdown)

        cushion = max(0.0, (account - floor_value) / account) if account > 0 else 0.0
        w_risky = min(1.0, max(0.0, m * cushion))
        w_safe = 1.0 - w_risky

        account *= w_risky * (1 + r_risky) + w_safe * (1 + riskfree_rate)
        risky_only *= 1 + r_risky

        records["Wealth"].append(account)
        records["Risky Wealth"].append(risky_only)
        records["Floor History"].append(floor_value)
        records["Risk Budget"].append(cushion)
        records["Risky Weight"].append(w_risky)
        records["Peak Value"].append(peak)

    return pd.DataFrame(records, index=risky_r.index)
