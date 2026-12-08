from anim8 import *
@reg
def ukcaveat(c,g):
    u=g-1083.8; stage(c,(.08,.08,.095),None); glow(c,960,500,900,(.8,.6,.4),.07); a=fade(u,0,99,d=.6)
    A=1-pr(u,15.8,16.8)
    if A>0:
        # 43 baldosas restringidas con interrogante
        txt(c,"NO DEMUESTRA UNA CAUSA ÚNICA",120,150,36,CREAM,a*A*pr(u,.3,1.3),HEAD); tag(c,"CUENTAS COMERCIALMENTE RESTRINGIDAS",120,215,a*A*pr(u,.8,1.8),RED,20)
        for i in range(43):
            cc,rr=i%9,i//9; x=140+cc*74; y=300+rr*74; t=pr(u,.8+i*.03,1.4+i*.03); rect(c,x,y,62,62,RED,a*A*t,8)
            txt(c,"?",x+31,y+44,36,CREAM,a*A*t*pr(u,2+i*.05,3+i*.05),HEAD,True,"c")
        txt(c,"¿PORQUE GANABAN?",420,820,30,AMBER,a*A*pr(u,3.2,4.2),HEAD,True,"c"); txt(c,"NO NECESARIAMENTE TODAS",420,866,24,CREAM,a*A*pr(u,4,5),BODY,True,"c",3)
        # 1 000 baldosas pequeñas; 250 doradas; 21 con restricción
        gx,gy=1120,260; GOLD=set(RK_A[:250]); RES=set(list(GOLD)[:0]) | set(sorted(GOLD)[::12][:21])
        for i in range(1000):
            cc,rr=i%40,i//40; x=gx+cc*17; y=gy+rr*17; gold=(i in GOLD); res=(i in RES)
            t=pr(u,6.5+i*.002,7+i*.002)
            rect(c,x,y,13,13,AMBER if gold else (.35,.35,.38),a*A*t*(1 if gold else .5),2)
            if res and gold: rect(c,x-2,y-2,17,17,RED,a*A*pr(u,10,11),2)
        txt(c,"TAMPOCO SIGNIFICA QUE QUIEN GANA SERÁ RESTRINGIDO",gx+330,236,19,CREAM,a*A*pr(u,7.3,8.3),HEAD,True,"c")
        txt(c,"ESQUEMA PROPORCIONAL · LA MAYORÍA DE LAS CUENTAS CON GANANCIAS NO ESTABA RESTRINGIDA",gx+330,gy+740,17,CREAM,a*A*pr(u,10.5,11.5),BODY,True,"c",1)
    B=fade(u,15.8,99,d=.8)
    if B>0:
        txt(c,"UNA PLATAFORMA PUEDE ADMINISTRAR DOS RIESGOS",960,150,38,CREAM,a*B*pr(u,16,17),HEAD,True,"c")
        for k,(x,l,sub,col) in enumerate(((520,"ACONTECIMIENTOS DEPORTIVOS","EL RIESGO DE LOS RESULTADOS",(.3,.5,.9)),(1400,"RIESGO COMERCIAL","ASOCIADO A LOS CLIENTES",RED))):
            t=pr(u,16.6+k*5.0,17.8+k*5.0); card(c,x-300,260,600,560,(.12,.13,.17),a*B*t,20,False)
            c.set_source_rgba(*CREAM,a*B*t*.4); c.set_line_width(16); c.arc(x,560,150,math.pi,2*math.pi); c.stroke()
            an=math.pi+math.pi*(.25+.55*pr(u,17.6+k*5,21+k*5)); line(c,x,560,x+math.cos(an)*130,560+math.sin(an)*130,col,10,a*B*t); circ(c,x,560,16,col,a*B*t)
            if k==0: ball(c,x,430,24,a*B*t)
            else: body(c,x,455,140,col=INKC,acc=BRK,al=a*B*t,sh=False)
            txt(c,l,x,690,28,CREAM,a*B*t,HEAD,True,"c",2); txt(c,sub,x,730,18,CREAM,a*B*t*.8,BODY,True,"c",3)
        txt(c,"+",960,560,90,CREAM,a*B*pr(u,21.4,22.4),HEAD,True,"c")
    finish(c,g)
