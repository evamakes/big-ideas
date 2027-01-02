# Makes the shelf record for one issue, printed as JSON: python3 shelf.py <NN> <first day> <last day>
# Also writes the cover picture beside the issue. Add the stored ids of the cover and PDF before saving the record.
import re,json,sys,html
import pathlib,subprocess
n,a,b=sys.argv[1:4];d=pathlib.Path(__file__).parent;g=f"{d}/issues/{n}"
cl=lambda s:html.unescape(re.sub(r'<[^>]+>','',s)).strip()
t=open(g+'/pages.html').read();toc=t[t.index('<ul class="toc">'):];toc=toc[:toc.index('</ul>')]
items=[{'t':cl(q[0]),'d':cl(q[1])} for q in re.findall(r'<h3>(.*?)</h3>(.*?)<span class="mood',toc,re.S)]
m=open(g+'/private/music.html').read()
songs=[{'t':cl(q[1]),'a':cl(q[2]),'u':html.unescape(q[0])} for q in re.findall(r'\{\{qr:(.*?)\}\}<span><b>(.*?)</b>(.*?)<em>',m,re.S)]
from pypdf import PdfReader
print(json.dumps({'no':int(n),'start':a,'end':b,'pages':len(PdfReader(f'{g}/unscroll-{n}.pdf').pages),'page':f'unscroll/{n}.html','items':items,'songs':songs,'read':False},ensure_ascii=False,indent=1))
subprocess.run(['pdftoppm','-r','90','-f','1','-l','1','-singlefile','-jpeg','-jpegopt','quality=86',f'{g}/unscroll-{n}.pdf',f'{g}/unscroll-{n}-cover'],check=True)
