"""Generate a complete French static page and gallery copy from the English page."""
from pathlib import Path
import json
import re

root = Path(__file__).resolve().parents[1] / 'dist'
text = (root / 'index.html').read_text(encoding='utf-8')
paragraphs = [
    'J’entraîne des modèles de vision et développe des outils web et de données. Étudiant à la maîtrise à l’ÉTS, ancien stagiaire en génie logiciel chez Nokia.',
    'Montréal, Canada<br>INSA · POSTECH · ÉTS',
    'Une étude de l’isolation et de la restauration de l’état pour l’adaptation au moment de l’inférence : comment un modèle de vision continue à apprendre lorsque son système de service traite plusieurs flux et subit la panne d’un processus.',
    'Python · PyTorch · ResNet-18 · Tent',
    'Projet individuel de recherche MGL870. J’ai implémenté et comparé des modèles figés, un état partagé, des états isolés et une affectation des flux aux processus pour l’adaptation au moment de l’inférence sur CIFAR-10-C.',
    'Le travail associe adaptation des modèles, traitement concurrent, snapshots d’état et reprise après panne. Des scripts d’expérience, configurations versionnées et notebooks d’analyse suivent la qualité des prédictions, la latence, le débit utile et les événements de reprise. L’architecture utilise des propriétaires de flux distincts sur un GPU partagé, avec un contrôleur survivant qui coordonne la reprise.',
    'Recherche individuelle · MGL870',
    'Une application webcam qui associe les expressions faciales prédites à des emoji, avec un réseau convolutif personnalisé et une voie d’inférence ONNX.',
    'PyTorch · OpenCV · MediaPipe · ONNX Runtime',
    'J’ai conçu et entraîné un CNN avec attention Squeeze-and-Excitation, puis l’ai relié à une interface webcam : détection du visage, inférence des expressions, reconnaissance des gestes et combinaisons d’emoji.',
    'Le projet comprend une voie d’inférence ONNX, les points du visage et des mains de MediaPipe, un lissage temporel et un affichage interactif. Le rapport d’entraînement indique une meilleure accuracy de validation de 82,13 %.',
    'Mon projet individuel de cours à POSTECH.',
    'Une plateforme d’apprentissage adaptatif reliant exercices, progression observée et tutorat assisté par IA. Ce projet collaboratif, aussi appelé Système pédagogique, dispose d’un site public fonctionnel.',
    'Next.js · TypeScript · Supabase · API de LLM',
    'L’application associe un modèle d’état d’apprentissage, des recommandations contextuelles et un tuteur en streaming. Mes contributions au dépôt partagé comprennent l’interface, la navigation et les métadonnées des pages.',
    'Les images suivent la démonstration publique de diagnostic, d’une question Python à son explication, puis montrent le site présentant la plateforme.',
    'Un calendrier d’entraînement construit autour de mon programme de trail : séances hebdomadaires, renforcement flexible, historique d’activités et intégration des entraînements Garmin.',
    'React · TypeScript · Supabase · Capacitor',
    'J’ai construit le calendrier autour de ma préparation trail : planning hebdomadaire, renforcement flexible, imports GPX, données de compte et application Android via Capacitor.',
    'Le logiciel relie le planning à l’historique Garmin et coordonne les identifiants d’entraînement dans les opérations du calendrier et du serveur. Les images montrent le programme hebdomadaire, les tendances de charge modélisées et la télémétrie des activités enregistrées.',
    'Un outil cartographique pour préparer des itinéraires à plusieurs étapes, importer des lieux et exporter un parcours en PDF ou GPX.',
    'React · TypeScript · Leaflet · OpenStreetMap',
    'J’ai reconstruit mon ancien projet de parcours Python en React et TypeScript. L’interface permet la recherche d’adresses françaises, l’import CSV/Excel/JSON, la visualisation des parcours et leur export PDF/GPX.',
    'Le routage utilise le profil automobile d’OSRM, avec un profil HGV optionnel d’OpenRouteService pour les poids lourds.',
    'Données cartographiques © <a href="https://www.openstreetmap.org/copyright">contributeurs OpenStreetMap</a>.',
    'Je suis étudiant français à la maîtrise à l’ÉTS, à Montréal, et je prépare un parcours de recherche en vision par ordinateur et en IA au LIVIA. Mon parcours associe une formation d’ingénieur à l’INSA Centre Val de Loire et un échange à POSTECH.',
    'Je m’intéresse aux modèles de vision, à l’adaptation et à l’inférence efficace, ainsi qu’aux logiciels et aux expériences nécessaires pour comprendre leur comportement.',
    'Stagiaire en génie logiciel',
    'Développement d’outils web et de données internes en React, TypeScript et Python, avec un travail sur le traitement des données, leur visualisation et l’ergonomie des interfaces.',
    'En dehors de l’ingénierie, j’ai dirigé une équipe de cheerleading et présidé une association de cuisine.',
    'Dans un projet de cours collectif OpenSyllabus, j’ai réalisé la majorité du code : fonctions Symfony/PHP pour les fiches de cours, les champs de maquette, la recherche et la navigation.',
    'J’ai aussi travaillé sur un prototype de jeu de stratégie Pygame et son extension réseau collaborative : comportement des unités, recherche de chemins et échange de l’état du jeu.',
    'Français · langue maternelle &nbsp; / &nbsp; Anglais · TOEIC 990/990 &nbsp; / &nbsp; Espagnol · B1',
    'Dans un TP de deep learning à POSTECH, j’ai complété la mise en place des processus DDP, l’encapsulation du modèle, l’échantillonnage distribué et le chargement DALI dans le framework fourni.',
    '<a href="https://github.com/CyrilHup/lab4_deeplearningimplementation">Voir le code du TP</a>',
]
matches = list(re.finditer(r'(<p(?: [^>]*)?>)(.*?)(</p>)', text, re.S))
assert len(matches) == len(paragraphs), (len(matches), len(paragraphs))
for match, translated in reversed(list(zip(matches, paragraphs))):
    text = text[:match.start()] + match[1] + translated + match[3] + text[match.end():]