@reg
def techflow(c,g):
    u=g-1141.5; stage(c,(.065,.085,.13),None,floor=940); glow(c,960,480,950,(.4,.6,1),.09); a=fade(u,0,99,d=.6)
    body(c,260,940,400,col=INKC,acc=(.45,.6,.8),hands={'L':(210,690),'R':(300,660)},al=a); phone(c,310,660,.3,a,lines=1)
    # servidores
    for i,x in enumerate((760,880,1000)):
        t=pr(u,.2+i*.3,1+i*.3); rect(c,x-48,350,96,520,(.12,.14,.18),a*t,6)
        for j in range(8): rect(c,x-36,370+j*58,72,36,(.07,.08,.1),a*t,4); circ(c,x+24,388+j*58,4,(.4,.9,.6) if (int(u*3)+i+j)%3 else RED,a*t)
    txt(c,"SERVIDORES · MODELOS MATEMÁTICOS",880,320,20,CREAM,a*pr(u,.6,1.6),BODY,True,"c",3)
    gl=pr(u,3.2,5.0); globe(c,1560,480,230*gl,a*gl,rot=u*.5,nodes=NODES)
    for i,(la,lo) in enumerate(NODES):
        th=lo+u*.5; z=math.cos(la)*math.cos(th)
        if z>0 and gl>.5:
            x=1560+230*math.cos(la)*math.sin(th); y=480-230*math.sin(la)
            for q in range(3):
                tt=((u*.6+i*.17+q*.33)%1.0); circ(c,lerp(x,1010,tt),lerp(y,600,tt),5,AMBER,a*(1-tt)*.8*gl)
    for q in range(4):
        tt=((u*.7+q*.25)%1.0); circ(c,lerp(1010,330,tt),lerp(560,600,tt),6,(.5,.8,1),a*(1-tt)*.8*pr(u,5.4,6.4))
    txt(c,"ACONTECIMIENTOS DEPORTIVOS DE DIFERENTES PARTES DEL MUNDO",1560,780,18,CREAM,a*pr(u,5,6),BODY,True,"c",3)
    d=pr(u,14.6,15.8)
    if d>0:
        for i,l in enumerate(("TRANSACCIONES","PREFERENCIAS","PATRONES")):
            pill(c,l,700+i*260,180,(.15,.18,.26),CREAM,a*d*pr(u,14.8+i*.4,15.6+i*.4),20,"l",16)
        txt(c,"LOS DATOS NO TERMINAN EN LA CANCHA",960,120,34,CREAM,a*d,HEAD,True,"c")
    finish(c,g)
