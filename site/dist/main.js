const galleries = {
  "tta": [
    [
      "tta-overview.svg",
      "From input streams to recoverable model state",
      "The controller sends each stream to its own model owner. Each owner adapts independently; writer threads save recovery capsules. Dashed arrows show persistence and recovery, coordinated by the surviving controller on a shared GPU."
    ],
    [
      "tta-recovery-clear.png",
      "Recovery events across fault trials",
      "Each row is a recorded fault trial. Read from admission closure to replacement readiness, reopening and validated replies. B3 uses one shared process; P1_off separates streams, with snapshots disabled in this comparison."
    ]
  ],
  "expression": [
    [
      "expression-smirk-hands-demo.png",
      "AI-generated person · Actual app results",
      "A selected still-image demonstration: the saved model predicts “Smug + Peace” with a 79% adjusted facial score. MediaPipe recognizes the peace sign; the interface displays the combined emoji, class scores and hand landmarks."
    ],
    [
      "expression-training.png",
      "Training a custom vision model",
      "Loss, validation accuracy, learning rate and GPU memory across 100 epochs. The project report records a best validation accuracy of 82.13%."
    ]
  ],
  "pedagogy": [
    [
      "twiny-question.png",
      "Twiny’s diagnostic demonstration",
      "A scripted, interactive Python question about shared list references. The interface connects an exercise to a diagnostic learning flow."
    ],
    [
      "twiny-result.png",
      "From an answer to an explanation",
      "The scripted demonstration reveals an explanation and a suggested learning direction after the answer."
    ],
    [
      "pedagogy.png",
      "Introducing the platform",
      "The public website presents Twiny’s learning approach. A collaborative product, with my contributions to interface, navigation and metadata."
    ]
  ],
  "sport": [
    [
      "sport.png",
      "The weekly planning view",
      "Running, strength work and mobility in one weekly calendar. This local planning preview shows the interface without imported activity history."
    ],
    [
      "sport-stats.jpg",
      "Training history as a load trend",
      "The blue and orange curves show modeled chronic and acute load over 90 days. Their balance is the dashed green curve; gray bars show daily load. Captured from my connected application. Enlarge to see the complete screen."
    ],
    [
      "sport-garmin.jpg",
      "Planned sessions and Garmin records",
      "The telemetry table compares planned sessions with recorded duration, heart rate, elevation and estimated load. Shown with the application’s “Conformes” filter."
    ]
  ],
  "routes": [
    [
      "routes-optimized.png",
      "From imported stops to a calculated route",
      "Five sample stops around Paris, with an OSRM car-route estimate of 116.4 km and 1 h 59 min. The map makes the stop order and route visible. © OpenStreetMap contributors."
    ],
    [
      "routes-export.png",
      "Exporting the route",
      "The export interface offers document and route-file options after calculation. © OpenStreetMap contributors."
    ]
  ]
};

const isFrench = document.documentElement.lang === 'fr';
const activeGalleries = isFrench ? window.portfolioGalleries : galleries;
const viewer = document.querySelector('#image-viewer');
const viewerCaption = document.createElement('p');
viewer.append(viewerCaption);
for (const [id, slides] of Object.entries(activeGalleries)) {
  const project = document.getElementById(id);
  const figure = project.querySelector('figure');
  const trigger = figure.querySelector('[data-enlarge]');
  const image = trigger.querySelector('img');
  const caption = figure.querySelector('figcaption');
  figure.querySelector('.figure-link')?.remove();
  figure.classList.add('gallery');
  figure.setAttribute('role', 'region');
  figure.setAttribute('aria-roledescription', 'carousel');
  const projectName = project.querySelector('h3').textContent.replace(/\s+/g, ' ').trim();
  figure.setAttribute('aria-label', `${projectName} — ${isFrench ? 'images du projet' : 'project images'}`);
  caption.setAttribute('aria-live', 'polite');
  caption.setAttribute('aria-atomic', 'true');
  const controls = document.createElement('div');
  controls.className = 'gallery-controls';
  const hint = document.createElement('span');
  hint.textContent = isFrench ? 'Cliquer pour agrandir' : 'Click image to enlarge';
  hint.className = 'gallery-hint';
  const previous = document.createElement('button');
  previous.type = 'button';
  previous.className = 'gallery-prev';
  previous.textContent = '←';
  previous.setAttribute('aria-label', `${isFrench ? 'Image précédente de' : 'Previous image for'} ${projectName}`);
  const next = document.createElement('button');
  next.type = 'button';
  next.className = 'gallery-next';
  next.textContent = '→';
  next.setAttribute('aria-label', `${isFrench ? 'Image suivante de' : 'Next image for'} ${projectName}`);
  const counter = document.createElement('span');
  counter.className = 'gallery-count';
  controls.append(hint, previous, counter, next);
  trigger.after(controls);
  let index = 0;
  function show(target) {
    index = (target + slides.length) % slides.length;
    const [file, title, description] = slides[index];
    trigger.dataset.framing = file === 'sport-stats.jpg' ? 'stats' : 'standard';
    image.src = `assets/${file}`;
    image.alt = `${title}. ${description}`;
    image.removeAttribute('width');
    image.removeAttribute('height');
    trigger.setAttribute('aria-label', `${isFrench ? 'Agrandir l’image' : 'Enlarge image'} ${index + 1}: ${title}`);
    const heading = document.createElement('strong');
    heading.textContent = title;
    const explanation = document.createElement('span');
    explanation.textContent = description;
    caption.replaceChildren(heading, explanation);
    counter.textContent = `${index + 1} / ${slides.length}`;
    trigger.dataset.caption = `${title}. ${description}`;
  }
  previous.addEventListener('click', () => show(index - 1));
  next.addEventListener('click', () => show(index + 1));
  figure.addEventListener('keydown', event => {
    if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
      event.preventDefault();
      show(index + (event.key === 'ArrowLeft' ? -1 : 1));
    }
  });
  show(0);
}
document.addEventListener('click', event => {
  const trigger = event.target.closest('[data-enlarge]');
  if (!trigger) return;
  const source = trigger.querySelector('img');
  const image = viewer.querySelector('img');
  image.src = source.src;
  image.alt = source.alt;
  viewerCaption.textContent = trigger.dataset.caption || source.alt;
  viewer.showModal();
});

// Keep the reader at the same section when changing language.
for (const link of document.querySelectorAll('.language a')) {
  link.addEventListener('click', () => { link.hash = window.location.hash; });
}
viewer.querySelector('button').addEventListener('click', () => viewer.close());
viewer.addEventListener('click', event => {
  if (event.target === viewer) {
    const rect = viewer.getBoundingClientRect();
    if (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) viewer.close();
  }
});
