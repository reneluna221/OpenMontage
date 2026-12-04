from common import *
from words import wt
from cards import *
import random
from shapely.ops import linemerge
from shapely.geometry import MultiLineString
CH=2
def A_(p,k=0): return wt(CH,p,k)
def mdl_lines():
    g=maps.country_geom('North Korea').boundary.intersection(maps.country_geom('South Korea').boundary)
    ls=[g] if g.geom_type=='LineString' else [x for x in g.geoms if x.geom_type=='LineString']
    m=linemerge(MultiLineString(ls)) if len(ls)>1 else ls[0]
    parts=[m] if m.geom_type=='LineString' else list(m.geoms)
    best=max(parts,key=lambda l:l.length);pts=list(best.coords)
    if pts[0][0]>pts[-1][0]: pts=pts[::-1]
    return pts
MDL=mdl_lines()
def draw_mdl(img,pr,p,col=(255,255,255,255),w=5,ss=2,glow_r=10):
    pts=[pr(*c) for c in MDL];part=polyline_part(pts,p)
    lay=Image.new('RGBA',img.size,(0,0,0,0));ImageDraw.Draw(lay).line(part,fill=col,width=int(w*ss),joint='curve');glow(img,lay,glow_r*ss,1.2)
def dashed(img,pts,col,w=4,ss=2,dash=26,gap=18,p=1.0):
    d=ImageDraw.Draw(img);L=0;seg_=[]
    for a,b in zip(pts,pts[1:]):
        l=math.dist(a,b);seg_.append((a,b,l));L+=l
    tot=L*p;pos=0
    for a,b,l in seg_:
        k=0.0
        while k<l and pos<tot:
            e=min(l,k+dash*ss);ax=a[0]+(b[0]-a[0])*k/l;ay=a[1]+(b[1]-a[1])*k/l;bx=a[0]+(b[0]-a[0])*e/l;by=a[1]+(b[1]-a[1])*e/l
            d.line([(ax,ay),(bx,by)],fill=col,width=int(w*ss));k+=(dash+gap)*ss;pos+=(dash+gap)*ss
def red_zone(lay,pr,a,north=True,al=95):
    fill_geom(lay,pr,maps.zone(north),((255,90,60) if north else (74,163,255))+(int(al*a),),None,1,2)
def vig(img,i): return post(to_rgb(img,2),i)
# ================= s1 · 1948: dos estados =================
RHEE='Rhee Syng-Man in 1948.jpg';KIM='Kim Il-sung young.jpg'
def s1(out,d):
    ts=A_('En el sur');tn=A_('En el norte');rp=arch(RHEE);kp=arch(KIM)
    cr=portrait_card(rp,'Syngman Rhee','Presidente · República de Corea','15 de agosto de 1948',400) if rp else None
    ck=portrait_card(kp,'Kim Il-sung','Líder · RPDC','9 de septiembre de 1948',400) if kp else None
    def fr(t,i):
        T=t;pr=Proj(127.4,38.2,80+5*seg(T,0,14),ss=2);img=base_map(pr)
        lay=Image.new('RGBA',img.size,(0,0,0,0));red_zone(lay,pr,ease(seg(T,tn,tn+1.2)),True);red_zone(lay,pr,ease(seg(T,ts,ts+1.2)),False);img.alpha_composite(lay)
        l2=Image.new('RGBA',img.size,(0,0,0,0));ImageDraw.Draw(l2).line(maps.parallel(pr,38.0,118,138),fill=RED[:3]+(255,),width=5*2);glow(img,l2,12*2,1.3)
        o=to_rgb(img,2).convert('RGBA')
        if cr: blit_card(o,cr,300,600,seg(T,ts+0.2,ts+1.4),-3,-80,60)
        if ck: blit_card(o,ck,1620,600,seg(T,tn+0.2,tn+1.4),3,80,60)
        if not cr:
            pill(o,(300*1,640),'República de Corea · Syngman Rhee',1,24,alpha=eo(seg(T,ts,ts+0.8)),anchor='m')
        if not ck: pill(o,(1620,640),'RPDC · Kim Il-sung',1,24,alpha=eo(seg(T,tn,tn+0.8)),anchor='m')
        if t<1.2:
            pass
        fade_text(o,(960,128),'1948',eo(seg(T,0.1,0.8)),'h',92,CREAM,'ma',1,spacing=8)
        fade_text(o,(960,236),'DOS ESTADOS',eo(seg(T,1.0,1.7)),'b',26,SAND,'ma',1,spacing=9)
        return post(o.convert('RGB'),i)
    render_scene(out,fr,d)
