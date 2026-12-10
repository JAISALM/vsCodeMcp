# pradhaana prashnam title generator - run locally:  python title_build.py
# needs:  pip install fonttools uharfbuzz cairosvg pillow
# Windows: cairosvg needs the Cairo DLL - easiest is "pip install cairosvg" inside a
# conda env with "conda install -c conda-forge cairo", or use WSL.
import os, urllib.request
os.makedirs('fonts', exist_ok=True)
base='https://raw.githubusercontent.com/google/fonts/main/ofl/'
for f in ['baloochettan2/BalooChettan2%5Bwght%5D.ttf','rye/Rye-Regular.ttf']:
    p='fonts/'+f.split('/')[1]
    if not os.path.exists(p): urllib.request.urlretrieve(base+f,p)
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
if not os.path.exists('fonts/Baloo-XB.ttf'):
    t=TTFont('fonts/BalooChettan2%5Bwght%5D.ttf'); instantiateVariableFont(t,{'wght':800},inplace=True); t.save('fonts/Baloo-XB.ttf')
os.makedirs('out', exist_ok=True)

# ================= glyph helpers =================
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.boundsPen import BoundsPen
import uharfbuzz as hb
FN='fonts/Baloo-XB.ttf'
tt=TTFont(FN); GS=tt.getGlyphSet(); GO=tt.getGlyphOrder()
HBF=hb.Font(hb.Face(hb.Blob.from_file_path(FN)))
def shape(word):
    b=hb.Buffer(); b.add_str(word); b.guess_segment_properties(); hb.shape(HBF,b)
    out=[];x=0
    for i,p in zip(b.glyph_infos,b.glyph_positions):
        out.append((GO[i.codepoint],x+p.x_offset,p.y_offset)); x+=p.x_advance
    return out,x
def contours(name):
    rp=DecomposingRecordingPen(GS); GS[name].draw(rp)
    cs=[];cur=[]
    for op,a in rp.value:
        cur.append((op,a))
        if op in('closePath','endPath'): cs.append(cur);cur=[]
    res=[]
    for c in cs:
        sp=SVGPathPen(GS); bp=BoundsPen(GS)
        for op,a in c: getattr(sp,op)(*a); getattr(bp,op)(*a)
        res.append((sp.getCommands(),bp.bounds))
    return res
def path(name):
    sp=SVGPathPen(GS); GS[name].draw(sp); return sp.getCommands()
def bounds(name):
    bp=BoundsPen(GS); GS[name].draw(bp); return bp.bounds

# ================= title =================
import math, json, cairosvg, io, random
from PIL import Image, ImageFilter, ImageDraw, ImageFont, ImageEnhance, ImageChops

OUT='out/'
W,H=1344,768; S=0.30
INK='#1d1a17'; CREAM='#f3e6cc'; RED='#d24a2c'; GREEN='#2f8a4a'; GREEN2='#5fb36a'
GOLD='#e8b13a'; GOLDD='#a8761c'; WOOD='#c98a3c'; WOODD='#7a4b1e'
def P(word,ox,oy):  # glyphs placed in canvas coords
    g,adv=shape(word); return [(n,ox+x*S,oy-y*S) for n,x,y in g],adv*S
SB,SW=0.52,0.26   # big shared പ്ര, smaller branch words
OX,YB=70,560      # left edge, baseline of the big പ്ര
def place(word,skip,ox,oy,k):
    g,_=shape(word); g=g[skip:]; x0=g[0][1]
    return [(n,ox+(x-x0)*k,oy-y*k,k) for n,x,y in g]
PRA=[(n,OX+x*SB,YB-y*SB,SB) for n,x,y in shape('പ്ര')[0]]
RX=OX+(284+923)*SB+14
TOP=place('പ്രധാന',2,RX,YB-200,SW); BOT=place('പ്രശ്നം',2,RX,YB,SW)
def gp(n,x,y,fill,extra=''):
    return f'<path transform="translate({x:.1f},{y:.1f}) scale({S},{-S})" d="{path(n)}" fill="{fill}" {extra}/>'
def cpath(d,x,y,fill,extra=''):
    return f'<path transform="translate({x:.1f},{y:.1f}) scale({S},{-S})" d="{d}" fill="{fill}" {extra}/>'
# ---- ladder along the ra-sign centreline (font units, local) ----
def bez(p,t):
    a,b,c,d=p; m=1-t
    return tuple(m**3*a[i]+3*m*m*t*b[i]+3*m*t*t*c[i]+t**3*d[i] for i in (0,1))
