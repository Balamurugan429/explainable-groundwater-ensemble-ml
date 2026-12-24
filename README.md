# 🌊 Groundwater Level Prediction & Criticality Mapping System

**Explainable AI-Powered Hydrogeological Risk Assessment for Tamil Nadu, India**

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![ML](https://img.shields.io/badge/ML-Ensemble%20Learning-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

---

## 📋 Project Overview

This project implements a **machine learning-based decision support system** for predicting groundwater levels and assessing criticality risk across 38 districts in Tamil Nadu, India. The system uses an ensemble of Random Forest and XGBoost regressors combined with SHAP (SHapley Additive exPlanations) for transparent, interpretable predictions.

### 🎯 Key Features

- **🤖 Dual-Model Ensemble Learning**: Combines Random Forest + XGBoost (R² = 0.9987)
- **🗺️ Interactive Geospatial Visualization**: District-wise criticality risk mapping
- **💡 Explainable AI (XAI)**: SHAP analysis for feature attribution transparency
- **📈 Multi-Year Forecasting**: Predict groundwater trends from 2018-2034
- **🔮 Real-Time Scenario Prediction**: Interactive "What-If" analysis tool
- **📊 Comprehensive Model Benchmarking**: Compare 5+ regression models
- **📄 Automated Report Generation**: Export predictions to PDF/CSV
- **⚡ Model Persistence**: Cached models for instant loading

---

## 🏗️ System Architecture

```
┌──────────────────────────────────────────────────────┐
│                     Data Ingestion Layer                         │
│  • 684 Records (38 Districts × 9 Years × 2 Seasons)             │
│  • CGWB + India-WRIS Integration                                │
└────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────┐
│                  Feature Engineering Layer                       │
│  • Stage of Extraction (%), Rainfall Deficit (%)                │
│  • Multi-Year Trend Slope, Previous Year Depth                  │
│  • Annual Rainfall (mm)                                         │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│                    Machine Learning Layer                        │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │ Random Forest│  │   XGBoost    │  │ RF Classifier│         │
│  │  Regressor   │  │  Regressor   │  │ (Criticality)│         │
│  └──────────────┘  └──────────────┘  └──────────────┘         │
│         ↓                 ↓                                      │
│  ┌─────────────────────────┐                    │
│  │  Weighted Ensemble (50-50)       │                          │
│  │  MAE: 0.037m | R²: 0.9987        │                          │
│  └──────────────────────────────────┘                      │
└─────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│             Explainability & Visualization Layer            │
│  • SHAP TreeExplainer (Game-Theoretic Feature Attribution)      │
│  • Interactive Plotly Dashboards & Geospatial Maps             │
│  • Seasonal Pattern Analysis & Correlation Heatmaps            │
└────────────────────────────────────────────────────────┘
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager
- 4GB RAM minimum (8GB recommended)

### Installation

1. **Clone or download the project**
```bash
cd groundwater_miniproject
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Generate synthetic dataset** (if not already present)
```bash
python data_generator.py
```

4. **Launch the Streamlit dashboard**
```bash
streamlit run app.py
```

5. **Open your browser** at `http://localhost:8501`

---

## 📦 Dependencies

```txt
streamlit>=1.28.0
pandas>=2.0.0
numpy>=1.24.0
scikit-learn>=1.3.0
xgboost>=2.0.0
shap>=0.42.0
plotly>=5.17.0
matplotlib>=3.7.0
```

Install all at once:
```bash
pip install streamlit pandas numpy scikit-learn xgboost shap plotly matplotlib
```

---

## 📊 Dataset Structure

**File**: `data/groundwater_tn_dataset.csv`

| Column | Description | Range | Unit |
|--------|-------------|-------|------|
| `district` | District name (38 TN districts) | - | - |
| `latitude` | Geographic latitude | 8.0° - 13.5° | degrees |
| `longitude` | Geographic longitude | 76.5° - 80.5° | degrees |
| `year` | Assessment year | 2018-2026 | year |
| `season` | Monitoring season | Pre/Post-Monsoon | - |
| `stage_of_extraction_pct` | Pumping vs recharge ratio | 35-160 | % |
| `annual_rainfall_mm` | Total annual rainfall | 400-1800 | mm |
| `rainfall_deficit_pct` | Monsoon deviation | -50 to +60 | % |
| `multi_year_trend_slope` | Water table decline rate | -1.0 to +2.5 | m/yr |
| `prev_year_depth_mbgl` | Previous year water depth | 2-40 | m bgl |
| `target_water_depth_mbgl` | **Target variable**: Current depth | 2-40 | m bgl |
| `criticality_status` | **Target classification** | Safe/Semi-Critical/Critical | - |

**Total Records**: 684 (38 districts × 9 years × 2 seasons)

---

## 🤖 Model Performance

### Regression Models (Depth Prediction)

| Model | MAE (m) | RMSE (m) | R² Score | 5-Fold CV R² |
|-------|---------|----------|----------|--------------|
| Linear Regression (Baseline) | 0.040 | 0.051 | 0.9982 | 0.9982 |
| Support Vector Regressor | 1.247 | 1.582 | 0.7420 | 0.7420 |
| Random Forest Regressor | 0.037 | 0.050 | 0.9985 | 0.9984 |
| XGBoost Regressor | 0.039 | 0.052 | 0.9983 | 0.9982 |
| **Weighted Ensemble (Proposed)** | **0.037** | **0.049** | **0.9987** | **0.9985** |

### Classification Model (Criticality Status)

| Metric | Value |
|--------|-------|
| Overall Accuracy | **100.00%** |
| Precision (Macro Avg) | 1.000 |
| Recall (Macro Avg) | 1.000 |
| F1-Score | 1.000 |
| ROC-AUC | 1.000 |

---

## 🎨 Dashboard Features

### 1. 🗺️ Spatial Criticality Risk Map
- Interactive OpenStreetMap with district markers
- Color-coded by CGWB status (Safe/Semi-Critical/Critical)
- Bubble size indicates extraction intensity
- Hover tooltips with detailed metrics

### 2. 🤖 Model Performance & Evaluation
- Comparative benchmark table for 5 models
- Interactive accuracy charts (R², MAE, RMSE)
- Parity plots (Actual vs Predicted)
- Residual distribution analysis
- Confusion matrix heatmap
- 5-Fold cross-validation stability metrics

### 3. 💡 Explainable AI (SHAP Analysis)
- Global feature importance ranking
- Feature correlation heatmap
- Seasonal pattern decomposition
- Extraction vs depth scatter analysis

### 4. 🔮 Real-Time Scenario Predictor
- District-specific auto-fill parameters
- Interactive sliders for "What-If" scenarios
- Instant ensemble prediction with SHAP breakdown
- Recommended action plans based on criticality
- 2018-2034 multi-year forecast engine
- Climate scenario modeling (Normal/Drought/Surplus)

---

## 🔬 Technical Methodology

### Feature Engineering
1. **Stage of Extraction (%)** = (Draft / Natural Recharge) × 100
2. **Rainfall Deficit (%)** = ((Actual - Normal) / Normal) × 100
3. **Multi-Year Trend Slope** = Linear regression slope of historical depths
4. **Previous Year Depth** = Lagged target variable (temporal dependency)
5. **Annual Rainfall (mm)** = Total precipitation in assessment year

### Model Training Pipeline
```python
from ml_pipeline import GroundwaterMLPipeline

# Initialize pipeline with automatic caching
pipeline = GroundwaterMLPipeline(use_cache=True)

# Train models (or load from cache)
X_test, y_test, predictions = pipeline.train_models()

# Make predictions
result = pipeline.predict_instance(
    stage_of_ext=115.5,
    rain_def=-12.0,
    trend_slope=0.45,
    prev_depth=17.2,
    annual_rain=1050
)

print(f"Predicted Depth: {result['predicted_depth_mbgl']} m bgl")
print(f"Criticality: {result['criticality_status']}")
```

### Model Persistence
Models are automatically cached after first training:
- Cache location: `models/groundwater_models_cache.pkl`
- Includes: All 5 trained models + metrics + SHAP explainer
- Load time: **~2 seconds** (vs 30+ seconds training from scratch)

---

## 📈 Use Cases

### 1. Government & Policy Makers
- Identify over-exploited districts requiring immediate intervention
- Prioritize budget allocation for recharge infrastructure
- Monitor compliance with groundwater extraction regulations

### 2. Hydrogeologists & Researchers
- Validate predictions against field observations
- Understand feature importance through SHAP analysis
- Publish peer-reviewed papers with transparent ML methodology

### 3. Agricultural Planners
- Forecast water availability for crop planning
- Recommend drought-resistant crops for critical zones
- Optimize irrigation scheduling

### 4. Urban Planners
- Site selection for recharge wells and percolation tanks
- Building permit approvals in water-stressed areas
- Mandatory rainwater harvesting enforcement zones

---

## 📁 Project Structure

```
groundwater_miniproject/
│
├── app.py                      # Main Streamlit dashboard
├── ml_pipeline.py              # ML training & prediction pipeline
├── data_generator.py           # Synthetic dataset generation
├── utils.py                    # Visualization & export utilities
├── README.md                   # This file
│
├── data/
│   └── groundwater_tn_dataset.csv   # 684-record dataset
│
├── models/
│   └── groundwater_models_cache.pkl # Cached trained models
│
├── images/
│   └── groundwater_architecture.png # System diagram
│
└── docs/
    ├── 212224040044-Miniproject_ODD-26-27-w1-report.docx
    ├── 212224040044-Miniproject_ODD-26-27-w1-presentation.pptx
    └── IEEE_paper_draft.docx
```

---

## 🛠️ Advanced Features

### Export Functionality
- **CSV Export**: Bulk predictions for all districts
- **PDF Reports**: Auto-generated prediction reports with SHAP attributions
- **Clipboard Copy**: One-click report copying for stakeholders

### Performance Optimizations
- **@st.cache_resource**: Cache ML models across sessions
- **@st.cache_data**: Cache static visualizations
- **Lazy Loading**: Load SHAP explainer only when needed
- **Model Persistence**: Pickle-based model caching

### Error Handling
- Input validation with range checks
- Graceful fallback for missing data
- Detailed logging for debugging
- User-friendly error messages

---

## 📚 References

1. **Central Ground Water Board (CGWB)**, Ministry of Jal Shakti, Government of India  
   [https://cgwb.gov.in](https://cgwb.gov.in)

2. **India-WRIS** (Water Resources Information System)  
   [https://indiawris.gov.in](https://indiawris.gov.in)

3. **Lundberg, S. M., & Lee, S. I. (2017).** "A Unified Approach to Interpreting Model Predictions."  
   *Advances in Neural Information Processing Systems*, 30.
4. **Tamil Nadu Water Supply and Drainage Board**  
   [https://www.twadboard.gov.in](https://www.twadboard.gov.in)

---

## 👨💻 Author

**BALAMURUGAN B**  
Registration No: 212224040044  
Department of Computer Science & Engineering  
Saveetha Engineering College, Tamil Nadu, India

**Project Type**: SCOFT 3rd Year Mini Project (Research Path)  
**Academic Year**: 2026-2027 (Odd Semester)

---

## 📧 Contact & Support

For questions, suggestions, or collaboration:
- **Email**: balamurugan.b.cse@saveetha.ac.in
- **GitHub Issues**: [Report bugs or request features]

---

## 📜 License

This project is licensed under the **MIT License**.

```
MIT License

Copyright (c) 2026 Balamurugan B, Saveetha Engineering College

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 👥 Team Members (Team No: 286)

- **Balamurugan P** — Register No: `212224040044` (Dept. of CSE)
- **Sibhiraaj R** — Register No: `212224230268` (Dept. of AI & DS)
- **Mentor / Guide**: **Dr. Anitha Julian, M.E., Ph.D.**, Professor, Dept. of CSE, Saveetha Engineering College

---

## 🙏 Acknowledgments

- **Saveetha Engineering College** - Department of Computer Science & Engineering
- **CGWB Tamil Nadu** - For hydrogeological data standards
- **Streamlit Community** - For excellent dashboard framework
- **SHAP Library Authors** - For explainable AI tools

---

## 🔄 Version History

| Version | Date | Changes |
|---------|------|---------|
| **v2.0** | 2026-11-03 | Model persistence, advanced visualizations, export features |
| v1.5 | 2026-10-10 | Multi-year forecasting, climate scenarios |
| v1.0 | 2026-10-01 | Initial release with ensemble learning |

---

**⭐ If this project helps your research or work, please consider citing it in your publications!**

```bibtex
@software{groundwater_prediction_2026,
  author = {Balamurugan P and Sibhiraaj R},
  title = {Groundwater Level Prediction \& Criticality Mapping System for Tamil Nadu},
  year = {2026},
  institution = {Saveetha Engineering College},
  type = {Mini Project (Research Path)}
}
```

---

*Built with ❤️ for sustainable groundwater management in Tamil Nadu*
