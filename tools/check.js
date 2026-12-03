// 現状＋5案をスマホ幅390pxで実測して撮る。使い方: (cd .. && python3 -m http.server 8811 &) 後に node tools/check.js
const {chromium,webkit}=require(process.env.HOME+'/.dev-browser/node_modules/playwright-core');
const U=process.env.U||'http://localhost:8811/';
(async()=>{let bad=0;const M={};const ok=(c,m)=>{console.log((c?'✅':'❌')+' '+m);if(!c)bad++};
for(const [eng,launch] of [['chrome',()=>chromium.launch({channel:'chrome'})],['webkit',()=>webkit.launch({executablePath:process.env.HOME+'/Library/Caches/ms-playwright/webkit-2388/pw_run.sh'})]]){
 if(process.env.ENG&&process.env.ENG!==eng)continue;let b;try{b=await launch()}catch(e){console.log('⚠️ '+eng+' 起動できず '+e.message.split('\n')[0]);continue}
 for(const n of [0,1,2,3,4,5]){const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:eng==='chrome'?2:1,hasTouch:true,isMobile:eng==='chrome'});const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.goto(U+n+'/');await p.waitForTimeout(1200);const T=eng+' 案'+n;
  const r=await p.evaluate(n=>{const rows=[...document.querySelectorAll(n?'.it':'tr[id]')];const H=innerHeight;
   const vis=rows.filter(e=>{const b=e.getBoundingClientRect();return b.top>=0&&b.bottom<=H}).length;
   const hd=n?document.getElementById('hd'):document.querySelector('.chips');
   const small=[...document.querySelectorAll('body *')].filter(e=>e.offsetParent&&e.getBoundingClientRect().top<H&&[...e.childNodes].some(c=>c.nodeType===3&&c.textContent.trim())&&parseFloat(getComputedStyle(e).fontSize)<12).map(e=>e.textContent.trim().slice(0,12));
   const tap=n?[...document.querySelectorAll('.seg button,.sum,.find button,.more')].filter(e=>e.getBoundingClientRect().top<H).map(e=>e.getBoundingClientRect().height):[];
   const lk=n?[...document.querySelectorAll('.lk')].filter(e=>e.offsetParent).map(e=>{const a=getComputedStyle(e,'::after');return e.getBoundingClientRect().height-2*parseFloat(a.top)}):[];
   const segRows=n?new Set([...document.querySelectorAll('.seg button')].map(e=>Math.round(e.getBoundingClientRect().top))).size:new Set([...document.querySelectorAll('.chips button')].map(e=>Math.round(e.getBoundingClientRect().top))).size;
   return {vis,ov:document.documentElement.scrollWidth>innerWidth,small,tap:Math.min(...tap,99),lk:Math.min(...lk,99),segRows,first:rows[0]&&Math.round(rows[0].getBoundingClientRect().height)}},n);
  if(eng==='chrome'){M[n]={vis:r.vis,first:r.first,seg:r.segRows};await p.screenshot({path:`shots/${n}-sp.png`})}
  ok(!r.ov,`${T} 横はみ出しなし`);ok(!errs.length,`${T} JSエラーなし ${errs.join('|')}`);console.log(`   1画面に丸ごと入る件数 ${r.vis} / 絞り込みの段数 ${r.segRows}`);
  if(n){ok(!r.small.length,`${T} 12px未満なし ${r.small.slice(0,4)}`);ok(r.tap>=44,`${T} 押せる所の最小高 ${r.tap.toFixed(0)}px`);ok(r.lk>=44,`${T} 成果物リンクの高さ ${r.lk.toFixed(0)}px`);ok(r.segRows===1,`${T} 絞り込みが1段`);
   await p.locator('.seg button[data-f=ask]').click();await p.waitForTimeout(200);
   const a=await p.evaluate(()=>[...document.querySelectorAll('.it')].map(e=>e.className.match(/st-(\w+)/)[1]));ok(a.length===25-0&&a.every(s=>s==='ask')||a.length===SNAP.tasks.filter(t=>t.st==='ask').length&&a.every(s=>s==='ask'),`${T} 判断待ちで絞ると判断待ちだけ ${a.length}件`);
   if(eng==='chrome')await p.screenshot({path:`shots/${n}-ask.png`});
   await p.fill('.find input','517');await p.click('.find button');await p.waitForTimeout(2200);
   const s=await p.evaluate(()=>{const e=document.getElementById('t-517');if(!e)return null;const b=e.getBoundingClientRect();return {op:e.classList.contains('op'),inview:b.top>=0&&b.top<innerHeight,ft:e.querySelector('.det').offsetHeight>0}});
   ok(s&&s.op&&s.inview&&s.ft,`${T} 517で探すと開いて画面内`);if(eng==='chrome')await p.screenshot({path:`shots/${n}-find.png`});}
  await p.close()}
 await b.close()}
require('fs').writeFileSync('shots/m.json',JSON.stringify(M));console.log(M);process.exit(bad?1:0)})();
