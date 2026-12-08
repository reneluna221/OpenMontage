import sys, math, random
sys.path.insert(0,"/home/user/OpenMontage/projects/imperio-apuestas/work/full")
import cairo
from anim import *
import anim
lerp=lambda a,b,t:a+(b-a)*t
def bez(p0,p1,p2,t): u=1-t; return (u*u*p0[0]+2*u*t*p1[0]+t*t*p2[0], u*u*p0[1]+2*u*t*p1[1]+t*t*p2[1])
def limb(c,x1,y1,x2,y2,w,col,al=1.0):
    c.set_source_rgba(col[0],col[1],col[2],al); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(x1,y1); c.line_to(x2,y2); c.stroke()
def person2d(c,x,y,s=1.0,shirt=(.20,.42,.33),skin=(.86,.68,.55),hair=(.13,.09,.07),armL=0.0,armR=0.0,bob=0.0,suit=False,glass=False,al=1.0,look=0.0,smile=0.5,hl=None,hr=None):
    yb=y+bob
    rect(c,x-80*s,yb-190*s,160*s,230*s,shirt,al,36*s)
    if suit:
        c.set_source_rgba(.95,.93,.88,al); c.move_to(x-22*s,yb-190*s); c.line_to(x+22*s,yb-190*s); c.line_to(x,yb-120*s); c.close_path(); c.fill()
        c.set_source_rgba(*RED,al); c.move_to(x-7*s,yb-186*s); c.line_to(x+7*s,yb-186*s); c.line_to(x+10*s,yb-130*s); c.line_to(x,yb-112*s); c.line_to(x-10*s,yb-130*s); c.close_path(); c.fill()
    rect(c,x-16*s,yb-215*s,32*s,34*s,mix(skin,(0,0,0),.15),al)
    circ(c,x,yb-250*s,46*s,skin,al)
    c.set_source_rgba(hair[0],hair[1],hair[2],al); c.arc(x,yb-256*s,48*s,math.pi*1.0,math.pi*2.0); c.fill()
    for dx in (-17,17): circ(c,x+dx*s+look*5*s,yb-246*s,4.5*s,(.10,.08,.07),al)
    if glass:
        c.set_source_rgba(.1,.08,.07,al); c.set_line_width(3*s)
        for dx in (-17,17): c.arc(x+dx*s,yb-246*s,12*s,0,2*math.pi); c.stroke()
    c.set_source_rgba(.28,.11,.09,al); c.set_line_width(3.6*s); c.arc(x,yb-236*s+ (1-smile)*6*s,13*s,math.pi*0.12,math.pi*0.88); c.stroke()
    hands=[]
    for side,arm,ov in ((-1,armL,hl),(1,armR,hr)):
        sx=x+side*76*s; sy=yb-168*s
        hx=lerp(x+side*112*s,x+side*128*s,arm); hy=lerp(yb-30*s,yb-300*s,arm)
        if ov: hx,hy=ov
        limb(c,sx,sy,hx,hy,30*s,shirt,al); circ(c,hx,hy,17*s,skin,al); hands.append((hx,hy))
    return hands
def sheet(c,x,y,w=150,h=70,val="100",col=(.16,.33,.25),al=1.0,rot=0.0):
    c.save(); c.translate(x,y); c.rotate(rot)
    rect(c,-w/2,-h/2+4,w,h,(0,0,0),al*0.18,8); rect(c,-w/2,-h/2,w,h,col,al,8)
    c.set_source_rgba(.96,.93,.88,al*.5); c.set_line_width(max(1.5,w/70)); c.rectangle(-w/2+h*.12,-h/2+h*.12,w-h*.24,h-h*.24); c.stroke()
    txt(c,val,0,h*0.2,h*0.56,CREAM,al,HEAD,True,"c"); c.restore()
def coin_obj(c,x,y,r,spin,face,al=1.0):
    sy=abs(math.cos(spin)); c.save(); c.translate(x,y); c.scale(1,max(0.06,sy))
    circ(c,0,0,r,(.74,.58,.27),al); circ(c,0,0,r*.84,(.86,.72,.42),al,stroke=max(2,r/12)); c.restore()
    if sy>0.55 and face: txt(c,face,x,y+r*0.17,r*0.42,(.36,.25,.08),al*sm((sy-.55)/.3),HEAD,True,"c",2)
def table_scene(c,g=None):
    # pared y piso
    c.set_source_rgb(*PAPER); c.paint()
    p=cairo.LinearGradient(0,0,0,H); p.add_color_stop_rgba(0,.93,.89,.82,1); p.add_color_stop_rgba(.62,.88,.83,.74,1); c.set_source(p); c.paint()
    rect(c,0,860,W,220,(.30,.22,.17),1)
