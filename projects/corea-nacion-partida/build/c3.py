from common import *
from words import wt
from cards import *
import icons,random
CH=3
def A_(p,k=0): return wt(CH,p,k)
NASA=ARC+'NASA_ISS038-E-038300.jpg'
CRE=(244,234,208)
BG=(12,12,14)
def paper_bg(): return Image.new('RGBA',(W,H),BG+(255,))
def kenburns(im,T,dur,z0,z1,fx0,fy0,fx1,fy1,w=W,h=H):
    """recorte de im (PIL RGB mayor que w×h) con zoom y paneo; devuelve w×h"""
    u=ease(T/dur);z=lerp(z0,z1,u);cw=im.width/z;ch=cw*h/w
    if ch>im.height/1.0001*1.0: ch=im.height;cw=ch*w/h
    cx=lerp(fx0,fx1,u)*im.width;cy=lerp(fy0,fy1,u)*im.height
    x0=min(max(cx-cw/2,0),im.width-cw);y0=min(max(cy-ch/2,0),im.height-ch)
    return im.crop((int(x0),int(y0),int(x0+cw),int(y0+ch))).resize((w,h),Image.LANCZOS)
# ---------------- s1 · posguerra empobrecido ----------------
REF='KoreanWarRefugees.jpg'
def s1(out,d):
    p=arch(REF);im=Image.open(p).convert('RGB') if p else None
    if im: im=sepia(im,0.85)
    def fr(t,i):
        T=t
        if im:
            f=kenburns(im,T,d,1.0,1.18,0.5,0.5,0.45,0.55).convert('RGBA')
        else:
            f=Image.new('RGBA',(W,H),(30,26,22,255))
        o=f;grad_bottom(o,260,170)
        fade_text(o,(96,1004),'Corea del Sur, década de 1950',eo(seg(T,0.8,1.5))*(1-seg(T,9.0,10.0)),'h',46,CREAM,'ls')
        fade_text(o,(96,1048),'EMPOBRECIDA · DEVASTADA · DEPENDIENTE DE LA AYUDA INTERNACIONAL',eo(seg(T,1.6,2.4))*(1-seg(T,9.0,10.0)),'b',22,SAND,'ls',spacing=4)
        return post(o.convert('RGB'),i,2.0,0.4)
    render_scene(out,fr,d)
# ---------------- s2 · trayectorias (ilustrativo) ----------------
def s2(out,d):
    a0=11.3;tdiff=A_('La diferencia económica')-a0;tchg=A_('Pero durante las décadas')-a0
    X0,X1,Y0,Y1=300,1620,860,300
    def curve(kind,u):
        # u∈[0,1] tiempo 1953→hoy. ilustrativo (sin escala)
        if kind=='N': return 0.42+0.10*math.sin(u*3.0)*0.2+0.30*u*(1-0.4*u)-0.0*u+0.04*math.sin(u*9)*u
        return 0.20+0.80*(u**1.6)+0.02*math.sin(u*11)*u
    def fr(t,i):
        T=t;img=Image.new('RGBA',(W,H),BG+(255,));dd=ImageDraw.Draw(img)
        # ejes
        ax=eo(seg(T,0.2,1.0));dd.line([(X0,Y0),(X1,Y0)],fill=(230,220,190,int(150*ax)),width=2);dd.line([(X0,Y0),(X0,Y1)],fill=(230,220,190,int(150*ax)),width=2)
        fade_text(img,(X0,Y0+54),'1953',ax,'b',26,SAND,'la');fade_text(img,(X1,Y0+54),'hoy',ax,'b',26,SAND,'ra')
        fade_text(img,(X0-24,Y1),'desarrollo económico',ax,'b',22,SAND,'ra',spacing=2)
        gp=ease(seg(T,0.6,tchg+3.5))
        # divergencia: antes de tchg ambas cercanas
        for kind,col in (('N',RED),('S',BLU)):
            pts=[]
            n=140
            for k in range(int(n*gp)+1):
                u=k/n
                if kind=='S': v=curve('S',u)
                else: v=curve('N',u)
                # antes del cambio, ambas se mantienen cerca
                pts.append((X0+(X1-X0)*u,Y0-(Y0-Y1)*v*0.9))
            if len(pts)>1:
                lay=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(lay).line(pts,fill=col[:3]+(255,),width=7,joint='curve');glow(img,lay,10,1.2)
                ex,ey=pts[-1];dot(img,(ex,ey),9,col,1,0,10)
        a1=eo(seg(T,1.0,1.8));a2=eo(seg(T,1.6,2.4))
        pill(img,(X0+40,Y1+20),'Norte · base industrial heredada · ayuda de países socialistas',1,24,alpha=a1,anchor='l',bg=(70,16,10,225),border=(255,90,60))
        pill(img,(X0+40,Y1+80),'Sur · devastado · ayuda internacional',1,24,alpha=a2,anchor='l',bg=(10,30,70,225),border=(74,163,255))
        fade_text(img,(960,980),'Ilustración conceptual, no a escala',eo(seg(T,0.6,1.4)),'b',20,(150,140,120),'ma',spacing=3)
        return post(img.convert('RGB'),i,1.6,0.3)
    render_scene(out,fr,d)
