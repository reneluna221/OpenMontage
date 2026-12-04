from common import *
from words import wt
import random,shutil
CH=1
def A_(p): return wt(CH,p)
# ---------- copiar tomas del piloto ----------
PL=ROOT+'work/pilot/'
for k,n in (('s1','s1'),('s2','s2'),('s3','s3')):
    if not done(SC+f'c1_{n}.mp4'): shutil.copy(PL+k+'.mp4',SC+f'c1_{n}.mp4')
SOUTH=(127.1,36.9);NORTH=(126.9,39.0);SEOUL=(126.98,37.57);PYONG=(125.75,39.02)
def vignette(img,i): return post(to_rgb(img,2),i)
# ---------- S4: mapa Asia→península, línea, disolución (14.3–28.3) ----------
def s4(out,d):
    a0=14.3;tl=A_('Entre ellos')-a0;td=A_('Una frontera que')-a0
    def fr(t,i):
        T=t;z=ease(seg(T,0,3.3));ppd=lerp(9,118+10*seg(T,3.3,14),z**1.15) if T<3.3 else 118+10*seg(T,3.3,14)
        pr=Proj(lerp(128,127.4,z),lerp(38,37.7,z),ppd,ss=2);img=base_map(pr,grat_step=2 if ppd<30 else 1)
        pa=eo(seg(T,2.3,3.0));s=pr(*SOUTH);n=pr(*NORTH);pulse=2.5*(0.5+0.5*math.sin(T*5))
        # hilo débil entre los dos puntos tras la disolución
        th=ease(seg(T,td+2.6,td+4.8))
        if th>0:
            ld=ImageDraw.Draw(img);L=math.dist(s,n)
            for k in range(int(L/(16*2))):
                if k%2==0:
                    f0=k*32/L;f1=min(1,(k*32+14)/L)
                    if f0<th: ld.line([(s[0]+(n[0]-s[0])*f0,s[1]+(n[1]-s[1])*f0),(s[0]+(n[0]-s[0])*f1,s[1]+(n[1]-s[1])*f1)],fill=(244,234,208,150),width=3*2)
        dot(img,s,11,AMB,2,pulse*pa,16);dot(img,n,11,RED,2,pulse*pa,16)
        fade_text(img,(s[0]+34*2,s[1]),'SUR',pa,'h',26,(244,234,208),'lm',2,spacing=3,shadow=True) if False else None
        pill(img,(s[0]+30*2,s[1]),'SUR',2,24,alpha=pa);pill(img,(n[0]+30*2,n[1]),'NORTE',2,24,alpha=pa)
        # paralelo
        p=ease(seg(T,tl+0.2,tl+1.4));fade=1-ease(seg(T,td,td+3.2))
        if p>0 and fade>0:
            pts=maps.parallel(pr,38.0,116.0,140.0);part=polyline_part(pts,p)
            lay=Image.new('RGBA',img.size,(0,0,0,0));ld=ImageDraw.Draw(lay)
            if fade>0.98: ld.line(part,fill=RED[:3]+(255,),width=5*2)
            else:
                # línea que se rompe en guiones y se apaga
                L=sum(math.dist(a,b) for a,b in zip(part,part[1:]));seg_len=60*2;gap=seg_len*(1-fade)*2.2
                x0,y0=part[0];x1,y1=part[-1];k=0;pos=0
                while pos<L:
                    e=min(L,pos+seg_len*fade+4);ax=x0+(x1-x0)*pos/L;ay=y0+(y1-y0)*pos/L;bx=x0+(x1-x0)*e/L;by=y0+(y1-y0)*e/L
                    ld.line([(ax,ay),(bx,by)],fill=RED[:3]+(int(255*fade),),width=5*2);pos+=seg_len*fade+gap+6
            glow(img,lay,12*2,1.4)
            pill(img,(pr(133.2,38.0)[0],pr(133.2,38.0)[1]-40*2),'38° N',2,30,alpha=eo(seg(T,tl+1.2,tl+1.8))*fade,bg=(60,16,10,225),border=(255,90,60))
        aa=(1-seg(T,0.9,2.6))*0.5
        fade_text(img,(pr(113,41)[0],pr(113,41)[1]),'ASIA',aa,'h',210,(235,220,185),'la',2,spacing=60,shadow=False)
        return vignette(img,i)
    render_scene(out,fr,d)
