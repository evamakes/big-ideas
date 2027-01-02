// Turns the A4 pages into one long phone page: links instead of QR codes, no page numbers, answers folded away.
const {chromium}=require('playwright'),fs=require('fs');
(async()=>{const [,,src,out]=process.argv,b=await chromium.launch(),p=await b.newPage({viewport:{width:390,height:844}});
await p.goto('file://'+src);await p.evaluate(()=>document.fonts.ready);
await p.evaluate(()=>{const $=q=>[...document.querySelectorAll(q)];
 $('.foot').forEach(e=>e.remove());
 $('[data-phone]').forEach(e=>{e.textContent=e.dataset.phone;e.removeAttribute('data-phone')});
 $('a[data-u]').forEach(a=>{const box=a.closest('.qr');a.href=a.dataset.u;a.removeAttribute('data-u');a.className='go';while(a.nextSibling)a.append(a.nextSibling);if(box.tagName=='DIV')box.replaceWith(a)});
 $('.toc li').forEach(li=>{const id=li.querySelector('[data-ref]').dataset.ref,a=document.createElement('a');a.href='#'+id;li.querySelector('.n').remove();a.append(...li.childNodes);li.append(a)});
 $('[data-ref]').forEach(e=>{const t=e.previousSibling,a=document.createElement('a'),s=document.getElementById(e.dataset.ref);a.href='#'+e.dataset.ref;
  if(/ on page $/.test(t.data)){t.data=t.data.replace(/ on page $/,' (');a.textContent='jump there';e.after(')')}
  else{t.data=t.data.replace(/[Pp]age $/,'');a.textContent=s.querySelector('.head span').textContent}
  e.replaceWith(a)});
 $('.answers').forEach(r=>{const d=document.createElement('details');d.innerHTML='<summary>Show the answers</summary>';r.replaceWith(d);d.append(r)});
 $('a[href^="http"]').forEach(a=>{a.target='_blank';a.rel='noopener'});
 const up=document.createElement('a');up.href='#contents';up.className='up';up.textContent='Contents';document.body.append(up)});
fs.writeFileSync(out,await p.content());
const bad=[];for(const w of [360,390,430]){await p.setViewportSize({width:w,height:844});bad.push(...await p.evaluate(()=>{const W=innerWidth,o=[];if(document.documentElement.scrollWidth>W)o.push('sideways scroll at '+W);
 for(const e of document.querySelectorAll('p,h1,h2,h3,li,a'))for(const q of e.getClientRects())if(q.right>W+1||q.left<-1){o.push(W+': '+e.textContent.trim().slice(0,40));break}
 for(const a of document.querySelectorAll('a[href^="#"]'))if(!document.querySelector(a.getAttribute('href')))o.push('dead link '+a.href);return o}))}
await b.close();if(bad.length){console.error('PHONE EDITION\n'+[...new Set(bad)].join('\n'));process.exit(1)}console.log('wrote',out)})();
