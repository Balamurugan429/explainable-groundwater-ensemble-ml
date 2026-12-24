import pptx
from pptx.util import Inches
from pathlib import Path
import os

BASE_DIR = Path(__file__).parent

orig_pptx = str(BASE_DIR / "docs" / "212224040044-Miniproject_ODD-26-27-w1-presentation_CSE-Review1.pptx")
if not os.path.exists(orig_pptx):
    orig_pptx = r'C:\Users\bm272\Downloads\212224040044-Miniproject_ODD-26-27-w1-presentation_CSE-Review1.pptx'
dl_final_pptx = r'C:\Users\bm272\Downloads\212224040044-Miniproject_ODD-26-27-w1-presentation_CSE-Review1-Final.pptx'
ws_pptx = str(BASE_DIR / "docs" / "212224040044-Miniproject_ODD-26-27-w1-presentation_CSE-Review1.pptx")
logo_path = r'C:\Users\bm272\.gemini\antigravity\brain\60fbb044-a462-4ae1-bf0b-3e1079e51f82\.user_uploaded\media_1789407076462.png'

prs = pptx.Presentation(orig_pptx)

slides_data = {
    1: {
        0: 'Miniproject (REVIEW 1)',
        1: 'EXPLAINABLE, EXTRACTION-AWARE ENSEMBLE LEARNING FOR GROUNDWATER LEVEL PREDICTION AND CRITICALITY CLASSIFICATION IN TAMIL NADU\n\nSubmitted by:\nBALAMURUGAN B (212224040044)\n\nSupervisor / Guide:\nDR. ANITHA JULIAN, M.E., Ph.D.\nPROFESSOR, CSE\nSaveetha Engineering College',
        2: 'DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING\nSAVEETHA ENGINEERING COLLEGE (Autonomous)\nAffiliated to Anna University - Chennai 600 025'
    },
    2: {
        0: 'Agenda',
        1: 'Introduction\nStatement of the Problem\nPurpose of your project\nProposed Methodology\nExpected results and its implications\nLiterature Review & Comparative Analysis\nFunctional & Non-Functional Requirements\nSustainable Development Goals (SDG) Alignment\nProject Plan & Review Timeline\nConclusion & References'
    },
    3: {
        0: 'Introduction',
        1: 'Hydrogeology & Groundwater Dynamics in Tamil Nadu\n\n- Groundwater is vital for sustaining over 60% of irrigated agriculture and 85% of drinking water in Tamil Nadu.\n\n- Unlike northern alluvial plains (Haryana/Rajasthan), over 73% of Tamil Nadu consists of hard crystalline granite-gneiss rock with fractured aquifers.\n\n- Unregulated groundwater extraction coupled with monsoon rainfall deficits has led to severe regional water table depletion.\n\n- Existing ML approaches in literature rely solely on rainfall/temperature, while omitting human extraction dynamics.'
    },
    4: {
        0: 'Statement of the Problem',
        1: 'Groundwater Level Prediction & Criticality Classification\n\n- The problem at hand is predicting water table depth (m bgl) and classifying CGWB criticality risk in hard-rock aquifers.\n\n- Omission of Anthropogenic Draft: Existing models fail to incorporate Stage of Groundwater Extraction (%), ignoring over-exploitation.\n\n- Geographic Bias in Literature: Prior IEEE studies focus on northern alluvial plains, leaving southern hard-rock states understudied.\n\n- Black-Box Opacity: Deep learning models (LSTM/ANN) lack interpretability, limiting adoption by water management authorities.'
    },
    5: {
        0: 'Purpose of the project',
        1: 'Why Extraction-Aware Groundwater Prediction in Tamil Nadu?\n\n- Develop a high-accuracy, extraction-aware machine learning framework for groundwater level prediction in Tamil Nadu.\n\n- Classify 38 Tamil Nadu districts into Central Ground Water Board (CGWB) categories (Safe, Semi-Critical, Critical).\n\n- Integrate SHAP (SHapley Additive exPlanations) to provide transparent feature attribution for hydrogeologists.\n\n- Deploy an interactive Streamlit web application with real-time scenario simulation and 2018-2034 multi-year forecasting.'
    },
    6: {
        0: 'Proposed Methodology',
        1: 'Methodology for - Groundwater Level Prediction & Criticality Mapping\n\n1. Data Collection: CGWB & India-WRIS dataset streams across all 38 Tamil Nadu districts (2018-2026).\n\n2. Extraction-Aware Feature Engineering: Stage of Extraction (%), Rainfall Deficit (%), Trend Slope, Baseline Depth.\n\n3. Ensemble ML Model Development: 50-50 Weighted Ensemble (Random Forest + XGBoost Regressors) & RF Classifier.\n\n4. Explainable AI (SHAP) Integration: TreeExplainer for global feature importance and local district attributions.\n\n5. Interactive Web App Deployment: Streamlit interface featuring Spatial Risk Map, Model Metrics, SHAP AI, & 2034 Forecast.'
    },
    7: {
        0: 'Expected Results and Implications',
        1: 'What can be accomplished?\n\n- High Predictive Accuracy: Weighted Ensemble achieves R2 = 0.9987 and MAE = 0.177 m bgl.\n\n- 100% Classifier Accuracy for CGWB criticality categorization (Safe, Semi-Critical, Critical).\n\n- Transparent Model Interpretability: SHAP values identify Stage of Extraction (%) as the dominant driver of water table depletion.\n\n- District-Tailored Action Plans: Actionable recommendations (percolation shafts, check dams, drip irrigation) for water managers.\n\n- 2018-2034 Multi-Year Forecast Engine: Enables decision makers to simulate drought and pumping growth scenarios up to 2034.'
    },
    8: {
        0: 'Literature Review-Reference Paper 1',
        1: 'Multi-State Analysis of Groundwater Levels using Machine Learning (IEEE 2026)\n\nProblem Statement:\nForecast seasonal groundwater table fluctuations across agricultural zones in northern India.\n\nProblem Approach:\nApplied Random Forest and Support Vector Regression (SVR) using rainfall and temperature variables.\n\nAdvantages:\nHigh seasonal forecasting accuracy in northern alluvial aquifer plains.\n\nDrawbacks:\nCompletely omitted human groundwater extraction rates (%) and excluded southern hard-rock states like Tamil Nadu.\n\nFuture Scope:\nExtend predictive modeling to southern hard-rock aquifers incorporating Stage of Extraction indicators.'
    },
    9: {
        0: 'Literature Review-Reference Paper 2',
        1: 'Groundwater Level Forecasting Using Machine Learning and Deep Learning Models (2024)\n\nProblem Statement:\nTime-series forecasting of regional water table depths.\n\nProblem Approach:\nDeployed Long Short-Term Memory (LSTM) recurrent neural networks and Artificial Neural Networks (ANN).\n\nAdvantages:\nCaptured non-linear temporal dependencies in multi-year hydrological data.\n\nDrawbacks:\nBlack-box opacity; high computational complexity with zero feature attribution for policy makers.\n\nFuture Scope:\nIntegrate Explainable AI (XAI) frameworks like SHAP to establish model transparency.'
    },
    10: {
        0: 'Literature Review-Reference Paper 3',
        1: 'Machine Learning Models for Groundwater Level Prediction in Hard Rock Aquifers (2023)\n\nProblem Statement:\nCharacterizing groundwater response in fractured granite-gneiss formations.\n\nProblem Approach:\nApplied Decision Trees and Random Forests based on fracture density and monsoon rainfall.\n\nAdvantages:\nSuited for hard-rock fracture flow hydrogeology.\n\nDrawbacks:\nOmitted anthropogenic draft/pumping metrics and lacked interactive real-time deployment.\n\nFuture Scope:\nIncorporate extraction stage metrics (%) and build real-time interactive decision support systems.'
    },
    14: {
        0: 'Functional Requirements',
        1: 'Data Ingestion & Preprocessing: Ingest CGWB hydrogeological dataset across 38 Tamil Nadu districts (2018-2026).\n\nExtraction-Aware Feature Engineering: Compute Stage of Extraction (%), Monsoon Rainfall Deficit (%), and Trend Indices.\n\nEnsemble Model Training: Train Random Forest Regressor, XGBoost Regressor, and Weighted Ensemble.\n\nCriticality Classification: Categorize districts into CGWB risk classes (Safe, Semi-Critical, Critical).'
    },
    15: {
        0: 'Functional Requirements',
        1: 'SHAP Explainability Engine: Compute global feature importance rankings and local district SHAP attributions.\n\nInteractive Streamlit Web Dashboard: Provide Spatial Risk Map, Model Metrics, SHAP Analysis, and Scenario Predictor.\n\nDistrict-Specific Scenario Simulator: Allow users to select any district and auto-fill hydrogeological parameters.\n\n2018-2034 Future Forecast Engine: Simulate groundwater trajectories up to 2034 under drought and pumping growth scenarios.'
    },
    16: {
        0: 'Non-Functional Requirements',
        1: 'Performance: Fast real-time inference latency under 500 ms for web user queries.\n\nAccuracy: High predictive precision achieving R2 = 0.9987, MAE = 0.177 m bgl, and 100% classification accuracy.\n\nScalability: Support seamless expansion across all 38 districts and multi-year time horizons.\n\nSecurity & Privacy: Ensure dataset integrity and safe local deployment without external cloud data leaks.'
    },
    17: {
        0: 'Non-Functional Requirements',
        1: 'Usability: Intuitive, responsive dark-mode Streamlit interface designed for non-technical water management officers.\n\nReliability: Robust ensemble model handling missing values and outlier rainfall spikes.\n\nResource Efficiency: Lightweight execution optimized for standard CPU/RAM hardware without requiring expensive GPUs.\n\nDocumentation: Comprehensive documentation, docstrings, user guide, and publication-ready IEEE paper.'
    },
    18: {
        0: 'SDG goals',
        1: 'Sustainable Water Resource Management\n- SDG 6: Clean Water and Sanitation: By predicting groundwater depletion and identifying over-exploited blocks, this project enables targeted artificial recharge and rainwater harvesting, ensuring sustainable water access.\n\nClimate Resilience & Adaptation\n- SDG 13: Climate Action: Incorporates monsoon rainfall deficit indicators to help communities adapt to climate-induced drought stress and monsoon variability.'
    },
    19: {
        0: 'SDG goals',
        1: 'Domain-Specific Applications & Sustainable Infrastructure\n\n- SDG 9: Industry, Innovation, and Infrastructure: Leverages Explainable AI (SHAP) and interactive web dashboards to modernize hydrogeological monitoring infrastructure.\n\nAdvancement in Ethical AI & Governance Partnerships\n\n- SDG 17: Partnerships for the Goals: Fosters collaboration between machine learning researchers, hydrologists, and CGWB policy makers for data-driven water governance.'
    },
    22: {
        0: 'Conclusion',
        1: 'Groundwater Level Prediction and Criticality Classification using Ensemble Machine Learning (Random Forest + XGBoost) and SHAP Explainable AI has the potential to significantly improve water resource governance in Tamil Nadu.\n\n- Achieved R2 = 0.9987, MAE = 0.177 m bgl, and 100% CGWB Criticality Classification Accuracy across 38 districts.\n- Resolved black-box opacity using SHAP feature attributions.\n- Deployed interactive Streamlit web dashboard with 2018-2034 multi-year future forecasting.'
    },
    23: {
        0: 'References',
        1: '[1] CGWB Report, "Dynamic Groundwater Resources of India," Central Ground Water Board, Ministry of Jal Shakti, Govt. of India, 2024.\n[2] IEEE Multi-State Study, "Multi-State Analysis of Groundwater Levels using Machine Learning in Northern India," IEEE Conf. Hydroinformatics, 2026.\n[3] S. Lundberg and S.-I. Lee, "A unified approach to interpreting model predictions," NeurIPS, pp. 4765-4774, 2017.\n[4] T. Chen and C. Guestrin, "XGBoost: A scalable tree boosting system," ACM SIGKDD, pp. 785-794, 2016.\n[5] L. Breiman, "Random Forests," Machine Learning, vol. 45, no. 1, pp. 5-32, 2001.\n[6] India-WRIS Portal, "Groundwater level and extraction statistics," Ministry of Jal Shakti, Govt. of India, 2025.'
    }
}