@reg
def datauses2(c,g):
    u=g-1159.0; stage(c,(.07,.09,.13),None,floor=940); glow(c,960,480,950,(.4,.6,1),.08); a=fade(u,0,99,d=.6)
    A=fade(u,0,23.0,d=.7)
    if A>0:
        body(c,300,940,440,col=INKC,acc=(.45,.6,.8),hands={'L':(250,670),'R':(350,640)},al=a*A); phone(c,350,640,.3,a*A,lines=1)
        for j,(l,t0) in enumerate((("TRANSACCIONES",.5),("PREFERENCIAS",2.2),("FRECUENCIA DE USO",7.2),("HORARIOS DE CONEXIÓN",9.4),("CAMBIOS EN SU ACTIVIDAD",11.6))):
            y=250+j*100; t=pr(u,t0,t0+.8); pill(c,l,900,y,(.15,.18,.26),CREAM,a*A*t,22,"l",18); line(c,420,640,880,y-10,(.4,.6,1),2,a*A*t*.5)
            for q in range(3): tt=((u*.5+q*.33+j*.1)%1.0); circ(c,lerp(420,880,tt),lerp(640,y-10,tt),5,AMBER,a*A*t*(1-tt))
        sh=pr(u,15,17.5)
        if sh>0:
            circ(c,1500,520,10,AMBER,a*A*(1-pr(u,16,17)))
            for i in range(240):
                ang=i*2.4; r=((i*37)%260)*sh; circ(c,1500+math.cos(ang)*r*1.1,520+math.sin(ang)*r*.8,6,AMBER,a*A*.55*pr(u,16,19))
            txt(c,"INDIVIDUALMENTE, UN DATO PARECE INSIGNIFICANTE",1500,880,20,CREAM,a*A*pr(u,15,16),BODY,True,"c",2)
            txt(c,"MILLONES DE USUARIOS → ENORME VALOR COMERCIAL",1500,920,24,AMBER,a*A*pr(u,19,20.4),HEAD,True,"c")
    B=fade(u,22.6,33.4,d=.7)
    if B>0:
        glow(c,960,330,300,AMBER,.2*a*B); txt(c,"DATOS",960,350,64,AMBER,a*B,HEAD,True,"c",10)
        for i,(x,l,s0) in enumerate(((380,"FRAUDES",25.0),(960,"GESTIÓN DE RIESGOS",27.0),(1540,"SEÑALES DE PROBLEMAS DE JUEGO",29.4))):
            t=pr(u,s0,s0+1); card(c,x-250,560,500,300,(.12,.14,.19),a*B*t,18,False); arrow(c,960+(x-960)*.3,400,x,550,AMBER,4,a*B*t,14)
            if i==0:
                c.set_source_rgba(*CREAM,a*B*t); c.set_line_width(10); c.arc(x-20,690,50,0,6.28); c.stroke(); line(c,x+16,726,x+70,780,CREAM,12,a*B*t)
            elif i==1:
                c.set_source_rgba(*CREAM,a*B*t*.5); c.set_line_width(12); c.arc(x,740,90,math.pi,2*math.pi); c.stroke(); an=math.pi+math.pi*.55; line(c,x,740,x+math.cos(an)*80,740+math.sin(an)*80,RED,8,a*B*t)
            else:
                c.set_source_rgba(*RED,a*B*t); c.set_line_width(8); c.move_to(x-120,720)
                for q in range(0,241,6): c.line_to(x-120+q,720-(40*math.sin(q*.12))*(1 if 90<q<150 else .15))
                c.stroke()
            txt(c,l,x,830,22,CREAM,a*B*t,HEAD,True,"c",1)
    C=fade(u,33.0,99,d=.7)
    if C>0:
        x=560; c.set_source_rgba(*CREAM,a*C); c.move_to(x-230,500); c.line_to(x,330); c.line_to(x+230,500); c.close_path(); c.fill(); rect(c,x-215,500,430,24,CREAM,a*C)
        for i in range(4): rect(c,x-180+i*100,420,36,80,mix(CREAM,INKC,.4),a*C,2)
        txt(c,"ALGUNOS REGULADORES EXIGEN",x,600,26,CREAM,a*C*pr(u,34,35),HEAD,True,"c"); txt(c,"MECANISMOS PARA IDENTIFICAR SEÑALES DE RIESGO",x,640,20,CREAM,a*C*pr(u,35,36),BODY,True,"c",2)
        arrow(c,820,470,1180,470,AMBER,6,a*C*pr(u,36,37)); body(c,1330,860,360,col=INKC,acc=(.45,.6,.8),al=a*C)
        c.set_source_rgba(.4,.8,.6,a*C*pr(u,37,39)); c.set_line_width(10); x2=1330; c.move_to(x2,430); c.curve_to(x2+160,440,x2+170,540,x2,640); c.curve_to(x2-170,540,x2-160,440,x2,430); c.stroke()
        txt(c,"PROTEGER A SUS CONSUMIDORES",1330,930,22,CREAM,a*C*pr(u,38,39),HEAD,True,"c",2)
    finish(c,g)
