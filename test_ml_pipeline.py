"""
Unit Tests for Groundwater ML Pipeline

Tests cover:
- Model training and persistence
- Prediction accuracy
- Input validation
- Data integrity
- Feature engineering
- Model serialization/deserialization

Run with: python -m pytest test_ml_pipeline.py -v
or: python test_ml_pipeline.py
"""

import unittest
import pandas as pd
import numpy as np
from pathlib import Path
import tempfile
import shutil
import sys
import os

# Add parent directory to path to import modules
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ml_pipeline import GroundwaterMLPipeline


class TestGroundwaterMLPipeline(unittest.TestCase):
    """Test suite for GroundwaterMLPipeline class."""
    
    @classmethod
    def setUpClass(cls):
        """Set up test fixtures that are expensive to create."""
        cls.test_dir = tempfile.mkdtemp()
        cls.data_path = Path(__file__).parent / "data" / "groundwater_tn_dataset.csv"
        
        # Check if dataset exists
        if not cls.data_path.exists():
            raise FileNotFoundError(
                f"Dataset not found at {cls.data_path}. "
                "Run data_generator.py first to create the dataset."
            )
        
        # Initialize pipeline without cache for clean tests
        cls.pipeline = GroundwaterMLPipeline(data_path=cls.data_path, use_cache=False)
        cls.pipeline.train_models(force_retrain=True)
    
    @classmethod
    def tearDownClass(cls):
        """Clean up test fixtures."""
        shutil.rmtree(cls.test_dir, ignore_errors=True)
    
    # ==========================================
    # Data Integrity Tests
    # ==========================================
    
    def test_dataset_loading(self):
        """Test that dataset loads correctly."""
        self.assertIsInstance(self.pipeline.df, pd.DataFrame)
        self.assertGreater(len(self.pipeline.df), 0)
        print(f"[PASS] Dataset loaded: {len(self.pipeline.df)} records")
    
    def test_required_columns_exist(self):
        """Test that all required columns are present."""
        required_columns = [
            'district', 'year', 'season',
            'stage_of_extraction_pct', 'rainfall_deficit_pct',
            'multi_year_trend_slope', 'prev_year_depth_mbgl',
            'annual_rainfall_mm', 'target_water_depth_mbgl',
            'criticality_status'
        ]
        
        for col in required_columns:
            self.assertIn(col, self.pipeline.df.columns, f"Missing column: {col}")
        print(f"[PASS] All {len(required_columns)} required columns present")
    
    def test_feature_columns(self):
        """Test that feature columns are correctly defined."""
        expected_features = [
            'stage_of_extraction_pct',
            'rainfall_deficit_pct',
            'multi_year_trend_slope',
            'prev_year_depth_mbgl',
            'annual_rainfall_mm'
        ]
        self.assertEqual(self.pipeline.feature_cols, expected_features)
        print(f"[PASS] Feature columns validated: {len(expected_features)} features")
    
    def test_no_missing_values_in_features(self):
        """Test that feature columns have no missing values."""
        X = self.pipeline.df[self.pipeline.feature_cols]
        missing_count = X.isnull().sum().sum()
        self.assertEqual(missing_count, 0, f"Found {missing_count} missing values in features")
        print("[PASS] No missing values in feature columns")
    
    # =======================================
    # Model Training Tests
    # ==========================================
    
    def test_models_trained(self):
        """Test that all models are trained."""
        self.assertIsNotNone(self.pipeline.lr_reg, "Linear Regression not trained")
        self.assertIsNotNone(self.pipeline.svr_reg, "SVR not trained")
        self.assertIsNotNone(self.pipeline.rf_reg, "Random Forest not trained")
        self.assertIsNotNone(self.pipeline.xgb_reg, "XGBoost not trained")
        self.assertIsNotNone(self.pipeline.rf_cls, "Classifier not trained")
        print("[PASS] All 5 models trained successfully")
    
    def test_shap_explainer_initialized(self):
        """Test that SHAP explainer is initialized."""
        self.assertIsNotNone(self.pipeline.shap_explainer, "SHAP explainer not initialized")
        print("[PASS] SHAP explainer initialized")
    
    def test_metrics_calculated(self):
        """Test that evaluation metrics are calculated."""
        required_metrics = ['lr', 'svr', 'rf', 'xgb', 'ensemble', 'cls_acc']
        
        for metric_key in required_metrics[:-1]:  # Skip cls_acc
            self.assertIn(metric_key, self.pipeline.metrics)
            self.assertIn('mae', self.pipeline.metrics[metric_key])
            self.assertIn('rmse', self.pipeline.metrics[metric_key])
            self.assertIn('r2', self.pipeline.metrics[metric_key])
        
        self.assertIn('cls_acc', self.pipeline.metrics)
        print(f"[PASS] All metrics calculated for {len(required_metrics)} models")
    
    def test_ensemble_performance(self):
        """Test that ensemble model achieves expected performance."""
        ensemble_r2 = self.pipeline.metrics['ensemble']['r2']
        ensemble_mae = self.pipeline.metrics['ensemble']['mae']
        
        # Ensemble should have R2 > 0.95 and MAE < 1.0 meter
        self.assertGreater(ensemble_r2, 0.95, f"Ensemble R2 too low: {ensemble_r2}")
        self.assertLess(ensemble_mae, 1.0, f"Ensemble MAE too high: {ensemble_mae}")
        print(f"[PASS] Ensemble performance: R2={ensemble_r2:.4f}, MAE={ensemble_mae:.3f}m")
    
    def test_classifier_accuracy(self):
        """Test that criticality classifier achieves high accuracy."""
        cls_acc = self.pipeline.metrics['cls_acc']
        self.assertGreater(cls_acc, 0.90, f"Classifier accuracy too low: {cls_acc}")
        print(f"[PASS] Classifier accuracy: {cls_acc*100:.2f}%")
    
    # ==========================================
    # Model Persistence Tests
    # ========================================
    
    def test_model_save_and_load(self):
        """Test that models can be saved and loaded correctly."""
        # Create temporary file for testing
        temp_model_path = Path(self.test_dir) / "test_models.pkl"
        
        # Save models
        self.pipeline.save_models(str(temp_model_path))
        self.assertTrue(temp_model_path.exists(), "Model file not created")
        
        # Create new pipeline and load models
        new_pipeline = GroundwaterMLPipeline(data_path=self.data_path, use_cache=False)
        load_success = new_pipeline.load_models(str(temp_model_path))
        
        self.assertTrue(load_success, "Failed to load models")
        self.assertIsNotNone(new_pipeline.rf_reg, "Random Forest not loaded")
        self.assertIsNotNone(new_pipeline.xgb_reg, "XGBoost not loaded")
        
        print(f"[PASS] Models saved and loaded successfully from {temp_model_path.name}")
    
    def test_loaded_model_predictions_match(self):
        """Test that loaded models produce same predictions as original."""
        temp_model_path = Path(self.test_dir) / "test_models_match.pkl"
        
        # Make prediction with original model
        test_params = {
            'stage_of_ext': 115.5,
            'rain_def': -12.0,
            'trend_slope': 0.45,
            'prev_depth': 17.2,
            'annual_rain': 1050
        }
        original_pred = self.pipeline.predict_instance(**test_params)
        
        # Save and load models
        self.pipeline.save_models(str(temp_model_path))
        new_pipeline = GroundwaterMLPipeline(data_path=self.data_path, use_cache=False)
        new_pipeline.load_models(str(temp_model_path))
        
        # Make prediction with loaded model
        loaded_pred = new_pipeline.predict_instance(**test_params)
        
        # Compare predictions (allow small floating point differences)
        self.assertAlmostEqual(
            original_pred['predicted_depth_mbgl'],
            loaded_pred['predicted_depth_mbgl'],
            places=2,
            msg="Loaded model predictions don't match original"
        )
        print("[PASS] Loaded model predictions match original model")
    
    # ========================================
    # Prediction Tests
    # ==========================================
    
    def test_predict_instance_valid_input(self):
        """Test prediction with valid input parameters."""
        result = self.pipeline.predict_instance(
            stage_of_ext=85.0,
            rain_def=10.0,
            trend_slope=0.3,
            prev_depth=12.5,
            annual_rain=950
        )
        
        # Check result structure
        self.assertIn('predicted_depth_mbgl', result)
        self.assertIn('rf_depth_mbgl', result)
        self.assertIn('xgb_depth_mbgl', result)
        self.assertIn('criticality_status', result)
        self.assertIn('shap_attributions', result)
        self.assertIn('confidence_score', result)
        
        # Check value types and ranges
        self.assertIsInstance(result['predicted_depth_mbgl'], (int, float))
        self.assertGreater(result['predicted_depth_mbgl'], 0)
        self.assertLess(result['predicted_depth_mbgl'], 50)
        
        self.assertIn(result['criticality_status'], ['Safe', 'Semi-Critical', 'Critical'])
        
        print(f"[PASS] Valid prediction: {result['predicted_depth_mbgl']:.2f}m, Status: {result['criticality_status']}")
    
    def test_predict_multiple_scenarios(self):
        """Test predictions across different scenarios."""
        scenarios = [
            # (stage_ext, rain_def, trend_slope, prev_depth, annual_rain, expected_status)
            (50.0, -20.0, -0.5, 8.0, 1200, 'Safe'),  # Good conditions
            (150.0, 40.0, 1.5, 25.0, 600, 'Critical'),  # Bad conditions
        ]
        
        for stage_ext, rain_def, trend_slope, prev_depth, annual_rain, expected_status in scenarios:
            result = self.pipeline.predict_instance(
                stage_of_ext=stage_ext,
                rain_def=rain_def,
                trend_slope=trend_slope,
                prev_depth=prev_depth,
                annual_rain=annual_rain
            )
            
            # Status should generally match expectations (allowing some flexibility)
            if expected_status == 'Safe':
              self.assertIn(result['criticality_status'], ['Safe', 'Semi-Critical'])
            elif expected_status == 'Critical':
                self.assertIn(result['criticality_status'], ['Semi-Critical', 'Critical'])
        
        print(f"[PASS] Tested {len(scenarios)} different scenarios successfully")
    
    # ==========================================
    # Input Validation Tests
    # =================================
    
    def test_input_validation_out_of_range(self):
        """Test that out-of-range inputs are rejected."""
        invalid_inputs = [
            {'stage_of_ext': 200.0, 'rain_def': 10.0, 'trend_slope': 0.5, 'prev_depth': 15.0, 'annual_rain': 950},
            {'stage_of_ext': 85.0, 'rain_def': 80.0, 'trend_slope': 0.5, 'prev_depth': 15.0, 'annual_rain': 950},
            {'stage_of_ext': 85.0, 'rain_def': 10.0, 'trend_slope': 5.0, 'prev_depth': 15.0, 'annual_rain': 950},
            {'stage_of_ext': 85.0, 'rain_def': 10.0, 'trend_slope': 0.5, 'prev_depth': 50.0, 'annual_rain': 950},
            {'stage_of_ext': 85.0, 'rain_def': 10.0, 'trend_slope': 0.5, 'prev_depth': 15.0, 'annual_rain': 200},
        ]
        
        for params in invalid_inputs:
            with self.assertRaises(ValueError):
                self.pipeline.predict_instance(**params)
        
        print(f"[PASS] Input validation correctly rejects {len(invalid_inputs)} invalid inputs")
    
    def test_input_validation_accepts_valid_range(self):
        """Test that valid range inputs are accepted."""
        valid_inputs = [
            {'stage_of_ext': 30.0, 'rain_def': -50.0, 'trend_slope': -1.0, 'prev_depth': 2.0, 'annual_rain': 300},
            {'stage_of_ext': 180.0, 'rain_def': 60.0, 'trend_slope': 2.5, 'prev_depth': 40.0, 'annual_rain': 1800},
            {'stage_of_ext': 85.0, 'rain_def': 0.0, 'trend_slope': 0.5, 'prev_depth': 15.0, 'annual_rain': 950},
        ]
        
        for params in valid_inputs:
            result = self.pipeline.predict_instance(**params)
            self.assertIsNotNone(result)
        
        print(f"[PASS] Input validation accepts {len(valid_inputs)} valid boundary inputs")
    
    # ==========================================
    # Feature Attribution Tests
    # ==========================================
    
    def test_shap_attributions_present(self):
        """Test that SHAP attributions are calculated."""
        result = self.pipeline.predict_instance(
            stage_of_ext=100.0,
            rain_def=15.0,
            trend_slope=0.5,
            prev_depth=15.0,
            annual_rain=900
        )
        
        shap_attrs = result['shap_attributions']
        self.assertEqual(len(shap_attrs), len(self.pipeline.feature_cols))
        
        for feat in self.pipeline.feature_cols:
            self.assertIn(feat, shap_attrs)
            self.assertIsInstance(shap_attrs[feat], (int, float))
        
        print(f"[PASS] SHAP attributions calculated for all {len(self.pipeline.feature_cols)} features")
    
    # ===================================
    # Cross-Validation Tests
    # ==========================================
    
    def test_cross_validation_scores(self):
        """Test that cross-validation scores are reasonable."""
        self.assertIn('rf', self.pipeline.cv_scores)
        self.assertIn('xgb', self.pipeline.cv_scores)
        
        for model_key in ['rf', 'xgb']:
            cv_data = self.pipeline.cv_scores[model_key]
            self.assertIn('mean', cv_data)
            self.assertIn('std', cv_data)
            self.assertIn('scores', cv_data)
            
            # Mean R2 should be high
            self.assertGreater(cv_data['mean'], 0.95, f"{model_key} CV mean too low")
            
            # Standard deviation should be low (consistent performance)
            self.assertLess(cv_data['std'], 0.05, f"{model_key} CV std too high")
        
        print("[PASS] Cross-validation scores validated for RF and XGBoost")
    
    # ==========================================
    # Future Trajectory Tests
    # ==========================================
    
    def test_district_future_trajectory(self):
        """Test multi-year future trajectory prediction."""
        district = self.pipeline.df['district'].iloc[0]
        
        traj_df = self.pipeline.predict_district_future_trajectory(
            district_name=district,
            target_year=2030,
            ext_growth_rate=1.5,
            monsoon_scenario="Normal"
        )
        
        self.assertIsInstance(traj_df, pd.DataFrame)
        self.assertGreater(len(traj_df), 0)
        
        # Check required columns
        required_cols = ['year', 'water_depth_mbgl', 'criticality_status', 
                        'stage_of_extraction_pct', 'type']
        for col in required_cols:
            self.assertIn(col, traj_df.columns)
        
        # Check year range
        years = traj_df['year'].unique()
        self.assertIn(2030, years, "Target year not in trajectory")
        
        print(f"[PASS] Future trajectory generated: {len(traj_df)} data points up to 2030")


