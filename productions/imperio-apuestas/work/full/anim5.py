from anim4 import *
def prn(i): return ((i*7919+104729)%10007)/10007.0
def tank(c,x,y,w,h,a=1.0,col=INKC):
    c.set_source_rgba(*col,a*.85); c.set_line_width(4); c.move_to(x,y-20); c.line_to(x,y+h); c.line_to(x+w,y+h); c.line_to(x+w,y-20); c.stroke()
    rect(c,x,y,w,h,(1,1,1),a*.28)
@reg
def overround2(c,g):
    u=g-376.5; light(c); a=fade(u,0,99,d=.6)
    txt(c,"OVERROUND",120,130,56,INKC,a,HEAD,True); rule(c,124,152,200,a); txt(c,"EJEMPLO ILUSTRATIVO · TRES RESULTADOS POSIBLES",120,196,20,GREY,a,BODY,True,sp=3)
    y0=840; pc=5.0  # px por 1 %
    def fill(x,vals,t0,labs,cols,overflow=False,ta=1.0):
        tank(c,x,y0-540,300,540,a*ta); acc=0
        for i,(v,l,cl) in enumerate(zip(vals,labs,cols)):
            k=pr(u,t0+i*1.7,t0+i*1.7+1.5)*ta; hh=v*pc*k
            if hh>0:
                top=y0-acc*pc-hh
                if overflow and i==2:
                    ok=max(0,min(hh,(y0-540)-(top)*(1) ))  # exceso sobre línea 100
                    rect(c,x+6,top,288,hh,cl,a,0)
                    ex=max(0,(y0-100*pc)-top)
                    if ex>0: rect(c,x+6,top,288,ex,RED,a,0); 
                else: rect(c,x+6,top,288,hh,cl,a,0)
                txt(c,f"{l} · {fnum(v)} %",x+150,top+hh/2+8,24,CREAM,a*k,BODY,True,"c")
            acc+=v*k
        return acc
    # línea de 100 %
    line(c,250,y0-100*pc,1450,y0-100*pc,INKC,3,a*.7,[10,8]); txt(c,"100 %",212,y0-100*pc+8,22,INKC,a,BODY,True,"r")
    fill(330,[50,30,25],4.0,["LOCAL","EMPATE","VISITANTE"],[INKC,(.45,.43,.40),(.65,.62,.57)],True)
    txt(c,"PROBABILIDADES IMPLÍCITAS EN LAS CUOTAS",480,y0+60,20,INKC,a*pr(u,4.5,5.5),BODY,True,"c",2)
    s1=pr(u,10.5,11.5)
    txt(c,"suma: 105 %",480,y0-575,34,RED,a*s1,HEAD,True,"c")
    ta=pr(u,12.8,13.8)
    if ta>0:
        fill(1120,[50,30,20],14.0,["LOCAL","EMPATE","VISITANTE"],[INKC,(.45,.43,.40),(.65,.62,.57)],False,ta)
        txt(c,"PROBABILIDADES REALES",1270,y0+60,20,INKC,a*ta,BODY,True,"c",2); txt(c,"suma: exactamente 100 %",1270,y0-570,30,INKC,a*pr(u,19.0,20.0),HEAD,True,"c")
    m=pr(u,22.0,23.5)
    if m>0:
        pul=.5+.5*math.sin(u*5)
        c.set_source_rgba(*RED,a*m*.9); c.set_line_width(4); c.rectangle(330,y0-105*pc,300,5*pc); c.stroke(); arrow(c,700,y0-102*pc-70,640,y0-102*pc-10,RED,5,a*m)
        card(c,680,y0-102*pc-130,330,80,RED,a*m,16,False); txt(c,"MARGEN INCORPORADO",845,y0-102*pc-80,24,CREAM,a*m,HEAD,True,"c",2)
    k=pr(u,31.5,33.0)
    if k>0:
        card(c,1520,300,340,300,(.99,.97,.92),a*k,18); txt(c,"GANANCIA",1690,390,32,INKC,a*k,HEAD,True,"c"); txt(c,"FINAL",1690,430,32,INKC,a*k,HEAD,True,"c"); txt(c,"?",1690,540,110,RED,a*k,HEAD,True,"c")
        txt(c,"≠",1490,470,90,RED,a*k,HEAD,True,"c"); line(c,1440,y0-103*pc,1500,y0-103*pc-80,RED,4,a*k*.6,[8,8])
        txt(c,"MARGEN TEÓRICO ≠ GANANCIAS FINALES",1690,660,19,INKC,a*pr(u,34,35),BODY,True,"c",2)
    finish(c,g,.25,.05)