# ================= s2 · ambos aspiraban a toda la península =================
def s2(out,d):
    def fr(t,i):
        T=t;pr=Proj(127.4,38.2,84,ss=2);img=base_map(pr)
        lay=Image.new('RGBA',img.size,(0,0,0,0));red_zone(lay,pr,1,True);red_zone(lay,pr,1,False);img.alpha_composite(lay)
        draw_mdl(img,pr,1.0,(255,255,255,200),3)
        arrow(img,pr,[(127.0,38.9),(127.0,38.0),(127.1,36.8),(127.2,35.4)],ease(seg(T,0.2,3.0)),RED,10,2,34)
        arrow(img,pr,[(127.6,36.2),(127.6,37.6),(127.5,39.2),(127.3,41.0)],ease(seg(T,0.6,3.4)),BLU,10,2,34)
        pill(img,pr(124.7,41.2),'Norte: toda la península',2,26,alpha=eo(seg(T,0.5,1.2)),anchor='l',bg=(70,16,10,225),border=(255,90,60))
        pill(img,pr(128.6,34.6),'Sur: toda la península',2,26,alpha=eo(seg(T,1.0,1.7)),anchor='l',bg=(10,30,70,225),border=(74,163,255))
        return vig(img,i)
    render_scene(out,fr,d)
# ================= s3 · confrontaciones y éxodo =================
def s3(out,d):
    rnd=random.Random(7);pts=[(rnd.uniform(125.2,128.3),rnd.uniform(38.2,39.4),rnd.random(),rnd.uniform(0.3,0.9)) for _ in range(90)]
    clashes=[(126.4,37.95),(127.0,38.05),(127.7,38.1),(128.2,38.4),(125.9,37.7)]
    def fr(t,i):
        T=t;pr=Proj(127.2,38.3,100,ss=2);img=base_map(pr);draw_mdl(img,pr,1.0,(255,255,255,170),3)
        for k,(x,y) in enumerate(clashes):
            a=ease(seg(T,0.3+k*0.5,0.7+k*0.5));ph=(T*1.6+k*0.37)%1
            if a>0:
                p=pr(x,y);lay=Image.new('RGBA',img.size,(0,0,0,0));r=(10+46*ph)*2;ImageDraw.Draw(lay).ellipse([p[0]-r,p[1]-r,p[0]+r,p[1]+r],outline=(255,90,60,int(220*(1-ph)*a)),width=4*2);img.alpha_composite(lay)
                dot(img,p,6,RED,2,0,8)
        dd=ImageDraw.Draw(img)
        for x,y,r,sp in pts:
            u=seg(T,2.0+r*1.4,6.2+r*0.8)
            if u>0:
                yy=y-(y-36.6-r*1.2)*ease(u)*1.0;xx=x+(r-0.5)*0.6*u;px,py=pr(xx,yy);a=min(1,u*3)*(1-seg(u,0.92,1.0));rr=3.6*2
                dd.ellipse([px-rr,py-rr,px+rr,py+rr],fill=(255,206,130,int(230*a)))
        pill(img,pr(129.8,39.6),'Choques fronterizos',2,26,alpha=eo(seg(T,0.8,1.5)),anchor='l',bg=(70,16,10,225),border=(255,90,60))
        pill(img,pr(129.8,36.3),'Miles abandonan sus hogares',2,26,alpha=eo(seg(T,2.6,3.3)),anchor='l')
        return vig(img,i)
    render_scene(out,fr,d)
