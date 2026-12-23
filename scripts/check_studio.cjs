const {chromium}=require('playwright');
const {pathToFileURL}=require('node:url');
const assert=require('node:assert/strict');
(async()=>{
 const browser=await chromium.launch({args:['--no-sandbox']});
 try{
 for(const width of [320,1440]){
  const p=await browser.newPage({viewport:{width,height:840}});
  const errors=[];
  p.on('pageerror',e=>errors.push(e.message));
  p.setDefaultTimeout(4500);
  await p.route(/fonts\.google/,r=>r.abort());
  await p.goto('http://127.0.0.1:4189/AIM4R/');
  await p.locator('#lang-zh .series a').first().click();
  assert.ok(p.url().endsWith('batch-zh.html'));
  await p.locator('.alternate-language').click();
  assert.ok(p.url().endsWith('batch-en.html'));
  assert.equal(await p.locator('.bar').count(),3);
  const fit=async()=>assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth),width);
  for(let i=0;i<3;i++){
   await p.locator('.practice summary').click();await fit();
   if(i<2)await p.locator('.series a').nth(i).click();
  }
  const sent=[];
  p.on('request',req=>{if(/^https?:/.test(req.url()))sent.push(req.url())});
  await p.goto(pathToFileURL('research-vault/AIM4R/Studio.html').href);
  await fit();
  const first=p.locator('#plan button').first();
  assert.match(await first.textContent(),/跨批次验证/);
  assert.equal(await p.locator('#plan button').count(),3);
  await p.getByText('随机留出试样',{exact:true}).click();
  assert.match(await p.locator('fieldset p').textContent(),/难以检验/);
  await p.getByText('留出供应商的全部批次',{exact:true}).click();
  assert.match(await p.locator('fieldset p').textContent(),/调参/);
  const weekly=p.waitForEvent('download');await p.click('#week');
  const plan=require('node:fs').readFileSync(await (await weekly).path(),'utf8');
  assert.match(plan,/10.21203/);assert.match(plan,/换料残留/);
  const notes=p.locator('textarea');
  await notes.first().fill('test decision');
  await p.reload();
  assert.equal(await notes.first().inputValue(),'test decision');
  await p.locator('#desk details summary').nth(1).click();
  await p.locator('input[type=date]').fill('2026-12-23');
  await p.locator('input[type=number]').nth(1).fill('2');
  assert.match(await p.locator('#report').textContent(),/新来源 2/);
  assert.match(await first.textContent(),/核实反馈/);
  await notes.last().fill('updated');
  await p.getByText('保存本次复盘',{exact:false}).click();
  assert.equal(await p.locator('#desk details').count(),3);
  assert.match(await first.textContent(),/工艺与实验设计/);
  await p.clock.install({time:new Date(Date.now()+8*86400000)});
  await p.selectOption('#filter','待复习');
  assert.equal(await p.locator('nav button').count(),1);
  assert.match(await first.textContent(),/到期复习/);
  await first.click();
  assert.match(await p.locator('#desk details').last().textContent(),/随机留出试样/);
  const dl=p.waitForEvent('download');await p.click('#backup');
  const file=await (await dl).path();
  await p.evaluate(()=>localStorage.clear());await p.reload();
  p.once('dialog',d=>d.accept());await p.setInputFiles('#restore',file);
  await p.waitForSelector('#desk details:nth-of-type(3)');
  assert.deepEqual(errors,[]);assert.deepEqual(sent,[]);
  console.log('Cases, private storage, recall, offline backup OK',width);
  await p.close();
 }
 }finally{await browser.close()}
})()