# ---------------- s3 · cómo cambió el Sur ----------------
HYU='Hyundai Heavy Industries Ulsan Shipyard from Jujeon Beacon Mound - 2023-07-24.jpg'
def s3(out,d):
    a0=29.2;ted=A_('Corea del Sur impulsó')-a0;tprod=A_('Empresas que comenzaron')-a0;tmund=A_('tecnologías utilizadas')-a0
    p=arch(HYU);ph=Image.open(p).convert('RGB') if p else None
    def fr(t,i):
        T=t;img=Image.new('RGBA',(W,H),BG+(255,));dd=ImageDraw.Draw(img)
        # tres pilares
        items=[('Educación',icons.book),('Exportaciones',icons.container),('Industrialización',icons.factory)]
        u1=1-eo(seg(T,tprod-0.4,tprod+0.6))
        for k,(nm,fn) in enumerate(items):
            a=eo(seg(T,ted+0.1+k*0.55,ted+0.8+k*0.55))*u1
            if a>0:
                cx=420+k*540;cy=500+int((1-eo(seg(T,ted+0.1+k*0.55,ted+0.8+k*0.55)))*40)
                fn(dd,cx,cy,110,(244,234,208),a,6);fade_text(img,(cx,cy+130),nm.upper(),a,'h',30,CRE,'ma',1,spacing=6)
        # escalera de productos
        prods=[('Productos sencillos',icons.container),('Barcos',icons.ship),('Automóviles',icons.car),('Electrónica',icons.chip)]
        for k,(nm,fn) in enumerate(prods):
            a=eo(seg(T,tprod+0.1+k*0.9,tprod+0.8+k*0.9))*(1-eo(seg(T,tmund-0.3,tmund+0.5)))
            if a>0:
                cx=330+k*420;cy=620-k*70
                fn(dd,cx,cy,96,(255,206,130),a,6);fade_text(img,(cx,cy+120),nm,a,'h',30,CRE,'ma')
                if k<3:
                    dd.line([(cx+120,cy-10),(cx+300,cy-70)],fill=(255,206,130,int(190*a)),width=4)
        # mundo
        ag=eo(seg(T,tmund,tmund+0.8))*(1-eo(seg(T,tmund+3.0,tmund+3.8)))
        if ag>0:
            icons.globe(dd,960,330,120,(120,190,255),ag,5);fade_text(img,(960,500),'tecnologías utilizadas en todo el mundo',ag,'h',34,CRE,'ma')
        # foto final
        if ph:
            pa=eo(seg(T,tmund+3.2,tmund+4.4))
            if pa>0:
                f=kenburns(ph,T-tmund-3.2,6,1.0,1.1,0.5,0.5,0.55,0.5).convert('RGBA');m=Image.new('L',f.size,int(255*pa));f.putalpha(m);img.alpha_composite(f)
                grad_bottom(img,220,int(150*pa));fade_text(img,(96,1010),'Astillero de Ulsan · hoy',pa,'h',40,CRE,'ls')
        return post(img.convert('RGB'),i,1.5,0.3)
    render_scene(out,fr,d)
