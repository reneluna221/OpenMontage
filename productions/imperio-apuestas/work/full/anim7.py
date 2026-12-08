from anim6 import *
def tok(c,x,y,r,s,col=AMBER,al=1.0):
    circ(c,x+3,y+6,r,(0,0,0),al*.3); circ(c,x,y,r,col,al); circ(c,x,y,r*.82,mix(col,(1,1,1),.25),al,stroke=2.5); txt(c,s,x,y+r*.14,r*.34,INKC,al,HEAD,True,"c",1)
@reg
def access(c,g):
    u=g-760.8; stage(c,(.075,.09,.12),None,floor=900); glow(c,960,480,900,(.5,.6,1),.08); a=fade(u,0,99,d=.6)
    A=fade(u,.6,10.4,d=.7)
    if A>0:
        venue(c,1500,800,.55,a*A,.8); circ(c,300,740,0,CREAM,0)
        rect(c,150,640,160,160,(.16,.12,.1),a*A,8); c.set_source_rgba(.16,.12,.1,a*A); c.move_to(130,640); c.line_to(230,560); c.line_to(330,640); c.close_path(); c.fill()
        line(c,330,820,1200,820,CREAM,3,a*A*.5,[4,10])
        p=lin(u,3.2,9.4); body(c,lerp(280,1180,p),820,240,col=INKC,acc=GRN,walk=u*5,al=a*A,rw=2)
        clockface(c,960,350,80,lin(u,3.2,9.4)*1.4,a*A*.9); txt(c,"ACUDIR A UN ESTABLECIMIENTO",960,500,24,CREAM,a*A,BODY,True,"c",5); txt(c,"HACE ALGUNAS DÉCADAS",960,160,34,CREAM,a*A*pr(u,1,2),HEAD,True,"c")
    B=fade(u,9.8,15.6,d=.7)
    if B>0:
        phone(c,700,500,1.6,a*B,lines=1); body(c,1200,880,520,col=INKC,acc=GRN,hands={'L':(1050,620),'R':(850,640)},face=-1,al=a*B)
        for k in range(24):
            ang=k/24*2*math.pi-math.pi/2; on=lin(u,10.5,15.0)>k/24
            c.set_source_rgba(*(RED if on else CREAM),a*B*(.9 if on else .2)); c.set_line_width(14); c.arc(1600,380,110,ang-.1,ang+.1); c.stroke()
        txt(c,"24 H",1600,392,40,CREAM,a*B,HEAD,True,"c"); txt(c,"HOY, A TODAS PARTES",960,160,34,CREAM,a*B*pr(u,10.2,11.2),HEAD,True,"c")
    C=fade(u,15.4,22.8,d=.7)
    if C>0:
        x0,x1,y=260,1660,520; rect(c,x0,y,x1-x0,16,(.2,.3,.25),a*C,8); rect(c,x0,y,(x1-x0)*lin(u,16,22),16,(.4,.7,.5),a*C,8)
        for m in (0,45,90): txt(c,f"{m}'",lerp(x0,x1,m/90),y+60,24,CREAM,a*C*.8,BODY,True,"c")
        circ(c,x0+30,y-70,16,RED,a*C); txt(c,"ANTES DEL PARTIDO",x0+30,y-110,20,CREAM,a*C*.9,BODY,True,"c",3)
        for i in range(9):
            t=pr(u,16.6+i*.55,17.1+i*.55); xx=lerp(x0+200,x1-60,i/8); circ(c,xx,y-70-18*(i%2),16,RED,a*C*t); line(c,xx,y-54,xx,y,RED,2,a*C*t*.6)
        txt(c,"EN DIRECTO: NUEVAS DECISIONES DURANTE EL PARTIDO",960,170,32,CREAM,a*C*pr(u,15.8,16.8),HEAD,True,"c")
        ball(c,lerp(x0,x1,lin(u,16,22)),y+8,14,a*C)
    D=fade(u,22.4,30.8,d=.7)
    if D>0:
        card(c,300,330,540,260,(.14,.16,.2),a*D,18,False); txt(c,"APUESTAS EN DIRECTO",570,470,32,CREAM,a*D,HEAD,True,"c")
        card(c,1080,330,540,260,(.14,.16,.2),a*D,18,False); txt(c,"PROBLEMAS DE JUEGO",1350,470,32,CREAM,a*D,HEAD,True,"c")
        line(c,840,460,1080,460,AMBER,5,a*D*pr(u,23.4,24.6),[12,10]); txt(c,"ASOCIACIÓN",960,430,24,AMBER,a*D*pr(u,23.8,24.8),BODY,True,"c",4)
        txt(c,"≠ CAUSALIDAD",960,680,64,RED,a*D*pr(u,25.5,26.6),HEAD,True,"c"); txt(c,"LA INVESTIGACIÓN HA ENCONTRADO ASOCIACIONES",960,160,30,CREAM,a*D*pr(u,22.8,23.8),HEAD,True,"c")
    E_=fade(u,30.6,99,d=.7)
    if E_>0:
        for i,(l,k) in enumerate((("VELOCIDAD",0),("DISPONIBILIDAD",1),("FRECUENCIA",2))):
            x=420+i*540; t=pr(u,31+i*1.4,32+i*1.4); card(c,x-200,330,400,380,(.14,.16,.2),a*E_*t,18,False)
            if k==0:
                c.set_source_rgba(*CREAM,a*E_*t*.5); c.set_line_width(10); c.arc(x,560,120,math.pi,2*math.pi); c.stroke(); an=math.pi+math.pi*(.3+.6*pr(u,31.6,35.6)); line(c,x,560,x+math.cos(an)*110,560+math.sin(an)*110,RED,8,a*E_*t)
            elif k==1:
                for q in range(24): c.set_source_rgba(*(RED if q/24<lin(u,33,36) else CREAM),a*E_*t*(.9 if q/24<lin(u,33,36) else .25)); c.set_line_width(12); c.arc(x,500,110,q/24*6.28-.1,q/24*6.28+.1); c.stroke()
            else:
                for q in range(12): rect(c,x-150+q*26,640-(30+25*abs(math.sin(q*1.7)))*pr(u,34.2+q*.05,34.8+q*.05),16,(30+25*abs(math.sin(q*1.7)))*pr(u,34.2+q*.05,34.8+q*.05),RED if q%3==0 else CREAM,a*E_*t*.9,3)
            txt(c,l,x,690,26,CREAM,a*E_*t,HEAD,True,"c",3)
        txt(c,"LA VELOCIDAD, LA DISPONIBILIDAD Y LA FRECUENCIA TAMBIÉN IMPORTAN",960,200,28,CREAM,a*E_*pr(u,30.8,31.8),BODY,True,"c",2)
    finish(c,g)
