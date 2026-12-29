"""Small NumPy logistic model for the dashboard's synthetic severity demo."""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd


FEATURES = [
    "Area",
    "Weather",
    "Traffic signal status",
    "Road type",
    "Hour",
    "Month number",
    "Day of week",
    "Near traffic signal",
]


def make_features(frame: pd.DataFrame) -> pd.DataFrame:
    features = frame[
        ["Area", "Weather", "Traffic signal status", "Road type", "Hour", "Day of week", "Near traffic signal"]
    ].copy()
    features["Month number"] = pd.to_datetime(frame["Date"]).dt.month.astype(float)
    features["Hour"] = pd.to_numeric(features["Hour"], errors="raise").astype(float)
    features["Near traffic signal"] = features["Near traffic signal"].astype(float)
    categorical = ["Area", "Weather", "Traffic signal status", "Road type", "Day of week"]
    return pd.get_dummies(features, columns=categorical, dtype=float)


@dataclass
class SeverityRiskModel:
    columns: list[str]
    means: np.ndarray
    scales: np.ndarray
    coefficients: np.ndarray
    intercept: float
    metrics: dict[str, float]
    severe_rate: float

    def predict_probability(self, scenario: pd.DataFrame) -> float:
        encoded = make_features(scenario).reindex(columns=self.columns, fill_value=0.0)
        values = (encoded.to_numpy(dtype=float) - self.means) / self.scales
        score = float(values[0] @ self.coefficients + self.intercept)
        return float(1 / (1 + np.exp(-np.clip(score, -35, 35))))


def _auc(labels: np.ndarray, scores: np.ndarray) -> float:
    positives = labels == 1
    positive_count = int(positives.sum())
    negative_count = int((~positives).sum())
    if positive_count == 0 or negative_count == 0:
        return float("nan")
    ranks = pd.Series(scores).rank(method="average").to_numpy()
    return float((ranks[positives].sum() - positive_count * (positive_count + 1) / 2) / (positive_count * negative_count))


def train_severity_model(frame: pd.DataFrame) -> SeverityRiskModel:
    """Fit regularized logistic regression and report held-out validation scores."""
    features = make_features(frame)
    labels = frame["Severity"].isin(["Fatal", "Serious"]).to_numpy(dtype=float)
    rng = np.random.default_rng(20261229)

    train_indices: list[int] = []
    test_indices: list[int] = []
    for label in (0.0, 1.0):
        class_indices = np.flatnonzero(labels == label)
        rng.shuffle(class_indices)
        test_size = max(1, int(round(len(class_indices) * 0.2)))
        test_indices.extend(class_indices[:test_size].tolist())
        train_indices.extend(class_indices[test_size:].tolist())

    train_indices = np.asarray(train_indices, dtype=int)
    test_indices = np.asarray(test_indices, dtype=int)
    raw = features.to_numpy(dtype=float)
    means = raw[train_indices].mean(axis=0)
    scales = raw[train_indices].std(axis=0)
    scales[scales < 1e-8] = 1.0
    train_x = (raw[train_indices] - means) / scales
    test_x = (raw[test_indices] - means) / scales
    train_y = labels[train_indices]
    test_y = labels[test_indices]

    weights = np.zeros(train_x.shape[1], dtype=float)
    intercept = 0.0
    learning_rate = 0.12
    regularization = 0.02
    for _ in range(1400):
        logits = np.clip(train_x @ weights + intercept, -35, 35)
        probabilities = 1 / (1 + np.exp(-logits))
        error = probabilities - train_y
        weights -= learning_rate * (train_x.T @ error / len(train_y) + regularization * weights)
        intercept -= learning_rate * float(error.mean())

    test_logits = np.clip(test_x @ weights + intercept, -35, 35)
    test_probabilities = 1 / (1 + np.exp(-test_logits))
    baseline_probability = float(train_y.mean())
    eps = 1e-12
    log_loss = float(-np.mean(test_y * np.log(test_probabilities + eps) + (1 - test_y) * np.log(1 - test_probabilities + eps)))
    baseline_log_loss = float(-np.mean(test_y * np.log(baseline_probability + eps) + (1 - test_y) * np.log(1 - baseline_probability + eps)))
    metrics = {
        "auc": _auc(test_y, test_probabilities),
        "log_loss": log_loss,
        "baseline_log_loss": baseline_log_loss,
        "accuracy": float(((test_probabilities >= 0.5) == test_y).mean()),
        "baseline_accuracy": float((test_y == float(train_y.mean() >= 0.5)).mean()),
        "test_rows": float(len(test_y)),
    }
    return SeverityRiskModel(
        columns=list(features.columns),
        means=means,
        scales=scales,
        coefficients=weights,
        intercept=intercept,
        metrics=metrics,
        severe_rate=float(labels.mean()),
    )
