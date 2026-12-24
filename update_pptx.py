import pptx
import os
import shutil
from pathlib import Path

BASE_DIR = Path(__file__).parent

def update_pptx():
    pptx_path = str(BASE_DIR / "docs" / "212224040044-Miniproject_ODD-26-27-w1-presentation_CSE-Review1.pptx")
    if not os.path.exists(pptx_path):
        pptx_path = r'C:\Users\bm272\Downloads\212224040044-Miniproject_ODD-26-27-w1-presentation_CSE-Review1.pptx'
    out_path_dl = r'C:\Users\bm272\Downloads\212224040044-Miniproject_ODD-26-27-w1-presentation_CSE-Review1-Updated.pptx'
    out_path_ws = str(BASE_DIR / "docs" / "212224040044-Miniproject_ODD-26-27-w1-presentation_CSE-Review1.pptx")

    prs = pptx.Presentation(pptx_path)

    # Slide 1: Title
    s1 = prs.slides[0]
    for shape in s1.shapes:
        if shape.has_text_frame:
            t = shape.text_frame.text
            if 'Review 1' in t:
                shape.text_frame.text = "Miniproject(REVIEW 1)"
            elif 'NAME OF THE STUDENT' in t or 'Submitted by' in t or 'Title' in t:
                shape.text_frame.text = (
                    "EXPLAINABLE, EXTRACTION-AWARE ENSEMBLE LEARNING FOR GROUNDWATER LEVEL PREDICTION AND CRITICALITY CLASSIFICATION IN TAMIL NADU\n\n"
                    "Submitted by:\n"
                    "BALAMURUGAN B (212224040044)"
                )
            elif 'ARTIFICIAL INTELLIGENCE' in t or 'DEPARTMENT' in t:
                shape.text_frame.text = (
                    "DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING\n"
                    "SAVEETHA ENGINEERING COLLEGE (Autonomous)\n"
                    "Affiliated to Anna University - Chennai 600 025"
                )

    # Slide 2: Agenda
    s2 = prs.slides[1]
    for shape in s2.shapes:
        if shape.has_text_frame and 'Introduction' in shape.text_frame.text:
            shape.text_frame.text = (
                "1. Introduction & Background\n"
                "2. Statement of the Problem\n"
                "3. Purpose & Objectives\n"
                "4. Proposed Methodology & Architecture\n"
                "5. Expected Results & Implications\n"
                "6. Literature Survey & Gap Analysis\n"
                "7. Functional & Non-Functional Requirements\n"
                "8. Sustainable Development Goals (SDG)\n"
                "9. Project Timeline & References"
            )

    # Slide 3: Introduction
    s3 = prs.slides[2]
    for shape in s3.shapes:
        if shape.has_text_frame and 'brain tumor' in shape.text_frame.text.lower():
            shape.text_frame.text = (
                "Groundwater Crisis & Predictive Hydrology in Tamil Nadu:\n\n"
                "• Groundwater sustains over 60% of irrigated agriculture and 85% of drinking water in India.\n"
                "• Tamil Nadu's hard-rock hydrogeology (gneiss/charnockite) and heavy agricultural abstraction lead to severe depletion.\n"
                "• Traditional monitoring relies on static observation without timely, extraction-aware predictive modeling."
            )

    # Slide 4: Problem Statement
    s4 = prs.slides[3]
    for shape in s4.shapes:
        if shape.has_text_frame and 'brain tumor' in shape.text_frame.text.lower():
            shape.text_frame.text = (
                "Limitations of Existing Groundwater Systems:\n\n"
                "1. Climate-Only Models: Existing ML relies on rainfall/temperature, ignoring anthropogenic extraction rates (%).\n"
                "2. Regional Gap: Literature (e.g. 2026 IEEE paper) focuses on northern alluvial states (Haryana, Rajasthan, Gujarat), omitting Tamil Nadu.\n"
                "3. Black-Box Opacity: Deep learning models (LSTM/ANN) lack decision transparency for water policy planners."
            )

    # Slide 5: Purpose of Project
    s5 = prs.slides[4]
    for shape in s5.shapes:
        if shape.has_text_frame and 'brain tumor' in shape.text_frame.text.lower():
            shape.text_frame.text = (
                "Purpose & Research Objectives:\n\n"
                "• Develop an extraction-aware ensemble ML model (Random Forest + XGBoost) for groundwater depth forecasting (m bgl).\n"
                "• Classify blocks into CGWB-compliant Safe (<70%), Semi-Critical (70-90%), and Critical (>90%) stages.\n"
                "• Integrate SHAP Explainable AI to quantify feature attributions (over-extraction vs rainfall deficit) for policy transparency."
            )

    # Slide 6: Proposed Methodology
    s6 = prs.slides[5]
    for shape in s6.shapes:
        if shape.has_text_frame and 'Methodology' in shape.text_frame.text:
            shape.text_frame.text = (
                "System Architecture & Pipeline:\n\n"
                "1. Data Ingestion: CGWB & India-WRIS data for Tamil Nadu blocks.\n"
                "2. Extraction-Aware Feature Engineering: Stage of Extraction (%), Rainfall Deficit (%), Multi-Year Trend.\n"
                "3. Ensemble Model: Random Forest Regressor + XGBoost Regressor.\n"
                "4. Explainability Layer: SHAP summary plots & local waterfall charts.\n"
                "5. Web Dashboard: Interactive Streamlit UI with spatial district risk maps."
            )

    # Slide 7: Expected Results
    s7 = prs.slides[6]
    for shape in s7.shapes:
        if shape.has_text_frame and 'tumor' in shape.text_frame.text.lower():
            shape.text_frame.text = (
                "Expected Outcomes & Impact:\n\n"
                "• High Prediction Accuracy: MAE < 0.8m, RMSE < 1.2m, R² > 0.85.\n"
                "• Automated Criticality Mapping: Real-time classification into Safe, Semi-Critical, and Critical stages.\n"
                "• Transparent Policy Drivers: SHAP explanations identifying whether local depletion stems from over-extraction or drought."
            )

    # Slide 8: Literature Review 1
    s8 = prs.slides[7]
    for shape in s8.shapes:
        if shape.has_text_frame and ('Paper Title' in shape.text_frame.text or 'scientific study' in shape.text_frame.text):
            shape.text_frame.text = (
                "Reference Paper 1 (IEEE 2026):\n"
                "Title: Multi-State Analysis of Groundwater Levels using ML in Haryana, Rajasthan, and Gujarat\n\n"
                "• Technique: Random Forest & Support Vector Regression (SVR).\n"
                "• Contribution: Validated regional ML forecasting across northern alluvial plains.\n"
                "• Research Gap: Omits groundwater extraction rates (%) and hard-rock aquifer states like Tamil Nadu."
            )

    # Slide 9: Literature Review 2
    s9 = prs.slides[8]
    for shape in s9.shapes:
        if shape.has_text_frame and ('Paper Title' in shape.text_frame.text or 'scientific study' in shape.text_frame.text):
            shape.text_frame.text = (
                "Reference Paper 2 (Deep Learning 2024):\n"
                "Title: Groundwater Level Forecasting Using Machine Learning and Deep Learning Models\n\n"
                "• Technique: Long Short-Term Memory (LSTM) & Artificial Neural Networks (ANN).\n"
                "• Contribution: Captured non-linear temporal dynamics in complex aquifer systems.\n"
                "• Research Gap: High computational cost and black-box opacity; lacks feature attribution explanations."
            )

    # Slide 10: Literature Review 3
    s10 = prs.slides[9]
    for shape in s10.shapes:
        if shape.has_text_frame and ('Paper Title' in shape.text_frame.text or 'scientific study' in shape.text_frame.text):
            shape.text_frame.text = (
                "Reference Paper 3 (Hard Rock Hydro 2023):\n"
                "Title: Machine Learning Models for Groundwater Level Prediction in Hard Rock Aquifers\n\n"
                "• Technique: Decision Trees & Random Forest.\n"
                "• Contribution: Demonstrated tree-based superiority in handling hard-rock fracture flow.\n"
                "• Research Gap: Anthropogenic extraction pumping data was omitted due to data collection constraints."
            )

    # Slide 14-15: Functional Requirements
    s14 = prs.slides[13]
    for shape in s14.shapes:
        if shape.has_text_frame and ('Upload' in shape.text_frame.text or 'MRI' in shape.text_frame.text):
            shape.text_frame.text = (
                "Functional Requirements (Part 1):\n\n"
                "1. Data Ingestion Module: Parse CGWB & India-WRIS groundwater data for Tamil Nadu.\n"
                "2. Extraction-Aware Feature Extractor: Compute Stage of Extraction (%), Rainfall Deficit (%), and Trend Index.\n"
                "3. Ensemble Model Pipeline: Train Random Forest and XGBoost regressor models."
            )

    s15 = prs.slides[14]
    for shape in s15.shapes:
        if shape.has_text_frame and ('Result Display' in shape.text_frame.text or 'probability' in shape.text_frame.text):
            shape.text_frame.text = (
                "Functional Requirements (Part 2):\n\n"
                "4. Criticality Classifier: Categorize blocks into Safe, Semi-Critical, and Critical stages.\n"
                "5. SHAP Explainability Engine: Generate local waterfall and summary feature importance plots.\n"
                "6. Streamlit Web Interface: Display interactive predictions and spatial district risk maps."
            )

    # Slide 16-17: Non-Functional Requirements
    s16 = prs.slides[15]
    for shape in s16.shapes:
        if shape.has_text_frame and ('Performance' in shape.text_frame.text or 'image processing' in shape.text_frame.text):
            shape.text_frame.text = (
                "Non-Functional Requirements (Part 1):\n\n"
                "• Prediction Accuracy: MAE < 0.8m, RMSE < 1.2m, R² > 0.85.\n"
                "• Model Interpretability: 100% SHAP coverage for feature transparency.\n"
                "• Scalability: Software-only architecture deployable across all Indian states."
            )

    s17 = prs.slides[16]
    for shape in s17.shapes:
        if shape.has_text_frame and ('Usability' in shape.text_frame.text or 'navigating' in shape.text_frame.text):
            shape.text_frame.text = (
                "Non-Functional Requirements (Part 2):\n\n"
                "• Low Latency: Fast inference time (< 2 seconds per block prediction).\n"
                "• Usability: Intuitive Streamlit UI designed for policy makers and non-technical stakeholders.\n"
                "• Data Reliability: Validated against official CGWB dynamic groundwater assessment reports."
            )

    # Slide 18-19: SDG Goals
    s18 = prs.slides[17]
    for shape in s18.shapes:
        if shape.has_text_frame and ('Fake News' in shape.text_frame.text or 'SDG' in shape.text_frame.text):
            shape.text_frame.text = (
                "Sustainable Development Goals (SDG Alignment):\n\n"
                "• SDG 6: Clean Water and Sanitation\n"
                "  Ensures sustainable abstraction, early risk warning, and protection of groundwater ecosystems in Tamil Nadu.\n\n"
                "• SDG 13: Climate Action\n"
                "  Enhances resilience against climate-induced drought and extreme rainfall deficit."
            )

    s19 = prs.slides[18]
    for shape in s19.shapes:
        if shape.has_text_frame and ('SDG' in shape.text_frame.text or 'Domain' in shape.text_frame.text):
            shape.text_frame.text = (
                "Sustainable Development Goals (SDG Alignment - Contd.):\n\n"
                "• SDG 9: Industry, Innovation, and Infrastructure\n"
                "  Fosters innovative AI/ML analytics for public water infrastructure management.\n\n"
                "• SDG 11: Sustainable Cities and Communities\n"
                "  Supports water security planning for urban and peri-urban Tamil Nadu blocks."
            )

    # Slide 22: Conclusion
    s22 = prs.slides[21]
    for shape in s22.shapes:
        if shape.has_text_frame and ('Brain Tumor' in shape.text_frame.text or 'CNN' in shape.text_frame.text):
            shape.text_frame.text = (
                "Conclusion:\n\n"
                "• Our Explainable, Extraction-Aware Ensemble Learning Framework addresses critical gaps in groundwater prediction.\n"
                "• By integrating Stage of Extraction (%) and extending analysis to Tamil Nadu's hard-rock hydrogeology, the system provides superior block-level forecasting.\n"
                "• SHAP explainability transforms black-box ML outputs into actionable, transparent insights for sustainable water management."
            )

    # Slide 23: References
    s23 = prs.slides[22]
    for shape in s23.shapes:
        if shape.has_text_frame and ('wikipedia' in shape.text_frame.text or 'References' in shape.text_frame.text):
            shape.text_frame.text = (
                "References:\n\n"
                "[1] IEEE Multi-State Study, 'Multi-State Analysis of Groundwater Levels using ML in Haryana, Rajasthan, and Gujarat,' IEEE 2026.\n"
                "[2] CGWB Report, 'Dynamic Groundwater Resources of India,' Ministry of Jal Shakti, Govt. of India, 2024.\n"
                "[3] S. Lundberg and S.-I. Lee, 'A unified approach to interpreting model predictions,' NeurIPS, 2017.\n"
                "[4] T. Chen and C. Guestrin, 'XGBoost: A scalable tree boosting system,' ACM SIGKDD, 2016.\n"
                "[5] L. Breiman, 'Random Forests,' Machine Learning, vol. 45, 2001.\n"
                "[6] India-WRIS Portal, 'Groundwater level statistics for Tamil Nadu,' 2025."
            )

    try:
        prs.save(out_path_dl)
        print("Saved PPTX at:", out_path_dl)
    except Exception as e:
        print("Could not overwrite DL PPTX:", e)

    prs.save(out_path_ws)
    print("Saved PPTX in workspace at:", out_path_ws)

if __name__ == '__main__':
    update_pptx()
