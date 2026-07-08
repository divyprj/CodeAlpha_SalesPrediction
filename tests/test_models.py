import unittest
import pandas as pd
import numpy as np
from sales_prediction.models import SalesPredictionModels


class TestSalesPredictionModels(unittest.TestCase):
    def setUp(self):
        # Generate synthetically correct data for testing model fits
        np.random.seed(42)
        X = pd.DataFrame(
            {
                "tv": np.random.rand(50) * 100,
                "radio": np.random.rand(50) * 50,
                "newspaper": np.random.rand(50) * 30,
            }
        )
        # Sales has linear relationship with tv and radio, noisy
        y = 5 + 0.1 * X["tv"] + 0.2 * X["radio"] + np.random.normal(0, 0.5, 50)

        self.X_train = X.iloc[:40]
        self.y_train = y.iloc[:40]
        self.X_test = X.iloc[40:]
        self.y_test = y.iloc[40:]

        self.models = SalesPredictionModels(random_state=42)

    def test_model_not_trained_errors(self):
        # Accessing coefficients/predictions before training should raise errors
        with self.assertRaises(ValueError):
            self.models.evaluate(self.X_test, self.y_test)
        with self.assertRaises(ValueError):
            self.models.predict(100.0, 20.0, 10.0)

    def test_model_training_and_evaluation(self):
        self.models.train(self.X_train, self.y_train)
        self.assertTrue(self.models.is_trained)

        # Test evaluation structure
        metrics = self.models.evaluate(self.X_test, self.y_test)
        self.assertIn("linear_regression", metrics)
        self.assertIn("random_forest", metrics)

        for model in ["linear_regression", "random_forest"]:
            self.assertIn("r2", metrics[model])
            self.assertIn("mae", metrics[model])
            self.assertIn("mse", metrics[model])
            self.assertIn("rmse", metrics[model])
            self.assertIsInstance(metrics[model]["r2"], float)

    def test_predictions(self):
        self.models.train(self.X_train, self.y_train)
        pred_lr, pred_rf = self.models.predict(100.0, 20.0, 10.0)

        self.assertIsInstance(pred_lr, float)
        self.assertIsInstance(pred_rf, float)

        # Values should be reasonable (sales around 5 + 10 + 4 = 19)
        self.assertGreater(pred_lr, 0)
        self.assertGreater(pred_rf, 0)


if __name__ == "__main__":
    unittest.main()
