const { chromium } = require('C:/Users/cyril/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs = require('fs');
const path = require('path');

const outputDir = path.resolve(__dirname, '../dist/assets');
const viewport = { width: 1440, height: 900 };
const url = 'https://systeme-pedagogique-nine.vercel.app/#test-direct';

function normalize(text) {
  return text
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .replace(/\s+/g, ' ')
    .trim()
    .toLowerCase();
}

async function clickVisibleButtonByText(scope, expectedText) {
  const buttons = scope.locator('button');
  const matches = [];
  const expected = normalize(expectedText);
  await buttons.first().waitFor({ state: 'attached', timeout: 20000 });

  for (let index = 0; index < await buttons.count(); index += 1) {
    const button = buttons.nth(index);
    if (normalize(await button.innerText()) === expected && await button.isVisible()) {
      matches.push(button);
    }
  }

  if (matches.length !== 1) {
    throw new Error(`Expected one visible button named "${expectedText}", found ${matches.length}`);
  }
  await matches[0].click();
}

async function addScriptedDemoBadge(page) {
  await page.locator('#test-direct').evaluate((section) => {
    const badge = document.createElement('span');
    badge.textContent = 'SCRIPTED DEMO';
    badge.setAttribute('aria-label', 'Scripted simulator demonstration');
    badge.style.cssText = [
      'position:absolute',
      'top:12px',
      'right:20px',
      'z-index:20',
      'padding:5px 9px',
      'border:1px solid rgba(15, 23, 42, .22)',
      'border-radius:999px',
      'background:#f8fafc',
      'color:#334155',
      'font:600 10px/1.2 system-ui, sans-serif',
      'letter-spacing:.08em',
    ].join(';');
    section.style.position = 'relative';
    section.appendChild(badge);
  });
}

async function fitSimulatorToViewport(page, zoom) {
  await page.evaluate(value => { document.documentElement.style.zoom = String(value); }, zoom);
  const section = page.locator('#test-direct');
  await section.evaluate(element => element.scrollIntoView({ block: 'start', inline: 'nearest' }));
  const bounds = await section.boundingBox();
  if (!bounds || bounds.y < -1 || bounds.y + bounds.height > viewport.height + 1) {
    throw new Error(`Simulator section does not fit the ${viewport.width}x${viewport.height} viewport: ${JSON.stringify(bounds)}`);
  }
}

(async () => {
  fs.mkdirSync(outputDir, { recursive: true });
  const browser = await chromium.launch({ headless: true, channel: 'msedge' });

  try {
    const context = await browser.newContext({ viewport });
    const page = await context.newPage();
    await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 45000 });
    const simulator = page.locator('#test-direct');
    await simulator.waitFor({ state: 'visible', timeout: 20000 });
    await clickVisibleButtonByText(simulator, 'Informatique & Data');
    await page.getByText('Mutabilité & Références de listes', { exact: true }).waitFor({ state: 'visible' });
    await addScriptedDemoBadge(page);
    await fitSimulatorToViewport(page, 1);
    await page.screenshot({ path: path.join(outputDir, 'twiny-question.png'), fullPage: false });

    await clickVisibleButtonByText(simulator, '[1, 2, 3]');
    await clickVisibleButtonByText(simulator, 'Valider et voir la dérivation');
    await page.getByText('Réponse exacte', { exact: true }).waitFor({ state: 'visible' });
    await page.getByText('Ce que le moteur déduit de cette tentative', { exact: true }).waitFor({ state: 'visible' });
    await fitSimulatorToViewport(page, 0.8);
    await page.screenshot({ path: path.join(outputDir, 'twiny-result.png'), fullPage: false });

    console.log(`Captured Twiny's scripted simulator at ${viewport.width}x${viewport.height} for both states.`);
    await context.close();
  } finally {
    await browser.close();
  }
})().catch((error) => {
  console.error(error);
  process.exit(1);
});
