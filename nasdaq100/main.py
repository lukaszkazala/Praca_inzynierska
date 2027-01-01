"""Odtwarzalny eksperyment: przygotowanie danych, walidacja i końcowy test."""

import argparse
from datetime import datetime, timezone
import hashlib
import importlib.metadata
import json
from pathlib import Path
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from src.analysis import adf_test, calculate_acf, calculate_returns, descriptive_statistics
from src.backtest import backtest, strategy_metrics
from src.data import check_data, load_data, save_data
from src.features import FEATURE_COLUMNS, build_dataset
from src.models import choose_parameters, classification_metrics, walk_forward_predict


ROOT = Path(__file__).resolve().parent


def json_value(value):
    if isinstance(value, dict):
        return {str(k): json_value(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [json_value(v) for v in value]
    if isinstance(value, (float, np.floating)):
        return float(value) if np.isfinite(value) else None
    if isinstance(value, np.integer):
        return int(value)
    if isinstance(value, (pd.Timestamp, datetime)):
        return value.isoformat()
    return value


def write_json(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(json_value(content), ensure_ascii=False, indent=2,
                               allow_nan=False) + "\n", encoding="utf-8")


def read_config(path):
    config = json.loads(path.read_text(encoding="utf-8"))
    dates = [pd.Timestamp(config[k]) for k in ["validation_start", "validation_end",
                                               "test_start", "test_end"]]
    if not dates[0] <= dates[1] < dates[2] <= dates[3]:
        raise ValueError("Walidacja musi kończyć się przed rozpoczęciem końcowego testu.")
    if not 0 < config["threshold"] < 1:
        raise ValueError("Próg musi należeć do przedziału (0, 1).")
    if config["initial_capital"] <= 0 or config["min_train_sessions"] < 2:
        raise ValueError("Nieprawidłowy kapitał albo minimalny trening.")
    if config["periods_per_year"] <= 0:
        raise ValueError("Liczba okresów w roku musi być dodatnia.")
    if any(not 0 <= c < 1 for c in [config["cost_per_side"], *config["cost_sensitivity"]]):
        raise ValueError("Koszty muszą należeć do przedziału [0, 1).")
    if set(config["candidates"]) != {"random_forest", "xgboost"}:
        raise ValueError("Eksperyment wymaga kandydatów Random Forest i XGBoost.")
    if any(not variants for variants in config["candidates"].values()):
        raise ValueError("Lista kandydatów nie może być pusta.")
    return config


def provenance(data_path, config):
    sources = {str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
               for path in [ROOT / "main.py", *sorted((ROOT / "src").glob("*.py"))]}
    data_sha = hashlib.sha256(data_path.read_bytes()).hexdigest()
    payload = {"data_sha256": data_sha, "config": config, "source_sha256": sources}
    payload["experiment_fingerprint"] = hashlib.sha256(
        json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    payload["versions"] = {name: importlib.metadata.version(name) for name in
                           ["numpy", "pandas", "scikit-learn", "xgboost", "statsmodels", "matplotlib"]}
    return payload


def prepare(data, dataset, output):
    prepared = output / "prepared"
    prepared.mkdir(parents=True, exist_ok=True)
    save_data(data, prepared / "ndx_daily_clean.csv")
    dataset.to_csv(prepared / "dataset.csv", index_label="Date")
    report = check_data(data)
    report.update({"feature_rows": len(dataset), "feature_columns": FEATURE_COLUMNS,
                   "known_targets": int(dataset.target.notna().sum()),
                   "complete_execution_periods": int(dataset.execution_return.notna().sum()),
                   "warmup_rows_removed": len(data) - len(dataset),
                   "first_feature_date": str(dataset.index.min().date()),
                   "unknown_final_target_is_preserved": bool(pd.isna(dataset.target.iloc[-1]))})
    write_json(prepared / "data_quality.json", report)
    returns = calculate_returns(data)
    pd.DataFrame({name: descriptive_statistics(returns[name]) for name in
                  ["Return", "Log_Return"]}).to_csv(prepared / "descriptive_statistics.csv")
    pd.DataFrame({"log_price": adf_test(np.log(data.Close)),
                  "log_return": adf_test(returns.Log_Return)}).to_csv(prepared / "adf.csv")
    autocorrelation = calculate_acf(returns.Log_Return).rename(columns={"acf": "return_acf"})
    autocorrelation["absolute_return_acf"] = calculate_acf(returns.Log_Return.abs()).acf
    autocorrelation.to_csv(prepared / "acf.csv", index=False)
    data.groupby(data.index.year).size().rename("sessions").to_csv(prepared / "sessions_by_year.csv")
    fig, axes = plt.subplots(3, 1, figsize=(10, 10), constrained_layout=True)
    axes[0].plot(data.index, data.Close, linewidth=0.8)
    axes[0].set(title="NASDAQ-100: poziom zamknięcia", ylabel="Punkty indeksu")
    axes[1].hist(returns.Log_Return.dropna(), bins=80, edgecolor="white")
    axes[1].set(title="Rozkład logarytmicznych stóp zwrotu", xlabel="Zwrot", ylabel="Liczebność")
    axes[2].plot(autocorrelation.lag.iloc[1:], autocorrelation.return_acf.iloc[1:], label="Zwrot")
    axes[2].plot(autocorrelation.lag.iloc[1:], autocorrelation.absolute_return_acf.iloc[1:], label="Moduł zwrotu")
    axes[2].set(title="Autokorelacja", xlabel="Opóźnienie w sesjach", ylabel="ACF")
    axes[2].axhline(0, color="black", linewidth=0.5)
    axes[2].legend()
    fig.savefig(prepared / "data_overview.png", dpi=160)
    plt.close(fig)
    print(f"Dane: {len(data)} sesji; {len(dataset)} wierszy po budowie cech.", flush=True)


def save_predictions(predictions, path, threshold):
    saved = predictions.copy()
    saved["predicted_class"] = (saved.score >= threshold).astype(int)
    saved.to_csv(path, index_label="signal_date")


def save_classification(predictions_by_model, directory, config):
    directory.mkdir(parents=True, exist_ok=True)
    rows, yearly = [], []
    reference_index = next(iter(predictions_by_model.values())).index
    for name, predictions in predictions_by_model.items():
        if not predictions.index.equals(reference_index):
            raise ValueError("Modele nie były oceniane na tych samych sesjach.")
        save_predictions(predictions, directory / f"predictions_{name}.csv", config["threshold"])
        rows.append({"model": name, **classification_metrics(predictions, config["threshold"])})
        for year, block in predictions.groupby(predictions.index.year):
            yearly.append({"model": name, "year": year,
                           **classification_metrics(block, config["threshold"])})
    pd.DataFrame(rows).to_csv(directory / "classification_metrics.csv", index=False)
    pd.DataFrame(yearly).to_csv(directory / "classification_metrics_by_year.csv", index=False)
    return pd.DataFrame(rows)


def validate(dataset, output, config, origin):
    print("Walidacja 2018-2021: wybór ustawień według LogLoss.", flush=True)
    selected, candidates, predictions = choose_parameters(dataset, config["candidates"], config)
    directory = output / "validation"
    directory.mkdir(parents=True, exist_ok=True)
    pd.DataFrame([{**row, "parameters": json.dumps(row["parameters"], sort_keys=True)}
                  for row in candidates]).to_csv(directory / "candidate_scores.csv", index=False)
    predictions["majority"] = walk_forward_predict(
        dataset, "majority", {}, config["validation_start"], config["validation_end"],
        config["seed"], config["min_train_sessions"])
    save_classification(predictions, directory, config)
    selection = {"parameters": selected, "criterion": "minimum validation log_loss",
                 "refit_schedule": "first signal session of each calendar year",
                 "experiment_fingerprint": origin["experiment_fingerprint"],
                 "validation_end": config["validation_end"]}
    write_json(directory / "selection.json", selection)
    return selection


def evaluate_test(dataset, output, config, origin, selection):
    if selection["experiment_fingerprint"] != origin["experiment_fingerprint"]:
        raise ValueError("Dane, kod lub konfiguracja zmieniły się po walidacji. Uruchom ponownie walidację.")
    print("Końcowy test: ustawienia są zamrożone, przeuczenie następuje raz w roku.", flush=True)
    directory = output / "test"
    directory.mkdir(parents=True, exist_ok=True)
    predictions = {name: walk_forward_predict(
        dataset, name, parameters, config["test_start"], config["test_end"],
        config["seed"], config["min_train_sessions"])
        for name, parameters in {**selection["parameters"], "majority": {}}.items()}
    classification = save_classification(predictions, directory, config)
    strategy_rows, sensitivity_rows, curves = [], [], {}
    reference = predictions["majority"]
    strategies = {"random_forest": (predictions["random_forest"], None),
                  "xgboost": (predictions["xgboost"], None),
                  "buy_and_hold": (reference, 1), "cash": (reference, 0)}
    for name, (forecast, position) in strategies.items():
        ledger = backtest(forecast, config["cost_per_side"], config["initial_capital"],
                          config["threshold"], position=position)
        ledger.to_csv(directory / f"ledger_{name}.csv", index_label="signal_date")
        strategy_rows.append({"strategy": name, **strategy_metrics(ledger, config["periods_per_year"])})
        curves[name] = ledger
        for cost in config["cost_sensitivity"]:
            variant = backtest(forecast, cost, config["initial_capital"], config["threshold"], position=position)
            sensitivity_rows.append({"strategy": name, "cost_per_side": cost,
                                     **strategy_metrics(variant, config["periods_per_year"])})
    strategies_table = pd.DataFrame(strategy_rows)
    strategies_table.to_csv(directory / "strategy_metrics.csv", index=False)
    pd.DataFrame(sensitivity_rows).to_csv(directory / "cost_sensitivity.csv", index=False)
    fig, axes = plt.subplots(2, 1, figsize=(10, 8), constrained_layout=True)
    for name, ledger in curves.items():
        dates = pd.DatetimeIndex([ledger.execution_date.iloc[0], *ledger.exit_date])
        equity = np.r_[config["initial_capital"], ledger.equity]
        axes[0].plot(dates, equity, label=name)
        axes[1].plot(dates, np.r_[0, ledger.drawdown] * 100, label=name)
    axes[0].set(title="Końcowy test: hipotetyczna ekspozycja na NASDAQ-100", ylabel="Kapitał umowny")
    axes[1].set(title="Obsunięcie kapitału", ylabel="Obsunięcie (%)", xlabel="Data")
    for ax in axes:
        ax.grid(alpha=0.2)
        ax.legend()
    fig.savefig(directory / "equity_and_drawdown.png", dpi=160)
    plt.close(fig)
    lines = ["# Wyniki końcowego testu", "", "Ustawienia wybrano na walidacji, przed oceną testu.", "",
             "| Model | Accuracy | ROC-AUC | LogLoss |", "|---|---:|---:|---:|"]
    for row in classification.to_dict("records"):
        lines.append(f"| {row['model']} | {row['accuracy']:.4f} | {row['roc_auc']:.4f} | {row['log_loss']:.4f} |")
    lines += ["", "| Strategia | Zwrot netto | Maksymalne obsunięcie |", "|---|---:|---:|"]
    for row in strategy_rows:
        lines.append(f"| {row['strategy']} | {row['total_return']:.2%} | {row['max_drawdown']:.2%} |")
    lines += ["", "Koszt zmiany pozycji: " + str(config["cost_per_side"]) + ".",
              "Uwzględniono wejście i końcowe zamknięcie pozycji. Gotówka nie jest oprocentowana.",
              "Klasyfikacja i wykonanie dotyczą różnych okresów; ostatnie niepełne wykonanie pominięto.",
              "To badanie hipotetycznej ekspozycji na indeks, a nie wynik transakcji na rzeczywistym instrumencie."]
    (directory / "SUMMARY.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(classification[["model", "accuracy", "roc_auc", "log_loss"]].to_string(index=False), flush=True)
    print(strategies_table[["strategy", "total_return", "max_drawdown"]].to_string(index=False), flush=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=["prepare", "validate", "test", "all"], default="all")
    parser.add_argument("--data", type=Path, default=ROOT / "data/raw/ndx_daily.csv")
    parser.add_argument("--config", type=Path, default=ROOT / "config.json")
    parser.add_argument("--output", type=Path, default=ROOT / "results")
    args = parser.parse_args(argv)
    started = time.perf_counter()
    config = read_config(args.config)
    origin = provenance(args.data, config)
    data = load_data(args.data)
    dataset = build_dataset(data)
    if dataset.empty:
        raise ValueError("Zbiór jest za krótki do obliczenia wszystkich cech.")
    args.output.mkdir(parents=True, exist_ok=True)
    selection = None
    if args.stage in ["prepare", "all"]:
        prepare(data, dataset, args.output)
    if args.stage in ["validate", "all"]:
        selection = validate(dataset, args.output, config, origin)
    if args.stage in ["test", "all"]:
        if selection is None:
            selection = json.loads((args.output / "validation/selection.json").read_text(encoding="utf-8"))
        evaluate_test(dataset, args.output, config, origin, selection)
    write_json(args.output / f"manifest_{args.stage}.json", {
        **origin, "stage": args.stage, "created_at_utc": datetime.now(timezone.utc),
        "elapsed_seconds": time.perf_counter() - started,
        "dataset": check_data(data), "feature_columns": FEATURE_COLUMNS,
        "refit_schedule": "calendar year; information available at the first signal close",
    })
    print(f"Zapisano wyniki: {args.output.resolve()}", flush=True)


if __name__ == "__main__":
    main()
