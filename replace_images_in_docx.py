import zipfile
import os
import io
from pathlib import Path

BASE_DIR = Path(__file__).parent

def replace_images(docx_path):
    with open(BASE_DIR / "images" / "groundwater_architecture.png", 'rb') as f:
        new_img_bytes = f.read()

    # Read zip contents
    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(docx_path, 'r') as z_in:
        with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as z_out:
            for item in z_in.infolist():
                data = z_in.read(item.filename)
                if item.filename in ['word/media/image1.png', 'word/media/image2.png']:
                    data = new_img_bytes
                z_out.writestr(item, data)

    # Overwrite the target docx file
    with open(docx_path, 'wb') as f:
        f.write(zip_buffer.getvalue())
    print(f"Successfully replaced embedded images in {docx_path} with Groundwater System Architecture Diagram!")

if __name__ == '__main__':
    for path in [
        r'C:\Users\bm272\Downloads\212224040044-Miniproject-ODD-26-27-CSE-w1-report-Review1-Updated.docx',
        str(BASE_DIR / "docs" / "212224040044-Miniproject-ODD-26-27-CSE-w1-report-Review1.docx")
    ]:
        if os.path.exists(path):
            try:
                replace_images(path)
            except Exception as e:
                print(f"Error updating {path}: {e}")
