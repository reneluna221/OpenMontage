import sys,os,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shots import *
import maps
from geo import Proj
from maps import *
SC=ROOT+'work/scenes/'
CREAM=(244,234,208);SAND=(226,210,176);INKC=(36,26,14);RED=hexc('ff5a3c');BLU=hexc('4aa3ff');AMB=hexc('ffb347')
def done(p): return os.path.exists(p) and os.path.getsize(p)>10000
def grad_bottom(img,h=240,a=150):
    g=Image.new('RGBA',(W,H),(0,0,0,0));gd=ImageDraw.Draw(g)
    for k in range(h): gd.line([(0,H-k),(W,H-k)],fill=(0,0,0,int(a*(1-k/h)**2)))
    img.alpha_composite(g)
def grad_top(img,h=200,a=110):
    g=Image.new('RGBA',(W,H),(0,0,0,0));gd=ImageDraw.Draw(g)
    for k in range(h): gd.line([(0,k),(W,k)],fill=(0,0,0,int(a*(1-k/h)**2)))
    img.alpha_composite(g)
def tag_recreacion(img,t,a0=0.6,a1=3.4,d=0.4):
    fade_text(img,(96,92),'RECREACIÓN CINEMATOGRÁFICA',eo(seg(t,a0,a0+d))*(1-seg(t,a1,a1+d)),'b',20,(235,225,200),'la',spacing=4)
def lower(img,t,t0,t1,title,sub=None,x=96,y=1000,tsize=54,anchor='l'):
    a=eo(seg(t,t0,t0+0.5))*(1-seg(t,t1-0.5,t1))
    if a<=0: return
    ax='ls' if anchor=='l' else 'rs'
    xx=x if anchor=='l' else W-x
    fade_text(img,(xx,y),title,a,'h',tsize,CREAM,ax)
    if sub: fade_text(img,(xx,y+44),sub,a,'b',24,SAND,'l'+'a' if anchor=='l' else 'ra',spacing=4)
def chapter_tag(img,t,num,name,t0=0.4,t1=4.0):
    a=eo(seg(t,t0,t0+0.6))*(1-seg(t,t1-0.6,t1))
    fade_text(img,(96,92),f'CAPÍTULO {num}',a,'b',22,SAND,'la',spacing=7)
    fade_text(img,(96,128),name,a,'h',48,CREAM,'la')
class Scene:
    def __init__(s,id,t0,t1,build,fade=0.4,ov=None,tag=''):
        s.id,s.t0,s.t1,s.build,s.fade,s.ov,s.tag=id,t0,t1,build,fade,ov,tag
        s.dur=t1-t0
def build_chapter(name,scenes,out,final_tail=0.0):
    """renderiza escenas (con colas para fundidos) y las concatena con xfade sin desplazar la sincronía"""
    clips=[];durs=[];fades=[]
    for k,s in enumerate(scenes):
        f=scenes[k+1].fade if k+1<len(scenes) else 0.0   # fundido al entrar la siguiente
        s.next_fade=f;d=s.dur+f+(final_tail if k==len(scenes)-1 else 0)
        p=SC+f'{name}_{s.id}.mp4'
        if not done(p):
            base=p[:-4]+'_b.mp4'
            s.build(base,d)
            if s.ov:
                render_overlay(p[:-4]+'_o.mov',s.ov,d);overlay(base,p[:-4]+'_o.mov',p)
            else: os.replace(base,p)
            print('  render',name,s.id,f'{d:.1f}s',flush=True)
        clips.append(p);durs.append(d)
        if k: fades.append(s.fade)
    concat_xfade(clips,durs,fades,out)
def gfx(fn):
    return lambda out,d: render_scene(out,fn,d)
def flow(n,ss,**kw):
    return lambda out,d: flow_shot(out,n,ss,d,**kw)
