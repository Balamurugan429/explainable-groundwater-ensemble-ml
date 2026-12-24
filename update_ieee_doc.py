import docx
import os
import zipfile
import io
from pathlib import Path

BASE_DIR = Path(__file__).parent

def update_ieee_doc():
    doc_path = str(BASE_DIR / "docs" / "212224040044-Miniproject-ODD-26-27-CSE-W2a-IEEE-Conf-doc-Review1.docx")
    if not os.path.exists(doc_path):
        doc_path = r'C:\Users\bm272\Downloads\212224040044-Miniproject-ODD-26-27-CSE-W2a-IEEE-Conf-doc-Review1.docx'
    out_path_dl = r'C:\Users\bm272\Downloads\212224040044-Miniproject-ODD-26-27-CSE-W2a-IEEE-Conf-doc-Review1-Updated.docx'
    out_path_ws = str(BASE_DIR / "docs" / "212224040044-Miniproject-ODD-26-27-CSE-W2a-IEEE-Conf-doc-Review1.docx")

    doc = docx.Document(doc_path)

    def set_p(p, text):
        if len(p.runs) > 0:
            p.runs[0].text = text
            for r in p.runs[1:]:
                r.text = ""
        else:
            p.text = text

    # Paragraph mapping for IEEE template
    set_p(doc.paragraphs[0], "Explainable, Extraction-Aware Ensemble Learning for Groundwater Level Prediction and Criticality Classification in Tamil Nadu")
    
    # Author block (P3)
    author_txt = (
        "Balamurugan B\n"
        "Dept. of Computer Science and Engineering\n"
        "Saveetha Engineering College\n"
        "Chennai, India\n"
        "Register No: 212224040044"
    )
    set_p(doc.paragraphs[3], author_txt)
    set_p(doc.paragraphs[4], "")
    set_p(doc.paragraphs[5], "")
    set_p(doc.paragraphs[6], "")

    # Abstract (P8)
    abstract_txt = (
        "Abstract—Groundwater depletion presents an urgent socio-economic and hydrogeological crisis across India, particularly in Tamil Nadu's hard-rock aquifer formations. "
        "Conventional machine learning models in predictive hydrology primarily rely on climate data (rainfall and temperature) while ignoring anthropogenic extraction rates—the true driver of depletion. "
        "Furthermore, prior regional studies in the literature focus on northern alluvial states (Haryana, Rajasthan, Gujarat), leaving southern hard-rock regions understudied. "
        "Additionally, standard deep learning models operate as black boxes, hindering policy adoption. "
        "To resolve these limitations, this paper proposes an Explainable, Extraction-Aware Ensemble Learning Framework for groundwater level forecasting and block-wise criticality classification in Tamil Nadu. "
        "Using Central Ground Water Board (CGWB) and India-WRIS data, we construct extraction-aware features including Stage of Extraction (%), Rainfall Deficit (%), and Multi-Year Trend slope. "
        "Random Forest and XGBoost ensemble regressors are deployed for water level prediction, while a decision pipeline classifies districts into CGWB-compliant Safe, Semi-Critical, and Critical stages. "
        "An Explainable AI (SHAP) layer is integrated to provide feature attribution transparency for local water management."
    )
    set_p(doc.paragraphs[8], abstract_txt)

    # Keywords (P9)
    keywords_txt = "Keywords—Groundwater Prediction, Stage of Extraction, Ensemble Learning, Random Forest, XGBoost, Explainable AI, SHAP, Tamil Nadu, CGWB Criticality."
    set_p(doc.paragraphs[9], keywords_txt)

    # Introduction (P10 & P11)
    set_p(doc.paragraphs[10], "I. INTRODUCTION")
    intro_txt = (
        "Groundwater accounts for over 60% of irrigation and 85% of drinking water in India. In Tamil Nadu, dense agricultural pumping and hard-rock hydrogeology (gneiss and charnockite) have caused severe water table decline. "
        "Predictive hydrology tools are vital for sustainable water management. However, existing ML systems suffer from major gaps: (1) omitting human extraction rates, (2) geographic restriction to northern alluvial aquifers, and (3) black-box opacity. "
        "This project introduces an extraction-aware ensemble framework (Random Forest + XGBoost) coupled with SHAP explainability to forecast groundwater depth (m bgl) and classify criticality across Tamil Nadu blocks."
    )
    set_p(doc.paragraphs[11], intro_txt)

    # Proposed Methodology (P12 to P14)
    set_p(doc.paragraphs[12], "II. PROPOSED METHODOLOGY")
    set_p(doc.paragraphs[13], "A. Feature Engineering & Data Pipeline")
    method_txt = (
        "Data ingested from CGWB and India-WRIS is transformed into an extraction-aware feature matrix: "
        "Stage of Groundwater Extraction (%), Rainfall Deficit (%), Multi-Year Trend Index, and Historical Water Level (m bgl). "
        "Tree-based ensemble models (Random Forest and XGBoost) are trained to predict future water table depths."
    )
    set_p(doc.paragraphs[14], method_txt)

    # Explainability & Criticality (P15 & P16)
    set_p(doc.paragraphs[15], "B. SHAP Explainability & Criticality Classification")
    explain_txt = (
        "SHapley Additive exPlanations (SHAP) calculate local feature attributions, explaining whether water decline in a district is driven by over-extraction or drought. "
        "Districts are categorized into CGWB criticality stages: Safe (<70% extraction), Semi-Critical (70–90%), and Critical (>90% extraction)."
    )
    set_p(doc.paragraphs[16], explain_txt)

    # References (P68+)
    set_p(doc.paragraphs[68], "REFERENCES")
    refs = [
        "[1] IEEE Multi-State Study, \"Multi-State Analysis of Groundwater Levels using Machine Learning in Haryana, Rajasthan, and Gujarat,\" IEEE Conf. Hydroinformatics, 2026.",
        "[2] CGWB, \"Dynamic Groundwater Resources of India Assessment Report,\" Ministry of Jal Shakti, Govt. of India, 2024.",
        "[3] S. Lundberg and S.-I. Lee, \"A unified approach to interpreting model predictions,\" NeurIPS, pp. 4765-4774, 2017.",
        "[4] T. Chen and C. Guestrin, \"XGBoost: A scalable tree boosting system,\" Proc. ACM SIGKDD, pp. 785-794, 2016.",
        "[5] L. Breiman, \"Random Forests,\" Machine Learning, vol. 45, no. 1, pp. 5-32, 2001.",
        "[6] India-WRIS Portal, \"Groundwater level statistics for Tamil Nadu,\" Ministry of Jal Shakti, 2025.",
        "[7] R. S. Singh et al., \"ML applications in hard rock aquifer hydrology,\" J. Hydrol., vol. 612, p. 128150, 2023."
    ]
    for idx, ref in enumerate(refs):
        p_idx = 74 + idx
        if p_idx < len(doc.paragraphs):
            set_p(doc.paragraphs[p_idx], ref)

    try:
        doc.save(out_path_dl)
        print("Saved IEEE doc at:", out_path_dl)
    except Exception as e:
        print("Could not overwrite DL path:", e)

    doc.save(out_path_ws)
    print("Saved IEEE doc in workspace at:", out_path_ws)

    # Replace image inside out_path_ws
    img_path = BASE_DIR / "images" / "groundwater_architecture.png"
    if img_path.exists():
        with open(img_path, 'rb') as f:
            img_bytes = f.read()
        zip_buf = io.BytesIO()
        with zipfile.ZipFile(out_path_ws, 'r') as z_in:
            with zipfile.ZipFile(zip_buf, 'w', zipfile.ZIP_DEFLATED) as z_out:
                for item in z_in.infolist():
                    data = z_in.read(item.filename)
                    if item.filename in ['word/media/image1.png', 'word/media/image2.png']:
                        data = img_bytes
                    z_out.writestr(item, data)
        with open(out_path_ws, 'wb') as f:
            f.write(zip_buf.getvalue())
        print("Updated diagram image in IEEE doc!")

if __name__ == '__main__':
    update_ieee_doc()