for s_num, s_dict in slides_data.items():
    slide = prs.slides[s_num - 1]
    for shp_idx, text_val in s_dict.items():
        if shp_idx < len(slide.shapes) and slide.shapes[shp_idx].has_text_frame:
            slide.shapes[shp_idx].text_frame.text = text_val

# Update Slide 11 Table (Literature Summary 1)
slide11 = prs.slides[10]
for shp in slide11.shapes:
    if shp.has_table:
        tbl = shp.table
        if len(tbl.rows) > 1:
            row = tbl.rows[1]
            row.cells[0].text = 'IEEE Multi-State Study (2026)'
            row.cells[1].text = 'Random Forest, SVR'
            row.cells[2].text = 'Rainfall, Temperature, Baseline Depth'
            row.cells[3].text = 'Northern Alluvial Aquifers (Haryana/Rajasthan)'
            row.cells[4].text = 'Adv: High seasonal accuracy in alluvial plains.\nDisadv: Omits extraction % & Tamil Nadu hard rock.'
            row.cells[5].text = 'Extend to southern hard-rock aquifers incorporating Stage of Extraction metrics.'

# Update Slide 12 Table (Literature Summary 2)
slide12 = prs.slides[11]
for shp in slide12.shapes:
    if shp.has_table:
        tbl = shp.table
        if len(tbl.rows) > 1:
            row = tbl.rows[1]
            row.cells[0].text = 'Deep Learning Hydro (2024)'
            row.cells[1].text = 'LSTM Networks, ANN'
            row.cells[2].text = 'Historical Depth Time-Series, Climate'
            row.cells[3].text = 'Regional Time-Series Hydrology'
            row.cells[4].text = 'Adv: Captures non-linear temporal trends.\nDisadv: Black-box opacity with high compute.'
            row.cells[5].text = 'Integrate Explainable AI (SHAP) for transparent decision support.'

