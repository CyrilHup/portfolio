# Portfolio selection and project review

Reviewed 8 October 2026 for an English/French portfolio aimed at research and AI roles.

This is a selection and presentation review, not a full security, scientific or code-quality audit. I inspected authenticated GitHub metadata, public source, and local project documentation/code/artifacts in the Code, INSA, POSTECH and ÉTS folders. I did not retrain models, independently reproduce research results, test every application, or change the source projects. No portfolio commit, push or publication was performed.

## Included

| Project | Why it earns a place | What should improve next |
| --- | --- | --- |
| Recoverable TTA state | The strongest research record: experiment code, configurations, evidence artifacts, limitations and a paper draft. | Write a short public case study with the problem, one interpretable figure, exact experimental scope and bounded findings. Confirm what research artifacts can be made public. The carousel now uses a simplified implementation diagram and a replot of the existing event CSV with the legend outside the data. Captions distinguish snapshots-enabled architecture from the snapshots-disabled B3/P1_off comparison. |
| Facial expression recognition | A real CV pipeline from a custom CNN to webcam inference and ONNX export. | The portfolio now has a selected synthetic-person demonstration with real face/hand inference. Fix the verified RGB/CLAHE preprocessing discrepancies before making stronger recognition claims, then add a reproducible environment, README and frozen checkpoint-to-dataset/label-map record. Distinguish validation accuracy from held-out test performance. Benchmark ONNX on named hardware with warm-up, repeats and latency distributions. |
| Système pédagogique | Substantial collaborative work in an AI application, with a public interface and contextual tutor code. | Write a contribution statement identifying owned features and decisions. The public diagnostic simulator is now shown before and after an answer, explicitly labeled as scripted. A safe authenticated learning/tutor demo remains useful. Product examples and scores do not demonstrate learning efficacy or recommendation quality. |
| Sport Calendar | Substantial personal software connecting plan logic, UI, account data and external integration. | Simplify the visual hierarchy: the current screen has many colors, emoji, badges, nested boxes and truncated session titles. Record a safe move/swap integration check before making live Garmin claims. The carousel retains the user-approved weekly planning preview, then shows the actual 90-day load chart and Garmin telemetry. Review overstated physiological explanations separately; estimated indicators are not direct physiological measurements. |
| Route Optimizer | A concrete visual product with file imports, map display and exports. | Lead with a saved sample route, clearer vehicle capability labels and an actual export example. Never call the default OSRM profile truck-safe; HGV routing needs the optional provider. The current generic boxed UI can be made more distinctive through one focused map workflow. |

## Held out or lower priority