# ---------------- s4 · crecimiento + autoritarismo + 1987 ----------------
P87='고 이한열 추모 군중.jpg'
def s4(out,d):
    a0=45.9;tau=A_('convivió durante años')-a0;t87=A_('elecciones presidenciales')-a0;tdem=A_('avanzar hacia una democracia')-a0
    p=arch(P87);ph=Image.open(p).convert('RGB') if p else None
    if ph: ph=sepia(ph,0.8)
    def fr(t,i):
        T=t;img=Image.new('RGBA',(W,H),BG+(255,));dd=ImageDraw.Draw(img)
        X0,X1=240,1680
        # barra autoritarismo
        gp=ease(seg(T,0.3,t87+0.2))
        pts=[(X0+(X1-X0)*(k/100)*gp,520-(k/100)*gp*260-18*math.sin(k/6.0)) for k in range(int(100*gp)+1)]
        if len(pts)>1:
            lay=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(lay).line(pts,fill=BLU[:3]+(255,),width=7,joint='curve');glow(img,lay,10,1.2)
        fade_text(img,(X0,300),'CRECIMIENTO ECONÓMICO',eo(seg(T,0.4,1.2)),'h',32,(150,200,255),'la',1,spacing=5)
        ba=eo(seg(T,tau,tau+1.0));bw=ba*(X1-X0)*ease(seg(T,tau,t87+0.2))
        if ba>0:
            dd.rounded_rectangle([X0,720,X0+max(10,bw),780],radius=8,fill=(150,40,30,int(230*ba)))
            fade_text(img,(X0,812),'GOBIERNOS AUTORITARIOS · REPRESIÓN POLÍTICA',ba,'h',28,(255,150,130),'la',1,spacing=4)
        # movilización social: pulsos
        mv=ease(seg(T,tau+1.5,t87-0.2))
        if mv>0:
            for k in range(5):
                x=X0+(X1-X0)*(0.35+0.12*k)*1.0;ph_=(T*1.2+k*0.2)%1;r=(14+60*ph_)
                dd.ellipse([x-r,610-r*0.6,x+r,610+r*0.6],outline=(255,206,130,int(200*(1-ph_)*mv)),width=3)
            fade_text(img,(960,900),'movilización social',mv,'b',30,SAND,'ma',1,spacing=6)
        # 1987 + urna
        a87=eo(seg(T,t87,t87+0.8))
        if a87>0:
            fade_text(img,(1680,170),'1987',a87,'h',130,CRE,'ra');fade_text(img,(1680,318),'primeras elecciones presidenciales directas',a87,'b',26,SAND,'ra',1,spacing=3)
            icons.ballot(dd,1380,230,80,(255,206,130),a87,6)
        if ph:
            pa=eo(seg(T,t87+1.8,t87+3.0))
            if pa>0:
                f=kenburns(ph,T-t87-1.8,8,1.0,1.1,0.5,0.5,0.52,0.5);ov=f.convert('RGBA');m=Image.new('L',ov.size,int(255*pa));ov.putalpha(m);img.alpha_composite(ov)
                grad_bottom(img,220,int(150*pa));fade_text(img,(96,1010),'Seúl, 1987 · Movilización ciudadana por la democracia',pa,'h',40,CRE,'ls')
                fade_text(img,(96,1052),'CIUDADANOS EXIGEN ELECCIONES DIRECTAS Y DEMOCRACIA',pa,'b',22,SAND,'ls',spacing=4)
        return post(img.convert('RGB'),i,1.5,0.3)
    render_scene(out,fr,d)
