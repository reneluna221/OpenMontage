import cairo, math, sys, subprocess, random, os
W,H=1920,1080
CARB=(0.067,0.067,0.075); CREAM=(0.957,0.933,0.886); RED=(0.784,0.125,0.157); INK=(0.11,0.105,0.10)
GREY=(0.52,0.50,0.47); GREEN=(0.075,0.165,0.12); BLUE=(0.075,0.095,0.125); WARM=(0.13,0.095,0.075)
PAPER=(0.945,0.918,0.862); COOL=(0.89,0.90,0.905); AMBER=(0.90,0.72,0.38); STEEL=(0.42,0.55,0.70)
HEAD="Manrope Nexo"; BODY="Inter"
def sm(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def pr(g,a,b): return sm((g-a)/(b-a)) if b>a else (1.0 if g>=a else 0.0)
def lin(g,a,b): return min(1,max(0,(g-a)/(b-a)))
def mix(a,b,t): return tuple(a[i]+(b[i]-a[i])*t for i in range(3))
def fnum(v,dec=0):
    s=f"{v:,.{dec}f}".replace(",","X").replace(".",",").replace("X"," ")
    return s
def txt(c,s,x,y,size,col,al=1.0,font=HEAD,bold=True,anchor="l",sp=0):
    if al<=0.003: return 0
    if any(ch in s for ch in "≈≠→−"): font=BODY
    c.select_font_face(font,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size); c.set_source_rgba(col[0],col[1],col[2],al)
    if sp:
        w=sum(c.text_extents(ch).x_advance+sp for ch in s)-sp
    else: w=c.text_extents(s).x_advance
    if anchor=="c": x-=w/2
    elif anchor=="r": x-=w
    if sp:
        for ch in s:
            c.move_to(x,y); c.show_text(ch); x+=c.text_extents(ch).x_advance+sp
    else:
        c.move_to(x,y); c.show_text(s)
    return w
def rect(c,x,y,w,h,col,al=1.0,r=0):
    c.set_source_rgba(col[0],col[1],col[2],al)
    if r>0:
        c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
    else: c.rectangle(x,y,w,h)
    c.fill()
def circ(c,x,y,r,col,al=1.0,stroke=0):
    c.new_path(); c.set_source_rgba(col[0],col[1],col[2],al); c.arc(x,y,r,0,2*math.pi)
    if stroke: c.set_line_width(stroke); c.stroke()
    else: c.fill()
def line(c,x1,y1,x2,y2,col,w=3,al=1.0,dash=None):
    c.set_source_rgba(col[0],col[1],col[2],al); c.set_line_width(w)
    if dash: c.set_dash(dash)
    c.move_to(x1,y1); c.line_to(x2,y2); c.stroke(); c.set_dash([])
def bg(c,col,vig=0.35):
    c.set_source_rgb(*col); c.paint()
    p=cairo.RadialGradient(W/2,H/2,H*0.35,W/2,H/2,H*0.95); p.add_color_stop_rgba(0,0,0,0,0); p.add_color_stop_rgba(1,0,0,0,vig)
    c.set_source(p); c.paint()
def tag(c,s,x,y,al=1.0,col=RED,size=24): txt(c,s,x,y,size,col,al,BODY,True,sp=4)
def rule(c,x,y,w,al=1.0,col=RED): rect(c,x,y,w,4,col,al)
def fade(g,a,b=None,fo=None,d=0.45):
    # alpha: aparece en a, desaparece en b
    v=pr(g,a,a+d)
    if b is not None: v*=1-pr(g,b-d,b)
    return v

# ------------------------------------------------------------------ escenas
TILES={"AK":(0,0),"ME":(10,0),"VT":(9,1),"NH":(10,1),"WA":(1,2),"ID":(2,2),"MT":(3,2),"ND":(4,2),"MN":(5,2),"IL":(6,2),"WI":(7,2),"MI":(8,2),"NY":(9,2),"MA":(10,2),
"OR":(1,3),"NV":(2,3),"WY":(3,3),"SD":(4,3),"IA":(5,3),"IN":(6,3),"OH":(7,3),"PA":(8,3),"NJ":(9,3),"CT":(10,3),"CA":(1,4),"UT":(2,4),"CO":(3,4),"NE":(4,4),"MO":(5,4),"KY":(6,4),"WV":(7,4),"VA":(8,4),"MD":(9,4),"RI":(10,4),
"AZ":(2,5),"NM":(3,5),"KS":(4,5),"AR":(5,5),"TN":(6,5),"NC":(7,5),"SC":(8,5),"DE":(10,5),"OK":(4,6),"LA":(5,6),"MS":(6,6),"AL":(7,6),"GA":(8,6),"HI":(0,7),"TX":(4,7),"FL":(9,7)}
_rs=random.Random(7); _ord=list(TILES); _rs.shuffle(_ord); ORDER={k:i for i,k in enumerate(_ord)}
def us_tiles(c,g):
    bg(c,CARB)
    tag(c,"ESTADOS UNIDOS",120,330,fade(g,140.6)); 
    txt(c,"14 DE MAYO",120,440,104,CREAM,fade(g,140.9)); txt(c,"DE 2018",120,545,104,CREAM,fade(g,141.1))
    rule(c,124,585,300,fade(g,141.6))
    txt(c,"Una decisión de la Corte Suprema elimina",120,650,36,CREAM,fade(g,144.8)*0.85,BODY,False)
    txt(c,"una barrera federal para autorizar",120,696,36,CREAM,fade(g,145.4)*0.85,BODY,False)
    txt(c,"las apuestas deportivas.",120,742,36,CREAM,fade(g,146.0)*0.85,BODY,False)
    txt(c,"Cada Estado establece sus propias reglas.",120,820,36,RED,fade(g,153.3)*1.0,BODY,True)
    txt(c,"La competencia empresarial se intensifica.",120,880,32,CREAM,fade(g,157.0)*0.8,BODY,False)
    s=70; x0=1010; y0=250
    for k,(cx,cy) in TILES.items():
        t=pr(g,150.9+ORDER[k]*0.14,151.3+ORDER[k]*0.14)
        x=x0+cx*s; y=y0+cy*s
        rect(c,x,y,s-8,s-8,mix((0.17,0.17,0.185),CREAM,t),fade(g,138.5),6)
        txt(c,k,x+(s-8)/2,y+(s-8)/2+7,19,mix((0.40,0.40,0.42),CARB,t),fade(g,138.9),BODY,True,"c")
    tag(c,"CADA CUADRO = UN ESTADO · MAPA ESQUEMÁTICO",x0,y0+8*s+30,fade(g,150.5),GREY,17)
def bars_us(c,g):
    bg(c,CARB); X=120; Wf=1620
    tag(c,"ESTADOS UNIDOS · 2025",X,150,fade(g,163.9)); txt(c,"Apuestas deportivas legales",X,215,56,CREAM,fade(g,164.2))
    p1=pr(g,167.7,173.9); txt(c,"APOSTADO",X,360,24,GREY,fade(g,167.3),BODY,True,sp=4)
    rect(c,X,385,Wf*p1,150,CREAM,fade(g,167.3),4)
    txt(c,f"≈ {fnum(167*p1)} mil millones USD",X,590,70,CREAM,fade(g,167.3))
    p2=pr(g,176.5,180.7); txt(c,"INGRESOS BRUTOS PARA LOS OPERADORES",X,720,24,GREY,fade(g,176.2),BODY,True,sp=4)
    rect(c,X,745,Wf*17/167*p2,150,RED,fade(g,176.2),4)
    txt(c,f"≈ {fnum(17*p2)} mil millones USD",X+Wf*17/167+36,840,70,RED,fade(g,176.2))
    txt(c,"Según el balance inicial de la industria · cifras redondeadas",X,1010,26,GREY,fade(g,174.2),BODY,False)
def brazil(c,g):
    bg(c,CARB); X=120
    tag(c,"BRASIL · PRIMER SEMESTRE DE 2025",X,150,fade(g,186.7,209.3))
    v=17.7*pr(g,189.4,195.0); txt(c,fnum(v,1)+" M",X,330,190,CREAM,fade(g,189.0,209.3))
    cut=pr(g,198.5,200.5)
    txt(c,"personas participando en plataformas de apuestas",X,400,38,CREAM,fade(g,196.3,209.3)*0.9,BODY,False)
    txt(c,"de cuota fija autorizadas",X,448,38,CREAM,fade(g,196.5,209.3)*0.9,BODY,False)
    n=int(177*pr(g,189.4,196.5)); cols=30
    for i in range(n):
        x=X+(i%cols)*38+10; y=520+(i//cols)*38
        circ(c,x,y,11,mix(CREAM,(0.25,0.25,0.27),cut*0.6),fade(g,189.0,209.3))
    ax=1080
    txt(c,"≠",ax,330,200,RED,fade(g,198.5,209.3)*cut,HEAD,True)
    txt(c,"NO ES DIRECTAMENTE",1150,455,40,CREAM,fade(g,198.6,209.3),BODY,True); txt(c,"COMPARABLE CON MÉXICO",1150,505,40,CREAM,fade(g,198.9,209.3),BODY,True)
    for i,(w,t0) in enumerate([("MERCADOS",203.8),("POBLACIONES",205.0),("REGULACIONES",206.9),("MANERAS DE MEDIR",208.0)]):
        a=fade(g,t0,209.3,d=0.3); txt(c,w,1150,640+i*84,54,CREAM,a); rule(c,1152,652+i*84,60*a,a)
def encodat_intro(c,g):
    bg(c,GREEN); X=130; E=71.3
    tag(c,"MÉXICO · ENCUESTA NACIONAL · 2025",X,150,fade(g,55.3,E))
    v=4*pr(g,55.3,60.4); txt(c,"≈ "+fnum(v,0 if v>=3.99 else 1)+" M",X,420,260,CREAM,fade(g,55.0,E))
    txt(c,"de personas de 12 a 65 años",X,500,50,CREAM,fade(g,60.6,E),HEAD)
    txt(c,"participaron en algún tipo de juego con apuestas",X,570,38,CREAM,fade(g,62.0,E)*0.9,BODY,False)
    txt(c,"durante los últimos 12 meses",X,622,38,CREAM,fade(g,65.2,E)*0.9,BODY,False)
    for m in range(12):
        t=pr(g,65.3+m*0.22,65.6+m*0.22); rect(c,X+m*72,690,60,60,mix((0.14,0.25,0.19),CREAM,t),fade(g,65.0,E),6)
    tag(c,"ENE",X,785,fade(g,65.3,E),(0.6,0.7,0.65),16); tag(c,"DIC",X+11*72,785,fade(g,65.3,E),(0.6,0.7,0.65),16)
    rect(c,X,860,880,86,RED,fade(g,68.9,E),4)
    txt(c,"JUEGOS CON APUESTAS EN GENERAL",X+30,914,34,CREAM,fade(g,68.9,E),BODY,True,sp=2)
    txt(c,"No exclusivamente apuestas deportivas",X,990,30,CREAM,fade(g,70.0,E)*0.85,BODY,False)
# ---------------------------------------------------------- moneda / margen
def person(c,x,y,col,al):
    circ(c,x,y-60,44,col,al); c.set_source_rgba(col[0],col[1],col[2],al); c.arc(x,y+80,86,math.pi,2*math.pi); c.fill()
def bill(c,x,y,al=1.0,label="$100",w=250,h=116,col=(0.16,0.33,0.25)):
    rect(c,x-w/2,y-h/2,w,h,col,al,10); rect(c,x-w/2+10,y-h/2+10,w-20,h-20,(0.96,0.93,0.88),al*0.0,6)
    c.set_source_rgba(0.96,0.93,0.88,al*0.55); c.set_line_width(3); c.rectangle(x-w/2+10,y-h/2+10,w-20,h-20); c.stroke()
    txt(c,label,x,y+16,48,CREAM,al,HEAD,True,"c")
def coin(c,x,y,r,sy,face,al=1.0):
    c.save(); c.translate(x,y); c.scale(1,max(0.04,abs(sy)))
    circ(c,0,0,r,(0.78,0.62,0.30),al); circ(c,0,0,r*0.82,(0.86,0.72,0.42),al,stroke=5); circ(c,0,0,r*0.82,(0.78,0.62,0.30),al*0.0)
    c.restore()
    if abs(sy)>0.4 and face: txt(c,face,x,y+9,30,(0.35,0.25,0.08),al*pr(abs(sy),0.4,0.7),HEAD,True,"c",3)
def coin_story(c,g):
    bg(c,PAPER,0.18)
    LX,RX,CY=440,1480,520; PX,PY=960,690
    pa=pr(g,289.0,290.4); pb=pr(g,289.6,291.0)
    # personas
    person(c,LX,CY,INK,pa*0.95); person(c,RX,CY,INK,pb*0.95)
    txt(c,"CARA",LX,CY+200,44,INK,pa,HEAD,True,"c",6); txt(c,"CRUZ",RX,CY+200,44,INK,pb,HEAD,True,"c",6)
    # billetes → bote
    m=pr(g,292.6,294.6)
    for (sx,k) in ((LX,-1),(RX,1)):
        x=sx+(PX+k*18-sx)*m; y=(CY-10)+(PY-(CY-10))*m
        if g>=292.0 and g<316.2: bill(c,x,y-m*0*1,fade(g,292.0),w=250,h=116)
    pot=fade(g,295.0,313.4)
    if pot>0.01: txt(c,"$"+str(int(200*pr(g,295.0,296.2))),PX,PY-120,96,INK,pot,HEAD,True,"c")
    # moneda y probabilidades (50 %)
    cp=fade(g,294.8,303.4)
    if cp>0.01:
        coin(c,PX,180,60,1.0,"",cp)
        b=pr(g,297.6,299.2)
        rect(c,PX-340,280,330*b,26,INK,cp,4); rect(c,PX+10,280,330*b,26,RED,cp,4)
        txt(c,"CARA  50 %",PX-175,345,32,INK,cp*b,BODY,True,"c"); txt(c,"CRUZ  50 %",PX+175,345,32,RED,cp*b,BODY,True,"c")
        txt(c,"Moneda equilibrada · misma probabilidad",PX,395,26,INK,cp*pr(g,299.0,301.0)*0.8,BODY,False,"c")
    # sin costo → el ganador recibe 200
    if 301.7<=g<310.3:
        a=fade(g,301.7,310.0,d=0.4); tag(c,"SIN COSTO POR PARTICIPAR",PX,230,a,RED,24) if False else None
        txt(c,"SIN COSTO POR PARTICIPAR",PX,300,26,RED,a,BODY,True,"c",4)
        w=pr(g,303.8,306.0)
        txt(c,"+$200",LX+(PX-LX)*(1-w),CY-170+0,0,INK,0)  # (reservado)
        txt(c,"+$200",LX,CY-190,88,(0.14,0.45,0.28),a*w,HEAD,True,"c")
    # intermediario
    im=pr(g,310.6,312.4)
    if g>=310.2:
        y=60+ (1-im)*(-120)
        rect(c,PX-330,y+30,660,170,INK,1,14)
        txt(c,"INTERMEDIARIO",PX,y+95,34,CREAM,1,HEAD,True,"c",6)
        held=pr(g,313.0,315.2); txt(c,"$"+str(int(200*held)) if g<325.6 else "$10",PX,y+165,60,CREAM if g<325.6 else RED,1,HEAD,True,"c")
    if 313.0<=g<316.0:
        t=pr(g,313.0,315.0)
        for k in (-1,1): bill(c,PX+k*18,PY+(160-PY)*t,1-pr(g,314.5,315.2),w=250,h=116)
    if 315.2<=g<321.8: txt(c,"los mismos $200 · otra condición",PX,880,36,INK,fade(g,315.4,321.5),BODY,False,"c")
    if 317.9<=g<326.2:
        a=fade(g,317.9,326.0); txt(c,"RECIBE SOLO $190",LX,CY-190,56,INK,a,HEAD,True,"c"); line(c,LX-170,CY-150,LX+170,CY-150,RED,5,a)
    # resultado (tras la caída de la moneda)
    if g>=325.3:
        r=pr(g,325.3,326.4); cx=PX
        coin(c,PX,460,60,1.0,"CARA",r*(1-pr(g,327.2,328.2)))
        fl=pr(g,326.0,327.6)
        if g<333.0:
            bill(c,PX+(LX-PX)*fl,200+ (CY-300-200)*fl+0,fade(g,326.0,330.8),label="$190",w=230,h=106,col=(0.14,0.45,0.28))
        if 327.2<=g<333.0:
            a=fade(g,327.2,333.4)
            for i,(nm,xx) in enumerate((("SI SALE CARA",PX-290),("SI SALE CRUZ",PX+290))):
                aa=a*pr(g,327.4+i*1.2,328.4+i*1.2)
                rect(c,xx-265,790,530,210,(0.90,0.86,0.78),aa,12)
                txt(c,nm,xx,835,24,INK,aa,BODY,True,"c",3)
                txt(c,"ganador  $190",xx,900,40,INK,aa,BODY,True,"c")
                txt(c,"intermediario  $10",xx,960,40,RED,aa,BODY,True,"c")
            txt(c,"NO NECESITÓ ADIVINAR NADA",PX,560,44,INK,fade(g,330.5,333.2),HEAD,True,"c")
    # ecuaciones y margen
    if g>=333.0 and g<346.7:
        a=1-pr(g,345.0,345.5) if g>=345.0 else 1.0
        e1=pr(g,333.0,334.4); e2=pr(g,335.2,336.6)
        txt(c,"$100 + $100 = $200",PX,450,76,INK,e1*a*(1-pr(g,337.6,338.2)),HEAD,True,"c")
        txt(c,"→  $190  +  $10",PX,560,76,INK,e2*a*(1-pr(g,337.6,338.2)),HEAD,True,"c")
        f=pr(g,337.8,339.0)
        txt(c,"$10 ÷ $200",PX,470,60,INK,f*a*0.8,HEAD,True,"c"); 
        txt(c,"5 %",PX,730,330,RED,f*a,HEAD,True,"c")
        txt(c,"del total, sin importar el resultado",PX,810,36,INK,f*a*pr(g,339.2,340.2)*0.85,BODY,False,"c")
        txt(c,"UNA DE LAS PIEZAS FUNDAMENTALES DEL NEGOCIO",PX,930,26,INK,fade(g,341.1,345.3)*0.8,BODY,True,"c",4)
        k=pr(g,345.3,346.0)
        if k>0: 
            rect(c,0,0,W,H,PAPER,k); txt(c,"EL MARGEN",PX,640,200,INK,k,HEAD,True,"c"); rule(c,PX-110,680,220,k)
    # cierre de pantalla: personas y bote desaparecen al llegar el margen
def overround(c,g):
    bg(c,PAPER,0.15); X=270; S=13.0
    txt(c,"OVERROUND",960,220,110,INK,fade(g,376.5),HEAD,True,"c",6)
    txt(c,"probabilidades implícitas en las cuotas de un operador",960,285,34,INK,fade(g,382.9)*0.8,BODY,False,"c")
    segs=[("LOCAL",50,(0.17,0.17,0.18),383.1),("EMPATE",30,(0.45,0.44,0.42),384.6),("VISITANTE",25,(0.68,0.66,0.62),386.0)]
    x=X; y=470; h=140
    for nm,v,col,t0 in segs:
        p=pr(g,t0,t0+0.9); w=v*S*p
        rect(c,x,y,w,h,col,1); 
        a=pr(g,t0+0.5,t0+1.1); txt(c,f"{v} %",x+v*S/2,y+h/2+16,48,CREAM if col[0]<0.5 else INK,a,HEAD,True,"c")
        txt(c,nm,x+v*S/2,y-18,22,INK,a,BODY,True,"c",3); x+=v*S
    tot=pr(g,388.1,390.5)
    if g>=388.1: txt(c,f"suma: {int(round(105*tot))} %" ,X,700,64,RED if tot>0.99 else INK,1,HEAD,True)
    ov=pr(g,390.5,391.9)
    if ov>0:  # el excedente sobre el 100 %
        rect(c,X+100*S,y,5*S*ov,h,RED,1)
    l100=fade(g,392.2)
    if l100>0:
        line(c,X+100*S,y-70,X+100*S,y+h+50,INK,3,l100,[10,8]); txt(c,"100 %",X+100*S,y-90,30,INK,l100,BODY,True,"c")
    ra=pr(g,396.7,398.4)
    if ra>0:
        rect(c,X,780,100*S*ra,40,(0.17,0.17,0.18),0.9*(1-pr(g,404.0,405.0)*0.0),4)
        txt(c,"Las probabilidades reales de todos los resultados suman exactamente 100 %",X,860,32,INK,pr(g,397.5,399.5)*0.9,BODY,False)
    mg=pr(g,404.0,406.0)
    if mg>0:
        txt(c,"≈ 5 puntos de margen incorporado",X+100*S+5*S/2+60,y+h+120,0,INK,0)
        txt(c,"MARGEN",X+100*S+5*S/2,y+h+86,24,RED,mg,BODY,True,"c",4)
        line(c,X+100*S+5*S/2,y+h+8,X+100*S+5*S/2,y+h+54,RED,4,mg)
    ne=pr(g,409.0,411.0)
    if ne>0:
        rect(c,0,0,W,H,PAPER,ne*0.92)
        txt(c,"MARGEN TEÓRICO",960,520,96,INK,ne,HEAD,True,"c"); txt(c,"≠",960,650,140,RED,ne,HEAD,True,"c"); txt(c,"GANANCIA FINAL",960,790,96,INK,ne,HEAD,True,"c")
    txt(c,"EJEMPLO ILUSTRATIVO",X,1010,20,GREY,fade(g,383.0),BODY,True,"l",5)
_rr=random.Random(11); RES=[ (_rr.random()*2-1) for _ in range(48)]
def risk_book(c,g):
    bg(c,(0.085,0.095,0.115)); X=140
    txt(c,"LA GESTIÓN DEL RIESGO",X,180,84,CREAM,fade(g,437.4,451.6),HEAD,True)
    rule(c,X+4,214,240,fade(g,437.8,451.6))
    items=[("ESTIMAR","PROBABILIDADES",442.5),("VIGILAR","OBLIGACIONES ECONÓMICAS",444.9),("ADMINISTRAR","CONSECUENCIAS",447.2)]
    for i,(a1,a2,t0) in enumerate(items):
        a=fade(g,t0,451.6,d=0.5); x=X+i*590; rect(c,x,330,540,420,(0.12,0.135,0.16),a,12)
        txt(c,a1,x+36,420,44,CREAM,a,HEAD,True); txt(c,a2,x+36,468,26,STEEL,a,BODY,True,sp=2)
        for k in range(7):
            hh=60+((k*37+i*53)%160)*pr(g,t0+0.3,t0+1.6); rect(c,x+36+k*66,700-hh,44,hh,mix(STEEL,RED,0.7 if (k+i)%5==0 else 0),a*0.9,3)
    # resultados individuales
    a=fade(g,451.6,466.9)
    if a>0:
        txt(c,"NO PUEDEN CONTROLAR EL RESULTADO DE CADA PARTIDO",X,200,44,CREAM,fade(g,451.6,456.6),HEAD,True)
        txt(c,"PERO ORGANIZAN EL CONJUNTO",X,200,44,CREAM,fade(g,456.8,466.9),HEAD,True) if g>=456.6 else None
        n=int(48*pr(g,452.2,458.5)); by=640; sc=170
        line(c,X,by,X+48*34,by,GREY,2,a*0.7)
        run=0; pts=[]
        for i in range(n):
            v=RES[i]; hh=v*sc; col=RED if v<0 else CREAM
            rect(c,X+i*34,by-max(hh,0),24,abs(hh),col,a*0.85*(0.9 if g<456.8 else 0.35),2); run+=v; pts.append(run/(i+1))
        if g>=456.8 and len(pts)>2:
            k=pr(g,456.8,460.0); m=max(2,int(len(pts)*k)) if True else 2
            c.set_source_rgba(*STEEL,a); c.set_line_width(6); 
            for i in range(min(m,len(pts))):
                px=X+i*34+12; py=by-pts[i]*sc*3
                (c.move_to if i==0 else c.line_to)(px,py)
            c.stroke()
            txt(c,"PROMEDIO DEL CONJUNTO",X+48*34,by-300,26,STEEL,a*k,BODY,True,"r")
        if g>=460.5:
            b=fade(g,460.5,466.9)
            rect(c,0,0,W,H,(0.085,0.095,0.115),b*0.94)
            txt(c,"UNA APUESTA",560,560,64,CREAM,b,HEAD,True,"c"); circ(c,560,680,16,RED,b)
            txt(c,"MILES DE OPERACIONES",1360,560,64,CREAM,b,HEAD,True,"c")
            for i in range(160):
                rr=random.Random(i); circ(c,1360+(rr.random()-0.5)*560*pr(g,461.5,463.5),700+(rr.random()-0.5)*220*pr(g,461.5,463.5),6,STEEL,b*0.8)
    txt(c,"SIMULACIÓN ILUSTRATIVA",X,1010,20,GREY,fade(g,451.6,466.9),BODY,True,"l",5)
def ratio100(c,g):
    bg(c,PAPER,0.18); X=150; Y=270; S=64
    tag(c,"ESTADOS UNIDOS · 2025 · APUESTAS DEPORTIVAS",X,170,fade(g,472.2),INK,22)
    n=int(100*pr(g,473.0,478.0))
    for i in range(100):
        r_,cc=divmod(i,10); filled=i<n
        red=(i>=90) and g>=486.6 and (i-90)<int(10*pr(g,486.6,490.6)+0.99)
        col=RED if red else (INK if filled else (0.85,0.82,0.76))
        rect(c,X+cc*S,Y+r_*S,S-10,S-10,col,1,4)
    txt(c,"≈ 167 000 millones USD",800,330,64,INK,fade(g,472.2,478.7),HEAD)
    txt(c,"apostados en deportes",800,385,36,INK,fade(g,473.0,478.7)*0.85,BODY,False)
    txt(c,"≈ 17 000 millones USD",800,330,64,RED,fade(g,478.7,486.6),HEAD)
    txt(c,"ingresos brutos de los operadores",800,385,36,INK,fade(g,479.0,486.6)*0.85,BODY,False)
    k=fade(g,486.6,505.4)
    txt(c,"≈ 10 USD",800,330,110,RED,k,HEAD); txt(c,"de ingresos brutos por cada 100 USD apostados",800,385,36,INK,k*0.9,BODY,False)
    for i,(t,t0) in enumerate([("que cada cliente perdió exactamente 10 USD",491.9),("que cada empresa obtuvo esa misma proporción",496.0),("que esos ingresos sean íntegramente beneficios",500.0)]):
        a=fade(g,t0,505.4,d=0.4)
        txt(c,"NO SIGNIFICA",800,520+i*130,22,RED,a,BODY,True,sp=4); txt(c,t,800,566+i*130,38,INK,a,HEAD)
def costs3(c,g):
    bg(c,CARB); X=150; BW=1600
    tag(c,"INGRESOS BRUTOS",X,200,fade(g,505.0,516.1)); rect(c,X,230,BW,120,RED,fade(g,505.0,516.1),4)
    costs=[("EMPLEADOS",505.4),("LICENCIAS",509.3),("INFRAESTRUCTURA TECNOLÓGICA",510.2),("IMPUESTOS",511.4),("PUBLICIDAD",512.2),("SERVICIOS FINANCIEROS",513.2),("MUCHOS OTROS COSTOS",514.7)]
    x=X; ws=[220,200,300,230,230,260,220]
    for (nm,t0),w in zip(costs,ws):
        p=pr(g,t0,t0+0.6); a=fade(g,505.0,516.1)
        rect(c,x,230,w*p,120,(0.10,0.10,0.11),a*0.85*(1 if p>0.9 else 1),0)
        txt(c,nm,x+12,305+0,24,CREAM,a*pr(g,t0+0.3,t0+0.9),BODY,True)
        x+=w
    txt(c,"ILUSTRATIVO · SIN CIFRAS REALES DE OPERADORES",X,400,22,GREY,fade(g,506.0,516.1),BODY,True,"l",4)
    for i,(t,t0) in enumerate([("TOTAL APOSTADO",516.1),("INGRESOS BRUTOS",517.6),("GANANCIAS FINALES",519.1)]):
        a=fade(g,t0,522.7); x=X+i*560
        rect(c,x,500,500,260,(0.12,0.12,0.13),a,12); txt(c,t,x+250,650,36,CREAM,a,HEAD,True,"c")
        rect(c,x+30,610,440,0,CREAM,0)
        if i<2: txt(c,"≠",x+530,665,90,RED,a*pr(g,t0+0.4,t0+1.0),HEAD,True,"c")
    txt(c,"TRES COSAS DIFERENTES",960,900,70,CREAM,fade(g,519.9,522.7),HEAD,True,"c")
def loss_chase(c,g):
    bg(c,WARM,0.4); X=150
    A=(g<724.4)
    if g<725.0:
        tag(c,"FIN DE SEMANA",X,230,fade(g,714.7,724.8),AMBER)
        txt(c,"200 pesos",X,340,130,CREAM,fade(g,715.0,724.8))
        txt(c,"una cantidad aceptable para entretenerse",X,400,36,CREAM,fade(g,719.6,724.8)*0.85,BODY,False)
        d=pr(g,722.8,724.2); rect(c,X,470,1500,110,(0.2,0.15,0.12),fade(g,715.0,724.8),6)
        rect(c,X,470,1500*(1-d),110,AMBER,fade(g,715.0,724.8),6)
        txt(c,"pierde ese dinero",X,680,70,RED,fade(g,722.8,724.8)*pr(g,722.9,723.6),HEAD)
    else:
        a=fade(g,729.7,745.2)
        tag(c,"LA SIGUIENTE DECISIÓN",X,160,a,AMBER)
        # eje: decisión 1 empieza en 0; decisión 2 empieza en -200
        y0=470; line(c,X,y0,X+1500,y0,GREY,2,a*0.7); txt(c,"0",X-40,y0+10,34,GREY,a,BODY,True,"r")
        circ(c,X+260,y0,18,CREAM,a); txt(c,"DECISIÓN 1",X+260,y0-48,24,CREAM,a,BODY,True,"c",3)
        d=pr(g,730.4,731.8); circ(c,X+260,y0+d*0,0,CREAM,0)
        line(c,X+260,y0,X+260+ (700-260)*d,y0+260*d,RED,6,a)
        e=pr(g,731.7,733.0)
        circ(c,X+700,y0+260,18,RED,a*e); txt(c,"−200",X+700,y0+330,60,RED,a*e,HEAD,True,"c")
        txt(c,"DECISIÓN 2",X+700,y0+210,24,CREAM,a*e,BODY,True,"c",3)
        txt(c,"quiere recuperarlo",X+800,y0+270,0,CREAM,0)
        txt(c,"La decisión ya no comienza desde cero.",X,830,56,CREAM,fade(g,734.5,740.0),HEAD)
        txt(c,"Está condicionada por una experiencia anterior.",X,890,34,CREAM,fade(g,737.2,740.0)*0.85,BODY,False)
        k=pr(g,740.1,741.4)
        if k>0:
            rect(c,0,0,W,H,WARM,k*0.96); txt(c,"PERSECUCIÓN",960,500,170,CREAM,k,HEAD,True,"c"); txt(c,"DE PÉRDIDAS",960,680,170,RED,k,HEAD,True,"c")
def enc_bars(c,g):
    bg(c,PAPER,0.18); X=170; E=907.7
    if g<877.0:
        tag(c,"ENCUESTA NACIONAL DE CONSUMO DE DROGAS, ALCOHOL Y TABACO · 2025",X,170,fade(g,860.8,877.0),INK,20)
        txt(c,"≈ 4 M",X,520,300,INK,fade(g,862.0,877.0),HEAD); txt(c,"de personas · juegos con apuestas · últimos 12 meses",X,600,40,INK,fade(g,866.0,877.0)*0.85,BODY,False)
        return
    tag(c,"SEPARADO POR EDADES",X,170,fade(g,877.7,907.7),INK,22)
    by=860; sc=84
    pa=pr(g,881.4,885.8); pb=pr(g,886.9,892.8)
    rect(c,X+80,by-3.9*sc*pa,300,3.9*sc*pa,INK,fade(g,877.7,907.7),4); rect(c,X+500,by-6.9*sc*pb,300,6.9*sc*pb,RED,fade(g,877.7,907.7),4)
    txt(c,fnum(3.9*pa,1)+" %",X+230,by-3.9*sc*pa-24,64,INK,fade(g,880.8,907.7)*pa,HEAD,True,"c"); txt(c,fnum(6.9*pb,1)+" %",X+650,by-6.9*sc*pb-24,64,RED,fade(g,886.5,907.7)*pb,HEAD,True,"c")
    txt(c,"ADULTOS",X+230,by+46,26,INK,fade(g,880.0,907.7),BODY,True,"c",4); txt(c,"18 a 65 años",X+230,by+84,28,INK,fade(g,880.0,907.7)*0.8,BODY,False,"c")
    txt(c,"ADOLESCENTES",X+650,by+46,26,RED,fade(g,886.0,907.7),BODY,True,"c",4); txt(c,"12 a 17 años",X+650,by+84,28,INK,fade(g,886.0,907.7)*0.8,BODY,False,"c")
    txt(c,"Una cifra considerablemente superior",1060,400,40,INK,fade(g,893.4,907.7),HEAD)
    rect(c,1060,520,760,70,INK,fade(g,896.4,907.7),4); txt(c,"JUEGOS CON APUESTAS EN GENERAL",1085,566,28,CREAM,fade(g,896.4,907.7),BODY,True,"l",2)
    for i,(t,t0) in enumerate([("que usaran plataformas deportivas",899.7),("que la publicidad fuera la causa directa",903.8)]):
        a=fade(g,t0,907.7,d=0.4); txt(c,"NO DEMUESTRAN",1060,690+i*120,22,RED,a,BODY,True,"l",4); txt(c,t,1060,736+i*120,36,INK,a,HEAD)
_dr=random.Random(5); DOTS=[(_dr.random(),_dr.random()) for _ in range(420)]
def data_flow(c,g):
    bg(c,BLUE,0.4); cx,cy=560,560
    circ(c,cx,cy,70,CREAM,fade(g,960.4,978.1)); txt(c,"UNA PERSONA",cx,cy+130,24,CREAM,fade(g,960.8,970.4),BODY,True,"c",4)
    nodes=[("HORARIOS",963.1,-0.9),("TRANSACCIONES",964.1,-0.3),("PREFERENCIAS",965.1,0.3),("FRECUENCIA DE USO",966.5,0.9)]
    for nm,t0,a_ in nodes:
        p=pr(g,t0,t0+0.8); al=fade(g,t0,970.4,d=0.5)
        ex=cx+360+180*abs(a_)*0; ey=cy+a_*230
        line(c,cx+70,cy,cx+70+(1000-cx-70)*p+ (0),cy+(ey-cy)*p,STEEL,3,al*0.7)
        rect(c,1000,ey-30,520,60,(0.12,0.15,0.2),al*p,8); txt(c,nm,1030,ey+9,28,CREAM,al*p,BODY,True,"l",3)
    m=pr(g,970.4,974.0)
    if m>0:
        rect(c,0,0,W,H,BLUE,m*0.95)
        n=int(len(DOTS)*pr(g,970.6,974.0))
        for i in range(n): circ(c,200+DOTS[i][0]*1520,180+DOTS[i][1]*700,7,mix(STEEL,CREAM,0.3),m*0.9)
        txt(c,"MILLONES DE USUARIOS",960,980,34,CREAM,fade(g,971.0,977.0),BODY,True,"c",6)
    d=pr(g,977.4,978.0)
    if d>0:
        rect(c,0,0,W,H,BLUE,d*0.82); txt(c,"DATOS",960,640,240,CREAM,d,HEAD,True,"c",10); rule(c,860,690,200,d)
def ukgc(c,g):
    bg(c,COOL,0.15); X=170; Wf=1580
    tag(c,"GRAN BRETAÑA · INVESTIGACIÓN DEL REGULADOR",X,170,fade(g,1039.2,1074.5),INK,22)
    if g<1058.0:
        a=fade(g,1042.9,1058.0); p=pr(g,1043.2,1046.8)
        txt(c,"≈ "+fnum(15*p)+" millones",X,330,130,INK,a,HEAD); txt(c,"de cuentas activas durante 2024",X,390,40,INK,a*0.9,BODY,False)
        rect(c,X,470,Wf*p,120,INK,a,4)
        r=pr(g,1047.3,1050.0)
        if r>0:
            rect(c,X,470,Wf*0.043*r,120,RED,a,0)
            line(c,X+Wf*0.0215,590,X+Wf*0.0215,690,RED,3,a*r)
            txt(c,"más de 640 000",X,770,100,RED,a*r,HEAD); txt(c,"con algún tipo de restricción comercial",X,825,40,INK,a*r*0.9,BODY,False)
    else:
        a=fade(g,1058.0,1074.5)
        txt(c,"CUENTAS CON GANANCIAS ACUMULADAS",X,260,26,INK,a,BODY,True,"l",4)
        p1=pr(g,1059.6,1062.0); p2=pr(g,1066.3,1068.8)
        for i in range(4): rect(c,X+i*130,360,110,110,RED if i==0 else (0.80,0.81,0.82),a*p1,6)
        txt(c,"Una de cada cuatro",X,540,60,INK,a*p1,HEAD); txt(c,"entre todas las cuentas activas",X,590,32,INK,a*p1*0.85,BODY,False)
        for i in range(2): rect(c,X+900+i*130,360,110,110,RED if i==0 else (0.80,0.81,0.82),a*p2,6)
        txt(c,"Cerca de una de cada dos",X+900,540,60,INK,a*p2,HEAD); txt(c,"entre las cuentas restringidas",X+900,590,32,INK,a*p2*0.85,BODY,False)
        k=pr(g,1072.1,1073.3); txt(c,"UNA DIFERENCIA CONSIDERABLE",960,860,64,INK,a*k,HEAD,True,"c")
        txt(c,"ASOCIACIÓN OBSERVADA · NO ES UNA RELACIÓN CAUSAL",960,930,22,GREY,a*k,BODY,True,"c",4)
def flutter(c,g):
    bg(c,CARB,0.4); X=150; E=1136.8
    tag(c,"INFORMACIÓN FINANCIERA PÚBLICA · 2025",X,170,fade(g,1114.3,E),STEEL)
    txt(c,"FLUTTER ENTERTAINMENT",X,270,72,CREAM,fade(g,1114.8,E),HEAD,True)
    v=1000*pr(g,1120.0,1125.2)
    txt(c,"≈ "+fnum(v)+" M USD",X,560,230,CREAM,fade(g,1119.8,E),HEAD)
    txt(c,"en gastos de tecnología, investigación y desarrollo",X,630,40,CREAM,fade(g,1122.0,E)*0.9,BODY,False)
    txt(c,"Cifra del conjunto de sus actividades empresariales",X,760,36,CREAM,fade(g,1125.5,E)*0.85,BODY,False)
    rect(c,X,810,820,70,RED,fade(g,1129.9,E),4); txt(c,"NO EXCLUSIVAMENTE APUESTAS DEPORTIVAS",X+24,856,26,CREAM,fade(g,1129.9,E),BODY,True,"l",2)
    txt(c,"Nos permite comprender la dimensión tecnológica de este negocio",X,960,32,STEEL,fade(g,1132.6,E),BODY,False)
def data_uses(c,g):
    bg(c,BLUE,0.4); X=150
    if g<1184.4:
        a=fade(g,1159.0,1184.4)
        items=[("TRANSACCIONES",1159.2),("PREFERENCIAS",1163.7),("HORARIOS DE CONEXIÓN",1169.2),("CAMBIOS EN SU ACTIVIDAD",1170.9)]
        for i,(nm,t0) in enumerate(items):
            al=fade(g,t0,1173.8,d=0.4); rect(c,X,230+i*110,760,76,(0.12,0.15,0.20),al,8); txt(c,nm,X+28,280+i*110,30,CREAM,al,BODY,True,"l",3)
        dd=fade(g,1173.8,1177.0); circ(c,X+380,780,10,CREAM,dd); txt(c,"cada dato, por sí solo, parece insignificante",X,900,38,CREAM,dd*0.9,BODY,False)
        m=pr(g,1177.2,1181.0)
        if m>0:
            rect(c,0,0,W,H,BLUE,m*0.95)
            for i in range(len(DOTS)):
                if i<len(DOTS)*m: circ(c,150+DOTS[i][0]*1620,150+DOTS[i][1]*720,6,mix(STEEL,CREAM,0.35),m*0.9)
            txt(c,"MILLONES DE USUARIOS · MILLONES DE DATOS",960,1000,30,CREAM,fade(g,1177.5,1184.4),BODY,True,"c",5)
        v=pr(g,1181.0,1182.2)
        if v>0:
            rect(c,0,0,W,H,BLUE,v*0.8); txt(c,"ENORME VALOR",960,520,150,CREAM,v,HEAD,True,"c"); txt(c,"COMERCIAL",960,670,150,RED,v,HEAD,True,"c")
    else:
        tag(c,"LOS MISMOS DATOS TAMBIÉN PUEDEN USARSE PARA",X,170,fade(g,1184.4,1201.2),STEEL,22)
        for i,(nm,t0) in enumerate([("IDENTIFICAR POSIBLES FRAUDES",1184.8),("GESTIONAR RIESGOS",1187.8),("DETECTAR SEÑALES DE PROBLEMAS DE JUEGO",1189.6)]):
            al=fade(g,t0,1201.2,d=0.45); rect(c,X,250+i*150,1620,110,(0.12,0.15,0.20),al,10); rule(c,X,250+i*150,12,al); 
            txt(c,nm,X+50,325+i*150,48,CREAM,al,HEAD)
        k=fade(g,1192.6,1201.2); txt(c,"ALGUNOS REGULADORES EXIGEN A LOS OPERADORES",X,780,34,CREAM,k*0.9,BODY,False)
        txt(c,"mecanismos para identificar señales de riesgo y proteger al consumidor",X,830,34,CREAM,fade(g,1194.8,1201.2)*0.9,BODY,False)
def motto(c,g):
    bg(c,CARB,0.4); a=pr(g,1388.5,1389.3)
    txt(c,"ESTO ES ARCHIVO NEXO",960,470,34,CREAM,a*0.9,BODY,True,"c",12)
    rule(c,880,505,160,a)
    b=pr(g,1389.4,1390.8); txt(c,"TODA HISTORIA TIENE",960,640,92,CREAM,b,HEAD,True,"c"); txt(c,"ALGO OCULTO",960,750,92,RED,b,HEAD,True,"c")
    f=1-pr(g,1394.0,1394.7); 
    if f<1: c.set_source_rgba(0,0,0,1-f); c.paint()
SCENES={k:v for k,v in globals().items() if callable(v) and k in "us_tiles bars_us brazil encodat_intro coin_story overround risk_book ratio100 costs3 loss_chase enc_bars data_flow ukgc flutter data_uses motto".split()}
def render(scene,t0,t1,out,fps=30):
    n=int(round((t1-t0)*fps)); s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
    c.set_antialias(cairo.ANTIALIAS_BEST)
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgra","-s",f"{W}x{H}","-r",str(fps),"-i","-","-an","-c:v","libx264","-preset","veryfast","-crf","14","-pix_fmt","yuv420p","-threads","2",out],stdin=subprocess.PIPE)
    for k in range(n):
        c.set_source_rgb(0,0,0); c.paint(); SCENES[scene](c,t0+k/fps); s.flush(); p.stdin.write(bytes(s.get_data()))
    p.stdin.close(); p.wait()
def still(scene,g,out):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); SCENES[scene](c,g); s.write_to_png(out)
# ------------------------------------------------------- overlays PNG
def overlay(style,lines,out):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
    if style in("cap","chap"):
        p=cairo.LinearGradient(0,H*0.5,0,H); p.add_color_stop_rgba(0,0,0,0,0); p.add_color_stop_rgba(1,0.03,0.03,0.035,0.78); c.set_source(p); c.paint()
        y=H-110-(len(lines)-1)*84
        lab=lines[0] if style=="cap" else lines[0]
        if style=="chap":
            tag(c,lines[0],120,y-90,1,RED,26); 
            for i,l in enumerate(lines[1:]): txt(c,l,120,y+i*84,72,CREAM,1,HEAD)
            rule(c,124,y-62,200)
        else:
            tag(c,lines[0],120,y-70,1,RED,24)
            for i,l in enumerate(lines[1:]): txt(c,l,120,y+i*72,60,CREAM,1,HEAD)
    elif style=="big":
        c.set_source_rgba(0.03,0.03,0.035,0.58); c.paint()
        n=len(lines); y=H/2-(n-1)*70+30
        for i,l in enumerate(lines): txt(c,l,W/2,y+i*140,92,CREAM if i%2==0 else RED,1,HEAD,True,"c")
    elif style=="corner":
        txt(c,lines[0],W-70,H-52,18,CREAM,0.78,BODY,True,"r",4)
    elif style=="word":
        p=cairo.LinearGradient(0,H*0.55,0,H); p.add_color_stop_rgba(0,0,0,0,0); p.add_color_stop_rgba(1,0.03,0.03,0.035,0.7); c.set_source(p); c.paint()
        sz=150 if len(lines[0])<=12 else 96
        txt(c,lines[0],120,H-120,sz,CREAM,1,HEAD); rule(c,126,H-90,220)
        if len(lines)>1: txt(c,lines[1],120,H-48,30,CREAM,0.85,BODY,False)
    s.write_to_png(out)
if __name__=="__main__":
    if sys.argv[1]=="still": still(sys.argv[2],float(sys.argv[3]),sys.argv[4])
    else: render(sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4])