def ov4(t,i):
    img=Image.new('RGBA',(W,H),(0,0,0,0));fade_text(img,(96,1010),'UNA SOLA PENÍNSULA',eo(seg(t,0.9,1.5))*(1-seg(t,9,10)),'b',24,SAND,'ls',spacing=6);return img
# ---------- S5: retroceso del tiempo 2018→1945 (28.3–35.7) ----------
def s5(out,d):
    a0=28.3;te=A_('noche de agosto')-a0
    def fr(t,i):
        T=t;pr=Proj(127.4,37.7,128-18*ease(seg(T,0,7)),ss=2)
        k=ease(seg(T,0.2,5.2))  # progreso del retroceso
        img=base_map(pr,theme=dict(PARCH,ocean=(int(13-6*k),int(24-12*k),int(34-14*k),255),land=(int(205-60*k),int(187-62*k),int(146-60*k),255),nei=(int(168-50*k),int(152-52*k),int(116-48*k),255)))
        s=pr(*SOUTH);n=pr(*NORTH);dot(img,s,11,AMB,2,0,16);dot(img,n,11,RED,2,0,16)
        # oscurece
        sh=Image.new('RGBA',img.size,(5,6,14,int(150*k)));img.alpha_composite(sh)
        # contador
        yr=2018-73*k;a=eo(seg(T,0.1,0.6))
        fade_text(img,(960*2,640*2),str(int(round(yr))),a*(1-0.0),'h',250,(246,236,210),'ms',2,spacing=6)
        fade_text(img,(960*2,730*2),'AGOSTO DE 1945',eo(seg(T,te-0.2,te+0.5)),'b',40,(226,210,176),'ma',2,spacing=10)
        return vignette(img,i)
    render_scene(out,fr,d)
def ov5(t,i):
    img=Image.new('RGBA',(W,H),(0,0,0,0));chapter_tag(img,t,1,'La línea',t0=5.9,t1=9.6);return img
# ---------- S6: Imperio japonés, 35 años (35.7–48.6) ----------
def s6(out,d):
    a0=35.74;t35=A_('Durante 35 años')-a0;tj=A_('Japón estaba a punto')-a0
    th=dict(PARCH,ocean=(8,12,22,255),land=(120,52,38,255),nei=(128,112,86,255))
    def fr(t,i):
        T=t;ppd=lerp(26,32,seg(T,0,13));pr=Proj(131.5,36.2,ppd,ss=2)
        img=base_map(pr,theme=dict(th,land=(120,52,38,255)),grat_step=2,fill_pen=False)
        fill_geom(img,pr,maps.peninsula(),(150,52,36,255),INKC[:3]+(255,),1,2)
        fill_geom(img,pr,maps.country_geom('Japan'),(150,52,36,255),INKC[:3]+(255,),1,2)
        # el imperio se agrieta
        cr=ease(seg(T,tj+1.0,t35+5.5))
        if cr>0:
            sh=Image.new('RGBA',img.size,(5,6,14,int(120*cr)));img.alpha_composite(sh)
        pill(img,(pr(138.6,37.0)[0],pr(138.6,37.0)[1]),'IMPERIO JAPONÉS',2,26,alpha=eo(seg(T,0.6,1.4)),bg=(60,16,10,225),border=(255,120,90))
        pill(img,(pr(126.8,36.2)[0]-120,pr(126.8,36.2)[1]),'COREA',2,22,alpha=eo(seg(T,1.2,1.9)),bg=(60,16,10,225),border=(255,120,90))
        # barra 1910→1945
        pb=ease(seg(T,t35+0.4,t35+4.2));x0,x1,y=420*2,1500*2,930*2;d_=ImageDraw.Draw(img)
        if pb>0:
            d_.rounded_rectangle([x0,y-6*2,x1,y+6*2],radius=6*2,fill=(255,255,255,40))
            d_.rounded_rectangle([x0,y-6*2,x0+(x1-x0)*pb,y+6*2],radius=6*2,fill=(255,150,110,255))
            fade_text(img,(x0,y+46*2),'1910',eo(seg(T,t35+0.4,t35+1.0)),'b',30,SAND,'la',2);fade_text(img,(x1,y+46*2),'1945',eo(seg(T,t35+3.6,t35+4.2)),'b',30,SAND,'ra',2)
            fade_text(img,(960*2,y-60*2),f'{int(round(35*pb))} AÑOS',eo(seg(T,t35+0.6,t35+1.2)),'h',64,CREAM,'ms',2,spacing=8)
        return vignette(img,i)
    render_scene(out,fr,d)
