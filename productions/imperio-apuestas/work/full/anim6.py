from anim5 import *
@reg
def attention(c,g):
    u=g-530.6; stage(c,(.07,.085,.11),None,floor=960); a=fade(u,0,99,d=.6)
    glow(c,960,520,900,(.5,.6,1),.08); c.save(); c.translate(0,90)
    # empresa y flujo hacia paneles
    A=1-pr(u,10.0,10.8)
    if A>0:
        rect(c,160,520,280,300,(.16,.17,.21),a*A,12); rect(c,180,540,240,60,(.9,.9,.85),a*A*.15,6); txt(c,"VENTAJA",300,670,28,CREAM,a*A,HEAD,True,"c",4); txt(c,"POTENCIAL",300,710,28,CREAM,a*A,HEAD,True,"c",4)
        panels=[(1000,200),(1380,330),(1000,520),(1380,650)]
        for i,(x,y) in enumerate(panels):
            t=pr(u,1.0+i*.9,1.8+i*.9); adpanel(c,x,y,300,170,a*A*t,hot=.6*math.sin(u*3+i)**2)
            for j in range(6):
                tt=((u*.55+j/6+i*.13)%1.0); 
                if t>.8: circ(c,lerp(440,x,tt),lerp(640,y+85,tt)-90*math.sin(tt*math.pi),9,(.9,.72,.38),a*A*.85)
        for q in range(3): txt(c,"¿POR QUÉ?",600+q*230,260+(q%2)*70,38,RED,a*A*pr(u,4.6+q*.5,5.6+q*.5)*(.7+.3*math.sin(u*4+q)),HEAD,True,"c")
        txt(c,"TANTA INVERSIÓN EN PUBLICIDAD",960,950,26,CREAM,a*A*pr(u,3,4),BODY,True,"c",6)
    B=fade(u,9.6,16.6,d=.7)
    if B>0:
        rect(c,560,230,800,470,(.04,.04,.05),a*B,14); pitch_top(c,580,250,760,430,a*B,(.09,.26,.18))
        ball(c,960+240*math.sin(u*1.6),465+110*math.sin(u*2.4),12,a*B)
        k=pr(u,11.0,12.2); rect(c,580,612-0,760,68,(.12,.12,.14),a*B*k,0); rect(c,610,628,500,12,CREAM,a*B*k*.35,6); rect(c,610,650,320,12,CREAM,a*B*k*.25,6); txt(c,"DURANTE LOS PARTIDOS",960,760,28,CREAM,a*B*k,BODY,True,"c",6)
        # competidores
        for i in range(4):
            t=pr(u,12.6+i*.5,13.4+i*.5); ang=i*math.pi/2+.4; x=960+math.cos(ang)*520*(1-.0); y=470+math.sin(ang)*210
            if t>0:
                rect(c,x-60,y-34,120,68,(.16,.17,.21),a*B*t,10); arrow(c,lerp(x,960+(x-960)*.45,t),lerp(y,470+(y-470)*.45,t),960+(x-960)*.45,470+(y-470)*.45,(.9,.72,.38),4,a*B*t,14)
        txt(c,"COMPITEN POR ATRAER NUEVOS CLIENTES",960,850,26,CREAM,a*B*pr(u,13.2,14.2),BODY,True,"c",4)
    C=fade(u,16.0,21.8,d=.7)
    if C>0:
        phone(c,960,470,1.5,a*C,lines=1,on=1); txt(c,"0",960,520,120,CREAM,a*C*.9,HEAD,True,"c"); txt(c,"USUARIOS",960,566,22,CREAM,a*C*.7,BODY,True,"c",6)
        for i in range(8):
            t=pr(u,17+i*.1,17.6+i*.1); x=450+(i%4)*0+ (i<4)*0
        txt(c,"UNA VENTAJA POTENCIAL NO SIRVE SI NADIE USA EL PRODUCTO",960,880,28,CREAM,a*C*pr(u,17.2,18.4),BODY,True,"c",3)
        glow(c,960,470,380,RED,.08*a*C)
    D=fade(u,21.2,99,d=.6)
    if D>0:
        # VOLUMEN: figuras entran al embudo
        x0=330; txt(c,"VOLUMEN",x0,220,34,CREAM,a*D*pr(u,21.4,22.2),HEAD,True,"c",6)
        c.set_source_rgba(.9,.72,.38,.35*a*D); c.move_to(x0-170,270); c.line_to(x0+170,270); c.line_to(x0+40,520); c.line_to(x0-40,520); c.close_path(); c.fill()
        for i in range(9):
            tt=((u*.5+i/9)%1.0); xx=x0-150+(i%3)*150+ (1-tt)*0; circ(c,x0-120+ (i*53)%240*1+0, lerp(150,520,tt)+40,10,CREAM,a*D*pr(u,21.6,22.4)*(.9-.5*tt))
        # FRECUENCIA: bucle
        x1=960; txt(c,"FRECUENCIA",x1,220,34,CREAM,a*D*pr(u,23.8,24.6),HEAD,True,"c",6)
        for k in range(5):
            ang=u*2.0+k*1.256; circ(c,x1+math.cos(ang)*110,420+math.sin(ang)*110,12,RED,a*D*pr(u,24,25))
        c.set_source_rgba(*CREAM,.3*a*D*pr(u,24,25)); c.set_line_width(3); c.arc(x1,420,110,0,2*math.pi); c.stroke()
        # REGRESO
        x2=1590; txt(c,"REGRESO",x2,220,34,CREAM,a*D*pr(u,26.2,27.0),HEAD,True,"c",6)
        tt=((u-26.2)*.35)%1.0
        if u>26.2:
            body(c,x2-150+260*math.sin(min(1,tt*1.1)*math.pi/1.0)*0,520,200,col=(.07,.07,.08),acc=(.4,.55,.85),al=a*D,sh=False)
            c.set_source_rgba(*CREAM,.6*a*D); c.set_line_width(5); c.arc(x2,380,110,math.pi*.9,math.pi*2.15); c.stroke(); arrow(c,x2+98,330,x2+120,380,CREAM,5,a*D,16)
    c.restore(); finish(c,g)
