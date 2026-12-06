const { chromium } = require('C:/Users/cyril/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs = require('fs');
const path = require('path');

const appUrl = 'http://127.0.0.1:8878/';
const appOrigin = new URL(appUrl).origin;
const viewport = { width: 1440, height: 900 };
const outputPath = path.resolve(__dirname, '../dist/assets/sport.png');

function shouldBlock(url) {
  const hostname = url.hostname.toLowerCase();
  const pathAndQuery = `${url.pathname}${url.search}`.toLowerCase();
  const localApp = url.origin === appOrigin;
  const staticFont = hostname === 'fonts.googleapis.com' || hostname === 'fonts.gstatic.com';
  const accountOrApi = /supabase|garmin|oauth|\/api\/|\/auth(?:\/|$)/i.test(`${hostname}${pathAndQuery}`);
  return accountOrApi || (!localApp && !staticFont);
}

function countStoredRecords(rawValue) {
  if (!rawValue) return 0;
  try {
    const parsed = JSON.parse(rawValue);
    return Array.isArray(parsed) ? parsed.length : (parsed && typeof parsed === 'object' ? Object.keys(parsed).length : 0);
  } catch {
    return -1;
  }
}

(async () => {
  fs.mkdirSync(path.dirname(outputPath), { recursive: true });
  const browser = await chromium.launch({ headless: true, channel: 'msedge' });

  try {
    const context = await browser.newContext({ viewport, serviceWorkers: 'block' });
    const page = await context.newPage();
    const blockedRequests = [];
    await page.route('**/*', async route => {
      const url = new URL(route.request().url());
      if (shouldBlock(url)) {
        blockedRequests.push(`${url.hostname}${url.pathname}`);
        await route.abort();
      } else {
        await route.continue();
      }
    });

    await page.goto(appUrl, { waitUntil: 'domcontentloaded', timeout: 20000 });
    await page.locator('.app-shell').waitFor({ state: 'visible', timeout: 10000 });
    const sidebar = page.locator('aside[aria-label="Navigation principale"]');
    const accountStatus = await sidebar.locator('.sidebar-user-status').innerText();
    if (!/Non connecté/i.test(accountStatus)) {
      throw new Error('Refusing capture: the local app is not in its logged-out state.');
    }

    const storageCounts = await page.evaluate(() => ({
      activities: localStorage.getItem('garmin_activities_synced'),
      wellness: localStorage.getItem('garmin_wellness_history'),
    }));
    const activityCount = countStoredRecords(storageCounts.activities);
    const wellnessCount = countStoredRecords(storageCounts.wellness);
    if (activityCount > 0 || wellnessCount > 0 || activityCount < 0 || wellnessCount < 0) {
      throw new Error(`Refusing capture: Garmin activity/wellness data was found or could not be parsed (${activityCount}, ${wellnessCount}).`);
    }

    const navButton = label => sidebar.locator('.sidebar-nav-item').filter({ hasText: label });
    await navButton('Statistiques').click();
    await page.waitForFunction(
      () => document.querySelector('.app-main-content')?.innerText.includes('VOLUME COURSE & TRAIL'),
      { timeout: 10000 },
    );
    const statsText = await page.locator('.app-main-content').innerText();
    const noRecordedRuns = statsText.includes('0 sorties de course réalisées');
    if (noRecordedRuns) {
      console.log('Stats capture skipped: the anonymous view has zero completed Garmin runs; visible heart-rate/pace values are app-config defaults.');
    } else {
      console.log('Stats capture skipped: the anonymous view does not match the verified empty-activity state.');
    }

    await navButton('Télémétrie Garmin').click();
    await page.waitForFunction(
      () => document.querySelector('.app-main-content')?.innerText.includes('Télémétrie Garmin :'),
      { timeout: 10000 },
    );
    const telemetryText = await page.locator('.app-main-content').innerText();
    if (activityCount === 0 && wellnessCount === 0 && /Non enregistrée sur la montre|En attente d'import/.test(telemetryText)) {
      console.log('Garmin capture skipped: this view compares planned sessions only; no imported Garmin activity records are present.');
    } else {
      console.log('Garmin capture skipped: no safe, verified activity-data state was found.');
    }

    await navButton('Planning').click();
    await page.getByRole('heading', { name: 'Planning Hebdomadaire' }).waitFor({ state: 'visible', timeout: 10000 });
    await page.addStyleTag({ content: `
      .sidebar-status-card,
      .sidebar-footer,
      .sidebar-item-badge,
      .today-readiness-chip,
      button[title^="Météo"] { display: none !important; }
    ` });
    await page.evaluate(() => {
      const badge = document.createElement('span');
      badge.textContent = 'PLAN PREVIEW · NO GARMIN RECORDS';
      badge.style.cssText = [
        'position:fixed',
        'top:10px',
        'right:14px',
        'z-index:10000',
        'padding:6px 9px',
        'border:1px solid rgba(148,163,184,.35)',
        'border-radius:999px',
        'background:#111827',
        'color:#cbd5e1',
        'font:600 9px/1.2 system-ui,sans-serif',
        'letter-spacing:.06em',
      ].join(';');
      document.body.appendChild(badge);
    });
    await page.screenshot({ path: outputPath, fullPage: false });

    console.log(`Captured the anonymous planned calendar at ${viewport.width}x${viewport.height}; no activity or wellness records were used.`);
    console.log(`Blocked requests: ${[...new Set(blockedRequests)].join(', ') || '(none were attempted)'}`);
    await context.close();
  } finally {
    await browser.close();
  }
})().catch(error => {
  console.error(error);
  process.exit(1);
});