@reg
def upset(c,g):
    u=g-415.7; stage(c,(.06,.095,.075),None); a=fade(u,0,99,d=.6)
    px,py,pw,ph=260,170,1400,620; pitch_top(c,px,py,pw,ph,a,(.09,.26,.18))
    # jugadores
    home=[(.12,.5),(.28,.22),(.28,.5),(.28,.78),(.45,.3),(.45,.7)]; away=[(.88,.5),(.72,.22),(.72,.5),(.72,.78),(.55,.3),(.55,.7)]
    inj=pr(u,2.4,3.2); red_=pr(u,7.0,7.8)
    for i,(fx,fy) in enumerate(home):
        x=px+fx*pw+14*math.sin(u*1.1+i); y=py+fy*ph+10*math.cos(u*.9+i*2)
        if i==2: x+=0; col=mix((.3,.5,.9),(.4,.4,.42),inj); circ(c,x,y,20,col,a); 
        else: circ(c,x,y,20,(.3,.5,.9),a)
        if i==2 and inj>0:
            line(c,x-14,y-14,x+14,y+14,RED,7,a*inj); line(c,x+14,y-14,x-14,y+14,RED,7,a*inj)
            if inj>.5: txt(c,"LESIÓN",x,y-44,20,CREAM,a,BODY,True,"c",3)
    for i,(fx,fy) in enumerate(away):
        x=px+fx*pw+14*math.sin(u*1.3+i*1.7); y=py+fy*ph+10*math.cos(u*1.0+i)
        al=a*(1-red_) if i==3 else a
        circ(c,x,y,20,(.85,.25,.25),al)
        if i==3 and red_>0: rect(c,x-12,y-60-30*red_,24,34,RED,a*red_,3); txt(c,"EXPULSIÓN",x,y-100,20,CREAM,a*red_,BODY,True,"c",3)
    # error defensivo y gol
    e=pr(u,9.0,11.2)
    if e>0:
        bx=lerp(px+pw*.5,px+pw*.93,e); by=lerp(py+ph*.5,py+ph*.5-30,e)
        ball(c,bx,by,13,a); 
        if u>9.0: txt(c,"ERROR DEFENSIVO",px+pw*.62,py+ph*.2,20,CREAM,a*(1-pr(u,10.5,11)),BODY,True,"c",3)
    # reloj minuto
    mnt=int(lerp(60,90,lin(u,0,11.4))); txt(c,f"{mnt}'",px+pw-30,py-26,36,CREAM,a,HEAD,True,"r")
    if u>11.4: txt(c,"GOL",px+pw*.5,py+ph*.5+10,120,CREAM,pr(u,11.4,12.0)*a*(1-pr(u,13.6,14.4)),HEAD,True,"c",6)
    # barra de expectativa
    fav=lerp(.78,.22,pr(u,11.3,12.6)) if u>10.5 else .78-.34*inj*(u>2) - .12*red_*(u>7)*0 + (.14*pr(u,7,7.8) if False else 0)
    fav=.78-.22*inj+(.06*red_)-.0 if u<10.5 else lerp(.62,.18,pr(u,11.3,12.6))
    bx0,by0,bw=px,py+ph+60,pw
    rect(c,bx0,by0,bw,26,(.2,.2,.22),a,13); rect(c,bx0,by0,bw*fav,26,(.3,.5,.9),a,13); rect(c,bx0+bw*fav,by0,bw*(1-fav),26,(.85,.25,.25),a*.9,13)
    txt(c,"LO QUE PARECÍA DECIDIDO",bx0,by0+64,22,CREAM,a*.8,BODY,True,sp=3); txt(c,"EXPECTATIVA DEL RESULTADO · ILUSTRATIVA",bx0+bw,by0+64,18,CREAM,a*.6,BODY,True,"r",3)
    finish(c,g)