@reg
def bonus(c,g):
    u=g-797.1; stage(c,(.08,.085,.10),None); glow(c,960,500,900,(.9,.7,.4),.07); a=fade(u,0,99,d=.6)
    A=fade(u,4.4,12.0,d=.7)
    if A>0:
        txt(c,"BONOS · PROMOCIONES",960,150,44,CREAM,a*A*pr(u,4.6,5.6),HEAD,True,"c",6)
        for i,(x,l) in enumerate(((360,"ANUNCIOS"),(960,"APLICACIONES"),(1560,"TRANSMISIONES"))):
            t=pr(u,6.4+i*1.5,7.4+i*1.5)
            if i==0: adpanel(c,x-150,330,300,190,a*A*t)
            elif i==1: phone(c,x,430,1.0,a*A*t,lines=1)
            else: rect(c,x-170,330,340,200,(.04,.04,.05),a*A*t,10); rect(c,x-154,346,308,150,(.1,.28,.2),a*A*t,6); rect(c,x-60,530,120,20,(.08,.08,.08),a*A*t)
            tok(c,x+90,330,44,"BONO",AMBER,a*A*pr(u,7.2+i*1.5,8.2+i*1.5)); txt(c,l,x,640,24,CREAM,a*A*t,BODY,True,"c",5)
    B=fade(u,11.6,19.4,d=.7)
    if B>0:
        tok(c,700,470,130,"GRATIS",AMBER,a*B); 
        txt(c,"RIESGO PERCIBIDO",1260,330,24,CREAM,a*B,BODY,True,"c",4); rect(c,1060,360,400,26,(.2,.2,.24),a*B,13); rect(c,1060,360,400*(1-.65*pr(u,13.5,16.5)),26,AMBER,a*B,13)
        txt(c,"RIESGO REAL",1260,520,24,CREAM,a*B,BODY,True,"c",4); rect(c,1060,550,400,26,(.2,.2,.24),a*B,13); rect(c,1060,550,400,26,RED,a*B,13)
        txt(c,"UNA CANTIDAD PRESENTADA COMO BENEFICIO GRATUITO PUEDE DAR LA IMPRESIÓN DE MENOS RIESGO",960,860,22,CREAM,a*B*pr(u,12.4,13.4),BODY,True,"c",1)
    C=fade(u,18.6,27.2,d=.7)
    if C>0:
        t=pr(u,19.4,21.0)
        tok(c,700,470,130,"BONO",AMBER,a*C)
        for k in range(3):
            ang=k*2.1+.4; x=700+math.cos(ang)*190*t; y=470+math.sin(ang)*190*t; c.set_source_rgba(*CREAM,a*C*.7); c.set_line_width(8); c.arc(x,y,34,0,6.28); c.stroke(); line(c,x,y,700+math.cos(ang)*100,470+math.sin(ang)*100,CREAM,5,a*C*.6)
            txt(c,"CONDICIÓN",x+math.cos(ang)*100,y+math.sin(ang)*60+(10),18,CREAM,a*C*t,BODY,True,"c",2)
        txt(c,"VALOR APARENTE",1260,330,24,CREAM,a*C,BODY,True,"c",4); rect(c,1060,360,400,26,AMBER,a*C,13)
        txt(c,"VALOR REAL",1260,520,24,CREAM,a*C,BODY,True,"c",4); rect(c,1060,550,400,26,(.2,.2,.24),a*C,13); rect(c,1060,550,400*(1-.7*pr(u,21.4,24.4)),26,RED,a*C,13)
        txt(c,"LAS CONDICIONES PUEDEN MODIFICAR CONSIDERABLEMENTE SU VALOR",960,860,22,CREAM,a*C*pr(u,19.2,20.2),BODY,True,"c",1)
    D=fade(u,26.6,99,d=.7)
    if D>0:
        card(c,300,300,480,300,(.14,.16,.2),a*D,18,False); tok(c,540,420,70,"SALDO",AMBER,a*D*.9); txt(c,"SALDO PROMOCIONAL",540,540,24,CREAM,a*D,BODY,True,"c",3)
        rect(c,300,300,480,300,(.9,.92,.95),a*D*.15*(.6+.4*math.sin(u*2)),18)
        card(c,1140,300,480,300,(.14,.16,.2),a*D,18,False); coin_obj(c,1380,420,60,0,"$",a*D); txt(c,"DINERO RETIRABLE",1380,540,24,CREAM,a*D,BODY,True,"c",3)
        txt(c,"≠",960,470,100,RED,a*D*pr(u,27.4,28.4),HEAD,True,"c")
        arrow(c,1160,690,1160+0,690,RED,0,0); 
        for i in range(3):
            x=420+i*540; t=pr(u,30.6+i*.6,31.4+i*.6); n=[1,3,5][i]
            tok(c,x-60,800,44,"OFERTA",AMBER,a*D*t)
            for k in range(n): circ(c,x+10+k*36,800,10,CREAM,a*D*t*.8)
        txt(c,"NO TODAS LAS OFERTAS TIENEN LAS MISMAS CONDICIONES",960,930,24,CREAM,a*D*pr(u,30.6,31.8),BODY,True,"c",2)
    finish(c,g)
