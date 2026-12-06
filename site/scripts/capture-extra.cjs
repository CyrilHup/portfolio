const {chromium} = require('C:/Users/cyril/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const path = require('path');
(async()=>{
 const browser=await chromium.launch({headless:true,channel:'msedge'});
 const page=await browser.newPage({viewport:{width:1440,height:900},deviceScaleFactor:1});
 await page.goto('https://systeme-pedagogique-nine.vercel.app',{waitUntil:'domcontentloaded'});
 await page.waitForTimeout(2500);
 console.log('Pedagogy', (await page.locator('body').innerText()).slice(0,2300));
 await page.screenshot({path:path.resolve(__dirname,'../dist/assets/pedagogy.png')});
 await page.goto('http://127.0.0.1:8879/optimize',{waitUntil:'networkidle'});
 await page.getByRole('button',{name:'Importer fichier'}).click();
 await page.locator('input[type=file]').setInputFiles('C:/Users/cyril/code/maps_tournées_camions/public/exemple-locations.json');
 console.log('Import', (await page.locator('body').innerText()).slice(-2500));
 await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
