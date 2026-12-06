# Cyril Hup — portfolio

A small static English/French portfolio for research and AI roles. The page uses an editorial list of projects rather than a card grid. Source files are in `site/dist/`; no build or project dependencies are required. `index.html` is English, `fr.html` is French. The header language links preserve the current section.

## Preview

From this folder:

```powershell
python -m http.server 8877 --bind 127.0.0.1 --directory site/dist
```

Open http://127.0.0.1:8877/. Stop the server with Ctrl+C. For hosting, serve the contents of `site/dist/` as static files. Publishing and Git commits are pending user approval.

## Content

- Recoverable state for test-time adaptation, individual ÉTS research project.
- Real-time facial expression recognition, individual POSTECH course project (authorship confirmed by the user).
- Twiny / Système pédagogique, collaborative AI product.
- Sport Calendar, personal training software.
- Route Optimizer, personal map interface.

Each project has a manual image carousel with explanatory captions and enlargement, an expandable note, and a public source link where one exists. The private research repository has no public link. The site contains no downloadable checkpoints, raw research data or credentials. Sport captures show the user-requested view of their own recorded history; the facial portrait is AI-generated with actual app inference and a disclosed presentation layout.

The background also covers Nokia (general description of internal web/data tooling), engineering education, broader CV-listed skills, and earlier OpenSyllabus/game work. The research CV was found in `01_Etudes/Double_Diplome_ETS/Recherche/cv_recherche.tex`; it is used as a biography source, not copied into the public directory. Source-backed project descriptions and résumé claims are distinguished in the review.

The public GitHub profile is CyrilHup. The email was supplied by the user. The LinkedIn URL was found through public search and matches the name and INSA education, but the account holder has not separately confirmed it.

## Assets and verification

See [PROJECT_REVIEW.md](PROJECT_REVIEW.md) for selection decisions, source evidence, asset provenance and improvement priorities. The screenshots are observations of interfaces, not evidence of backend integration or model performance. Fonts load from Google Fonts with local fallbacks; all project images are local.

`site/scripts/verify-site.cjs` checks the site using the bundled Playwright runtime and installed Edge. Capture helpers use local read-only app previews and fresh anonymous contexts. They are development tools and are outside the served directory.

To regenerate French after an English copy change, update the corresponding translation in `site/scripts/localize.py` and run it with Python. It checks paragraph counts and expected labels to detect drift. Background/copy regeneration order is `expand-background.py`, then `refine-public-copy.py`, then `localize.py`. The middle script keeps public wording focused on skills and implementation; detailed caveats stay in the separate review. The two pages share CSS and carousel behavior; French captions are in `locale-fr.js`.