# ---------------- s5 · Norte centralizado ----------------
KIM='Kim Il-sung young.jpg';PYS='Kim Il-sung Square - 02.jpg'
PROV=[(125.5,40.4),(126.2,41.2),(127.5,40.9),(128.4,41.2),(129.3,41.6),(127.2,39.7),(128.3,39.3),(126.9,38.5),(125.2,38.1),(129.0,40.1)]
def s5(out,d):
    a0=62.9;tk=A_('Kim Il-sung consolidó')-a0;tcu=A_('acompañado de un')-a0;taut=A_('El gobierno promovió')-a0;tdep=A_('aunque su economía')-a0
    kp=arch(KIM);card=portrait_card(kp,'Kim Il-sung','Líder de Corea del Norte',None,380) if kp else None
    def fr(t,i):
        T=t;pr=Proj(127.0,40.0,128,ss=2);img=base_map(pr,theme=dict(PARCH,land=(140,126,98,255),nei=(104,94,72,255),ocean=(8,12,22,255)))
        lay=Image.new('RGBA',img.size,(0,0,0,0));fill_geom(lay,pr,maps.zone(True,38.0).intersection(maps.country_geom('North Korea')),(255,90,60,60),None,1,2);img.alpha_composite(lay)
        P=pr(125.75,39.02)
        for k,(x,y) in enumerate(PROV):
            u=ease(seg(T,tk+0.4+k*0.18,tk+1.4+k*0.18))
            if u>0:
                q=pr(x,y);lay=Image.new('RGBA',img.size,(0,0,0,0));ImageDraw.Draw(lay).line([P,(P[0]+(q[0]-P[0])*u,P[1]+(q[1]-P[1])*u)],fill=(255,150,110,220),width=4*2);glow(img,lay,6*2,1.1)
        dot(img,P,13,RED,2,3*math.sin(T*5),20);pill(img,(P[0]-30*2,P[1]),'Pionyang',2,24,anchor='r',alpha=eo(seg(T,tk,tk+0.8)))
        # apoyo exterior
        ex=eo(seg(T,tdep-0.5,tdep+2.0))
        arrow(img,pr,[(121.5,42.2),(123.0,41.4),(124.6,40.4)],ex,(255,206,130,255),8,2,28)
        arrow(img,pr,[(133.5,43.8),(131.5,42.4),(129.5,41.0)],ex,(255,206,130,255),8,2,28)
        pill(img,pr(120.6,40.2),'apoyo de otros países',2,22,alpha=eo(seg(T,tdep,tdep+0.8)),anchor='m',bg=(30,20,10,225))
        o=to_rgb(img,2).convert('RGBA')
        if card: blit_card(o,card,1650,520,seg(T,tcu,tcu+1.2),3,90,60)
        a=eo(seg(T,taut,taut+1.0))
        fade_text(o,(96,100),'SISTEMA CENTRALIZADO',eo(seg(T,tk,tk+0.8)),'h',44,CRE,'la',1,spacing=5)
        fade_text(o,(96,162),'culto a la personalidad',eo(seg(T,tcu,tcu+0.8)),'b',26,SAND,'la',1,spacing=5)
        fade_text(o,(96,200),'AUTOSUFICIENCIA COMO PRINCIPIO IDEOLÓGICO',a,'b',26,(255,170,140),'la',1,spacing=4)
        return post(o.convert('RGB'),i)
    render_scene(out,fr,d)
# ---------------- s6 · 1991 y hambruna ----------------
def s6(out,d):
    a0=79.5;t91=A_('Cuando la Unión Soviética')-a0;tdis=A_('desapareció en 1991',0)-a0 if False else A_('una parte importante')-a0;thun=A_('Durante los años 90')-a0
    tcau=[A_('la combinación')-a0,A_('decisiones gubernamentales')-a0,A_('dificultades agrícolas')-a0];tham=A_('desembocó en una')-a0
    def fr(t,i):
        T=t;pr=Proj(127.0,40.0,128,ss=2);k=ease(seg(T,thun-0.5,tham+3.0))
        img=base_map(pr,theme=dict(PARCH,land=(int(140-80*k),int(126-70*k),int(98-60*k),255),nei=(104,94,72,255),ocean=(8,12,22,255)))
        # apoyo que se desvanece
        sup=1-ease(seg(T,tdis-0.2,tdis+2.2))
        for pts,off in (([(121.5,42.2),(123.0,41.4),(124.6,40.4)],0),([(133.5,43.8),(131.5,42.4),(129.5,41.0)],1)):
            arrow(img,pr,pts,1.0,(255,206,130,255),max(1,8*sup),2,28*max(sup,0.2),alpha=max(sup,0.0)) if sup>0.02 else None
        o=to_rgb(img,2).convert('RGBA')
        yr=int(round(1991));fade_text(o,(96,110),'1991',eo(seg(T,t91,t91+0.8)),'h',120,CRE,'la',1,spacing=4)
        fade_text(o,(96,236),'desaparece la Unión Soviética',eo(seg(T,t91+0.3,t91+1.1)),'b',30,SAND,'la',1,spacing=4)
        fade_text(o,(96,282),'y una parte importante del respaldo con ella',eo(seg(T,tdis,tdis+0.8)),'b',26,(255,200,140),'la',1,spacing=3)
        for j,(txt,tt) in enumerate((('problemas económicos',tcau[0]),('decisiones gubernamentales',tcau[1]),('dificultades agrícolas',tcau[2]))):
            a=eo(seg(T,tt,tt+0.7));pill(o,(1100,520+j*70),txt,1,28,alpha=a,anchor='l',bg=(40,20,16,225),border=(255,120,90))
        fade_text(o,(1100,760),'HAMBRUNA DEVASTADORA · años 90',eo(seg(T,tham,tham+0.9)),'h',44,(255,150,130),'la',1,spacing=3)
        return post(o.convert('RGB'),i)
    render_scene(out,fr,d)
