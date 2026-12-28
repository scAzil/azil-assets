#!/usr/bin/env python3
"""Regenerate AZiL's original 2026-12-28 geometric backgrounds and icons.

Only mathematical gradients, geometric primitives and pseudorandom coordinates
are used; no photographs, stock art, upstream icon files or typefaces are read.
Requires Python 3, Pillow and NumPy. Run from any directory:
    python generate_azil_graphics.py OUTPUT_DIRECTORY
"""
from pathlib import Path
import math
import random
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

BACKGROUND_FILES = {
    "azil-ana-sayfa-hero": (1920, 850, 0.78, 0.46, 171),
    "azil-ana-sayfa-mobil": (900, 1100, 0.66, 0.31, 212),
    "azil-projeler-banner": (1600, 720, 0.80, 0.51, 311),
}

def background(w, h, cx, cy, seed):
    # Dark left (desktop) or lower half (mobile) for readable headline.
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    xx /= w; yy /= h
    field = np.exp(-(((xx-cx)*1.9)**2 + ((yy-cy)*1.8)**2) * 3.8)
    field2 = np.exp(-(((xx-0.88)*1.1)**2 + ((yy-0.18)*1.6)**2) * 5.0)
    vignette = np.clip(1.0 - 0.45*((xx-.5)**2 + (yy-.5)**2),0.65,1)
    rgb = np.stack((6+5*field+2*field2, 17+30*field+11*field2, 22+30*field+12*field2),axis=-1)
    rgb *= vignette[:,:,None]
    rgb += np.random.default_rng(seed).normal(0,.32,(h,w,1))
    base = Image.fromarray(np.uint8(np.clip(rgb,0,255)),"RGB").convert("RGBA")

    # New axonometric-grid motif and offset orbital traces, not stock artwork.
    layer = Image.new("RGBA",(w,h))
    draw = ImageDraw.Draw(layer)
    scale = min(w,h)
    x0, y0 = cx*w, cy*h
    step = max(38, int(scale*.095))
    for x in range(0,w+step,step):
        a=int(11 + 20*(x/w))
        draw.line(((x,0),(x,h)),fill=(72,151,147,a),width=1)
    for y in range(0,h+step,step):
        draw.line(((0,y),(w,y)),fill=(60,149,145,16),width=1)
    # Diagonal traces with distinct geometric corners.
    for k in range(9):
        dx=scale*(.12+k*.073)
        y=y0+scale*(.34-(k%3)*.19)
        pts=[(x0-dx*1.5,y+dx*.19),(x0-dx*.63,y+dx*.19),
             (x0-dx*.28,y-dx*.25),(x0+dx*.51,y-dx*.25)]
        draw.line(pts,fill=(48,132,124,43+(k%3)*8),width=max(1,int(scale/640)))
        for px,py in (pts[0],pts[-1]):
            r=max(2,scale*.004)
            draw.ellipse((px-r,py-r,px+r,py+r),fill=(92,198,169,92))
    # Curves and arcs are deliberately newly generated; no tracing an asset.
    for j,r in enumerate(np.linspace(scale*.14,scale*.55,7)):
        rx=float(r*1.12); ry=float(r*.83)
        box=(x0-rx,y0-ry,x0+rx,y0+ry)
        a=30+(j*17)%105
        draw.arc(box,start=a,end=a+145,fill=(79,214,195,100-j*9),width=max(1,int(scale/450)))
        draw.arc(box,start=a+200,end=a+247,fill=(189,225,121,64-j*4),width=max(1,int(scale/700)))
    rng=random.Random(seed)
    glows=Image.new("RGBA",(w,h))
    g=ImageDraw.Draw(glows)
    for n in range(32):
        angle=rng.uniform(0,math.tau); radius=rng.uniform(.08,.58)*scale
        px=x0+radius*math.cos(angle)*1.14; py=y0+radius*math.sin(angle)*.83
        rr=rng.uniform(1.6,4.8)*scale/850
        alpha=rng.randint(45,110)
        draw.ellipse((px-rr,py-rr,px+rr,py+rr),fill=(109,225,203,alpha))
        rad=rr*4.2
        g.ellipse((px-rad,py-rad,px+rad,py+rad),fill=(84,209,186,70))
    base=Image.alpha_composite(base,glows.filter(ImageFilter.GaussianBlur(max(2,scale*.014))))
    base=Image.alpha_composite(base,layer)
    return base.convert("RGB")

P = 4
WHITE=(221,247,238,255)
PANEL=(13,38,42,255)
ACCENTS={
    "ana-sayfa":(112,229,189,255),"azil-studyo":(139,193,253,255),
    "bitcoin":(252,192,101,255),"grafik":(104,224,180,255),
    "guvenlik":(133,212,246,255),"oyunlar":(171,204,255,255),
    "performans":(209,237,127,255),"projeler":(110,214,199,255),
    "uygulamalar":(129,222,200,255),"web":(123,207,250,255),
    "yapay-zeka":(181,175,252,255),"yazilim":(117,236,197,255),
}