# ---------- Flow ----------
def ov7(t,i):
    img=Image.new('RGBA',(W,H),(0,0,0,0));grad_bottom(img);tag_recreacion(img,t,0.4,3.0);lower(img,t,0.8,5.4,'1910–1945','Corea bajo dominio colonial japonés');return img
def ov8(t,i):
    img=Image.new('RGBA',(W,H),(0,0,0,0));grad_bottom(img,200,110);return img
# ---------- S9: soviéticos al norte, EE. UU. al sur (60.0–69.8) ----------
def s9(out,d):
    a0=60.0;tn=A_('Mientras las fuerzas soviéticas')-a0;ts=A_('Estados Unidos buscaba')-a0
    def fr(t,i):
        T=t;pr=Proj(128.2,38.3,52+6*seg(T,0,10),ss=2);img=base_map(pr,theme=dict(PARCH,ocean=(8,12,22,255),land=(150,134,100,255),nei=(120,106,80,255)))
        # zonas insinúan
        pa=eo(seg(T,tn+1.2,tn+2.4))
        arrow(img,pr,[(128.0,46.5),(127.6,43.8),(127.0,41.2),(126.4,39.4)],ease(seg(T,tn,tn+2.6)),RED,9,2,32)
        arrow(img,pr,[(133.2,32.6),(131.0,34.6),(129.0,35.6),(127.3,36.4)],ease(seg(T,ts,ts+2.6)),BLU,9,2,32)
        pill(img,(pr(128.6,44.3)[0],pr(128.6,44.3)[1]),'FUERZAS SOVIÉTICAS',2,26,alpha=eo(seg(T,tn+0.8,tn+1.6)),bg=(70,16,10,225),border=(255,90,60))
        pill(img,(pr(129.0,33.8)[0],pr(129.0,33.8)[1]),'ESTADOS UNIDOS',2,26,alpha=eo(seg(T,ts+0.8,ts+1.6)),bg=(10,30,70,225),border=(74,163,255))
        return vignette(img,i)
    render_scene(out,fr,d)
# ---------- S10: Washington (FLOW_02) ----------
def ov10(t,i):
    img=Image.new('RGBA',(W,H),(0,0,0,0));grad_bottom(img,260,150)
    tag_recreacion(img,t,0.4,3.2)
    t_names=A_('Dean Rusk')-69.86
    lower(img,t,0.5,4.8,'Washington, D. C.','Noche del 10 al 11 de agosto de 1945')
    a=eo(seg(t,t_names,t_names+0.6))*(1-seg(t,t_names+4.2,t_names+4.9))
    fade_text(img,(96,968),'Dean Rusk · Charles H. Bonesteel III',a,'h',44,CREAM,'ls');fade_text(img,(96,1012),'DOS OFICIALES DEL EJÉRCITO DE EE. UU.',a,'b',22,SAND,'la',spacing=5)
    return img
# ---------- S11: el paralelo 38 sobre el mapa (80.6–88.6) ----------
def s11(out,d):
    a0=80.6;tp=A_('paralelo 38')-a0
    def fr(t,i):
        T=t;pr=Proj(127.0,38.0,115+10*seg(T,0,9),ss=2);img=base_map(pr)
        pl=ease(seg(T,tp-0.2,tp+1.8));pts=maps.parallel(pr,38.0,118,138);part=polyline_part(pts,pl)
        if pl>0:
            lay=Image.new('RGBA',img.size,(0,0,0,0));ld=ImageDraw.Draw(lay);ld.line(part,fill=RED[:3]+(255,),width=5*2);glow(img,lay,12*2,1.4)
            # lápiz
            x,y=part[-1];dot(img,(x,y),7,(255,230,200,255),2,0,8) if pl<1 else None
        sp=pr(*SEOUL);pp=pr(*PYONG);pa=eo(seg(T,tp+1.2,tp+2.0))
        dot(img,sp,9,AMB,2,0,12);dot(img,pp,9,RED,2,0,12)
        pill(img,(sp[0]+24*2,sp[1]+4*2),'Seúl',2,24,alpha=pa);pill(img,(pp[0]+24*2,pp[1]),'Pionyang',2,24,alpha=pa)
        pill(img,(pr(133.0,38.0)[0],pr(133.0,38.0)[1]-40*2),'38° N',2,30,alpha=eo(seg(T,tp+1.4,tp+2.0)),bg=(60,16,10,225),border=(255,90,60))
        return vignette(img,i)
    render_scene(out,fr,d)
