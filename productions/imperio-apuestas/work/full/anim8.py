from anim7 import *
import random as _r
def _rank(seed):
    L=list(range(1000)); _r.Random(seed).shuffle(L); return L
RK_A=_rank(3); RK_T=_rank(5)
@reg
def demo(c,g):
    u=g-860.8; stage(c,(.055,.12,.09),None,floor=900,fcol=(.05,.09,.07)); glow(c,960,480,900,(.4,.8,.55),.08); a=fade(u,0,99,d=.6)
    A=fade(u,0,17.4,d=.7)
    if A>0:
        tag(c,"MÉXICO · ENCUESTA NACIONAL · 2025",120,150,a*A,RED,24)
        n=int(4_000_000*pr(u,1.0,6.5)); txt(c,"≈ "+fnum(round(n,-3)),960,300,96,CREAM,a*A*pr(u,.6,1.4),HEAD,True,"c"); txt(c,"PERSONAS DE 12 A 65 AÑOS PARTICIPARON EN JUEGOS CON APUESTAS EN LOS ÚLTIMOS 12 MESES",960,360,24,CREAM,a*A*pr(u,5,6),BODY,True,"c",1)
        sp=pr(u,11.2,15.8)
        for i in range(36):
            row,col=divmod(i,12); adult=(i%4!=0); x=200+col*135+ (sp*(-170 if adult else 170)*0)
            xx=lerp(x,(300+ (i*37)%700) if adult else (1300+(i*53)%420),sp)
            hh=lerp(230,250 if adult else 170,sp); yy=lerp(660+row*115,880,sp)
            body(c,xx,yy+ (0 if sp>.5 else 0)- (0 if sp>.5 else 0),hh*(.8 if sp<.5 else 1),col=INKC,acc=[GRN,NAVY,BRK,(.5,.4,.2)][i%4],al=a*A*pr(u,1.5+i*.05,2.2+i*.05),sh=False,rw=2) if row==0 or sp>0 or True else None
        if u>11.2: txt(c,"ADULTOS · 18 A 65",520,960,22,CREAM,a*A*sp,BODY,True,"c",3); txt(c,"ADOLESCENTES · 12 A 17",1500,960,22,CREAM,a*A*sp,BODY,True,"c",3)
    B=fade(u,16.6,36.0,d=.7)
    if B>0:
        for side,(x0,rk,n,lab,tgt,t0) in enumerate(((330,RK_A,39,"ADULTOS · 18 A 65 AÑOS","3,9 %",17.4),(1130,RK_T,69,"ADOLESCENTES · 12 A 17 AÑOS","6,9 %",26.4))):
            hl=set(rk[:int(n*pr(u,t0+1,t0+6))]); tt=pr(u,t0,t0+1)
            for i in range(1000):
                cc,rr=i%25,i//25; hot=i in hl
                circ(c,x0+cc*22,260+rr*14,(5.4 if hot else 3.6),RED if hot else CREAM,a*B*tt*(1 if hot else .35))
            txt(c,lab,x0+264,200,22,CREAM,a*B*tt,BODY,True,"c",3)
            k=int(lin(u,t0+1,t0+6)*n); val=n/10*pr(u,t0+1,t0+6)
            txt(c,f"{fnum(val,1)} %",x0+264,900,92,RED if side else CREAM,a*B*tt,HEAD,True,"c")
        txt(c,"CADA PUNTO = 1 DE CADA 1 000 PERSONAS",960,980,18,CREAM,a*B*.7,BODY,True,"c",3)
        k=pr(u,32.2,33.4)
        if k>0: pill(c,"≈ 1,8 VECES MÁS · CONSIDERABLEMENTE SUPERIOR",960,120,RED,CREAM,a*B*k*(1-pr(u,35.2,36)),26,"c",30)
    C=fade(u,35.2,47.8,d=.7)
    if C>0:
        pill(c,"JUEGOS CON APUESTAS EN GENERAL",960,200,(.16,.2,.18),CREAM,a*C,28,"c",30)
        for i,(t,s) in enumerate((("QUE TODOS ESOS ADOLESCENTES UTILIZARAN PLATAFORMAS DEPORTIVAS",37.2),("QUE LA PUBLICIDAD FUERA LA CAUSA DIRECTA DE SU PARTICIPACIÓN",41.2))):
            y=420+i*200; k=pr(u,s,s+.9); card(c,260,y,1400,130,(.14,.2,.17),a*C*k,16,False); txt(c,"NO DEMUESTRA",300,y+50,22,RED,a*C*k,BODY,True,sp=4); txt(c,t,300,y+96,30,CREAM,a*C*k,HEAD)
    D=fade(u,47.4,99,d=.7)
    if D>0:
        rect(c,1100,380,380,24,(.12,.1,.09),a*D); 
        body(c,540,860,420,col=INKC,acc=NAVY,sit=True,al=a*D); body(c,800,860,260,col=INKC,acc=GRN,al=a*D,sit=False); body(c,900,860,350,col=INKC,acc=BRK,al=a*D,face=-1)
        rect(c,1200,420,420,260,(.03,.03,.04),a*D,12); pitch_top(c,1214,434,392,232,a*D)
        for i,(x,y) in enumerate(((1100,360),(1680,360),(1100,720),(1680,720))): adpanel(c,x,y,170,100,a*D*pr(u,50.6+i*.6,51.4+i*.6),hot=.5)
        txt(c,"¿QUÉ OCURRE CUANDO LAS NUEVAS GENERACIONES CRECEN",960,150,32,CREAM,a*D*pr(u,50,51),HEAD,True,"c"); txt(c,"OBSERVANDO LAS APUESTAS COMO PARTE HABITUAL DEL ENTRETENIMIENTO?",960,196,32,CREAM,a*D*pr(u,52.4,53.4),HEAD,True,"c")
    finish(c,g)