@reg
def dopa(c,g):
    u=g-634.0; stage(c,(.14,.095,.075),None); glow(c,960,520,800,(1,.6,.3),.10); a=fade(u,0,99,d=.6)
    A=1-pr(u,4.0,4.8)
    if A>0:
        circ(c,960,470,170,(.95,.8,.45),a*A); 
        circ(c,905,430,16,INKC,a*A); circ(c,1015,430,16,INKC,a*A); c.set_source_rgba(*INKC,a*A); c.set_line_width(10); c.arc(960,490,90,.25,math.pi-.25); c.stroke()
        k=pr(u,1.8,2.6); line(c,780,290,1140,650,RED,22,a*A*k); line(c,1140,290,780,650,RED,22,a*A*k)
        txt(c,"NO ES UN INTERRUPTOR DE FELICIDAD",960,800,36,CREAM,a*A*pr(u,1.0,2.0),HEAD,True,"c")
    B=fade(u,4.2,11.2,d=.7)
    if B>0:
        y0=700; x0=300; x1=1620
        line(c,x0,y0,x1,y0,CREAM,3,a*B*.4)
        for x,l in ((x0+80,"SEÑAL"),(x0+560,"ESPERA"),(x0+1040,"RESULTADO")): txt(c,l,x,y0+54,24,CREAM,a*B,BODY,True,"c",5)
        # expectativa
        E=lambda t: 420 if t<7.6 else lerp(420,330,pr(t,8.2,9.0))
        ey=E(u); line(c,x0+380,ey,x0+700,ey,AMBER,5,a*B,[12,8]); txt(c,"LO ESPERADO",x0+540,ey-24,22,AMBER,a*B,BODY,True,"c",3)
        # onda de anticipación
        c.set_source_rgba(*AMBER,a*B*.8); c.set_line_width(4); c.move_to(x0+380,y0-120)
        for i in range(0,321,8): c.line_to(x0+380+i,y0-120-ey*0+(-40*math.sin(i*.06-u*5))*math.sin(i/320*math.pi))
        c.stroke()
        # resultado
        r_=pr(u,6.0,6.9); target=250 if u<7.8 else 520
        ry=lerp(110,target,pr(u,5.4,6.4)) if u<7.8 else lerp(110,520,pr(u,7.9,8.6))
        circ(c,x0+1040,ry+ (0 if u<7.8 else 0),30,RED,a*B*pr(u,5.2,5.8)); 
        d=(target-ey) if u<7.8 else 520-330
        if u>6.2: arrow(c,x0+900,ey,x0+900,ry,RED,6,a*B*pr(u,6.4,7.0)); txt(c,"DIFERENCIA",x0+850,(ey+ry)/2,20,RED,a*B*pr(u,6.6,7.2),BODY,True,"r",3)
        if u>8.2: txt(c,"LA EXPECTATIVA SE AJUSTA",x0+540,ey+60,22,CREAM,a*B*pr(u,8.8,9.6),BODY,True,"c",3)
    C=fade(u,10.8,99,d=.7)
    if C>0:
        circ(c,960,500,110+16*math.sin(u*3),AMBER,a*C*.25); circ(c,960,500,60,AMBER,a*C*.8)
        for i in range(26):
            ang=i*2.4+u*.2; r=140+((i*53)%230); circ(c,960+math.cos(ang)*r*1.5,500+math.sin(ang)*r*.65,16,mix(RED,CREAM,(i%4)/6),a*C*.38)
        txt(c,"CON INCERTIDUMBRE, LAS EXPECTATIVAS PESAN MÁS",960,800,32,CREAM,a*C*pr(u,12.4,13.6),HEAD,True,"c")
    concept_tag(c,a); finish(c,g)
