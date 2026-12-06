const {chromium}=require('C:/Users/cyril/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const path=require('path');
(async()=>{
 const browser=await chromium.launch({headless:true,channel:'msedge'});
 const page=await browser.newPage({viewport:{width:1440,height:1000}});
 await page.goto('http://127.0.0.1:8877/fr.html',{waitUntil:'networkidle'});
 await page.locator('#sport .gallery-next').click();
 await page.locator('#sport img').evaluate(image=>image.decode());
 const dimensions=await page.locator('#sport img').evaluate(image=>[image.naturalWidth,image.naturalHeight]);
 if(dimensions[0]!==1585||dimensions[1]!==991) throw Error(`Unexpected statistics asset: ${dimensions}`);
 await page.locator('#sport figure').screenshot({path:path.resolve(__dirname,'../preview-sport-focus.png')});
 await page.evaluate(()=>window.scrollTo(0,0));
 await page.screenshot({path:path.resolve(__dirname,'../preview-french-top.png')});
 console.log('Final French preview and focused statistics screenshot captured.');
 await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
