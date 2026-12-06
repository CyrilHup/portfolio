from pathlib import Path
source_path=Path(r'C:\Users\cyril\OneDrive\Documents\01_Etudes\Double_Diplome_ETS\MGL870_Architecture_Logicielle\Projet_Individuel\docs\paper\icsa_saip_draft.tex')
source=source_path.read_text(encoding='utf-8')
start=source.index(r'\begin{tikzpicture}')
end=source.index(r'\end{tikzpicture}',start)+len(r'\end{tikzpicture}')
diagram=source[start:end]
# Spacing only for the portfolio figure; preserve all labels and connections.
diagram=diagram.replace('text width=4.0cm','text width=4.6cm')
for old,new in [('(6.1,1.05)','(6.1,0.65)'),('(12.5,1.05)','(12.5,0.65)'),('(6.1,-0.05)','(6.1,-0.85)'),('(12.5,-0.05)','(12.5,-0.85)'),('(9.4,-1.5)','(9.4,-2.5)'),('(16.0,-1.5)','(16.0,-2.5)')]:
    diagram=diagram.replace(old,new)
output=Path(__file__).resolve().parent.parent/'figure-render'
output.mkdir(exist_ok=True)
(output/'tta-architecture.tex').write_text(
    r'\documentclass[tikz,border=8pt]{standalone}'+'\n'+
    r'\usetikzlibrary{arrows.meta,fit}'+'\n'+
    r'\begin{document}'+'\n'+diagram+'\n'+r'\end{document}',encoding='utf-8')
print(output/'tta-architecture.tex')
