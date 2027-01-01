"""Wspólne uczenie i ocena modeli; czas dostępności etykiety jest sprawdzany jawnie."""

import numpy as np
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (accuracy_score, balanced_accuracy_score, brier_score_loss,
                             confusion_matrix, f1_score, log_loss, precision_score,
                             recall_score, roc_auc_score)

from .features import FEATURE_COLUMNS


def make_model(name, parameters, seed):
    if name == "majority":
        return DummyClassifier(strategy="prior")
    if name == "random_forest":
        return RandomForestClassifier(random_state=seed, n_jobs=2, **parameters)
    if name == "xgboost":
        from xgboost import XGBClassifier
        return XGBClassifier(objective="binary:logistic", eval_metric="logloss",
                             tree_method="hist", base_score=0.5, random_state=seed,
                             n_jobs=2, **parameters)
    raise ValueError(f"Nieznany model: {name}.")


def classification_metrics(predictions, threshold=0.5):
    y = predictions.target.to_numpy(dtype=int)
    score = predictions.score.to_numpy(dtype=float)
    if not len(y) or not np.isfinite(score).all() or ((score < 0) | (score > 1)).any():
        raise ValueError("Brak prognoz lub nieprawidłowe oceny modelu.")
    predicted = (score >= threshold).astype(int)
    tn, fp, fn, tp = confusion_matrix(y, predicted, labels=[0, 1]).ravel()
    return {
        "observations": len(y), "accuracy": accuracy_score(y, predicted),
        "balanced_accuracy": balanced_accuracy_score(y, predicted),
        "precision": precision_score(y, predicted, zero_division=0),
        "recall": recall_score(y, predicted, zero_division=0),
        "f1": f1_score(y, predicted, zero_division=0),
        "roc_auc": roc_auc_score(y, score) if len(np.unique(y)) == 2 else np.nan,
        "log_loss": log_loss(y, score, labels=[0, 1]),
        "brier_score": brier_score_loss(y, score),
        "tn": int(tn), "fp": int(fp), "fn": int(fn), "tp": int(tp),
    }


def walk_forward_predict(dataset, name, parameters, start, end, seed=42, min_train=504):
    """Przeuczenie na pierwszej sesji każdego roku, ustawienia pozostają stałe."""
    start, end = pd.Timestamp(start), pd.Timestamp(end)
    evaluation = dataset.loc[(dataset.index >= start) & (dataset.index <= end)
                             & dataset.target.notna() & (dataset.label_date <= end)]
    if evaluation.empty:
        raise ValueError("Brak znanych etykiet w wybranym okresie oceny.")
    parts = []
    for year in evaluation.index.year.unique():
        block = evaluation.loc[evaluation.index.year == year]
        asof = block.index[0]
        # Po zamknięciu t znamy y_(t-1); nie znamy y_t ani dalszych etykiet.
        train = dataset.loc[(dataset.index < asof) & dataset.target.notna()
                            & (dataset.label_date <= asof)]
        if len(train) < min_train or train.target.nunique() < 2:
            raise ValueError(f"Za mało danych uczących lub jedna klasa w roku {year}.")
        model = make_model(name, parameters, seed)
        model.fit(train[FEATURE_COLUMNS], train.target.astype(int))
        positive_column = list(model.classes_).index(1)
        output = block[["target", "label_date", "target_return", "execution_date",
                        "exit_date", "execution_return"]].copy()
        output["score"] = model.predict_proba(block[FEATURE_COLUMNS])[:, positive_column]
        output["fit_date"] = asof
        output["train_last_feature_date"] = train.index.max()
        output["train_last_label_date"] = train.label_date.max()
        output["train_rows"] = len(train)
        output["model"] = name
        parts.append(output)
    result = pd.concat(parts).sort_index()
    result.index.name = "signal_date"
    return result


def choose_parameters(dataset, candidates, config):
    """Wybór według LogLoss na walidacji; końcowy test nie uczestniczy w wyborze."""
    rows, selected, selected_predictions = [], {}, {}
    for name, variants in candidates.items():
        best_loss = np.inf
        for number, parameters in enumerate(variants):
            predictions = walk_forward_predict(
                dataset, name, parameters, config["validation_start"], config["validation_end"],
                config["seed"], config["min_train_sessions"])
            metrics = classification_metrics(predictions, config["threshold"])
            rows.append({"model": name, "candidate": number,
                         "parameters": parameters, **metrics})
            if metrics["log_loss"] < best_loss:
                best_loss = metrics["log_loss"]
                selected[name] = parameters
                selected_predictions[name] = predictions
    return selected, rows, selected_predictions