CL=[(250,575),(60,430),(70,-120),(320,-140)]
def ladder(x,y,mono):
    pts=[bez(CL,i/60) for i in range(61)]
    def off(k):
        r=[]
        for i,(px,py) in enumerate(pts):
            a=pts[max(i-1,0)];b=pts[min(i+1,60)]; dx,dy=b[0]-a[0],b[1]-a[1]; l=math.hypot(dx,dy)
            r.append((px-dy/l*k,py+dx/l*k))
        return r
    A,B=off(-62),off(62)
    T=lambda p:(x+p[0]*S,y-p[1]*S)
    rail=lambda R:'M'+' L'.join(f'{T(p)[0]:.1f},{T(p)[1]:.1f}' for p in R)
    col=INK if mono else WOOD; out=''
    rungs=''.join(f'<line x1="{T(A[i])[0]:.1f}" y1="{T(A[i])[1]:.1f}" x2="{T(B[i])[0]:.1f}" y2="{T(B[i])[1]:.1f}"/>' for i in range(4,60,7))
    for sw,c in ([(20,INK)] if mono else [(22,INK),(13,col)]):
        out+=f'<g stroke="{c}" stroke-width="{sw}" stroke-linecap="round" fill="none"><path d="{rail(A)}"/><path d="{rail(B)}"/>{rungs}</g>'
    return out
def snake_head(x,y,mono):
    hx,hy=x+215*S,y-585*S
    body=INK if mono else GREEN
    s=f'<g transform="translate({hx:.1f},{hy:.1f}) rotate(-35)">'
    if not mono: s+=f'<path d="M-4,-46 l-6,-16 m6,16 l6,-16" stroke="{RED}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    s+=f'<ellipse cx="0" cy="-14" rx="27" ry="36" fill="{body}" stroke="{INK}" stroke-width="5"/>'
    if not mono: s+=f'<circle cx="-11" cy="-26" r="6" fill="{CREAM}"/><circle cx="11" cy="-26" r="6" fill="{CREAM}"/><circle cx="-10" cy="-27" r="3" fill="{INK}"/><circle cx="12" cy="-27" r="3" fill="{INK}"/>'
    return s+'</g>'
def coin(n,x,y,mono):
    (x0,y0,x1,y1)=bounds(n); cx,cy=x+(x0+x1)/2*S,y-(y0+y1)/2*S; r=(x1-x0)/2*S+4
    if mono: return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{INK}"/><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r*0.45:.1f}" fill="white"/>'
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{GOLD}" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r*0.78:.1f}" fill="none" stroke="{GOLDD}" stroke-width="4" stroke-dasharray="3 5"/>'
            +gp(n,x,y,'#c99a2e')+f'<circle cx="{cx-r*0.4:.1f}" cy="{cy-r*0.45:.1f}" r="{r*0.15:.1f}" fill="#fff3c4" opacity=".8"/>')
def bag(bx,by,mono):
    f=INK if mono else GREEN; s=f'<g transform="translate({bx:.1f},{by:.1f}) rotate(12)">'
    s+=f'<path d="M-22,-48 Q0,-38 22,-48 L12,-28 Q55,-5 52,38 Q50,62 0,62 Q-50,62 -52,38 Q-55,-5 -12,-28 Z" fill="{f}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
    if not mono: s+=f'<path d="M-16,-28 Q0,-22 16,-28" stroke="{GOLD}" stroke-width="7" fill="none"/><text x="0" y="40" font-family="DejaVu Sans" font-weight="bold" font-size="54" text-anchor="middle" fill="{CREAM}">₹</text>'
    return s+'</g>'
def scales_pattern():
    return (f'<pattern id="scales" patternUnits="userSpaceOnUse" width="18" height="14"><rect width="18" height="14" fill="{GREEN}"/>'
            f'<path d="M0,7 L9,0 L18,7 L9,14 Z" fill="{GREEN2}" stroke="{INK}" stroke-width="1.2" opacity=".85"/></pattern>'
            f'<pattern id="notes" patternUnits="userSpaceOnUse" width="14" height="14" patternTransform="rotate(-20)"><rect width="14" height="14" fill="{GREEN}"/><rect width="14" height="4" fill="{GREEN2}"/></pattern>')
def title(mono, shadow=True):
    global S
    s=''; layers=[]
    def letters(dx,dy,flat):
        global S
        m=mono or flat; o=''
        st=lambda: '' if m else f'stroke="{INK}" stroke-width="{6/S:.0f}"'
        for n,x,y,k in PRA+TOP+BOT:
            S=k; x+=dx; y+=dy
            if n=='ViramaRa.mlm': o+=ladder(x,y,m); continue
            if n=='Anuswara.mlm': o+=coin(n,x,y,m); continue
            if n=='ShaNa.mlm':
                sha,na=sorted(contours(n),key=lambda c:-c[1][3])
                o+=cpath(sha[0],x,y,INK if m else 'url(#scales)',st())+cpath(na[0],x,y,INK if m else '#2a5c8f',st())
                o+=snake_head(x,y,m); continue
            fill=INK if m else (RED if n=='Pa.mlm' else 'url(#notes)')
            o+=gp(n,x,y,fill,st())
        n,x,y,k=TOP[-1]; S=k; o+=bag(x+dx+330*S, y+dy-800*S, m)
        return o
    if shadow and not mono: s+=f'<g opacity="1">{letters(9,9,True)}</g>'
    s+=letters(0,0,False)
    return s
