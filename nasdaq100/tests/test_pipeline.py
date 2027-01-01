"""Testy osi czasu, formatu danych, definicji wskaźników i rozliczenia strategii."""

from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import numpy as np
import pandas as pd

from src.analysis import calculate_returns, descriptive_statistics
from src.backtest import backtest, strategy_metrics
from src.data import load_data, normalize_data, save_data, validate_data
from src.features import FEATURE_COLUMNS, build_dataset, calculate_rsi, seeded_ema
from src.models import walk_forward_predict


def prices(count=100, start="2009-01-01"):
    dates = pd.bdate_range(start, periods=count)
    close = 100 * np.exp(np.cumsum(0.001 + 0.01 * np.sin(np.arange(count))))
    return pd.DataFrame({"Open": close * 0.999, "High": close * 1.01,
                         "Low": close * 0.99, "Close": close,
                         "Adj Close": close, "Volume": np.full(count, 1000)}, index=dates).rename_axis("Date")


def forecasts(scores=(0.9, 0.9, 0.1), returns=(0.01, -0.02, 0.03)):
    dates = pd.bdate_range("2020-01-01", periods=len(scores) + 2)
    return pd.DataFrame({"score": scores, "execution_return": returns,
                         "execution_date": dates[1:-1], "exit_date": dates[2:]}, index=dates[:-2])


class DataTests(unittest.TestCase):
    def test_yahoo_and_flat_csv_roundtrip(self):
        original = prices()
        multi = original.copy()
        multi.columns = pd.MultiIndex.from_product([multi.columns, ["^NDX"]], names=["Price", "Ticker"])
        with tempfile.TemporaryDirectory() as directory:
            raw = Path(directory) / "yahoo.csv"
            flat = Path(directory) / "flat.csv"
            multi.to_csv(raw)
            loaded = load_data(raw)
            save_data(loaded, flat)
            pd.testing.assert_frame_equal(loaded, load_data(flat), check_freq=False)
            np.testing.assert_allclose(loaded.to_numpy(), original.to_numpy())
            self.assertEqual(len(loaded), len(original))

    def test_empty_download_csv_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "empty.csv"
            path.write_text("Price,Open,High,Low,Close\nTicker,^NDX,^NDX,^NDX,^NDX\nDate,,,,\n")
            with self.assertRaises(ValueError):
                load_data(path)

    def test_wrong_ticker_is_rejected(self):
        raw = prices()
        raw.columns = pd.MultiIndex.from_product([raw.columns, ["OTHER"]])
        with self.assertRaises(ValueError):
            normalize_data(raw)

    def test_invalid_ohlc_duplicate_and_nan_are_rejected(self):
        variants = []
        broken = prices(); broken.iloc[2, broken.columns.get_loc("Open")] = 0
        variants.append(broken)
        broken = prices(); broken.iloc[2, broken.columns.get_loc("High")] = 1
        variants.append(broken)
        broken = prices(); broken.iloc[2, broken.columns.get_loc("Close")] = np.nan
        variants.append(broken)
        broken = prices(); broken.index = pd.DatetimeIndex([broken.index[0], *broken.index[:-1]])
        variants.append(broken)
        for broken in variants:
            with self.subTest(broken=broken.iloc[:3].to_dict()), self.assertRaises(ValueError):
                validate_data(broken)

    def test_returns_do_not_fill_a_missing_price(self):
        result = calculate_returns(pd.DataFrame({"Close": [100.0, np.nan, 110.0, 121.0]}))
        self.assertTrue(result.Return.iloc[:3].isna().all())
        self.assertAlmostEqual(result.Return.iloc[3], 0.1)
        np.testing.assert_allclose(result.Log_Return.dropna(), np.log1p(result.Return.dropna()))


