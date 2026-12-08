from anim9 import *
@reg
def anticip(c,g):
    u=g-616.3; stage(c,(.13,.095,.07),None,floor=900); glow(c,960,420,800,(1,.65,.3),.12); a=fade(u,0,99,d=.6)
    t=lin(u,0,9.9); h=300*math.sin(min(1,t*1.0)*math.pi*2.2)**2*(1-.3*t)
    # mano abierta
    c.set_source_rgba(.5,.36,.28,a); c.save(); c.translate(960,820); c.scale(1,.28); c.arc(0,0,170,0,2*math.pi); c.restore(); c.fill(); rect(c,860,820,200,200,(.5,.36,.28),a)
    shadow(c,960,812,120*(1-h/700),22,.4*a)
    coin_obj(c,960,720-h-40,90,u*9,"",a)
    for i,(l,s0) in enumerate((("ANTICIPACIÓN",4.0),("INCERTIDUMBRE",6.0),("RECOMPENSA",8.2))):
        k=pr(u,s0,s0+.8); txt(c,l,300+i*660,200+ (i%2)*0,42,CREAM if i<2 else AMBER,a*k,HEAD,True,"c",6) if False else None
    for i,(l,s0) in enumerate((("ANTICIPACIÓN",4.0),("INCERTIDUMBRE",6.0),("RECOMPENSA",8.2))):
        k=pr(u,s0,s0+.8); txt(c,l,960,180+i*70,46 if i==2 else 36,AMBER if i==2 else CREAM,a*k,HEAD,True,"c",8)
    r=pr(u,8.4,9.6)
    if r>0:
        rect(c,1360,700,200,150,(.4,.3,.2),a*r,10); rect(c,1350,680-60*r,220,40,(.55,.4,.25),a*r,8); glow(c,1460,690,260,AMBER,.4*a*r)
    finish(c,g)
@reg
def recap3(c,g):
    u=g-1338.3; stage(c,(.07,.075,.09),None); glow(c,960,500,900,(.6,.7,1),.06); a=fade(u,0,99,d=.5)
    for i,(x,s0) in enumerate(((340,0.0),(960,2.7),(1580,5.7))):
        k=pr(u,s0,s0+.7); card(c,x-290,260,580,560,(.11,.12,.15),a*k,20,False)
        if i==0:
            circ(c,x-130,470,70,AMBER,a*k); txt(c,"GANAR",x-130,480,26,INKC,a*k,HEAD,True,"c"); arrow(c,x-50,470,x+50,470,CREAM,5,a*k*pr(u,.5,1.2),16,[10,8]); circ(c,x+130,470,70,(.25,.27,.32),a*k*pr(u,1,1.6)); txt(c,"?",x+130,495,80,CREAM,a*k*pr(u,1,1.6),HEAD,True,"c")
            txt(c,"UNA VICTORIA NO GARANTIZA LA SIGUIENTE",x,720,22,CREAM,a*k,HEAD,True,"c")
        elif i==1:
            circ(c,x-130,470,70,RED,a*k); txt(c,"PERDER",x-130,480,24,CREAM,a*k,HEAD,True,"c"); arrow(c,x-50,470,x+50,470,CREAM,5,a*k*pr(u,3,3.8),16,[10,8]); rect(c,x+60,400,140,140,(.25,.27,.32),a*k,12); txt(c,"RECUPERAR",x+130,480,18,CREAM,a*k,BODY,True,"c",1)
            x1=pr(u,3.8,4.6); line(c,x-30,430,x+30,510,RED,12,a*k*x1); line(c,x+30,430,x-30,510,RED,12,a*k*x1)
            txt(c,"UNA PÉRDIDA NO OBLIGA A RECUPERARLA",x,720,22,CREAM,a*k,HEAD,True,"c")
        else:
            rect(c,x-230,400,200,140,(.9,.88,.82),a*k,8); txt(c,"CONOCER",x-130,490,26,INKC,a*k,HEAD,True,"c",2); txt(c,"≠",x+20,500,70,RED,a*k*pr(u,7,8),HEAD,True,"c")
            pitch_top(c,x+80,420,170,100,a*k); ball(c,x+165+40*math.sin(u*2),470,8,a*k); txt(c,"FUTURO",x+165,560,18,CREAM,a*k,BODY,True,"c",3)
            txt(c,"CONOCER UN DEPORTE NO ES CONOCER SU FUTURO",x,720,20,CREAM,a*k,HEAD,True,"c")
    finish(c,g)
@reg
def miles(c,g):
    u=g-1349.2; stage(c,(.065,.08,.11),None); glow(c,960,500,900,(.5,.6,1),.07); a=fade(u,0,99,d=.5)
    cl=pr(u,4.2,6.4)
    for i in range(260):
        ang=i*2.399; r=math.sqrt(i)*30; x0=700+math.cos(ang)*r; y0=520+math.sin(ang)*r*.75
        gx=(i%5)*0; k=(i%7); cx_=[330,700,1070,1440,1700,520,880][k]; cy_=[360,700,360,700,500,820,820][k]
        rr=math.sqrt(i//7+1)*13; x=lerp(x0,cx_+math.cos(i*2.399)*rr,cl); y=lerp(y0,cy_+math.sin(i*2.399)*rr*.85,cl)
        circ(c,x,y,7,mix(CREAM,AMBER,(i%5)/8),a*pr(u,.1+i*.004,.7+i*.004)*.85)
        if i%9==0 and cl<.5: txt(c,"?",x,y-10,18,CREAM,a*(.4+.4*math.sin(u*3+i)),HEAD,True,"c")
    txt(c,"MILLONES DE AFICIONADOS INTENTAN DESCUBRIR QUIÉN GANARÁ",960,150,32,CREAM,a*pr(u,.3,1.3)*(1-pr(u,4,4.8)),HEAD,True,"c")
    txt(c,"LAS EMPRESAS ADMINISTRAN EL RIESGO ECONÓMICO DE MILES DE ELLOS",960,150,32,AMBER,a*pr(u,4.6,5.6),HEAD,True,"c")
    for k in range(7):
        cx_=[330,700,1070,1440,1700,520,880][k]; cy_=[360,700,360,700,500,820,820][k]; c.set_source_rgba(*AMBER,a*cl*.5); c.set_line_width(3); c.arc(cx_,cy_,78,0,6.28); c.stroke()
    finish(c,g)
