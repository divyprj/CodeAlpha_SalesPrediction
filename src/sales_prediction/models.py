import os
import logging
import pandas as pd
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import seaborn as sns  # noqa: E402
from sklearn.preprocessing import StandardScaler  # noqa: E402
from sklearn.linear_model import LinearRegression  # noqa: E402
from sklearn.ensemble import RandomForestRegressor  # noqa: E402
from sklearn.metrics import (
    mean_squared_error,
    mean_absolute_error,
    r2_score,
)  # noqa: E402
from typing import Tuple, Dict  # noqa: E402

logger = logging.getLogger(__name__)


class SalesPredictionModels:
    """
    Wrapper class to manage training, evaluation, feature analysis,
    and prediction of Linear Regression and Random Forest models.
    """

    def __init__(self, random_state: int = 42):
        self.random_state = random_state
        self.scaler = StandardScaler()
        self.lr_model = LinearRegression()
        self.rf_model = RandomForestRegressor(
            n_estimators=100, random_state=self.random_state
        )
        self.feature_names = []
        self.is_trained = False

    def train(self, X_train: pd.DataFrame, y_train: pd.Series) -> None:
        """
        Trains both Multiple Linear Regression (on scaled features) and
        Random Forest Regressor (on unscaled features).
        """
        self.feature_names = list(X_train.columns)
        logger.info("Training models with features: %s", self.feature_names)

        # 1. Scale features for Linear Regression
        X_train_scaled = self.scaler.fit_transform(X_train)

        # 2. Fit Linear Regression
        self.lr_model.fit(X_train_scaled, y_train)

        # 3. Fit Random Forest
        self.rf_model.fit(X_train, y_train)

        self.is_trained = True
        logger.info("Models trained successfully.")

    def evaluate(
        self, X_test: pd.DataFrame, y_test: pd.Series
    ) -> Dict[str, Dict[str, float]]:
        """
        Evaluates both models on test data.

        Returns:
            Dict: Dictionary containing evaluation metrics for both models.
        """
        if not self.is_trained:
            raise ValueError("Models must be trained before evaluation.")

        # Linear Regression prediction
        X_test_scaled = self.scaler.transform(X_test)
        y_pred_lr = self.lr_model.predict(X_test_scaled)

        # Random Forest prediction
        y_pred_rf = self.rf_model.predict(X_test)

        metrics = {
            "linear_regression": {
                "r2": r2_score(y_test, y_pred_lr),
                "mae": mean_absolute_error(y_test, y_pred_lr),
                "mse": mean_squared_error(y_test, y_pred_lr),
                "rmse": np.sqrt(mean_squared_error(y_test, y_pred_lr)),
            },
            "random_forest": {
                "r2": r2_score(y_test, y_pred_rf),
                "mae": mean_absolute_error(y_test, y_pred_rf),
                "mse": mean_squared_error(y_test, y_pred_rf),
                "rmse": np.sqrt(mean_squared_error(y_test, y_pred_rf)),
            },
        }

        logger.info("Linear Regression Test Metrics: %s", metrics["linear_regression"])
        logger.info("Random Forest Test Metrics: %s", metrics["random_forest"])
        return metrics

    def get_feature_coefficients(self) -> pd.DataFrame:
        """
        Extracts Linear Regression coefficients (standardized and original scales).
        """
        if not self.is_trained:
            raise ValueError("Models must be trained before analyzing coefficients.")

        return pd.DataFrame(
            {
                "Feature": self.feature_names,
                "Coefficient (Standardized)": self.lr_model.coef_,
                "Coefficient (Original Scale)": self.lr_model.coef_
                / self.scaler.scale_,
            }
        )

    def get_feature_importances(self) -> pd.DataFrame:
        """
        Extracts Random Forest feature importances.
        """
        if not self.is_trained:
            raise ValueError("Models must be trained before analyzing importances.")

        importances = self.rf_model.feature_importances_
        indices = np.argsort(importances)[::-1]

        return pd.DataFrame(
            {
                "Feature": [self.feature_names[i] for i in indices],
                "Importance": importances[indices],
            }
        )

    def save_analysis_plots(
        self, X_test: pd.DataFrame, y_test: pd.Series, output_dir: str
    ) -> None:
        """
        Generates and saves performance comparison and feature importance plots.
        """
        if not self.is_trained:
            raise ValueError("Models must be trained before saving plots.")

        os.makedirs(output_dir, exist_ok=True)

        # Predict
        X_test_scaled = self.scaler.transform(X_test)
        y_pred_lr = self.lr_model.predict(X_test_scaled)
        y_pred_rf = self.rf_model.predict(X_test)

        r2_lr = r2_score(y_test, y_pred_lr)
        r2_rf = r2_score(y_test, y_pred_rf)

        # 1. Actual vs Predicted comparison plot
        plt.figure(figsize=(10, 6))
        plt.scatter(
            y_test,
            y_pred_rf,
            color="#2980b9",
            alpha=0.7,
            label=f"Random Forest (R²={r2_rf:.3f})",
        )
        plt.scatter(
            y_test,
            y_pred_lr,
            color="#e74c3c",
            alpha=0.5,
            marker="s",
            label=f"Linear Regression (R²={r2_lr:.3f})",
        )
        plt.plot(
            [y_test.min(), y_test.max()],
            [y_test.min(), y_test.max()],
            "k--",
            lw=2,
            label="Perfect Prediction",
        )
        plt.xlabel("Actual Sales")
        plt.ylabel("Predicted Sales")
        plt.title("Actual vs Predicted Sales Volume")
        plt.legend()
        pred_vs_act_path = os.path.join(output_dir, "predictions_comparison.png")
        plt.tight_layout()
        plt.savefig(pred_vs_act_path, dpi=300)
        plt.close()
        logger.info("Saved prediction comparison plot to %s", pred_vs_act_path)

        # 2. Coefficients vs Feature Importance plot
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

        coef_df = self.get_feature_coefficients()
        sns.barplot(
            data=coef_df,
            x="Feature",
            y="Coefficient (Standardized)",
            ax=ax1,
            palette="viridis",
            hue="Feature",
            legend=False,
        )
        ax1.set_title("Linear Regression Standardized Coefficients")
        ax1.set_ylabel("Standardized Coefficient Value")
        ax1.axhline(y=0, color="black", linestyle="--", linewidth=1)

        imp_df = self.get_feature_importances()
        sns.barplot(
            data=imp_df,
            x="Feature",
            y="Importance",
            ax=ax2,
            palette="magma",
            hue="Feature",
            legend=False,
        )
        ax2.set_title("Random Forest Feature Importance")
        ax2.set_ylabel("Relative Importance")

        plt.suptitle("Feature Impact & Importance Comparison", fontsize=16)
        feature_impact_path = os.path.join(output_dir, "feature_impact.png")
        plt.tight_layout()
        plt.savefig(feature_impact_path, dpi=300)
        plt.close()
        logger.info("Saved feature impact comparison plots to %s", feature_impact_path)

    def predict(self, tv: float, radio: float, newspaper: float) -> Tuple[float, float]:
        """
        Predicts sales based on custom input budgets.

        Returns:
            Tuple[float, float]: (Linear Regression prediction, Random Forest prediction)
        """
        if not self.is_trained:
            raise ValueError("Models must be trained before predicting.")

        input_data = pd.DataFrame([[tv, radio, newspaper]], columns=self.feature_names)

        # RF predict
        pred_rf = self.rf_model.predict(input_data)[0]

        # LR predict (needs scaling)
        input_scaled = self.scaler.transform(input_data)
        pred_lr = self.lr_model.predict(input_scaled)[0]

        return pred_lr, pred_rf
