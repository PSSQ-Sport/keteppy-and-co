"""Aqua, black and pink Keteppy & Co. logo. Usage: python3 make-aqua-pink.py Shrikhand-Regular.ttf OUTDIR (needs make-flower-logo.py beside it)"""
import runpy,os
m=runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)),"make-flower-logo.py"))
text,flower,save=m["text"],m["flower"],m["save"]
A,K,P="#5CE1E0","#111111","#FF3D94"
def pop(shape,dx,dy,n=24):
    """solid slanted shadow, drawn as closely stepped copies"""
    return ''.join(f'<g transform="translate({dx*i/n:.2f} {dy*i/n:.2f})">{shape}</g>' for i in range(n,0,-1))
cx=750
k,_=text("k",275,cx=cx,cy=455)
w,b=text("keteppy",285,cx=cx-7,base=985)
c,_=text("& co.",165,cx=cx,top=b[3]+48)
p=lambda d,f:f'<path fill="{f}" d="{d}"/>'
body=(pop(flower(cx,455,245,K),16,16)+flower(cx,455,245,P)+p(k,K)
 +pop(p(w,P),14,14)+p(w,K)+p(c,K))
save("logo-aqua-black-pink",1500,1500,f'<g transform="translate(-7 41)">{body}</g>',A)
