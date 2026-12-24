import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pathlib import Path

BASE_DIR = Path(__file__).parent

dl_pptx = r'C:\Users\bm272\Downloads\212224040044-Miniproject_ODD-26-27-w1-presentation_CSE-Review1-Final.pptx'
dl_pptx_complete = r'C:\Users\bm272\Downloads\212224040044-Miniproject_ODD-26-27-w1-presentation_CSE-Review1-LitReviewComplete.pptx'
ws_pptx = str(BASE_DIR / "docs" / "212224040044-Miniproject_ODD-26-27-w1-presentation_CSE-Review1.pptx")

prs = pptx.Presentation(ws_pptx)

def format_cell(cell, text, bold=False, font_size=11):
    cell.text = text
    for paragraph in cell.text_frame.paragraphs:
        paragraph.font.size = Pt(font_size)
        paragraph.font.name = 'Calibri'
        paragraph.font.bold = bold
        paragraph.font.color.rgb = RGBColor(0x33, 0x33, 0x33)

headers = ['Research', 'Technique', 'Features Used', 'Domain', 'Disadvantage / Advantage', 'Future Direction']

# Slide 11: Paper 1
slide11 = prs.slides[10]
for shape in slide11.shapes:
    if shape.has_table:
        tbl = shape.table
        for c_idx, h in enumerate(headers):
            format_cell(tbl.rows[0].cells[c_idx], h, bold=True, font_size=11)
            
        format_cell(tbl.rows[1].cells[0], 'IEEE Multi-State Study\n(2026)', bold=True, font_size=11)
        format_cell(tbl.rows[1].cells[1], 'Random Forest,\nSupport Vector Regression (SVR)', font_size=10)
        format_cell(tbl.rows[1].cells[2], 'Rainfall, Temperature,\nHistorical Water Depth', font_size=10)
        format_cell(tbl.rows[1].cells[3], 'Northern Alluvial Aquifers\n(Haryana, Rajasthan, Gujarat)', font_size=10)
        format_cell(tbl.rows[1].cells[4], 'Adv: High seasonal accuracy in alluvial plains.\n\nDisadv: Omits human extraction % & Tamil Nadu hard rock.', font_size=10)
        format_cell(tbl.rows[1].cells[5], 'Extend to southern hard-rock aquifers incorporating Stage of Extraction metrics (%).', font_size=10)

# Slide 12: Paper 2
slide12 = prs.slides[11]
for shape in slide12.shapes:
    if shape.has_table:
        tbl = shape.table
        for c_idx, h in enumerate(headers):
            format_cell(tbl.rows[0].cells[c_idx], h, bold=True, font_size=11)

        format_cell(tbl.rows[1].cells[0], 'Deep Learning Hydro\n(2024)', bold=True, font_size=11)
        format_cell(tbl.rows[1].cells[1], 'LSTM Networks,\nArtificial Neural Networks (ANN)', font_size=10)
        format_cell(tbl.rows[1].cells[2], 'Historical Water Depth\nTime-Series, Climate Data', font_size=10)
        format_cell(tbl.rows[1].cells[3], 'Regional Time-Series\nHydrology', font_size=10)
        format_cell(tbl.rows[1].cells[4], 'Adv: Captures non-linear temporal trends.\n\nDisadv: Black-box opacity with high compute & zero XAI.', font_size=10)
        format_cell(tbl.rows[1].cells[5], 'Integrate Explainable AI (SHAP) for transparent decision support for water managers.', font_size=10)

# Slide 13: Paper 3 & 4
slide13 = prs.slides[12]
has_tbl13 = any(s.has_table for s in slide13.shapes)
if not has_tbl13:
    table_shape = slide13.shapes.add_table(2, 6, Inches(0.5), Inches(1.5), Inches(9.0), Inches(4.5))
    tbl13 = table_shape.table
    for c_idx, h in enumerate(headers):
        format_cell(tbl13.rows[0].cells[c_idx], h, bold=True, font_size=11)
        
    format_cell(tbl13.rows[1].cells[0], 'Hard-Rock Hydrology\n(2023)', bold=True, font_size=11)
    format_cell(tbl13.rows[1].cells[1], 'Decision Trees,\nRandom Forest', font_size=10)
    format_cell(tbl13.rows[1].cells[2], 'Fracture Density,\nLineament Buffers, Monsoon Rain', font_size=10)
    format_cell(tbl13.rows[1].cells[3], 'Fractured Granite-Gneiss\nFormations', font_size=10)
    format_cell(tbl13.rows[1].cells[4], 'Adv: Suited for hard-rock fracture flow.\n\nDisadv: Omits anthropogenic draft & web deployment.', font_size=10)
    format_cell(tbl13.rows[1].cells[5], 'Incorporate extraction stage metrics (%) and build real-time interactive decision support systems.', font_size=10)

# Save safely
prs.save(ws_pptx)
print('Workspace PPTX updated successfully.')

prs.save(dl_pptx_complete)
print('Saved to Downloads:', dl_pptx_complete)

try:
    prs.save(dl_pptx)
    print('Updated Final PPTX in Downloads.')
except Exception as e:
    print('Note: PowerPoint has open lock on Final.pptx, complete version saved at:', dl_pptx_complete)
