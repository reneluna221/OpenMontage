"""Motor gráfico ligero para Archivo Nexo · Corea (PIL + ffmpeg, render paralelo ordenado)."""
import math,subprocess,os,multiprocessing as mp
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
import numpy as np
W,H,FPS=1920,1080,30
FD='/home/user/OpenMontage/projects/corea-nacion-partida/assets/fonts/'
_fc={}
def font(kind,size):
    k=(kind,size)
    if k not in _fc: _fc[k]=ImageFont.truetype(FD+('Manrope-700.ttf' if kind=='h' else 'Inter-Regular.otf'),size)
    return _fc[k]
def clamp(x,a=0,b=1): return max(a,min(b,x))
def ease(x): x=clamp(x); return x*x*(3-2*x)
def eo(x): x=clamp(x); return 1-(1-x)**3
def seg(t,a,b): return clamp((t-a)/(b-a)) if b>a else 1.0
def lerp(a,b,x): return a+(b-a)*x
def hexc(h,a=255): h=h.lstrip('#'); return (int(h[0:2],16),int(h[2:4],16),int(h[4:6],16),a)
def new(bg=(0,0,0,255),ss=1): return Image.new('RGBA',(W*ss,H*ss),bg)
def polyline_part(pts,p):
    """primer porcentaje p de una polilínea"""
    if p>=1: return pts
    d=[0]
    for a,b in zip(pts,pts[1:]): d.append(d[-1]+math.dist(a,b))
    L=d[-1]*p;out=[pts[0]]
    for i in range(1,len(pts)):
        if d[i]<=L: out.append(pts[i])
        else:
            f=(L-d[i-1])/max(1e-9,d[i]-d[i-1]);a,b=pts[i-1],pts[i]
            out.append((a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f));break
    return out
def glow(img,layer,radius,strength=1.0):
    g=layer.filter(ImageFilter.GaussianBlur(radius))
    if strength!=1.0:
        a=g.getchannel('A').point(lambda v:min(255,int(v*strength)));g.putalpha(a)
    img.alpha_composite(g);img.alpha_composite(layer)
def text(d,xy,s,kind='h',size=48,fill=(255,255,255,255),anchor='la',ss=1,spacing=0):
    f=font(kind,int(size*ss))
    if spacing:
        x,y=xy;tot=sum(f.getlength(c)+spacing*ss for c in s)-spacing*ss
        if anchor[0]=='m': x-=tot/2
        elif anchor[0]=='r': x-=tot
        for c in s:
            d.text((x,y),c,font=f,fill=fill,anchor='l'+anchor[1]);x+=f.getlength(c)+spacing*ss
    else: d.text(xy,s,font=f,fill=fill,anchor=anchor)
def fade_text(img,xy,s,a,kind='h',size=48,fill=(255,255,255),anchor='la',ss=1,spacing=0,shadow=True):
    if a<=0: return
    lay=Image.new('RGBA',img.size,(0,0,0,0));d=ImageDraw.Draw(lay)
    if shadow:
        text(d,(xy[0]+2*ss,xy[1]+3*ss),s,kind,size,(0,0,0,int(150*a)),anchor,ss,spacing)
        lay=lay.filter(ImageFilter.GaussianBlur(4*ss));d=ImageDraw.Draw(lay)
    text(d,xy,s,kind,size,fill+(int(255*a),),anchor,ss,spacing)
    img.alpha_composite(lay)
def to_rgb(img,ss=1):
    if ss>1: img=img.resize((W,H),Image.LANCZOS)
    return img.convert('RGB')
# ---------- render paralelo -> ffmpeg ----------
_G={}
def _w(i): return _G['fn'](i/FPS,i)
def render_scene(out,fn,dur,fps=FPS,crf=19,procs=4,preview=False):
    """fn(t,i)->PIL RGB 1920x1080. Fotogramas en paralelo, orden garantizado."""
    n=int(round(dur*fps));_G['fn']=fn
    tmp=out+'.tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(fps),'-i','-',
        '-c:v','libx264','-crf',str(crf),'-preset','veryfast','-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE)
    with mp.get_context('fork').Pool(procs) as pool:
        for im in pool.imap(_wb,range(n),chunksize=4): p.stdin.write(im)
    p.stdin.close();p.wait();os.replace(tmp,out)
def _wb(i): return _w(i).tobytes()
