"""Draws this issue's illustrations."""
import math,random
from pathlib import Path
D=Path(__file__).parent;R=random.Random(4)
T,G,P,B='#f26414','#12332b','#f9c3cd','#ffdf8c'
def seg(cx,cy,r,a,w,dx=0):
    # one wedge, outlined thickly in its own colour so the corners are soft
    k=w/2*.80;cx+=dx*math.cos(a);cy+=dx*math.sin(a)
    i=r*.13;o=r*.93
    pt=lambda q,t:(cx+q*math.cos(t),cy+q*math.sin(t))
    x0,y0=pt(i,a);x1,y1=pt(o,a-k);x2,y2=pt(o,a+k)
    d=f'M{x0:.1f} {y0:.1f}L{x1:.1f} {y1:.1f}A{o:.1f} {o:.1f} 0 0 1 {x2:.1f} {y2:.1f}Z'
    s=f'<path d="{d}" fill="{T}" stroke="{T}" stroke-width="{r*.055:.1f}" stroke-linejoin="round"/>'
    for _ in range(34):
        q=r*math.sqrt(R.uniform(.12,.80));t=a+R.uniform(-.72,.72)*k*min(1,q/r*1.15);l=r*R.uniform(.04,.1)
        x,y=pt(q,t);X,Y=pt(q+l,t);s+=f'<path d="M{x:.1f} {y:.1f}L{X:.1f} {Y:.1f}" stroke="{R.choice(["#ff9a4d","#ff8430","#ffb877"])}" stroke-width="{r*.016:.1f}" stroke-linecap="round"/>'
    return s
def slice_(cx,cy,r,n=10,rot=0,out=None,skip=()):
    s=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#e04f05"/><circle cx="{cx}" cy="{cy}" r="{r*.955}" fill="#fff3dc"/>'
    w=2*math.pi/n
    for i in range(n):
        if i not in skip: s+=seg(cx,cy,r*.90,rot+i*w,w,r*.5 if i==out else 0)
    return s
svg=lambda vb,s,c='':f'<svg class="{c}" viewBox="{vb}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{s}</svg>'
D.joinpath('cover.svg').write_text(svg('0 0 210 297',f'<rect width="210" height="297" fill="{P}"/><path d="M0 297L0 214L210 92L210 297Z" fill="{B}"/>'+slice_(151,193,86,10,.12,skip=(5,))+seg(104,178,77,math.pi+.34,2*math.pi/10),'art'))
s=f'<rect width="210" height="54" fill="{P}"/><path d="M34 54L64 0L164 0L134 54Z" fill="{B}"/>'
s+=slice_(50,30,38,10,.2,skip=(0,))+''.join(seg(x,y,r,a,.66) for x,y,r,a in((100,14,40,.25),(112,46,38,-.2),(160,12,36,.75)))
D.joinpath('orange.svg').write_text(svg('0 0 210 54',s,'band'))
s='';cx,cy,r=50,50,44
rows=13
for i in range(rows):
    la=-math.pi/2+(i+.5)*math.pi/rows;n=max(4,int(22*math.cos(la)));h=r*math.pi/rows*math.cos(la)
    y=cy+r*math.sin(la);hh=r*(math.sin(la+math.pi/rows/2)-math.sin(la-math.pi/rows/2));rw=r*math.cos(la)
    for j in range(n):
        a,b=[-math.pi/2+(j+q)*math.pi/n for q in(0,1)];x1,x2=cx+rw*math.sin(a),cx+rw*math.sin(b)
        s+=f'<rect x="{x1:.2f}" y="{y-hh/2:.2f}" width="{x2-x1:.2f}" height="{hh:.2f}" fill="{R.choice([T,P,B,B,"#fff","#1f6b57","#f7a1b0"])}" stroke="{G}" stroke-width=".45"/>'
D.joinpath('disco.svg').write_text(svg('0 -30 100 126',f'<path d="M50 -30V7" stroke="{G}" stroke-width="1"/>'+s,'disco'))
D.joinpath('tee.svg').write_text(svg('0 0 100 92','<path d="M35 6L9 18L1 41L18 47L21 38V88H79V38L82 47L99 41L91 18L65 6C61 15 39 15 35 6Z" fill="#fff" stroke="#fff" stroke-width="2" stroke-linejoin="round"/><path d="M33 7C38 19 62 19 67 7M21 38L23 28M79 38L77 28M30 62C38 66 42 60 50 64" fill="none" stroke="#b9cbc4" stroke-width=".8" stroke-linecap="round"/>','tee'))
L='M0 0C7 -11 21 -12 32 0C21 10 8 10 0 0Z'
s=''
for x,y,a,c,k in((20,18,28,T,.9),(64,30,-22,'#1f6b57',.62),(104,12,48,B,.8),(140,30,-8,T,.55),(172,12,20,P,.85)):
    s+=f'<g transform="translate({x} {y}) rotate({a}) scale({k})"><path d="{L}" fill="{c}"/><path d="M-6 1L28 0" stroke="{G}" stroke-width=".7" stroke-linecap="round"/></g>'
D.joinpath('leaves.svg').write_text(svg('0 0 210 46',s,'leaves'))
# Virgo by real positions (RA hours, dec degrees), south up as seen from Australia
S={'nu':(11.764,6.53,2.2),'Zavijava':(11.845,1.76,2.5),'Zaniah':(12.332,-.67,2.3),'Porrima':(12.694,-1.45,3.3),'Spica':(13.42,-11.16,5.5),'Minelauva':(12.927,3.40,2.7),'Vindemiatrix':(13.036,10.96,3.1),'Heze':(13.578,-.60,2.7),'tau':(14.027,1.54,2.1),'109':(14.771,1.89,2.3),'Syrma':(14.267,-6.0,2.1),'mu':(14.718,-5.66,2.1)}
q=lambda n:((S[n][0]-11.764)*15*2.75+14,(S[n][1]+11.16)*2.75+16)
R=random.Random(9);s=f'<rect width="152" height="92" fill="{G}"/>'
for _ in range(110):s+=f'<circle cx="{R.uniform(0,152):.1f}" cy="{R.uniform(0,92):.1f}" r="{R.choice([.18,.25,.38])}" fill="#fff" opacity=".55"/>'
for l in('nu Zavijava Zaniah Porrima Spica','Porrima Minelauva Vindemiatrix','Minelauva Heze Spica','Heze tau 109','Spica Syrma mu'):
    s+='<path d="M'+'L'.join('%.1f %.1f'%q(n) for n in l.split())+f'" fill="none" stroke="{P}" stroke-width=".5"/>'
for n,(_,_,m) in S.items():
    x,y=q(n);s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{m*.45:.2f}" fill="{B}"/>'
    if n in('Spica','Porrima','Vindemiatrix'):s+=f'<text x="{x+4:.1f}" y="{y+1.3:.1f}" font-size="4" fill="#fff">{n}</text>'
D.joinpath('virgo.svg').write_text(svg('0 0 152 92',s,'stars'))
