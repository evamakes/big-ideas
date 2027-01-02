"""List what the feeds published recently: python3 fetch.py [days]"""
import sys,re,html,subprocess,datetime as dt
from email.utils import parsedate_to_datetime
import xml.etree.ElementTree as ET
from pathlib import Path
A='{http://www.w3.org/2005/Atom}'; C='{http://purl.org/rss/1.0/modules/content/}encoded'
days=int(sys.argv[1]) if len(sys.argv)>1 else 7
since=dt.datetime.now(dt.timezone.utc)-dt.timedelta(days=days)
clean=lambda x:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',x or ''))).strip()
for line in (Path(__file__).parent/'feeds.txt').read_text().splitlines():
    if not line.strip() or line.startswith('#'): continue
    name,url=[x.strip() for x in line.split('|',1)]
    print(f'\n## {name}')
    r=subprocess.run(['curl','-sSLf','-m','30','-A','Mozilla/5.0',url],capture_output=True)
    try: root=ET.fromstring(r.stdout)
    except ET.ParseError: print('  (could not read this feed)',r.stderr.decode()[:120]); continue
    for i in root.findall('.//item') or root.findall(A+'entry'):
        g=lambda k:i.findtext(k) or i.findtext(A+k) or ''
        d=g('pubDate') or g('published')
        try:
            when=parsedate_to_datetime(d) if ',' in d else dt.datetime.fromisoformat(d.replace('Z','+00:00'))
            if when.tzinfo is None: when=when.replace(tzinfo=dt.timezone.utc)
        except ValueError: continue
        if when<since: continue
        link=g('link') or i.find(A+'link').get('href')
        words=len(clean(i.findtext(C) or g('content')).split())
        print(f"- {when:%d %b} | {clean(g('title'))} | {clean(g('description') or g('summary'))[:160]} | {words} words in feed | {link.split('?')[0]}")
