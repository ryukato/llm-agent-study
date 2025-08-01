import pymupdf
import os

pdf_file_path = "data/KCI_FI003103066.pdf"
doc = pymupdf.open(pdf_file_path)

header_height = 80
footer_height = 80

full_text = ''

for page in doc:
    rect = page.rect
    
    header = page.get_text(clip = (0, 0, rect.width, header_height))
    footer = page.get_text(clip = (0, rect.height - footer_height, rect.width, rect.height))
    text = page.get_text(clip = (0, header_height, rect.width, rect.height - footer_height))
    full_text += f"{text}\n------------------------------\n"

pdf_file_name = os.path.basename(pdf_file_path)
pdf_file_name = os.path.splitext(pdf_file_name)[0]

text_file_path = f"output/{pdf_file_name}.txt"
with open(text_file_path, 'w', encoding='utf-8') as f:
    f.write(full_text)