# ---------------- s7 · magnitud incierta ----------------
def s7(out,d):
    def fr(t,i):
        T=t;pr=Proj(127.0,40.0,138,ss=2);img=base_map(pr,theme=dict(PARCH,land=(60,56,50,255),nei=(50,46,40,255),ocean=(8,12,22,255)))
        o=to_rgb(img,2).convert('RGBA');lay=Image.new('RGBA',(W,H),(0,0,0,0))
        rnd=np.random.default_rng(int(T*3));fog=Image.fromarray((rnd.random((54,96))*255).astype(np.uint8)).resize((W,H),Image.BICUBIC).filter(ImageFilter.GaussianBlur(40))
        m=fog.point(lambda v:int(max(0,v-90)*1.1*eo(seg(T,0.3,2.0))));o.alpha_composite(Image.merge('RGBA',(Image.new('L',(W,H),150),Image.new('L',(W,H),150),Image.new('L',(W,H),155),m)))
        a=eo(seg(T,1.0,2.0));fade_text(o,(960,520),'?',a*0.9,'h',300,CRE,'mm',1)
        fade_text(o,(960,760),'La magnitud exacta sigue siendo difícil de establecer',eo(seg(T,2.0,3.0)),'h',38,CRE,'ma')
        return post(o.convert('RGB'),i)
    render_scene(out,fr,d)
# ---------------- s8 · pantalla dividida Sur/Norte ----------------
SEO='Seoul Skyline Night 2018.jpg';PYO='Kim Il-sung Square - 05.jpg'
def s8(out,d):
    a0=104.5;tsu=A_('Mientras Corea del Sur')-a0;tno=A_('Corea del Norte desarrollaba')-a0;tun=A_('Incluso acceder')-a0
    sp=arch(SEO);pp=arch(PYO)
    S=Image.open(sp).convert('RGB') if sp else Image.new('RGB',(2000,1200),(14,18,34))
    N=sepia(Image.open(pp).convert('RGB'),0.25) if pp else Image.new('RGB',(2000,1200),(24,20,18))
    if sp and S.height>S.width: S=S.crop((0,int(S.height*0.28),S.width,int(S.height*0.28)+int(S.width*0.62)))
    def fr(t,i):
        T=t;img=Image.new('RGBA',(W,H),BG+(255,))
        div=int(lerp(960,960,0))
        l=kenburns(S,T,d,1.0,1.12,0.5,0.5,0.55,0.5,960,1080).convert('RGBA');r=kenburns(N,T,d,1.0,1.08,0.5,0.5,0.45,0.5,960,1080).convert('RGBA')
        # tinte
        l.alpha_composite(Image.new('RGBA',l.size,(10,30,70,40)));r.alpha_composite(Image.new('RGBA',r.size,(40,12,8,90)))
        img.alpha_composite(l,(0,0));img.alpha_composite(r,(960,0))
        dd=ImageDraw.Draw(img);dd.rectangle([958,0,962,H],fill=(255,240,210,255))
        # sur: conexiones y cultura
        a=eo(seg(T,tsu,tsu+0.8))
        if a>0:
            for k,(fn,nm) in enumerate(((icons.globe,'mercados internacionales'),(icons.note,'música'),(icons.chip,'tecnología'))):
                cx=160+k*270;fn(dd,cx,780,70,(150,200,255),a*eo(seg(T,tsu+0.2+k*0.5,tsu+0.9+k*0.5)),5);fade_text(img,(cx,860),nm,a*eo(seg(T,tsu+0.4+k*0.5,tsu+1.1+k*0.5)),'b',22,CRE,'ma',1,spacing=2)
        b=eo(seg(T,tno,tno+0.8))
        if b>0:
            icons.lock(dd,1440,700,90,(255,160,130),b,6)
            fade_text(img,(1440,830),'control estricto de la información',b,'h',28,CRE,'ma');fade_text(img,(1440,874),'y de la movilidad de sus habitantes',b*eo(seg(T,tno+0.6,tno+1.4)),'b',24,SAND,'ma')
        fade_text(img,(480,120),'SUR',eo(seg(T,0.3,1.0)),'h',54,CRE,'ma',1,spacing=12);fade_text(img,(1440,120),'NORTE',eo(seg(T,0.3,1.0)),'h',54,CRE,'ma',1,spacing=12)
        c=eo(seg(T,tun,tun+0.8))
        if c>0:
            dd.rounded_rectangle([1030,930,1890,1020],radius=14,fill=(16,10,8,int(220*c)))
            fade_text(img,(1460,976),'Acceder a contenidos extranjeros puede tener consecuencias graves',c,'b',24,CRE,'mm',1,shadow=False)
            fade_text(img,(1860,1048),'Fuente: investigaciones de la ONU',c*0.8,'b',18,SAND,'ra',1,shadow=False)
        return post(img.convert('RGB'),i,1.8,0.34)
    render_scene(out,fr,d)