# ================= s4 · 25 de junio de 1950 =================
def s4(out,d):
    t0=A_('el 25 de junio')-25.7 if False else A_('Corea del Norte invadió')-25.7
    def fr(t,i):
        T=t;pr=Proj(127.6,37.6,112,ss=2);img=base_map(pr)
        lay=Image.new('RGBA',img.size,(0,0,0,0));red_zone(lay,pr,1,True,70);img.alpha_composite(lay);draw_mdl(img,pr,1.0,(255,255,255,200),4)
        p=ease(seg(T,t0-0.2,t0+3.5))
        arrow(img,pr,[(126.5,38.2),(126.7,37.9),(126.95,37.55),(127.1,37.2),(127.2,36.7)],p,RED,12,2,38)
        arrow(img,pr,[(127.7,38.3),(127.8,37.9),(127.95,37.4),(128.0,36.9)],ease(seg(T,t0+0.1,t0+3.6)),RED,12,2,38)
        arrow(img,pr,[(128.4,38.55),(128.7,38.0),(129.0,37.5),(129.15,36.9)],ease(seg(T,t0+0.2,t0+3.7)),RED,12,2,38)
        sp=pr(126.98,37.57);dot(img,sp,10,AMB,2,3*math.sin(T*6),14);pill(img,(sp[0]-22*2,sp[1]+4),'Seúl',2,24,anchor='r')
        o=to_rgb(img,2).convert('RGBA')
        fade_text(o,(96,96),'25 DE JUNIO DE 1950',eo(seg(T,t0-0.4,t0+0.4)),'h',60,CREAM,'la',1,spacing=6)
        fade_text(o,(96,172),'El Norte cruza el paralelo 38',eo(seg(T,t0+0.4,t0+1.2)),'b',28,SAND,'la',1,spacing=4)
        return post(o.convert('RGB'),i)
    render_scene(out,fr,d)
# ================= s5 · ONU: 16 países =================
UN16=['United States of America','United Kingdom','Canada','Australia','New Zealand','South Africa','Turkey','Thailand','Philippines','Greece','Ethiopia','Colombia','France','Belgium','Netherlands','Luxembourg']
CEN={'United States of America':(-98,39),'United Kingdom':(-2,53),'Canada':(-100,58),'Australia':(134,-25),'New Zealand':(172,-41),'South Africa':(25,-29),'Turkey':(35,39),'Thailand':(101,15),'Philippines':(122,12),'Greece':(22,39),'Ethiopia':(40,9),'Colombia':(-73,4),'France':(2,46.5),'Belgium':(4.6,50.6),'Netherlands':(5.5,52.2),'Luxembourg':(6.1,49.8)}
def world(pr,hi=None,base=(44,56,70,255),line=(86,104,122,255),ss=2,dec=14,names_hi=None):
    img=new((9,14,22,255),ss);graticule(img,pr,10,(255,255,255,14),ss)
    ns=[(n,hi.get(n,base)) for n in geo.names() if n!='Antarctica'] if hi is not None else [(n,base) for n in geo.names() if n!='Antarctica']
    draw_land(img,pr,ns,ss=ss,outline=line,ow=1,bbox=None,dec=dec);return img