def icon(name):
    im=Image.new("RGBA",(128*P,128*P))
    d=ImageDraw.Draw(im)
    ac=ACCENTS[name]
    scale=lambda n:round(n*P)
    def line(points,color=WHITE,width=5):
        d.line([(scale(x),scale(y)) for x,y in points],fill=color,width=scale(width),joint="curve")
    def box(coords,r=0,color=WHITE,width=4,fill=None):
        d.rounded_rectangle(tuple(scale(v) for v in coords),radius=scale(r),outline=color,width=scale(width),fill=fill)
    def circle(cx,cy,r,color=WHITE,width=4,fill=None):
        d.ellipse(tuple(scale(v) for v in (cx-r,cy-r,cx+r,cy+r)),outline=color,width=scale(width),fill=fill)
    def polygon(pts,color=WHITE,width=4):
        line(pts+[pts[0]],color,width)
    def arc(coords,a,b,color=WHITE,width=4):
        d.arc(tuple(scale(v) for v in coords),a,b,fill=color,width=scale(width))
    box((9,9,119,119),22,(49,104,103,255),3,PANEL)
    line([(26,106),(102,106)],(25,65,70,255),2)
    if name=="ana-sayfa":
        line([(31,58),(64,32),(97,58)],ac,6)
        line([(39,60),(39,92),(89,92),(89,60)],WHITE,5)
        box((57,72,71,92),2,ac,3)
    elif name=="azil-studyo":
        box((54,30,74,72),10,ac,5)
        arc((43,48,85,86),0,180,WHITE,5)
        line([(43,54),(43,66)],WHITE,5); line([(85,54),(85,66)],WHITE,5)
        line([(64,86),(64,96),(51,96),(77,96)],WHITE,4)
    elif name=="bitcoin":
        # Abstract currency/coin glyph; not the Bitcoin logo.
        circle(71,58,28,ac,5)
        arc((52,42,88,78),25,310,WHITE,3)
        line([(30,68),(30,83),(40,91),(61,91)],WHITE,5)
        line([(34,62),(44,62)],ac,4)
        line([(71,43),(77,58),(71,74),(65,58),(71,43)],WHITE,4)
    elif name=="grafik":
        line([(36,34),(36,94),(96,94)],WHITE,4)
        line([(44,80),(58,63),(72,71),(92,43)],ac,6)
        for x,y in [(44,80),(58,63),(72,71),(92,43)]:circle(x,y,3,ac,1,ac)
    elif name=="guvenlik":
        polygon([(64,29),(93,42),(93,70),(84,85),(64,99),(44,85),(35,70),(35,42)],ac,5)
        line([(48,66),(59,78),(81,52)],WHITE,6)
    elif name=="oyunlar":
        box((30,46,98,82),14,ac,5)
        line([(43,64),(58,64)],WHITE,4);line([(50,56),(50,72)],WHITE,4)
        circle(77,58,4,WHITE,1,WHITE);circle(87,68,4,WHITE,1,WHITE)
    elif name=="performans":
        arc((31,38,97,104),180,360,ac,6)
        line([(37,71),(37,80)],WHITE,4);line([(91,71),(91,80)],WHITE,4)
        line([(64,71),(83,51)],WHITE,5);circle(64,71,5,ac,2,ac)
        line([(45,89),(83,89)],WHITE,4)
    elif name=="projeler":
        polygon([(32,48),(54,48),(62,40),(95,40),(95,92),(32,92)],ac,5)
        line([(43,63),(83,63),(77,80),(43,80)],WHITE,4)
    elif name=="uygulamalar":
        for ix in range(2):
            for iy in range(2):
                x=34+ix*34;y=34+iy*34
                box((x,y,x+24,y+24),5,ac if (ix+iy)%2==0 else WHITE,4)
    elif name=="web":
        circle(64,64,32,ac,5)
        line([(34,64),(94,64)],WHITE,3)
        arc((48,32,80,96),0,360,WHITE,3)
        line([(42,47),(86,47)],WHITE,3);line([(42,81),(86,81)],WHITE,3)
    elif name=="yapay-zeka":
        pos=[(64,31),(36,48),(38,81),(64,96),(92,81),(92,48),(64,64)]
        for i in range(6):line([pos[i],pos[6]],WHITE,3)
        polygon(pos[:6],(52,107,112,255),3)
        for x,y in pos[:6]:circle(x,y,5,ac,2,PANEL)
        circle(64,64,9,ac,4,PANEL)
    elif name=="yazilim":
        line([(51,42),(34,64),(51,86)],ac,5)
        line([(77,42),(94,64),(77,86)],ac,5)
        line([(70,36),(58,92)],WHITE,5)
    else:
        raise ValueError(name)
    return im.resize((128,128),Image.Resampling.LANCZOS)

def main():
    out=Path(sys.argv[1]) if len(sys.argv)>1 else Path("generated")
    bg=out/"assets"/"backgrounds"; icons=out/"assets"/"icons"
    bg.mkdir(parents=True,exist_ok=True);icons.mkdir(parents=True,exist_ok=True)
    for name,params in BACKGROUND_FILES.items():
        im=background(*params)
        p=bg/(name+".jpg")
        im.save(p,quality=88,optimize=True,progressive=True)
        im.save(bg/(name+".webp"),format="WEBP",quality=87,method=6)
        (icons/p.name).write_bytes(p.read_bytes())  # Preserve existing duplicate URLs.
    for name in ACCENTS:
        icon(name).save(icons/("azil-ikon-"+name+".png"),optimize=True)

if __name__=="__main__":
    main()
