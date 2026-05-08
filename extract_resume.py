import pdfplumber
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

pdf_path = r'C:\Users\wm080\.qclaw\workspace\homepage\resume.pdf'
pdf = pdfplumber.open(pdf_path)

for i, page in enumerate(pdf.pages):
    text = page.extract_text()
    print(f'=== Page {i+1} ===')
    print(text if text else '(empty)')
    print()

pdf.close()
