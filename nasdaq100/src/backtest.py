"""Hipotetyczna ekspozycja na ^NDX od otwarcia t+1 do otwarcia t+2."""

import numpy as np
import pandas as pd


def backtest(predictions, cost=0.0005, initial_capital=10000, threshold=0.5, position=None):
    """Koszt każdej zmiany pozycji jako część kapitału na początku okresu.

    Zgodnie z uproszczeniem w prezentacji: u = a*R - c*abs(a-a_previous).
    Przy końcowym zamknięciu pobieramy dodatkowo c od końcowego kapitału.
    """
    if not 0 <= cost < 1 or initial_capital <= 0 or not 0 <= threshold <= 1:
        raise ValueError("Nieprawidłowy koszt, kapitał albo próg.")
    if not predictions.index.is_unique or not predictions.index.is_monotonic_increasing:
        raise ValueError("Daty sygnałów muszą być unikalne i rosnące.")
    ledger = predictions.dropna(subset=["execution_return", "execution_date", "exit_date"]).copy()
    if ledger.empty:
        raise ValueError("Brak kompletnych okresów wykonania strategii.")
    if not ((ledger.index < ledger.execution_date) & (ledger.execution_date < ledger.exit_date)).all():
        raise ValueError("Transakcja musi następować po sygnale.")
    if len(ledger) > 1 and not np.array_equal(ledger.exit_date.iloc[:-1].to_numpy(),
                                            ledger.execution_date.iloc[1:].to_numpy()):
        raise ValueError("Okresy transakcji nie są ciągłe. Nie wolno pomijać sesji w środku testu.")
    returns = ledger.execution_return.to_numpy(dtype=float)
    if not np.isfinite(returns).all() or (returns <= -1).any():
        raise ValueError("Nieprawidłowe stopy zwrotu wykonania.")
    if position is None:
        if not np.isfinite(ledger.score).all():
            raise ValueError("Brak skończonych ocen modelu.")
        positions = (ledger.score.to_numpy() >= threshold).astype(int)
    else:
        if position not in (0, 1):
            raise ValueError("Stała pozycja musi wynosić 0 albo 1.")
        positions = np.full(len(ledger), position, dtype=int)
    previous = np.r_[0, positions[:-1]]
    turnover = np.abs(positions - previous)
    net = positions * returns - cost * turnover
    terminal_cost = np.zeros(len(ledger))
    if positions[-1] == 1:
        terminal_cost[-1] = (1 + net[-1]) * cost
        net[-1] -= terminal_cost[-1]
    if (1 + net <= 0).any():
        raise ValueError("Model dał niedodatni kapitał. Założenia wymagają weryfikacji.")
    equity = initial_capital * np.cumprod(1 + net)
    running_max = np.maximum.accumulate(np.r_[initial_capital, equity])[1:]
    ledger["position"] = positions
    ledger["turnover"] = turnover
    ledger["entry"] = ((previous == 0) & (positions == 1)).astype(int)
    ledger["exit"] = ((previous == 1) & (positions == 0)).astype(int)
    ledger["transaction_cost_fraction"] = cost * turnover
    ledger["terminal_cost_fraction"] = terminal_cost
    ledger["net_return"] = net
    ledger["equity"] = equity
    ledger["drawdown"] = 1 - equity / running_max
    ledger.attrs["initial_capital"] = initial_capital
    ledger.attrs["terminal_exit"] = int(positions[-1] == 1)
    return ledger


def strategy_metrics(ledger, periods_per_year=252):
    initial = ledger.attrs["initial_capital"]
    returns = ledger.net_return
    std = returns.std(ddof=1)
    days = (ledger.exit_date.iloc[-1] - ledger.execution_date.iloc[0]).total_seconds() / 86400
    years = days / 365.25
    total = ledger.equity.iloc[-1] / initial - 1
    sharpe = returns.mean() / std if std > 0 else np.nan
    return {
        "periods": len(ledger), "total_return": total,
        "cagr": (1 + total) ** (1 / years) - 1 if years > 0 else np.nan,
        "annualized_volatility": std * np.sqrt(periods_per_year),
        "sharpe_per_period_rf_zero": sharpe,
        "sharpe_annualized_approx_rf_zero": sharpe * np.sqrt(periods_per_year),
        "max_drawdown": ledger.drawdown.max(), "exposure": ledger.position.mean(),
        "entries": int(ledger.entry.sum()),
        "exits_including_terminal": int(ledger.exit.sum()) + ledger.attrs["terminal_exit"],
        "final_capital": ledger.equity.iloc[-1],
        "execution_start": str(ledger.execution_date.iloc[0].date()),
        "execution_end": str(ledger.exit_date.iloc[-1].date()),
    }
