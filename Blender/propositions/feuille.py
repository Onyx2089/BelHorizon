import sys
from PIL import Image, ImageDraw, ImageFont
d,q,titre=sys.argv[1:4]; w=Image.new("RGB",(1800,1340),"#11244f"); t=ImageDraw.Draw(w); f=ImageFont.truetype("arial.ttf",30)
for i,(n,m) in enumerate((("a0",titre+" : choix A"),("b0",titre+" : choix B"),("a1",""),("b1",""))):
    w.paste(Image.open(f"{d}/{q}-{n}.png").convert("RGB"),(i%2*900,60 if i<2 else 700)); t.text((i%2*900+20,12),m,font=f,fill="#eef3ff")
w.save(f"{d}/planche-{q}.png")
