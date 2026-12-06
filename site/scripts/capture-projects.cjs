const { chromium } = require('C:/Users/cyril/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const path = require('path');
(async () => {
  const browser = await chromium.launch({headless:true,channel:'msedge'});
  const page = await browser.newPage({viewport:{width:1440,height:960},deviceScaleFactor:1});
  // A fresh anonymous context: no personal accounts or stored health data.
  await page.route('**/*', route => {
    const url = route.request().url();
    if (/supabase|garmin|\/api\//i.test(url)) return route.abort();
    return route.continue();
  });
  for (const [name,url] of [['sport','http://127.0.0.1:8878/'],['routes','http://127.0.0.1:8879/optimize']]) {
    await page.goto(url,{waitUntil:'networkidle'});
    await page.waitForTimeout(1800);
    console.log(name, (await page.locator('body').innerText()).slice(0,3200));
    await page.screenshot({path:path.resolve(__dirname,'../dist/assets/'+name+'.png')});
  }
  await browser.close();
})().catch(e=>{ console.error(e);process.exit(1); });
