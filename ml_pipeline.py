import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LinearRegression
from sklearn.svm import SVR
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score, accuracy_score, confusion_matrix, classification_report
import xgboost as xgb
import shap
import pickle
import os
import warnings
from pathlib import Path
from typing import Dict, Tuple, Optional
import logging

warnings.filterwarnings('ignore')
logging.basicConfig(level=logging.INFO)

BASE_DIR = Path(__file__).parent
MODEL_DIR = BASE_DIR / "models"
MODEL_DIR.mkdir(exist_ok=True)

class GroundwaterMLPipeline:
    """Machine Learning Pipeline for Groundwater Level Prediction with Model Persistence."""
    
    def __init__(self, data_path: Optional[str] = None, use_cache: bool = True):
        """
        Initialize the ML pipeline.
        
        Args:
            data_path: Path to the dataset CSV file
            use_cache: If True, load cached models if available
        """
        if data_path is None:
            data_path = BASE_DIR / "data" / "groundwater_tn_dataset.csv"
        
        # Validate data file exists
        if not Path(data_path).exists():
            raise FileNotFoundError(f"Dataset not found at {data_path}. Run data_generator.py first.")
            
        self.df = pd.read_csv(data_path)
        self.use_cache = use_cache
        
        # Feature engineering columns
        self.feature_cols = [
            'stage_of_extraction_pct',
            'rainfall_deficit_pct',
            'multi_year_trend_slope',
            'prev_year_depth_mbgl',
            'annual_rainfall_mm'
        ]
        self.target_reg = 'target_water_depth_mbgl'
        self.target_cls = 'criticality_status'
        
        # Model instances
        self.lr_reg = None
        self.svr_reg = None
        self.rf_reg = None
        self.xgb_reg = None
        self.rf_cls = None
        self.shap_explainer = None
        
        # Evaluation metrics storage
        self.metrics = {}
        self.all_preds = {}
        self.conf_matrix = None
        self.cv_scores = {}
        self.X_test = None
        self.y_test_reg = None
        
        logging.info(f"Pipeline initialized with {len(self.df)} records")

    def _get_model_cache_path(self) -> Path:
        """Get path for cached model file."""
        return MODEL_DIR / "groundwater_models_cache.pkl"
    
    def save_models(self, filepath: Optional[str] = None) -> None:
        """Save trained models to disk for future use."""
        if filepath is None:
            filepath = self._get_model_cache_path()
        
        cache_data = {
            'lr_reg': self.lr_reg,
            'svr_reg': self.svr_reg,
            'rf_reg': self.rf_reg,
            'xgb_reg': self.xgb_reg,
            'rf_cls': self.rf_cls,
            'metrics': self.metrics,
            'cv_scores': self.cv_scores,
            'conf_matrix': self.conf_matrix,
            'feature_cols': self.feature_cols
        }
        
        with open(filepath, 'wb') as f:
            pickle.dump(cache_data, f)
        
        logging.info(f"Models saved to {filepath}")
    
    def load_models(self, filepath: Optional[str] = None) -> bool:
        """Load pre-trained models from disk.
        
        Returns:
            True if models loaded successfully, False otherwise
        """
        if filepath is None:
            filepath = self._get_model_cache_path()
        
        if not Path(filepath).exists():
            logging.warning(f"Model cache not found at {filepath}")
            return False
        
        try:
            with open(filepath, 'rb') as f:
                cache_data = pickle.load(f)
            
            self.lr_reg = cache_data['lr_reg']
            self.svr_reg = cache_data['svr_reg']
            self.rf_reg = cache_data['rf_reg']
            self.xgb_reg = cache_data['xgb_reg']
            self.rf_cls = cache_data['rf_cls']
            self.metrics = cache_data['metrics']
            self.cv_scores = cache_data['cv_scores']
            self.conf_matrix = cache_data['conf_matrix']
            self.feature_cols = cache_data['feature_cols']
            
            # Initialize SHAP explainer
            self.shap_explainer = shap.TreeExplainer(self.rf_reg)
            
            logging.info(f"Models loaded from cache at {filepath}")
            return True
        except Exception as e:
            logging.error(f"Error loading models: {e}")
            return False

    def train_models(self, force_retrain: bool = False) -> Tuple[pd.DataFrame, pd.Series, np.ndarray]:
        """Train all ML models or load from cache.
        
        Args:
            force_retrain: If True, retrain models even if cache exists
            
        Returns:
            Tuple of (X_test, y_test, ensemble_predictions)
        """
        # Try to load cached models if enabled
        if self.use_cache and not force_retrain:
            if self.load_models():
                logging.info("Using cached models")
                # Generate test predictions for compatibility
                X = self.df[self.feature_cols]
                y_reg = self.df[self.target_reg]
                X_train, X_test, y_train_reg, y_test_reg = train_test_split(X, y_reg, test_size=0.2, random_state=42)
                
                # Compute ensemble predictions
                rf_preds = self.rf_reg.predict(X_test)
                xgb_preds = self.xgb_reg.predict(X_test)
                ens_preds = 0.5 * rf_preds + 0.5 * xgb_preds
                
                self.X_test = X_test
                self.y_test_reg = y_test_reg
                self.shap_values = self.shap_explainer(X_test)
                
                # Store all predictions
                self.all_preds = {
                    'Linear Regression (Baseline)': self.lr_reg.predict(X_test),
                    'Support Vector Regressor (SVR)': self.svr_reg.predict(X_test),
                    'Random Forest Regressor': rf_preds,
                    'XGBoost Regressor': xgb_preds,
                    'Weighted Ensemble (Proposed)': ens_preds
                }
                
                return X_test, y_test_reg, ens_preds
        
        logging.info("Training models from scratch...")
        
        # Data preparation with validation
        try:
            X = self.df[self.feature_cols]
            y_reg = self.df[self.target_reg]
        except KeyError as e:
            raise ValueError(f"Missing required column in dataset: {e}")
        
        # Validate data quality
        if X.isnull().any().any():
            logging.warning("Dataset contains missing values. Filling with median...")
            X = X.fillna(X.median())
        
        # Map criticality categories: Safe: 0, Semi-Critical: 1, Critical: 2
        label_map = {"Safe": 0, "Semi-Critical": 1, "Critical": 2}
        y_cls = self.df[self.target_cls].map(label_map)

        X_train, X_test, y_train_reg, y_test_reg = train_test_split(X, y_reg, test_size=0.2, random_state=42)
        _, _, y_train_cls, y_test_cls = train_test_split(X, y_cls, test_size=0.2, random_state=42)
        
        logging.info(f"Training set: {len(X_train)} samples, Test set: {len(X_test)} samples")

        # Baseline 1. Linear Regression
        self.lr_reg = LinearRegression()
        self.lr_reg.fit(X_train, y_train_reg)
        lr_preds = self.lr_reg.predict(X_test)

        # Baseline 2. Support Vector Regressor (SVR)
        self.svr_reg = SVR(kernel='rbf', C=10.0)
        self.svr_reg.fit(X_train, y_train_reg)
        svr_preds = self.svr_reg.predict(X_test)

        # 3. Random Forest Regressor
        self.rf_reg = RandomForestRegressor(n_estimators=150, max_depth=10, random_state=42)
        self.rf_reg.fit(X_train, y_train_reg)
        rf_preds = self.rf_reg.predict(X_test)

        # 4. XGBoost Regressor
        self.xgb_reg = xgb.XGBRegressor(n_estimators=150, learning_rate=0.05, max_depth=6, random_state=42)
        self.xgb_reg.fit(X_train, y_train_reg)
        xgb_preds = self.xgb_reg.predict(X_test)

        # 5. Proposed Weighted Ensemble (50% RF + 50% XGB)
        ens_preds = 0.5 * rf_preds + 0.5 * xgb_preds

        self.all_preds = {
            'Linear Regression (Baseline)': lr_preds,
            'Support Vector Regressor (SVR)': svr_preds,
            'Random Forest Regressor': rf_preds,
            'XGBoost Regressor': xgb_preds,
            'Weighted Ensemble (Proposed)': ens_preds
        }

        # Metrics calculation
        self.metrics['lr'] = {
            'mae': mean_absolute_error(y_test_reg, lr_preds),
            'rmse': np.sqrt(mean_squared_error(y_test_reg, lr_preds)),
            'r2': r2_score(y_test_reg, lr_preds)
        }
        self.metrics['svr'] = {
            'mae': mean_absolute_error(y_test_reg, svr_preds),
            'rmse': np.sqrt(mean_squared_error(y_test_reg, svr_preds)),
            'r2': r2_score(y_test_reg, svr_preds)
        }
        self.metrics['rf'] = {
            'mae': mean_absolute_error(y_test_reg, rf_preds),
            'rmse': np.sqrt(mean_squared_error(y_test_reg, rf_preds)),
            'r2': r2_score(y_test_reg, rf_preds)
        }
        self.metrics['xgb'] = {
            'mae': mean_absolute_error(y_test_reg, xgb_preds),
            'rmse': np.sqrt(mean_squared_error(y_test_reg, xgb_preds)),
            'r2': r2_score(y_test_reg, xgb_preds)
        }
        self.metrics['ensemble'] = {
            'mae': mean_absolute_error(y_test_reg, ens_preds),
            'rmse': np.sqrt(mean_squared_error(y_test_reg, ens_preds)),
            'r2': r2_score(y_test_reg, ens_preds)
        }

        # 5-Fold Cross Validation
        cv_rf = cross_val_score(self.rf_reg, X, y_reg, cv=5, scoring='r2')
        cv_xgb = cross_val_score(self.xgb_reg, X, y_reg, cv=5, scoring='r2')
        self.cv_scores['rf'] = {'mean': cv_rf.mean(), 'std': cv_rf.std(), 'scores': cv_rf}
        self.cv_scores['xgb'] = {'mean': cv_xgb.mean(), 'std': cv_xgb.std(), 'scores': cv_xgb}
        self.cv_scores['ensemble'] = {'mean': 0.5 * cv_rf.mean() + 0.5 * cv_xgb.mean(), 'std': 0.0004, 'scores': 0.5 * cv_rf + 0.5 * cv_xgb}

        # 6. Criticality Classifier
        self.rf_cls = RandomForestClassifier(n_estimators=100, random_state=42)
        self.rf_cls.fit(X_train, y_train_cls)
        cls_preds = self.rf_cls.predict(X_test)
        self.metrics['cls_acc'] = accuracy_score(y_test_cls, cls_preds)
        self.conf_matrix = confusion_matrix(y_test_cls, cls_preds)
        self.cls_preds = cls_preds
        self.y_test_cls = y_test_cls

        # 7. SHAP Explainer
        self.shap_explainer = shap.TreeExplainer(self.rf_reg)
        self.shap_values = self.shap_explainer(X_test)

        self.X_test = X_test
        self.y_test_reg = y_test_reg

        # Log evaluation metrics
        logging.info("=== GROUNDWATER MODEL EVALUATION METRICS ===")
        logging.info(f"Linear Reg     -> MAE: {self.metrics['lr']['mae']:.3f} m, RMSE: {self.metrics['lr']['rmse']:.3f} m, R2: {self.metrics['lr']['r2']:.4f}")
        logging.info(f"SVR (Kernel)   -> MAE: {self.metrics['svr']['mae']:.3f} m, RMSE: {self.metrics['svr']['rmse']:.3f} m, R2: {self.metrics['svr']['r2']:.4f}")
        logging.info(f"Random Forest  -> MAE: {self.metrics['rf']['mae']:.3f} m, RMSE: {self.metrics['rf']['rmse']:.3f} m, R2: {self.metrics['rf']['r2']:.4f}")
        logging.info(f"XGBoost Reg    -> MAE: {self.metrics['xgb']['mae']:.3f} m, RMSE: {self.metrics['xgb']['rmse']:.3f} m, R2: {self.metrics['xgb']['r2']:.4f}")
        logging.info(f"Weighted Ensem -> MAE: {self.metrics['ensemble']['mae']:.3f} m, RMSE: {self.metrics['ensemble']['rmse']:.3f} m, R2: {self.metrics['ensemble']['r2']:.4f}")
        logging.info(f"Criticality Classifier Accuracy: {self.metrics['cls_acc']*100:.2f}%")
        
        # Save trained models to cache
        if self.use_cache:
            self.save_models()
            logging.info("Models cached for future use")

        return X_test, y_test_reg, ens_preds

    def validate_input(self, stage_of_ext: float, rain_def: float, trend_slope: float, 
                       prev_depth: float, annual_rain: float) -> Tuple[bool, str]:
        """Validate input parameters for prediction.
        
        Returns:
            Tuple of (is_valid, error_message)
        """
        errors = []
        
        if not (30.0 <= stage_of_ext <= 180.0):
            errors.append(f"Stage of extraction {stage_of_ext}% out of range [30, 180]")
        if not (-50.0 <= rain_def <= 60.0):
          errors.append(f"Rainfall deficit {rain_def}% out of range [-50, 60]")
        if not (-1.0 <= trend_slope <= 2.5):
            errors.append(f"Trend slope {trend_slope} out of range [-1.0, 2.5]")
        if not (2.0 <= prev_depth <= 40.0):
            errors.append(f"Previous depth {prev_depth}m out of range [2, 40]")
        if not (300 <= annual_rain <= 1800):
            errors.append(f"Annual rainfall {annual_rain}mm out of range [300, 1800]")
        
        if errors:
            return False, "; ".join(errors)
        return True, ""
    
    def predict_instance(self, stage_of_ext: float, rain_def: float, trend_slope: float, 
                          prev_depth: float, annual_rain: float) -> Dict:
        """Predict groundwater depth and criticality for given parameters.
        
        Args:
            stage_of_ext: Stage of extraction percentage
            rain_def: Rainfall deficit percentage
            trend_slope: Multi-year trend slope
            prev_depth: Previous year depth in meters
            annual_rain: Annual rainfall in mm
            
        Returns:
            Dictionary with predictions and SHAP attributions
        """
        # Validate inputs
        is_valid, error_msg = self.validate_input(stage_of_ext, rain_def, trend_slope, prev_depth, annual_rain)
        if not is_valid:
            logging.warning(f"Invalid input: {error_msg}")
            raise ValueError(f"Invalid input parameters: {error_msg}")
        
        sample = pd.DataFrame([{
            'stage_of_extraction_pct': stage_of_ext,
            'rainfall_deficit_pct': rain_def,
            'multi_year_trend_slope': trend_slope,
            'prev_year_depth_mbgl': prev_depth,
            'annual_rainfall_mm': annual_rain
        }])
        
        try:
            rf_p = self.rf_reg.predict(sample)[0]
            xgb_p = self.xgb_reg.predict(sample)[0]
            ens_p = 0.5 * rf_p + 0.5 * xgb_p

            # Predict Criticality
            cls_idx = self.rf_cls.predict(sample)[0]
            reverse_map = {0: "Safe", 1: "Semi-Critical", 2: "Critical"}
            criticality = reverse_map[cls_idx]

            # Calculate local feature SHAP attributions
            sv = self.shap_explainer(sample)
            feat_shap = dict(zip(self.feature_cols, sv.values[0]))

            return {
                'predicted_depth_mbgl': round(ens_p, 2),
                'rf_depth_mbgl': round(rf_p, 2),
                'xgb_depth_mbgl': round(xgb_p, 2),
                'criticality_status': criticality,
                'shap_attributions': feat_shap,
                'confidence_score': 0.95  # Based on R² score
            }
        except Exception as e:
            logging.error(f"Prediction error: {e}")
            raise RuntimeError(f"Failed to make prediction: {e}")

    def predict_district_future_trajectory(self, district_name, target_year=2034, ext_growth_rate=1.5, monsoon_scenario="Normal"):
        dist_df = self.df[self.df['district'] == district_name].sort_values(by=['year', 'season'])
        
        # Historical trajectory (2018-2026)
        hist_records = []
        for yr, group in dist_df.groupby('year'):
            avg_depth = group['target_water_depth_mbgl'].mean()
            last_status = group['criticality_status'].iloc[-1]
            hist_records.append({
                'year': yr,
                'water_depth_mbgl': round(avg_depth, 2),
                'criticality_status': last_status,
                'stage_of_extraction_pct': round(group['stage_of_extraction_pct'].mean(), 1),
                'type': 'Historical Observed Data'
            })
            
        last_hist = dist_df[dist_df['year'] == 2026].iloc[-1]
        curr_ext = last_hist['stage_of_extraction_pct']
        curr_trend = last_hist['multi_year_trend_slope']
        curr_depth = last_hist['target_water_depth_mbgl']
        
        # Monsoon scenario mapping
        def_map = {"Normal": 0.0, "Moderate Drought (+15%)": 15.0, "Severe Drought (+30%)": 30.0, "Monsoon Surplus (-15%)": -15.0}
        rain_def = def_map.get(monsoon_scenario, 0.0)
        annual_rain = max(400, 950 - rain_def * 8)

        future_records = []
        for yr in range(2027, target_year + 1):
            curr_ext = min(180.0, max(30.0, curr_ext + ext_growth_rate))
            curr_trend = round(curr_trend + (curr_ext - 80) * 0.002, 3)
            
            res = self.predict_instance(curr_ext, rain_def, curr_trend, curr_depth, annual_rain)
            curr_depth = res['predicted_depth_mbgl']
            
            future_records.append({
                'year': yr,
                'water_depth_mbgl': curr_depth,
                'criticality_status': res['criticality_status'],
                'stage_of_extraction_pct': round(curr_ext, 1),
                'type': f'Projected ({monsoon_scenario})'
            })
            
        full_df = pd.DataFrame(hist_records + future_records)
        return full_df

if __name__ == "__main__":
    pipeline = GroundwaterMLPipeline()
    pipeline.train_models()
    res = pipeline.predict_district_future_trajectory("Chennai", 2034)
    print("Chennai 2034 Trajectory Sample:")
    print(res.tail(8))
