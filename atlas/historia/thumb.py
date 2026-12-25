import sys,cv2,numpy as np,eng
from PIL import Image,ImageDraw,ImageFont,ImageFilter
F=lambda s:ImageFont.truetype('/home/claude/v/fonts/Anton.ttf',s)
def bg(v,k,fx,fy,z,gain=1.0,color=False):
    f=eng.view(eng.load(f'/home/claude/v/{v}/img/{k}.jpg',not color),fx,fy,z); f=cv2.resize(f,(1280,720),interpolation=cv2.INTER_AREA)
    f=cv2.addWeighted(f,1.35,cv2.GaussianBlur(f,(0,0),2.2),-.35,0); return cv2.convertScaleAbs(f,alpha=1.12*gain,beta=-8)
def shade(f,side,amt=.8):
    x=np.linspace(0,1,1280); m={'l':np.clip(1-x/.62,0,1),'r':np.clip((x-.38)/.62,0,1),'n':x*0}[side]**.8*amt; return (f*(1-m[None,:,None])).astype(np.uint8)
def text(f,lines,x,y,anchor='la',sp=1.0):
    im=Image.fromarray(f[...,::-1]).convert('RGBA'); sh=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(sh); yy=y; L=[]
    for t,s,c in lines: L.append((t,s,c,yy)); yy+=int(s*1.16*sp)
    for t,s,c,q in L: d.text((x,q),t,font=F(s),fill=(0,0,0,255),anchor=anchor,stroke_width=10,stroke_fill=(0,0,0,255))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9))); d=ImageDraw.Draw(im)
    for t,s,c,q in L: d.text((x,q),t,font=F(s),fill=c,anchor=anchor,stroke_width=4,stroke_fill=(0,0,0,255))
    return im.convert('RGB')
Y=(255,214,10);W=(255,255,255)
if __name__=='__main__':
    a=text(shade(bg('esp','h56347',.35,.42,1.0,1.15),'l',.55),[('1829',150,Y),('NOBODY',150,W),('COULD SPEAK',118,W)],54,90); a.save('esp/thumb.jpg',quality=93)
    a=text(shade(bg('esp','p138371',.5,.5,1.1,1.1),'n'),[('23 HOURS A DAY',120,Y),('IN SILENCE',150,W)],640,372,'ma'); a.save('esp/thumb2.jpg',quality=93)
    a=text(shade(bg('clark','mans2',.55,.36,1.0,.92),'l',.7),[('121 ROOMS',150,Y),('DEMOLISHED',112,W),('AFTER 16 YEARS',84,W)],48,215); a.save('clark/thumb.jpg',quality=93)
    a=text(shade(bg('widener','habs4',.6,.4,1.05,1.0),'l',.7),[('TITANIC',160,Y),('TOOK THE HEIRS',96,W),('OF THIS HOUSE',96,W)],48,60); a.save('widener/thumb.jpg',quality=93)
    S=Image.new('RGB',(1280,720)); [S.paste(Image.open(p).resize((640,360)),(i%2*640,i//2*360)) for i,p in enumerate(('esp/thumb.jpg','esp/thumb2.jpg','clark/thumb.jpg','widener/thumb.jpg'))]; S.save('t.jpg',quality=88)