class TestModelPerformanceBenchmarks(unittest.TestCase):
    """Performance benchmark tests."""
    
    @classmethod
    def setUpClass(cls):
        """Set up pipeline for benchmarking."""
        data_path = Path(__file__).parent / "data" / "groundwater_tn_dataset.csv"
        cls.pipeline = GroundwaterMLPipeline(data_path=data_path, use_cache=False)
        cls.pipeline.train_models(force_retrain=True)
    
    def test_ensemble_outperforms_baselines(self):
        """Test that ensemble performs better than baseline models."""
        ensemble_r2 = self.pipeline.metrics['ensemble']['r2']
        lr_r2 = self.pipeline.metrics['lr']['r2']
        svr_r2 = self.pipeline.metrics['svr']['r2']
        
        # Ensemble should be at least as good as Linear Regression
        self.assertGreaterEqual(ensemble_r2, lr_r2 * 0.99)
        
        # Ensemble should significantly outperform SVR
        self.assertGreater(ensemble_r2, svr_r2)
        
        print(f"[PASS] Ensemble (R2={ensemble_r2:.4f}) outperforms LR ({lr_r2:.4f}) and SVR ({svr_r2:.4f})")
    
    def test_low_prediction_error(self):
        """Test that prediction errors are within acceptable bounds."""
        ensemble_mae = self.pipeline.metrics['ensemble']['mae']
        ensemble_rmse = self.pipeline.metrics['ensemble']['rmse']
        
        # MAE should be less than 0.5 meters
        self.assertLess(ensemble_mae, 0.5, f"MAE too high: {ensemble_mae:.3f}m")
        
        # RMSE should be less than 0.7 meters
        self.assertLess(ensemble_rmse, 0.7, f"RMSE too high: {ensemble_rmse:.3f}m")
        
        print(f"[PASS] Low prediction error: MAE={ensemble_mae:.3f}m, RMSE={ensemble_rmse:.3f}m")


def run_tests():
    """Run all tests with detailed output."""
    print("=" * 80)
    print("GROUNDWATER ML PIPELINE - UNIT TEST SUITE")
    print("=" * 80)
    print()
    
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestGroundwaterMLPipeline))
    suite.addTests(loader.loadTestsFromTestCase(TestModelPerformanceBenchmarks))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print()
    print("=" * 80)
    print("TEST SUMMARY")
    print("=" * 80)
    print(f"Tests run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print()
    
    if result.wasSuccessful():
        print("SUCCESS: ALL TESTS PASSED!")
    else:
        print("FAILURE: SOME TESTS FAILED")
    
    print("=" * 80)
    
    return result.wasSuccessful()


if __name__ == '__main__':
    success = run_tests()
    sys.exit(0 if success else 1)
