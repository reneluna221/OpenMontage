import os,json
from fx import *
ARC='/home/user/OpenMontage/projects/corea-nacion-partida/assets/archive/'
def reg():
    p=ARC+'registry.json';return json.load(open(p)) if os.path.exists(p) else {}
def arch(title):
    r=reg().get(title);return (ARC+r['file']) if r and os.path.exists(ARC+r['file']) else None
_cc={}
def sepia(im,k=0.85):
    g=im.convert('L');a=np.asarray(g).astype(np.float32)/255
    r=np.clip(a*1.05+0.02,0,1);gc=np.clip(a*0.93,0,1);b=np.clip(a*0.74,0,1)
    out=np.stack([r,gc,b],-1)*255;o=np.asarray(im.convert('RGB')).astype(np.float32)
    return Image.fromarray((out*k+o*(1-k)).astype(np.uint8))
def portrait_card(path,name,role,date=None,w=430,crop=None,key=None):
    k=(path,name,w)
    if k in _cc: return _cc[k]
    im=Image.open(path).convert('RGB')
    if crop: im=im.crop(crop)
    pw=w-36;ph=int(pw*1.22);iw,ih=im.size;sc=max(pw/iw,ph/ih);im=im.resize((int(iw*sc)+1,int(ih*sc)+1),Image.LANCZOS)
    x0=(im.width-pw)//2;y0=int((im.height-ph)*0.18);im=sepia(im.crop((x0,y0,x0+pw,y0+ph)),0.9)
    capH=118;h=18+ph+capH;card=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(card)
    d.rounded_rectangle([0,0,w-1,h-1],radius=10,fill=(232,220,190,255))
    card.paste(im,(18,18));d=ImageDraw.Draw(card)
    d.text((18,18+ph+30),name,font=font('h',34),fill=(36,26,14,255),anchor='lm')
    d.text((18,18+ph+68),role,font=font('b',20),fill=(86,66,40,255),anchor='lm')
    if date: d.text((18,18+ph+98),date,font=font('b',20),fill=(150,40,24,255),anchor='lm')
    # sombra
    sh=Image.new('RGBA',(w+60,h+60),(0,0,0,0));ImageDraw.Draw(sh).rounded_rectangle([30,40,w+30,h+40],radius=12,fill=(0,0,0,170));sh=sh.filter(ImageFilter.GaussianBlur(14))
    sh.alpha_composite(card,(30,30));_cc[k]=sh;return sh
def blit_card(img,card,cx,cy,p=1.0,rot=0.0,dx=0,dy=0):
    """p=progreso de entrada (0..1); entra desde (dx,dy) y se asienta con giro"""
    if p<=0: return
    q=ease(p);c=card
    if abs(rot)>0.01: c=card.rotate(rot*(1-q*0.6),resample=Image.BICUBIC,expand=True)
    a=c.getchannel('A').point(lambda v:int(v*min(1,p*1.6)));c=c.copy();c.putalpha(a)
    x=int(cx-c.width/2+dx*(1-q));y=int(cy-c.height/2+dy*(1-q));img.alpha_composite(c,(x,y)) if 0<=x<W-10 and 0<=y<H-10 else img.alpha_composite(c.crop((max(0,-x),max(0,-y),min(c.width,W-x),min(c.height,H-y))),(max(0,x),max(0,y)))
