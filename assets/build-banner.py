import math,sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
P='/home/elmar/.local/share/fonts/Geologica-Variable.ttf'
def inst(w,s):
    f=TTFont(P); ax={a.axisTag:a.defaultValue for a in f['fvar'].axes}
    ax['wght']=w
    if 'SHRP' in ax: ax['SHRP']=s
    return instantiateVariableFont(f,ax)
B=inst(900,0); M=inst(500,0)
def text(f,t,x,y,size,track=0):
    gs=f.getGlyphSet(); cm=f.getBestCmap(); k=size/f['head'].unitsPerEm; d=''; 
    for c in t:
        g=cm[ord(c)]; p=SVGPathPen(gs,ntos=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')); gs[g].draw(TransformPen(p,(k,0,0,-k,x,y))); d+=p.getCommands(); x+=gs[g].width*k+track*size
    return d,x-track*size
W,H,m=1280,500,48
red,ink,white='#E4002B','#141B33','#FFFFFF'
tr=-.035; cap=B['OS/2'].sCapHeight/B['head'].unitsPerEm
# solve size so tile + "abbarov" fills the width
def rest(s): return text(B,'abbarov',0,0,s,tr)[1]
s=100
for _ in range(40):
    tile=cap*s*1.0; s*= (W-2*m)/(tile+.03*s+rest(s))
tile=cap*s; base2=H-m-4; top2=base2-tile
ab,_=text(B,'abbarov',m+tile+.03*s,base2,s,tr)
s1=s; base1=top2-40; el,ex=text(B,'Elmar',m-14,base1,s1,tr)
# crescent + eight-point star
R=tile/2; cx,cy=m+R,top2+R; r=R*.80; ox=R*.27
# intersection of circles for a clean crescent
a=(ox*ox+R*R-r*r)/(2*ox); h=math.sqrt(R*R-a*a)
cres=f'M{cx+a:.1f} {cy-h:.1f}A{R:.1f} {R:.1f} 0 1 0 {cx+a:.1f} {cy+h:.1f}A{r:.1f} {r:.1f} 0 1 1 {cx+a:.1f} {cy-h:.1f}Z'
sx=cx+R*.50; so=R*.40; pts=[]
for i in range(16):
    q=so if i%2==0 else so*.52; t=math.pi*i/8
    pts.append(f'{sx+q*math.cos(t):.1f},{cy+q*math.sin(t):.1f}')
jw=text(B,'J',0,0,s)[1]; J,_=text(B,'J',m+(tile-jw)*.72,base2,s)
lines=['Information security','MSc at UNEC','TA at Holberton School','Founder, Cyber Club UNEC']
rx=806; ls=33; lh=45; y=base1-lh*(len(lines)-1)
small=''.join(text(M,l,rx,y+i*lh,ls,-.01)[0] for i,l in enumerate(lines))
pad=10; T=tile+2*pad+10
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t"><title id="t">Elmar Cabbarov, also written Elmar Jabbarov. Information security, MSc at UNEC, TA at Holberton School, founder of Cyber Club UNEC.</title>
<style>.c,.j,.s{{animation:9s cubic-bezier(.7,0,.2,1) infinite}}.c{{animation-name:c}}.j{{animation-name:j;transform:translateY({T:.0f}px)}}.s{{animation-name:s;transform-box:fill-box;transform-origin:center}}
@keyframes c{{0%,42%{{transform:none}}50%,92%{{transform:translateY(-{T:.0f}px)}}92.01%{{transform:translateY({T:.0f}px)}}100%{{transform:none}}}}
@keyframes j{{0%,42%{{transform:translateY({T:.0f}px)}}50%,92%{{transform:none}}100%{{transform:translateY(-{T:.0f}px)}}}}
@keyframes s{{0%,8%{{transform:none}}34%,100%{{transform:rotate(90deg)}}}}
@media(prefers-reduced-motion:reduce){{.c,.j,.s{{animation:none}}}}</style>
<clipPath id="k"><rect x="{m-4}" y="{top2-pad:.1f}" width="{tile+8:.1f}" height="{tile+2*pad:.1f}"/></clipPath>
<rect width="{W}" height="{H}" fill="{red}"/>
<path d="{el}" fill="{ink}"/><path d="{small}" fill="{white}"/>
<path d="{ab}" fill="{white}"/>
<g clip-path="url(#k)" fill="{white}"><g class="c"><path d="{cres}"/><polygon class="s" points="{' '.join(pts)}"/></g><path class="j" d="{J}"/></g>
</svg>'''
open(sys.argv[1],'w').write(svg); print(s,top2,base1,ex,len(svg))