def table_front(c,al=1.0):
    c.set_source_rgba(.52,.36,.24,al); c.move_to(250,642); c.line_to(1670,642); c.line_to(1740,708); c.line_to(180,708); c.close_path(); c.fill()
    rect(c,180,708,1560,40,(.36,.24,.16),al); rect(c,240,748,60,332,(.30,.20,.13),al); rect(c,1620,748,60,332,(.30,.20,.13),al)
def inter_sign(c,txt_,a):
    rect(c,700,210,520,84,INK,a,12); txt(c,txt_,960,266,34,CREAM,a,HEAD,True,"c",5)
    line(c,780,150,780,210,GREY,4,a); line(c,1140,150,1140,210,GREY,4,a)
ANA=(560,716); BETO=(1360,716); POT=(960,676); DESK=(960,604); TRAY=(960,690)
def chars(c,g,win=None,celeb=None,show_i=True,sign="INTERMEDIARIO",lt=None):
    en=pr(g,286.3,289.0); ax=lerp(-250,ANA[0],en); bx=lerp(2170,BETO[0],en)
    bobw=math.sin(g*5)*3*(1-en) if en<1 else 0
    # brazos
    aA=0.0; bA=0.0
    if g>=289.7: aA=0.7*pr(g,289.7,290.4)*(1-pr(g,292.0,292.4))
    if g>=290.7: bA=0.7*pr(g,290.7,291.4)*(1-pr(g,292.0,292.4))
    return ax,bx,aA,bA
