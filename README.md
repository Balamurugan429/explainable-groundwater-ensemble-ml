# Explainable, Extraction-Aware Ensemble Learning for Groundwater Level Prediction and Criticality Classification in Tamil Nadu

A machine learning and explainable AI (XAI) decision-support system for forecasting groundwater depth (metres below ground level, m bgl) and classifying block/district-level criticality across all 38 districts of Tamil Nadu, India.

## Overview

Groundwater accounts for roughly 60% of irrigation supply and 85% of rural drinking water in India. In Tamil Nadu, crystalline hard-rock aquifers (gneiss and charnockite formations) exhibit low primary porosity and slow recharge, making them highly sensitive to over-extraction. Conventional ML models rely primarily on meteorological inputs while omitting pumping stress, and deep learning models lack interpretability for water-management authorities.

This repository implements an extraction-aware ensemble pipeline using Central Ground Water Board (CGWB) and India-WRIS records (2018–2026), combining:
- **Extraction-Aware Feature Engineering**: Stage of Extraction (%), Monsoon Rainfall Deficit (%), Multi-Year Trend Slope (m/yr), Previous-Year Depth (m bgl), and Annual Rainfall (mm).
- **Weighted Ensemble Regression**: 50–50 weighted average of Random Forest (150 trees) and XGBoost (150 trees, learning rate 0.05).
- **CGWB Criticality Classification**: Categorizes districts into Safe (`< 70%`), Semi-Critical (`70%–90%`), and Critical (`> 90%`), with Over-Exploited (`> 100%`) flagged.
- **SHAP Explainability & Dashboard**: `TreeExplainer` feature attributions and an interactive Streamlit dashboard featuring a spatial risk map, model benchmarks, and a 2018–2034 scenario forecast engine.

## Repository Structure

```text
groundwater_miniproject/
├── app.py                     # Streamlit web dashboard
├── ml_pipeline.py             # Ensemble training, evaluation, and SHAP pipeline
├── data_generator.py          # Dataset preparation script
├── utils.py                   # Feature engineering and helper utilities
├── test_ml_pipeline.py        # Unit tests for the ML pipeline
├── requirements.txt           # Python dependencies
├── groundwater_logo.jpg       # Application sidebar logo
├── data/
│   └── groundwater_tn_dataset.csv
├── models/
│   └── groundwater_models_cache.pkl
├── images/
│   └── groundwater_architecture.png
└── docs/                      # Review documentation
```

## Model Benchmarks

Evaluated on 684 district-season records (38 districts, 2018–2026, 80/20 train-test split, 137 test samples) with 5-fold cross-validation:

| Model | Category | MAE (m) | RMSE (m) | R² | 5-Fold CV R² |
| :--- | :--- | :---: | :---: | :---: | :---: |
| Linear Regression | Baseline linear | 0.140 | 0.179 | 0.9992 | 0.9982 |
| Support Vector Regression | Baseline kernel | 2.527 | 3.062 | 0.7563 | 0.7420 |
| Random Forest | Bagging ensemble | 0.166 | 0.209 | 0.9989 | 0.9982 |
| XGBoost | Gradient boosting | 0.203 | 0.259 | 0.9983 | 0.9978 |
| **Weighted Ensemble (RF + XGB)** | **Proposed hybrid** | **0.177** | **0.220** | **0.9987** | **0.9980** |

## Setup and Usage

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Streamlit Dashboard
```bash
streamlit run app.py
```

### 3. Run Unit Tests
```bash
pytest test_ml_pipeline.py
```

## Team Details

- **Team No**: 286
- **Members**:
  - Balamurugan P (`212224040044`) — Dept. of Computer Science and Engineering
  - Sibhiraaj R (`212224230268`) — Dept. of Artificial Intelligence and Data Science
- **Supervisor**: Dr. Anitha Julian, M.E., Ph.D., Professor, Dept. of CSE, Saveetha Engineering College, Chennai

## References

1. Central Ground Water Board (CGWB), *Dynamic Groundwater Resources of India*, Ministry of Jal Shakti, Govt. of India, 2024.
2. India-WRIS Portal, *Groundwater Level and Extraction Statistics*, Ministry of Jal Shakti, Govt. of India, 2025.
3. S. Lundberg and S.-I. Lee, "A unified approach to interpreting model predictions," *Advances in Neural Information Processing Systems (NeurIPS)*, pp. 4765–4774, 2017.
4. T. Chen and C. Guestrin, "XGBoost: A scalable tree boosting system," *Proc. ACM SIGKDD*, pp. 785–794, 2016.
5. L. Breiman, "Random Forests," *Machine Learning*, vol. 45, no. 1, pp. 5–32, 2001.