@reg
def blackbox(c,g):
    u=g-1201.8; stage(c,(.12,.16,.22),(.03,.05,.09)); a=fade(u,0,99,d=.6)
    wl=470; rect(c,0,wl,W,H-wl,(.05,.09,.15),a*.7)
    line(c,0,wl,W,wl,(.5,.7,1),3,a*.8)
    phone(c,960,wl-150,.55,a,lines=pr(u,.5,2)); txt(c,"LA APLICACIÓN QUE VEMOS",960,wl-345,20,CREAM,a*pr(u,.6,1.6),BODY,True,"c",4) if False else None
    k=pr(u,3.4,6.0)
    # parte visible bajo el agua
    c.set_source_rgba(.55,.7,.95,a*.22*k); c.move_to(760,wl); c.line_to(1160,wl); c.line_to(1500*k+960*(1-k),wl+420*k); c.line_to(420*k+960*(1-k),wl+420*k); c.close_path(); c.fill()
    for i,(l,t0) in enumerate((("¿CÓMO SE UTILIZA?",4.4),("¿CON QUÉ PROPÓSITO?",6.2),("¿BAJO QUÉ SUPERVISIÓN?",8.0))):
        pill(c,l,960,200+i*70,(.15,.2,.3) if True else None,CREAM,a*pr(u,t0,t0+.8),26,"c",26)
    # núcleo oscuro
    h_=pr(u,9.8,12.4)
    if h_>0:
        c.set_source_rgba(.02,.03,.05,a*h_*.92); c.move_to(660,wl+190); c.line_to(1260,wl+190); c.line_to(1380,wl+410); c.line_to(540,wl+410); c.close_path(); c.fill()
        c.save(); c.rectangle(540,wl+190,840,230); c.clip()
        for i in range(-10,40): line(c,540+i*40,wl+420,540+i*40+160,wl+190,(.3,.4,.6),2,a*h_*.35)
        c.restore(); txt(c,"?",960,wl+350,120,(.6,.7,.9),a*h_*.8,HEAD,True,"c"); txt(c,"ALGORITMOS INTERNOS: NO LOS CONOCEMOS",960,wl+450,24,CREAM,a*h_,HEAD,True,"c",3)
    d=pr(u,14.6,16.6)
    if d>0:
        for i in range(4):
            x=700+i*170; y=wl+90+ (i%2)*30; card(c,x-60,y-40,120,150,(.92,.9,.84),a*d*pr(u,14.8+i*.4,15.6+i*.4),8,False)
            for j in range(4): rect(c,x-44,y-20+j*24,88,8,INKC,a*d*.3,3)
        txt(c,"DOCUMENTOS PÚBLICOS",960,wl+10-20,22,(.85,.95,1),a*d,BODY,True,"c",4) if False else txt(c,"DOCUMENTOS PÚBLICOS",960,wl+240+210,1,CREAM,0)
        txt(c,"SUS DOCUMENTOS PÚBLICOS PERMITEN OBSERVAR UNA INDUSTRIA MUCHO MÁS COMPLEJA",960,1000,26,CREAM,a*d,HEAD,True,"c")
    txt(c,"LA TECNOLOGÍA, POR SÍ MISMA, NO ES NECESARIAMENTE EL PROBLEMA",960,120,34,CREAM,a*(1-pr(u,3.6,4.6)),HEAD,True,"c")
    finish(c,g)
