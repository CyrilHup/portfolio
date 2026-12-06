const {chromium}=require('C:/Users/cyril/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const path=require('path');
(async()=>{
 const browser=await chromium.launch({headless:true,channel:'msedge'});
 const page=await browser.newPage({viewport:{width:1440,height:1100}});
 await page.goto('http://127.0.0.1:8877/',{waitUntil:'networkidle'});
 await page.locator('#tta img').evaluate(image=>image.decode());
 await page.locator('#tta').screenshot({path:path.resolve(__dirname,'../preview-research.png')});
 await page.setViewportSize({width:390,height:844});
 await page.evaluate(()=>window.scrollTo(0,0));
 await page.screenshot({path:path.resolve(__dirname,'../preview-mobile-top.png')});
 await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