import geo
def s5(out,d):
    a0=33.2;tu=A_('Estados Unidos y otras')-a0
    order=UN16[:]
    def fr(t,i):
        T=t;z=ease(seg(T,0.2,3.0));ppd=lerp(95,5.6,z**0.6) if T<3.0 else 5.6
        clon=lerp(127.5,40,z);clat=lerp(37.5,28,z);pr=Proj(clon,clat,ppd,ss=2)
        hi={}
        for k,n in enumerate(order):
            a=ease(seg(T,tu+0.3+k*0.18,tu+0.9+k*0.18))
            hi[n]=(int(26+(60-26)*a),int(34+(150-34)*a),int(44+(235-44)*a),255)
        if ppd>40:
            img=base_map(pr)
        else:
            img=world(pr,hi,dec=10)
            kp=pr(127.5,37.0);dot(img,kp,9,RED,2,3*math.sin(T*6),16)
            for k,n in enumerate(order):
                c=CEN[n];a=pr(*c);b=pr(127.5,37.0);p=ease(seg(T,tu+0.6+k*0.18,tu+1.8+k*0.18))
                if p>0:
                    mid=((a[0]+b[0])/2,(a[1]+b[1])/2-abs(a[0]-b[0])*0.18-60)
                    pts=[((1-u)**2*a[0]+2*(1-u)*u*mid[0]+u*u*b[0],(1-u)**2*a[1]+2*(1-u)*u*mid[1]+u*u*b[1]) for u in np.linspace(0,1,28)]
                    part=polyline_part(pts,p);lay=Image.new('RGBA',img.size,(0,0,0,0));ImageDraw.Draw(lay).line(part,fill=(120,190,255,200),width=3*2);glow(img,lay,6*2,1.1)
        o=to_rgb(img,2).convert('RGBA')
        fade_text(o,(96,96),'COMANDO DE LAS NACIONES UNIDAS',eo(seg(T,tu,tu+0.8)),'h',44,CREAM,'la',1,spacing=5)
        fade_text(o,(96,158),'16 países enviaron fuerzas de combate',eo(seg(T,tu+2.2,tu+3.0)),'b',28,SAND,'la',1,spacing=3)
        return post(o.convert('RGB'),i)
    render_scene(out,fr,d)
# ================= s6 · China y la URSS =================
def s6(out,d):
    a0=43.2;tc=A_('China entró')-a0;tu_=A_('mientras la Unión')-a0;tg=A_('Corea se había')-a0
    def fr(t,i):
        T=t
        if T<tg-0.3:
            pr=Proj(126.0,41.0,46,ss=2);img=base_map(pr)
            arrow(img,pr,[(124.0,43.8),(124.6,42.2),(125.2,40.6),(125.6,39.8)],ease(seg(T,tc,tc+2.4)),RED,12,2,36)
            pill(img,pr(122.6,43.9),'China (octubre de 1950)',2,26,alpha=eo(seg(T,tc+0.4,tc+1.2)),anchor='r',bg=(70,16,10,225),border=(255,90,60))
            pa=ease(seg(T,tu_,tu_+2.0));pts=[pr(134.0,46.0),pr(131.6,43.6),pr(129.0,41.4),pr(127.5,39.8)]
            dashed(img,pts,(255,150,110,230),6,2,24,14,pa)
            pill(img,pr(134.6,46.4),'URSS · respaldo militar',2,26,alpha=eo(seg(T,tu_+0.5,tu_+1.2)),anchor='r',bg=(70,16,10,225),border=(255,150,110))
        else:
            pr=Proj(70,30,5.2,ss=2);hi={n:(40,80,170,255) for n in UN16};hi['Russia']=(190,60,44,255);hi['China']=(190,60,44,255)
            img=world(pr,hi,dec=10);kp=pr(127.5,37.0);dot(img,kp,10,AMB,2,4*math.sin(T*6),18)
            pill(img,(kp[0]-30*2,kp[1]+4),'COREA',2,26,anchor='r')
        o=to_rgb(img,2).convert('RGBA')
        a=eo(seg(T,tg+0.2,tg+0.9))
        fade_text(o,(96,96),'GUERRA FRÍA',a,'h',54,CREAM,'la',1,spacing=8)
        fade_text(o,(96,160),'uno de los primeros grandes campos de batalla',a,'b',26,SAND,'la',1,spacing=3)
        return post(o.convert('RGB'),i)
    render_scene(out,fr,d)
# ================= s7 · FLOW_04 =================
def ov7(t,i):
    img=Image.new('RGBA',(W,H),(0,0,0,0));grad_bottom(img,240,150);tag_recreacion(img,t,0.4,3.2);lower(img,t,0.8,6.2,'1950–1953','Tres años de guerra');return img
