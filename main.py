from PIL import Image, ImageDraw, ImageFont
import os, math
W=1024
im=Image.new("RGB",(W,W),(24,42,64)); d=ImageDraw.Draw(im,"RGBA")
def F(s,bold=True):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
              "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]:
        try: return ImageFont.truetype(p,s)
        except: pass
    return ImageFont.load_default(size=s)
def rr(box,r,fill,outline=None,width=1): d.rounded_rectangle(box,r,fill=fill,outline=outline,width=width)
def ell(box,fill,outline=None,width=1): d.ellipse(box,fill=fill,outline=outline,width=width)
def txt(x,y,s,size,color=(255,255,255),anchor="la",bold=True): d.text((x,y),s,font=F(size,bold),fill=color,anchor=anchor)
INK=(35,25,20); ORANGE=(245,145,45); LIGHT=(255,205,140); CREAM=(255,240,215)
# wall glow + desk
for i in range(28): ell([80-i*8,40-i*6,700+i*8,620+i*6],(70,150,190,10))
d.rectangle([0,800,W,W],fill=(92,58,38))
# monitor left/top
rr([28,28,660,548],28,(18,22,34),INK,8)
rr([52,52,636,492],16,(205,245,255))
rr([52,52,636,112],16,(45,110,180)); d.rectangle([52,92,636,112],fill=(45,110,180))
txt(74,64,"✉  TO: BOSS",34,(255,255,255))
txt(612,64,"SENT ✓",34,(255,235,120),anchor="ra")
lines=["asdfjkl; qwer","uiop[]\\ zxcv",";;;; pawpaw","lkjhgf 12345","meow !!!"]
for i,s in enumerate(lines): txt(78,132+i*58,s,42,(20,70,110))
rr([78,428,300,478],12,(255,210,60),INK,5)
txt(189,440,"“great mtg. asdf”",24,INK,anchor="ma")
d.polygon([(300,548),(390,548),(430,640),(260,640)],fill=(18,22,34))
# keyboard foreground (perspective-ish)
d.polygon([(0,820),(W,760),(W,W),(0,W)],fill=(38,40,58),outline=INK)
keys=[list("QWERTYUIOP"),list("ASDFGHJKL"),list("ZXCVBNM")]
for r,row in enumerate(keys):
    y=842+r*58; off=28+r*34
    for c,k in enumerate(row):
        x=off+c*96; rr([x,y- (x//28),x+82,y+42-(x//28)],10,(235,238,245),INK,4)
        txt(x+41,y+4-(x//28),k,30,INK,anchor="ma")
# ENTER key big red right
rr([745,892,1010,982],14,(225,55,55),INK,7); txt(818,920,"ENTER",32,(255,255,255),anchor="ma")
rr([300,968,700,1012],12,(235,238,245),INK,4)
# cat body sitting on keyboard
ell([430,560,900,930],ORANGE,INK,9)  # body
ell([540,650,790,920],CREAM)  # belly
# tail curling left over keys
d.arc([250,700,620,980],200,340,fill=ORANGE,width=64)
d.arc([250,700,620,980],200,340,fill=INK,width=4)
for (x,y) in [(300,800),(360,770),(430,752)]:
    d.line([x,y,x+14,y+52],fill=(180,90,25),width=15)
# head huge
# ears
d.polygon([(500,300),(540,110),(680,235)],fill=ORANGE,outline=INK)
d.polygon([(800,235),(925,105),(940,315)],fill=ORANGE,outline=INK)
d.polygon([(535,270),(555,165),(635,232)],fill=(255,165,175))
d.polygon([(835,225),(900,155),(905,275)],fill=(255,165,175))
ell([455,205,975,700],ORANGE,INK,10)
# stripes forehead
for x in [620,690,760]: d.line([x,225,x-12,300],fill=(180,90,25),width=20)
# muzzle
ell([600,480,845,665],CREAM)
# eyes wide innocent, looking sideways to viewer-left
for cx in [610,820]:
    ell([cx-72,335,cx+72,505],(255,255,255),INK,7)
    ell([cx-58,375,cx+18,475],(45,140,80),INK,5)
    ell([cx-42,390,cx-2,460],(10,10,10))
    ell([cx-34,398,cx-14,420],(255,255,255))
# raised brows
d.arc([535,300,690,380],200,330,fill=INK,width=10)
d.arc([750,300,905,380],210,340,fill=INK,width=10)
# nose + tiny denying mouth (flat, side)
d.polygon([(695,520),(745,520),(720,552)],fill=(235,90,120),outline=INK)
d.arc([660,535,725,600],20,110,fill=INK,width=8)
d.arc([720,535,790,600],70,160,fill=INK,width=8)
# whiskers
for dy in [-18,8,34]:
    d.line([600,545+dy,455,530+dy*2],fill=(255,255,255),width=7)
    d.line([845,545+dy,985,530+dy*2],fill=(255,255,255),width=7)
# halo of innocence (tilted)
d.ellipse([590,120,850,190],outline=(255,220,70),width=16)
# raised denying paw (left, waving "not me")
d.line([520,650,390,500],fill=ORANGE,width=92)
ell([315,400,475,545],LIGHT,INK,8)
for i,dx in enumerate([-52,-18,18,52]):
    ell([395+dx-24,355-abs(dx)//3,395+dx+24,430-abs(dx)//3],LIGHT,INK,6)
for dx in [-36,0,36]: ell([395+dx-13,445,395+dx+13,475],(255,150,165))
ell([372,482,418,522],(255,150,165))
# motion arcs by raised paw
for r in [95,135]:
    d.arc([395-r,470-r,395+r,470+r],150,215,fill=(255,255,255),width=9)
# planted paw pressing ENTER
d.line([820,760,900,925],fill=ORANGE,width=96)
ell([855,880,985,982],LIGHT,INK,8)
for dx in [-36,0,36]: d.line([920+dx,898,920+dx,942],fill=INK,width=6)
# left foot planted on A/S keys
ell([430,880,580,968],LIGHT,INK,8)
for dx in [-36,0,36]: d.line([505+dx,900,505+dx,940],fill=INK,width=6)
# sweat drop of guilt
d.polygon([(955,300),(985,365),(925,365)],fill=(110,205,255),outline=INK)
ell([928,340,982,395],(110,205,255),INK,5)
# speech bubble top-right small
rr([690,18,1006,112],34,(255,255,255),INK,6)
d.polygon([(760,108),(800,108),(735,165)],fill=(255,255,255),outline=INK)
txt(848,34,"ME? NEVER.",42,INK,anchor="ma")
os.makedirs("/output",exist_ok=True)
im.save("/output/entry.png",optimize=True)
print("wrote /output/entry.png",im.size)