@reg
def ukrules(c,g):
    u=g-831.5; light(c); a=fade(u,0,99,d=.6)
    tag(c,"GRAN BRETAÑA · ENERO DE 2026",120,150,a,RED,26); txt(c,"NUEVAS RESTRICCIONES A INCENTIVOS COMERCIALES",120,230,42,INKC,a*pr(u,.8,1.8),HEAD)
    A=fade(u,1,8.6,d=.7)
    if A>0:
        card(c,160,330,520,540,(.99,.97,.92),a*A,18); rect(c,160,330,520,110,RED,a*A,18); txt(c,"ENERO",420,408,56,CREAM,a*A,HEAD,True,"c",6); txt(c,"2026",420,640,150,INKC,a*A*pr(u,2.2,3.2),HEAD,True,"c")
        for i in range(3):
            t=pr(u,3.6+i*.6,4.4+i*.6); card(c,760+i*330,480,290,200,(.99,.97,.92),a*A*t,14); rect(c,790+i*330,520,170,16,INKC,a*A*t*.5,6); rect(c,790+i*330,560,220,12,INKC,a*A*t*.25,6); rect(c,790+i*330,590,190,12,INKC,a*A*t*.25,6)
        txt(c,"INCENTIVOS COMERCIALES",1250,780,26,INKC,a*A*pr(u,4.4,5.4),BODY,True,"c",4)
    B=fade(u,8.4,14.8,d=.7)
    if B>0:
        txt(c,"REQUISITOS ASOCIADOS A LAS PROMOCIONES",960,360,30,INKC,a*B,HEAD,True,"c")
        w=lerp(1300,700,pr(u,10.6,12.6)); rect(c,300,450,1300,60,(.8,.76,.68),a*B*.5,10); rect(c,300,450,w,60,RED,a*B,10)
        capx=300+700; line(c,capx,420,capx,540,INKC,6,a*B*pr(u,9.4,10.4)); txt(c,"LÍMITE",capx,590,24,INKC,a*B*pr(u,9.6,10.6),BODY,True,"c",4)
        txt(c,"EL REGULADOR LIMITÓ CIERTOS REQUISITOS",960,720,28,INKC,a*B*pr(u,12.8,13.8),BODY,True,"c",2)
    C=fade(u,14.2,20.2,d=.7)
    if C>0:
        sp=pr(u,16.4,18.2)
        for i,(l,col) in enumerate((("JUEGO · TIPO 1",GRN),("JUEGO · TIPO 2",NAVY),("JUEGO · TIPO 3",BRK))):
            x=420+i*420+(i-1)*sp*80; card(c,x-170,430+ (0),340,160,col,a*C*pr(u,14.6+i*.4,15.4+i*.4),16); txt(c,l,x,525,24,CREAM,a*C,BODY,True,"c",3)
        for i in range(2):
            x=630+i*420+(i*2-1)*0; line(c,x,400,x,640,RED,8,a*C*sp); 
        c.set_source_rgba(*RED,a*C*sp); 
        pill(c,"PROHIBIDO COMBINAR EN UN MISMO INCENTIVO",960,760,RED,CREAM,a*C*pr(u,17,18),26,"c",26)
        txt(c,"DIFERENTES TIPOS DE JUEGOS",960,360,32,INKC,a*C*pr(u,14.6,15.6),HEAD,True,"c")
    D=fade(u,19.6,99,d=.7)
    if D>0:
        c.set_source_rgba(*INKC,a*D); c.set_line_width(5); c.move_to(300,560)
        for i in range(0,1321,10): 
            k=pr(u,20.5,23.4); yy=560+60*math.sin(i*.05+3)*math.sin(i*.013)*(1-k); c.line_to(300+i,yy)
        c.stroke(); txt(c,"MENOS COMPLEJIDAD · MENOS RIESGOS PARA LOS CONSUMIDORES",960,760,30,INKC,a*D*pr(u,21,22),HEAD,True,"c")
    finish(c,g,.25,.05)