@reg
def culture(c,g):
    u=g-917.4; stage(c,(.06,.115,.09),None,floor=900); glow(c,960,480,900,(.4,.8,.5),.08); a=fade(u,0,99,d=.6)
    A=fade(u,0,11.0,d=.7)
    if A>0:
        tag(c,"ORGANIZACIÓN MUNDIAL DE LA SALUD",120,150,a*A,RED,24); txt(c,"LA PROMOCIÓN INTENSIVA DEL JUEGO A TRAVÉS DEL DEPORTE E INTERNET",120,210,34,CREAM,a*A*pr(u,.8,1.8),HEAD)
        rect(c,300,300,820,470,(.03,.03,.04),a*A,14); pitch_top(c,320,320,780,430,a*A)
        ball(c,710+260*math.sin(u*1.5),535+110*math.sin(u*2.2),12,a*A)
        n=int(pr(u,1.5,9.0)*8)
        for i in range(8):
            x=[330,880,330,880,590,330,880,590][i]; y=[330,330,640,640,330,490,490,640][i]
            if i<n: adpanel(c,x,y,200,100,a*A*pr(u,1.6+i*.9,2.3+i*.9),hot=.4)
        body(c,1450,860,330,col=INKC,acc=(.45,.6,.8),al=a*A,face=-1); rect(c,1220,560,10,0,CREAM,0)
        txt(c,"NORMALIZACIÓN",1450,300,24,CREAM,a*A*pr(u,2,3),BODY,True,"c",4); rect(c,1250,330,400,24,(.15,.2,.18),a*A,12); rect(c,1250,330,400*pr(u,2.5,10),24,RED,a*A,12); txt(c,"ENTRE NIÑOS Y ADOLESCENTES · CONCEPTUAL",1450,390,16,CREAM,a*A*.7,BODY,True,"c",2)
    B=fade(u,10.4,18.0,d=.7)
    if B>0:
        txt(c,"SOCIEDADES DONDE EL FÚTBOL TIENE UNA ENORME IMPORTANCIA CULTURAL",960,170,34,CREAM,a*B,HEAD,True,"c")
        for r_ in range(2):
            for i in range(14):
                x=180+i*115+(r_*50); y=700+r_*110; t=pr(u,11+i*.1,11.8+i*.1)
                body(c,x,y,230-r_*20,col=INKC,acc=[GRN,(.9,.9,.88),BRK][(i+r_)%3],hands={'L':(x-30,y-250+ (math.sin(u*5+i)*20)),'R':(x+30,y-250-(math.sin(u*5+i)*20))},al=a*B*t,sh=False,rw=2)
    C=fade(u,17.4,99,d=.7)
    if C>0:
        rect(c,360,690,1200,180,(.17,.13,.10),a*C,28)
        for x,hh,ac,gr in ((560,340,(.5,.5,.55),True),(780,380,GRN,False),(1000,300,BRK,False),(1220,220,NAVY,False)):
            body(c,x,860,hh,col=INKC,acc=ac,sit=True,gray=gr,glass=gr,al=a*C*pr(u,18,19))
        for i,(l,x,y) in enumerate((("TRADICIÓN FAMILIAR",560,300),("AMIGOS",960,240),("IDENTIDAD",1360,300))):
            t=pr(u,19.4+i*1.4,20.4+i*1.4)*(1-pr(u,26,27)); pill(c,l,x,y,(.14,.2,.17),CREAM,a*C*t,26,"c",28); line(c,x,y+20,x,y+110,CREAM,2,a*C*t*.5,[4,6])
    D=fade(u,26.0,99,d=.7)
    if D>0:
        pill(c,"CONVIVE CON UNA INDUSTRIA COMERCIAL QUE BUSCA ATRAER CONSUMIDORES",960,170,RED,CREAM,a*D*pr(u,27,28),26,"c",30)
        for i,(x,y) in enumerate(((140,300),(1580,300),(140,520),(1580,520),(150,740),(1570,740))):
            s_=pr(u,27+i*.8,28.4+i*.8); adpanel(c,lerp(x-400*(1 if x<900 else -1),x,s_),y,200,110,a*D*s_,hot=.5)
    finish(c,g)