@reg
def risk2(c,g):
    u=g-437.4; light(c,(.12,.13,.16),(.06,.07,.09)); a=fade(u,0,99,d=.6)
    txt(c,"LA GESTIÓN DEL RIESGO",110,120,50,CREAM,a,HEAD); rule(c,114,142,220,a)
    # tablero de obligaciones
    bx,by,bw,bh=140,200,1000,600
    card(c,bx,by,bw,bh,(.10,.115,.14),a,18,False); txt(c,"OBLIGACIONES ECONÓMICAS POR RESULTADO · ILUSTRATIVO",bx+30,by+44,20,GREY,a,BODY,True,sp=2)
    lim=bh*.52; ly=by+bh-60-lim
    line(c,bx+30,ly,bx+bw-30,ly,RED,3,a*pr(u,9,10),[10,8]); txt(c,"LÍMITE PRUDENTE",bx+bw-30,ly-12,18,RED,a*pr(u,9,10),BODY,True,"r",3)
    base=[.55,.30,.40]; cols=[(.35,.55,.85),(.6,.6,.62),(.85,.35,.35)]
    for i,l in enumerate(["LOCAL","EMPATE","VISITANTE"]):
        x=bx+130+i*290; vis=pr(u,5.0+i*1.4,6.4+i*1.4)
        h_=bh*.8*base[i]*vis
        # entrada de apuestas: fichas que caen
        if 5<u<22:
            for j in range(4):
                tt=((u*1.2+i*.37+j*.25)%1.0); 
                if tt<.9: circ(c,x+60,by+60+tt*(bh-120-h_*.9),9,cols[i],a*.8*vis)
        # reequilibrio: la columna visitante crece y luego se compensa
        ex=0
        if i==2: ex=.5*pr(u,7.4,9.0)*(1-pr(u,11.5,13.2))
        if i==0: ex=-.1*pr(u,11.5,13.2)
        h2=bh*.8*(base[i]+ex)*vis
        warn=h2>lim
        rect(c,x,by+bh-60-h2,120,h2,mix(cols[i],RED,.8*warn),a,6); txt(c,l,x+60,by+bh-28,18,CREAM,a*.8,BODY,True,"c",2)
        if warn: txt(c,"!",x+60,by+bh-60-h2-14,40,RED,a,HEAD,True,"c")
    for j,(t,s_) in enumerate([("ESTIMAR PROBABILIDADES",5.6),("VIGILAR OBLIGACIONES",9.6),("ADMINISTRAR CONSECUENCIAS",13.0)]):
        k=pr(u,s_,s_+.8); pill(c,t,1200,300+j*90,(.2,.22,.27) if k<.99 else RED,CREAM,a*k,22,"l",20)
    # una apuesta vs miles
    kk=pr(u,22.8,24.2)
    if kk>0:
        card(c,1200,540,640,300,(.10,.115,.14),a*kk,18,False); n=int(lin(u,23.0,30)*160)
        line(c,1230,690,1810,690,GREY,2,a*kk*.5,[6,6]); pts=[]; s_=0
        for i in range(1,n+1):
            s_+= (1 if prn(i)>.5 else -1); pts.append((1230+i*3.6, 690-s_/i*130*(1 if i<2 else 1)))
        if pts:
            c.set_source_rgba(*CREAM,a*kk); c.set_line_width(3); c.move_to(*pts[0])
            for p in pts[1:]: c.line_to(*p)
            c.stroke()
        txt(c,"UNA APUESTA: MUY INCIERTA  →  MILES: EL CONJUNTO SE ESTABILIZA",1520,880,17,CREAM,a*kk*.85,BODY,True,"c",1)
    txt(c,"NO CONTROLAN EL RESULTADO · ORGANIZAN LA OPERACIÓN",1200,200,20,CREAM,a*pr(u,15,16),BODY,True,sp=2)
    finish(c,g)
