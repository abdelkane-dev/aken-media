const { chromium } = require('playwright');
(async()=>{const [pg,out,...ts]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+require('path').resolve(pg));await p.evaluate(()=>document.fonts.ready);
for(const t of ts){await p.evaluate(x=>render(x),+t);await p.screenshot({path:out+'_'+t+'.png'});}
await b.close();})();