@reg
def live(c,g):
    u=g-651.3; stage(c,(.12,.095,.08),None); a=fade(u,0,99,d=.6)
    line(c,960,130,960,960,CREAM,2,a*.2)
    ev=[.12,.33,.5,.74,.9]
    def wave(x0,w,y,amp,now):
        c.set_source_rgba(*CREAM,a*.9); c.set_line_width(4); first=True
        for i in range(0,int(w)+1,6):
            t=i/w
            if t>now: break
            yy=y-amp*(math.sin(t*19)*.5+math.sin(t*37+1)*.3)*(1+sum(math.exp(-((t-e)/.04)**2) for e in ev)*1.4)
            if first: c.move_to(x0+i,yy); first=False
            else: c.line_to(x0+i,yy)
        c.stroke()
    # izq: conocido
    tag(c,"CONOCES EL RESULTADO",130,170,a*pr(u,.2,1),RED,22); tag(c,"LO VES EN DIRECTO",1020,170,a*pr(u,2.0,3),RED,22)
    for e in ev:
        x=130+e*740; line(c,x,300,x,700,CREAM,2,a*.25*pr(u,3.5,4.5),[4,6]); circ(c,x,300,10,CREAM,a*pr(u,3.5,4.5)); 
        x=1020+e*740; line(c,x,300,x,700,CREAM,2,a*.25*pr(u,3.5,4.5),[4,6]); circ(c,x,300,10,CREAM,a*pr(u,3.5,4.5))
    txt(c,"LOS ACONTECIMIENTOS SON LOS MISMOS",960,880,30,CREAM,a*pr(u,5.0,6.2)*(1-pr(u,10.5,11.5)),HEAD,True,"c")
    now=lin(u,2.0,21.0)
    amp_l=40; amp_r=60+ (110*pr(u,18.7,21.0))
    wave(130,740,520,amp_l,1.0*pr(u,2.5,10)); wave(1020,740,520,amp_r,now)
    rect(c,130,640,740,10,(.3,.5,.35),a*.5,5); rect(c,130,640,740*pr(u,4,12),10,(.4,.65,.45),a*.9,5)
    txt(c,"EN UNO, SABES LO QUE SUCEDERÁ",500,750,26,CREAM,a*pr(u,11.6,12.8),BODY,True,"c",2)
    # futuro nebuloso a la derecha
    x=1020+now*740
    for i in range(14):
        yy=520+ (i-7)*34; circ(c,x+ 40+((i*37)%90)+ math.sin(u*2+i)*6,yy,12+((i*5)%12),CREAM,a*.18*pr(u,13,14.5))
    txt(c,"EN EL OTRO, AÚN PUEDE OCURRIR ALGO INESPERADO",1390,750,26,CREAM,a*pr(u,13.8,15),BODY,True,"c",2)
    # dinero
    m=pr(u,18.7,19.6)
    if m>0:
        for i in range(10):
            tt=((u*.9+i*.31)%1.0); coin_obj(c,1060+i*66,200+tt*300,22,u*8+i,"$",a*m*(1-tt*.4))
        pill(c,"+ DINERO",1390,260,RED,CREAM,a*m,30,"c",30)
    concept_tag(c,a); finish(c,g)
