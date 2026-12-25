# corte esquemático del túnel de 1945 (dibujo propio)
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import random
random.seed(4); W,H=3200,1800; S=Image.new('RGB',(W,H),(228,214,184)); d=ImageDraw.Draw(S)
F=lambda s:ImageFont.truetype('/home/claude/v/fonts/Playfair.ttf',s); ink=(52,42,32)
G=760
d.rectangle((0,G,W,H),fill=(150,124,90))
for _ in range(9000):
    x,y=random.randint(0,W),random.randint(G+8,H); r=random.randint(2,9); c=random.choice([(132,106,74),(166,140,104),(120,96,68)]); d.ellipse((x,y,x+r*2,y+r),fill=c)
# cellblock
d.rectangle((180,330,980,G),fill=(196,182,152),outline=ink,width=9); d.pieslice((180,170,980,490),180,360,fill=(196,182,152),outline=ink,width=9); d.rectangle((190,332,970,350),fill=(196,182,152))
for y in range(360,G,58):
    d.line((184,y,976,y),fill=(150,134,106),width=3)
    for x in range(200+(y//58%2)*70,976,140): d.line((x,y,x,min(G,y+58)),fill=(150,134,106),width=3)
d.rectangle((620,470,900,G),fill=(74,60,46),outline=ink,width=8); d.rectangle((660,690,820,706),fill=(190,176,146)); d.rectangle((664,706,672,G),fill=(190,176,146)); d.rectangle((808,706,816,G),fill=(190,176,146))
# wall
d.rectangle((2130,150,2300,G+280),fill=(170,152,122),outline=ink,width=9)
for y in range(170,G+280,62):
    d.line((2134,y,2296,y),fill=(120,104,80),width=3); d.line((2170+(y//62%2)*70,y,2170+(y//62%2)*70,min(G+280,y+62)),fill=(120,104,80),width=3)
for x in range(2120,2320,52): d.rectangle((x,110,x+30,152),fill=(170,152,122),outline=ink,width=5)
# tunnel
P=[(900,G-60),(960,G-40),(960,G+430),(2560,G+430),(2640,G)]
d.line(P,fill=(38,28,20),width=118,joint='curve')
for x in range(1040,2540,96): d.rectangle((x,G+372,x+14,G+490),fill=(176,140,86)); d.rectangle((x-12,G+366,x+26,G+380),fill=(176,140,86))
for x in range(1090,2520,288): d.ellipse((x-10,G+392,x+14,G+416),fill=(255,226,130))
# street
d.line((2300,G,W,G),fill=ink,width=9); d.line((2400,G,2400,300),fill=ink,width=10); d.ellipse((2370,240,2430,304),fill=(255,236,170),outline=ink,width=7)
for i,x in enumerate((2820,3010)): d.rectangle((x,380+i*40,x+170,G),fill=(186,150,118),outline=ink,width=7); [d.rectangle((x+28+c*70,430+i*40+r*100,x+68+c*70,490+i*40+r*100),fill=(92,74,56)) for r in range(3) for c in range(2)]
d.line((180,G,W,G),fill=ink,width=7)
def t(x,y,s,z,a='mm',c=ink): d.text((x,y),s,font=F(z),fill=c,anchor=a)
t(580,110,'CELL 68',84); t(2215,60,'THE WALL',72); t(2860,250,'FAIRMOUNT AVENUE',64)
d.line((960,G+610,2620,G+610),fill=(250,240,214),width=7)
for x in (960,2620): d.line((x,G+580,x,G+640),fill=(250,240,214),width=7)
t(1790,G+740,'97 FEET',190,c=(250,240,214)); t(1790,H-60,'schematic, not to scale',46,c=(236,222,190))
n=Image.effect_noise((W,H),26).convert('RGB'); S=Image.blend(S,n,.07); S.save('/home/claude/v/esp/img/tunnel.jpg',quality=93)
