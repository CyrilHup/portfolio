"""Apply source-grounded CV background to the English static page."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1] / 'dist'
path = root / 'index.html'
text = path.read_text(encoding='utf-8')
about = '''<section id="about" class="about" aria-labelledby="about-title">
<div><div class="eyebrow">Background &amp; experience</div><h2 id="about-title">Computer vision,<br>AI &amp; the systems<br>around them.</h2>
<dl class="timeline">
<div><dt>ÉTS <span>2026–2028</span></dt><dd>Master’s in Software Engineering, thesis track · Montréal</dd></div>
<div><dt>INSA Centre Val de Loire <span>2022–2027</span></dt><dd>Engineering studies in Security &amp; Information Technology · France</dd></div>
<div><dt>POSTECH <span>2025–2026</span></dt><dd>Exchange studies · Deep learning · South Korea</dd></div>
</dl></div>
<div class="about-copy"><p>I’m a French master’s student at ÉTS in Montréal, preparing for research in computer vision and AI at LIVIA. My background combines engineering studies at INSA Centre Val de Loire and an exchange at POSTECH.</p>
<p>I’m interested in vision models, adaptation and efficient inference, alongside the software and experiments needed to understand their behavior.</p>
<div class="experience" id="experience"><h3>Nokia <span>April–August 2026 · France</span></h3><p>Software Engineering Intern</p><p>Built internal web and data tools using React, TypeScript and Python, with work on data processing and visualization. This experience informs my software engineering practice; the proprietary application is described here without screenshots or source code.</p></div>
<h3 class="skills-title">Skills across projects, work &amp; coursework</h3>
<dl class="skills">
<div><dt>Learning &amp; vision</dt><dd><a href="#expression">PyTorch, OpenCV, MediaPipe, ONNX Runtime</a>; Albumentations, TensorFlow</dd></div>
<div><dt>Research practice</dt><dd><a href="#tta">Experiment configuration, evaluation protocols, notebooks, reproducible analysis</a></dd></div>
<div><dt>Web software</dt><dd><a href="#pedagogy">TypeScript, JavaScript, React, Next.js, Node.js, APIs</a></dd></div>
<div><dt>Data &amp; tooling</dt><dd>Python, pandas, NumPy, visualization, Web Workers, Docker, Nginx, Git</dd></div>
<div><dt>Engineering foundations</dt><dd>C, Java, PHP, HTML/CSS · Engineering projects and coursework</dd></div>
<div><dt>Networks &amp; security</dt><dd>Socket programming, Wireshark, Nmap, Metasploit · INSA coursework</dd></div>
</dl>
<p class="skills-context">This covers my research projects, internship and engineering education. The selected projects illustrate part of that experience.</p>
<details class="earlier-work"><summary>Earlier engineering projects</summary><div class="detail-copy"><p>In a group OpenSyllabus course project, I implemented most of the code: Symfony/PHP features for course records, curriculum fields, search and navigation. It is distinct from Twiny.</p><p>I also worked on a Pygame strategy-game prototype and its collaborative networked extension, including unit behavior, pathfinding and game-state exchange. Some synchronization cases remained unfinished.</p><div class="project-links"><a href="https://github.com/ameliesvnt/Projet-application-Exports-pour-OpenSyllabus">OpenSyllabus source</a><a href="https://github.com/CyrilHup/Projet_python_3A_upgrade">Strategy-game source</a></div></div></details>
<p class="spoken-languages">French · native &nbsp; / &nbsp; English · TOEIC 990/990 &nbsp; / &nbsp; Spanish · B1</p>
<details class="coursework"><summary>Coursework: GPU training</summary><div class="detail-copy"><p>For a POSTECH deep-learning lab, I completed a supplied training framework with DDP process setup, model wrapping, distributed data sampling, and DALI preprocessing and loading. The report records checks on one GPU; it does not establish multi-GPU scaling.</p><p><a href="https://github.com/CyrilHup/lab4_deeplearningimplementation">View coursework source</a></p></div></details>
</div></section>'''
text, count = re.subn(r'<section id="about"[\s\S]*?</section>', about, text, count=1)
assert count == 1
text = text.replace('The carousel shows statistics and Garmin telemetry from my connected application.', 'The carousel keeps the weekly planning preview and shows a training-load chart and Garmin telemetry from my connected application.')
text = text.replace('The interface supports French address search, CSV/Excel/JSON imports, route visualization and export.', 'I rebuilt my earlier Python route-planning project in React and TypeScript. The current interface supports French address search, CSV/Excel/JSON imports, route visualization and export.')
text = re.sub(r'(<article[^>]*id="sport"[\s\S]*?)<figure>[\s\S]*?</figure>', lambda m: m[1] + '<figure><button class="image-button" data-enlarge aria-label="Enlarge the weekly planning view"><img src="assets/sport.png" alt="The weekly planning view. Anonymous local plan preview without imported Garmin records." loading="lazy"></button><figcaption>The weekly planning view · Anonymous local plan preview without imported Garmin records.</figcaption></figure>', text, count=1)
path.write_text(text, encoding='utf-8')