@reg
def chase2(c,g):
    u=g-714.7; lo=pr(u,13.0,15.0)
    stage(c,mix((.13,.10,.085),(.12,.05,.05),lo),None,floor=860); glow(c,500,520,640,mix((1,.7,.4),(1,.3,.25),lo),.10); a=fade(u,0,99,d=.6)
    # sofá + persona
    rect(c,150,720,520,160,(.17,.13,.10),a,24); rect(c,130,670,80,210,(.14,.10,.08),a,24)
    body(c,380,860,400,col=INKC,acc=mix((.3,.5,.4),(.5,.2,.2),lo),sit=True,hands={'L':(470,610),'R':(500,640)},al=a)
    phone(c,500,590,.34,a,screen=mix((.1,.2,.14),(.25,.08,.08),lo),rot=-.3)
    # frasco
    jx,jy=1050,300; a0=a; a=a0*(1-pr(u,30.6,31.4))
    c.set_source_rgba(*CREAM,a*.8); c.set_line_width(5); c.move_to(jx,jy); c.line_to(jx,jy+300); c.line_to(jx+240,jy+300); c.line_to(jx+240,jy); c.stroke()
    rect(c,jx,jy,240,300,(1,1,1),a*.07)
    n=20 if u<8.3 else max(0,20-int((u-8.3)*4.8))
    for i in range(20):
        if i<n: col_,r_=divmod(i,5); coin_obj(c,jx+34+col_*0+(i%5)*43,jy+270-(i//5)*40,19,0,"",a)
    txt(c,"$200",jx+120,jy+360,48,CREAM,a*pr(u,.3,1.2),HEAD,True,"c"); txt(c,"PARA ENTRETENERSE",jx+120,jy+400,22,CREAM,a*pr(u,.8,1.8),BODY,True,"c",4)
    for i in range(20):
        t0=8.3+i*.18; tt=lin(u,t0,t0+.9)
        if 0<tt<1: coin_obj(c,lerp(jx+34+(i%5)*43,520,tt),lerp(jy+270-(i//5)*40,600,tt)-120*math.sin(tt*math.pi),19,u*10,"",a*(1-tt*.5))
    a=a0
    # emoción sobre la cabeza
    ic=a*pr(u,3,4)
    if lo<.5: 
        card(c,260,200,240,120,(.85,.92,.85),ic*(1-lo*2),26,False); txt(c,"OCIO",380,278,40,GRN,ic*(1-lo*2),HEAD,True,"c",4)
    else:
        card(c,260,200,320,120,(.95,.80,.78),a*(lo*2-1),26,False); txt(c,"¿RECUPERARLO?",420,278,34,RED,a*(lo*2-1),HEAD,True,"c")
        c.set_source_rgba(*RED,a*(lo*2-1)); c.set_line_width(6); c.arc(620,260,36,math.pi*.2,math.pi*1.75); c.stroke(); arrow(c,600,224,574,226,RED,5,a*(lo*2-1),14)
    # decisiones: partir de cero vs condicionada
    D=fade(u,17.0,31.2,d=.7)
    if D>0:
        y1=760; y2=860
        line(c,760,y1,1760,y1,CREAM,2,a*D*.4); line(c,760,y2,1760,y2,CREAM,2,a*D*.4)
        txt(c,"UNA DECISIÓN NUEVA",760,y1-34,20,CREAM,a*D*.8,BODY,True,sp=3); txt(c,"DESPUÉS DE UNA PÉRDIDA",760,y2-34,20,RED,a*D*.9,BODY,True,sp=3)
        p=lin(u,18,24); circ(c,760+p*500,y1,16,CREAM,a*D)
        circ(c,760+p*500,y2,16,RED,a*D); c.set_source_rgba(*RED,a*D*.9); c.set_line_width(4); c.move_to(760+p*500-14,y2); c.curve_to(760+p*500-80,y2+50,760+p*500-120,y2+20,760+p*500-180,y2+36); c.stroke(); circ(c,760+p*500-190,y2+40,26,(.4,.12,.12),a*D); txt(c,"−200",760+p*500-190,y2+48,20,CREAM,a*D,BODY,True,"c")
    E_=fade(u,25.0,31.4,d=.7)
    if E_>0:
        cx,cy=1400,560
        for k in range(3):
            r=60+k*45; c.set_source_rgba(*RED,a*E_*(.8-k*.2)); c.set_line_width(5); c.arc(cx,cy,r,u*(1.2-k*.3),u*(1.2-k*.3)+4.4); c.stroke()
        circ(c,cx,cy,14,RED,a*E_); txt(c,"PERSECUCIÓN DE PÉRDIDAS",cx,cy+240,28,CREAM,a*E_*pr(u,25.4,26.4),HEAD,True,"c")
    F=fade(u,31.0,99,d=.7)
    if F>0:
        for i in range(30):
            ang=(i%10)/10*6.28; x=1100+(i%10)*55; y=380+(i//10)*80; sp=(i in (3,17))
            circ(c,x,y,15,RED if sp else mix(CREAM,GREY,.3),a*F*pr(u,31.4+i*.03,32+i*.03))
        txt(c,"NO TODAS LAS PERSONAS EXPERIMENTAN ESTA SITUACIÓN",1380,560,24,CREAM,a*F*pr(u,33.5,34.6),BODY,True,"c",2)
        txt(c,"UNA ACTIVIDAD RECREATIVA PUEDE TRANSFORMARSE",1380,880,26,CREAM,a*F*pr(u,36,37),HEAD,True,"c")
    finish(c,g)
