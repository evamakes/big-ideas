"""Sudoku, word search and criss-cross generators. Same seed, same puzzle."""
import random
def _solve(g,limit=2,rng=None):
    best=None
    for i in range(81):
        if g[i]==0:
            r,c=divmod(i,9);used={g[r*9+k] for k in range(9)}|{g[k*9+c] for k in range(9)}|{g[(r//3*3+a)*9+c//3*3+b] for a in range(3) for b in range(3)}
            o=[n for n in range(1,10) if n not in used]
            if best is None or len(o)<len(best[1]): best=(i,o)
            if len(o)<2: break
    if best is None: return 1,g[:]
    i,o=best;n=0;sol=None
    if rng: rng.shuffle(o)
    for v in o:
        g[i]=v;k,s=_solve(g,limit-n,rng);n+=k;sol=sol or s
        if n>=limit: break
    g[i]=0;return n,sol
def sudoku(seed,clues=32):
    rng=random.Random(seed);_,sol=_solve([0]*81,1,rng);g=sol[:];order=list(range(81));rng.shuffle(order)
    for i in order:
        if sum(map(bool,g))<=clues: break
        v=g[i];g[i]=0
        if _solve(g)[0]!=1: g[i]=v
    assert _solve(g)[0]==1
    return g,sol
def wordsearch(words,size,seed,level=1):
    """1: across, down and diagonal. 2: some words backwards too. 3: every direction equally likely."""
    rng=random.Random(seed);dirs=[(0,1),(1,0),(1,1),(-1,1)];back=[(-a,-b) for a,b in dirs]
    if level==2: dirs=dirs*2+back
    if level==3: dirs=dirs+back
    for _ in range(500):
        g={};place={}
        for w in sorted(words,key=len,reverse=True):
            for _ in range(400):
                dy,dx=rng.choice(dirs);y,x=rng.randrange(size),rng.randrange(size)
                cs=[(y+dy*k,x+dx*k) for k in range(len(w))]
                if all(0<=a<size and 0<=b<size and g.get((a,b),w[k])==w[k] for k,(a,b) in enumerate(cs)):
                    for k,p in enumerate(cs): g[p]=w[k]
                    place[w]=cs;break
            else: break
        if len(place)==len(words):
            return [[g.get((y,x)) or rng.choice('ABCDEFGHIKLMNOPRSTUVWY') for x in range(size)] for y in range(size)],place
    raise SystemExit('word search words do not fit')
def crisscross(words,size,seed,tries=1500):
    rng=random.Random(seed);best=None
    for _ in range(tries):
        ws=words[:];rng.shuffle(ws);ws.sort(key=lambda w:-len(w)+rng.random()*4)
        g={};pl=[];cross=0
        def ok(w,y,x,dy,dx):
            if (y-dy,x-dx) in g or (y+dy*len(w),x+dx*len(w)) in g: return 0
            n=0
            for k,ch in enumerate(w):
                p=(y+dy*k,x+dx*k)
                if p in g:
                    if g[p]!=ch: return 0
                    n+=1
                elif (p[0]+dx,p[1]+dy) in g or (p[0]-dx,p[1]-dy) in g: return 0
            ys=[a for a,_ in g]+[y,y+dy*(len(w)-1)];xs=[b for _,b in g]+[x,x+dx*(len(w)-1)]
            return n if n<len(w) and max(ys)-min(ys)<size[0] and max(xs)-min(xs)<size[1] else 0
        def put(w,y,x,dy,dx):
            for k,ch in enumerate(w): g[(y+dy*k,x+dx*k)]=ch
            pl.append((w,y,x,dy,dx))
        put(ws[0],0,0,0,1);left=ws[1:];moved=True
        while moved:
            moved=False
            for w in left[:]:
                opts=[]
                for (y,x),ch in list(g.items()):
                    for k,c in enumerate(w):
                        if c==ch:
                            for dy,dx in((0,1),(1,0)):
                                n=ok(w,y-dy*k,x-dx*k,dy,dx)
                                if n: opts.append((n+rng.random()*.5,y-dy*k,x-dx*k,dy,dx))
                if opts:
                    o=max(opts);put(w,*o[1:]);cross+=int(o[0]);left.remove(w);moved=True
        score=(len(pl),cross)
        if best is None or score>best[0]: best=(score,dict(g),pl[:])
    _,g,pl=best;y0=min(y for y,_ in g);x0=min(x for _,x in g)
    g={(y-y0,x-x0):c for (y,x),c in g.items()};pl=[(w,y-y0,x-x0,dy) for w,y,x,dy,_ in pl]
    nums={p:i+1 for i,p in enumerate(sorted({(y,x) for _,y,x,_ in pl}))}
    return g,nums,pl
_U=[[r*9+c for c in range(9)] for r in range(9)]+[[r*9+c for r in range(9)] for c in range(9)]+[[(b//3*3+a)*9+b%3*3+d for a in range(3) for d in range(3)] for b in range(9)]
_P=[{j for u in _U if i in u for j in u}-{i} for i in range(81)]
def sudoku_level(g):
    """Solve it the way a person would. 1: only needs cells or boxes with one place left.
    2: also needs scanning whole rows and columns. 3: needs pencil marks (pairs, pointing) or worse."""
    c=[{v} if v else set(range(1,10)) for v in g];done=set();level=1
    def put(i,v): c[i]={v}
    def spread():
        ch=True
        while ch:
            ch=False
            for i in range(81):
                if len(c[i])==1 and i not in done:
                    done.add(i);ch=True
                    for j in _P[i]: c[j]=c[j]-c[i]
    def hidden(units):
        for u in units:
            for v in range(1,10):
                w=[i for i in u if v in c[i]]
                if len(w)==1 and len(c[w[0]])>1: put(w[0],v);return True
    spread()
    while len(done)<81:
        if hidden(_U[18:]): pass
        elif hidden(_U[:18]): level=max(level,2)
        else: return 3
        spread()
    return level
def sudoku_at(seed,level):
    for k in range(400):
        g,s=sudoku(seed+1000*k,{1:36,2:31,3:27}[level])
        if sudoku_level(g)==level: return g,s
    raise SystemExit('no sudoku found at that level')
