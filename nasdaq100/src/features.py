"""Cechy dostępne po zamknięciu sesji i oddzielne kolumny przyszłych wyników."""

import numpy as np
import pandas as pd

from .analysis import calculate_returns
from .data import validate_data


FEATURE_COLUMNS = [f"log_return_lag_{lag}" for lag in range(5)] + [
    "volatility_20", "rsi_14", "roc_10", "macd_relative", "macd_hist_relative"
]


def seeded_ema(series, period):
    """Pierwsza EMA to średnia z pierwszych period dostępnych wartości."""
    if period < 1:
        raise ValueError("Okres EMA musi być dodatni.")
    values = series.to_numpy(dtype=float)
    output = np.full(len(values), np.nan)
    available = np.flatnonzero(~np.isnan(values))
    if not len(available):
        return pd.Series(output, index=series.index)
    start = available[0]
    if not np.isfinite(values[start:]).all():
        raise ValueError("EMA dopuszcza wyłącznie początkowe braki wartości.")
    first = start + period - 1
    if first >= len(values):
        return pd.Series(output, index=series.index)
    output[first] = values[start:first + 1].mean()
    alpha = 2 / (period + 1)
    for i in range(first + 1, len(values)):
        output[i] = alpha * values[i] + (1 - alpha) * output[i - 1]
    return pd.Series(output, index=series.index)


def calculate_rsi(prices, period=14):
    """Wygładzanie Wildera; start od średnich z pierwszych period zmian."""
    if period < 1 or prices.isna().any() or not np.isfinite(prices).all():
        raise ValueError("RSI wymaga dodatniego okresu i pełnego szeregu cen.")
    changes = prices.diff()
    gains = changes.clip(lower=0).to_numpy(dtype=float)
    losses = (-changes).clip(lower=0).to_numpy(dtype=float)
    result = np.full(len(prices), np.nan)
    if len(prices) <= period:
        return pd.Series(result, index=prices.index)
    average_gain = gains[1:period + 1].mean()
    average_loss = losses[1:period + 1].mean()
    for i in range(period, len(prices)):
        if i > period:
            average_gain = ((period - 1) * average_gain + gains[i]) / period
            average_loss = ((period - 1) * average_loss + losses[i]) / period
        total = average_gain + average_loss
        result[i] = 100 * average_gain / total if total > 0 else 50.0
    return pd.Series(result, index=prices.index)


def build_dataset(data):
    validate_data(data)
    df = calculate_returns(data)
    for lag in range(5):
        df[f"log_return_lag_{lag}"] = df.Log_Return.shift(lag)
    df["volatility_20"] = df.Log_Return.rolling(20, min_periods=20).std(ddof=1)
    df["rsi_14"] = calculate_rsi(df.Close)
    df["momentum_10"] = df.Close - df.Close.shift(10)
    df["roc_10"] = 100 * (df.Close / df.Close.shift(10) - 1)
    df["macd"] = seeded_ema(df.Close, 12) - seeded_ema(df.Close, 26)
    df["macd_signal"] = seeded_ema(df.macd, 9)
    df["macd_hist"] = df.macd - df.macd_signal
    # Względne wersje ograniczają zależność skali wskaźnika od poziomu indeksu.
    df["macd_relative"] = df.macd / df.Close
    df["macd_hist_relative"] = df.macd_hist / df.Close

    dates = pd.Series(df.index, index=df.index)
    df["label_date"] = dates.shift(-1)
    df["target_return"] = df.Close.shift(-1) / df.Close - 1
    df["target"] = (df.target_return > 0).astype("Int64").where(df.target_return.notna())
    df["execution_date"] = dates.shift(-1)
    df["exit_date"] = dates.shift(-2)
    df["execution_return"] = df.Open.shift(-2) / df.Open.shift(-1) - 1
    # Usuwamy tylko początkowy okres budowy cech. Przyszłe etykiety pozostają puste.
    df = df.dropna(subset=FEATURE_COLUMNS).copy()
    if not np.isfinite(df[FEATURE_COLUMNS].to_numpy()).all():
        raise ValueError("Cechy zawierają nieskończone wartości.")
    return df
