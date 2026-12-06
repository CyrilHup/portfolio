"""Keep public portfolio copy focused on work and skills; audit stays separate."""
from pathlib import Path
import json
import re

root = Path(__file__).resolve().parents[1] / 'dist'
path = root / 'index.html'
text = path.read_text(encoding='utf-8')
text = re.sub(r'<p class="selection-note">.*?</p>\s*', '', text)
text = re.sub(r'(<div class="intro-bottom"><p>).*?(</p>)', lambda m: m[1] + 'I train vision models and build web and data tools. Master’s student at ÉTS, former software engineering intern at Nokia.' + m[2], text, count=1)
notes = {
 'tta': [
  'Individual MGL870 research project. I implemented and compared frozen, shared-state, isolated-state and stream-affinity strategies for test-time adaptation on CIFAR-10-C.',
  'The work combines model adaptation, concurrent serving, state snapshots and worker recovery. Experiment scripts, versioned configurations and analysis notebooks track predictive quality, latency, goodput and recovery events. The architecture uses separate stream owners on a shared GPU, with a surviving controller coordinating recovery.',
  'Individual research · MGL870'
 ],
 'expression': [
  'I designed and trained a CNN with Squeeze-and-Excitation attention, then connected it to a webcam interface: face detection, expression inference, gesture recognition and emoji combinations.',
  'The project includes an ONNX inference path, MediaPipe face and hand landmarks, temporal smoothing and an interactive display. The training report records a best validation accuracy of 82.13%.',
  'Individual POSTECH course project.'
 ],
 'pedagogy': [
  'The application combines a learning-state model, contextual recommendations and a streaming tutor. My contributions to the shared repository include interface changes, navigation and page metadata.',
  'The images follow the public diagnostic demonstration from a Python question to its explanation, then show the website introducing the platform.'
 ],
 'sport': [
  'I built the calendar around my trail-running preparation, with weekly planning, flexible strength sessions, GPX imports, account data and an Android app through Capacitor.',
  'The software connects planning and Garmin activity history, and coordinates workout identifiers across calendar and server operations. The images show the weekly plan, modeled training-load trends and recorded activity telemetry.'
 ],
 'routes': [
  'I rebuilt my earlier Python route-planning project in React and TypeScript. The interface supports French address search, CSV/Excel/JSON imports, route visualization and PDF/GPX export.',
  'Routing uses OSRM’s car profile, with an optional OpenRouteService HGV profile for truck-aware routes.',
  'Map data © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>.'
 ]
}
for project, paragraphs in notes.items():
    pattern = rf'(<article[^>]*id="{project}"[\s\S]*?<div class="detail-copy">)([\s\S]*?)(</div></details>)'
    content = ''.join(f'<p>{p}</p>' for p in paragraphs)
    text, count = re.subn(pattern, lambda m: m[1] + content + m[3], text, count=1)
    assert count == 1, project
text = re.sub(r'(<div class="experience"[\s\S]*?<p>Software Engineering Intern</p><p>).*?(</p>)', lambda m: m[1] + 'Built internal web and data tools with React, TypeScript and Python, focusing on data processing, visualization and usable interfaces.' + m[2], text, count=1)
text = re.sub(r'<p class="skills-context">.*?</p>', '<p class="skills-context">Outside engineering, I have led a cheerleading team and served as president of a cooking association.</p>', text)
text = text.replace('In a group OpenSyllabus course project, I implemented most of the code: Symfony/PHP features for course records, curriculum fields, search and navigation. It is distinct from Twiny.', 'In a group OpenSyllabus course project, I implemented most of the code: Symfony/PHP features for course records, curriculum fields, search and navigation.')
text = text.replace('I also worked on a Pygame strategy-game prototype and its collaborative networked extension, including unit behavior, pathfinding and game-state exchange. Some synchronization cases remained unfinished.', 'I also worked on a Pygame strategy-game prototype and its collaborative networked extension, including unit behavior, pathfinding and game-state exchange.')
text = text.replace('For a POSTECH deep-learning lab, I completed a supplied training framework with DDP process setup, model wrapping, distributed data sampling, and DALI preprocessing and loading. The report records checks on one GPU; it does not establish multi-GPU scaling.', 'For a POSTECH deep-learning lab, I completed DDP process setup, model wrapping, distributed sampling and DALI data loading within the supplied framework.')
text = text.replace('<div><dt>Networks &amp; security</dt>', '<div><dt>Collaboration</dt><dd>Technical writing, independent implementation, collaborative software development</dd></div>\n<div><dt>Networks &amp; security</dt>') if '<dt>Collaboration</dt>' not in text else text
path.write_text(text, encoding='utf-8')