def svg(body,bg=None):
    b=f'<rect width="{W}" height="{H}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{scales_pattern()}</defs>{b}{body}</svg>'
color=svg(title(False)); mono=svg(title(True),'white')
open(OUT+'title_layers.svg','w').write(color)
def png(s,fn=None):
    d=cairosvg.svg2png(bytestring=s.encode()); im=Image.open(io.BytesIO(d)).convert('RGBA')
    if fn: im.save(fn)
    return im
t=png(color,OUT+'title_color_transparent.png'); png(mono,OUT+'title_master_bw.png')
# paper version for img2img
paper=Image.new('RGBA',(W,H),CREAM); random.seed(3)
noise=Image.effect_noise((W,H),18).convert('L'); paper=Image.blend(paper,Image.merge('RGBA',[noise]*3+[Image.new('L',(W,H),255)]),0.06)
paper.alpha_composite(t); paper.convert('RGB').save(OUT+'title_color_paper.png')

# ================= background + preview =================
import random, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
OUT='out/'
BW,BH=1080,1350; random.seed(7)
pal=['#e58c8a','#4f7fa8','#efe3c6','#a9a49a','#e8b13a','#7aa36b','#e07b3a','#c95b7a','#3f8f9a','#d9452b']
num=['#f4ead0','#d9452b','#2f6f9f','#3f8a4f','#7a2e5a','#1d1a17']
img=Image.new('RGB',(BW,BH),'#efe2c4'); d=ImageDraw.Draw(img)
f=ImageFont.truetype('fonts/Rye-Regular.ttf',58)
cw,ch=BW/10,BH/10
for r in range(10):
    for c in range(10):
        n=100-r*10-(c if r%2==0 else 9-c)   # real board: boustrophedon, 100 top-left
        x0,y0=c*cw+5,r*ch+5; bg=random.choice(pal)
        d.rounded_rectangle([x0,y0,x0+cw-10,y0+ch-10],8,fill=bg)
        col=random.choice([k for k in num if k!=bg]); t=str(n)
        bb=d.textbbox((0,0),t,font=f); tx=x0+(cw-10-(bb[2]-bb[0]))/2-bb[0]; ty=y0+(ch-10-(bb[3]-bb[1]))/2-bb[1]
        d.text((tx+4,ty+4),t,font=f,fill='#1d1a17'); d.text((tx,ty),t,font=f,fill=col,stroke_width=2,stroke_fill='#1d1a17')
# faint big ladder and snake across the board
L=Image.new('RGBA',(BW,BH)); ld=ImageDraw.Draw(L)
for k in (0,70): ld.line([(140+k,1250),(560+k,260)],fill=(122,75,30,200),width=16)
for i in range(1,12):
    t=i/12; x=140+420*t; y=1250-990*t; ld.line([(x,y),(x+70,y)],fill=(122,75,30,200),width=12)
pts=[(900+90*math.sin(i/9),180+i*10) for i in range(100)]
ld.line(pts,fill=(47,138,74,210),width=34,joint='curve'); ld.ellipse([pts[0][0]-30,150,pts[0][0]+30,205],fill=(47,138,74,220))
img=img.convert('RGBA'); img.alpha_composite(L); img=img.convert('RGB')
img=img.filter(ImageFilter.GaussianBlur(5))
img=ImageEnhance.Color(img).enhance(0.75)
img=Image.blend(img,Image.new('RGB',(BW,BH),'#f3e6cc'),0.35)
# vignette + grain
v=Image.new('L',(BW,BH),0); ImageDraw.Draw(v).ellipse([-250,-250,BW+250,BH+250],fill=255); v=v.filter(ImageFilter.GaussianBlur(160))
img=Image.composite(img,Image.new('RGB',(BW,BH),'#5a4630'),v)
g=Image.effect_noise((BW,BH),30).convert('RGB'); img=Image.blend(img,g,0.05)
img.save(OUT+'background_board_blurred.png')
# preview composite
t=Image.open(OUT+'title_color_transparent.png'); s=1020/t.width; t=t.resize((1020,int(t.height*s)),Image.LANCZOS)
a=t.split()[3].filter(ImageFilter.MaxFilter(31)).filter(ImageFilter.GaussianBlur(22))
glow=Image.new('RGBA',t.size,(243,230,204,0)); glow.putalpha(a.point(lambda p:min(255,int(p*1.1))))
pv=img.convert('RGBA'); y=(BH-t.height)//2-60
pv.alpha_composite(glow,(30,y)); pv.alpha_composite(t,(30,y)); pv.convert('RGB').save(OUT+'poster_preview.png')
