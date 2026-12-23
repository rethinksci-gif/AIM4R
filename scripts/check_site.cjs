const {chromium}=require('playwright');
const assert=require('node:assert/strict');
(async()=>{
 const b=await chromium.launch({args:['--no-sandbox']});
 try{
 for(const width of [320,390,768,1024,1440]){
 const page=await b.newPage({viewport:{width,height:850}});
 page.setDefaultTimeout(5000);
 const errors=[];
 page.on('pageerror',e=>errors.push(e.message));
 await page.route(/fonts\.google/,route=>route.abort());
 await page.goto('http://127.0.0.1:4189/AIM4R/');
 const base=page.url();
 assert.equal(await page.locator('#lang-zh .highlights li').count(),3);
 assert.ok(await page.locator('#lang-zh figure img').evaluate(img=>img.naturalWidth>0));
 await page.locator('#lang-zh .browse a').first().click();
 await page.waitForSelector('#lab-zh article');
 assert.equal(await page.locator('#lab-zh select').nth(2).inputValue(),'materials');
 await page.locator('#lab-zh [role=status] button').click();
 assert.ok(!page.url().includes('pillar='));
 await page.click('.find');assert.ok(await page.locator('#lab-zh input').evaluate(n=>n===document.activeElement));
 await page.evaluate(()=>{document.documentElement.dataset.size='large';document.documentElement.dataset.theme='dark'});
 assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
 await page.click('[data-lang=en]');
 const root=page.locator('#lab-en');
 const check=async()=>assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
 await check();
 await root.locator('button[aria-expanded]').click();
 await check();
 await root.locator('select').nth(3).selectOption('MIT News');
 await root.locator('button[aria-expanded]').click();
 assert.match(await root.locator('button[aria-expanded]').textContent(),/1/);
 await root.getByText('Reset',{exact:true}).click();
 await root.locator('input').fill('nonexistent-abc123');
 assert.equal(await root.locator('article').count(),0);
 await root.locator('input').fill('electrolyzer');
 assert.ok(await root.locator('article').count()>0);
 await root.locator('input').fill('');
 await root.locator('select').nth(2).selectOption('physical');
 assert.equal(await root.locator('article small').first().innerText().then(x=>x.includes('physical')),true);
 await page.click('[data-lang=zh]');
 assert.equal(await page.locator('#lab-zh select').nth(2).inputValue(),'physical');
 await page.click('[data-lang=en]');
 for(let i=1;i<6;i++){await root.locator('nav button').nth(i).click();await check()}
 await page.click('[data-nav=archive]');
 await page.waitForSelector('#lang-en .archive-tools');
 await check();
 await page.fill('#search-en','electrolyzer');
 assert.ok(await page.locator('#lang-en .issue-row:visible').count()>0);
 await page.goto(base);await check();
 await page.locator('#lang-en .full-brief').click();
 await page.waitForSelector('#pick-1');await check();
 assert.deepEqual(errors,[]);
 console.log(width,page.url());
 await page.close();
 }
 }finally{await b.close()}
})()
