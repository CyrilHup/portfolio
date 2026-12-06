import pdfplumber
from pathlib import Path
pdf_path=Path(r'C:\Users\cyril\OneDrive\Documents\01_Etudes\Double_Diplome_ETS\MGL870_Architecture_Logicielle\Projet_Individuel\output\pdf\icsa_saip_draft\icsa_saip_draft.pdf')
with pdfplumber.open(pdf_path) as pdf:
    for number,page in enumerate(pdf.pages,1):
        text=page.extract_text() or ''
        if 'Independent emitter' in text:
            print('Architecture page',number,'dimensions',page.width,page.height)
            print(text[:2200])
            print([(w['text'],round(w['x0']),round(w['top']),round(w['bottom'])) for w in page.extract_words() if w['text'] in ['Independent','emitter','Fig.','P1','persistence','enabled.']][:18])