# ---------------- s9 · cuenta atrás hacia la foto: órbita ----------------
def s9(out,d):
    rnd=random.Random(5);stars=[(rnd.random()*W,rnd.random()*H,rnd.random()) for _ in range(380)]
    ph=Image.open(NASA).convert('RGB')
    def fr(t,i):
        T=t;img=Image.new('RGBA',(W,H),(2,4,10,255));dd=ImageDraw.Draw(img)
        for x,y,r in stars:
            a=int(255*(0.35+0.65*r)*eo(seg(T,0.3,2.0)));dd.ellipse([x-1,y-1,x+1,y+1],fill=(255,255,255,a))
        # limbo terrestre ascendente (halo verde de la atmósfera)
        rise=ease(seg(T,0.5,d-1.2));R=2600;cy=lerp(1180,740,rise)+R
        lay=Image.new('RGBA',(W,H),(0,0,0,0));l=ImageDraw.Draw(lay)
        for k in range(26):
            r=R+k*5;l.ellipse([W/2-r,cy-r,W/2+r,cy+r],outline=(110,200,120,int(7*(26-k))),width=5)
        lay=lay.filter(ImageFilter.GaussianBlur(5));img.alpha_composite(lay)
        dd=ImageDraw.Draw(img);dd.ellipse([W/2-R,cy-R,W/2+R,cy+R],fill=(3,6,10,255))
        # primera luz: Seúl, muy tenue, hacia el final
        fl=eo(seg(T,d-2.2,d-0.4))
        if fl>0:
            lay=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(lay).ellipse([1250,900,1330,950],fill=(255,220,170,int(255*fl)));glow(img,lay,40,2.0)
        a=eo(seg(T,1.0,1.8))*(1-seg(T,d-0.8,d-0.2))
        fade_text(img,(96,980),'30 de enero de 2014',a,'h',52,CRE,'ls');fade_text(img,(96,1030),'ESTACIÓN ESPACIAL INTERNACIONAL · EXPEDICIÓN 38',a,'b',22,SAND,'ls',spacing=5)
        return post(img.convert('RGB'),i,1.4,0.3)
    render_scene(out,fr,d)