# ---------- S12: un solo pueblo, decisión militar (88.6–98.0) ----------
def s12(out,d):
    a0=88.6;tm=A_('Era una solución militar')-a0
    rnd=random.Random(38);pen=maps.peninsula();pts=[]
    from shapely.geometry import Point
    while len(pts)<420:
        x=rnd.uniform(124.5,130.8);y=rnd.uniform(33.2,43.0)
        if pen.contains(Point(x,y)): pts.append((x,y,rnd.random()))
    def fr(t,i):
        T=t;pr=Proj(127.6,38.2,78+8*seg(T,0,9.4),ss=2);img=base_map(pr)
        zt=ease(seg(T,tm,tm+1.6))
        if zt>0:
            lay=Image.new('RGBA',img.size,(0,0,0,0))
            fill_geom(lay,pr,maps.zone(True),(255,90,60,int(95*zt)),None,1,2);fill_geom(lay,pr,maps.zone(False),(74,163,255,int(95*zt)),None,1,2);img.alpha_composite(lay)
        pl=ImageDraw.Draw(img)
        for x,y,r in pts:
            a=ease(seg(T,0.2+r*1.6,0.7+r*1.6));px,py=pr(x,y);rr=(3.4+1.6*r)*2
            if a>0: pl.ellipse([px-rr,py-rr,px+rr,py+rr],fill=(255,196,110,int(235*a)))
        lay=Image.new('RGBA',img.size,(0,0,0,0));ld=ImageDraw.Draw(lay);ld.line(maps.parallel(pr,38.0,118,138),fill=RED[:3]+(255,),width=5*2);glow(img,lay,12*2,1.3)
        pill(img,(pr(133.0,38.0)[0],pr(133.0,38.0)[1]-40*2),'38° N',2,30,bg=(60,16,10,225),border=(255,90,60))
        a1=eo(seg(T,0.4,1.2))*(1-seg(T,tm-0.5,tm));a2=eo(seg(T,tm+0.2,tm+0.9))
        pill(img,(60*2,930*2),'Un solo pueblo',2,34,alpha=a1,anchor='l',bg=(30,20,10,220))
        pill(img,(60*2,930*2),'Una decisión militar',2,34,alpha=a2,anchor='l',bg=(60,16,10,225),border=(255,90,60))
        return vignette(img,i)
    render_scene(out,fr,d)
# ---------- S13: URSS acepta (98.0–107.4) ----------
def s13(out,d):
    a0=98.0
    def fr(t,i):
        T=t;pr=Proj(127.4,38.3,90-14*seg(T,0,9.4),ss=2);img=base_map(pr)
        lay=Image.new('RGBA',img.size,(0,0,0,0))
        fill_geom(lay,pr,maps.zone(True),(255,90,60,95),None,1,2);fill_geom(lay,pr,maps.zone(False),(74,163,255,95),None,1,2);img.alpha_composite(lay)
        l2=Image.new('RGBA',img.size,(0,0,0,0));ld=ImageDraw.Draw(l2);ld.line(maps.parallel(pr,38.0,118,138),fill=RED[:3]+(255,),width=5*2);glow(img,l2,12*2,1.3)
        arrow(img,pr,[(134.5,33.5),(133.0,36.0),(131.5,37.8)],ease(seg(T,0.2,1.8)),BLU,8,2,28)
        pill(img,(pr(134.6,33.0)[0]-60,pr(134.6,33.0)[1]),'EE. UU. propone',2,24,alpha=eo(seg(T,0.2,0.9)),anchor='m',bg=(10,30,70,225),border=(74,163,255))
        arrow(img,pr,[(134.5,43.5),(133.0,41.0),(131.5,38.4)],ease(seg(T,3.0,4.6)),RED,8,2,28)
        pill(img,(pr(134.6,44.3)[0]-60,pr(134.6,44.3)[1]),'La URSS acepta',2,24,alpha=eo(seg(T,3.0,3.7)),anchor='m',bg=(70,16,10,225),border=(255,90,60))
        return vignette(img,i)
    render_scene(out,fr,d)
