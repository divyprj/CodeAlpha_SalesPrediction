import os
import tempfile
import unittest
import pandas as pd
from sales_prediction.data_preprocessing import (
    load_and_clean_data,
    split_features_target,
)


class TestDataPreprocessing(unittest.TestCase):
    def setUp(self):
        # Create a temporary CSV file for testing
        self.test_dir = tempfile.TemporaryDirectory()
        self.valid_csv_path = os.path.join(self.test_dir.name, "valid_data.csv")
        self.invalid_csv_path = os.path.join(self.test_dir.name, "invalid_data.csv")

        # Valid data
        valid_df = pd.DataFrame(
            {
                "Unnamed: 0": [1, 2, 3],
                "TV": [230.1, 44.5, 17.2],
                "Radio": [37.8, 39.3, 45.9],
                "Newspaper": [69.2, 45.1, 69.3],
                "Sales": [22.1, 10.4, 9.3],
            }
        )
        valid_df.to_csv(self.valid_csv_path, index=False)

        # Invalid data (missing columns)
        invalid_df = pd.DataFrame({"TV": [230.1, 44.5], "Radio": [37.8, 39.3]})
        invalid_df.to_csv(self.invalid_csv_path, index=False)

    def tearDown(self):
        self.test_dir.cleanup()

    def test_load_and_clean_data_valid(self):
        # Test clean loading
        df = load_and_clean_data(self.valid_csv_path)

        # Unnamed column should be dropped
        self.assertNotIn("unnamed: 0", df.columns)
        # Column names should be lowercase
        self.assertIn("tv", df.columns)
        self.assertIn("radio", df.columns)
        self.assertIn("newspaper", df.columns)
        self.assertIn("sales", df.columns)
        # Valid rows count
        self.assertEqual(len(df), 3)

    def test_load_and_clean_data_missing_columns(self):
        # Test validation of missing columns
        with self.assertRaises(ValueError):
            load_and_clean_data(self.invalid_csv_path)

    def test_load_and_clean_data_negative_values(self):
        # Create data with negative values
        neg_csv_path = os.path.join(self.test_dir.name, "neg_data.csv")
        neg_df = pd.DataFrame(
            {
                "TV": [230.1, -10.0, 17.2],
                "Radio": [37.8, 39.3, 45.9],
                "Newspaper": [69.2, 45.1, 69.3],
                "Sales": [22.1, 10.4, -5.0],
            }
        )
        neg_df.to_csv(neg_csv_path, index=False)

        # Rows with negative values should be filtered out
        df = load_and_clean_data(neg_csv_path)
        self.assertEqual(len(df), 1)  # Only the first row is completely non-negative

    def test_split_features_target(self):
        df = load_and_clean_data(self.valid_csv_path)
        X, y = split_features_target(df)

        self.assertEqual(list(X.columns), ["tv", "radio", "newspaper"])
        self.assertEqual(y.name, "sales")
        self.assertEqual(len(X), 3)
        self.assertEqual(len(y), 3)


if __name__ == "__main__":
    unittest.main()