@reg
def funnel2(c,g):
    u=g-472.2; light(c); a=fade(u,0,99,d=.6)
    gx0,gy0,sz,gp=220,250,34,7
    A=1-pr(u,19.2,20.2)
    if A>0:
        tag(c,"ESTADOS UNIDOS · 2025 · APUESTAS DEPORTIVAS",120,180,a*A,RED,22)
        mv=pr(u,12.0,16.5)
        for n in range(100):
            r_,c_=divmod(n,10); x=gx0+c_*(sz+gp); y=gy0+r_*(sz+gp)
            appear=pr(u,.4+n*.05,1.0+n*.05)
            red_=(r_==9); 
            if red_:
                hl=pr(u,7.5,9.0); col=mix(INKC,RED,hl); x+=mv*620
            else: col=INKC; x-=0
            if appear>0: rect(c,x,y,sz,sz,col,a*A*appear,5)
        txt(c,"100 USD",gx0+190,gy0-20,36,INKC,a*A*pr(u,1,2),HEAD,True,"c"); txt(c,"APOSTADOS",gx0+190,gy0+520,22,INKC,a*A*pr(u,5,6),BODY,True,"c",4)
        txt(c,"≈ 10 USD",gx0+620+190,gy0+170-60,64,RED,a*A*pr(u,13,14),HEAD,True,"c"); txt(c,"INGRESOS BRUTOS",gx0+620+190,gy0+170-14,24,RED,a*A*pr(u,13.5,14.5),BODY,True,"c",4)
        txt(c,"≈ 90 USD PAGADOS EN PREMIOS (EN EL CONJUNTO)",gx0+190,gy0+560,19,GREY,a*A*pr(u,15,16),BODY,True,"c",2)
    B=fade(u,19.4,27.6,d=.7)
    if B>0:
        outs=[("+",GRN),("−",RED),("+",GRN),("−",RED),("−",RED),("+",GRN),("−",RED),("+",GRN)]
        for i in range(8):
            x=260+i*200; t=pr(u,20+i*.25,21+i*.25)
            body(c,x,560,250,col=INKC,acc=[GRN,NAVY,BRK,(.5,.4,.2)][i%4],al=B*t,face=1 if i%2 else -1,sh=True,rw=2)
            circ(c,x,250,30,outs[i][1],B*t*pr(u,21.5,22.2)); txt(c,outs[i][0],x,262,36,CREAM,B*t*pr(u,21.5,22.2),HEAD,True,"c")
        txt(c,"NO TODOS LOS CLIENTES PIERDEN LO MISMO",960,660,34,INKC,B*pr(u,20,21),HEAD,True,"c")
        for i in range(4):
            x=330+i*330; hh=[110,60,150,85][i]*pr(u,23.8+i*.3,25+i*.3); rect(c,x,820-hh,160,hh,RED,B,5); rect(c,x,820,160,6,INKC,B*.6)
        txt(c,"NI TODAS LAS EMPRESAS OBTIENEN LA MISMA PROPORCIÓN",960,900,26,INKC,B*pr(u,23.8,24.8),BODY,True,"c",2)
    C=fade(u,27.4,43.0,d=.7)
    if C>0:
        rect(c,260,250,1400,110,RED,a*C,12); txt(c,"INGRESOS BRUTOS",960,318,38,CREAM,a*C,HEAD,True,"c",6)
        costs=["EMPLEADOS","LICENCIAS","INFRAESTRUCTURA","IMPUESTOS","PUBLICIDAD","SERVICIOS FINANCIEROS","OTROS COSTOS"]; wd=[150,120,230,180,210,250,160]
        for i,(nm,w_) in enumerate(zip(costs,wd)):
            t=pr(u,28.4+i*1.4,29.4+i*1.4)
            x=260+sum(wd[:i])*0+ (i%4)*350; y=480+(i//4)*180
            rect(c,x,y+(1-t)*-120,330,110,(.99,.97,.92),a*C*t,14); rect(c,x,y+(1-t)*-120,w_*(330/250),110,mix(GREY,RED,.3),a*C*t*.55,14)
            txt(c,nm,x+165,y+(1-t)*-120+66,22,INKC,a*C*t,BODY,True,"c",1)
        t=pr(u,39.0,40.4); card(c,1300+0,660,360,110,(.99,.97,.92),a*C*t,14,False); txt(c,"GANANCIA FINAL: ?",1480,728,26,RED,a*C*t,HEAD,True,"c"); txt(c,"SIN CIFRAS REALES DE OPERADORES",960,940,18,GREY,a*C,BODY,True,"c",3)
    D=fade(u,42.8,99,d=.7)
    if D>0:
        for i,(l,h_) in enumerate([("TOTAL APOSTADO",520),("INGRESOS BRUTOS",56),("GANANCIAS FINALES",30)]):
            x=420+i*420; k=pr(u,43.2+i*1.6,44.4+i*1.6); hh=h_*k
            rect(c,x,820-hh,260,hh,[INKC,RED,GRN][i],a*D,6); txt(c,l,x+130,870,24,INKC,a*D*k,BODY,True,"c",2)
            if i==2: txt(c,"?",x+130,780,70,GRN,a*D*k,HEAD,True,"c")
        txt(c,"TRES COSAS DIFERENTES",960,170,48,INKC,a*D,HEAD,True,"c")
    finish(c,g,.25,.05)