# ================= s8 · familias separadas (puntos) =================
def s8(out,d):
    a0=63.9;tsep=A_('Muchos padres')-a0;tret=A_('Pero ese regreso')-a0
    rnd=random.Random(11);crowd=[(rnd.random(),rnd.uniform(-1,1),rnd.random()) for _ in range(160)]
    def fr(t,i):
        T=t;pr=Proj(127.4,37.7,112,ss=2);img=new((10,16,24,255),2);graticule(img,pr,1,(255,255,255,14),2)
        draw_land(img,pr,[('North Korea',(30,40,52,255)),('South Korea',(30,40,52,255))],2,(60,76,92,255),1)
        dd=ImageDraw.Draw(img)
        # multitud avanzando hacia el sur (hacia abajo)
        for u0,v,r in crowd:
            u=((u0+T*0.06*(0.7+r*0.6))%1.0);x=127.6+v*1.5+0.2*math.sin(T*0.7+r*6);y=39.4-u*4.0
            px,py=pr(x,y);rr=(3+2*r)*2;dd.ellipse([px-rr,py-rr,px+rr,py+rr],fill=(150,165,180,int(150)))
        # pareja
        x0,y0=127.2,39.2;prog=seg(T,0.2,tsep+0.4)
        child=(x0+0.1*prog,y0-1.5*prog*0.8);par=(x0-0.06*prog+0.05,y0-1.5*prog*0.8-0.05)
        sep=ease(seg(T,tsep,tsep+2.8))
        par=(par[0]+0.5*sep,par[1]-2.2*sep*0.7+0.0)
        cp=pr(*child);pp=pr(*par)
        if sep<0.98:
            thick=int(7*(1-sep)+1)*2;a=int(230*(1-seg(sep,0.8,1.0)));dd.line([cp,pp],fill=(255,190,100,a),width=thick)
        # intento de regreso nunca llega
        rr_=seg(T,tret-0.3,tret+2.3);back=pp
        if rr_>0:
            tgt=(back[0]+(cp[0]-back[0])*0.65*rr_,back[1]+(cp[1]-back[1])*0.65*rr_)
            dashed(img,[pp,tgt],(255,190,100,int(200*(1-seg(T,tret+1.8,tret+3.4)))),4,2,16,14)
        dot(img,cp,12,AMB,2,0,14);dot(img,pp,12,hexc('ff8a5a'),2,0,14)
        pill(img,(cp[0]+30*2,cp[1]),'hijo',2,22,alpha=eo(seg(T,0.6,1.2)),anchor='l');pill(img,(pp[0]-30*2,pp[1]),'padre',2,22,alpha=eo(seg(T,0.6,1.2)),anchor='r')
        return vig(img,i)
    render_scene(out,fr,d)
# ================= s9 · el armisticio =================
HARR='General W. K. Harrison, Jr., signs armistice ending 3-year Korean conflict. Genearl Harrison, left table, and North... - NARA - 520995.tif'
def s9(out,d):
    a0=75.5;tar=A_('El 27 de julio')-a0;tnp=A_('Un armisticio no')-a0;tdet=A_('Es un acuerdo')-a0
    hp=arch(HARR);ph=None
    if hp:
        ph=Image.open(hp).convert('RGB');ph=sepia(ph.resize((1100,int(1100*ph.height/ph.width)),Image.LANCZOS),0.9)
    def fr(t,i):
        T=t;bg=np.zeros((H,W,3),np.uint8);bg[:]=(14,12,10);img=Image.fromarray(bg).convert('RGBA');d_=ImageDraw.Draw(img)
        if ph:
            pa=ease(seg(T,tar-0.2,tar+1.0));sl=int(lerp(-60,0,pa));sh_=int(seg(T,tnp-0.2,tnp+1.0)*0)
            x0=80-int(520*ease(seg(T,tnp,tnp+1.4)));ph2=ph.copy();a=ph2.convert('RGBA')
            m=Image.new('L',a.size,int(255*pa));a.putalpha(m)
            drift=int(8*math.sin(T*0.4));img.alpha_composite(a,(x0+sl,160+drift))
            fade_text(img,(x0+sl,160+ph2.height+54),'Panmunjom · 27 de julio de 1953',pa,'b',24,SAND,'la',1,spacing=3)
        else:
            fade_text(img,(960,300),'27 DE JULIO DE 1953',eo(seg(T,tar,tar+0.8)),'h',92,CREAM,'ma',1,spacing=8)
        # panel
        p2=ease(seg(T,tnp,tnp+1.0))
        if p2>0:
            fade_text(img,(1180,300),'ARMISTICIO',p2,'h',66,CREAM,'la')
            fade_text(img,(1180,380),'Detiene los combates',p2,'b',32,SAND,'la',spacing=2)
            fade_text(img,(1180,500),'≠',p2,'h',120,RED[:3],'la')
            fade_text(img,(1180,660),'TRATADO DE PAZ',eo(seg(T,tnp+0.7,tnp+1.5)),'h',66,(150,150,150),'la')
            fade_text(img,(1180,740),'Termina la guerra legalmente',eo(seg(T,tnp+0.8,tnp+1.6)),'b',32,(130,130,130),'la',spacing=2)
        return post(img.convert('RGB'),i,1.5,0.35)
    render_scene(out,fr,d)
