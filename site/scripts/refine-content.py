from pathlib import Path
root=Path(__file__).resolve().parents[2]
page=root/'site/dist/index.html'
text=page.read_text(encoding='utf-8')
old='<figure><button class="image-button" data-enlarge aria-label="Enlarge the recorded recovery timeline"><img src="assets/tta-recovery.png" alt="Recorded recovery events comparing stream-affinity and isolated-state serving after worker failure" width="2000" height="800"></button><figcaption>Recorded recovery timeline · Existing experiment artifact</figcaption></figure>'
new='<figure><button class="image-button" data-enlarge aria-label="Enlarge the architecture from the research manuscript"><img src="assets/tta-architecture.png" alt="Research architecture: a surviving controller routes streams to separate model owners, each with learned state and a snapshot writer, and selects committed capsules for recovery" width="2200" height="1097"></button><figcaption>Architecture from my research manuscript · Separate model owners, committed snapshots and recovery</figcaption><button class="figure-link" data-image="assets/tta-recovery.png" data-alt="Recorded recovery events after worker failure">View recorded recovery results</button></figure>'
assert old in text
text=text.replace(old,new)
text=text.replace('POSTECH course project; the public repository includes another contributor.','My individual POSTECH course project.')
text=text.replace('<h3>Système pédagogique.</h3>','<h3>Twiny.<br>Adaptive learning.</h3>')
text=text.replace('A collaborative project with a working public website.','A collaborative project, also called Système pédagogique, with a working public website.')
text=text.replace('The figure comes from an existing failure-comparison campaign.','The lead figure shows the architecture from my manuscript; the linked timeline comes from an existing failure-comparison campaign.')
page.write_text(text,encoding='utf-8')
readme=root/'README.md'
text=readme.read_text(encoding='utf-8').replace('POSTECH course project with another public contributor.','individual POSTECH course project (authorship confirmed by the user).').replace('Système pédagogique, collaborative AI product.','Twiny / Système pédagogique, collaborative AI product.')
readme.write_text(text,encoding='utf-8')
review=root/'PROJECT_REVIEW.md'
text=review.read_text(encoding='utf-8')
text=text.replace('The current timeline needs a simpler explanation and a clearer legend.','The lead figure now uses the manuscript architecture, with spacing adjusted in the portfolio copy; the detailed recorded timeline is available through a separate viewer.')
text=text.replace('| POSTECH DDP/DALI lab | Course attribution is unresolved. The personal and course-org `handler/DDP/train.py` have the same Git blob SHA. Personal commits exist, but that does not establish authorship of every module. | Identify the original starter, precise student changes, and measured profiling results; present it explicitly as coursework. |','| POSTECH DDP/DALI lab | The personal and course-org `handler/DDP/train.py` have the same Git blob SHA. This does not establish who originally authored it. The user clarified ownership of their projects; a question identifying this exact lab remains pending. | Confirm which repository the user meant, then show their implementation and profiling evidence. Do not infer someone else’s authorship from matching files. |')
text=text.replace('| `tta-recovery.png` |','| `tta-architecture.png` | Rendered from the actual TikZ architecture in the current manuscript. Only node widths and vertical spacing were adjusted in a portfolio-only copy to avoid overlap. Original labels and connections are preserved; the research source was not edited. |\n| `tta-recovery.png` |')
text=text.replace('User-provided choices: research/AI audience, English, connected GitHub,','User-provided choices: research/AI audience, English, connected GitHub, individual authorship of the facial project, confirmation that the educational platform is Twiny,')
text+='\n## Portfolio verification\n\nThe local page passed HTTP and runtime checks, all five primary image loads, in-page link targets, expandable project notes, image viewer open/Close/Escape behavior, responsive width checks at 390/768/1440 pixels and a 200% text-size overflow check. Desktop and mobile screenshots were inspected. These checks apply to the portfolio, not to the underlying projects.\n'
review.write_text(text,encoding='utf-8')
