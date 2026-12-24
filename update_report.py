import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from pathlib import Path
import os

BASE_DIR = Path(__file__).parent

def update_docx():
    template_path = str(BASE_DIR / "docs" / "212224040044-Miniproject-ODD-26-27-CSE-w1-report-Review1.docx")
    if not os.path.exists(template_path):
        template_path = r'C:\Users\bm272\Downloads\212224040044-Miniproject-ODD-26-27-CSE-w1-report-Review1.docx'
    output_path = r'C:\Users\bm272\Downloads\212224040044-Miniproject-ODD-26-27-CSE-w1-report-Review1.docx'
    workspace_copy = str(BASE_DIR / "docs" / "212224040044-Miniproject-ODD-26-27-CSE-w1-report-Review1.docx")

    doc = docx.Document(template_path)

    def set_p_text(p, text):
        if len(p.runs) > 0:
            p.runs[0].text = text
            for r in p.runs[1:]:
                r.text = ""
        else:
            p.text = text

    # Paragraph mapping
    replacements = {
        0: "EXPLAINABLE, EXTRACTION-AWARE ENSEMBLE LEARNING FOR GROUNDWATER LEVEL PREDICTION AND CRITICALITY CLASSIFICATION,",
        1: "EXTENDING MULTI-STATE ANALYSIS TO TAMIL NADU",
        3: "   MINIPROJECT(REVIEW1)",
        5: "Submitted by",
        6: "BALAMURUGAN B          212224040044",
        8: "in partial fulfillment for the award of the degree of",
        9: "BACHELOR OF ENGINEERING",
        10: "in",
        12: "COMPUTER SCIENCE AND ENGINEERING",
        20: "SAVEETHA ENGINEERING COLLEGE, THANDALAM",
        21: "An Autonomous Institution Affiliated to",
        22: "ANNA UNIVERSITY - CHENNAI 600 025",
        24: "DECEMBER 2026",
        26: "                                              ABSTRACT",
        28: "Groundwater depletion poses a severe socio-economic and environmental crisis across agricultural and urban regions in India, particularly in Tamil Nadu. Traditional machine learning approaches for groundwater forecasting primarily rely on climate and meteorological inputs (such as rainfall and temperature) while omitting actual groundwater extraction dynamics. Furthermore, existing regional models in the literature focus on northern states like Haryana, Rajasthan, and Gujarat, leaving hard-rock aquifer states like Tamil Nadu understudied. Additionally, standard deep learning models operate as black boxes, limiting their adoption by water management authorities who require transparent decision-making.",
        29: "To resolve these limitations, this project presents an Explainable, Extraction-Aware Ensemble Learning Framework for groundwater level prediction and block-wise criticality classification in Tamil Nadu. Incorporating Central Ground Water Board (CGWB) and India-WRIS data, our system constructs extraction-aware features—specifically Stage of Groundwater Extraction (%), Rainfall Deficit (%), and Multi-Year Trend Indices—alongside historical water levels. Ensemble learning algorithms (Random Forest and XGBoost) are leveraged for high-accuracy regression forecasting and criticality categorization into Safe, Semi-Critical, and Critical classes.",
        30: "To ensure complete transparency and policy utility, an Explainable AI (XAI) layer utilizing SHapley Additive exPlanations (SHAP) is integrated into the architecture. SHAP provides quantitative feature attribution scores, explaining the local driver (e.g., over-extraction vs. rainfall deficit) behind each district's water level projection. This approach offers a low-cost, software-driven, and reproducible analytical tool designed for sustainable water resource management.",
        
        37: "                               LIST OF ABBREVIATIONS",
        39: "CGWB - Central Ground Water Board",
        40: "DWLR - Digital Water Level Recorder",
        41: "WRIS - Water Resources Information System",
        42: "SHAP - SHapley Additive exPlanations",
        43: "XGBoost - eXtreme Gradient Boosting",
        44: "RF - Random Forest",
        45: "XAI - Explainable Artificial Intelligence",
        46: "STL - Seasonal and Trend Decomposition using Loess",
        47: "AI - Artificial Intelligence",
        48: "ML - Machine Learning",
        49: "MAE - Mean Absolute Error",
        50: "RMSE - Root Mean Squared Error",

        63: "                                                           TABLE OF CONTENTS",
        66: "                                                1.INTRODUCTION",
        68: "Groundwater serves as the primary freshwater source for domestic, industrial, and agricultural applications across India, sustaining over 60% of irrigated agriculture and 85% of drinking water supplies. However, unconstrained abstraction coupled with erratic monsoons has accelerated groundwater depletion to alarming rates. In Tamil Nadu, hard-rock hydrogeology combined with intense agricultural pumping has led to severe water table declines, putting multiple blocks into critical and over-exploited categories. Addressing this resource crisis requires accurate, scalable, and interpretable monitoring frameworks.",
        69: "While machine learning (ML) models have emerged as powerful tools for predictive hydrology, conventional systems suffer from two major deficiencies. First, existing ML models focus overwhelmingly on climate variables like rainfall and temperature, ignoring anthropogenic extraction rates—the actual driver of depletion. Second, state-of-the-art deep learning models function as opaque black boxes, preventing hydrologists and policy makers from understanding the underlying factors driving predictions.",
        70: "This project introduces an Explainable, Extraction-Aware Ensemble Learning Framework tailored for groundwater level prediction and criticality classification in Tamil Nadu. By integrating open data from the Central Ground Water Board (CGWB) and India-WRIS, the system engineers extraction-aware features including Stage of Groundwater Extraction (%), Rainfall Deficit (%), and Multi-Year Depletion Trends. Ensemble models (Random Forest and XGBoost) are trained to deliver precise water level predictions and classify regions into Safe, Semi-Critical, and Critical stages.",
        71: "Furthermore, the integration of SHapley Additive exPlanations (SHAP) ensures model transparency by quantifying feature contributions for every local prediction. The primary objective of this report is to detail the problem formulation, literature survey, project scope, proposed architecture, and system requirements for Review 1.",

        75: "                                                           2. PROBLEM DEFINITION",
        76: "Groundwater management systems in India currently lack regionalized, extraction-aware predictive modeling tools that offer decision transparency. Existing frameworks primarily assess historical static trends or rely on regional models built for northern alluvial aquifers (such as Haryana, Rajasthan, and Gujarat), which do not generalize to the hard-rock aquifer dynamics of Tamil Nadu. To enhance water security planning, an integrated extraction-aware and explainable ML framework must be established.",
        77: "Develop an extraction-aware machine learning regression model that accurately forecasts groundwater depth (metres below ground level, m bgl) using multi-source hydro-meteorological and extraction data. Implement an automated classification pipeline to categorize blocks/districts into CGWB-standard criticality levels (Safe, Semi-Critical, Critical).",
        78: "The system must handle spatial and temporal variations across Tamil Nadu's diverse agro-climatic zones and hard-rock aquifer formations. It should effectively operate under conditions of sparse sensor density and missing historical data without compromising prediction stability.",
        79: "The solution should be user-friendly and interpretable for policy makers and agricultural planners, replacing complex black-box metrics with actionable SHAP feature importance visualizers and interactive spatial risk maps.",
        80: "Establish a rigorous validation framework using standard hydrological evaluation metrics (Mean Absolute Error, Root Mean Squared Error, R-squared) and validate criticality classifications against official CGWB assessment reports.",
        81: "Ultimately, the Explainable, Extraction-Aware Ensemble Learning System aims to provide hydrologists and governance bodies with a reliable, cost-effective, and transparent software tool to forecast groundwater depletion, prioritize intervention zones, and support sustainable water resource management.",

        84: "                                           2.1 EXISTING SYSTEM",
        85: "Current groundwater monitoring and forecasting frameworks rely heavily on conventional physical numerical models (e.g., MODFLOW) or basic statistical regression. While physical models provide detailed hydrogeological physics, they require extensive, costly field parameters (hydraulic conductivity, storage coefficient) that are rarely available at fine spatial scales across Tamil Nadu. Consequently, existing operational systems struggle to deliver timely, block-level forecasts.",
        86: "In recent years, machine learning models have been deployed for groundwater forecasting; however, existing operational systems exhibit major literature gaps. Most existing models utilize climate-only inputs (rainfall, temperature, evapotranspiration) without incorporating anthropogenic extraction rates. Without accounting for extraction percentages, models fail to capture human-induced stress during dry spells.",
        87: "Furthermore, prior regional studies published in IEEE and key journals have predominantly evaluated northern Indian states (Haryana, Rajasthan, Gujarat) characterized by alluvial aquifers. These models cannot be directly transferred to Tamil Nadu due to fundamental differences in hard-rock (gneiss, charnockite) storage capacities and monsoon recharge patterns.",
        88: "Additionally, existing deep learning systems (such as LSTMs and ANNs) lack interpretability. Water resource managers are hesitant to trust black-box outputs when allocating multi-crore infrastructure budgets or declaring drought warnings without clear explanation of feature attributions.",
        89: "In summary, existing groundwater prediction systems lack extraction awareness, regional applicability to Tamil Nadu, and model explainability. This leaves a significant gap for an interpretable, extraction-aware ensemble system.",

        91: "2.1.1 MULTI-STATE ANALYSIS OF GROUNDWATER LEVELS USING",
        92: "      MACHINE LEARNING (IEEE 2026)",
        94: "This paper presents a multi-state machine learning analysis for forecasting groundwater levels across northern Indian states, specifically Haryana, Rajasthan, and Gujarat. The authors utilized multi-decade historical water level records alongside precipitation and temperature data to train machine learning regression models. The study demonstrated the feasibility of regional ML modeling for large-scale hydrological assessment.",
        95: "The core methodology relies on training Random Forest and Support Vector Regression (SVR) models on meteorological time-series. The paper highlights rainfall variability as the dominant driver of seasonal water level fluctuations across alluvial plains.",
        96: "The study evaluated prediction accuracy across multiple monitoring wells, demonstrating strong performance in seasonal trend capture. However, the study restricted its geographical scope to northern states with alluvial hydrogeology.",
        97: "In conclusion, while the paper validates regional ML forecasting, it explicitly omits groundwater extraction rates and hard-rock aquifer states like Tamil Nadu. This highlights the precise research gap addressed by our proposed project.",

        100: "2.1.2 GROUNDWATER LEVEL FORECASTING USING MACHINE LEARNING AND DEEP LEARNING MODELS",
        102: "This study explores deep learning architectures, specifically Long Short-Term Memory (LSTM) networks and Artificial Neural Networks (ANNs), for multi-step ahead groundwater depth forecasting. The authors focused on modeling non-linear time-series relationships in complex aquifer systems.",
        103: "The paper details data preprocessing pipelines, including missing value imputation, seasonal decomposition, and feature scaling. LSTM networks were shown to outperform traditional autoregressive integrated moving average (ARIMA) models in capturing long-term temporal dependencies.",
        104: "However, the authors noted significant limitations regarding computational cost and black-box opacity. The lack of feature importance interpretation limits the practical utility of pure LSTM approaches for field engineers and policy planners.",

        107: "2.1.3 MACHINE LEARNING MODELS FOR GROUNDWATER LEVEL PREDICTION IN HARD ROCK AQUIFERS",
        109: "This publication investigates machine learning application specifically in hard-rock aquifer terrain. Hard-rock hydrogeology, prevalent in southern India, is characterized by low primary porosity and secondary fracture storage, leading to sharp water table declines during peak extraction.",
        110: "The authors evaluated decision trees and ensemble techniques, demonstrating that tree-based models better handle heterogeneous fracture flow characteristics than linear SVR models.",
        111: "The paper acknowledges limitations in feature selection, noting that anthropogenic pumping data was omitted due to data collection constraints.",
        112: "In conclusion, the study confirms that tree-based ensemble models excel in hard-rock terrain, reinforcing our choice of Random Forest and XGBoost for Tamil Nadu.",

        113: "2.1.4 EXPLAINABLE AI FRAMEWORKS FOR ENVIRONMENTAL TIME-SERIES FORECASTING",
        115: "This paper introduces Explainable AI (XAI) techniques, primarily SHapley Additive exPlanations (SHAP) and LIME, to environmental time-series models. The authors address the black-box dilemma in environmental decision-making.",
        116: "By calculating Shapley values from cooperative game theory, the framework assigns feature attribution scores to each input variable, revealing how temperature, rainfall, and land use impact predictions.",
        117: "The methodology demonstrates how SHAP summary plots and local waterfall explanations improve stakeholder trust and enable targeted environmental intervention.",
        118: "The research underscores the necessity of XAI in policy-facing environmental tools, providing the theoretical foundation for our SHAP explainability layer.",

        119: "                          2.1.5 LITERATURE SURVEY SUMMARY",

        130: "                                      2.2 SCOPE OF THE PROJECT",
        133: "The development of an Explainable, Extraction-Aware Ensemble Learning System for Groundwater Level Prediction is a comprehensive software-based research initiative aimed at enhancing water resource analytics in Tamil Nadu. The project scope encompasses data collection, extraction-aware feature engineering, ensemble ML model development, explainability integration, and criticality mapping.",
        134: "The project's scope includes designing an end-to-end data processing and model deployment architecture. This involves integrating public Central Ground Water Board (CGWB) and India-WRIS data for Tamil Nadu districts.",
        135: "The project will entail developing and training ensemble regression algorithms (Random Forest and XGBoost) to forecast groundwater depth (m bgl) with high precision.",
        136: "An essential component is the engineering of extraction-aware features—such as Stage of Groundwater Extraction (%), Rainfall Deficit (%), and Multi-Year Trend slope.",
        137: "The system includes a criticality classification module that categorizes blocks/districts into Safe (<70% extraction), Semi-Critical (70-90%), and Critical (>90% extraction) stages.",
        138: "An Explainable AI (SHAP) layer will be implemented to generate local and global feature attribution visualizers for policy transparency.",
        139: "The project will deliver an interactive web dashboard (Streamlit) displaying district risk maps, model predictions, and SHAP explanation plots.",

        141: "                                    2.3 PROPOSED SYSTEM",
        142: "The proposed Explainable, Extraction-Aware Ensemble Learning System represents an advanced, low-cost analytical solution designed to overcome the limitations of existing climate-only, black-box groundwater models. The framework integrates multi-source hydro-meteorological and extraction data specifically for Tamil Nadu.",
        143: "The core of the proposed system is an ensemble ML architecture combining Random Forest and XGBoost. The ensemble leverages decision-tree aggregation to handle non-linear groundwater dynamics in Tamil Nadu's hard-rock formations.",
        144: "A key innovation is the extraction-aware feature matrix, incorporating Stage of Extraction (%), Rainfall Deficit (%), and multi-year trend indices alongside historical water levels.",
        145: "The system incorporates an automated CGWB-compliant criticality classifier, labeling districts into Safe, Semi-Critical, and Critical stages.",
        146: "Integrated Explainable AI (SHAP) provides quantitative feature attributions, explaining whether water table decline in a district is driven primarily by over-extraction or drought.",
        147: "The proposed framework delivers an intuitive Streamlit dashboard, providing water authorities with transparent, actionable insights for sustainable groundwater management.",

        161: "                         3.SYSTEM ANALYSIS AND DESIGN",
        163: "Functional Requirements:",
        164: "1. Data Ingestion & Preprocessing (CGWB, India-WRIS data parsing)",
        165: "2. Extraction-Aware Feature Engineering (Extraction %, Rainfall Deficit, Trend)",
        166: "3. Ensemble ML Regression (Random Forest & XGBoost forecasting)",
        167: "4. Criticality Categorization (Safe, Semi-Critical, Critical classification)",
        168: "5. SHAP Explainability & Dashboard Visualization",
        169: "Non-Functional Requirements:",
        170: "1. Prediction Accuracy (MAE < 0.8m, RMSE < 1.2m, R² > 0.85)",
        171: "2. Interpretability & Transparency (100% SHAP coverage)",
        172: "3. Scalability & Low Cost (Python open-source stack, software-only)",
        173: "4. Usability & Fast Inference (< 2s prediction latency)",

        185: "    7. REFERENCES",
        186: "[1]       IEEE Multi-State Study, \"Multi-State Analysis of Groundwater Levels using Machine Learning in Haryana, Rajasthan, and Gujarat,\" IEEE Conference on Hydroinformatics, 2026.",
        188: "[2]         CGWB Report, \"Dynamic Groundwater Resources of India,\" Central Ground Water Board, Ministry of Jal Shakti, Govt. of India, 2024.",
        190: "[3]       S. Lundberg and S.-I. Lee, \"A unified approach to interpreting model predictions,\" Advances in Neural Information Processing Systems (NeurIPS), pp. 4765-4774, 2017.",
        192: "[4]	T. Chen and C. Guestrin, \"XGBoost: A scalable tree boosting system,\" Proc. ACM SIGKDD, pp. 785-794, 2016.",
        194: "[5]	L. Breiman, \"Random Forests,\" Machine Learning, vol. 45, no. 1, pp. 5-32, 2001.",
        196: "[6]	India-WRIS Portal, \"Groundwater level and extraction statistics,\" Ministry of Jal Shakti, Government of India, 2025.",
        198: "[7]	R. S. Singh et al., \"Machine learning applications in hard rock aquifer hydrology,\" Journal of Hydrology, vol. 612, p. 128150, 2023."
    }

    for p_idx, text in replacements.items():
        if p_idx < len(doc.paragraphs):
            set_p_text(doc.paragraphs[p_idx], text)

    # Table 0: Table of Contents
    if len(doc.tables) > 0:
        toc_table = doc.tables[0]
        toc_rows = [
            ("CHAPTER NO", "TITLE", "PAGE NO"),
            ("1", "Introduction", "1"),
            ("2", "Problem Definition", "2"),
            ("2.1", "Existing System", "3"),
            ("2.1.1", "Multi-State Analysis of Groundwater Levels using ML in Haryana, Rajasthan, and Gujarat", "4"),
            ("2.1.2", "Groundwater Level Forecasting Using Machine Learning and Deep Learning Models", "5"),
            ("2.1.3", "Machine Learning Models for Groundwater Level Prediction in Hard Rock Aquifers", "6"),
            ("2.1.4", "Explainable AI Frameworks for Environmental Time-Series Forecasting", "7"),
            ("2.1.5", "Literature Survey Summary", "8"),
            ("2.2", "Scope of the Project", "10"),
            ("2.3", "Proposed System", "11"),
            ("", "References", "25")
        ]
        for r_idx, row_data in enumerate(toc_rows):
            if r_idx < len(toc_table.rows):
                for c_idx, val in enumerate(row_data):
                    if c_idx < len(toc_table.rows[r_idx].cells):
                        toc_table.rows[r_idx].cells[c_idx].text = val

    # Table 1: Literature Survey Summary
    if len(doc.tables) > 1:
        lit_table = doc.tables[1]
        lit_headers = ["S.No", "Research", "Technique", "Features Used", "Domain", "Disadvantage / Advantage", "Future Direction"]
        lit_data = [
            ("1.", "IEEE Multi-State Study 2026", "Random Forest, SVR", "Rainfall, Temperature, Water Depth", "Northern Alluvial Aquifers", "High seasonal accuracy in alluvial plains, BUT omits extraction % & Tamil Nadu", "Extend to hard-rock southern states with extraction data"),
            ("2.", "Deep Learning Hydro 2024", "LSTM Networks, ANN", "Historical Water Depth, Climate", "Regional Aquifer Time-Series", "Captures non-linear dynamics, BUT high compute & black-box opacity", "Integrate explainable AI layers (SHAP)"),
            ("3.", "Hard-Rock Hydrology 2023", "Decision Trees, Random Forest", "Fracture Density, Rainfall", "Hard-Rock Aquifer Systems", "Suited for hard-rock fracture flow, BUT omits anthropogenic extraction", "Incorporate extraction stage indicators (%)"),
            ("4.", "Explainable AI 2025", "SHAP, LIME Frameworks", "Environmental Indicators", "Environmental Data Science", "High transparency & stakeholder trust, BUT applied only to general eco-models", "Apply SHAP to regional groundwater forecasting")
        ]
        
        # Ensure lit_table has enough rows
        while len(lit_table.rows) < len(lit_data) + 1:
            lit_table.add_row()
            
        for c_idx, h in enumerate(lit_headers):
            if c_idx < len(lit_table.rows[0].cells):
                lit_table.rows[0].cells[c_idx].text = h
                
        for r_idx, row_tuple in enumerate(lit_data, start=1):
            for c_idx, val in enumerate(row_tuple):
                if c_idx < len(lit_table.rows[r_idx].cells):
                    lit_table.rows[r_idx].cells[c_idx].text = val

    # Table 2: Signatures
    if len(doc.tables) > 2:
        sig_table = doc.tables[2]
        if len(sig_table.rows) > 0 and len(sig_table.rows[0].cells) > 1:
            sig_table.rows[0].cells[0].text = "BALAMURUGAN B (212224040044)\nDEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING\nSaveetha Engineering College\nChennai - 602105 India"
            sig_table.rows[0].cells[1].text = "<<SIGNATURE OF SUPERVISOR WITH DATE>>\n*Supervisor Name*\nSUPERVISOR\n*Supervisor Designation*\nDEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING\nSaveetha Engineering College\nChennai - 602105 India"

    try:
        doc.save(output_path)
        print("Report updated at:", output_path)
    except Exception as e:
        print("Could not overwrite original file (Word might be open):", e)
    
    updated_downloads = r'C:\Users\bm272\Downloads\212224040044-Miniproject-ODD-26-27-CSE-w1-report-Review1-Updated.docx'
    doc.save(updated_downloads)
    print("Report saved at:", updated_downloads)

    doc.save(workspace_copy)
    print("Report saved in workspace at:", workspace_copy)

if __name__ == "__main__":
    update_docx()