galleries = {
 'tta': [
  ['tta-overview.svg', 'From input streams to recoverable model state', 'The controller sends each stream to its own model owner. Each owner adapts independently; writer threads save recovery capsules. Dashed arrows show persistence and recovery, coordinated by the surviving controller on a shared GPU.'],
  ['tta-recovery-clear.png', 'Recovery events across fault trials', 'Each row is a recorded fault trial. Read from admission closure to replacement readiness, reopening and validated replies. B3 uses one shared process; P1_off separates streams, with snapshots disabled in this comparison.']
 ],
 'expression': [
  ['expression-smirk-hands-demo.png', 'AI-generated person · Actual app results', 'A selected still-image demonstration: the saved model predicts “Smug + Peace” with a 79% adjusted facial score. MediaPipe recognizes the peace sign; the interface displays the combined emoji, class scores and hand landmarks.'],
  ['expression-training.png', 'Training a custom vision model', 'Loss, validation accuracy, learning rate and GPU memory across 100 epochs. The project report records a best validation accuracy of 82.13%.']
 ],
 'pedagogy': [
  ['twiny-question.png', 'Twiny’s diagnostic demonstration', 'A scripted, interactive Python question about shared list references. The interface connects an exercise to a diagnostic learning flow.'],
  ['twiny-result.png', 'From an answer to an explanation', 'The scripted demonstration reveals an explanation and a suggested learning direction after the answer.'],
  ['pedagogy.png', 'Introducing the platform', 'The public website presents Twiny’s learning approach. A collaborative product, with my contributions to interface, navigation and metadata.']
 ],
 'sport': [
  ['sport.png', 'The weekly planning view', 'Running, strength work and mobility in one weekly calendar. This local planning preview shows the interface without imported activity history.'],
  ['sport-stats.jpg', 'Training history as a load trend', 'The blue and orange curves show modeled chronic and acute load over 90 days. Their balance is the dashed green curve; gray bars show daily load. Captured from my connected application. Enlarge to see the complete screen.'],
  ['sport-garmin.jpg', 'Planned sessions and Garmin records', 'The telemetry table compares planned sessions with recorded duration, heart rate, elevation and estimated load. Shown with the application’s “Conformes” filter.']
 ],
 'routes': [
  ['routes-optimized.png', 'From imported stops to a calculated route', 'Five sample stops around Paris, with an OSRM car-route estimate of 116.4 km and 1 h 59 min. The map makes the stop order and route visible. © OpenStreetMap contributors.'],
  ['routes-export.png', 'Exporting the route', 'The export interface offers document and route-file options after calculation. © OpenStreetMap contributors.']
 ]
}
js_path = root / 'main.js'
js = js_path.read_text(encoding='utf-8')
js, count = re.subn(r'^const galleries = [\s\S]*?;\s*\n\s*const isFrench', 'const galleries = ' + json.dumps(galleries, ensure_ascii=False, indent=2) + ';\n\nconst isFrench', js, count=1)
assert count == 1
js_path.write_text(js, encoding='utf-8')
# Keep English no-JavaScript captions aligned with the live galleries.
text = path.read_text(encoding='utf-8')
for project, slides in galleries.items():
    file, title, caption = slides[0]
    figure = f'<figure><button class="image-button" data-enlarge aria-label="Enlarge: {title}"><img src="assets/{file}" alt="{title}. {caption}" loading="lazy"></button><figcaption>{title} · {caption}</figcaption></figure>'
    text, count = re.subn(rf'(<article[^>]*id="{project}"[\s\S]*?)<figure>[\s\S]*?</figure>', lambda m: m[1] + figure, text, count=1)
    assert count == 1
path.write_text(text, encoding='utf-8')
