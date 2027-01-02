const {chromium}=require('playwright');
(async()=>{const [,,src,pdf]=process.argv;const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+src);await p.evaluate(()=>document.fonts.ready);
// Stop if any text runs past the page margin or over the footer.
const bad=await p.evaluate(()=>{const o=[];for(const s of document.querySelectorAll('.page')){const r=s.getBoundingClientRect(),f=s.querySelector('.foot');const lim=f?f.getBoundingClientRect().top:r.bottom;
 for(const e of s.querySelectorAll('p,li,h1,h2,h3,.qr,.chk')){if(e.closest('.foot'))continue;for(const q of e.getClientRects())if(q.bottom>lim+1||q.right>r.right-20||q.left<r.left+15||q.top<r.top){o.push(s.dataset.n+': '+e.textContent.trim().slice(0,50)+' '+Math.round(q.bottom-lim));break}}}return o});
await p.pdf({path:pdf,preferCSSPageSize:true,printBackground:true,tagged:true,outline:true});await b.close();
if(bad.length){console.error('OVERFLOW\n'+bad.join('\n'));process.exit(1)}console.log('wrote',pdf)})();
