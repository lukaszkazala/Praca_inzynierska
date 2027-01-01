"""Odczyt danych NASDAQ-100 i jawna kontrola ich jakości."""

import csv
from pathlib import Path

import numpy as np
import pandas as pd


PRICE_COLUMNS = ["Open", "High", "Low", "Close"]


def normalize_data(data):
    """Ujednolica kolumny, daty i liczby; nie uzupełnia ani nie usuwa sesji."""
    if data is None or data.empty:
        raise ValueError("Nie otrzymano żadnych obserwacji.")
    df = data.copy()
    if isinstance(df.columns, pd.MultiIndex):
        if df.columns.nlevels != 2:
            raise ValueError("Oczekiwano dwóch poziomów nagłówka: Price i Ticker.")
        tickers = set(df.columns.get_level_values(1))
        if tickers != {"^NDX"}:
            raise ValueError(f"Oczekiwano wyłącznie ^NDX, otrzymano: {tickers}.")
        df.columns = df.columns.get_level_values(0)
    df.columns = pd.Index([str(c).strip() for c in df.columns])
    if df.columns.duplicated().any():
        raise ValueError("Nazwy kolumn nie mogą się powtarzać.")
    missing = set(PRICE_COLUMNS) - set(df.columns)
    if missing:
        raise ValueError(f"Brak wymaganych kolumn: {sorted(missing)}.")
    try:
        df.index = pd.DatetimeIndex(pd.to_datetime(df.index, errors="raise"))
        for column in df.columns:
            df[column] = pd.to_numeric(df[column], errors="raise")
    except (TypeError, ValueError) as exc:
        raise ValueError("Nieprawidłowe daty lub wartości liczbowe w danych.") from exc
    df.index.name = "Date"
    df.columns.name = None
    return df


def check_data(data):
    """Raport kontroli. Funkcja oczekuje już znormalizowanej tabeli."""
    if not isinstance(data.index, pd.DatetimeIndex):
        raise ValueError("Indeks musi mieć typ DatetimeIndex.")
    if not set(PRICE_COLUMNS).issubset(data.columns):
        raise ValueError("Do kontroli wymagane są kolumny Open, High, Low i Close.")
    values = data.to_numpy(dtype=float)
    invalid_ohlc = (
        (data.Low > data.High)
        | (data.Open < data.Low)
        | (data.Open > data.High)
        | (data.Close < data.Low)
        | (data.Close > data.High)
    )
    price_columns = PRICE_COLUMNS + (["Adj Close"] if "Adj Close" in data else [])
    return {
        "rows": len(data),
        "columns": len(data.columns),
        "missing_values": int(data.isna().sum().sum()),
        "infinite_values": int(np.isinf(values).sum()),
        "missing_dates": int(data.index.isna().sum()),
        "duplicated_dates": int(data.index.duplicated().sum()),
        "dates_sorted": bool(data.index.is_monotonic_increasing),
        "nonpositive_prices": int((data[price_columns] <= 0).sum().sum()),
        "invalid_ohlc_rows": int(invalid_ohlc.sum()),
        "negative_volume_rows": int((data.Volume < 0).sum()) if "Volume" in data else 0,
        "zero_volume_rows": int((data.Volume == 0).sum()) if "Volume" in data else None,
        "start_date": data.index.min().isoformat() if len(data) else None,
        "end_date": data.index.max().isoformat() if len(data) else None,
    }


def validate_data(data):
    report = check_data(data)
    checks = ["missing_values", "infinite_values", "missing_dates", "duplicated_dates",
              "nonpositive_prices", "invalid_ohlc_rows", "negative_volume_rows"]
    problems = [name for name in checks if report[name] != 0]
    if not report["rows"]:
        problems.append("empty_data")
    if not report["dates_sorted"]:
        problems.append("unsorted_dates")
    if problems:
        raise ValueError(f"Dane nie przeszły kontroli: {', '.join(problems)}.")
    return report


def load_data(path):
    """Obsługuje obecny CSV Yahoo z MultiIndex oraz zwykły CSV z kolumną dat."""
    path = Path(path)
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream)
        next(reader, [])
        second_row = next(reader, [])
    header = [0, 1] if second_row and second_row[0] == "Ticker" else 0
    data = pd.read_csv(path, header=header, index_col=0)
    data = normalize_data(data)
    validate_data(data)
    return data


def save_data(data, path):
    """Zapisuje wyłącznie sprawdzony zbiór, z jednym wierszem nagłówka."""
    validate_data(data)
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    data.to_csv(path, index_label="Date")


def _download_ndx(**kwargs):
    # Import jest lokalny: praca na zapisanym CSV nie wymaga połączenia z Yahoo.
    import yfinance as yf

    data = yf.download("^NDX", auto_adjust=False, multi_level_index=False,
                       progress=False, **kwargs)
    data = normalize_data(data)
    validate_data(data)
    return data


def download_ndx_daily(start="2000-01-01", end=None):
    """Parametr end jest datą wyłączoną z pobierania."""
    return _download_ndx(start=start, end=end, interval="1d")


def download_ndx_hourly(period="2y"):
    return _download_ndx(period=period, interval="1h")


def download_ndx_5minutes(period="60d"):
    return _download_ndx(period=period, interval="5m")
