const {chromium}=require('playwright');
(async()=>{const [,,src,pdf]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:1000,height:1300}});
await p.goto('file://'+src);await p.evaluate(()=>document.fonts.ready);
const rep=await p.evaluate(()=>{
 const mm=document.createElement('div');mm.style.cssText='position:absolute;height:100mm';document.body.append(mm);const MM=mm.getBoundingClientRect().height/100;mm.remove();
 // Articles (.flow) run over as many pages as they need: whatever spills into a third column moves to a new page.
 const spill=body=>{const edge=body.getBoundingClientRect().right-2,w=document.createTreeWalker(body,NodeFilter.SHOW_TEXT),r=document.createRange();let n;
  const over=(n,i)=>{r.setStart(n,i);r.setEnd(n,i+1);const q=r.getClientRects();return q.length&&q[q.length-1].left>edge};
  while(n=w.nextNode()){const L=n.data.length;if(!n.data.trim())continue;let e=L-1;while(e>0&&/\s/.test(n.data[e]))e--;if(!over(n,e))continue;
   let lo=0,hi=e;while(lo<hi){const m=(lo+hi)>>1;let k=m;while(k<hi&&/\s/.test(n.data[k]))k++;if(over(n,k))hi=m;else lo=m+1}return [n,lo]}return null};
 const alone=[];for(const first of [...document.querySelectorAll('.flow')]){let page=first;const after=first.querySelector('.after');if(after)after.remove();
  for(let g=0;g<30;g++){const body=page.querySelector('.body'),lim=page.querySelector('.foot').getBoundingClientRect().top-4*MM;
   body.style.height=(lim-body.getBoundingClientRect().top)+'px';body.style.columnFill='auto';
   const cut=spill(body);
   if(!cut){body.style.height='';body.style.columnFill='balance';
    if(after){page.querySelector('.foot').before(after);
     if(after.getBoundingClientRect().bottom>lim+2){after.remove();const c=cont(page,first);page.after(c);c.querySelector('.body').replaceWith(after);alone.push(first.id)}}
    break}
   const r=document.createRange();r.setStart(cut[0],cut[1]);r.setEndAfter(body.lastChild);const pr=document.createRange();pr.setStart(cut[0].parentElement.closest('p,h3'),0);pr.setEnd(cut[0],cut[1]);const mid=pr.toString().trim()!='';
   const rest=r.extractContents(),c=cont(page,first);page.after(c);const nb=c.querySelector('.body');nb.append(rest);if(mid&&nb.firstElementChild)nb.firstElementChild.classList.add('cont');
   for(const e of [...body.children,...nb.children])if(!e.textContent.trim())e.remove();page=c}}
 function cont(page,first){const c=document.createElement('section');c.className='page more';const h=first.querySelector('.head').cloneNode(true);h.lastElementChild.className='';h.lastElementChild.textContent=first.dataset.title;
  const bd=document.createElement('div');bd.className=first.querySelector('.body').className.replace('first','').replace('lc','');c.style.cssText=first.style.cssText;c.append(h,bd,first.querySelector('.foot').cloneNode(true));return c}
 // Pad with ruled pages before the last page so the total prints double-sided as a booklet.
 const last=[...document.querySelectorAll('.page')].pop();let pad=0;while(document.querySelectorAll('.page').length%4){const s=document.createElement('section');s.className='page';s.innerHTML='<div class="head"><span>Your page</span><span>Notes, doodles, shopping list</span></div><ul class="lines">'+'<li></li>'.repeat(24)+'</ul><div class="foot"><span>Unscroll</span><b></b></div>';last.before(s);pad++}
 const all=[...document.querySelectorAll('.page')];all.forEach((s,i)=>{s.dataset.n=i+1;s.classList.add(i%2?'even':'odd');const b=s.querySelector('.foot b');if(b)b.textContent=i+1});
 for(const e of document.querySelectorAll('[data-ref]')){const t=document.getElementById(e.dataset.ref);e.textContent=t?t.dataset.n:'??'}
 const o=[];for(const s of all){const r=s.getBoundingClientRect(),f=s.querySelector('.foot'),lim=f?f.getBoundingClientRect().top:r.bottom;
  for(const e of s.querySelectorAll('p,li,h1,h2,h3,.qr')){if(e.closest('.foot'))continue;for(const q of e.getClientRects())if(q.bottom>lim+1||q.right>r.right-20||q.left<r.left+15||q.top<r.top){o.push(s.dataset.n+': '+e.textContent.trim().slice(0,50)+' '+Math.round(q.bottom-lim));break}}}
 return {o,alone,n:all.length,pad}});
await p.pdf({path:pdf,preferCSSPageSize:true,printBackground:true,tagged:true,outline:true});await b.close();
if(rep.alone.length)console.log('ending sits alone on a page (set a smaller --fs on the section):',rep.alone.join(', '));
if(rep.o.length){console.error('OVERFLOW\n'+rep.o.join('\n'));process.exit(1)}console.log('wrote',pdf,rep.n,'pages, of which notes pages:',rep.pad)})();
