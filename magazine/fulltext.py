"""Save one article's complete text from its feed, for a private copy.
python3 fulltext.py issues/01 NAME FEED_URL "words from the title"   -> issues/01/private/NAME.html
For text saved by hand or from a subscriber email: python3 fulltext.py issues/01 NAME file.html
The private folder is ignored by git. Never commit it: this repository is public."""
import sys,re,html,json,subprocess
from html.parser import HTMLParser
from pathlib import Path
import xml.etree.ElementTree as ET
A='{http://www.w3.org/2005/Atom}'; C='{http://purl.org/rss/1.0/modules/content/}encoded'
BLOCK={'p':'p','h1':'h3','h2':'h3','h3':'h3','h4':'h3','li':'p','blockquote':'p'}
SKIP={'figure','button','svg','script','style','form','picture','iframe','table'}
JUNK=re.compile(r'^(\[?\s*(Read|From the|Listen|Watch)\b.{0,160}\]?|Subscribe( now)?|Share( .*)?|Leave a comment|Thanks for reading.*|.*\b(free|paid) subscriber.*|Read more)$',re.I)
class P(HTMLParser):
    def __init__(s): super().__init__();s.out=[];s.cur='';s.tag='p';s.skip=0;s.bq=0;s.fn=0;s.num=''
    def flush(s):
        plain=html.unescape(re.sub(r'<[^>]+>','',s.cur)).strip()
        for t in('em','strong'):
            s.cur+=f'</{t}>'*(s.cur.count(f'<{t}>')-s.cur.count(f'</{t}>'))
        if plain and JUNK.match(plain): print('dropped:',plain[:120])
        elif plain:
            if s.num: s.cur=f'<b>{s.num}</b> '+s.cur.strip();s.num=''
            s.out.append(('q' if s.bq and s.tag=='p' else 'note' if s.fn and s.tag=='p' else s.tag,s.cur.strip()))
        s.cur='';s.tag='p'
    def handle_starttag(s,t,a):
        if t in SKIP:
            if t=='figure' and s.out and s.out[-1][1].endswith(':'): s.out.append(('p','<em>[Picture: see the original.]</em>'))
            s.skip+=1
        if s.skip: return
        a=dict(a);c=a.get('class') or ''
        if 'mention-wrap' in c: s.cur+=html.escape(json.loads(a['data-attrs'])['name'],quote=False)   # tagged names have no text in the feed
        if 'footnote-anchor' in c: s.cur+=f'<sup>{a["href"].split("-")[-1]}</sup>';s.skip+=1;s.fa=1;return
        if 'footnote-number' in c:
            s.flush()
            if not s.fn: s.out.append(('h3','Notes'))
            s.fn=1;s.num=a['id'].split('-')[-1];s.skip+=1;s.fa=1;return
        if t in BLOCK:
            s.flush();s.tag=BLOCK[t];s.bq+=t=='blockquote'
        elif t in('hr',): s.flush()
        elif t=='br': s.cur+='<br>'
        elif t in('em','i'): s.cur+='<em>'
        elif t in('strong','b'): s.cur+='<strong>'
    def handle_endtag(s,t):
        if t in SKIP: s.skip=max(0,s.skip-1);return
        if t=='a' and getattr(s,'fa',0): s.fa=0;s.skip-=1;return
        if s.skip: return
        if t in BLOCK: s.flush();s.bq-=t=='blockquote'
        elif t in('em','i'): s.cur+='</em>'
        elif t in('strong','b'): s.cur+='</strong>'
    def handle_data(s,d):
        if not s.skip: s.cur+=html.escape(d,quote=False)
if __name__=='__main__':
    issue,name,src=sys.argv[1:4]
    if len(sys.argv)>4:
        r=ET.fromstring(subprocess.run(['curl','-sSLf','-m','40','-A','Mozilla/5.0',src],capture_output=True,check=True).stdout);raw=None
        for i in r.findall('.//item') or r.findall(A+'entry'):
            t=html.unescape(i.findtext('title') or i.findtext(A+'title') or '')
            if sys.argv[4].lower() in t.lower():
                raw=i.findtext(C) or i.findtext(A+'content') or '';link=i.findtext('link') or i.find(A+'link').get('href');break
        if raw is None: sys.exit('no article with that title in the feed')
        print(t,'|',link.split('?')[0])
    elif src.endswith(('.pdf','.txt')):   # an article saved from a subscription, as a PDF or plain text
        t=subprocess.run(['pdftotext',src,'-'],capture_output=True,text=True,check=True).stdout if src.endswith('.pdf') else Path(src).read_text()
        raw=''.join(f'<p>{html.escape(x)}</p>' for x in re.split(r'\n\s*\n',t) if x.strip())
    else: raw=Path(src).read_text()
    p=P();p.feed(raw);p.flush();out=[]
    for t,x in p.out:
        x=x.replace('</strong><strong>','');m=re.fullmatch(r'<strong>(.*?)</strong>',x)          # a wholly bold line is a subheading
        if t=='p' and m and len(x)<160 and '<strong>' not in m[1]: t,x='h3',m[1]
        open_={'q':'<p class="q">','note':'<p class="note">'}.get(t,f'<{t}>');t='p' if t in('q','note') else t
        out.append(f'{open_}{re.sub(chr(92)+"s+"," ",x)}</{t}>')
    d=Path(issue)/'private';d.mkdir(exist_ok=True);(d/f'{name}.html').write_text('\n'.join(out))
    words=len(re.sub('<[^>]+>',' ',' '.join(out)).split());print(words,'words saved')
    if words<400: print('WARNING: short. This may be a paid post cut off by the paywall.')
