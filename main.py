#!/usr/bin/env python3
"""Caught Red-Pawed: The Guilty Dog Christmas Picture Contest

A guilty dog in a Santa hat beside a toppled tree and one chewed ornament.
Original flat illustration drawn with Pillow shapes.
"""

import math, os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def cat(d, cx, cy, s, fur=(245,166,80), belly=(255,240,220), hat=None):
    # tail
    d.arc([cx+0.55*s, cy-0.1*s, cx+1.35*s, cy+0.75*s], 300, 140, fill=fur, width=int(0.16*s))
    # body
    d.ellipse([cx-0.62*s, cy-0.05*s, cx+0.62*s, cy+1.05*s], fill=fur)
    d.ellipse([cx-0.34*s, cy+0.28*s, cx+0.34*s, cy+1.0*s], fill=belly)
    # head + ears
    d.polygon([(cx-0.52*s,cy-0.55*s),(cx-0.42*s,cy-1.05*s),(cx-0.08*s,cy-0.72*s)], fill=fur)
    d.polygon([(cx+0.52*s,cy-0.55*s),(cx+0.42*s,cy-1.05*s),(cx+0.08*s,cy-0.72*s)], fill=fur)
    d.ellipse([cx-0.58*s, cy-0.85*s, cx+0.58*s, cy+0.25*s], fill=fur)
    # stripes
    for i in (-1,0,1):
        d.line([cx+i*0.18*s, cy-0.82*s, cx+i*0.18*s, cy-0.62*s], fill=(190,110,40), width=int(0.05*s))
    # eyes (smug half-closed), nose, mouth, whiskers
    for sx in (-1,1):
        d.arc([cx+sx*0.34*s-0.13*s, cy-0.42*s, cx+sx*0.34*s+0.13*s, cy-0.16*s], 15, 165, fill=(40,30,25), width=int(0.045*s))
        for k in (-1,0,1):
            d.line([cx+sx*0.30*s, cy-0.02*s+k*0.05*s, cx+sx*0.78*s, cy-0.10*s+k*0.11*s], fill=(90,70,60), width=3)
    d.polygon([(cx-0.07*s,cy-0.12*s),(cx+0.07*s,cy-0.12*s),(cx,cy-0.02*s)], fill=(220,110,120))
    d.arc([cx-0.16*s, cy-0.10*s, cx, cy+0.06*s], 0, 110, fill=(40,30,25), width=4)
    d.arc([cx, cy-0.10*s, cx+0.16*s, cy+0.06*s], 70, 180, fill=(40,30,25), width=4)
    # paws
    d.ellipse([cx-0.55*s, cy+0.88*s, cx-0.12*s, cy+1.08*s], fill=fur)
    d.ellipse([cx+0.12*s, cy+0.88*s, cx+0.55*s, cy+1.08*s], fill=fur)
    if hat == "santa":
        d.polygon([(cx-0.5*s,cy-0.72*s),(cx+0.45*s,cy-0.72*s),(cx+0.75*s,cy-1.35*s)], fill=(200,40,45))
        d.rounded_rectangle([cx-0.55*s,cy-0.82*s,cx+0.55*s,cy-0.60*s], radius=int(0.1*s), fill=(255,255,255))
        d.ellipse([cx+0.62*s,cy-1.48*s,cx+0.92*s,cy-1.18*s], fill=(255,255,255))
    if hat == "baker":
        d.ellipse([cx-0.5*s,cy-1.35*s,cx+0.5*s,cy-0.72*s], fill=(255,255,255))
        d.rounded_rectangle([cx-0.52*s,cy-0.92*s,cx+0.52*s,cy-0.62*s], radius=int(0.08*s), fill=(240,240,240))

def save(img):
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    img.save(os.path.join(out, "entry.png"))

def main():
    img = Image.new("RGB", (W,H), (240,246,238)); d = ImageDraw.Draw(img)
    d.rectangle([0,780,W,H], fill=(198,170,140))
    # toppled tree
    d.polygon([(90,780),(430,780),(180,430)], fill=(52,130,74))
    d.polygon([(150,640),(470,640),(230,350)], fill=(64,150,86))
    d.rectangle([210,760,300,820], fill=(120,80,50))
    for x,y,c in [(200,700,(220,60,60)),(300,640,(245,200,60)),(240,540,(90,140,220)),(360,720,(220,60,60)),(150,780,(245,200,60))]:
        d.ellipse([x-24,y-24,x+24,y+24], fill=c)
    # scattered ornaments + chewed one in mouth area
    for x,y,c in [(520,900,(220,60,60)),(620,940,(90,140,220)),(470,960,(245,200,60))]:
        d.ellipse([x-26,y-26,x+26,y+26], fill=c)
    # dog
    cx, cy, s = 730, 460, 290
    d.ellipse([cx-0.62*s,cy,cx+0.62*s,cy+1.15*s], fill=(196,150,100))
    d.ellipse([cx-0.34*s,cy+0.3*s,cx+0.34*s,cy+1.1*s], fill=(245,232,210))
    for sx in (-1,1):
        d.ellipse([cx+sx*0.62*s-0.2*s,cy-0.75*s,cx+sx*0.62*s+0.2*s,cy-0.05*s], fill=(150,105,65))
    d.ellipse([cx-0.58*s,cy-0.85*s,cx+0.58*s,cy+0.3*s], fill=(210,165,112))
    d.ellipse([cx-0.36*s,cy-0.2*s,cx+0.36*s,cy+0.28*s], fill=(245,232,210))
    for sx in (-1,1):
        d.ellipse([cx+sx*0.3*s-0.07*s,cy-0.5*s,cx+sx*0.3*s+0.07*s,cy-0.36*s], fill=(35,28,24))
        d.arc([cx+sx*0.3*s-0.18*s,cy-0.66*s,cx+sx*0.3*s+0.18*s,cy-0.46*s], 200, 330, fill=(110,75,45), width=8)
    d.ellipse([cx-0.1*s,cy-0.14*s,cx+0.1*s,cy-0.02*s], fill=(35,28,24))
    d.arc([cx-0.15*s,cy-0.02*s,cx+0.15*s,cy+0.16*s], 200, 340, fill=(35,28,24), width=5)
    d.ellipse([cx+0.28*s,cy+0.18*s,cx+0.52*s,cy+0.42*s], fill=(220,60,60))
    # santa hat askew
    d.polygon([(cx-0.5*s,cy-0.78*s),(cx+0.4*s,cy-0.85*s),(cx+0.85*s,cy-1.3*s)], fill=(200,40,45))
    d.rounded_rectangle([cx-0.55*s,cy-0.92*s,cx+0.5*s,cy-0.68*s], radius=24, fill=(255,255,255))
    d.ellipse([cx+0.74*s,cy-1.44*s,cx+1.0*s,cy-1.18*s], fill=(255,255,255))
    d.text((60,70), "the tree fell. by itself.", font=font(52), fill=(70,60,50))
    save(img)

if __name__ == "__main__":
    main()

# Revision 2026-12-24: re-ran locally, output verified.
