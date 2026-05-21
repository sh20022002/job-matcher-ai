import PyPDF2

pdf_path = 'shmuel_toren_resume2026.pdf'
with open(pdf_path, 'rb') as file:
    reader = PyPDF2.PdfReader(file)
    for i, page in enumerate(reader.pages):
        print(f'--- PAGE {i+1} ---')
        print(page.extract_text())
        print()
