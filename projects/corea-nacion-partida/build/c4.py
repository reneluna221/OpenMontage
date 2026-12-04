from common import *
from words import wt
import random,math
CH=4
def A_(p,k=0): return wt(CH,p,k)
BG=(12,12,14);CRE=(244,234,208)
def bg(): return Image.new('RGBA',(W,H),BG+(255,))
def gx(fn,fin=0):
    """escena generada: fn(T,img)->None dibuja sobre img RGBA"""
    def b(out,d):
        def fr(t,i):
            img=bg();fn(t,img,d);return post(img.convert('RGB'),i,2.0,0.4)
        render_scene(out,fr,d)
    return b
def txt(img,xy,s,a,k='h',size=40,col=CRE,anc='la',sp=0): fade_text(img,xy,s,a,k,size,tuple(col[:3]),anc,1,sp)
def ln(img,pts,col,w,a=1.0,g=0):
    lay=Image.new('RGBA',img.size,(0,0,0,0));ImageDraw.Draw(lay).line(pts,fill=col[:3]+(int(255*a),),width=w,joint='curve')
    if g: glow(img,lay,g,1.1)
    else: img.alpha_composite(lay)
def circ(img,xy,r,col,a=1.0,g=14):
    lay=Image.new('RGBA',img.size,(0,0,0,0));ImageDraw.Draw(lay).ellipse([xy[0]-r,xy[1]-r,xy[0]+r,xy[1]+r],fill=col[:3]+(int(255*a),))
    if g: glow(img,lay,g,1.2)
    else: img.alpha_composite(lay)