replacements = {
    '<html lang="en">': '<html lang="fr">',
    'Cyril Hup — Computer Vision & AI': 'Cyril Hup — Vision par ordinateur & IA',
    'Selected research and software projects by Cyril Hup, a master\'s student at ÉTS working toward research in computer vision and AI.': 'Projets de recherche et de logiciel de Cyril Hup, étudiant à la maîtrise à l’ÉTS, orienté vers la vision par ordinateur et l’IA.',
    'Skip to content': 'Aller au contenu',
    'Cyril Hup, home': 'Cyril Hup, accueil',
    'Main navigation': 'Navigation principale',
    '>Work</a>': '>Projets</a>', '>About</a>': '>Parcours</a>',
    'aria-label="Language"': 'aria-label="Langue"',
    '<span aria-current="page" lang="en">EN</span><a href="fr.html" lang="fr" hreflang="fr" aria-label="Lire en français">FR</a>': '<a href="index.html" lang="en" hreflang="en" aria-label="Read in English">EN</a><span aria-current="page" lang="fr">FR</span>',
    'Computer vision / Machine learning / Software': 'Vision par ordinateur / Apprentissage automatique / Logiciel',
    '>Selected work</h2>': '>Projets sélectionnés</h2>',
    'Research & personal projects': 'Recherche & projets personnels',
    '01 / Research · ÉTS · 2026': '01 / Recherche · ÉTS · 2026',
    'Recoverable state for<br>adaptive vision models.': 'Restaurer l’état des<br>modèles de vision adaptatifs.',
    '02 / Computer vision · POSTECH · 2025': '02 / Vision par ordinateur · POSTECH · 2025',
    'Facial expression<br>recognition, live.': 'Reconnaissance des<br>expressions, en direct.',
    '03 / Collaborative AI product': '03 / Produit d’IA collaboratif',
    'Twiny.<br>Adaptive learning.': 'Twiny.<br>Apprentissage adaptatif.',
    '04 / Personal software': '04 / Logiciel personnel',
    '05 / Personal software': '05 / Logiciel personnel',
    'Project notes': 'Détails du projet', 'View source': 'Voir le code',
    'Read report source': 'Voir la source du rapport', 'Visit website': 'Visiter le site',
    'Background &amp; experience': 'Parcours &amp; expérience',
    'Computer vision,<br>AI &amp; the systems<br>around them.': 'Vision par ordinateur,<br>IA &amp; systèmes<br>associés.',
    'Master’s in Software Engineering, thesis track · Montréal': 'Maîtrise en génie logiciel, avec mémoire · Montréal',
    'Engineering studies in Security &amp; Information Technology · France': 'Formation d’ingénieur en Sécurité et Technologies Informatiques · France',
    'Exchange studies · Deep learning · South Korea': 'Échange universitaire · Deep learning · Corée du Sud',
    'April–August 2026 · France': 'Avril–août 2026 · France',
    'Skills across projects, work &amp; coursework': 'Compétences issues des projets, du stage et des cours',
    'Learning &amp; vision': 'Apprentissage &amp; vision', 'Research practice': 'Pratique de recherche',
    'Experiment configuration, evaluation protocols, notebooks, reproducible analysis': 'Configurations d’expérience, protocoles d’évaluation, notebooks, analyses reproductibles',
    'Web software': 'Logiciel web', 'Data &amp; tooling': 'Données &amp; outils',
    'Collaboration': 'Collaboration',
    'Technical writing, independent implementation, collaborative software development': 'Rédaction technique, réalisation autonome, développement logiciel en équipe',
    'Python, pandas, NumPy, visualization, Web Workers, Docker, Nginx, Git': 'Python, pandas, NumPy, visualisation, Web Workers, Docker, Nginx, Git',
    'Engineering foundations': 'Bases du génie informatique',
    'Engineering projects and coursework': 'Projets et cours d’ingénierie',
    'Networks &amp; security': 'Réseaux &amp; sécurité',
    'Socket programming, Wireshark, Nmap, Metasploit · INSA coursework': 'Programmation socket, Wireshark, Nmap, Metasploit · Cours à l’INSA',
    'Coursework: GPU training': 'TP : entraînement sur GPU',
    'Earlier engineering projects': 'Projets d’ingénierie antérieurs',
    'OpenSyllabus source': 'Code OpenSyllabus', 'Strategy-game source': 'Code du jeu de stratégie',
    'Get in touch.': 'Échangeons.', 'Selected work · 2026': 'Projets sélectionnés · 2026',
    'Back to top': 'Retour en haut', 'aria-label="Project image"': 'aria-label="Image du projet"',
    'aria-label="Close image">Close': 'aria-label="Fermer l’image">Fermer',
}
for old, new in replacements.items():
    assert old in text, old
    text = text.replace(old, new)