# ---------------- s10 · la foto de la NASA ----------------
def s10(out,d):
    a0=144.6;ts=A_('Al sur')-a0;tn=A_('Al norte')-a0;tp=A_('algunos puntos')-a0
    ph=Image.open(NASA).convert('RGB');ph=ph.resize((int(1440*1.4),int(960*1.4)),Image.LANCZOS)
    def fr(t,i):
        T=t;k=ease(seg(T,0,d))
        # arranque en el Sur (abajo-derecha) y paneo al Norte
        u=ease(seg(T,tn-0.6,tn+2.2))
        f=kenburns(ph,T,d,lerp(1.6,1.0,seg(T,0,tn+3)),1.0,lerp(0.72,0.5,u),lerp(0.62,0.50,u),0.5,0.5).convert('RGBA') if False else None
        z=lerp(1.9,1.0,ease(seg(T,0,tn+3.0)));cx=lerp(0.70,0.50,u);cy=lerp(0.66,0.50,u)
        cw=ph.width/z;ch=cw*9/16;x0=min(max(cx*ph.width-cw/2,0),ph.width-cw);y0=min(max(cy*ph.height-ch/2,0),ph.height-ch)
        f=ph.crop((int(x0),int(y0),int(x0+cw),int(y0+ch))).resize((W,H),Image.LANCZOS).convert('RGBA')
        sx=W/cw;m=lambda px,py:((px*1.4-x0)*sx,(py*1.4-y0)*sx)
        o=f;fade=eo(seg(T,0,0.8));o.alpha_composite(Image.new('RGBA',(W,H),(0,0,0,int(255*(1-fade)))))
        dd=ImageDraw.Draw(o)
        # anotaciones
        sa=eo(seg(T,ts+0.2,ts+1.0))*(1-seg(T,tn+0.3,tn+1.2))
        if sa>0:
            p=m(920,595);r=150*sx/1.0
            dd.ellipse([p[0]-r,p[1]-r,p[0]+r,p[1]+r],outline=(255,230,170,int(200*sa)),width=3)
            fade_text(o,(p[0]-r-24,p[1]-60),'SUR',sa,'h',44,CRE,'ra',1,spacing=10);fade_text(o,(p[0]-r-24,p[1]-12),'red de ciudades iluminadas',sa,'b',26,SAND,'ra',1,spacing=2)
        na=eo(seg(T,tn+0.8,tn+1.6))
        if na>0:
            p=m(800,420);r=170*sx
            dd.ellipse([p[0]-r,p[1]-r*0.7,p[0]+r,p[1]+r*0.7],outline=(255,255,255,int(150*na)),width=3)
            fade_text(o,(p[0],p[1]-r*0.7-52),'NORTE',na,'h',44,CRE,'ma',1,spacing=10);fade_text(o,(p[0],p[1]-r*0.7-6),'grandes áreas oscuras',na,'b',26,SAND,'ma',1,spacing=2)
        pa=eo(seg(T,tp,tp+0.8))
        if pa>0:
            p=m(712,497);dd.ellipse([p[0]-34,p[1]-34,p[0]+34,p[1]+34],outline=(255,236,190,int(240*pa)),width=3)
            fade_text(o,(p[0]-50,p[1]+34),'Pionyang',pa,'h',30,CRE,'ra',1)
        fade_text(o,(W-96,H-70),'NASA · Expedición 38 · ISS038-E-38300',eo(seg(T,1.0,2.0)),'b',20,SAND,'ra',1,spacing=3)
        return post(o.convert('RGB'),i,1.0,0.25)
    render_scene(out,fr,d)
# ---------------- s11 · aclaración ----------------
def s11(out,d):
    a0=154.8;ta=A_('La fotografía no significa')-a0;tb=A_('ni que toda')-a0;tc=A_('pero revela')-a0
    ph=Image.open(NASA).convert('RGB');ph=ph.resize((int(1440*1.4),int(960*1.4)),Image.LANCZOS)
    def fr(t,i):
        T=t;f=kenburns(ph,T,d,1.0,1.1,0.5,0.5,0.5,0.55).convert('RGBA');f.alpha_composite(Image.new('RGBA',(W,H),(0,0,0,150)))
        fade_text(f,(960,400),'La fotografía no significa',eo(seg(T,0.2,1.0))*(1-seg(T,d-0.6,d)),'h',54,CRE,'ma')
        fade_text(f,(960,500),'que allí no exista actividad económica',eo(seg(T,ta+0.9,ta+1.7))*(1-seg(T,d-0.6,d)),'b',38,SAND,'ma',1,spacing=1)
        fade_text(f,(960,590),'ni que toda su población viva en las mismas condiciones',eo(seg(T,tb,tb+0.8))*(1-seg(T,d-0.6,d)),'b',38,SAND,'ma',1,spacing=1)
        fade_text(f,(960,720),'revela un contraste extraordinario',eo(seg(T,tc,tc+0.8)),'h',46,(255,220,160),'ma');fade_text(f,(960,780),'en el acceso y uso de la iluminación eléctrica',eo(seg(T,tc+0.4,tc+1.2)),'b',32,SAND,'ma')
        return post(f.convert('RGB'),i,1.0,0.3)
    render_scene(out,fr,d)