| Project | Evidence / selection reason | Path to a stronger portfolio entry |
| --- | --- | --- |
| POSTECH DDP/DALI lab | User-confirmed coursework on a supplied framework. The brief assigns process launch/setup/teardown, model wrapping, distributed loading, and DALI pipeline/loader implementation. Included as a skills/coursework note, not a full featured project. | Preserve attribution. The report records successful one-GPU checks and an expected two-GPU failure on a one-GPU machine; demonstrate an actual multi-GPU run before claiming scaling. |
| IMDb sentiment classification | Valid relevant coursework, with an individual report, notebook and plots; less distinctive than the selected CV and TTA work. | A compact comparison of baselines, splits, model variants and error analysis could justify a sixth entry focused on experimental reasoning. |
| Projet_reseau | Collaborative networked extension to the Pygame RTS. Source and the individual report support Python-side state exchange/broadcast work, but some entity-creation synchronization remains incomplete; README still has TODO sections. | Combine with the base game as one honest prototype case study, credit the group and owned network work, finish the rationale and show a two-client demo. |
| HCI / ZenScreen | Homepage source says core features are still being built. | Finish one working user journey and show it; remove unsupported feature promises. |
| Pygame RTS (`Projet_python_3A_upgrade`) | Promising gameplay/A* implementation, but weak onboarding, no dedicated gameplay capture, and a committed virtual environment. | Document controls and setup, capture gameplay, separate project dependencies from the repository, explain AI/pathfinding behavior. |
| 4D Minesweeper (`4d chess`) | Distinctive game concept, but private source and no existing local interface image in the inspected materials. | Rename it consistently, add an explanatory slice-navigation demo and a legal reproducible public-safe sample. |
| TCG Insa | Technically substantial automation/optimization, but private, account-centric and less relevant to the research-first page. | Create an anonymized simulation/demo and explain constraints, bounded search and its assumptions. Do not use synthetic scores as evidence of live Elo improvement. |
| Small automation utilities | Many overlap or need a more compelling purpose and demonstration than the selected projects. | Revisit only when there is a clear problem, useful result and reproducible example. |
| Old portfolio / portfolio_2 | One old contact component links to the LinkedIn homepage; the other includes placeholder names, email and cybersecurity copy. | Replace invented details and generic template text. They are not reliable biography sources. |
| OpenSyllabus / Symfony | Separate from Twiny. Local Symfony 6.4 code and history show curriculum fields/totals, course-record CRUD, search and navigation. The user confirms implementing nearly all code in a nominal group project. Mentioned in earlier engineering work. | Strong candidate for another featured entry: capture a complete curriculum/course-management journey and explain the owned implementation. The CV's broader migration/production-release claim was not independently established here. |
| no_waste | A distinct recycling-point map plus scrape → geocode → deduplicated database import pipeline, supported by source and README. No working interface capture was established in this review. | A good additional data-engineering/geospatial case study: demonstrate the map, record data provenance/update policy, describe ingestion and deduplication, show one measured coverage/quality check. |
| consulting / Client Reporting Automation | README describes a synthetic-data prototype. Useful reporting/data-pipeline work, but not evidence of delivered client impact. | Show a synthetic input-to-report example with clear labels, validation and failure handling; avoid presenting simulated impact as customer results. |
| push_up | Native Android progressive challenge application, relevant to mobile development but less distinctive for a research-first selection. | Capture the progression flow, explain persistence and the native implementation; keep as a secondary mobile example. |
| code_to_gpt | Tkinter/Flask code-selection and export tool. Useful developer tooling but narrower than the five primary entries. | Show a safe sample repository and exported output, document inclusion/exclusion rules and file-size handling. |
| FARM / projet_max, Drunk variants | Local presence does not establish sole authorship; remotes/history involve Max and Clément, with pre-existing local changes. | Confirm and describe personal contributions before inclusion. |
| data-scraping / data modif | Documentation marks these as merged or deprecated in favor of no_waste. | Present the maintained successor, not several duplicate entries. |

## Where the presentation feels generic

This is a judgment about the visible text and design, not proof that AI authored it.

- The facial project's `ONNX_README.md` makes blanket claims such as 2–3× faster inference and unchanged accuracy. These need measured, configuration-specific support. Its many decorative headings, emoji and expected-output blocks obscure the actual evidence.
- Route Optimizer's README and interface use broad feature lists and generic boxed sections. Its genuinely useful workflow—import stops, inspect a route, export—should be the presentation's focus.
- Sport Calendar has useful logic behind an overly busy interface. Fewer competing colors and badges would make a screenshot easier to understand and would fit the user's preference for restraint.
- Project descriptions should say what was implemented and tested. Avoid unsupported words such as “advanced,” “optimal,” “production-ready,” or universal speed/accuracy promises.

## Evidence and visual provenance

Public evidence:

- [GitHub profile](https://github.com/CyrilHup).
- [Facial project](https://github.com/CyrilHup/real_time_facial_expression_recognition_for_automatic_emoji_matching), especially `model.py`, `app_v4.py`, `report/report.tex` and `image.png`.
- [Educational platform](https://github.com/maxp45160-pixel/systeme-pedagogique), `PRODUCT.md`, `app/src/app/api/tutor/route.ts`, public landing page and Cyril-authored commit history. The local history includes navigation/interface work (`66e6f87`) and metadata/output work (`702cc86`). Commit counts were not used as a skill rating.
- [Sport Calendar](https://github.com/CyrilHup/app_sport_calendar), local README and package manifest.
- [Route Optimizer](https://github.com/CyrilHup/maps_tourn-es_camions), README, routing service and sample locations.
- [Personal POSTECH lab](https://github.com/CyrilHup/lab4_deeplearningimplementation) and [course repository](https://github.com/Postech-25F-CSED490F/CSED490F_DDP_DALI_Training). Shared blob: `39cd9688c812fdf9122b19bad54b1e03d5aa62c5`.
- [LinkedIn search result](https://fr.linkedin.com/in/cyril-hup-98492330a) matches Cyril Hup and INSA Centre Val de Loire. Direct fetching was blocked by LinkedIn; ownership was inferred from the matching public result.

Local academic evidence:

- `C:\Users\cyril\OneDrive\Documents\01_Etudes\Double_Diplome_ETS\MGL870_Architecture_Logicielle\Projet_Individuel\README.md` and `results\failure_comparison_v1\recovery_timeline.png`.
- `C:\Users\cyril\OneDrive\Documents\01_Etudes\Postech_Echange_Coree\Cours\Deep_learning\Final_project\model.py`, `report.tex`, `ONNX_README.md`, and `image.png`.
- `C:\Users\cyril\OneDrive\Documents\01_Etudes\INSA\4A\deeplearning\Projet\rapport.tex` and `figures\`.

| Site asset | Provenance and scope |
| --- | --- |
| `tta-overview.svg` | Portfolio explanation drawn from the current manuscript and implementation, not an experimental result. Shows P1 with snapshots enabled, shared GPU and surviving-controller assumption. |
| `tta-recovery-clear.png` | Replotted from all 10 fault rows in the existing `failure_comparison_v1/trials.csv`; no new experiment or modified values. Legend moved outside the plot, all four event types listed (the old legend omitted B replies when the first row had none). CSV SHA256: `1a03ce50d55bfc73b31b3ef179bc01879c9e2761a201567574373e81b5a345a3`. Both arms disable snapshots in this comparison. |
| `expression-smirk-hands-demo.png` | Selected fictional portrait generated/edited with built-in imagegen, then processed by the actual `emotion_model_best.pth`, `app_v4.py` classifier, facial features and MediaPipe hand recognizer. Real output: `Smug + Peace`, facial adjusted score 79.162%, one hand recognized as `peace`. App drawing functions render the interface; the demo wrapper makes emoji smaller and moves score bars into free space to avoid covering face/hand. Header discloses synthetic input and replaces FPS with a still-demo label. No source-project files edited. |
| `expression-training.png` | Original `image.png` from the local project/public repo. Existing training/validation plot, not a new benchmark. |
| `twiny-question.png`, `twiny-result.png` | Actual public simulator before/after selecting the correct Python-list answer. Preset content and local UI state, no LLM call or student record. A `SCRIPTED DEMO` badge is added for disclosure; browser zoom fits each into a 1440×900 viewport. |
| `pedagogy.png` | Public landing page, October 2026. |
| `sport.png` | Anonymous local weekly planning preview (1440×900), labeled as a plan preview without Garmin records. Retained at the user's request. |
| `sport-stats.jpg`, `sport-garmin.jpg` | Actual user-owned connected Opera session at `appsportcalendar.vercel.app`, captured at the user's request. Statistics were scrolled to the 90-day CTL/ATL/TSB chart (1585×991); the portfolio image stage frames the chart area, while enlargement retains the complete original screenshot. Telemetry uses the visible “Conformes” filter (13 of 137 sessions), 1425×891. These are real account records and modeled indicators. No manual sync, move, link or workout-write action was taken; history display does not verify those write flows. Temporary viewport override was reset and planning restored. Local portfolio only; publication remains pending. |
| `routes-optimized.png`, `routes-export.png` | Real local app calculation after importing five public sample stops: OSRM estimate 116.4 km, 1 h 59 min. The second image shows its export dialog; generated PDF/GPX files were not verified. Both captures 1440×900 with browser-scale adjustment; map attribution retained. |

Rejected intermediate views remain outside the carousel: old dense research figures, smiling facial examples that fail expression recognition, Sport plan/list views and the dense top-of-statistics view, and earlier map captures. Their removal from the carousel does not alter the underlying projects or conceal the failures recorded below.

## Decisions and open points

The website includes five projects, English/French pages, manual carousels with switching captions, image enlargement, source links, background/experience/skills and contacts. Image stages keep a fixed 16:10 ratio; portrait/training figures retain their native proportions. The statistics stage intentionally frames the actual chart to reduce surrounding clutter; enlargement shows the original capture. Broader skills also cover CV-listed work/coursework, with no numeric proficiency bars. The research entry intentionally has no broken public source link.

User-provided choices: research/AI audience, English with a French version, connected GitHub, individual authorship of the facial project, confirmation that the current educational platform is Twiny, `cyril.hup@gmail.com`, classic restrained design, selective projects, candid feedback. The user also confirms writing nearly all OpenSyllabus code and rebuilding the earlier Python route optimizer with the current technology. The LinkedIn match and exact individual scope within Twiny remain worth confirming. Publication is pending the supplied AGENTS.md rule requiring confirmation of the target before publishing; no source project needs modification to finish this draft.

## Portfolio verification

The local English/French pages passed HTTP and runtime checks, every carousel image and changing caption, wrapping controls, arrow-key navigation and focus retention, in-page link targets, expandable project notes, image viewer open/Close/Escape behavior, responsive width checks (English 390/768/1440 pixels; French 320/390/768/1440) and 200% text-size overflow checks. Language links preserve the current section in both directions. Desktop, mobile, background and the final statistics frame were visually inspected. These checks apply to the portfolio, not to the underlying projects.

## POSTECH assignment clarification

The user confirmed that the main framework was supplied and that they completed the assigned questions. The brief is `C:\Users\cyril\OneDrive\Documents\01_Etudes\Postech_Echange_Coree\Cours\Deep_learning\labs\W4_DDP_DALI_Training.pptx`, especially slides 10–29.

- P0: fix the launch/Nsight command and profile DataParallel.
- P1–P5: spawn one DDP process per GPU, initialize TCP/NCCL and bind the device, destroy the process group, wrap the model, and shard CIFAR inputs through `DistributedSampler`.
- P6–P7: implement the DALI `CifarPipeline` and expose its loader.
- Follow-up requirements: run the supplied cluster jobs, inspect Nsight/utilization and compare approaches; these requirements are not by themselves evidence of completed cluster measurements.

The local implementation report (`...\CSED490F_DDP_DALI_Training-main\CSED490F_DDP_DALI_Training-main\report.tex`, sections around lines 315–545) reports all assigned implementation checks passed on one GPU. It records that a two-GPU local test failed because the RTX 3060 Laptop environment exposes one GPU. Neither that record nor the portfolio review establishes a distributed performance improvement. Matching personal/course source files was not a valid basis for attributing them to someone else.

## Facial demonstration: observed limitations and next fix

Three generated input poses were used: a broad smile without a hand, a broad smile with a peace sign, and a targeted asymmetric closed-mouth smirk with the same peace-sign hand. The final pose was deliberately selected to illustrate the app's `Smug + Peace` output; it is not a randomly sampled evaluation or proof of general recognition quality. The smiling examples predicted Contempt at 83.645% (original-size no-hand input) and 61.537% (640-wide hand input). These are app-adjusted softmax scores, not calibrated probabilities of correctness. No prediction was relabeled or score invented.

The 640-wide input follows the width requested by the app's webcam setup and retains aspect ratio. At full image resolution, Haar also falsely detects the folded-hand area as a face; at 640-wide it detects only the actual face. MediaPipe's actual gesture smoothing receives three repeated observations of the same still before confirming peace. The displayed hand confidence comes from MediaPipe handedness, not a calibrated gesture-accuracy score. This is not a video or throughput benchmark.

Verified preprocessing discrepancies:

- `app_v4.py:1276` creates RGB input, and lines 1312–1318 pass that RGB face crop to `predict`; `preprocess` at line 348 swaps BGR→RGB again. The SE training notebook reads RGB images.
- `app_v4.py:349–353` applies per-channel CLAHE, while matching `training.ipynb` cell 4 sets `USE_CLAHE=False` and validation transforms normalize without CLAHE.
- Explicit training and app class maps agree; the checkpoint has eight classes, three channels, 75×75 input, and SE architecture. The checkpoint lacks an embedded class map, so exact training provenance should still be frozen.
- The original app draws its face rectangle with a +35-pixel offset without adding a 35-pixel image border, and the combined emoji/score bars overlap face/hand. The portfolio demo repositions those overlays for clarity; the source app still needs a UI fix.

These source discrepancies could contribute to the recognition errors, but their separate effects have not been measured. Prioritize a preprocessing parity check on the same fixed inputs, then a labeled held-out evaluation. The original project remains unchanged, including its pre-existing local edits.

The inference runtime is an isolated portfolio Python 3.12 environment using OpenCV 4.11.0, MediaPipe 0.10.21, NumPy 1.26.4 and existing compatible Torch 2.14.0+cu126 packages. CPU, model eval mode, no-grad, TTA enabled, RGB 75×75 path. Original Python 3.14 environment was not modified. Input/checkpoint/source hashes, actual class scores, feature values and hand landmarks are recorded locally in `site/expression-smirk-hands-demo-output.json`; checkpoints and account tokens are not served.

Image brief (built-in imagegen): fictional clean-shaven adult man, front-facing and evenly lit, one unobstructed peace-sign hand to the right (index/middle extended, other fingers folded), then preserve the pose/composition and replace only the broad smile with an asymmetric closed-mouth smirk. No UI, emoji, text or scores were generated by imagegen.

## GitHub profile update

After the user's explicit approval to refresh profile-edit permission, GitHub authorization completed. The bio was updated through the API and read back as: `INSA CVL / ÉTS student · Former POSTECH exchange student`. No repositories were committed or pushed.

## CV, professional experience and inventory coverage

The research CV and its LaTeX source were found at `C:\Users\cyril\OneDrive\Documents\01_Etudes\Double_Diplome_ETS\Recherche\cv_recherche.pdf` and `cv_recherche.tex` (modified September 9, 2026). No local Dropbox folder was found; the user subsequently directed the search to this ÉTS folder. The CV is a first-person biography source, not an independent verification of all results.

Education dates and the Nokia internship (April–August 2026) are taken from that CV. The public page describes internal web/data tooling with React, TypeScript and Python in general terms. It includes no proprietary code, screenshot, product architecture or performance numbers. The CV's initiated document-ingestion workflow is not presented as a completed deployment. The CV's quantization/pruning interests are not presented as demonstrated implementation skills. Language copy uses the reported TOEIC 990/990 score without treating TOEIC as a separate certification of C2 speaking ability.

The CV's route-stack discrepancy is resolved by the user's confirmation that the earlier Python project was rebuilt using React/TypeScript. OpenSyllabus is distinct from Twiny; the user confirms doing nearly all its code. The strategy game was located in `INSA\3A\S1\Projet_python_upgrade` (CyrilHup/Projet_python_3A_upgrade), with a separate collaborative networked extension in `INSA\3A\S2\Projet_reseau`. The upstream `openage` checkout is not attributed to Cyril.

The fresh `C:\Users\cyril\code` inventory covered top-level folders, remotes and available README/source entry points. It complements the earlier GitHub/INSA/POSTECH/ÉTS review; it is not an exhaustive audit of every file. Core candidates are covered in the tables above. Other folders are duplicates/backups or small experiments: `TCG insa-backups`, `demineur`, `demineur_2`, `duolingo`, `duolingo-2`, `test_globe`, `test_vacances`, `test-2`, `dev`, `re`, `mobile`, `namer.ai`, `killer`, `pdf compressor`, `auto_uploader`, `auto-tik-tok`, `autoTHALES`, `insta_prout`, `colloc`, and mixed projects under `max`. Their presence alone is insufficient to infer authorship, completion or portfolio value. Account-centric rental/social/application automation is held out until a clear, public-safe demonstration and personal contribution are established.

The strongest next featured entries are **OpenSyllabus** (owned full-stack coursework), **the RTS/network prototype** (AI/pathfinding and networking), and **no_waste** (data ingestion plus geospatial software). IMDb sentiment analysis is a useful alternative if the goal is to show more controlled ML comparisons rather than broader engineering. The existing five remain the lead selection because they provide distinct current examples with actual visual evidence; Nokia broadens the experience section rather than becoming a screenshot-based project.

The CV lists `linkedin.com/in/cyril-hup`; the existing public-search match uses `cyril-hup-98492330a`. Both direct fetches are blocked by LinkedIn. The searched matching profile remains in the page, with ownership still unconfirmed. Neither URL was silently treated as verified from a successful direct fetch.

## Public wording after the user's editorial feedback

The public page now leads with capabilities, implementation and personal contributions. Removed repeated audit-style additions about incomplete cases, source disclosure, untested flows and the distinction between the two education projects. Those findings remain in this review. Captions retain useful image context: synthetic person with real predictions, scripted diagnostic demo, modeled load curves, and a car-route estimate. None of the removed warnings is replaced by an unsupported success claim. Background combines technical skills, internship experience, earlier engineering work and CV-reported leadership (cheerleading team lead and cooking-association president).