def pre_scene(c,g):
    table_scene(c)
    ax,bx,aA,bA=chars(c,g)
    # intermediario (detrás del bote)
    im=pr(g,310.4,312.2)
    # manos que ofrecen billete
    off=pr(g,292.2,292.7)*(1-pr(g,294.6,294.9))
    aHand=(ax+100,ANA[1]-60-off*40) ; bHand=(bx-100,BETO[1]-60-off*40)
    celeb=pr(g,305.0,305.6)*(1-pr(g,307.4,307.8))
    ana_arm=aA+celeb*0.9
    person2d(c,ax,ANA[1],1.0,(.20,.42,.33),armL=ana_arm,armR=0.0,bob=bobw_(g)+(-14*math.sin(min(1,max(0,(g-305.0)))*9)*celeb),smile=0.9 if celeb else 0.5,look=0.4)
    person2d(c,bx,BETO[1],1.0,(.62,.20,.20),skin=(.78,.58,.46),hair=(.2,.14,.1),armR=bA,bob=bobw_(g+1),look=-0.4)
    # etiquetas CARA / CRUZ
    a1=pr(g,289.7,290.4)*(1-pr(g,298.0,298.4)); a2=pr(g,290.7,291.4)*(1-pr(g,298.0,298.4))
    if a1>0: coin_obj(c,ax,ANA[1]-440,38,0,"C",a1); txt(c,"CARA",ax,ANA[1]-370,34,INK,a1,HEAD,True,"c",5)
    if a2>0: coin_obj(c,bx,BETO[1]-440,38,math.pi*0.5*0.0,"X",a2); txt(c,"CRUZ",bx,BETO[1]-370,34,INK,a2,HEAD,True,"c",5)
    if im>0:
        person2d(c,960,DESK[1]+8,0.74,(.12,.12,.14),suit=True,glass=True,al=im,bob=(1-im)*-200,look=0)
        inter_sign(c,sign_(g),im)
    table_front(c)
    if im>0: rect(c,790,DESK[1]-8,340,42,(.16,.12,.10),im,6)
    # manos delanteras para billetes y objetos
    # --- billetes
    bills=[]
    for k,(hand,side) in enumerate(((aHand,ANA),(bHand,BETO))):
        sx=hand[0]; t1=pr(g,292.6,294.6)
        if g>=292.3:
            dst=(POT[0]+(k*2-1)*70,POT[1]-10-k*4)
            pos=bez(hand,((hand[0]+dst[0])/2,hand[1]-130),dst,t1)
            bills.append((pos,k))
    pot_pos=[]
    for pos,k in bills:
        x,y=pos
        if g>=305.0 and g<309.6:   # hacia Ana (hipótesis sin costo) y regreso
            ta=pr(g,305.0,306.8) if g<307.8 else 1-pr(g,307.8,309.6)
            dst=(ANA[0]+130,ANA[1]-210)
            x,y=bez((POT[0]+(k*2-1)*70,POT[1]-10-k*4),((POT[0]+dst[0])/2,POT[1]-260),dst,ta)
        if g>=313.0:
            td=pr(g,313.0,315.4)
            x,y=bez((POT[0]+(k*2-1)*70,POT[1]-10-k*4),((POT[0]+DESK[0])/2+(k*2-1)*120,POT[1]-170),(DESK[0]+(k*2-1)*80,DESK[1]-30),td)
        if g<316.6: sheet(c,x,y,150,70,"100",al=pr(g,292.3,292.6),rot=(k*2-1)*0.05)
    # moneda
    if g>=294.8 and g<299.4: pass
    # balanza (probabilidades equilibradas)
    bal=pr(g,296.0,296.7)*(1-pr(g,303.0,303.4))
    if bal>0.01:
        pv=(960,300); th=0.30*math.exp(-(max(0,g-297.4))*1.6)*math.cos((g-297.4)*7) if g>=297.4 else 0.30*math.sin((g-296.0)*3)
        line(c,960,300,960,470,INK,10,bal)
        for sgn,nm,col in ((-1,"CARA",INK),(1,"CRUZ",INK)):
            ex=960+sgn*250*math.cos(th); ey=300+sgn*250*math.sin(th)
            line(c,960,300,ex,ey,INK,8,bal)
            for d in (-60,60): line(c,ex,ey,ex+d,ey+120,GREY,3,bal)
            rect(c,ex-85,ey+116,170,18,INK,bal,8); coin_obj(c,ex,ey+98,34,0,"C" if sgn<0 else "X",bal)
            txt(c,"50 %",ex,ey+176,36,RED,bal*pr(g,298.2,299.0),HEAD,True,"c")
        circ(c,960,300,16,RED,bal)
    # ---- 20 hojas de $10 sobre el escritorio del intermediario
    if g>=316.4:
        k=pr(g,316.4,317.2); go=pr(g,317.9,319.8)
        for i in range(20):
            x=DESK[0]-190+i*20+0.0; y=DESK[1]-26
            if i<19 and g>=317.9: x,y=bez((x,y),(x,y+170),(TRAY[0]-170+i*18,TRAY[1]-26+((i%3)*-2)),go)
            if g>=325.3+0.4 and i<19: x,y=bez((TRAY[0]-170+i*18,TRAY[1]-26),(960,TRAY[1]+40),(ANA[0]+110+i*3,ANA[1]-215-i*2),pr(g,326.0,327.4)) if False else (x,y)
            sheet(c,x,y,64,32,"10",col=((.60,.18,.18) if i==19 else (.16,.33,.25)),al=k)
        if g>=317.9:
            rect(c,TRAY[0]-200,TRAY[1]-8,400,16,(.25,.17,.11),go,6)
            txt(c,"$190",TRAY[0],TRAY[1]+56,50,(.16,.33,.25),go,HEAD,True,"c")
        txt(c,"$10",DESK[0]+190,DESK[1]+30,40,RED,pr(g,318.6,319.4),HEAD,True,"c")
    pt=pr(g,295.0,296.2)*(1-pr(g,305.0,305.4))*(1-0)
    if 294.8<=g<305.0: txt(c,"$"+str(int(200*pr(g,295.0,296.2))),POT[0],POT[1]-120,76,INK,pt if g<304.8 else 1,HEAD,True,"c")
    # lanzamiento hipotético
    if 303.4<=g<305.0:
        t=lin(g,303.4,304.8); cy=POT[1]-60-300*math.sin(math.pi*t); coin_obj(c,POT[0],cy,40,t*22,"C" if t>0.9 else "")
    if 305.0<=g<307.6: txt(c,"+$200",ANA[0]+130,ANA[1]-300,56,(.16,.40,.25),fade(g,305.2,307.4),HEAD,True,"c")
    if 301.7<=g<310.0: txt(c,"SIN COSTO POR PARTICIPAR",960,70,30,RED,fade(g,301.7,310.0),BODY,True,"c",5)
    if 315.4<=g<321.8: txt(c,"los mismos $200 · otra condición",960,950,36,INK,fade(g,315.6,321.6),BODY,False,"c")
def bobw_(g): return 0
def sign_(g):
    return "GANADOR RECIBE $190" if g>=317.9 else "INTERMEDIARIO"