# ---------------- s12 · una misma península ----------------
def s12(out,d):
    a0=167.4;t1=A_('Una misma península')-a0;t2=A_('Una historia compartida')-a0;t3=A_('Dos trayectorias')-a0
    ph=Image.open(NASA).convert('RGB');ph=ph.resize((int(1440*1.4),int(960*1.4)),Image.LANCZOS)
    def fr(t,i):
        T=t;f=kenburns(ph,T,d,1.1,1.2,0.5,0.52,0.56,0.58).convert('RGBA');f.alpha_composite(Image.new('RGBA',(W,H),(0,0,0,110)))
        for k,(txt,tt,sz) in enumerate((('Una misma península.',t1,70),('Una historia compartida.',t2,70),('Dos trayectorias completamente diferentes.',t3,70))):
            fade_text(f,(960,380+k*110),txt,eo(seg(T,tt,tt+0.7)),'h',sz if k<2 else 62,CRE if k<2 else (255,220,160),'ma')
        return post(f.convert('RGB'),i,1.0,0.3)
    render_scene(out,fr,d)
# ---------------- s13 · detrás de esa oscuridad ----------------
def s13(out,d):
    ph=Image.open(NASA).convert('RGB');ph=ph.resize((int(1440*1.4),int(960*1.4)),Image.LANCZOS)
    def fr(t,i):
        T=t;z=lerp(1.2,2.2,ease(T/d));f=kenburns(ph,T,d,z,z*1.0,0.56,0.58,0.52,0.42).convert('RGBA')
        f.alpha_composite(Image.new('RGBA',(W,H),(0,0,0,int(90+80*ease(T/d)))))
        a=eo(seg(T,0.6,1.5))
        fade_text(f,(960,900),'millones de personas · vidas · recuerdos · familias',a,'h',40,CRE,'ma',1,spacing=2)
        return post(f.convert('RGB'),i,1.0,0.3)
    render_scene(out,fr,d)
def ov_flow_end(t,i):
    img=Image.new('RGBA',(W,H),(0,0,0,0));tag_recreacion(img,t,0.3,2.6);return img
from shots import flow_shot
SCENES=[
 Scene('s1',0,10.8,lambda out,d:flow_shot(out,ROOT+'assets/archive/video/tik_street.mp4',0.0,d,z=(1.0,1.07),px=(0.4,0.6),py=(0.5,0.5),grade='sepia',grain=14),0.5,lambda t,i:(lambda im:(chapter_tag(im,t,3,'Dos trayectorias',0.4,4.2),lower(im,t,5.0,10.3,'Corea del Sur, 1951','METRAJE DE ARCHIVO · US NAVY · DOMINIO PÚBLICO'),im)[2])(Image.new('RGBA',(W,H),(0,0,0,0)))),
 Scene('s2',10.8,29.2,s2,0.5),Scene('s3',29.2,45.9,s3,0.5),Scene('s4',45.9,62.9,s4,0.5),
 Scene('s5',62.9,79.5,s5,0.5),Scene('s6',79.5,97.1,s6,0.5),Scene('s7',97.1,104.5,s7,0.5),
 Scene('s8',104.5,130.0,s8,0.5),Scene('s9',130.0,144.6,s9,0.4),Scene('s10',144.6,154.8,s10,0.0),
 Scene('s11',154.8,167.4,s11,0.5),Scene('s12',167.4,173.9,s12,0.5),Scene('s13',173.9,182.13,s13,0.6)]
if __name__=='__main__':
    import time;t=time.time()
    build_chapter('c3',SCENES,ROOT+'work/c3_video.mp4',final_tail=1.2)
    print('c3 listo',time.time()-t)