# ================= s10 · LDM vs paralelo 38 + franja =================
def s10(out,d):
    a0=90.8;tl=A_('cercana al paralelo')-a0;tf=A_('y creó una franja')-a0 if False else A_('franja de separación')-a0;tz=A_('La llamaron')-a0
    def fr(t,i):
        T=t;pr=Proj(127.4,38.15,175+10*seg(T,0,14),ss=2);img=base_map(pr)
        # franja DMZ
        band=ease(seg(T,tf,tf+1.2))
        if band>0:
            lay=Image.new('RGBA',img.size,(0,0,0,0));pts=[pr(*c) for c in MDL];ImageDraw.Draw(lay).line(pts,fill=(255,220,120,int(150*band)),width=int(26*2),joint='curve');img.alpha_composite(lay)
        dashed(img,[pr(118,38.0),pr(138,38.0)],(255,90,60,255),5,2,28,16,ease(seg(T,0.2,tl+0.4)))
        draw_mdl(img,pr,ease(seg(T,tl-0.6,tl+2.2)),(255,255,255,255),5)
        pill(img,pr(132.2,38.0),'Paralelo 38',2,26,alpha=eo(seg(T,0.8,1.5)),bg=(60,16,10,225),border=(255,90,60),anchor='m')
        pill(img,pr(129.6,38.9),'Línea de demarcación militar, 1953',2,26,alpha=eo(seg(T,tl+0.6,tl+1.4)),anchor='m')
        o=to_rgb(img,2).convert('RGBA')
        # esquema 4 km
        a=eo(seg(T,tf+0.3,tf+1.1))
        if a>0:
            lay=Image.new('RGBA',(W,H),(0,0,0,0));d_=ImageDraw.Draw(lay);x0,x1,y=1180,1780,870
            d_.rounded_rectangle([x0-40,y-120,x1+40,y+120],radius=16,fill=(16,12,10,int(220*a)))
            d_.rectangle([x0+160,y-70,x0+440,y+70],fill=(255,220,120,int(90*a)));d_.line([(x0+300,y-86),(x0+300,y+86)],fill=(255,255,255,int(255*a)),width=4)
            d_.line([(x0+160,y-86),(x0+160,y+86)],fill=(255,220,120,int(255*a)),width=3);d_.line([(x0+440,y-86),(x0+440,y+86)],fill=(255,220,120,int(255*a)),width=3)
            f=font('b',22);d_.text((x0+300,y-104),'LÍNEA DE DEMARCACIÓN',font=f,fill=(255,255,255,int(255*a)),anchor='mm')
            d_.text((x0+300,y+104),'≈ 4 km · zona desmilitarizada (esquema, sin escala)',font=font('b',20),fill=(226,210,176,int(255*a)),anchor='mm')
            d_.text((x0+90,y),'2 km',font=font('b',24),fill=(226,210,176,int(255*a)),anchor='mm');d_.text((x0+510,y),'2 km',font=font('b',24),fill=(226,210,176,int(255*a)),anchor='mm')
            o.alpha_composite(lay)
        return post(o.convert('RGB'),i)
    render_scene(out,fr,d)
# ================= s11 · FLOW_05 =================
def ov11(t,i):
    img=Image.new('RGBA',(W,H),(0,0,0,0));grad_bottom(img,240,150);tag_recreacion(img,t,0.3,3.0);lower(img,t,0.6,6.0,'Zona Desmilitarizada','Una de las fronteras más militarizadas del planeta');return img