# ---------- S14: soviéticos al norte, estadounidenses al sur (107.4–122.0) ----------
def s14(out,d):
    a0=107.4;tl=A_('Los coreanos habían')-a0
    def fr(t,i):
        T=t;pr=Proj(127.4,38.3,92+4*seg(T,0,14),ss=2);img=base_map(pr)
        lay=Image.new('RGBA',img.size,(0,0,0,0))
        fill_geom(lay,pr,maps.zone(True),(255,90,60,int(95+30*math.sin(T*2))),None,1,2);fill_geom(lay,pr,maps.zone(False),(74,163,255,int(95+30*math.sin(T*2+1))),None,1,2);img.alpha_composite(lay)
        l2=Image.new('RGBA',img.size,(0,0,0,0));ld=ImageDraw.Draw(l2);ld.line(maps.parallel(pr,38.0,118,138),fill=RED[:3]+(255,),width=5*2);glow(img,l2,12*2,1.3)
        pill(img,pr(126.9,40.6),'Zona soviética',2,28,alpha=eo(seg(T,0.2,1.0)),anchor='m',bg=(70,16,10,225),border=(255,90,60))
        pill(img,pr(127.6,35.3),'Zona estadounidense',2,28,alpha=eo(seg(T,1.4,2.2)),anchor='m',bg=(10,30,70,225),border=(74,163,255))
        return vignette(img,i)
    render_scene(out,fr,d)
# ---------- S15: dos zonas → dos países (122.0–131.08) ----------
def s15(out,d):
    a0=122.0;tsp=A_('terminó convirtiéndose')-a0 if False else A_('Y ninguno estaba')-a0-2.5
    def fr(t,i):
        T=t;sp=ease(seg(T,tsp,tsp+4.0))*0.55
        pr=Proj(127.4,38.3,92-4*seg(T,0,9),ss=2);img=new(PARCH['ocean'],2);graticule(img,pr,1,PARCH['grat'],2)
        for north,col in ((True,(214,92,68,255)),(False,(86,150,214,255))):
            g=maps.zone(north);dy=(-1 if north else 1)*sp*pr.ppd*0.5*2
            lay=Image.new('RGBA',img.size,(0,0,0,0));
            pts=[]
            from shapely import affinity
            gg=affinity.translate(g,0,(1 if north else -1)*sp*0.5)
            fill_geom(lay,pr,gg,col,INKC[:3]+(255,),1,2);img.alpha_composite(lay)
        # grieta luminosa
        gl=Image.new('RGBA',img.size,(0,0,0,0));ld=ImageDraw.Draw(gl);y=pr(127,38.0)[1]
        ld.rectangle([0,y-3*2,W*2,y+3*2],fill=(255,240,210,int(220*min(1,sp*3))));glow(img,gl,26*2,1.6)
        a=eo(seg(T,0.5,1.3));pill(img,pr(126.9,41.2),'1945: dos zonas de ocupación',2,28,alpha=a*(1-seg(T,tsp-0.4,tsp)),anchor='m')
        pill(img,pr(126.9,41.2),'1948: dos países',2,30,alpha=eo(seg(T,tsp+2.8,tsp+3.6)),anchor='m',bg=(60,16,10,225),border=(255,90,60))
        return vignette(img,i)
    render_scene(out,fr,d)
SCENES=[
 Scene('s1',0,7.4,None,0),Scene('s2',7.4,11.5,None,0),Scene('s3',11.5,14.3,None,0.4),
 Scene('s4',14.3,28.3,s4,0.4,ov4),Scene('s5',28.3,35.74,s5,0.4,ov5),Scene('s6',35.74,48.6,s6,0.5),
 Scene('s7',48.6,54.55,flow(3,0.0,z=(1.0,1.08),px=(0.45,0.6),py=(0.55,0.5),grade='warm'),0.5,ov7),
 Scene('s8',54.55,60.0,flow(3,2.0,z=(1.35,1.22),px=(0.30,0.40),py=(0.58,0.56),grade='warm'),0.0,ov8),
 Scene('s9',60.0,69.86,s9,0.5),
 Scene('s10',69.86,80.6,flow(2,0.0,z=(1.0,1.12),px=(0.2,0.7),py=(0.5,0.55),grade='sepia',speed=0.75),0.5,ov10),
 Scene('s11',80.6,88.6,s11,0.5),Scene('s12',88.6,98.0,s12,0.4),Scene('s13',98.0,107.4,s13,0.4),
 Scene('s14',107.4,122.0,s14,0.4),Scene('s15',122.0,131.08,s15,0.4)]
if __name__=='__main__':
    only=sys.argv[1:] 
    sel=[s for s in SCENES if not only or s.id in only]
    import time;t=time.time()
    build_chapter('c1',SCENES,ROOT+'work/c1_video.mp4')
    print('c1 listo',time.time()-t)
