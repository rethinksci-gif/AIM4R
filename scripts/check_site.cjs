const {chromium}=require('playwright');
const assert=require('node:assert/strict');
(async()=>{
 const b=await chromium.launch({args:['--no-sandbox']});
 try{
 for(const width of [320,390,1440]){
 const page=await b.newPage({viewport:{width,height:850}});
 page.setDefaultTimeout(5000);
 const errors=[];
 page.on('pageerror',e=>errors.push(e.message));
 await page.route(/fonts\.google/,route=>route.abort());
 await page.goto('http://127.0.0.1:4189/AIM4R/');
 await page.waitForSelector('#lab-zh article');
 await page.click('[data-lang=en]');
 const root=page.locator('#lab-en');
 const check=async()=>assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
 await check();
 await root.locator('input').fill('electrolyzer');
 assert.ok(await root.locator('article').count()>0);
 await root.locator('input').fill('');
 await root.locator('select').nth(2).selectOption('physical');
 assert.equal(await root.locator('article small').first().innerText().then(x=>x.includes('physical')),true);
 for(let i=1;i<6;i++){await root.locator('nav button').nth(i).click();await check()}
 await page.locator('#lang-en .latest-card .primary-action').click();
 await page.waitForSelector('#pick-1');await check();
 assert.deepEqual(errors,[]);
 console.log(width,page.url());
 await page.close();
 }
 }finally{await b.close()}
})()