@reg
def mxreg(c,g):
    u=g-1228.5; light(c); a=fade(u,0,99,d=.6)
    A=fade(u,0,12.8,d=.7)
    if A>0:
        y=620; line(c,160,y,1760,y,INKC,4,a*A)
        card(c,180,380,260,200,(.99,.97,.92),a*A*pr(u,.4,1.4),12); txt(c,"1947",310,500,70,INKC,a*A*pr(u,.8,1.8),HEAD,True,"c"); txt(c,"LEY FEDERAL DE JUEGOS Y SORTEOS",310,650,20,INKC,a*A*pr(u,1.4,2.4),BODY,True,"c",1)
        k=lin(u,2.6,6.0); arrow(c,460,y,lerp(460,1180,k),y,RED,8,a*A*pr(u,2.6,3.0)); txt(c,"DÉCADAS",820,y-30,34,RED,a*A*pr(u,3.4,4.4),HEAD,True,"c",8)
        for i,(l,x) in enumerate((("TELÉFONOS INTELIGENTES",1280),("REDES SOCIALES",1480),("INTELIGENCIA ARTIFICIAL",1680))):
            t=pr(u,6.0+i*1.8,6.9+i*1.8)
            if i==0: phone(c,x,430-(1-t)*60,.45,a*A*t,screen=(.12,.18,.3),lines=1)
            elif i==1: card(c,x-70,340-(1-t)*60,140,120,NAVY,a*A*t,30); circ(c,x-30,520-(1-t)*60,0,INKC,0)
            else: rect(c,x-60,350-(1-t)*60,120,120,INKC,a*A*t,10); rect(c,x-30,380-(1-t)*60,60,60,RED,a*A*t,6)
            circ(c,x,y,10,RED,a*A*t); txt(c,l,x,y+60+ (i%2)*34,16,INKC,a*A*t,BODY,True,"c",1)
    B=fade(u,12.2,23.0,d=.7)
    if B>0:
        clockface(c,560,500,170,lin(u,12.6,22)*2,a*B,INKC); txt(c,"CUALQUIER MOMENTO DEL DÍA",560,740,24,INKC,a*B*pr(u,14,15),HEAD,True,"c")
        globe(c,1300,500,200*pr(u,16,17.4),a*B*pr(u,16,17),rot=u*.5,col=INKC,nodes=NODES); txt(c,"UN ENTORNO CADA VEZ MÁS INTERNACIONAL",1300,740,24,INKC,a*B*pr(u,18,19),HEAD,True,"c")
        txt(c,"SUPERVISAR UNA ACTIVIDAD QUE PUEDE DESARROLLARSE DIGITALMENTE",960,170,34,INKC,a*B*pr(u,12.8,13.8),HEAD,True,"c")
    C=fade(u,22.4,32.8,d=.7)
    if C>0:
        bx,by=960,330; k=pr(u,22.8,24.0)
        c.set_source_rgba(*INKC,a*C*k); c.move_to(bx-220,by+120); c.line_to(bx,by-40); c.line_to(bx+220,by+120); c.close_path(); c.fill(); rect(c,bx-200,by+120,400,24,INKC,a*C*k)
        for i in range(4): rect(c,bx-150+i*100,by+40,34,80,mix(INKC,CREAM,.3),a*C*k,2)
        txt(c,"SUPERVISIÓN",bx,by+190,24,INKC,a*C*k,HEAD,True,"c",6)
        for i,(x,l,s0) in enumerate(((360,"¿CÓMO SE PROTEGE AL CONSUMIDOR?",23.6),(960,"¿CÓMO SE LIMITA EL ACCESO DE LOS MENORES?",26.4),(1560,"¿CÓMO SE GARANTIZA LA TRANSPARENCIA DE LAS CONDICIONES?",29.4))):
            t=pr(u,s0,s0+1); arrow(c,bx+(x-bx)*.3,by+170,x,640,RED,4,a*C*t,14); card(c,x-250,650,500,170,(.99,.97,.92),a*C*t,16)
            words=l.split(); mid=len(words)//2+1; txt(c,"  ".join([" ".join(words[:mid])]),x,720,24,INKC,a*C*t,HEAD,True,"c"); txt(c," ".join(words[mid:]),x,760,24,INKC,a*C*t,HEAD,True,"c")
            if i==0: body(c,x,640,150,col=INKC,acc=GRN,al=a*C*t,sh=False)
            elif i==1: body(c,x-30,640,100,col=INKC,acc=BRK,al=a*C*t,sh=False); rect(c,x+20,540,12,100,RED,a*C*t,4)
            else: card(c,x-50,500,100,130,(.92,.9,.84),a*C*t,6,False); c.set_source_rgba(*RED,a*C*t); c.set_line_width(7); c.arc(x+8,566,26,0,6.28); c.stroke()
    D=fade(u,31.6,99,d=.8)
    if D>0:
        globe(c,960,480,260*pr(u,32,33.6),a*D,rot=u*.4,col=INKC,nodes=NODES); circ(c,960,480,16,RED,a*D*pr(u,33,34))
        txt(c,"PREGUNTAS QUE MÉXICO COMPARTE CON NUMEROSOS PAÍSES",960,860,32,INKC,a*D*pr(u,33,34),HEAD,True,"c")
    finish(c,g,.25,.05)