# ================= s12 · firmas =================
def s12(out,d):
    a0=111.6;tn_=A_('Ni siquiera')-a0
    rnd=random.Random(3)
    def sig(seed,L):
        r=random.Random(seed);x=0;pts=[]
        for k in range(int(L)): x+=r.uniform(4,11);pts.append((x,r.uniform(-22,22)*math.sin(k*0.7)+r.uniform(-4,4)))
        return pts
    sigs=[sig(1,34),sig(5,40),sig(9,30)]
    names=[('Comando de las Naciones Unidas','Gen. Mark W. Clark · EE. UU.'),('Ejército Popular de Corea','Kim Il-sung · Norte'),('Voluntarios del Pueblo Chino','Peng Dehuai · China')]
    def fr(t,i):
        T=t;img=Image.new('RGBA',(W,H),(236,226,200,255));d_=ImageDraw.Draw(img)
        # papel
        arr=np.asarray(img).astype(np.float32);arr+=np.random.default_rng(5).normal(0,2.2,arr.shape[:2])[...,None];img=Image.fromarray(np.clip(arr,0,255).astype(np.uint8)).convert('RGBA');d_=ImageDraw.Draw(img)
        d_.text((960,150),'ACUERDO DE ARMISTICIO · 27 DE JULIO DE 1953',font=font('h',44),fill=(36,26,14,255),anchor='mm')
        d_.line([(260,205),(1660,205)],fill=(36,26,14,200),width=3)
        cols=[(420,'Comando de la ONU'),(960,'Ejército Popular'),(1500,'Voluntarios chinos')]
        for k,(x,_) in enumerate(cols):
            u=ease(seg(T,0.4+k*1.3,1.8+k*1.3));s=sigs[k]
            if u>0:
                part=s[:max(2,int(len(s)*u))];pts=[(x-170+p[0]*0.9,540+p[1]) for p in part]
                d_.line(pts,fill=(20,30,90,255),width=5,joint='curve')
            d_.line([(x-190,590),(x+190,590)],fill=(36,26,14,255),width=2)
            d_.text((x,640),names[k][0],font=font('h',28),fill=(36,26,14,255),anchor='mm');d_.text((x,682),names[k][1],font=font('b',22),fill=(86,66,40,255),anchor='mm')
        # cuarta firma ausente
        a=eo(seg(T,tn_,tn_+1.0))
        if a>0:
            lay=Image.new('RGBA',(W,H),(0,0,0,0));l=ImageDraw.Draw(lay)
            for x in range(700,1220,22): l.line([(x,880),(x+12,880)],fill=(150,40,24,int(255*a)),width=4)
            l.text((960,930),'República de Corea',font=font('h',34),fill=(150,40,24,int(255*a)),anchor='mm');l.text((960,974),'no firmó',font=font('b',26),fill=(150,40,24,int(255*a)),anchor='mm')
            l.line([(925,785),(995,855)],fill=(150,40,24,int(255*a)),width=12);l.line([(995,785),(925,855)],fill=(150,40,24,int(255*a)),width=12);img.alpha_composite(lay)
        return post(img.convert('RGB'),i,1.2,0.28)
    render_scene(out,fr,d)
# ================= s13 · sin tratado de paz =================
def s13(out,d):
    def fr(t,i):
        T=t;pr=Proj(127.4,38.2,88-6*seg(T,0,6),ss=2);img=base_map(pr);draw_mdl(img,pr,1.0,(255,255,255,220),4)
        lay=Image.new('RGBA',img.size,(0,0,0,0));red_zone(lay,pr,1,True,60);red_zone(lay,pr,1,False,60);img.alpha_composite(lay)
        o=to_rgb(img,2).convert('RGBA');yr=1953+73*ease(seg(T,0.2,4.2))
        fade_text(o,(96,110),str(int(round(yr))),eo(seg(T,0.1,0.6)),'h',120,CREAM,'la',1,spacing=4)
        fade_text(o,(96,236),'sin tratado de paz',eo(seg(T,1.5,2.3)),'b',32,SAND,'la',1,spacing=6)
        return post(o.convert('RGB'),i)
    render_scene(out,fr,d)
