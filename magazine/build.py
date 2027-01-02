"""Build an issue: python3 build.py issues/01  ->  issues/01/<pdf name>.pdf
Needs: pip install segno, and Node with Playwright/Chromium."""
import sys,re,json,subprocess,io
from pathlib import Path
import segno,puzzles
here=Path(__file__).parent.resolve();issue=(here/sys.argv[1]).resolve() if not Path(sys.argv[1]).is_absolute() else Path(sys.argv[1])
cfg=json.loads((issue/'issue.json').read_text());body=(issue/'pages.html').read_text()
def qr(m):
    b=io.BytesIO();segno.make(m[1],error='l').save(b,kind='svg',xmldecl=False,svgns=True,omitsize=True,border=0,dark='#12332b');return b.getvalue().decode()
g,sol=puzzles.sudoku(cfg['seed'])
def sud(a,cls): return f'<div class="sud {cls}">'+''.join(f'<i class="{"g" if g[i] else ""}">{v or ""}</i>' for i,v in enumerate(a))+'</div>'
ws,place=puzzles.wordsearch(cfg['wordsearch']['words'],13,cfg['seed']);hit={p for c in place.values() for p in c}
def wsh(s): return '<div class="ws">'+''.join(f'<i class="{"h" if s and (y,x) in hit else ""}">{c}</i>' for y,r in enumerate(ws) for x,c in enumerate(r))+'</div>'
clues=cfg['crossword'];cg,nums,pl=puzzles.crisscross(list(clues),(14,17),cfg['seed'])
missing=set(clues)-{p[0] for p in pl}
if missing: print('left out of crossword:',missing)
H=max(y for y,_ in cg)+1;W=max(x for _,x in cg)+1
def cw(s):
    o=f'<svg class="cw" viewBox="-.05 -.05 {W+.1} {H+.1}">'
    for (y,x),c in cg.items():
        o+=f'<rect x="{x}" y="{y}" width="1" height="1" fill="#fff" stroke="#12332b" stroke-width=".045"/>'
        if (y,x) in nums and not s: o+=f'<text x="{x+.07}" y="{y+.31}" font-size=".29" font-weight="600">{nums[y,x]}</text>'
        if s: o+=f'<text x="{x+.5}" y="{y+.75}" font-size=".7" text-anchor="middle">{c}</text>'
    return o+'</svg>'
def cl(d): return ''.join(f'<li><b>{n}</b>{clues[w]}{"" if clues[w].endswith(")") else f" ({len(w)})"}</li>' for n,w in sorted((nums[y,x],w) for w,y,x,dy in pl if dy==d))
sub={'sudoku':sud(g,''),'sudoku_solution':sud(sol,'s'),'wordsearch':wsh(0),'wordsearch_solution':wsh(1),'words':''.join(f'<li>{w}</li>' for w in sorted(cfg['wordsearch']['words'])),
 'crossword':cw(0),'crossword_solution':cw(1),'across':cl(0),'down':cl(1)}
for f in issue.glob('*.svg'): sub[f.stem]=f.read_text()
if (issue/'story.html').exists(): 
    # <!--page--> in story.html marks where the story turns the page, mid-paragraph if need be
    sub['story_a'],sub['story_b']=(issue/'story.html').read_text().split('<!--page-->')
    sub['story_a']+='</p>';sub['story_b']='<p style="text-indent:0">'+sub['story_b']
for k,v in sub.items(): body=body.replace('{{'+k+'}}',v)
body=re.sub(r"(?<=\w)'",'’',body)
body=body.replace('T-shirt','<span class="nb">T-shirt</span>')
body=re.sub(r'\{\{qr:(.+?)\}\}',qr,body)
assert '{{' not in body,re.findall(r'\{\{.*?\}\}',body)
parts=body.split('<section class="page')
body=parts[0]+''.join(f'<section data-n="{i}" class="page'+x.replace('{#}',str(i)) for i,x in enumerate(parts[1:],1))
out=here/'.build.html'
out.write_text(f'<!DOCTYPE html><html lang="en-AU"><meta charset="utf-8"><title>{cfg["title"]}</title><link rel="stylesheet" href="fonts.css"><link rel="stylesheet" href="style.css"><body>{body}</body></html>')
r=subprocess.run(['node',str(here/'print.js'),str(out),str(issue/cfg['pdf'])]);sys.exit(r.returncode)