@reg
def notalways(c,g):
    u=g-1268.6; stage(c,(.075,.075,.085),None); glow(c,960,500,950,(.8,.6,.4),.06); a=fade(u,0,99,d=.6)
    A=fade(u,2.8,7.6,d=.6)
    if A>0:
        txt(c,"EL NEGOCIO QUE SIEMPRE GANA",960,480,84,CREAM,a*A,HEAD,True,"c"); txt(c,"NO EXISTE LITERALMENTE",960,600,84,RED,a*A*pr(u,4.4,5.4),HEAD,True,"c")
        line(c,360,466,1560,466,RED,10,a*A*pr(u,5.4,6.4))
    B=fade(u,6.4,15.6,d=.8)
    if B>0:
        cx,cy,cw,chh=200,250,1500,560
        card(c,cx,cy,cw,chh,(.11,.115,.14),a*B,18,False); txt(c,"RESULTADO DE UNA CASA DE APUESTAS · PARTIDO A PARTIDO · ILUSTRATIVO",cx+30,cy+44,18,GREY,a*B,BODY,True,sp=2)
        zero=cy+300; line(c,cx+30,zero,cx+cw-30,zero,CREAM,2,a*B*.4)
        cost=cy+250; line(c,cx+30,cost,cx+cw-30,cost,AMBER,3,a*B*pr(u,12.4,13.4),[12,8]); txt(c,"GASTOS",cx+cw-40,cost-12,18,AMBER,a*B*pr(u,12.6,13.6),BODY,True,"r",3)
        n=int(lin(u,7.4,22)*60)
        for i in range(n):
            v=(prn(i)-.42)*2.0; hh=v*140; col=RED if hh<0 else (.45,.75,.55); x=cx+50+i*23
            rect(c,x,zero-max(0,hh),16,abs(hh),col,a*B*.95,2) if hh>=0 else rect(c,x,zero,16,abs(hh),col,a*B*.95,2)
        txt(c,"PUEDEN PERDER DINERO",cx+330,cy+520,22,RED,a*B*pr(u,8.6,9.6),HEAD,True,"c"); txt(c,"ERRORES · RESULTADOS DESFAVORABLES · INGRESOS INSUFICIENTES",cx+900,cy+520,20,CREAM,a*B*pr(u,10.6,11.6),BODY,True,"c",1)
    C=fade(u,15.0,99,d=.8)
    if C>0:
        ball(c,520,520,120,a*C); line(c,440,440,600,600,RED,14,a*C*pr(u,16.2,17.2)); line(c,600,440,440,600,RED,14,a*C*pr(u,16.2,17.2))
        txt(c,"SU VENTAJA NO CONSISTE EN CONOCER EL FUTURO",520,720,26,CREAM,a*C*pr(u,16.4,17.4),HEAD,True,"c")
        k=pr(u,19.6,22.4); 
        c.set_source_rgba(*(.5,.8,.6),a*C*k); c.set_line_width(7); c.move_to(900,640)
        for i in range(0,901,12): c.line_to(900+i,640-i*.18-30*math.sin(i*.05)*(1-k*.8)*(i/900))
        c.stroke(); txt(c,"UN MODELO ECONÓMICO ALREDEDOR DE LA INCERTIDUMBRE",1350,720,26,CREAM,a*C*pr(u,19.8,20.8),HEAD,True,"c")
    finish(c,g)
