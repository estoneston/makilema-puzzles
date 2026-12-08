import random, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1080,1350
import sys, json, os
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),"fonts")+"/"
cfg=json.load(open(sys.argv[1]))
anton=lambda s: ImageFont.truetype(F+"Anton-Regular.ttf",s)
def oswald(s,w=700):
    f=ImageFont.truetype(F+"Oswald-VF.ttf",s)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
YEL=(255,214,0); BLK=(12,12,12)

# --- background: night stadium, monochrome
bg=Image.new("RGB",(W,H),(0,0,0)); d=ImageDraw.Draw(bg)
for y in range(H):
    t=y/H; c=int(235-120*t) if y<520 else int(120-60*(t-0.38))
    d.line([(0,y),(W,y)],fill=(c,c,c))
# stands: rows of dots (crowd)
random.seed(4)
for y in range(470,760,6):
    for x in range(0,W,6):
        v=random.randint(60,150); d.point((x+random.randint(0,3),y),fill=(v,v,v))
# pitch
pitch=Image.new("RGB",(W,H-760),(70,70,70)); pd=ImageDraw.Draw(pitch)
for i in range(0,W,90): pd.rectangle([i,0,i+45,H],fill=(80,80,80))
bg.paste(pitch,(0,760))
d=ImageDraw.Draw(bg)
d.line([(0,900),(W,900)],fill=(150,150,150),width=4)
d.ellipse([W/2-260,830,W/2+260,970],outline=(150,150,150),width=4)
# floodlight glows
glow=Image.new("L",(W,H),0); gd=ImageDraw.Draw(glow)
for cx in (120,960):
    gd.ellipse([cx-160,300,cx+160,620],fill=255)
glow=glow.filter(ImageFilter.GaussianBlur(120))
bg=Image.composite(Image.new("RGB",(W,H),(255,255,255)),bg,glow.point(lambda p:int(p*0.55)))
# light wash so cards pop
wash=Image.new("RGB",(W,H),(245,245,245))
bg=Image.blend(bg,wash,0.45).filter(ImageFilter.GaussianBlur(2))
d=ImageDraw.Draw(bg)

# --- title
def ctext(y,txt,font,fill,anchor="mt"):
    d.text((W/2,y),txt,font=font,fill=fill,anchor=anchor)
ctext(52,"MIMI NI NANI?",anton(132),BLK)
d.line([(W/2-170,215),(W/2+170,215)],fill=(150,150,150),width=2)
ctext(238,"NIMECHEZA PAMOJA NA:",oswald(50,400),(30,30,30))

# brand tag


players=[(p["name"].upper(),tuple(p["bg"]),tuple(p["shirt"])) for p in cfg["players"]]
R=150
cols=[W*0.27,W*0.73]; rows=[498,948]
def avatar(c1,c2):
    s=R*2*4; im=Image.new("RGB",(s,s),c1); a=ImageDraw.Draw(im)
    # subtle radial gradient
    for i in range(60):
        r=s*(1-i/60); k=i/60*0.25
        col=tuple(int(v*(1-k)+255*k) for v in c1)
        a.ellipse([s/2-r/2*1.2,s*0.1-r/2+s*0.2,s/2+r/2*1.2,s*0.1+r/2+s*0.2],fill=col)
    sil=(25,25,25)
    a.ellipse([s*0.33,s*0.17,s*0.67,s*0.58],fill=sil)               # head
    a.rectangle([s*0.44,s*0.52,s*0.56,s*0.66],fill=sil)             # neck
    a.ellipse([s*0.10,s*0.62,s*0.90,s*1.35],fill=c2)                # shirt
    a.ellipse([s*0.10,s*0.62,s*0.90,s*1.35],outline=sil,width=10)
    a.pieslice([s*0.40,s*0.56,s*0.60,s*0.76],0,180,fill=sil)        # collar V
    # question mark on head
    a.text((s/2,s*0.385),"?",font=anton(int(s*0.26)),fill=(255,255,255),anchor="mm")
    m=Image.new("L",(s,s),0); ImageDraw.Draw(m).ellipse([0,0,s,s],fill=255)
    im=im.resize((R*2,R*2),Image.LANCZOS); m=m.resize((R*2,R*2),Image.LANCZOS)
    return im,m
nf=anton(46)
for i,(name,c1,c2) in enumerate(players):
    cx=cols[i%2]; cy=rows[i//2]
    # shadow
    sh=Image.new("L",(W,H),0); ImageDraw.Draw(sh).ellipse([cx-R-4,cy-R+8,cx+R+4,cy+R+16],fill=160)
    bg.paste((0,0,0),(0,0),sh.filter(ImageFilter.GaussianBlur(10)))
    d=ImageDraw.Draw(bg)
    d.ellipse([cx-R-7,cy-R-7,cx+R+7,cy+R+7],fill=BLK)
    im,m=avatar(c1,c2); bg.paste(im,(int(cx-R),int(cy-R)),m)
    # name plate
    tw=d.textlength(name,font=nf); pw=max(tw+50,450)
    y0=cy+R+4
    d.rectangle([cx-pw/2,y0,cx+pw/2,y0+72],fill=BLK)
    d.rectangle([cx-pw/2,y0,cx-pw/2+8,y0+72],fill=YEL)
    d.text((cx,y0+36),name,font=nf,fill=YEL,anchor="mm")

# footer
d.rectangle([0,H-96,W,H],fill=BLK)
d.rectangle([0,H-96,W,H-90],fill=YEL)
d.text((W/2,H-58),"ANDIKA JIBU LAKO KWENYE KOMENTI",font=oswald(34,600),fill=YEL,anchor="mm")
d.text((W/2,H-22),"@makilema_00",font=oswald(24,400),fill=(220,220,220),anchor="mm")
bg.save(sys.argv[2],optimize=True)
