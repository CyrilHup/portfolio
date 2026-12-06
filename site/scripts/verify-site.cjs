const {chromium} = require('C:/Users/cyril/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const path = require('path');
const assert = require('node:assert/strict');
(async()=>{
 const browser=await chromium.launch({headless:true,channel:'msedge'});
 const page=await browser.newPage({viewport:{width:1440,height:1000}});
 const failures=[];
 page.on('pageerror',error=>failures.push(error.message));
 const response=await page.goto('http://127.0.0.1:8877/',{waitUntil:'networkidle'});
 assert.equal(response.status(),200);
 await page.evaluate(()=>document.fonts.ready);
 assert.equal(await page.locator('.project').count(),5);
 assert.equal(await page.locator('h1').innerText(),'Cyril Hup.');
 assert.equal(await page.locator('a[href="mailto:cyril.hup@gmail.com"]').count(),1);
 for(const image of await page.locator('.project img').all()) {
   await image.scrollIntoViewIfNeeded();
   await image.evaluate(image=>image.decode());
   assert(await image.evaluate(image=>image.naturalWidth>0));
 }
 const ids=await page.locator('[id]').evaluateAll(elements=>elements.map(e=>e.id));
 assert.equal(ids.length,new Set(ids).size);
 for (const link of await page.locator('a[href^="#"]').all()) {
   assert(ids.includes((await link.getAttribute('href')).slice(1)));
 }
 await page.locator('#expression summary').click();
 await page.locator('.coursework summary').click();
 assert(await page.locator('.coursework').evaluate(d=>d.open));
 await page.locator('.coursework summary').click();
 assert(await page.locator('#expression details').evaluate(d=>d.open));
 await page.locator('#expression summary').click();
 await page.locator('#tta [data-enlarge]').click();
 assert(await page.locator('#image-viewer').evaluate(d=>d.open));
 await page.keyboard.press('Escape');
 assert(!(await page.locator('#image-viewer').evaluate(d=>d.open)));
 await page.locator('#tta .gallery-next').click();
 await page.locator('#tta [data-enlarge]').click();
 assert(await page.locator('#image-viewer img').evaluate(image=>image.src.endsWith('tta-recovery-clear.png')));
 await page.keyboard.press('Escape');
 await page.locator('#tta [data-enlarge]').click();
 await page.getByRole('button',{name:'Close image',exact:true}).click();
 assert(!(await page.locator('#image-viewer').evaluate(d=>d.open)));
 // Every gallery image and caption, wrapping, keyboard control and focus.
 for (const project of await page.locator('.project').all()) {
   const next=project.locator('.gallery-next');
   const count=project.locator('.gallery-count');
   const total=Number((await count.innerText()).split('/')[1].trim());
   const seen=new Set();
   for(let i=0;i<total;i++) {
     const image=project.locator('figure img');
     await image.scrollIntoViewIfNeeded();
     await image.evaluate(image=>image.decode());
     const src=await image.getAttribute('src');
     const bounds=await project.locator('[data-enlarge]').boundingBox();
     assert(Math.abs(bounds.width/bounds.height-1.6)<.01,'Gallery stage must stay 16:10');
     assert(!seen.has(src));
     seen.add(src);
     assert((await project.locator('figcaption strong').innerText()).length>3);
     assert((await project.locator('figcaption span').innerText()).length>30);
     await next.click();
     assert(await next.evaluate(button=>button===document.activeElement));
   }
   await project.locator('.gallery-prev').click();
   const before=await count.innerText();
   await page.keyboard.press('ArrowRight');
   assert.notEqual(await count.innerText(),before);
   // Restore all galleries to their first slide for the review screenshots.
   while(!(await count.innerText()).startsWith('1 /')) await next.click();
 }
 await page.evaluate(()=>window.scrollTo(0,0));
 await page.evaluate(()=>document.activeElement.blur());
 await page.screenshot({path:path.resolve(__dirname,'../preview-desktop.png'),fullPage:true});
 for (const width of [390,768,1440]) {
   await page.setViewportSize({width,height:900});
   assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),`Overflow at ${width}`);
 }
 await page.setViewportSize({width:390,height:844});
 await page.evaluate(()=>window.scrollTo(0,0));
 await page.screenshot({path:path.resolve(__dirname,'../preview-mobile.png'),fullPage:true});
 await page.setViewportSize({width:1440,height:1000});
 await page.evaluate(()=>{document.documentElement.style.fontSize='200%'});
 assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'Overflow at 200% text');
 await page.goto('http://127.0.0.1:8877/#about');
 await page.getByRole('link',{name:'Lire en français',exact:true}).click();
 await page.waitForURL('**/fr.html#about');
 assert.equal(await page.locator('html').getAttribute('lang'),'fr');
 assert.equal(await page.locator('#work-title').innerText(),'Projets sélectionnés');
 assert((await page.locator('#experience').innerText()).includes('Stagiaire en génie logiciel'));
 assert.equal(await page.locator('#sport .gallery-count').innerText(),'1 / 3');
 for(const project of await page.locator('.project').all()) {
   const total=Number((await project.locator('.gallery-count').innerText()).split('/')[1]);
   for(let i=0;i<total;i++) {
     await project.locator('img').evaluate(image=>image.decode());
     assert((await project.locator('figcaption span').innerText()).length>30);
     assert((await project.locator('[data-enlarge]').getAttribute('aria-label')).startsWith('Agrandir'));
     await project.locator('.gallery-next').click();
   }
 }
 await page.locator('#expression [data-enlarge]').click();
 await page.getByRole('button',{name:'Fermer l’image',exact:true}).click();
 assert(!(await page.locator('#image-viewer').evaluate(d=>d.open)));
 for(const width of [320,390,768,1440]) {
   await page.setViewportSize({width,height:900});
   assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),`French overflow at ${width}`);
 }
 await page.setViewportSize({width:1440,height:1000});
 await page.locator('#sport .gallery-next').click();
 await page.locator('#sport figure img').evaluate(image=>image.decode());
 await page.locator('#sport figure').screenshot({path:path.resolve(__dirname,'../preview-sport-focus.png')});
 await page.evaluate(()=>window.scrollTo(0,0));
 await page.screenshot({path:path.resolve(__dirname,'../preview-french-top.png')});
 await page.locator('#about').screenshot({path:path.resolve(__dirname,'../preview-french-about.png')});
 await page.setViewportSize({width:390,height:844});
 await page.evaluate(()=>window.scrollTo(0,0));
 await page.screenshot({path:path.resolve(__dirname,'../preview-french-mobile.png')});
 await page.setViewportSize({width:1440,height:1000});
 await page.evaluate(()=>{document.documentElement.style.fontSize='200%'});
 assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'French overflow at 200% text');
 await page.goto('http://127.0.0.1:8877/fr.html#contact');
 await page.getByRole('link',{name:'Read in English',exact:true}).click();
 await page.waitForURL('**/index.html#contact');
 assert.equal(await page.locator('html').getAttribute('lang'),'en');
 assert.deepEqual(failures,[]);
 console.log('PASS: English and French, HTTP, five projects, all gallery images/captions, wrapping, arrow keys, focus, anchors, details, viewer Escape/Close, 320–1440 widths, 200% text, language links retain section, no runtime errors.');
 await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
