import sys,math;sys.path.insert(0,'.')
from shots import *
import maps,audio as A
from geo import Proj
import numpy as np
P=ROOT+'work/pilot/'
OCEAN=hexc('0d1822');LAND=hexc('cdbb92');NEI=hexc('a89874');INK=hexc('2b2113')
def paper_tex(img,ss,seed=3):
    return img
def ov3(t,i):
    img=Image.new('RGBA',(W,H),(0,0,0,0))
    yr=1951+67*ease(seg(t,0.15,2.5))
    a=eo(seg(t,0.1,0.6))
    fade_text(img,(960,640),str(int(round(yr))),a,'h',250,(246,236,210),'ms',spacing=6)
    fade_text(img,(960,720),'casi siete décadas',eo(seg(t,1.5,2.1)),'b',40,(226,210,176),'ma',spacing=6)
    return img
def map_frame(t,i):
    ss=2;T=t
    z=ease(seg(T,0.0,3.3))
    ppd=lerp(9,118,z**1.15);clon=lerp(128,127.4,z);clat=lerp(38,37.7,z)
    pr=Proj(clon,clat,ppd,ss=ss)
    img=new(OCEAN,ss)
    maps.graticule(img,pr,step=2 if ppd<30 else 1,ss=ss)
    maps.draw_land(img,pr,[('China',NEI),('Mongolia',NEI),('Russia',NEI),('Japan',NEI),('North Korea',LAND),('South Korea',LAND)],ss=ss,outline=INK,ow=1)
    d=ImageDraw.Draw(img)
    # puntos madre / hijo
    pa=eo(seg(T,2.4,3.1))
    south=pr(127.1,36.9);north=pr(126.9,39.0)
    lay=Image.new('RGBA',img.size,(0,0,0,0));ld=ImageDraw.Draw(lay)
    pulse=0.5+0.5*math.sin(T*5)
    for (x,y),col in ((south,hexc('ffb347')),(north,hexc('ff5a3c'))):
        r=(11+4*pulse)*ss*pa
        ld.ellipse([x-r,y-r,x+r,y+r],fill=col)
    glow(img,lay,16*ss,1.2)
    fade_text(img,(south[0]+34*ss,south[1]-4*ss),'SUR',pa,'h',26,(36,26,14),'la',ss,spacing=3)
    fade_text(img,(north[0]+34*ss,north[1]-4*ss),'NORTE',pa,'h',26,(36,26,14),'la',ss,spacing=3)
    # paralelo 38
    pl=ease(seg(T,3.9,4.5))
    if pl>0:
        pts=maps.parallel(pr,38.0,118.0,138.0);part=polyline_part(pts,pl)
        lay=Image.new('RGBA',img.size,(0,0,0,0));ld=ImageDraw.Draw(lay)
        ld.line(part,fill=hexc('ff5a3c'),width=int(5*ss))
        glow(img,lay,12*ss,1.5)
        fade_text(img,(pr(131.4,38.0)[0],pr(131.4,38.0)[1]-40*ss),'38° N',eo(seg(T,4.4,4.9)),'h',34,(255,196,170),'ra',ss)
    aa=(1-seg(T,0.9,2.6))*0.5
    fade_text(img,(pr(113,41)[0],pr(113,41)[1]),'ASIA',aa,'h',210,(235,220,185),'la',ss,spacing=60,shadow=False)
    out=to_rgb(img,ss)
    # papel + viñeta suave
    arr=np.asarray(out).astype(np.float32)
    yy,xx=np.mgrid[0:H,0:W];v=1-0.38*(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)**1.2
    arr*=v[...,None]
    arr+=np.random.default_rng(i).normal(0,3.2,arr.shape[:2])[...,None]
    return Image.fromarray(np.clip(arr,0,255).astype(np.uint8))
def ov1(t,i):
    img=Image.new('RGBA',(W,H),(0,0,0,0))
    # degradado inferior
    g=Image.new('RGBA',(W,H),(0,0,0,0));gd=ImageDraw.Draw(g)
    for k in range(260): gd.line([(0,H-k),(W,H-k)],fill=(0,0,0,int(150*(1-k/260)**2)))
    img.alpha_composite(g)
    fade_text(img,(96,92),'RECREACIÓN CINEMATOGRÁFICA',eo(seg(t,0.8,1.3))*(1-seg(t,3.4,3.9)),'b',20,(235,225,200),'la',spacing=4)
    fade_text(img,(96,150),'AGOSTO DE 2018',eo(seg(t,0.15,0.8))*(1-seg(t,2.2,2.7)),'h',30,(244,234,208),'la',spacing=6)
    a=eo(seg(t,2.45,2.9))*(1-seg(t,4.6,5.2))
    fade_text(img,(96,985),'92',a,'h',150,(244,234,208),'ls')
    fade_text(img,(100,1040),'AÑOS · LA MADRE',a,'b',22,(220,205,170),'ls',spacing=5)
    b=eo(seg(t,5.35,5.8))
    fade_text(img,(1824,985),'71',b,'h',150,(244,234,208),'rs')
    fade_text(img,(1820,1040),'AÑOS · EL HIJO',b,'b',22,(220,205,170),'rs',spacing=5)
    return img
def ov2(t,i):
    img=Image.new('RGBA',(W,H),(0,0,0,0))
    g=Image.new('RGBA',(W,H),(0,0,0,0));gd=ImageDraw.Draw(g)
    for k in range(220): gd.line([(0,H-k),(W,H-k)],fill=(0,0,0,int(140*(1-k/220)**2)))
    img.alpha_composite(g)
    a=eo(seg(t,2.2,2.8))
    fade_text(img,(96,1010),'CUATRO AÑOS',a,'h',64,(244,234,208),'ls',spacing=8)
    return img
def ov4(t,i):
    img=Image.new('RGBA',(W,H),(0,0,0,0))
    fade_text(img,(96,1010),'UNA SOLA PENÍNSULA',eo(seg(t,0.9,1.5)),'b',24,(220,205,170),'ls',spacing=6)
    return img
if __name__=='__main__':
    import time;t0=time.time()
    S=[('s1',lambda:flow_shot(P+'s1_b.mp4',1,0,7.4,z=(1.0,1.09),px=(0.35,0.5),py=(0.5,0.52),fade=(0.5,0)),7.4,ov1),
       ('s2',lambda:flow_shot(P+'s2_b.mp4',6,0.4,4.1,z=(1.0,1.12),px=(0.3,0.55),py=(0.5,0.5),grade='warm'),4.1,ov2),
       ('s3',lambda:flow_shot(P+'s3_b.mp4',1,5.0,2.8,z=(1.04,1.0),px=(0.5,0.5),py=(0.5,0.5),speed=0.9,extra=",eq=saturation='1-0.9*min(1,t/2.4)':brightness='-0.30*min(1,t/2.4)':eval=frame"),2.8,ov3),
       ('s4',lambda:render_scene(P+'s4_b.mp4',map_frame,5.7),5.7,ov4)]
    for n,mk,dur,ov in S:
        mk()
        if ov:
            render_overlay(P+n+'_o.mov',ov,dur);overlay(P+n+'_b.mp4',P+n+'_o.mov',P+n+'.mp4')
        else: os.replace(P+n+'_b.mp4',P+n+'.mp4')
        print(n,time.time()-t0,flush=True)
