"""Statystyki zgodne z definicjami użytymi w części teoretycznej."""

import numpy as np
import pandas as pd
from statsmodels.tsa.stattools import acf, adfuller


def calculate_returns(data, price_column="Close"):
    df = data.copy()
    prices = pd.to_numeric(df[price_column], errors="raise")
    if (prices.dropna() <= 0).any() or np.isinf(prices).any():
        raise ValueError("Do obliczenia zwrotów potrzebne są dodatnie, skończone ceny.")
    # Braki nie są automatycznie uzupełniane poprzednią ceną.
    df["Return"] = prices.pct_change(fill_method=None)
    df["Log_Return"] = np.log(prices / prices.shift(1))
    return df


def descriptive_statistics(series):
    values = pd.to_numeric(series, errors="raise").dropna().to_numpy(dtype=float)
    if len(values) < 2 or not np.isfinite(values).all():
        raise ValueError("Statystyki wymagają co najmniej dwóch skończonych obserwacji.")
    centered = values - values.mean()
    m2 = np.mean(centered ** 2)
    return pd.Series({
        "count": len(values), "mean": values.mean(), "median": np.median(values),
        "variance": values.var(ddof=1), "std": values.std(ddof=1),
        "min": values.min(), "max": values.max(),
        # Momenty empiryczne mają mianownik n; wariancja powyżej ma n-1.
        "skewness": np.mean(centered ** 3) / m2 ** 1.5 if m2 > 0 else np.nan,
        "excess_kurtosis": np.mean(centered ** 4) / m2 ** 2 - 3 if m2 > 0 else np.nan,
    })


def adf_test(series, maxlag=None):
    values = pd.to_numeric(series, errors="raise").dropna()
    if not np.isfinite(values).all() or values.nunique() < 2:
        raise ValueError("ADF wymaga skończonego, niestałego szeregu.")
    result = adfuller(values, maxlag=maxlag, regression="c", autolag="AIC")
    output = {"ADF Statistic": result[0], "p-value": result[1],
              "lags": result[2], "observations": result[3]}
    output.update({f"critical_value_{key}": value for key, value in result[4].items()})
    return pd.Series(output)


def calculate_acf(series, nlags=20):
    values = pd.to_numeric(series, errors="raise").dropna()
    if nlags < 0 or len(values) <= nlags or not np.isfinite(values).all():
        raise ValueError("Liczba obserwacji musi przewyższać nlags, a wartości muszą być skończone.")
    if values.nunique() < 2:
        raise ValueError("Autokorelacja nie jest określona dla szeregu stałego.")
    correlations = acf(values, nlags=nlags, fft=True, adjusted=False)
    return pd.DataFrame({"lag": np.arange(len(correlations)), "acf": correlations})