galleries = {
 'tta': [
  ['tta-overview.svg', 'Des flux d’entrée à un état restaurable', 'Le contrôleur envoie chaque flux à son propriétaire de modèle. Chaque propriétaire adapte son modèle indépendamment ; des threads sauvegardent les capsules de reprise. Les flèches pointillées indiquent la sauvegarde et la restauration, coordonnées par le contrôleur survivant sur un GPU partagé.'],
  ['tta-recovery-clear.png', 'Les événements de reprise après panne', 'Chaque ligne est un essai de panne enregistré. Après la fermeture des admissions : remplacement prêt, réouverture et réponses validées. B3 utilise un processus partagé ; P1_off sépare les flux, avec les snapshots désactivés pour cette comparaison.']
 ],
 'expression': [
  ['expression-smirk-hands-demo.png', 'Personne générée par IA · Résultats réels de l’application', 'Démonstration sélectionnée sur une image : le modèle sauvegardé prédit « Smug + Peace », avec un score facial ajusté de 79 %. MediaPipe reconnaît le signe de paix ; l’interface affiche la combinaison d’emoji, les scores de classes et les points de la main.'],
  ['expression-training.png', 'Entraîner un modèle de vision personnalisé', 'Loss, accuracy de validation, taux d’apprentissage et mémoire GPU sur 100 époques. Le rapport indique une meilleure accuracy de validation de 82,13 %.']
 ],
 'pedagogy': [
  ['twiny-question.png', 'La démonstration de diagnostic de Twiny', 'Une question Python interactive et scénarisée sur les références partagées entre listes. L’interface relie un exercice à un parcours de diagnostic.'],
  ['twiny-result.png', 'De la réponse à l’explication', 'La démonstration scénarisée affiche une explication et une piste d’apprentissage après la réponse.'],
  ['pedagogy.png', 'Présenter la plateforme', 'Le site public présente l’approche d’apprentissage de Twiny. Un produit collaboratif auquel j’ai contribué sur l’interface, la navigation et les métadonnées.']
 ],
 'sport': [
  ['sport.png', 'La vue planning hebdomadaire', 'Course, renforcement et mobilité dans un même calendrier. Cet aperçu local du planning montre l’interface sans historique d’activités importé.'],
  ['sport-stats.jpg', 'L’historique d’entraînement en courbes', 'Les courbes bleue et orange représentent les charges chronique et aiguë modélisées sur 90 jours. Leur équilibre est la courbe verte pointillée ; les barres grises indiquent la charge quotidienne. Capture de mon application connectée. Agrandir pour voir l’écran complet.'],
  ['sport-garmin.jpg', 'Séances prévues et données Garmin', 'Le tableau de télémétrie compare le programme aux durées, fréquences cardiaques, dénivelés et charges estimées des activités enregistrées. Affichage avec le filtre « Conformes » de l’application.']
 ],
 'routes': [
  ['routes-optimized.png', 'Des étapes importées au parcours calculé', 'Cinq étapes d’exemple autour de Paris, avec une estimation automobile OSRM de 116,4 km et 1 h 59 min. La carte rend visibles l’ordre des étapes et le parcours. © contributeurs OpenStreetMap.'],
  ['routes-export.png', 'Exporter le parcours', 'L’interface propose les options de document et de fichier de parcours après le calcul. © contributeurs OpenStreetMap.']
 ]
}
# Localize the no-JavaScript figure fallback too.
for project, slides in galleries.items():
    file, title, caption = slides[0]
    figure = f'<figure><button class="image-button" data-enlarge aria-label="Agrandir : {title}"><img src="assets/{file}" alt="{title}. {caption}" loading="lazy"></button><figcaption>{title} · {caption}</figcaption></figure>'
    text, count = re.subn(rf'(<article[^>]*id="{project}"[\s\S]*?)<figure>[\s\S]*?</figure>', lambda m: m[1] + figure, text, count=1)
    assert count == 1
text = text.replace('<script src="main.js" defer></script>', '<script src="locale-fr.js" defer></script>\n  <script src="main.js" defer></script>')
(root / 'fr.html').write_text(text, encoding='utf-8')
(root / 'locale-fr.js').write_text('window.portfolioGalleries = ' + json.dumps(galleries, ensure_ascii=False, indent=2) + ';\n', encoding='utf-8')