# ================= s14 · órbita =================
def s14(out,d):
    rnd=random.Random(2);stars=[(rnd.random()*W,rnd.random()*H,rnd.random()) for _ in range(260)]
    def fr(t,i):
        T=t;z=ease(seg(T,0,9.5));ppd=lerp(95,3.4,z**0.55);clon=lerp(127.5,127.5,z);clat=lerp(37.5,24,z)
        R=lerp(4000,430,ease(seg(T,2.0,10.5)))
        pr=Proj(clon,clat,ppd,ss=2);land=(40,52,64,255)
        hi={n:land for n in geo.names()};hi['North Korea']=(40,52,64,255);hi['South Korea']=(40,52,64,255)
        img=new((4,8,16,255),2);d_=ImageDraw.Draw(img)
        img2=world(pr,hi,base=land,line=(80,98,116,255),dec=8 if ppd<30 else 3) if ppd<60 else base_map(pr,theme=dict(PARCH,ocean=(4,8,16,255),land=(20,26,30,255),nei=(20,26,30,255),ink=(40,52,64,255)))
        # esfera
        cx,cy=W,H;mask=Image.new('L',img.size,0);md=ImageDraw.Draw(mask);md.ellipse([cx-R*2*0.5*1.0*1,cy-R*2*0.5*1.0*1,cx+R*2*0.5,cy+R*2*0.5],fill=255) if False else None
        mk=Image.new('L',img.size,0);ImageDraw.Draw(mk).ellipse([W-R*2,H-R*2+int(80*2*z),W+R*2,H+R*2+int(80*2*z)],fill=255) if R<3500 else mk.paste(255,(0,0,img.width,img.height))
        img=Image.composite(img2,img,mk)
        o=to_rgb(img,2).convert('RGBA');dd=ImageDraw.Draw(o)
        for x,y,r in stars:
            a=int(255*r*seg(T,3.0,8.0));dd.point((x,y),fill=(255,255,255,a)) if r>0.5 else dd.ellipse([x-1,y-1,x+1,y+1],fill=(255,255,255,a))
        if R<2800:
            lay=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(lay).ellipse([W/2-R,H/2-R+int(40*z),W/2+R,H/2+R+int(40*z)],outline=(110,170,255,int(160*seg(T,5,10))),width=3);o.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6)))
        return post(o.convert('RGB'),i,1.2,0.3)
    render_scene(out,fr,d)
SCENES=[
 Scene('s1',0,14.5,s1,0.4,lambda t,i:(lambda im:(chapter_tag(im,t,2,'Dos Estados, una guerra',0.4,4.2),im)[1])(Image.new('RGBA',(W,H),(0,0,0,0)))),
 Scene('s2',14.5,18.4,s2,0.4),Scene('s3',18.4,25.7,s3,0.4),Scene('s4',25.7,33.2,s4,0.4),Scene('s5',33.2,43.2,s5,0.5),
 Scene('s6',43.2,54.9,s6,0.5),
 Scene('s7',54.9,63.9,flow(4,0.2,z=(1.0,1.10),px=(0.5,0.55),py=(0.5,0.5),grade='cold',speed=0.88),0.6,ov7),
 Scene('s8',63.9,75.5,s8,0.6),Scene('s9',75.5,90.8,s9,0.5),Scene('s10',90.8,104.9,s10,0.5),
 Scene('s11',104.9,111.6,flow(5,0.4,z=(1.0,1.08),px=(0.2,0.6),py=(0.55,0.5),grade='cold'),0.5,ov11),
 Scene('s12',111.6,119.3,s12,0.5),Scene('s13',119.3,124.3,s13,0.5),Scene('s14',124.3,136.28,s14,0.5)]
if __name__=='__main__':
    import time;t=time.time()
    build_chapter('c2',SCENES,ROOT+'work/c2_video.mp4',final_tail=1.2)
    print('c2 listo',time.time()-t)
