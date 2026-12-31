"""Pandas and scikit-learn severity classification for the dashboard demo."""
from __future__ import annotations

from dataclasses import dataclass

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, balanced_accuracy_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder


FEATURES = [
    "Area",
    "Cause",
    "Weather",
    "Traffic signal status",
    "Road type",
    "Hour",
    "Day of week",
    "Near traffic signal",
    "Month",
]
CATEGORICAL_FEATURES = [
    "Area",
    "Cause",
    "Weather",
    "Traffic signal status",
    "Road type",
    "Day of week",
    "Near traffic signal",
    "Month",
]
NUMERIC_FEATURES = ["Hour"]


@dataclass
class SeverityClassifier:
    pipeline: Pipeline
    classes: list[str]
    metrics: dict[str, float | str]

    def predict_probabilities(self, scenario: pd.DataFrame) -> pd.Series:
        probabilities = self.pipeline.predict_proba(scenario[FEATURES])[0]
        return pd.Series(probabilities, index=self.classes, name="Estimated share")


def _make_pipeline() -> Pipeline:
    preprocessor = ColumnTransformer(
        transformers=[
            ("categorical", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL_FEATURES),
            ("numeric", "passthrough", NUMERIC_FEATURES),
        ]
    )
    return Pipeline(
        steps=[
            ("preprocess", preprocessor),
            ("classifier", LogisticRegression(max_iter=1500, class_weight="balanced")),
        ]
    )


def train_severity_model(frame: pd.DataFrame) -> SeverityClassifier:
    """Fit multiclass severity classification and evaluate on later records."""
    model_data = frame[FEATURES + ["Severity", "Date"]].dropna().sort_values("Date")
    if model_data["Severity"].nunique() < 2:
        raise ValueError("At least two severity categories are needed to train the classifier.")

    split_index = int(len(model_data) * 0.80)
    if split_index <= 0 or split_index >= len(model_data):
        raise ValueError("The severity model needs enough dated records for a train and holdout split.")

    train_data = model_data.iloc[:split_index]
    test_data = model_data.iloc[split_index:]
    X_train, y_train = train_data[FEATURES], train_data["Severity"]
    X_test, y_test = test_data[FEATURES], test_data["Severity"]

    pipeline = _make_pipeline()
    pipeline.fit(X_train, y_train)
    predictions = pipeline.predict(X_test)

    baseline = DummyClassifier(strategy="most_frequent").fit(X_train, y_train)
    baseline_predictions = baseline.predict(X_test)
    metrics: dict[str, float | str] = {
        "accuracy": float(accuracy_score(y_test, predictions)),
        "balanced_accuracy": float(balanced_accuracy_score(y_test, predictions)),
        "baseline_accuracy": float(accuracy_score(y_test, baseline_predictions)),
        "baseline_balanced_accuracy": float(balanced_accuracy_score(y_test, baseline_predictions)),
        "test_rows": float(len(test_data)),
        "train_rows": float(len(train_data)),
        "train_end": train_data["Date"].max().strftime("%Y-%m-%d"),
        "test_start": test_data["Date"].min().strftime("%Y-%m-%d"),
    }
    return SeverityClassifier(
        pipeline=pipeline,
        classes=[str(label) for label in pipeline.classes_],
        metrics=metrics,
    )