@reg
def twodata(c,g):
    u=g-978.1; stage(c,(.07,.09,.13),None,floor=920); glow(c,960,480,900,(.5,.6,1),.08); a=fade(u,0,99,d=.6)
    txt(c,"DATOS",960,150,64,CREAM,a*pr(u,0,1),HEAD,True,"c",12)
    A=fade(u,.8,99,d=.6)
    tag(c,"ANTES: ACONTECIMIENTOS DEPORTIVOS",140,250,a*A,RED,22); pitch_top(c,140,290,420,260,a*A); ball(c,350+120*math.sin(u*1.5),420+60*math.sin(u*2.1),10,a*A)
    arrow(c,580,420,700,420,CREAM,5,a*A*pr(u,2.5,3.5)); 
    for i,h in enumerate((90,170,130)): rect(c,730+i*70,550-h*pr(u,3.5+i*.4,4.5+i*.4),50,h*pr(u,3.5+i*.4,4.5+i*.4),(.5,.65,.9),a*A,5)
    txt(c,"PROBABILIDADES",800,590,20,CREAM,a*A*pr(u,4,5),BODY,True,"c",3)
    B=fade(u,6.6,99,d=.6)
    if B>0:
        tag(c,"HOY, TAMBIÉN: COMPORTAMIENTO DE USUARIOS",1020,250,a*B,RED,22)
        body(c,1150,860,360,col=INKC,acc=(.45,.6,.8),hands={'L':(1100,640),'R':(1190,610)},face=1,al=a*B); phone(c,1195,610,.3,a*B,lines=1)
        for i in range(36):
            tt=((u*.5+i*.07)%1.0); x=lerp(1230,1760,tt); y=620-80*math.sin(tt*math.pi)*(1+(i%3)*.5)+ (i%5-2)*12; circ(c,x,y,5,AMBER,a*B*(1-tt)*.9)
        for j,l in enumerate(("HORARIOS","TRANSACCIONES","PATRONES")):
            pill(c,l,1500,330+j*60,(.15,.18,.26),CREAM,a*B*pr(u,8+j*1.2,8.8+j*1.2),18,"l",16)
    finish(c,g)
