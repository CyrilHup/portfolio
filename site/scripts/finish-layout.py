from pathlib import Path
stylesheet=Path(__file__).resolve().parent.parent/'dist/styles.css'
with stylesheet.open('a',encoding='utf-8') as file:
    file.write('''
/* A wide surface keeps scientific architecture labels readable. */
#tta{grid-template-columns:1fr;gap:30px}
#tta .project-copy{display:grid;grid-template-columns:.83fr 1.17fr;column-gap:64px;align-items:start}
#tta .project-meta{grid-column:1/-1}
#tta h3{grid-column:1;grid-row:2/5}
#tta .project-copy>p:not(.tech){grid-column:2;grid-row:2;margin-top:20px}
#tta .tech{grid-column:2;grid-row:3;margin:6px 0 15px}
#tta details{grid-column:2;grid-row:4}
#tta figure{width:100%}
#tta .image-button{padding:22px}
#tta .image-button img{max-height:none}
.figure-link{border:0;border-bottom:1px solid var(--ink);padding:0;background:transparent;color:var(--ink);font:inherit;font-size:14px;cursor:pointer;margin-top:12px}
.figure-link:hover{color:var(--accent)}
@media(max-width:850px){#tta .project-copy{column-gap:32px}}
@media(max-width:620px){#tta .project-copy{display:block}#tta .project-copy>p:not(.tech){margin-top:0}#tta .image-button{padding:10px 6px}}
''')