# ---------------------------------------------------------------- resultado (tl=0 al caer la moneda)
def result_scene(c,tl,winner,scale=1.0):
    table_scene(c)
    aw=(winner=="A"); cel=pr(tl,1.2,1.6)
    person2d(c,ANA[0],ANA[1],1.0,(.20,.42,.33),armL=0.9*cel*aw,bob=-14*abs(math.sin(max(0,tl-1.2)*8))*cel*aw,smile=0.9 if aw else 0.2,look=0.4)
    person2d(c,BETO[0],BETO[1],1.0,(.62,.20,.20),skin=(.78,.58,.46),hair=(.2,.14,.1),armR=0.9*cel*(not aw),bob=-14*abs(math.sin(max(0,tl-1.2)*8))*cel*(not aw),smile=0.9 if not aw else 0.2,look=-0.4)
    person2d(c,960,DESK[1]+8,0.74,(.12,.12,.14),suit=True,glass=True)
    inter_sign(c,"INTERMEDIARIO",1.0)
    table_front(c); rect(c,790,DESK[1]-8,340,42,(.16,.12,.10),1,6)
    # moneda cae
    t=pr(tl,0.0,0.7)
    if tl<2.2: coin_obj(c,POT[0],lerp(POT[1]-420,POT[1]-10,t) if tl<0.7 else POT[1]-10,38,(1-t)*14,"CARA" if aw else "CRUZ")
    dest=ANA if aw else BETO; dx=dest[0]+(130 if aw else -130)
    mv=pr(tl,0.8,2.0)
    for i in range(19):
        x,y=bez((TRAY[0]-170+i*18,TRAY[1]-26),(960,TRAY[1]+40),(dx+i*2,dest[1]-215-i*2),mv); sheet(c,x,y,64,32,"10")
    rect(c,TRAY[0]-200,TRAY[1]-8,400,16,(.25,.17,.11),1-mv,6)
    txt(c,"$190",dx,dest[1]-300,56,(.16,.40,.25),pr(tl,1.6,2.0),HEAD,True,"c")
    dr=pr(tl,1.0,2.0); sheet(c,DESK[0]+190*0+170,lerp(DESK[1]-26,DESK[1]+10,dr),64,32,"10",col=(.60,.18,.18))
    rect(c,DESK[0]+130,DESK[1]+4,120,46,(.45,.14,.14),1,6); txt(c,"$10",DESK[0]+190,DESK[1]+78,44,RED,pr(tl,1.7,2.2),HEAD,True,"c")
def zoomed(c,fn,*a):
    c.save(); c.translate(960,800); c.scale(1.22,1.22); c.translate(-960,-800); fn(c,*a); c.restore()
def coin2(c,g):
    if g<325.3: zoomed(c,pre_scene,g); return
    if g<327.1: zoomed(c,result_scene,g-325.3,"A"); return
    if g<333.0:
        k=pr(g,327.1,328.1); c.set_source_rgb(*PAPER); c.paint()
        for side,(ox,tl,w) in enumerate(((0,g-325.3,"A"),(960,g-327.6,"B"))):
            if side==1 and tl<0: tl=0.0
            c.save(); sx=lerp(1.0,0.5,k); c.translate(lerp(0,ox,k)+(0 if side==0 else (1-k)*960),lerp(0,270,k))
            c.scale(sx,sx); c.rectangle(0,0,W,H); c.clip()
            if side==0 or k>0.02: result_scene(c,tl,w)
            c.restore()
        txt(c,"SI SALE CARA",480,230,34,INK,k,HEAD,True,"c",5); txt(c,"SI SALE CRUZ",1440,230,34,INK,k,HEAD,True,"c",5)
        e=pr(g,329.0,330.0); rect(c,0,830,W,250,INK,0.0)
        txt(c,"EL INTERMEDIARIO CONSERVA $10",960,885,56,INK,e,HEAD,True,"c"); txt(c,"gane quien gane",960,940,34,RED,e,BODY,True,"c")
        n=pr(g,330.5,331.2); txt(c,"NO NECESITÓ ADIVINAR NADA",960,1010,40,INK,n*fade(g,330.5,333.0),HEAD,True,"c")
        return
    # --- esquema del margen
    c.set_source_rgb(*PAPER); c.paint(); bgv=cairo.RadialGradient(960,540,300,960,540,1100); bgv.add_color_stop_rgba(0,0,0,0,0); bgv.add_color_stop_rgba(1,0,0,0,.14); c.set_source(bgv); c.paint()
    x0=160; w=72; gp=8
    e1=pr(g,333.0,334.4)
    txt(c,"$100 + $100 = $200",960,260,84,INK,e1*(1-pr(g,338.0,338.6)),HEAD,True,"c")
    for i in range(20):
        a=pr(g,333.4+i*0.04,334.0+i*0.04); y=430; xx=x0+i*(w+gp)
        out=pr(g,335.2,336.6) if i<19 else 0
        yy=y+(0 if i<19 else 0)+out*(+60 if i==19 else 0)
        sh=(i==19)*pr(g,335.2,336.4)
        sheet(c,xx+w/2,yy+(40*sh),w,56,"10",col=mix((.16,.33,.25),(.7,.15,.17),sh*1.0),al=a)
    t190=pr(g,336.0,336.8); t10=pr(g,336.4,337.2)
    txt(c,"$190",x0+19*(w+gp)/2,620,70,(.16,.33,.25),t190*(1-pr(g,338.0,338.6)),HEAD,True,"c"); txt(c,"+ $10",x0+19*(w+gp)+w/2,620,70,RED,t10*(1-pr(g,338.0,338.6)),HEAD,True,"c")
    f=pr(g,337.8,339.2)
    if f>0:
        txt(c,"$10 ÷ $200",960,330,64,INK,f*(1-pr(g,345.0,345.5)),HEAD,True,"c")
        txt(c,"5 %",960,880,300,RED,f*(1-pr(g,345.0,345.5)),HEAD,True,"c")
    txt(c,"UNA DE LAS PIEZAS FUNDAMENTALES DEL NEGOCIO",960,990,26,INK,fade(g,341.1,345.3)*0.8,BODY,True,"c",4)
    k=pr(g,345.3,346.0)
    if k>0: rect(c,0,0,W,H,PAPER,k); txt(c,"EL MARGEN",960,640,200,INK,k,HEAD,True,"c"); rule(c,850,680,220,k)