@reg
def clientrisk(c,g):
    u=g-999.0; stage(c,(.07,.09,.13),None,floor=900); glow(c,960,480,900,(.5,.6,1),.07); a=fade(u,0,99,d=.6)
    A=1-pr(u,6.0,7.0); tilt=lerp(-1,1,pr(u,1.8,4.6))*.22
    cx,cy=960,560; line(c,cx,cy,cx,860,CREAM,8,a*A); rect(c,cx-150,860,300,20,(.3,.3,.34),a*A,6)
    for sd in (-1,1):
        ex=cx+sd*420*math.cos(tilt); ey=cy+sd*420*math.sin(tilt)*-1*-1
    line(c,cx-420*math.cos(tilt),cy+420*math.sin(tilt),cx+420*math.cos(tilt),cy-420*math.sin(tilt),CREAM,8,a*A)
    lx,ly=cx-420*math.cos(tilt),cy+420*math.sin(tilt); rx,ry=cx+420*math.cos(tilt),cy-420*math.sin(tilt)
    for (x,y,l,col) in ((lx,ly,"OPORTUNIDAD COMERCIAL",GRN),(rx,ry,"RIESGO PARA EL NEGOCIO",BRK)):
        line(c,x,y,x,y+90,CREAM,3,a*A); card(c,x-190,y+90,380,150,col,a*A,16); txt(c,l,x,y+175,24,CREAM,a*A,HEAD,True,"c",2)
    for i in range(4): tok(c,lx-110+i*70,ly+70,26,"$",AMBER,a*A*(1-pr(u,2.2+i*.2,3.6)))
    body(c,cx,540,300,col=INKC,acc=mix(GRN,BRK,pr(u,3,4.6)),al=a*A,sh=False)
    txt(c,"¿QUÉ SUCEDE CUANDO EL CLIENTE DEJA DE SER UNA OPORTUNIDAD?",960,150,32,CREAM,a*A*pr(u,.2,1.2),HEAD,True,"c")
    B=fade(u,6.4,99,d=.8)
    if B>0:
        k=pr(u,6.6,8.0); card(c,560,260+(1-k)*200,800,520,(.94,.91,.85),a*B,10); tag(c,"GRAN BRETAÑA · 2025",620,330+(1-k)*200,a*B,RED,24); txt(c,"INVESTIGACIÓN PUBLICADA",620,400+(1-k)*200,46,INKC,a*B,HEAD)
        for j in range(6): rect(c,620,450+(1-k)*200+j*40,[600,520,560,420,580,300][j],14,INKC,a*B*.2,6)
        mx=lerp(1200,900,pr(u,8.6,10.4)); my=lerp(700,600,pr(u,8.6,10.4)); c.set_source_rgba(*RED,a*B); c.set_line_width(9); c.arc(mx,my,70,0,6.28); c.stroke(); line(c,mx+50,my+50,mx+110,my+110,RED,12,a*B)
    finish(c,g)
@reg
def ukintro(c,g):
    u=g-1015.1; light(c); a=fade(u,0,99,d=.6)
    k=pr(u,.2,1.4); card(c,160,250+(1-k)*-60,300,340,(.99,.97,.92),a*k,14); rect(c,160,250+(1-k)*-60,300,80,RED,a*k,14); txt(c,"JULIO",310,308,40,CREAM,a*k,HEAD,True,"c",5); txt(c,"23",310,480,150,INKC,a*k,HEAD,True,"c"); txt(c,"2025",310,560,38,INKC,a*k,HEAD,True,"c")
    kk=pr(u,2.2,3.4); bx,by=960,430
    c.set_source_rgba(*INKC,a*kk); c.move_to(bx-280,by+150); c.line_to(bx,by-70); c.line_to(bx+280,by+150); c.close_path(); c.fill(); rect(c,bx-260,by+150,520,30,INKC,a*kk)
    for i in range(5): rect(c,bx-220+i*92,by+50,40,100,mix(INKC,CREAM,.3),a*kk,3)
    txt(c,"REGULADOR",bx,by+240,28,INKC,a*kk,HEAD,True,"c",6); txt(c,"APUESTAS EN GRAN BRETAÑA",bx,by+275,18,GREY,a*kk,BODY,True,"c",3)
    B=pr(u,9.6,10.6)
    if B>0:
        for i in range(5):
            y=240+i*115; t=pr(u,9.8+i*.45,10.6+i*.45); card(c,1500,y,300,84,(.99,.97,.92),a*t,12); txt(c,"OPERADOR",1650,y+52,22,INKC,a*t,BODY,True,"c",3)
            for q in range(3):
                tt=((u-10-i*.3)*.7+q*.33)%1.0
                if u>10.6: rect(c,lerp(1480,1250,tt)-18,y+30,36,26,AMBER,a*t*(1-tt)*.0+a*t*.9,4)
        txt(c,"INFORMACIÓN SOLICITADA A VARIOS DE LOS PRINCIPALES OPERADORES",1100,160,24,INKC,a*pr(u,9.8,10.8),HEAD,True,"c")
    C=pr(u,14.2,15.2)*(1-pr(u,19.0,19.8))
    if C>0:
        card(c,300,740,640,110,(.99,.97,.92),a*C,14); txt(c,"¿CUÁNTO DINERO GENERARON?",620,808,28,INKC,a*C,HEAD,True,"c"); line(c,320,796,920,796,RED,7,a*C*pr(u,16.4,17.6))
    D=pr(u,19.8,21.0)
    if D>0:
        card(c,120,700,1280,170,INKC,a*D,16); txt(c,"¿QUÉ SUCEDÍA CON DETERMINADAS CUENTAS DE SUS CLIENTES?",760,800,36,CREAM,a*D,HEAD,True,"c")
        for i in range(6): rect(c,140+i*66,640,50,34,AMBER,a*D*pr(u,21+i*.3,21.6+i*.3),5)
    finish(c,g,.25,.05)
