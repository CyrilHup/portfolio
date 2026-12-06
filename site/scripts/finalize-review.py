from pathlib import Path

root=Path(__file__).resolve().parents[2]
path=root/'PROJECT_REVIEW.md'
text=path.read_text(encoding='utf-8')
text=text.replace('The lead figure now uses the manuscript architecture, with spacing adjusted in the portfolio copy; the detailed recorded timeline is available through a separate viewer.', 'The carousel now uses a simplified implementation diagram and a replot of the existing event CSV with the legend outside the data. Captions distinguish snapshots-enabled architecture from the snapshots-disabled B3/P1_off comparison.')
text=text.replace('Add a short consented demo, a reproducible environment, a README and a frozen checkpoint-to-dataset/label-map record.', 'The portfolio now has a selected synthetic-person demonstration with real face/hand inference. Fix the verified RGB/CLAHE preprocessing discrepancies before making stronger recognition claims, then add a reproducible environment, README and frozen checkpoint-to-dataset/label-map record.')
text=text.replace('Add a safe demo of the actual learning flow.', 'The public diagnostic simulator is now shown before and after an answer, explicitly labeled as scripted. A safe authenticated learning/tutor demo remains useful.')
text=text.replace('Show one clear planning task in a demo.', 'The portfolio now leads with real statistics and recorded Garmin telemetry rather than redundant plan/list screenshots. Review overstated physiological explanations separately; estimated indicators are not direct physiological measurements.')
start=text.index('| Site asset |')
end=text.index('\n## Decisions and open points',start)
table='''| Site asset | Provenance and scope |
| --- | --- |
| `tta-overview.svg` | Portfolio explanation drawn from the current manuscript and implementation, not an experimental result. Shows P1 with snapshots enabled, shared GPU and surviving-controller assumption. |
| `tta-recovery-clear.png` | Replotted from all 10 fault rows in the existing `failure_comparison_v1/trials.csv`; no new experiment or modified values. Legend moved outside the plot, all four event types listed (the old legend omitted B replies when the first row had none). CSV SHA256: `1a03ce50d55bfc73b31b3ef179bc01879c9e2761a201567574373e81b5a345a3`. Both arms disable snapshots in this comparison. |
| `expression-smirk-hands-demo.png` | Selected fictional portrait generated/edited with built-in imagegen, then processed by the actual `emotion_model_best.pth`, `app_v4.py` classifier, facial features and MediaPipe hand recognizer. Real output: `Smug + Peace`, facial adjusted score 79.162%, one hand recognized as `peace`. App drawing functions render the interface; the demo wrapper makes emoji smaller and moves score bars into free space to avoid covering face/hand. Header discloses synthetic input and replaces FPS with a still-demo label. No source-project files edited. |
| `expression-training.png` | Original `image.png` from the local project/public repo. Existing training/validation plot, not a new benchmark. |
| `twiny-question.png`, `twiny-result.png` | Actual public simulator before/after selecting the correct Python-list answer. Preset content and local UI state, no LLM call or student record. A `SCRIPTED DEMO` badge is added for disclosure; browser zoom fits each into a 1440×900 viewport. |
| `pedagogy.png` | Public landing page, October 2026. |
| `sport-stats.jpg`, `sport-garmin.jpg` | Actual user-owned connected Opera session at `appsportcalendar.vercel.app`, captured at the user's request. Statistics show recorded activity aggregates and modeled indicators; telemetry uses the visible “Conformes” filter (13 of 137 displayed sessions). Real account history, not synthetic fixture data. Same capture viewport and near-16:10 images (1425×891). No manual sync, move, link or workout-write action was taken; existing history display does not verify those write flows. Original planning/all-filter view restored afterward. Local portfolio only; publication remains pending. |
| `routes-optimized.png`, `routes-export.png` | Real local app calculation after importing five public sample stops: OSRM estimate 116.4 km, 1 h 59 min. The second image shows its export dialog; generated PDF/GPX files were not verified. Both captures 1440×900 with browser-scale adjustment; map attribution retained. |

Rejected intermediate views remain outside the carousel: old dense research figures, smiling facial examples that fail expression recognition, Sport plan/list/default calendar, and earlier map captures. Their removal from the carousel does not alter the underlying projects or conceal the failures recorded below.
'''
text=text[:start]+table+text[end:]
text=text.replace('The website includes five projects, project notes, expandable images, source links, background/skills and contacts.', 'The website includes five projects, manual carousels with switching captions, image enlargement, source links, background/skills and contacts. Image stages keep a fixed 16:10 ratio without cropping away scientific labels or app controls; portrait/training figures retain their native proportions within the stage.')
text=text.replace('all five primary image loads', 'every carousel image and changing caption, wrapping controls, arrow-key navigation and focus retention')
text += '''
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
'''
path.write_text(text,encoding='utf-8')
readme=root/'README.md'
body=readme.read_text(encoding='utf-8')
body=body.replace('Each project has an existing artifact or a real interface capture, an expandable note, and a public source link where one exists.', 'Each project has a manual image carousel with explanatory captions and enlargement, an expandable note, and a public source link where one exists.')
body=body.replace('The site contains no downloadable checkpoints, research data, private accounts or credentials.', 'The site contains no downloadable checkpoints, raw research data or credentials. Sport captures show the user-requested view of their own recorded history; the facial portrait is AI-generated with actual app inference and a disclosed presentation layout.')
readme.write_text(body,encoding='utf-8')
