const {chromium} = require('C:/Users/cyril/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const path=require('path');
(async()=>{
 const browser=await chromium.launch({headless:true,channel:'msedge'});
 const page=await browser.newPage({viewport:{width:1440,height:900}});
 await page.goto('http://127.0.0.1:8879/optimize',{waitUntil:'networkidle'});
 await page.getByRole('button',{name:'Importer fichier'}).click();
 await page.locator('input[type=file]').setInputFiles('C:/Users/cyril/code/maps_tournées_camions/public/exemple-locations.json');
 await page.getByRole('button',{name:'Confirmer (5 emplacements)'}).click();
 await page.waitForTimeout(2500);
 await page.getByRole('button',{name:'Optimiser le trajet'}).click();
 try {
   await page.waitForFunction(()=>[...document.querySelectorAll('button')].some(button=>button.textContent.includes('Optimiser le trajet')&&!button.disabled),null,{timeout:55000});
 } catch { console.log('Optimization still pending or failed; inspect captured state.'); }
 await page.waitForTimeout(1500);
 // Browser-scale the actual interface to fit the same 16:10 capture viewport.
 await page.addStyleTag({content:'body { zoom: .9; }'});
 await page.waitForTimeout(5000);
 console.log((await page.locator('body').innerText()).slice(-1800));
 await page.screenshot({path:path.resolve(__dirname,'../dist/assets/routes-optimized.png')});
 await page.getByRole('button',{name:'Export',exact:true}).click();
 await page.waitForTimeout(500);
 await page.screenshot({path:path.resolve(__dirname,'../dist/assets/routes-export.png')});
 await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