# ---------- s1 · programa de TV 1983 ----------
def s1(T,img,d):
    cx,cy,w,h=960,500,900,560
    a=eo(seg(T,0.2,1.2));lay=Image.new('RGBA',img.size,(0,0,0,0));dd=ImageDraw.Draw(lay)
    dd.rounded_rectangle([cx-w//2-30,cy-h//2-30,cx+w//2+30,cy+h//2+30],radius=46,fill=(34,30,26,int(255*a)))
    dd.rounded_rectangle([cx-w//2,cy-h//2,cx+w//2,cy+h//2],radius=30,fill=(10,14,16,int(255*a)));img.alpha_composite(lay)
    # pantalla: tarjetas de búsqueda que aparecen
    rnd=random.Random(4)
    for k in range(9):
        t0=3.0+k*0.75;p=eo(seg(T,t0,t0+0.6))
        if p<=0: continue
        x=cx-w//2+60+(k%3)*270+rnd.randint(-10,10);y=cy-h//2+70+(k//3)*160
        lay=Image.new('RGBA',img.size,(0,0,0,0));dd=ImageDraw.Draw(lay)
        dd.rounded_rectangle([x,y,x+240,y+130],radius=8,fill=(230,222,196,int(235*p)))
        for j in range(3): dd.line([(x+16,y+36+j*30),(x+16+rnd.randint(120,200),y+36+j*30)],fill=(70,56,40,int(220*p)),width=4)
        img.alpha_composite(lay)
    # barrido de líneas de TV
    lay=Image.new('RGBA',img.size,(0,0,0,0));dd=ImageDraw.Draw(lay)
    for y in range(cy-h//2,cy+h//2,6): dd.line([(cx-w//2,y),(cx+w//2,y)],fill=(0,0,0,40))
    img.alpha_composite(lay)
    txt(img,(cx,cy+h//2+110),'1983',eo(seg(T,0.6,1.6)),'h',120,CRE,'ma')
    txt(img,(cx,cy+h//2+250),'UNA CADENA DE TELEVISIÓN BUSCA A FAMILIAS SEPARADAS POR LA GUERRA',eo(seg(T,5.0,6.2))*(1-seg(T,10.6,11.4)),'b',24,SAND,'ma',4)
# ---------- s2 · muro de búsquedas ----------
LEMAS=['Busco a mi hermano mayor','Pueblo natal: Haeju','Foto de 1949','Nos separamos en 1950','Busco a mi madre','Sin noticias desde la guerra','Mi hermana se llamaba…','Recuerdo un río y un molino','Busco a mi padre','Tenía 6 años','Pueblo natal: Wonsan','Nombre en el reverso','Busco a mis primos','Una foto, un apellido','Mi abuela me esperaba','Cruzamos al sur en 1951']
def s2(T,img,d):
    rnd=random.Random(11);cols,rows=6,3
    for k in range(18):
        t0=0.4+k*0.85;p=eo(seg(T,t0,t0+0.55))
        if p<=0: continue
        c,r=k%cols,k//cols
        x=130+c*290+rnd.randint(-14,14);y=170+r*290+rnd.randint(-10,10)+int(18*(1-p));ang=rnd.uniform(-3,3)
        card=Image.new('RGBA',(260,250),(0,0,0,0));dd=ImageDraw.Draw(card)
        dd.rounded_rectangle([0,0,259,249],radius=6,fill=(226,214,184,255))
        if k%3==0: dd.rectangle([18,18,118,128],fill=(120,108,90,255));dd.ellipse([48,34,88,74],fill=(176,164,142,255));dd.rectangle([40,84,96,128],fill=(176,164,142,255))
        dd.text((18,150 if k%3==0 else 40),LEMAS[k%len(LEMAS)],font=font('b',20),fill=(60,46,30,255))
        for j in range(2): dd.line([(18,190+j*24),(200-j*40,190+j*24)],fill=(110,96,76,255),width=3)
        card=card.rotate(ang,expand=True,resample=Image.BICUBIC);a=card.split()[3].point(lambda v:int(v*p));card.putalpha(a)
        sh=Image.new('RGBA',img.size,(0,0,0,0));sh.paste((0,0,0,110),(x+8,y+10,x+8+card.width,y+10+card.height),card.split()[3]);img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
        img.alpha_composite(card,(x,y))
    txt(img,(96,1010),'Ilustración basada en el formato de las búsquedas televisadas',eo(seg(T,3,4))*(1-seg(T,16,17)),'b',22,SAND,'ls',3)
# ---------- s3 · contadores ----------
def s3(T,img,d):
    def counter(x,val,suf,lab,t0,fmt):
        p=eo(seg(T,t0,t0+1.8));a=eo(seg(T,t0,t0+0.6))
        txt(img,(x,470),fmt(val*p)+suf,a,'h',150,CRE,'ma');txt(img,(x,640),lab,a,'b',28,SAND,'ma',4)
    counter(360,138,'','DÍAS DE EMISIÓN',0.3,lambda v:f'{int(v)}')
    counter(960,10000,'+','FAMILIAS REUNIDAS',3.0,lambda v:f'{int(v):,}'.replace(',','.'))
    a=eo(seg(T,6.4,7.4))
    txt(img,(1560,470),'UNESCO',a,'h',90,CRE,'ma');txt(img,(1560,580),'Memoria del Mundo · 2015',a,'h',34,CRE,'ma');txt(img,(1560,640),'PATRIMONIO DOCUMENTAL',a,'b',24,SAND,'ma',4)
    ln(img,[(120,820),(120+1680*ease(seg(T,0.3,5)),820)],RED,3,0.8,4)
# ---------- s4 · frontera: negociaciones ----------
def s4(T,img,d):
    X=1100;ln(img,[(X,160),(X,920)],RED,6,1,12)
    txt(img,(X-30,150),'SUR',1,'b',28,BLU,'ra',6);txt(img,(X+30,150),'NORTE',1,'b',28,RED,'la',6)
    # puertas = negociaciones: se abren un instante
    for k,(t0,y) in enumerate(((7.0,380),(10.2,620),(12.4,470))):
        op=eo(seg(T,t0,t0+0.5))*(1-seg(T,t0+1.1,t0+1.6))
        ln(img,[(X,y-70),(X,y+70)],(30,30,34),12,1.0)
        if op>0: ln(img,[(X,y-70),(X,y+70)],AMB,6,op,16)
    pts=[(240+k*70,300+((k*131)%6)*80) for k in range(11)]
    for k,(x,y) in enumerate(pts):
        a=eo(seg(T,0.3+k*0.2,0.9+k*0.2));p=min(1.0,max(0,(T-6.0)/3.0)) if k%2==0 else 0
        circ(img,(x+int(p*(X-60-x)*(0.9 if x<X-300 else 0.4)),y),11,BLU,a*0.9,10)
    for k in range(8): circ(img,(1250+k*80,260+((k*97)%5)*120),11,RED,eo(seg(T,0.6+k*0.2,1.2+k*0.2))*0.9,10)
    txt(img,(960,1004),'Durante décadas: encuentros sujetos a negociaciones entre gobiernos',eo(seg(T,4.5,5.5))*(1-seg(T,13.4,14.2)),'h',36,CRE,'ma')
# ---------- s5 · abril de 2018 ----------
def s5(T,img,d):
    y=620;ln(img,[(200,y),(1720,y)],(60,60,66),4,1)
    cx=960;sl=ln(img,[(cx-4,y-26),(cx-4,y+26)],(200,200,206),8,1)
    txt(img,(960,200),'27 DE ABRIL DE 2018',eo(seg(T,0.4,1.4)),'h',70,CRE,'ma');txt(img,(960,290),'Panmunjom · Zona Desmilitarizada',eo(seg(T,1.0,2.0)),'b',26,SAND,'ma',4)
    # losa de concreto (esquema)
    a=eo(seg(T,2.0,3.2));lay=Image.new('RGBA',img.size,(0,0,0,0));dd=ImageDraw.Draw(lay)
    dd.rectangle([cx-360,y+60,cx+360,y+92],fill=(160,158,150,int(255*a)));dd.line([(cx,y+56),(cx,y+96)],fill=(40,40,44,int(255*a)),width=4);img.alpha_composite(lay)
    txt(img,(cx,y+130),'una pequeña línea de concreto (esquema, sin escala)',a,'b',22,SAND,'ma',3)
    p1=eo(seg(T,5.0,9.5));p2=eo(seg(T,8.5,12.0))
    xs=lerp(cx-560,cx-6,p1);xn=lerp(cx+560,cx+6,p1)
    circ(img,(int(xs),y-30),22,BLU,eo(seg(T,3,4)),18);circ(img,(int(xn),y-30),22,RED,eo(seg(T,3,4)),18)
    if p2>0:
        circ(img,(int(lerp(cx+6,cx-110,p2)),y-30),22,RED,1,18)
        txt(img,(960,880),'Parecía abrirse una posibilidad de acercamiento',eo(seg(T,13.0,14.2)),'h',40,CRE,'ma')
# ---------- s6 · reencuentro (FLOW_01 + texto) ----------
def ov6(t,i):
    img=Image.new('RGBA',(W,H),(0,0,0,0));grad_bottom(img,260,170);tag_recreacion(img,t,0.4,3.4)
    lower(img,t,2.0,15.0,'Lee Keum-seom','Agosto de 2018 · Monte Kumgang · reunión de familias separadas');return img
# ---------- s7 · reuniones temporales (FLOW_06) ----------
def ov7(t,i):
    img=Image.new('RGBA',(W,H),(0,0,0,0));grad_bottom(img,240,160);tag_recreacion(img,t,0.3,3.0)
    lower(img,t,4.2,10.8,'Las reuniones eran temporales','La separación continuaba');return img
# ---------- s8 · constitución ----------
def s8(T,img,d):
    x0,y0,x1,y1=520,120,1400,980
    lay=Image.new('RGBA',img.size,(0,0,0,0));dd=ImageDraw.Draw(lay);a=eo(seg(T,0.2,1.0))
    dd.rectangle([x0,y0,x1,y1],fill=(222,212,186,int(255*a)))
    rnd=random.Random(9);ys=[]
    for k in range(17):
        y=y0+120+k*44;wd=rnd.randint(500,780);dd.line([(x0+50,y),(x0+50+wd,y)],fill=(70,58,42,int(210*a)),width=5);ys.append((y,wd))
    dd.text((960,y0+60),'CONSTITUCIÓN',font=font('h',34),fill=(50,40,28,int(255*a)),anchor='mm')
    img.alpha_composite(lay)
    t_re=A_('eliminaba las referencias');b1=eo(seg(T,t_re-102.7+0.2,t_re-102.7+1.4))
    for k,wd in ((3,640),(4,540),(9,700),(10,600)):
        y=ys[k][0]
        ln(img,[(x0+40,y),(x0+40+(wd+30)*b1,y)],(16,16,18),30,1.0)
    txt(img,(960,y1+26),'Mayo de 2026 · revisión constitucional norcoreana según medios internacionales',eo(seg(T,2.0,3.0))*(1-seg(T,15.4,16.2)),'b',22,SAND,'ma',3)
    txt(img,(1500,500),'REUNIFICACIÓN',eo(seg(T,t_re-102.7+1.0,t_re-102.7+2.0)),'h',38,RED,'la')
    txt(img,(1500,552),'eliminada',eo(seg(T,t_re-102.7+1.4,t_re-102.7+2.4)),'b',26,SAND,'la',4)
# ---------- s9 · generaciones ----------
def s9(T,img,d):
    txt(img,(960,170),'MÁS DE OCHO DÉCADAS',eo(seg(T,0.2,1.2)),'h',70,CRE,'ma');txt(img,(960,262),'1945 → 2026 · 81 años',eo(seg(T,0.8,1.8)),'b',28,SAND,'ma',5)
    rnd=random.Random(5)
    for c,(x,col,lab) in enumerate(((560,BLU,'SUR'),(1360,RED,'NORTE'))):
        txt(img,(x,380),lab,eo(seg(T,1.5,2.4)),'b',26,col,'ma',8)
        for k in range(60):
            a=eo(seg(T,2.0+k*0.05,2.5+k*0.05))
            circ(img,(x-230+(k%10)*50,450+(k//10)*58),11,col,a*0.9,8)
    ta=A_('Comparten raíces')-119.2;tb=A_('Pero han crecido')-119.2
    a=eo(seg(T,ta,ta+0.8));ln(img,[(560+250,520),(1360-250,520)],AMB,5,a,10)
    txt(img,(960,470),'raíces · cultura · lengua',a,'b',26,AMB,'ma',4)
    b=eo(seg(T,tb,tb+0.8))
    ln(img,[(960,400),(960,830)],RED,5,b,10);txt(img,(960,880),'instituciones · educación · realidad política distintas',b,'h',34,CRE,'ma')
# ---------- s11 · generaciones que desaparecen ----------
def s11(T,img,d):
    rnd=random.Random(8);n=150
    td=A_('desaparezcan para siempre')-141.0
    for k in range(n):
        x=140+(k%30)*58;y=250+(k//30)*90;old=(k%30)<12
        fade=1.0
        if old: fade=1-seg(T,td-9+(k%12)*0.5+rnd.random()*1.5,td-6+(k%12)*0.5+rnd.random()*2)
        a=eo(seg(T,0.1+k*0.01,0.8+k*0.01))*fade
        circ(img,(x,y+int(math.sin(T*1.2+k)*3)),10,(244,220,170) if old else BLU if k%2 else RED,a*0.9,8)
    txt(img,(140,190),'QUIENES RECUERDAN HABER VIVIDO JUNTOS',eo(seg(T,1.0,2.0)),'b',22,SAND,'la',5)
    txt(img,(960,960),'¿Cuánto tiempo puede permanecer dividido un pueblo?',eo(seg(T,3.0,4.4))*(1-seg(T,13.4,14.2)),'h',44,CRE,'ma')
# ---------- s12 · la línea se borra ----------
_base={}
def s12(out,d):
    pr=Proj(127.6,38.0,185,ss=2)
    theme=dict(PARCH,ocean=(12,12,14,255),land=(30,30,34,255),nei=(24,24,28,255),ink=(70,70,76,255))
    base=base_map(pr,theme=theme)
    def fr(t,i):
        img=base.copy()
        p=seg(t,0.2,1.3);er=seg(t,2.6,6.4)
        pts=maps.parallel(pr,38.0,124.2,131.0)
        n=max(2,int(60*p));seg_pts=[(pts[0][0]+(pts[1][0]-pts[0][0])*k/(n-1),pts[0][1]) for k in range(n)]
        lay=Image.new('RGBA',img.size,(0,0,0,0));ImageDraw.Draw(lay).line(seg_pts,fill=(255,90,60,int(255*(1-er*0.85))),width=int(7*2*(1-er*0.5)),joint='curve');glow(img,lay,14,1.3)
        # cicatriz tenue
        if er>0.3:
            lay=Image.new('RGBA',img.size,(0,0,0,0));ImageDraw.Draw(lay).line(seg_pts,fill=(200,140,120,int(70*eo(seg(er,0.3,1)))),width=3,joint='curve');img.alpha_composite(lay)
        o=to_rgb(img,2).convert('RGBA')
        txt(o,(960,960),'Una línea puede dibujarse en minutos; borrar sus consecuencias, generaciones',eo(seg(t,0.8,1.8))*(1-seg(t,6.4,7.0)),'h',38,CRE,'ma')
        return post(o.convert('RGB'),i,1.6,0.4)
    render_scene(out,fr,d)
# ---------- s13 · cierre ----------
def s13(T,img,d):
    a=eo(seg(T,0.4,1.6));txt(img,(960,470),'ARCHIVO NEXO',a,'h',120,CRE,'ma',6)
    ln(img,[(960-260*a,570),(960+260*a,570)],RED,4,a,8)
    txt(img,(960,640),'Toda historia tiene algo oculto',eo(seg(T,1.6,2.8)),'b',34,SAND,'ma',5)
for _n in ('s1','s2','s3','s4','s5','s8','s9','s11','s13'): globals()['g'+_n]=gx(globals()[_n])
SCENES=[
 Scene('s1',0,11.7,gx(s1),0.5,lambda t,i:(lambda im:(chapter_tag(im,t,4,'Las generaciones',0.5,4.5),im)[1])(Image.new('RGBA',(W,H),(0,0,0,0)))),
 Scene('s2',11.7,29.0,gx(s2),0.5),Scene('s3',29.0,41.3,gx(s3),0.5),Scene('s4',41.3,55.9,gx(s4),0.5),
 Scene('s5',55.9,75.5,gx(s5),0.5),
 Scene('s6',75.5,91.5,flow(1,0.0,z=(1.0,1.10),px=(0.3,0.6),py=(0.5,0.5),grade='warm',speed=0.55,flip=True,hold=True),0.6,ov6),
 Scene('s7',91.5,102.7,flow(6,0.0,z=(1.0,1.08),px=(0.5,0.5),py=(0.4,0.5),grade='sepia',speed=0.75,hold=True),0.6,ov7),
 Scene('s8',102.7,119.2,gx(s8),0.5),Scene('s9',119.2,135.8,gx(s9),0.5),
 Scene('s10',135.8,141.0,flow(5,2.0,z=(1.0,1.06),px=(0.6,0.3),py=(0.55,0.5),grade='cold'),0.5),
 Scene('s11',141.0,155.4,gx(s11),0.5),Scene('s12',155.4,162.4,s12,0.5),Scene('s13',162.4,168.5,gx(s13),0.6)]
if __name__=='__main__':
    import time;t=time.time()
    build_chapter('c4',SCENES,ROOT+'work/c4_video.mp4',final_tail=1.2)
    print('c4 listo',time.time()-t)