class FeatureTests(unittest.TestCase):
    def test_empirical_moments_match_theory(self):
        result = descriptive_statistics(pd.Series([-1.0, 0.0, 1.0]))
        self.assertAlmostEqual(result["variance"], 1.0)
        self.assertAlmostEqual(result["skewness"], 0.0)
        self.assertAlmostEqual(result["excess_kurtosis"], -1.5)

    def test_ema_initializes_from_mean(self):
        result = seeded_ema(pd.Series([1.0, 2.0, 3.0, 4.0]), 3)
        self.assertTrue(result.iloc[:2].isna().all())
        np.testing.assert_allclose(result.iloc[2:], [2.0, 3.0])

    def test_rsi_rising_falling_and_flat(self):
        for values, expected in [(np.arange(1, 31), 100), (np.arange(30, 0, -1), 0), (np.ones(30), 50)]:
            result = calculate_rsi(pd.Series(values, dtype=float))
            self.assertTrue(result.iloc[:14].isna().all())
            np.testing.assert_allclose(result.iloc[14:], expected)

    def test_targets_and_execution_use_the_right_dates(self):
        raw = prices()
        result = build_dataset(raw)
        day = result.index[5]
        number = raw.index.get_loc(day)
        self.assertEqual(result.loc[day, "label_date"], raw.index[number + 1])
        self.assertEqual(result.loc[day, "execution_date"], raw.index[number + 1])
        self.assertEqual(result.loc[day, "exit_date"], raw.index[number + 2])
        self.assertAlmostEqual(result.loc[day, "execution_return"], raw.Open.iloc[number + 2] / raw.Open.iloc[number + 1] - 1)
        self.assertEqual(int(result.loc[day, "target"]), int(raw.Close.iloc[number + 1] > raw.Close.iloc[number]))
        self.assertTrue(pd.isna(result.target.iloc[-1]))
        self.assertTrue(result.execution_return.iloc[-2:].isna().all())
        self.assertEqual(result.index[0], raw.index[33])

    def test_future_prices_cannot_change_past_features(self):
        raw = prices()
        changed = raw.copy()
        changed.iloc[70:, changed.columns.get_indexer(["Open", "High", "Low", "Close", "Adj Close"])] *= 2
        original = build_dataset(raw)
        modified = build_dataset(changed)
        pd.testing.assert_frame_equal(original.loc[:raw.index[69], FEATURE_COLUMNS],
                                      modified.loc[:raw.index[69], FEATURE_COLUMNS])

    def test_walk_forward_has_no_future_training_labels(self):
        dataset = build_dataset(prices(1100))
        result = walk_forward_predict(dataset, "majority", {}, "2012-01-01", "2012-12-31", min_train=100)
        self.assertTrue((result.train_last_feature_date < result.fit_date).all())
        self.assertTrue((result.train_last_label_date <= result.fit_date).all())
        self.assertTrue((result.fit_date <= result.index).all())
        self.assertTrue((result.label_date <= pd.Timestamp("2012-12-31")).all())

    def test_unknown_test_labels_cannot_change_current_model(self):
        dataset = build_dataset(prices(1100))
        original = walk_forward_predict(dataset, "majority", {}, "2012-01-01", "2012-12-31", min_train=100)
        changed = dataset.copy()
        mask = changed.index >= original.index.min()
        changed.loc[mask, "target"] = 1 - changed.loc[mask, "target"]
        modified = walk_forward_predict(changed, "majority", {}, "2012-01-01", "2012-12-31", min_train=100)
        np.testing.assert_array_equal(original.score, modified.score)

    def test_only_declared_features_reach_fit(self):
        dataset = build_dataset(prices(1100))
        from src.models import make_model
        model = make_model("majority", {}, 42)
        original_fit = model.fit
        def checked_fit(x, y):
            self.assertEqual(list(x.columns), FEATURE_COLUMNS)
            self.assertNotIn("target_return", x.columns)
            return original_fit(x, y)
        with patch("src.models.make_model", return_value=model), patch.object(model, "fit", side_effect=checked_fit):
            walk_forward_predict(dataset, "majority", {}, "2012-01-01", "2012-12-31", min_train=100)


class BacktestTests(unittest.TestCase):
    def test_hand_calculated_changes_and_costs(self):
        result = backtest(forecasts(), cost=0.0005)
        np.testing.assert_allclose(result.position, [1, 1, 0])
        np.testing.assert_allclose(result.turnover, [1, 0, 1])
        np.testing.assert_allclose(result.net_return, [0.0095, -0.02, -0.0005])
        self.assertAlmostEqual(result.equity.iloc[-1], 10000 * 1.0095 * 0.98 * 0.9995)

    def test_cash_preserves_capital(self):
        result = backtest(forecasts(), position=0)
        np.testing.assert_allclose(result.equity, 10000)
        self.assertEqual(strategy_metrics(result)["max_drawdown"], 0)

    def test_constant_long_matches_buy_and_hold(self):
        forecast = forecasts(scores=(1.0, 1.0, 1.0))
        predicted = backtest(forecast)
        buy_and_hold = backtest(forecast, position=1)
        np.testing.assert_allclose(predicted.equity, buy_and_hold.equity)
        self.assertGreater(predicted.terminal_cost_fraction.iloc[-1], 0)
        self.assertEqual(strategy_metrics(predicted)["exits_including_terminal"], 1)

    def test_single_period_pays_both_entry_and_terminal_exit(self):
        result = backtest(forecasts(scores=(1.0,), returns=(0.1,)), cost=0.01)
        self.assertAlmostEqual(result.equity.iloc[-1], 10000 * (1 + 0.1 - 0.01) * (1 - 0.01))

    def test_drawdown_includes_initial_capital(self):
        result = backtest(forecasts(scores=(1.0, 0.0), returns=(-0.1, 0.0)), cost=0)
        self.assertAlmostEqual(strategy_metrics(result)["max_drawdown"], 0.1)

    def test_same_close_execution_is_rejected(self):
        broken = forecasts()
        broken.loc[broken.index[0], "execution_date"] = broken.index[0]
        with self.assertRaises(ValueError):
            backtest(broken)

    def test_missing_internal_execution_is_rejected(self):
        broken = forecasts()
        broken.loc[broken.index[1], "execution_return"] = np.nan
        with self.assertRaises(ValueError):
            backtest(broken)


if __name__ == "__main__":
    unittest.main()