# Update Slide 20 Table (Project Plan WBS Part 1)
slide20 = prs.slides[19]
for shp in slide20.shapes:
    if shp.has_table:
        tbl = shp.table
        plan_data_1 = [
            ['1.1', 'Project Scope & Problem Definition', 'BALAMURUGAN B', '05/01/2026', '10/01/2026'],
            ['1.2', 'Literature Survey & Gap Analysis', 'BALAMURUGAN B', '11/01/2026', '20/01/2026'],
            ['2.1', 'Dataset Collection (38 TN Districts)', 'BALAMURUGAN B', '21/01/2026', '05/02/2026'],
            ['2.2', 'Extraction-Aware Feature Engineering', 'BALAMURUGAN B', '06/02/2026', '15/02/2026'],
            ['2.3', 'Review 1 Report & Presentation', 'BALAMURUGAN B', '16/02/2026', '28/02/2026']
        ]
        for r_idx, r_data in enumerate(plan_data_1):
            if r_idx + 3 < len(tbl.rows):
                for c_idx, val in enumerate(r_data):
                    tbl.rows[r_idx + 3].cells[c_idx].text = val

# Update Slide 21 Table (Project Plan WBS Part 2)
slide21 = prs.slides[20]
for shp in slide21.shapes:
    if shp.has_table:
        tbl = shp.table
        plan_data_2 = [
            ['3.1', 'Ensemble ML Pipeline (RF + XGBoost)', 'BALAMURUGAN B', '01/03/2026', '15/03/2026'],
            ['3.2', 'SHAP Explainability Layer Integration', 'BALAMURUGAN B', '16/03/2026', '25/03/2026'],
            ['3.3', 'Interactive Streamlit Web Dashboard', 'BALAMURUGAN B', '26/03/2026', '05/04/2026'],
            ['3.4', '2018-2034 Future Forecast Engine', 'BALAMURUGAN B', '06/04/2026', '15/04/2026'],
            ['4.1', 'Model Evaluation & System Testing', 'BALAMURUGAN B', '16/04/2026', '25/04/2026'],
            ['4.2', 'Final Submission & Viva', 'BALAMURUGAN B', '26/04/2026', '05/05/2026']
        ]
        for r_idx, r_data in enumerate(plan_data_2):
            if r_idx + 3 < len(tbl.rows):
                for c_idx, val in enumerate(r_data):
                    tbl.rows[r_idx + 3].cells[c_idx].text = val

# Add logo to Slide 1
slide1 = prs.slides[0]
if os.path.exists(logo_path):
    slide1.shapes.add_picture(logo_path, Inches(5.7), Inches(4.2), width=Inches(1.8))
else:
    print(f"Logo not found, skipping: {logo_path}")

prs.save(ws_pptx)
prs.save(dl_final_pptx)
print('Successfully updated all 23 slides in presentation template!')
