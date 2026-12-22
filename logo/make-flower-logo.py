"""Draws the Keteppy & Co. flower logo set as SVG (letters are outlines, no font needed to view).
Usage: python3 make-flower-logo.py Shrikhand-Regular.ttf OUTDIR   (needs fonttools, uharfbuzz)"""
import sys,os,math
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
FONT,OUT=sys.argv[1:3]; os.makedirs(OUT,exist_ok=True)
Y,R="#FFC83D","#D42A1E"
tt=TTFont(FONT); gs=tt.getGlyphSet(); UPM=tt['head'].unitsPerEm
hf=hb.Font(hb.Face(hb.Blob.from_file_path(FONT)))
def shape(s,size):
    b=hb.Buffer(); b.add_str(s); b.guess_segment_properties(); hb.shape(hf,b)
    k=size/UPM; x=0; res=[]
    for i,p in zip(b.glyph_infos,b.glyph_positions):
        res.append((tt.getGlyphName(i.codepoint),x+p.x_offset*k)); x+=p.x_advance*k
    return res,k
def text(s,size,left=None,cx=None,base=0,cy=None,top=None):
    """Place text by its real ink edges. Returns path data and ink box (x0,y0,x1,y1)."""
    g,k=shape(s,size); bp=BoundsPen(gs)
    for n,x in g: gs[n].draw(TransformPen(bp,(k,0,0,-k,x,0)))
    x0,y0,x1,y1=bp.bounds
    dx=left-x0 if left is not None else cx-(x0+x1)/2
    dy=cy-(y0+y1)/2 if cy is not None else top-y0 if top is not None else base
    sp=SVGPathPen(gs,ntos=lambda v:f"{v:.2f}".rstrip('0').rstrip('.'))
    for n,x in g: gs[n].draw(TransformPen(sp,(k,0,0,-k,x+dx,dy)))
    return sp.getCommands(),(x0+dx,y0+dy,x1+dx,y1+dy)
def flower(cx,cy,r,c):
    """r = distance from the middle to a petal tip"""
    u=r/90; o=[]
    for a in range(0,360,60):
        t=math.radians(a); o.append(f'<circle cx="{cx+52*u*math.sin(t):.2f}" cy="{cy-52*u*math.cos(t):.2f}" r="{38*u:.2f}"/>')
    return f'<g fill="{c}">{"".join(o)}<circle cx="{cx}" cy="{cy}" r="{50*u:.2f}"/></g>'
def badge(cx,cy,r,c,k):
    d,_=text("k",r*1.12,cx=cx,cy=cy)
    return flower(cx,cy,r,c)+f'<path fill="{k}" d="{d}"/>'
def save(name,w,h,body,bg=None):
    b=f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    open(f'{OUT}/{name}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Keteppy &amp; Co."><title>Keteppy &amp; Co.</title>{b}{body}</svg>\n')
def stacked(c,k,ox=0,oy=0):
    # flower, keteppy, then "& co." centred below
    d1,b1=text("keteppy",265,cx=600+ox,base=672+oy)
    d2,b2=text("& co.",140,cx=600+ox,top=b1[3]+34)
    return badge(600+ox,230+oy,190,c,k)+f'<path fill="{c}" d="{d1}"/><path fill="{c}" d="{d2}"/>',b1,b2
def wide(c,k,pad=40):
    d,b=text("keteppy & co.",230,left=400,base=275)
    w=round(b[2]+pad); return w,400,badge(200,200,165,c,k)+f'<path fill="{c}" d="{d}"/>'
if __name__=="__main__":
    body,b1,b2=stacked(R,Y); H=round(b2[3]+40); print("stacked",b1,b2,H)
    white=stacked(R,"#FFFFFF")[0]
    save("logo-red-transparent",1200,H,white)
    S=1500; ox,oy=150,(S-H)/2
    save("logo-on-yellow",S,S,stacked(R,Y,ox,oy)[0],Y)
    save("logo-on-red",S,S,stacked(Y,R,ox,oy)[0],R)
    w,h,b=wide(R,"#FFFFFF"); save("website-header-red",w,h,b)
    w,h,b=wide(Y,R); save("website-header-yellow",w,h,b)
    save("profile-picture",1080,1080,badge(540,540,365,R,Y),Y)
    save("browser-icon",512,512,badge(256,256,250,R,Y))