# =============================================================== PSICOLOGÍA: ilusión de control
def ilusion(c,g):
    c.set_source_rgb(*WARM); c.paint()
    wl=cairo.LinearGradient(0,0,0,H); wl.add_color_stop_rgba(0,.20,.14,.10,1); wl.add_color_stop_rgba(1,.14,.10,.075,1); c.set_source(wl); c.paint()
    rect(c,0,880,W,200,(.10,.075,.055),1)
    E1=684.2
    if g<E1:   # palanca desconectada
        a=fade(g,676.6,E1,d=0.5); tag(c,"UN FENÓMENO ESTUDIADO DESDE HACE DÉCADAS",150,190,a,AMBER,22)
        txt(c,"ILUSIÓN DE CONTROL",150,290,96,CREAM,pr(g,681.3,682.0)*a,HEAD,True)
        lv=pr(g,679.0,680.0)*(1-pr(g,681.2,682.2)*0.0)
        # panel con palancas
        rect(c,260,470,620,330,(.22,.16,.12),a,18)
        for i in range(3):
            lx=380+i*190; pull=(0.0 if i!=1 else pr(g,679.4,680.4)*(1-pr(g,681.8,682.6)))
            rect(c,lx-8,560,16,160,(.10,.075,.055),a,6); limb(c,lx,690-pull*0,lx+ (pull*80-40*0),600+pull*120,16,AMBER,a); circ(c,lx+pull*80,600+pull*120,22,RED,a)
        # cables cortados hacia una bombilla
        bx,by=1250,560; circ(c,bx,by,90,mix(WARM,AMBER,0.35+0.0*math.sin(g*3)),a)
        for i in range(3):
            lx=380+i*190; y0=720
            c.set_source_rgba(.7,.6,.45,a); c.set_line_width(5); c.set_dash([14,10]); c.move_to(lx,y0); c.curve_to(lx,y0+120,bx-300,by+240,bx-130,by+100); c.stroke(); c.set_dash([])
        cut=pr(g,680.8,681.6)
        circ(c,1030,775,30,(0,0,0),0.0)
        limb(c,990,760,1040,810,8,RED,a*cut); limb(c,1040,760,990,810,8,RED,a*cut)
        txt(c,"la palanca se mueve, el resultado no depende de ella",150,990,34,CREAM,a*pr(g,682.0,683.0)*0.9,BODY,False)
        return
    # ---------- Ramón y su cuarto
    rect(c,80,120,300,230,(.30,.22,.16),1,10)
    yrs=int(20*pr(g,684.2,688.2))
    for i in range(20):
        r_,cc=divmod(i,5); on=i<yrs; circ(c,130+cc*54,170+r_*48,16,AMBER if on else (.40,.30,.22),1)
    txt(c,"20 AÑOS",230,395,30,CREAM,pr(g,684.4,685.4),HEAD,True,"c",3)
    # televisor
    TVx,TVy=1150,110; rect(c,TVx,TVy,620,350,(.06,.06,.065),1,14); rect(c,TVx+16,TVy+16,588,318,(.16,.34,.20),1,8)
    line(c,TVx+310,TVy+16,TVx+310,TVy+334,CREAM,3,0.6)
    c.set_source_rgba(.95,.93,.88,.6); c.set_line_width(3); c.arc(TVx+310,TVy+175,40,0,2*math.pi); c.stroke()
    rect(c,TVx+260,TVy+350,100,26,(.06,.06,.065),1); rect(c,TVx+210,TVy+374,200,14,(.06,.06,.065),1)
    rr=random.Random(3)
    for i in range(22):  # jugadores como puntos que se mueven
        px=TVx+60+ (i%11)*50+ 18*math.sin(g*1.1+i); py=TVy+80+(i//11)*150+ 30*math.cos(g*0.9+i*1.7)
        circ(c,px,py,8,(.95,.93,.88) if i<11 else (.86,.25,.22),0.95)
    # Ramón en el sillón
    rect(c,250,500,500,360,(.34,.22,.16),1,40); rect(c,210,640,140,240,(.30,.19,.13),1,30); rect(c,650,640,140,240,(.30,.19,.13),1,30)
    look=0.8
    ram=person2d(c,500,700,1.05,(.55,.45,.28),skin=(.80,.62,.48),hair=(.55,.52,.5),glass=True,al=1.0,look=look,smile=0.6,armR=0.0)
    # libreta
    nb=pr(g,688.7,689.5)
    if nb>0:
        rect(c,330,740,330,200,(.93,.89,.80),nb,10); line(c,495,745,495,935,(.6,.55,.45),3,nb)
        pos=[(0,.5),(.25,.18),(.25,.5),(.25,.82),(.5,.2),(.5,.5),(.5,.8),(.78,.2),(.78,.5),(.78,.8),(1.0,.5)]
        for k,(px,py) in enumerate(pos):
            ta=pr(g,689.0+k*0.2,689.4+k*0.2); circ(c,345+px*140,770+py*160,10,RED if k==0 else (.2,.2,.2),nb*ta)
        for k,(px,py) in enumerate(pos):
            ta=pr(g,689.0+k*0.2,689.4+k*0.2); circ(c,520+ px*140,770+py*160,10,RED if k==0 else (.2,.2,.2),nb*ta*0.0)
    # recuerdos: banderines que se iluminan
    for i in range(8):
        a=pr(g,691.8+i*0.35,692.2+i*0.35); x=80+i*38; c.set_source_rgba(*mix((.4,.3,.22),AMBER,a),1); c.move_to(x,420); c.line_to(x+30,420); c.line_to(x+15,452); c.close_path(); c.fill()
    tr=pr(g,692.4,693.4); 
    if tr>0: txt(c,"★",400,452,56,AMBER,tr*0.9,BODY,True,"c")
    # fortalezas / debilidades
    st=pr(g,695.7,696.6)
    for i,(s_,col) in enumerate((("↑",(.35,.75,.45)),("↓",(.85,.3,.28)),("↑",(.35,.75,.45)))):
        txt(c,s_,370+i*100,980,56,col,st*pr(g,695.7+i*0.4,696.2+i*0.4),HEAD,True,"c")
    # medidores: conocimiento vs confianza vs capacidad real
    gx=1150; gy=980; gh=300
    ga=pr(g,698.0,698.8)*(1-pr(g,709.4,710.3))
    if ga>0:
        for i,(nm,col) in enumerate((("CONOCIMIENTO",(.45,.72,.50)),("CONFIANZA",AMBER))):
            x=gx+i*210; rect(c,x,gy-gh,120,gh,(.10,.075,.055),ga,8)
            h=gh*(0.62*pr(g,698.2,700.4) if i==0 else (0.62*pr(g,698.2,700.4)+0.30*pr(g,700.6,702.4)))
            rect(c,x,gy-h,120,h,col,ga,8)
            txt(c,nm,x+60,gy+36,20,CREAM,ga,BODY,True,"c",3)
        line(c,gx-20,gy-gh*0.55,gx+480,gy-gh*0.55,RED,4,ga*pr(g,700.8,701.6),[12,8])
        txt(c,"CAPACIDAD REAL",gx+350,gy-gh*0.55-4,22,RED,ga*pr(g,700.8,701.6),BODY,True,"l",3); txt(c,"DE ANTICIPAR",gx+350,gy-gh*0.55+24,22,RED,ga*pr(g,700.8,701.6),BODY,True,"l",3)
        gp=pr(g,702.4,703.6)
        if gp>0:
            rect(c,gx+210,gy-gh*(0.92),120,gh*(0.92-0.55),RED,ga*gp*0.45,4); txt(c,"BRECHA",gx+350,gy-gh*0.80,24,RED,ga*gp,BODY,True,"l",4)
    # final: el brazo de Ramón no controla el balón
    fin=pr(g,704.6,705.4)*(1-pr(g,709.6,710.4))
    if fin>0:
        rect(c,0,0,W,H,WARM,fin*0.93)
        # campo
        rect(c,200,250,1520,560,(.14,.30,.18),fin,16); line(c,960,250,960,810,CREAM,3,fin*.5)
        t=lin(g,704.8,709.4); bx=lerp(320,1500,sm(t)); by=540-math.sin(t*math.pi*2.2)*(150*(1-t)+40)
        circ(c,bx,by+34,22,(0,0,0),fin*0.25); circ(c,bx,by,22,CREAM,fin)
        # mano (Ramón) y línea de "control" que se corta
        hx,hy=300,730+8*math.sin(g*6); circ(c,hx,hy,34,(.80,.62,.48),fin); limb(c,hx-100,hy+90,hx,hy,36,(.55,.45,.28),fin)
        cut=pr(g,706.3,707.0)
        c.set_source_rgba(*AMBER,fin*(1-cut)); c.set_line_width(4); c.set_dash([10,8]); c.move_to(hx,hy-30); c.line_to(lerp(hx,bx,.5),lerp(hy-30,by,.5)); c.stroke(); c.set_dash([])
        txt(c,"✕",lerp(hx,bx,.5),lerp(hy,by,.5)+14,56,RED,fin*cut,BODY,True,"c")
        txt(c,"CONOCER PROFUNDAMENTE UN DEPORTE",960,150,46,CREAM,fin*pr(g,705.0,705.8),HEAD,True,"c")
        txt(c,"NO ES CONTROLAR LO QUE SUCEDE EN LA CANCHA",960,205,46,RED,fin*pr(g,707.2,708.0),HEAD,True,"c")
# =============================================================== INVESTIGACIÓN BRITÁNICA
COLS,ROWS=50,20; TS=32
_rg=random.Random(42); IDX=list(range(COLS*ROWS)); _rg.shuffle(IDX)
RESTR=set(IDX[:43]); RLIST=sorted(RESTR)
_rg2=random.Random(9)
GOLD_ALL=set(_rg2.sample(range(COLS*ROWS),250)); GOLD_R=set(_rg2.sample(RLIST,21))
def tile_xy(i,s=1.0,ox=160,oy=250): r,cc=divmod(i,COLS); return ox+cc*TS*s,oy+r*TS*s
SLATE=(0.095,0.11,0.135)
def uk_board(c,g):
    c.set_source_rgb(*SLATE); c.paint()
    v=cairo.RadialGradient(960,540,350,960,540,1100); v.add_color_stop_rgba(0,0,0,0,0); v.add_color_stop_rgba(1,0,0,0,.4); c.set_source(v); c.paint()
    X0=160; split=pr(g,1066.0,1067.6)
    bs=lerp(1.0,0.55,split); bx0=lerp(160,150,split); by0=lerp(250,330,split)
    tag(c,"GRAN BRETAÑA · INVESTIGACIÓN DEL REGULADOR",160,120,fade(g,1039.2,1084),STEEL,22)
    txt(c,"≈ "+fnum(15*pr(g,1043.0,1046.8))+" millones de cuentas activas",160,185,60,CREAM,pr(g,1042.9,1043.6)*(1-split*0.0),HEAD)
    txt(c,"cada cuadro ≈ 15 000 cuentas · durante 2024",160,226,24,GREY,pr(g,1043.6,1044.4),BODY,False)
    if split>0.01: rect(c,1085,240,700,420,(.14,.16,.20),split*0.95,14); txt(c,"CUENTAS RESTRINGIDAS",1120,285,22,RED,split,BODY,True,"l",3)
    # tablero
    for i in range(COLS*ROWS):
        r_,cc=divmod(i,COLS); t0=1043.0+ (cc+r_)*0.052; a=pr(g,t0,t0+0.4)
        if a<=0: continue
        x=bx0+cc*TS*bs; y=by0+r_*TS*bs; sz=(TS-4)*bs
        col=(.20,.25,.32)
        if i in RESTR:
            f=pr(g,1047.6+RLIST.index(i)*0.06,1048.0+RLIST.index(i)*0.06); col=mix(col,RED,f)
        dim=1.0-0.25*split*(0 if i in RESTR else 1)
        if i in RESTR and split>0.01:
            tx,ty=restr_pos(RLIST.index(i)); t=sm((split-0.0)); x=lerp(x,tx,t); y=lerp(y,ty,t); sz=lerp(sz,46,t)
        rect(c,x,y,sz,sz,col,a*dim,3*bs)
        if i in GOLD_ALL and i not in RESTR:
            ga=pr(g,1059.8+ (i%97)*0.045,1060.3+(i%97)*0.045)
            if ga>0: circ(c,x+sz/2,y+sz/2,sz*0.30,AMBER,a*ga*dim)
    # lupa que barre el tablero
    lz=pr(g,1047.0,1049.8)*(1-pr(g,1050.0,1050.6))
    if lz>0:
        lx=lerp(bx0+100,bx0+1500,pr(g,1047.0,1050.0)); ly=by0+300+60*math.sin(g*3)
        c.set_source_rgba(*CREAM,lz); c.set_line_width(7); c.arc(lx,ly,70,0,2*math.pi); c.stroke(); limb(c,lx+50,ly+50,lx+120,ly+120,14,CREAM,lz)
    # contador de restringidas
    nres=int(43*pr(g,1047.6,1050.2))
    if g>=1047.4 and g<1066.0:
        txt(c,"más de "+fnum(640000*pr(g,1047.6,1050.4)*1.0 if pr(g,1047.6,1050.4)<1 else 640000)+" restringidas",160,935,56,RED,pr(g,1047.4,1048.0)*(1-pr(g,1057.0,1058.0)),HEAD)
        txt(c,"con algún tipo de restricción comercial",160,982,26,CREAM,pr(g,1050.6,1051.4)*0.85*(1-pr(g,1057.0,1058.0)),BODY,False)
    # pictogramas 1 de 4 / 1 de 2
    p4=pr(g,1062.0,1063.2)
    if g>=1059.6 and g<1066.0:
        txt(c,"Una de cada cuatro",960,790,0,CREAM,0)
        txt(c,"CUENTAS ACTIVAS CON GANANCIAS ACUMULADAS",160,935,26,AMBER,pr(g,1059.6,1060.4)*(1-split),BODY,True,"l",3)
        for k in range(4): rect(c,160+k*70,950,56,56,AMBER if k==0 else (.2,.25,.32),pr(g,1062.0,1063.0)*(1-split),6)
        txt(c,"una de cada cuatro",160+4*70+20,992,40,CREAM,pr(g,1062.4,1063.4)*(1-split),HEAD)
    if split>0.01:
        # panel derecho de restringidas
        for j,i in enumerate(RLIST):
            tx,ty=restr_pos(j); gold=(i in GOLD_R); ga=pr(g,1068.0+j*0.06,1068.5+j*0.06) if gold else 0
            if ga>0: circ(c,tx+23,ty+23,14,AMBER,split*ga)
        txt(c,"≈ la mitad con ganancias acumuladas",1120,630,26,CREAM,pr(g,1069.0,1070.0)*0.85,BODY,False)
        rect(c,160,740,880,250,(.14,.16,.20),split*0.95,14); txt(c,"TODAS LAS CUENTAS ACTIVAS",190,785,22,STEEL,split,BODY,True,"l",3)
        for k in range(4): rect(c,190+k*70,810,56,56,AMBER if k==0 else (.2,.25,.32),split,6)
        txt(c,"1 de 4",190,930,64,CREAM,split,HEAD)
        for k in range(2): rect(c,1120+k*70,690,0,0,AMBER,0)
        txt(c,"1 de 2",1120,860,0,CREAM,0)
        rect(c,1085,740,700,250,(.14,.16,.20),split*0.95,14); txt(c,"CUENTAS RESTRINGIDAS",1120,785,22,RED,split,BODY,True,"l",3)
        for k in range(2): rect(c,1120+k*70,810,56,56,AMBER if k==0 else (.2,.25,.32),split*pr(g,1068.0,1069.0),6)
        txt(c,"cerca de 1 de 2",1120,930,64,CREAM,split*pr(g,1068.4,1069.4),HEAD)
        dd=pr(g,1072.1,1073.2)
        if dd>0: txt(c,"≠",1060,905,100,RED,dd,HEAD,True,"c")
    # medidas documentadas
    mz=pr(g,1074.3,1075.0)
    if g>=1074.3:
        rect(c,0,0,W,H,SLATE,mz*0.97)
        cx,cy=960,520
        rect(c,cx-300,cy-190,600,360,(.16,.19,.24),mz,18); rect(c,cx-300,cy-190,600,14,RED,mz,0)
        txt(c,"CUENTA",cx-260,cy-130,24,STEEL,mz,BODY,True,"l",5)
        lim=1.0-0.78*pr(g,1075.6,1078.6); rect(c,cx-260,cy-30,520,34,(.10,.12,.16),mz,6); rect(c,cx-260,cy-30,520*lim,34,AMBER,mz,6)
        txt(c,"IMPORTE MÁXIMO PERMITIDO",cx-260,cy-52,22,CREAM,mz*pr(g,1074.6,1075.4),BODY,True,"l",3)
        cl=pr(g,1079.6,1080.4)
        if cl>0:
            rect(c,cx-300,cy-190,600,360,(.08,.09,.11),cl,18); txt(c,"CUENTA CERRADA",cx,cy+18,56,RED,cl,HEAD,True,"c"); txt(c,"por motivos comerciales",cx,cy+66,28,CREAM,cl*pr(g,1080.2,1081.0),BODY,False,"c")
        txt(c,"REDUCCIÓN DE IMPORTES MÁXIMOS",960,820,40,CREAM,fade(g,1074.5,1079.2),HEAD,True,"c")
        txt(c,"CIERRE DE CUENTAS",960,820,40,CREAM,fade(g,1079.4,1083.8),HEAD,True,"c")
def restr_pos(j):
    r_,cc=divmod(j,9); return 1120+cc*56, 330+r_*56*1.0
anim.SCENES.update({"coin2":coin2,"ilusion":ilusion,"uk_board":uk_board})
